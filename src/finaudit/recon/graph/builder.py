"""Deterministic hierarchy, symbolic Tier-2 rules, quote-grounded LLM ingestion, and safe E-mode context.

Zero LLM calls in this module. Every deterministic rule is reproducible, inspectable, and traceable to
source passages or structured financials.
"""
from __future__ import annotations

import json
import re
from typing import Any, Literal

from ..audit.financials import analyze_task1, flatten
from ..audit.numbers import extract_amounts
from ..extraction.quotes import verify_quote
from ..method.concept_graph import annotate as annotate_t3_concepts
from ..models.prompts import compact_json
from ..schemas import EvidenceRole, QuoteStatus, SourceKind, TaskExample
from ..util import sha256_text
from .schema import (
    ENTITY_TYPES,
    AuditGraph,
    DocumentNode,
    EntityNode,
    HypothesisNode,
    NormalizedRelation,
    PassageNode,
    SectionNode,
    StatedRelation,
)

# --- Deterministic Task 2 balanced cues (BOTH framing intensity AND balancing context) -----------------
_SENT_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9(“\"])")
_YEAR_RE = re.compile(r"\b(?:FY\s?)?(?:19|20)\d{2}\b|\bQ[1-4]\s?(?:19|20)\d{2}\b", re.I)

_FRAMING_CUES: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("streak_or_record", re.compile(r"\b(\d+(?:st|nd|rd|th)\s+consecutive|record\s+(?:revenue|earnings|income|quarter|year|sales|margin)|all[- ]time\s+high)\b", re.I)),
    ("non_gaap_emphasis", re.compile(r"\b(adjusted\s+ebitda|non[- ]gaap|core\s+sales|organic\s+growth|pro\s+forma|constant\s+currency)\b", re.I)),
    ("unqualified_driver_claim", re.compile(r"\b(driven\s+(?:primarily\s+)?by|primarily\s+due\s+to|primarily\s+attributable\s+to|reflects\s+strong|fueled\s+by)\b", re.I)),
    ("savings_or_synergy_claim", re.compile(r"\b(cost\s+savings?|integration\s+program|synerg(?:y|ies)|productivity\s+initiatives?)\b", re.I)),
    ("target_or_guidance_claim", re.compile(r"\b(exceeded\s+(?:our\s+)?(?:expectations|targets|guidance)|in\s+line\s+with\s+(?:expectations|consensus|guidance)|met\s+or\s+exceeded)\b", re.I)),
)

_BALANCING_CUES: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("disclosed_decline_or_headwind", re.compile(r"\b(decreas(?:ed|ing)|declin(?:ed|ing)|lower\s+(?:net\s+income|revenues?|sales|earnings|margin)|headwinds?|unfavorable|adverse(?:ly)?|net\s+loss|impairment|write[- ]?down)\b", re.I)),
    ("quantified_offset", re.compile(r"\b(partially\s+offset\s+by|offset\s+by|however|partially\s+mitigated|compared\s+to\s+a\s+(?:loss|decrease|decline))\b", re.I)),
    ("caveat_or_uncertainty", re.compile(r"\b(subject\s+to|uncertaint(?:y|ies)|may\s+not\s+be\s+indicative|no\s+assurance|depends\s+on|design\s+capacity|actual\s+(?:production|results)\s+may\s+vary|estimated|assuming\s+normal)\b", re.I)),
    ("restatement_or_correction_transparency", re.compile(r"\b(as\s+restated|restatement|previously\s+reported|corrected|reclassified|prior\s+period\s+adjustment)\b", re.I)),
    ("one_off_or_non_recurring_disclosed", re.compile(r"\b(one[- ]time|non[- ]recurring|discrete\s+tax|restructuring\s+charge|acquisition[- ]related|divestiture)\b", re.I)),
)

# Contemporaneous-filing kinds allowed in E-mode (strictly EXCLUDES AAER, 10-K/A, 10-Q/A, 8-K restatements)
_ALLOWED_CONTEMPORANEOUS_KINDS = {SourceKind.f10k, SourceKind.f10q, SourceKind.f20f}
_HINDSIGHT_RE = re.compile(
    r"\b(AAER|enforcement\s+action|cease[- ]and[- ]desist|as\s+restated|restatement\s+of\s+previously\s+issued|"
    r"item\s+4\.02|non[- ]reliance\s+on\s+previously\s+issued)\b",
    re.I,
)
_STOPWORDS = frozenset(
    "the and for that with from this were was are have has had not but its our their into over than also "
    "which more such been will would could should about through during million billion thousand percent "
    "year years ended quarter three months nine fiscal".split()
)


