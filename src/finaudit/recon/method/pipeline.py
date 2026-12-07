"""Per-example execution of the method conditions (``facts``, ``procedure``) with a bounded number of calls.

The pipeline never sees gold labels, evidence records or anything outside ``example.inputs``. It returns the final
answer as a JSON string in the paper's exact schema, so the runner parses and scores it exactly like the baseline.
"""
from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass, field
from typing import Any, Callable

from ..audit.financials import analyze_task1
from ..models.parse import _first_balanced_object, parse_output
from ..models.prompts import TASK_LABEL_KEY, render_prompt
from . import prompts as P
from .verify import check_explanation

METHODS = (
    "baseline",
    "facts",
    "procedure",
    "concepts",
    "rules",
    "graph_facts",
    "graph_hierarchy",
    "audit_graph",
    "audit_graph_ext",
    "rules_doc",
    "audit_graph_doc",
    # AuditGraph v2 (src/finaudit/recon/graph2/, docs/recon/method/AUDITGRAPH_V2.md)
    "rules_doc2", "ag2_flat_det", "ag2_flat", "ag2", "ag2_shuf",
    "ag2_guided",  # Tasks 1-2: ag2 decision with the t1/t2_guided_v1 prompt, over the frozen ag2 index (2026-12-06)
    "ag2_t3_flat", "ag2_t3", "ag2_t3_shuf",
    "ag2_t3_guided",  # ag2_t3 decision with the t3_guided_v1 prompt, over the frozen ag2_t3 index (2026-12-06)
    "ag2_t4_flat", "ag2_t4", "ag2_t4_shuf",  # Task 4 (misstatement localization) over the same finding index
    "probe_identity",  # contamination probe: name the masked company (no task label; strata only)
)
GRAPH_METHODS = ("graph_facts", "graph_hierarchy", "audit_graph", "audit_graph_ext", "audit_graph_doc")
# Document-grounded track (E-DOC): read <dataset>/doc_context.jsonl (graph/doc_context.py); bannered, never pooled
DOC_METHODS = ("rules_doc", "audit_graph_doc")
# AG2 doc track reads <dataset>/ag2_spine.jsonl; Task 3 AG2 builds its spine from the input
AG2_DOC_METHODS = ("rules_doc2", "ag2_flat_det", "ag2_flat", "ag2", "ag2_shuf", "ag2_guided")
AG2_T3_METHODS = ("ag2_t3_flat", "ag2_t3", "ag2_t3_shuf", "ag2_t3_guided",
                  "ag2_t4_flat", "ag2_t4", "ag2_t4_shuf")  # narrative-input AG2 (Tasks 3 and 4): spine built from the input
AG2_REUSE_METHODS = ("ag2_flat", "ag2_shuf", "ag2_guided", "ag2_t3_flat", "ag2_t3_shuf", "ag2_t3_guided", "ag2_t4_flat", "ag2_t4_shuf")
AUGMENTED_METHODS = ("audit_graph_ext", *DOC_METHODS, *AG2_DOC_METHODS)
ANALYSIS_MAX_CHARS = 4000


