"""End-to-end execution of the Tiered Neuro-Symbolic Audit Graph ablation ladder (C1 / C2 / C3 / E-C3).

Ablation ladder (matching docs/recon/archive/EXTENSION_DESIGN.md §4):
  * ``graph_facts``     (C1, 1 call):       deterministic Tier-1/Tier-2 symbolic graph + concise rules.
  * ``graph_hierarchy`` (C2, 2 calls):      Document>Section>Passage hierarchy + LLM quote-grounded stated
                                            entities/relations + Tier-2 normalized -> decision (no hypotheses/revision).
  * ``audit_graph``     (C3, 2..2+R calls): Full 3-tier graph (stated + normalized + balanced two-sided hypotheses <= K)
                                            + mechanical anti-hypothesis-laundering verifier + bounded revision <= R.
  * ``audit_graph_ext`` (E-C3, 2..2+R):     Same as C3, plus contemporaneous original-filing context (opt-in E-condition,
                                            strictly leakage-checked, explicitly bannered, never pooled into primary).
  * ``audit_graph_doc`` (E-DOC, 2..2+R):    Same as C3, plus section-routed passages from the same original filing and the
                                            deterministic cross-section checks of graph/doc_context.py (frozen per dataset).
"""
from __future__ import annotations

import json
from typing import Any, Callable

from ..models.parse import _first_balanced_object
from . import prompts as GP
from .builder import build_deterministic_graph, ground_llm_graph
from .schema import AuditGraph
from .verifier import ParsedGraphDecision, parse_graph_decision, verify_graph_decision

CallFn = Callable[[str, str, dict[str, Any]], Any]


def _loose_json(text: str | None) -> dict[str, Any] | None:
    if not text:
        return None
    for cand in (text.strip(), _first_balanced_object(text) or ""):
        try:
            obj = json.loads(cand)
            if isinstance(obj, dict):
                return obj
        except (json.JSONDecodeError, TypeError):
            continue
    return None