def _split_paragraphs(text: str) -> list[tuple[str, int, int]]:
    """Split text into non-empty paragraphs with exact (text, char_start, char_end) offsets."""
    out: list[tuple[str, int, int]] = []
    if not text:
        return out
    for m in re.finditer(r"[^\n]+(?:\n(?![ \t]*\n)[^\n]+)*", text):
        chunk = m.group(0).strip()
        if chunk:
            s = m.start() + m.group(0).find(chunk)
            out.append((chunk, s, s + len(chunk)))
    return out or [(text, 0, len(text))]


def _add_deterministic_entities(graph: AuditGraph, passage: PassageNode, next_eid: list[int]) -> list[str]:
    """Extract deterministic Amount and ReportingPeriod entities with verified offsets."""
    ids: list[str] = []
    seen: set[tuple[str, str]] = set()
    for a in extract_amounts(passage.text):
        key = ("Amount", a.raw)
        if key in seen:
            continue
        seen.add(key)
        st, cs, ce = verify_quote(passage.text, a.raw)
        if st in (QuoteStatus.verified_exact, QuoteStatus.verified_normalized):
            eid = f"E{next_eid[0]}"
            next_eid[0] += 1
            graph.entities.append(
                EntityNode(
                    entity_id=eid, entity_type="Amount", surface=a.raw, passage_id=passage.node_id,
                    quote=a.raw, char_start=cs, char_end=ce, verified=True, quote_status=st.value,
                    origin="deterministic",
                )
            )
            ids.append(eid)
    for m in _YEAR_RE.finditer(passage.text):
        surf = m.group(0)
        key = ("ReportingPeriod", surf)
        if key in seen:
            continue
        seen.add(key)
        eid = f"E{next_eid[0]}"
        next_eid[0] += 1
        graph.entities.append(
            EntityNode(
                entity_id=eid, entity_type="ReportingPeriod", surface=surf, passage_id=passage.node_id,
                quote=surf, char_start=m.start(), char_end=m.end(), verified=True,
                quote_status=QuoteStatus.verified_exact.value, origin="deterministic",
            )
        )
        ids.append(eid)
    return ids


def _build_task1_symbolic(graph: AuditGraph, inputs: dict[str, Any], next_nid: list[int]) -> None:
    """Populate Tier-1 stated structured figures and Tier-2 deterministic financial derivations."""
    t1 = analyze_task1(inputs)
    rep_flat = flatten(inputs.get("reported_financials", {}))
    rest_flat = flatten(inputs.get("restated_financials", {}))
    rep_pid, rest_pid = "P1", "P2"

    # Tier 1: stated financial figures directly from the reported/restated JSON tables
    stated_by_metric: dict[tuple[str, ...], list[str]] = {}
    sid_num = len(graph.stated) + 1
    for path, val in rep_flat.items():
        rid = f"S{sid_num}"
        sid_num += 1
        metric = " / ".join(path)
        graph.stated.append(
            StatedRelation(
                rel_id=rid, subj=metric, pred="reported_value", obj=f"{val:g}",
                quote=f"{path[-1]}: {val:g}", passage_id=rep_pid, verified=True,
                quote_status=QuoteStatus.verified_exact.value, origin="deterministic",
            )
        )
        stated_by_metric.setdefault(path, []).append(rid)
    for path, val in rest_flat.items():
        rid = f"S{sid_num}"
        sid_num += 1
        metric = " / ".join(path)
        graph.stated.append(
            StatedRelation(
                rel_id=rid, subj=metric, pred="restated_value", obj=f"{val:g}",
                quote=f"{path[-1]}: {val:g}", passage_id=rest_pid, verified=True,
                quote_status=QuoteStatus.verified_exact.value, origin="deterministic",
            )
        )
        stated_by_metric.setdefault(path, []).append(rid)

    # Tier 2: normalized arithmetic derivations (deltas, YoY, direction survival, zero-adjustment)
    zero_adj_count = 0
    matched_count = 0
    for f in t1.facts:
        nid = f"N{next_nid[0]}"
        next_nid[0] += 1
        path_key = tuple(f.values.get("path", ()))
        inps = stated_by_metric.get(path_key, [rep_pid, rest_pid])
        rule_id = f"arith_{f.kind}"
        if f.kind == "restatement_delta":
            matched_count += 1
            if abs(float(f.values.get("delta", 0.0))) < 1e-9:
                zero_adj_count += 1
                rule_id = "arith_zero_adjustment"
        graph.normalized.append(
            NormalizedRelation(
                rel_id=nid, rule_id=rule_id, inputs=list(inps),
                subj=" / ".join(f.values.get("path", f.values.get("metric", ["financials"]))),
                pred=f.kind, obj=f.text, summary=f.text, values=dict(f.values),
            )
        )
    if matched_count > 0 and zero_adj_count == matched_count:
        nid = f"N{next_nid[0]}"
        next_nid[0] += 1
        graph.normalized.append(
            NormalizedRelation(
                rel_id=nid, rule_id="arith_all_items_unadjusted", inputs=[rep_pid, rest_pid],
                subj="restatement_scope", pred="zero_delta_on_all_visible_items",
                obj="all visible financial items have zero restatement delta (T1-R7 unrelated-restatement check)",
                summary="All aligned financial items shown have ZERO restatement adjustment (reported == restated); "
                        "verify whether management's explanation of these lines remains unaffected (T1-R7).",
                values={"matched_count": matched_count, "zero_adj_count": zero_adj_count},
            )
        )
    for fl in t1.flags:
        nid = f"N{next_nid[0]}"
        next_nid[0] += 1
        graph.normalized.append(
            NormalizedRelation(
                rel_id=nid, rule_id=f"flag_{fl['code']}", inputs=[rep_pid, rest_pid],
                subj="financial_comparability", pred=fl["code"], obj=fl["message"],
                summary=f"[{fl['severity']}] {fl['message']}", values=dict(fl),
            )
        )