@dataclass
class MethodConfig:
    name: str = "baseline"
    votes: int = 1
    vote_temperature: float = 0.7
    revise: bool = True
    rule_hint: bool = True  # Task 3: show the deterministic rule-based suggestion to the decision step
    concept_suggestion: bool = False  # concepts: also show the concept graph's category suggestion (off = concepts only)
    # TNS-AuditGraph parameters (graph_facts / graph_hierarchy / audit_graph / audit_graph_ext)
    max_hypotheses: int = 6
    max_revision_rounds: int = 1
    evidence_augmented: bool = False
    max_context_passages: int = 3
    # AG2: run directory of the SAME model's ag2 / ag2_t3 run whose frozen index the reuse conditions decide over
    reuse_extraction_run: str | None = None

    def __post_init__(self) -> None:
        if self.name not in METHODS:
            raise ValueError(f"[method].name must be one of {METHODS}")
        if self.name in AG2_REUSE_METHODS and not self.reuse_extraction_run:
            raise ValueError(f"{self.name} needs [method].reuse_extraction_run (the same model's ag2 / ag2_t3 / ag2_t4 run directory)")
        if self.reuse_extraction_run and self.name not in AG2_REUSE_METHODS:
            raise ValueError(f"reuse_extraction_run is only valid for {AG2_REUSE_METHODS}")
        if not (1 <= int(self.votes) <= 9):
            raise ValueError("[method].votes must be 1..9")
        if not (0 <= int(self.max_revision_rounds) <= 2):
            raise ValueError("[method].max_revision_rounds must be 0..2")
        if not (1 <= int(self.max_hypotheses) <= 12):
            raise ValueError("[method].max_hypotheses must be 1..12")
        if self.name in AUGMENTED_METHODS:
            self.evidence_augmented = True
        elif self.evidence_augmented:
            raise ValueError(f"evidence_augmented=True is only permitted with [method].name in {AUGMENTED_METHODS}")
        self.votes = int(self.votes)
        self.max_hypotheses = int(self.max_hypotheses)
        self.max_revision_rounds = int(self.max_revision_rounds)
        self.max_context_passages = int(self.max_context_passages)

    def public_dict(self) -> dict[str, Any]:
        d = {"name": self.name, "votes": self.votes, "vote_temperature": self.vote_temperature, "revise": self.revise,
             "rule_hint": self.rule_hint, "template_hash": P.method_template_hash()}
        if self.name in ("rules", "rules_doc"):
            d["rules_hash"] = P.rules_template_hash()
        if self.name in DOC_METHODS:
            from ..graph.doc_context import DOC_CONTEXT_VERSION, doc_context_hash
            d.update(evidence_augmented=True, doc_context_version=DOC_CONTEXT_VERSION, doc_context_config_hash=doc_context_hash(),
                     doc_prompt_hash=doc_prompt_hash())
        if self.name in AG2_DOC_METHODS or self.name in AG2_T3_METHODS:
            from ..graph2 import AG2_VERSION, ag2_hash
            from ..task4.prompts import task4_template_hash
            d.update(ag2_version=AG2_VERSION, ag2_hash=ag2_hash(), rules_hash=P.rules_template_hash(), t4_hash=task4_template_hash(),
                     max_revision_rounds=self.max_revision_rounds, evidence_augmented=self.evidence_augmented,
                     reuse_extraction_run=self.reuse_extraction_run)
            if self.name == "ag2_t3_guided":
                from ..methods.t3_guided import template_hash as t3g_hash
                d.update(t3g_hash=t3g_hash())
            if self.name == "ag2_guided":
                from ..methods.t12_guided import template_hash as t12g_hash
                d.update(t12g_hash=t12g_hash())
        if self.name == "probe_identity":
            from ..probe.identity import probe_hash
            d.update(probe_hash=probe_hash())
        if self.name == "concepts":
            from .concept_graph import GRAPH_VERSION, graph_hash
            d.update(concept_suggestion=self.concept_suggestion, graph_version=GRAPH_VERSION, graph_hash=graph_hash())
        if self.name in GRAPH_METHODS:
            from ..graph import GRAPH_SCHEMA_VERSION, graph_template_hash
            d.update(
                graph_schema_version=GRAPH_SCHEMA_VERSION,
                graph_template_hash=graph_template_hash(),
                max_hypotheses=self.max_hypotheses,
                max_revision_rounds=self.max_revision_rounds,
                evidence_augmented=self.evidence_augmented,
                max_context_passages=self.max_context_passages if self.evidence_augmented else 0,
            )
        return d

    def max_calls_per_example(self, task: str) -> int:
        if self.name in ("baseline", "facts", "concepts", "rules", "graph_facts", "rules_doc"):
            return 1
        if self.name == "graph_hierarchy":
            return 2
        if self.name in ("ag2", "ag2_t3", "ag2_t4"):
            return 2 + self.max_revision_rounds
        if self.name == "probe_identity":
            return 1
        if self.name in AG2_DOC_METHODS or self.name in AG2_T3_METHODS:
            return 1
        if self.name in ("audit_graph", "audit_graph_ext", "audit_graph_doc"):
            return 2 + (self.max_revision_rounds if self.revise else 0)
        return 1 + self.votes + (1 if self.revise else 0)


@dataclass
class StepRecord:
    step: str
    prompt: str
    response: Any  # ModelResponse
    parsed: dict[str, Any] | None = None
    note: str | None = None


@dataclass
class MethodResult:
    final_text: str | None
    first_prompt: str
    decision_prompt: str
    steps: list[StepRecord] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)
    votes: dict[str, Any] | None = None
    verification: dict[str, Any] | None = None
    revision: dict[str, Any] | None = None
    rule_suggestion: str | None = None
    concepts: dict[str, Any] | None = None
    graph: dict[str, Any] | None = None