def run_audit_graph(
    mode: str,
    task: str,
    inputs: dict[str, Any],
    call: CallFn,
    *,
    parse_mode: str = "strict",
    max_hypotheses: int = 6,
    max_revision_rounds: int = 1,
    revise: bool = True,
    extra_passages: list[dict[str, Any]] | None = None,
    evidence_augmented: bool = False,
) -> dict[str, Any]:
    """Execute one TNS-AuditGraph condition and return a structured result dict for ``method.pipeline``."""
    from ..method.pipeline import MethodResult, StepRecord  # local import avoids circularity

    augmented_modes = ("audit_graph_ext", "audit_graph_doc")
    if mode in augmented_modes and not evidence_augmented:
        evidence_augmented = True
    if mode not in augmented_modes and evidence_augmented:
        raise ValueError(f"evidence_augmented=True is only allowed for {augmented_modes}, not {mode!r}")

    graph: AuditGraph = build_deterministic_graph(
        task, inputs, extra_passages=extra_passages if evidence_augmented else None, evidence_augmented=evidence_augmented
    )

    # ---- C1: graph_facts (1 call, deterministic Tier 1 + Tier 2 symbolic graph + rules)
    if mode == "graph_facts":
        prompt = GP.render_graph_facts_prompt(task, inputs, graph)
        res = MethodResult(None, prompt, prompt)
        r = call(f"{task}_graph_facts", prompt, {})
        res.steps.append(StepRecord(f"{task}_graph_facts", prompt, r))
        res.final_text = r.text
        res.graph = {"mode": mode, "graph": graph.to_dict(), "diagnostics": graph.diagnostics()}
        return {"result": res, "graph": graph, "confidence_positive": None}

    include_hypotheses = mode in ("audit_graph", "audit_graph_ext", "audit_graph_doc")
    do_revise = include_hypotheses and revise and max_revision_rounds > 0

    # ---- Step 1: Extract quote-grounded Tier-1 entities/relations (+ balanced Tier-3 hypotheses for C3/E-C3)
    extract_prompt = GP.render_extract_prompt(
        task, inputs, graph, include_hypotheses=include_hypotheses, max_hypotheses=max_hypotheses
    )
    res = MethodResult(None, extract_prompt, "")
    re_resp = call(f"{task}_graph_extract", extract_prompt, {})
    parsed_ext = _loose_json(re_resp.text)
    erec = StepRecord(
        f"{task}_graph_extract", extract_prompt, re_resp, parsed=parsed_ext,
        note=None if parsed_ext is not None else ("graph extraction not parseable as JSON" if re_resp.text else f"extract failed: {re_resp.error}"),
    )
    if erec.note:
        res.notes.append(erec.note)
    res.steps.append(erec)

    # Mechanical quote grounding & hypothesis structural validation (drops hallucinated items & counts them)
    ground_llm_graph(graph, parsed_ext, max_hypotheses=max_hypotheses, allow_hypotheses=include_hypotheses)

    # ---- Step 2: Adjudicate over the strictly tiered graph
    decide_prompt = GP.render_decide_prompt(task, inputs, graph, include_hypotheses=include_hypotheses)
    res.decision_prompt = decide_prompt
    rd_resp = call(f"{task}_graph_decide", decide_prompt, {})
    dec: ParsedGraphDecision = parse_graph_decision(task, rd_resp.text, parse_mode=parse_mode)
    drec = StepRecord(
        f"{task}_graph_decide", decide_prompt, rd_resp,
        parsed=dec.raw_obj if dec.ok else None,
        note=None if dec.ok else f"invalid:{dec.invalid_reason}",
    )
    res.steps.append(drec)

    if not dec.ok:
        # Strict parse fairness: pass raw unparseable text through so strict scoring marks it invalid (never hidden)
        res.final_text = rd_resp.text
        res.graph = {
            "mode": mode, "graph": graph.to_dict(), "diagnostics": graph.diagnostics(),
            "decision_parse_ok": False, "decision_invalid_reason": dec.invalid_reason,
            "laundering_before": None, "laundering_after": None, "confidence": None,
        }
        return {"result": res, "graph": graph, "confidence_positive": None}

    # Mechanical verification (anti-hypothesis-laundering + numeric/period grounding + symbolic consistency)
    ver = verify_graph_decision(task, inputs, graph, dec)
    res.verification = ver
    laundering_before = ver["laundering_detected"]
    active_dec = dec
    active_ver = ver
    active_raw = rd_resp.text or dec.to_paper_json(task)

    # ---- Step 3: Bounded revision loop (<= R rounds), triggered ONLY on concrete mechanical defects
    revision_rounds: list[dict[str, Any]] = []
    if do_revise and active_ver["defects"]:
        for r_idx in range(1, max_revision_rounds + 1):
            if not active_ver["defects"]:
                break
            rprompt = GP.render_revise_prompt(task, decide_prompt, active_raw, active_ver["defects"])
            rr = call(f"{task}_graph_revise_r{r_idx}", rprompt, {})
            rdec = parse_graph_decision(task, rr.text, parse_mode=parse_mode)
            res.steps.append(
                StepRecord(
                    f"{task}_graph_revise_r{r_idx}", rprompt, rr,
                    parsed=rdec.raw_obj if rdec.ok else None,
                    note=None if rdec.ok else f"invalid:{rdec.invalid_reason}",
                )
            )
            r_info: dict[str, Any] = {
                "round": r_idx, "defects_before": list(active_ver["defects"]),
                "laundering_before": active_ver["laundering_detected"], "accepted": False,
            }
            if rdec.ok:
                v2 = verify_graph_decision(task, inputs, graph, rdec)
                r_info.update(
                    defects_after=list(v2["defects"]),
                    laundering_after=v2["laundering_detected"],
                    label_before=active_dec.label,
                    label_after=rdec.label,
                    label_flipped=rdec.label != active_dec.label,
                )
                if len(v2["defects"]) < len(active_ver["defects"]):
                    active_dec = rdec
                    active_ver = v2
                    active_raw = rr.text or rdec.to_paper_json(task)
                    r_info["accepted"] = True
            revision_rounds.append(r_info)
            if not r_info["accepted"]:
                break  # stop early if revision did not strictly reduce defects

    if revision_rounds:
        last_r = revision_rounds[-1]
        res.revision = {
            "rounds": revision_rounds,
            "n_rounds": len(revision_rounds),
            "defects_before": revision_rounds[0]["defects_before"],
            "defects_after": active_ver["defects"],
            "accepted": any(r["accepted"] for r in revision_rounds),
            "label_before": dec.label,
            "label_after": active_dec.label,
            "label_flipped": active_dec.label != dec.label,
            "last_round": last_r,
        }

    res.verification = active_ver
    res.final_text = active_dec.to_paper_json(task)
    conf_pos = active_dec.confidence_positive(task)
    res.graph = {
        "mode": mode,
        "graph": graph.to_dict(),
        "diagnostics": graph.diagnostics(),
        "decision_parse_ok": True,
        "evidence_used": active_dec.evidence_used,
        "unsupported_hypotheses": active_dec.unsupported_hypotheses,
        "confidence": active_dec.confidence,
        "confidence_positive": conf_pos,
        "laundering_before": laundering_before,
        "laundering_after": active_ver["laundering_detected"],
        "citation_precision": active_ver["citation_precision"],
        "cited_tiers": active_ver["cited_tiers"],
    }
    return {"result": res, "graph": graph, "confidence_positive": conf_pos}