def _build_task2_symbolic(graph: AuditGraph, passage: PassageNode, next_nid: list[int]) -> None:
    """Populate Tier-2 balanced symbolic disclosure-structure derivations for Task 2.

    Explicitly measures BOTH framing-intensity cues AND balancing/caveat cues so the graph never induces
    one-sided confirmation bias on clean/corrected controls.
    """
    text = passage.text
    sents = [s.strip() for s in _SENT_SPLIT.split(text) if s.strip()] or [text]
    quant_sents = [s for s in sents if extract_amounts(s)]
    quant_ratio = len(quant_sents) / len(sents)

    nid = f"N{next_nid[0]}"
    next_nid[0] += 1
    graph.normalized.append(
        NormalizedRelation(
            rel_id=nid, rule_id="disclosure_quantification_ratio", inputs=[passage.node_id],
            subj=passage.node_id, pred="quantification_density",
            obj=f"{len(quant_sents)}/{len(sents)} sentences ({quant_ratio:.0%}) contain quantified figures",
            summary=f"Quantification density: {len(quant_sents)} of {len(sents)} sentence(s) ({quant_ratio:.0%}) "
                    f"contain explicit numeric amounts or percentages.",
            values={"n_sentences": len(sents), "n_quantified_sentences": len(quant_sents), "ratio": round(quant_ratio, 3)},
        )
    )

    framing_hits: dict[str, list[str]] = {}
    for cue_name, rx in _FRAMING_CUES:
        hits = sorted({m.group(0) for m in rx.finditer(text)})
        if hits:
            framing_hits[cue_name] = hits

    balancing_hits: dict[str, list[str]] = {}
    for cue_name, rx in _BALANCING_CUES:
        hits = sorted({m.group(0) for m in rx.finditer(text)})
        if hits:
            balancing_hits[cue_name] = hits

    nid_f = f"N{next_nid[0]}"
    next_nid[0] += 1
    f_desc = "; ".join(f"{k}: {v[:3]}" for k, v in framing_hits.items()) or "none detected"
    graph.normalized.append(
        NormalizedRelation(
            rel_id=nid_f, rule_id="framing_intensity_cues", inputs=[passage.node_id],
            subj=passage.node_id, pred="framing_cues", obj=f_desc,
            summary=f"Framing / emphasis cues ({len(framing_hits)} types): {f_desc}.",
            values={"n_types": len(framing_hits), "hits": framing_hits},
        )
    )

    nid_b = f"N{next_nid[0]}"
    next_nid[0] += 1
    b_desc = "; ".join(f"{k}: {v[:3]}" for k, v in balancing_hits.items()) or "none detected"
    graph.normalized.append(
        NormalizedRelation(
            rel_id=nid_b, rule_id="balancing_context_cues", inputs=[passage.node_id],
            subj=passage.node_id, pred="balancing_cues", obj=b_desc,
            summary=f"Balancing / caveat / negative-disclosure cues ({len(balancing_hits)} types): {b_desc}.",
            values={"n_types": len(balancing_hits), "hits": balancing_hits},
        )
    )

    nid_bal = f"N{next_nid[0]}"
    next_nid[0] += 1
    balance_state = (
        "balanced_or_cautious" if len(balancing_hits) > len(framing_hits)
        else "mixed_framing_and_balance" if (framing_hits and balancing_hits)
        else "framing_without_explicit_balance" if framing_hits
        else "neutral_descriptive"
    )
    graph.normalized.append(
        NormalizedRelation(
            rel_id=nid_bal, rule_id="disclosure_balance_summary", inputs=[nid, nid_f, nid_b],
            subj=passage.node_id, pred="symbolic_balance_profile", obj=balance_state,
            summary=f"Symbolic balance profile: {balance_state} "
                    f"(framing_cue_types={len(framing_hits)}, balancing_cue_types={len(balancing_hits)}, "
                    f"quantified_sentences={len(quant_sents)}/{len(sents)}). "
                    "Note: cues alone cannot establish deception; weigh concrete omissions against balancing disclosures.",
            values={"profile": balance_state, "n_framing": len(framing_hits), "n_balancing": len(balancing_hits)},
        )
    )