# A call function: (step name, prompt, overrides for the model config) -> ModelResponse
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


def suggest_category(mech: dict[str, Any] | None) -> str | None:
    """Deterministic reading of the Task 3 mechanism JSON with the guideline's boundary rules (T3-R1..R6)."""
    if not mech:
        return None
    t = lambda k: mech.get(k) is True  # noqa: E731
    area = str(mech.get("accounting_area", "")).lower()
    if area == "disclosure_or_statement_only" or mech.get("falsified_item_is_recognised_gaap_amount") is False:
        return "NARRATIVE_DISTORTION"
    if t("revenue_recognised_improperly") or area == "revenue":
        return "REVENUE_TIMING"
    if t("driven_by_earnings_target") and (area == "reserve_allowance_or_estimate" or t("timing_shift_between_periods")):
        return "EARNINGS_SMOOTHING"
    if area == "asset_capitalisation_or_impairment":
        return "EXPENSE_DEFERRAL" if t("expense_or_loss_understated_or_deferred") and not t("estimate_or_judgment_manipulated") else "ACCOUNTING_ESTIMATE"
    if area == "reserve_allowance_or_estimate" or t("estimate_or_judgment_manipulated"):
        return "ACCOUNTING_ESTIMATE"
    if t("expense_or_loss_understated_or_deferred") or area == "expense_or_cost":
        return "EXPENSE_DEFERRAL"
    return None


def concepts_task_prompt(task: str, inputs: dict[str, Any], show_suggestion: bool = False):
    """(prompt, annotation): Task 3 gets the concept-graph hint block; other tasks get the paper prompt unchanged."""
    if task != "task3":
        return render_prompt(task, inputs), None
    from ..models.prompts import TASK3_TEMPLATE
    from .concept_graph import annotate, hint_block
    text = inputs["misconduct_description"]
    ann = annotate(text)
    base = TASK3_TEMPLATE.format(input_text=text)
    block = hint_block(ann, show_suggestion)
    if not block:
        return base, ann
    head, sep, tail = base.partition("\nTask:\n")
    return head + "\n" + block + "\n" + sep + tail, ann


def _facts_prompt(inputs: dict[str, Any]) -> str:
    base = render_prompt("task1", inputs)
    block = analyze_task1(inputs).facts_block()
    head, sep, tail = base.partition("\nTask:\n")
    return head + P.facts_suffix(block) + sep + tail


def _analysis_text(rec: StepRecord) -> str:
    if rec.parsed is not None:
        return json.dumps(rec.parsed, ensure_ascii=False)[:ANALYSIS_MAX_CHARS]
    txt = (rec.response.text or "").strip()
    return (txt[:ANALYSIS_MAX_CHARS] if txt else "(analysis unavailable)")


def _vote(task: str, mc: MethodConfig, prompt: str, call: CallFn, parse_mode: str, res: MethodResult,
          tie_break: str | None = None) -> str | None:
    samples = []
    for i in range(mc.votes):
        overrides: dict[str, Any] = {}
        if mc.votes > 1:
            overrides = {"temperature": mc.vote_temperature, "seed_offset": i}
        r = call(f"{task}_decide" + (f"_v{i + 1}" if mc.votes > 1 else ""), prompt, overrides)
        p = parse_output(task, r.text, parse_mode)
        res.steps.append(StepRecord(f"{task}_decide" + (f"_v{i + 1}" if mc.votes > 1 else ""), prompt, r,
                                    parsed=p.obj if p.ok else None, note=None if p.ok else f"invalid:{p.invalid_reason}"))
        samples.append((r, p))
    valid = [(r, p) for r, p in samples if p.ok]
    if mc.votes == 1:
        return samples[0][0].text
    if not valid:
        res.votes = {"n": mc.votes, "n_valid": 0, "counts": {}}
        res.notes.append("all vote samples invalid; first raw sample kept as the final answer")
        return samples[0][0].text
    counts = Counter(json.dumps(p.label) for _, p in valid)
    top = max(counts.values())
    tied = [k for k, v in counts.items() if v == top]
    winner = None
    if len(tied) > 1 and tie_break is not None and json.dumps(tie_break) in tied:
        winner = json.dumps(tie_break)
    if winner is None:
        winner = next(json.dumps(p.label) for _, p in valid if json.dumps(p.label) in tied)  # first valid sample among tied
    label = json.loads(winner)
    expl = next(p.explanation for _, p in valid if json.dumps(p.label) == winner)
    res.votes = {"n": mc.votes, "n_valid": len(valid), "counts": {k: v for k, v in counts.items()}, "winner": label,
                 "tie": len(tied) > 1}
    return json.dumps({TASK_LABEL_KEY[task]: label, "explanation": expl}, ensure_ascii=False)