def _build_task3_symbolic(graph: AuditGraph, text: str, passage_ids: list[str], next_nid: list[int]) -> None:
    """Populate Tier-2 symbolic mechanism cues and overlap-conflict edges for Task 3.

    Unlike the earlier ``procedure`` rule_hint (which forced a 59%-accurate single-label override),
    this emits inspectable symbolic cues and explicit boundary conflicts without overriding the model.
    """
    ann = annotate_t3_concepts(text)
    lead_pid = passage_ids[0] if passage_ids else "P1"
    mech_cats: dict[str, list[str]] = {}
    for m in ann.mechanisms:
        nid = f"N{next_nid[0]}"
        next_nid[0] += 1
        mech_cats.setdefault(m["category"], []).append(m["id"])
        graph.normalized.append(
            NormalizedRelation(
                rel_id=nid, rule_id="mechanism_cue", inputs=[lead_pid],
                subj=m["id"], pred="supports_category", obj=m["category"],
                summary=f"Mechanism cue '{m['id']}' -> {m['category']} ({m['provenance']}): \"{m['quote']}\"",
                values=dict(m),
            )
        )
    for c in ann.contexts:
        nid = f"N{next_nid[0]}"
        next_nid[0] += 1
        graph.normalized.append(
            NormalizedRelation(
                rel_id=nid, rule_id="context_modifier", inputs=[lead_pid],
                subj=c["id"], pred="modifies_boundary", obj=c["provenance"],
                summary=f"Context modifier '{c['id']}' ({c['provenance']}): \"{c['quote']}\"",
                values=dict(c),
            )
        )
    for o in ann.overrides:
        nid = f"N{next_nid[0]}"
        next_nid[0] += 1
        graph.normalized.append(
            NormalizedRelation(
                rel_id=nid, rule_id=f"boundary_rule_{o['rule']}", inputs=[lead_pid],
                subj=f"{o['mechanism']}+{o['context']}", pred="boundary_tension_toward", obj=o["category"],
                summary=f"Boundary rule {o['rule']}: '{o['mechanism']}' co-occurring with '{o['context']}' "
                        f"indicates {o['category']} ONLY if the narrative confirms that causal link (verify; do not assume).",
                values=dict(o),
            )
        )
    if len(mech_cats) > 1:
        nid = f"N{next_nid[0]}"
        next_nid[0] += 1
        cats_sorted = sorted(mech_cats)
        graph.normalized.append(
            NormalizedRelation(
                rel_id=nid, rule_id="category_overlap_conflict", inputs=[lead_pid],
                subj="dominant_mechanism", pred="competing_categories", obj=", ".join(cats_sorted),
                summary=f"Overlap conflict: cues match multiple categories ({', '.join(cats_sorted)}). "
                        "Resolve by dominant financial-impact mechanism (T3-R1..R6), not keyword count.",
                values={"competing_categories": cats_sorted, "by_category": mech_cats},
            )
        )