DOC_PROMPT_NOTE = (
    "The extra context below comes only from the same original filing (no later filings, no SEC or restatement documents). "
    "Use it to cross-check the input above. A routine disclosure or an unflagged check is not evidence either way; "
    "decide on what the input claims and whether the filing itself contradicts or omits something material.\n\n"
)


def rules_doc_prompt(task: str, inputs: dict[str, Any], doc_context: dict[str, Any]) -> str:
    """``rules`` prompt + the document-grounded context block, placed before the output schema line."""
    from ..graph.doc_context import render_doc_block
    base = P.rules_prompt(task, render_prompt(task, inputs))
    marker = "Return your answer as valid JSON"
    head, sep, tail = base.partition(marker)
    if not sep:
        raise ValueError("paper prompt lacks the output-schema line")
    return f"{head}\n{DOC_PROMPT_NOTE}{render_doc_block(doc_context)}\n\n{sep}{tail}"


def doc_prompt_hash() -> str:
    from ..util import hash_obj
    return hash_obj({"note": DOC_PROMPT_NOTE, "fn": "rules_doc_prompt/v1"})


def run_method(
    mc: MethodConfig,
    task: str,
    inputs: dict[str, Any],
    call: CallFn,
    parse_mode: str = "strict",
    *,
    extra_passages: list[dict[str, Any]] | None = None,
    doc_context: dict[str, Any] | None = None,
    example_id: str | None = None,
    ag2_spine: dict[str, Any] | None = None,
    frozen_index_text: str | None = None,
    probe_issuer: str | None = None,
) -> MethodResult:
    if mc.name == "probe_identity":
        from ..probe.identity import parse_probe, recognized, render_probe
        if not probe_issuer:
            raise ValueError("probe_identity needs the case's issuer name (scoring only; never shown to the model)")
        prompt, n_masked = render_probe(task, inputs, probe_issuer)
        res = MethodResult(None, prompt, prompt)
        r = call(f"{task}_probe_identity", prompt, {})
        res.steps.append(StepRecord(f"{task}_probe_identity", prompt, r))
        ans = parse_probe(r.text)
        res.graph = {"probe": {"parsed": ans is not None, "answer_company": (ans or {}).get("company"),
                               "answer_fiscal_year": (ans or {}).get("fiscal_year"), "confidence": (ans or {}).get("confidence"),
                               "n_masked": n_masked, "issuer": probe_issuer,
                               "recognized": recognized((ans or {}).get("company"), probe_issuer)}}
        res.final_text = None  # no task answer: the run is never scored as a task condition
        res.notes.append("probe run: not a task condition; used only for recognized / not-recognized strata")
        return res
    if mc.name in AG2_DOC_METHODS or mc.name in AG2_T3_METHODS:
        from ..graph2.pipeline import run_ag2
        out = run_ag2(mc.name, task, inputs, call, example_id=example_id or "unknown", spine_row=ag2_spine,
                      frozen_index_text=frozen_index_text, parse_mode=parse_mode,
                      max_repair_rounds=mc.max_revision_rounds if mc.revise else 0)
        return out["result"]
    if mc.name in DOC_METHODS:
        if doc_context is None:
            raise ValueError(f"{mc.name} needs the example's doc_context (scripts/recon/data/build_doc_context.py)")
        from ..graph.doc_context import to_extra_passages
        if mc.name == "rules_doc":
            prompt = rules_doc_prompt(task, inputs, doc_context)
            res = MethodResult(None, prompt, prompt)
            r = call(f"{task}_rules_doc", prompt, {})
            res.steps.append(StepRecord(f"{task}_rules_doc", prompt, r))
            res.final_text = r.text
            return res
        extra_passages = to_extra_passages(doc_context)
    if mc.name in GRAPH_METHODS:
        from ..graph.pipeline import run_audit_graph
        out = run_audit_graph(
            mc.name, task, inputs, call, parse_mode=parse_mode,
            max_hypotheses=mc.max_hypotheses, max_revision_rounds=mc.max_revision_rounds,
            revise=mc.revise, extra_passages=extra_passages, evidence_augmented=mc.evidence_augmented,
        )
        return out["result"]
    if mc.name == "baseline":
        prompt = render_prompt(task, inputs)
        res = MethodResult(None, prompt, prompt)
        r = call(f"{task}_baseline", prompt, {})
        res.steps.append(StepRecord(f"{task}_baseline", prompt, r))
        res.final_text = r.text
        return res
    if mc.name == "facts":
        prompt = _facts_prompt(inputs) if task == "task1" else render_prompt(task, inputs)
        res = MethodResult(None, prompt, prompt)
        r = call(f"{task}_facts", prompt, {})
        res.steps.append(StepRecord(f"{task}_facts", prompt, r))
        res.final_text = r.text
        if task != "task1":
            res.notes.append("facts condition is identical to the baseline for tasks 2 and 3 (no structured financials)")
        return res
    if mc.name == "rules":
        prompt = P.rules_prompt(task, render_prompt(task, inputs))
        res = MethodResult(None, prompt, prompt)
        r = call(f"{task}_rules", prompt, {})
        res.steps.append(StepRecord(f"{task}_rules", prompt, r))
        res.final_text = r.text
        return res
    if mc.name == "concepts":
        prompt, ann = concepts_task_prompt(task, inputs, mc.concept_suggestion)
        res = MethodResult(None, prompt, prompt)
        r = call(f"{task}_concepts", prompt, {})
        res.steps.append(StepRecord(f"{task}_concepts", prompt, r))
        res.final_text = r.text
        if ann is None:
            res.notes.append("concepts condition is identical to the baseline for tasks 1 and 2 (Task 3 only)")
        else:
            res.concepts = ann.public()
            res.rule_suggestion = ann.suggestion
        return res
    # ---------------------------------------------------------------- procedure
    hint_label = None
    if task == "task1":
        facts = analyze_task1(inputs).facts_block()
        f = P.t1_fields(inputs, facts)
        a_prompt = P.render("t1_analyze", **f)
    elif task == "task2":
        a_prompt = P.render("t2_analyze", passage=inputs["passage"])
    else:
        a_prompt = P.render("t3_analyze", text=inputs["misconduct_description"])
    res = MethodResult(None, a_prompt, "")
    ra = call(f"{task}_analyze", a_prompt, {})
    arec = StepRecord(f"{task}_analyze", a_prompt, ra, parsed=_loose_json(ra.text))
    if arec.parsed is None:
        arec.note = "analysis not parseable as JSON; raw text passed on" if ra.text else f"analysis call failed: {ra.error}"
        res.notes.append(arec.note)
    res.steps.append(arec)
    analysis = _analysis_text(arec)
    if task == "task1":
        d_prompt = P.render("t1_decide", analysis=analysis, **f)
    elif task == "task2":
        d_prompt = P.render("t2_decide", passage=inputs["passage"], analysis=analysis)
    else:
        hint_label = suggest_category(arec.parsed)
        res.rule_suggestion = hint_label
        hint = (f"A rule-based reading of this mechanism analysis suggests {hint_label}; follow it unless the narrative clearly "
                "contradicts it." if (mc.rule_hint and hint_label) else "")
        d_prompt = P.t3_decide(inputs["misconduct_description"], analysis, hint)
    res.decision_prompt = d_prompt
    final = _vote(task, mc, d_prompt, call, parse_mode, res, tie_break=hint_label)
    res.final_text = final
    parsed = parse_output(task, final, parse_mode)
    if parsed.ok:
        v = check_explanation(task, inputs, parsed.label, parsed.explanation)
        res.verification = v
        if v["defects"] and mc.revise:
            rprompt = P.render("revise", defects="\n".join(f"- {d}" for d in v["defects"]), task_prompt=d_prompt, answer=final)
            rr = call(f"{task}_revise", rprompt, {})
            rp = parse_output(task, rr.text, parse_mode)
            res.steps.append(StepRecord(f"{task}_revise", rprompt, rr, parsed=rp.obj if rp.ok else None,
                                        note=None if rp.ok else f"invalid:{rp.invalid_reason}"))
            info: dict[str, Any] = {"defects_before": v["defects"], "accepted": False}
            if rp.ok:
                v2 = check_explanation(task, inputs, rp.label, rp.explanation)
                info.update(defects_after=v2["defects"], label_before=parsed.label, label_after=rp.label,
                            label_flipped=rp.label != parsed.label)
                if len(v2["defects"]) < len(v["defects"]):
                    res.final_text = rr.text
                    res.verification = v2
                    info["accepted"] = True
            res.revision = info
    return res