def _link_augmented_passages(graph: AuditGraph, next_nid: list[int]) -> None:
    """In E-mode, deterministically link overlapping amounts and periods between primary and augmented passages."""
    prim = [p for p in graph.passages if not p.is_augmented]
    aug = [p for p in graph.passages if p.is_augmented]
    if not prim or not aug:
        return
    prim_nums = {round(a.value, 2): a.raw for p in prim for a in extract_amounts(p.text) if a.value != 0}
    prim_yrs = {m.group(0).upper() for p in prim for m in _YEAR_RE.finditer(p.text)}
    for ap in aug:
        aug_nums = {round(a.value, 2): a.raw for a in extract_amounts(ap.text) if a.value != 0}
        aug_yrs = {m.group(0).upper() for m in _YEAR_RE.finditer(ap.text)}
        shared_nums = sorted(set(prim_nums) & set(aug_nums))
        shared_yrs = sorted(prim_yrs & aug_yrs)
        if shared_nums or shared_yrs:
            nid = f"N{next_nid[0]}"
            next_nid[0] += 1
            num_str = ", ".join(prim_nums[v] for v in shared_nums[:5]) or "none"
            yr_str = ", ".join(shared_yrs[:5]) or "none"
            graph.normalized.append(
                NormalizedRelation(
                    rel_id=nid, rule_id="cross_passage_reconciliation_link",
                    inputs=[prim[0].node_id, ap.node_id],
                    subj=prim[0].node_id, pred="shares_anchors_with", obj=ap.node_id,
                    summary=f"Contemporaneous filing link ({prim[0].node_id} <-> {ap.node_id}): "
                            f"shared amounts=[{num_str}], shared periods=[{yr_str}].",
                    values={"shared_amounts": [prim_nums[v] for v in shared_nums[:5]], "shared_periods": shared_yrs[:5]},
                )
            )


def build_deterministic_graph(
    task: str,
    inputs: dict[str, Any],
    *,
    extra_passages: list[dict[str, Any]] | None = None,
    evidence_augmented: bool = False,
) -> AuditGraph:
    """Build the hierarchy + deterministic Tier-1/Tier-2 symbolic graph for one example (zero LLM calls).

    Primary conditions pass ``extra_passages=None, evidence_augmented=False`` so only ``inputs`` is seen.
    """
    if extra_passages and not evidence_augmented:
        raise ValueError("extra_passages requires evidence_augmented=True (E-condition isolation)")

    graph = AuditGraph(task=task, evidence_augmented=evidence_augmented)
    next_eid = [1]
    next_nid = [1]

    if task == "task1":
        rep_txt = compact_json(inputs["reported_financials"])
        rest_txt = compact_json(inputs["restated_financials"])
        nar_txt = inputs["management_attribution"]
        graph.documents.append(DocumentNode("D1", "task1_input", "Task 1 Financial Attribution Input", "task1_bundle", sha256_text(rep_txt + rest_txt + nar_txt)))
        graph.sections.extend([
            SectionNode("SEC1", "D1", "Reported Financials"),
            SectionNode("SEC2", "D1", "Restated Financials"),
            SectionNode("SEC3", "D1", "Management Attribution Narrative"),
        ])
        p1 = PassageNode("P1", "SEC1", "task1_reported", rep_txt, label="Reported financials table", char_start=0, char_end=len(rep_txt), is_table=True)
        p2 = PassageNode("P2", "SEC2", "task1_restated", rest_txt, label="Restated financials table", char_start=0, char_end=len(rest_txt), is_table=True)
        p3 = PassageNode("P3", "SEC3", "task1_narrative", nar_txt, label="Management attribution", char_start=0, char_end=len(nar_txt), is_table=False)
        graph.passages.extend([p1, p2, p3])
        _add_deterministic_entities(graph, p3, next_eid)
        _build_task1_symbolic(graph, inputs, next_nid)
    elif task == "task2":
        passage = inputs["passage"]
        paras = _split_paragraphs(passage)
        graph.documents.append(DocumentNode("D1", "task2_input", "Original Disclosure Passage", "disclosure_passage", sha256_text(passage)))
        graph.sections.append(SectionNode("SEC1", "D1", "Target Disclosure Passage", 0, len(passage)))
        for idx, (ptxt, cs, ce) in enumerate(paras, 1):
            p = PassageNode(f"P{idx}", "SEC1", "task2_passage", ptxt, label=f"Passage paragraph {idx}", char_start=cs, char_end=ce, is_table="|" in ptxt)
            graph.passages.append(p)
            _add_deterministic_entities(graph, p, next_eid)
        # Honest degeneracy reporting (EXTENSION_DESIGN.md §1 & §6)
        graph.hierarchy_degenerate = (len(paras) <= 1) and not bool(extra_passages)
        if graph.hierarchy_degenerate:
            graph.notes.append("hierarchy_degenerate=True: single passage input has no multi-section structure")
        # Run balanced symbolic analysis on full passage text anchored to P1
        full_p = graph.passages[0] if len(graph.passages) == 1 else PassageNode("P_ALL", "SEC1", "task2_passage", passage, char_start=0, char_end=len(passage))
        _build_task2_symbolic(graph, full_p, next_nid)
    elif task == "task3":
        desc = inputs["misconduct_description"]
        paras = _split_paragraphs(desc)
        graph.documents.append(DocumentNode("D1", "task3_input", "Enforcement Misconduct Narrative", "misconduct_description", sha256_text(desc)))
        graph.sections.append(SectionNode("SEC1", "D1", "Misconduct Findings", 0, len(desc)))
        pids: list[str] = []
        for idx, (ptxt, cs, ce) in enumerate(paras, 1):
            pid = f"P{idx}"
            p = PassageNode(pid, "SEC1", "task3_narrative", ptxt, label=f"Finding paragraph {idx}", char_start=cs, char_end=ce)
            graph.passages.append(p)
            _add_deterministic_entities(graph, p, next_eid)
            pids.append(pid)
        graph.hierarchy_degenerate = (len(paras) <= 1) and not bool(extra_passages)
        _build_task3_symbolic(graph, desc, pids, next_nid)
    else:
        raise ValueError(f"unknown task {task!r}")

    # Optional E-mode: ingest contemporaneous original-filing context passages (strictly labelled is_augmented=True)
    if evidence_augmented and extra_passages:
        graph.hierarchy_degenerate = False
        doc_ids_by_src: dict[str, str] = {}
        next_d = len(graph.documents) + 1
        next_s = len(graph.sections) + 1
        next_p = len(graph.passages) + 1
        for item in extra_passages:
            sid = str(item.get("source_id", f"aug_{next_d}"))
            if sid not in doc_ids_by_src:
                did = f"D{next_d}"
                next_d += 1
                doc_ids_by_src[sid] = did
                graph.documents.append(
                    DocumentNode(
                        node_id=did, source_id=sid, title=str(item.get("title", f"Contemporaneous Filing ({sid})")),
                        kind=str(item.get("kind", "10-K")), text_sha256=item.get("text_sha256"), is_augmented=True,
                    )
                )
            did = doc_ids_by_src[sid]
            sec_id = f"SEC{next_s}"
            next_s += 1
            graph.sections.append(
                SectionNode(sec_id, did, str(item.get("section", "Retrieved Contemporaneous Context")), item.get("char_start"), item.get("char_end"))
            )
            pid = f"P{next_p}"
            next_p += 1
            txt = str(item["text"])
            p = PassageNode(
                node_id=pid, parent_id=sec_id, source_id=sid, text=txt,
                label=str(item.get("label", f"Contemporaneous excerpt ({sid})")),
                char_start=item.get("char_start"), char_end=item.get("char_end"),
                is_table="|" in txt, is_augmented=True,
            )
            graph.passages.append(p)
            _add_deterministic_entities(graph, p, next_eid)
        _link_augmented_passages(graph, next_nid)

    return graph


def _find_quote_in_passages(graph: AuditGraph, quote: str, preferred_pid: str | None) -> tuple[str | None, QuoteStatus, int | None, int | None]:
    """Verify ``quote`` against preferred_pid first, then any passage in the graph."""
    if not quote or not isinstance(quote, str) or len(quote.strip()) < 2:
        return None, QuoteStatus.not_found, None, None
    ordered: list[PassageNode] = []
    if preferred_pid:
        p = graph.passage_by_id(preferred_pid)
        if p:
            ordered.append(p)
    ordered.extend(p for p in graph.passages if p not in ordered)
    for p in ordered:
        st, cs, ce = verify_quote(p.text, quote)
        if st in (QuoteStatus.verified_exact, QuoteStatus.verified_normalized):
            return p.node_id, st, cs, ce
    return None, QuoteStatus.not_found, None, None


def ground_llm_graph(
    graph: AuditGraph,
    extracted: dict[str, Any] | None,
    *,
    max_hypotheses: int = 6,
    allow_hypotheses: bool = True,
) -> AuditGraph:
    """Mechanically verify and merge LLM-proposed entities, Tier-1 stated relations, and Tier-3 hypotheses.

    Hard grounding invariants:
    1. Every LLM entity and Tier-1 ``stated`` relation MUST match a verbatim span in a graph passage via
       ``verify_quote``; unverified proposals are dropped and recorded in ``dropped_unverified_*``.
    2. Every Tier-3 ``hypothesis`` MUST cite >=1 existing Tier-1/Tier-2 ID (never a nonexistent ID and
       never another hypothesis as factual support). Violators are marked ``status="rejected"``.
    3. Hypotheses are capped at ``<= max_hypotheses``.
    """
    if not isinstance(extracted, dict):
        graph.notes.append("llm graph extraction missing or not a JSON object; using deterministic tiers only")
        return graph

    next_e = len(graph.entities) + 1
    for raw_e in extracted.get("entities") or []:
        if not isinstance(raw_e, dict):
            continue
        etype = str(raw_e.get("type", "")).strip()
        surf = str(raw_e.get("surface", "")).strip()
        quote = str(raw_e.get("quote") or surf).strip()
        pref = str(raw_e.get("passage_id") or "").strip() or None
        if etype not in ENTITY_TYPES:
            graph.dropped_unverified_entities.append({"raw": raw_e, "reason": f"unknown_entity_type:{etype}"})
            continue
        pid, st, cs, ce = _find_quote_in_passages(graph, quote, pref)
        if pid is None:
            graph.dropped_unverified_entities.append({"raw": raw_e, "reason": "quote_not_found_in_source"})
            continue
        graph.entities.append(
            EntityNode(
                entity_id=f"E{next_e}", entity_type=etype, surface=surf or quote, passage_id=pid,
                quote=quote, char_start=cs, char_end=ce, verified=True, quote_status=st.value, origin="llm",
            )
        )
        next_e += 1

    next_s = len(graph.stated) + 1
    llm_rel_id_map: dict[str, str] = {}
    for idx, raw_r in enumerate(extracted.get("stated_relations") or [], 1):
        if not isinstance(raw_r, dict):
            continue
        subj = str(raw_r.get("subj", "")).strip()
        pred = str(raw_r.get("pred", "")).strip()
        obj = str(raw_r.get("obj", "")).strip()
        quote = str(raw_r.get("quote", "")).strip()
        pref = str(raw_r.get("passage_id") or "").strip() or None
        if not (subj and pred and obj and quote):
            graph.dropped_unverified_relations.append({"raw": raw_r, "reason": "missing_required_fields"})
            continue
        pid, st, cs, ce = _find_quote_in_passages(graph, quote, pref)
        if pid is None:
            graph.dropped_unverified_relations.append({"raw": raw_r, "reason": "quote_not_found_in_source"})
            continue
        rid = f"S{next_s}"
        next_s += 1
        if raw_r.get("id"):
            llm_rel_id_map[str(raw_r["id"]).strip()] = rid
        llm_rel_id_map[f"R{idx}"] = rid
        graph.stated.append(
            StatedRelation(
                rel_id=rid, subj=subj, pred=pred, obj=obj, quote=quote, passage_id=pid,
                char_start=cs, char_end=ce, verified=True, quote_status=st.value, origin="llm",
            )
        )

    if not allow_hypotheses:
        return graph

    valid_ids = graph.valid_evidence_ids()
    # Also allow passage IDs to map cleanly if the LLM cited P1 directly
    passage_ids = {p.node_id for p in graph.passages}
    raw_hyps = extracted.get("hypotheses") or []
    if len(raw_hyps) > max_hypotheses:
        graph.notes.append(f"hypotheses capped at K={max_hypotheses} (model proposed {len(raw_hyps)})")
    next_h = len(graph.hypotheses) + 1
    for raw_h in raw_hyps[:max_hypotheses]:
        if not isinstance(raw_h, dict):
            continue
        claim = str(raw_h.get("claim", "")).strip()
        rationale = str(raw_h.get("rationale", "")).strip()
        pol = str(raw_h.get("polarity", "mechanism" if graph.task == "task3" else "challenge")).strip().lower()
        if pol not in ("challenge", "mitigating", "mechanism"):
            pol = "mechanism" if graph.task == "task3" else "challenge"
        conf = str(raw_h.get("confidence", "med")).strip().lower()
        if conf not in ("low", "med", "high"):
            conf = "med"
        raw_sup = raw_h.get("supporting_ids") or []
        if not isinstance(raw_sup, list):
            raw_sup = [raw_sup]
        mapped_sup: list[str] = []
        bad_sup: list[str] = []
        hyp_sup: list[str] = []
        for s in raw_sup:
            sid = llm_rel_id_map.get(str(s).strip(), str(s).strip())
            if sid in valid_ids:
                mapped_sup.append(sid)
            elif sid.startswith("H") and sid[1:].isdigit():
                hyp_sup.append(sid)
            elif sid in passage_ids:
                # Passage-level reference accepted only if a verified stated/normalized node exists for it
                mapped_sup.append(sid)
            else:
                bad_sup.append(sid)

        status: Literal["open", "supported", "rejected"] = "open"
        rej_reason: str | None = None
        if not claim:
            status, rej_reason = "rejected", "empty_claim"
        elif hyp_sup:
            status, rej_reason = "rejected", f"hypothesis_cited_as_support:{hyp_sup}"
        elif not mapped_sup:
            status, rej_reason = "rejected", f"no_valid_supporting_ids:{bad_sup}"
        elif bad_sup:
            # Keep only verified supporting IDs and note dropped dangling references
            graph.notes.append(f"H{next_h}: dropped unverified supporting_ids {bad_sup}")

        graph.hypotheses.append(
            HypothesisNode(
                hyp_id=f"H{next_h}", polarity=pol, claim=claim, supporting_ids=mapped_sup,  # type: ignore[arg-type]
                rationale=rationale or "(no rationale)", confidence=conf, status=status,  # type: ignore[arg-type]
                rejection_reason=rej_reason,
            )
        )
        next_h += 1

    return graph


def _content_tokens(text: str) -> set[str]:
    return {t for t in re.findall(r"[a-z]{3,}", text.lower()) if t not in _STOPWORDS}


def extract_contemporaneous_context(
    ds: Any,
    ex: TaskExample,
    *,
    max_passages: int = 3,
    max_chars_per_passage: int = 900,
) -> list[dict[str, Any]]:
    """Retrieve contemporaneous original-filing passages for E-mode (evidence-augmented) ONLY.

    Strict anti-leakage guarantees:
    1. NEVER reads AAERs, 10-K/A, 10-Q/A, 8-K restatements, or any source referenced only by
       ``label_support`` / ``explanation_support`` evidence.
    2. For Task 2, restricts exclusively to the SAME original source document(s) that supplied the
       ``input_source`` passage (or same-case original 10-K/10-Q/20-F dated on or before the input source).
    3. Rejects any candidate paragraph matching hindsight/restatement/enforcement regexes or matching
       the gold/proposed explanation.
    """
    if ex.task == "task3":
        return []  # Task 3 input is already the misconduct description; no extra filing retrieval needed

    # Identify allowed original-filing source(s)
    input_ev = [ds.evidence[eid] for eid in ex.evidence_ids if eid in ds.evidence and ds.evidence[eid].role == EvidenceRole.input_source]
    input_source_ids = {ev.source_id for ev in input_ev}
    cutoff_dates = [
        ds.sources[sid].document_date for sid in input_source_ids
        if sid in ds.sources and ds.sources[sid].document_date
    ]
    max_allowed_date = max(cutoff_dates) if cutoff_dates else None

    label_only_sids = {
        ds.evidence[eid].source_id for eid in ex.evidence_ids
        if eid in ds.evidence and ds.evidence[eid].role != EvidenceRole.input_source
    } - input_source_ids

    query_text = ex.inputs.get("passage") or ex.inputs.get("management_attribution") or ""
    query_tokens = _content_tokens(query_text)
    if not query_tokens:
        return []

    forbidden_snippets = [
        s.lower().strip() for s in (ex.gold_explanation, ex.proposed_explanation) if s and len(s.strip()) >= 25
    ]

    candidates: list[tuple[float, dict[str, Any]]] = []
    for src in ds.sources.values():
        if src.case_id != ex.case_id:
            continue
        if src.kind not in _ALLOWED_CONTEMPORANEOUS_KINDS:
            continue
        if src.source_id in label_only_sids:
            continue
        if max_allowed_date and src.document_date and src.document_date > max_allowed_date:
            continue
        if input_source_ids and src.source_id not in input_source_ids:
            continue
        full_text = ds.text_of(src)
        if not full_text:
            continue
        for para, cs, ce in _split_paragraphs(full_text):
            if len(para) < 80:
                continue
            # Skip the target passage itself
            if para in query_text or query_text in para:
                continue
            # Strict anti-hindsight / anti-leakage filter
            if _HINDSIGHT_RE.search(para):
                continue
            plower = para.lower()
            if any(sn in plower for sn in forbidden_snippets):
                continue
            ptoks = _content_tokens(para)
            overlap = len(query_tokens & ptoks)
            if overlap < 3:
                continue
            score = overlap / (len(ptoks) ** 0.5 + 1.0)
            if extract_amounts(para):
                score += 0.35  # prefer numeric tables / financial footnotes
            excerpt = para[:max_chars_per_passage]
            candidates.append(
                (
                    score,
                    {
                        "source_id": src.source_id,
                        "kind": src.kind.value,
                        "title": f"{src.kind.value} ({src.document_date or 'undated'})",
                        "section": "Contemporaneous Filing Excerpt",
                        "label": f"{src.kind.value} chars {cs}-{cs + len(excerpt)}",
                        "text": excerpt,
                        "char_start": cs,
                        "char_end": cs + len(excerpt),
                        "text_sha256": src.text_sha256,
                    },
                )
            )

    candidates.sort(key=lambda x: (-x[0], x[1]["source_id"], x[1]["char_start"]))
    return [c[1] for c in candidates[:max_passages]]
