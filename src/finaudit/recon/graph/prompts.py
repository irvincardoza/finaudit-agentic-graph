"""Prompt templates for the Tiered Neuro-Symbolic Audit Graph (TNS-AuditGraph).

Design principles:
1. Same task-visible inputs as baseline in all primary conditions (C1/C2/C3).
2. Two-sided hypothesis generation (challenge + mitigating) for binary Tasks 1-2 to prevent
   the confirmation-bias TNR collapse observed in one-sided audit prompts.
3. No 59%-accurate rule-override anchoring on Task 3: symbolic cues and overlap conflicts are
   surfaced neutrally as Tier-2 normalized evidence.
4. Strict tier separation: Tier-3 hypotheses are explicitly tagged as unverified inferences
   and may NOT be cited in ``evidence_used`` (enforced mechanically by ``verifier.py``).
"""
from __future__ import annotations

from typing import Any

from ..method.prompts import T1_RULE, T2_RULE, T3_RULES
from ..models.prompts import TASK3_TEMPLATE, TASK_LABEL_KEY, compact_json, render_prompt
from ..util import hash_obj
from .schema import ENTITY_TYPES, AuditGraph

_ENTITY_TYPE_LIST = " | ".join(ENTITY_TYPES)

_T1_HYP_SPEC = (
    "Generate balanced Tier-3 hypotheses (up to {k} total): include BOTH at least one 'challenge' hypothesis "
    "(case that management's stated driver is contradicted or inflated by the restatement) AND at least one "
    "'mitigating' hypothesis (case that the stated driver still holds—e.g. only its amount changed or the "
    "explained line was unaffected). Every hypothesis must cite existing S*/N* IDs in supporting_ids."
)
_T2_HYP_SPEC = (
    "Generate balanced Tier-3 hypotheses (up to {k} total): include BOTH at least one 'challenge' hypothesis "
    "(strongest case that the passage misleads via unquantified drivers, selective emphasis, or material omission) "
    "AND at least one 'mitigating' hypothesis (strongest case that the passage is complete, quantified, or balanced "
    "by disclosed caveats/headwinds/offsets). Every hypothesis must cite existing S*/N* IDs in supporting_ids."
)
_T3_HYP_SPEC = (
    "Generate up to {k} Tier-3 'mechanism' hypotheses representing the strongest competing fraud pattern(s) among "
    "REVENUE_TIMING, ACCOUNTING_ESTIMATE, EARNINGS_SMOOTHING, EXPENSE_DEFERRAL, NARRATIVE_DISTORTION, explaining "
    "which specific accounting entry or disclosure distortion drives each hypothesis. Cite existing S*/N* IDs."
)

GRAPH_EXTRACT_TEMPLATE = (
    "You are a forensic accounting knowledge-graph extractor.\n"
    "Extract ONLY facts directly supported by verbatim quotes from the source passages below.\n"
    "Allowed entity types: {entity_types}.\n\n"
    "SOURCE INPUT:\n{source_block}\n\n"
    "EXISTING DETERMINISTIC GRAPH (already verified; cite these S*/N*/P* IDs directly):\n{det_graph}\n\n"
    "Instructions:\n"
    "1. Extract key entities (up to 8) not already listed, each with an EXACT verbatim quote copied from its passage.\n"
    "2. Extract key stated claims/relations (up to 6) as (subj, pred, obj) triples, each with an EXACT verbatim quote.\n"
    "{hyp_instruction}\n"
    "Return ONLY valid JSON with exact keys:\n"
    '{{"entities": [{{"type": "...", "surface": "...", "passage_id": "P1", "quote": "exact substring"}}], '
    '"stated_relations": [{{"id": "R1", "subj": "...", "pred": "...", "obj": "...", "passage_id": "P1", "quote": "exact substring"}}]{hyp_schema}}}'
)

_HYP_JSON_SCHEMA = (
    ', "hypotheses": [{{"polarity": "challenge" | "mitigating" | "mechanism", "claim": "one concise sentence", '
    '"supporting_ids": ["S1", "N1"], "rationale": "one concise sentence", "confidence": "low" | "med" | "high"}}]'
)

GRAPH_DECIDE_T1 = (
    "You are a forensic auditor adjudicating Task 1 (Profit Source Attribution) over a verified three-tier audit graph.\n"
    "Use ONLY the source input and verified graph below.\n\n"
    "SOURCE INPUT:\n{source_block}\n\n"
    "VERIFIED THREE-TIER AUDIT GRAPH:\n{tiered_graph}\n\n"
    "{task_rule}"
    "Adjudication discipline:\n"
    "- Cite ONLY Tier-1 (S*) or Tier-2 (N*) IDs in evidence_used. NEVER cite a Tier-3 hypothesis (H*) as evidence.\n"
    "- List any Tier-3 hypothesis IDs that are NOT established as source facts in unsupported_hypotheses.\n"
    "- Weigh BOTH challenge and mitigating hypotheses before deciding. Use only numbers and periods present in the graph.\n"
    "- Set confidence to a number in [0.0, 1.0] giving your calibrated probability that attribution_correct is FALSE (misleading).\n"
    "Return ONLY valid JSON with exact keys:\n"
    '{{"attribution_correct": true or false, '
    '"explanation": "1-2 sentences grounded in reported/restated financials and attribution narrative", '
    '"evidence_used": [{{"id": "N1", "tier": "normalized"}}], '
    '"unsupported_hypotheses": ["H1"], '
    '"confidence": 0.5}}'
)

GRAPH_DECIDE_T2 = (
    "You are a financial disclosure auditor adjudicating Task 2 (Misleading Narrative Detection) over a verified three-tier audit graph.\n"
    "Use ONLY the source input and verified graph below.\n\n"
    "SOURCE INPUT:\n{source_block}\n\n"
    "VERIFIED THREE-TIER AUDIT GRAPH:\n{tiered_graph}\n\n"
    "{task_rule}"
    "Adjudication discipline:\n"
    "- Weigh BOTH the challenge hypotheses AND the mitigating hypotheses fairly. Do NOT flag a passage as misleading merely "
    "because it uses upbeat wording or omits company-wide details outside its scope; set is_misleading = true only when its "
    "core performance claim rests on unsubstantiated/selectively framed drivers not offset by disclosed negatives or caveats.\n"
    "- Cite ONLY Tier-1 (S*) or Tier-2 (N*) IDs in evidence_used. NEVER cite a Tier-3 hypothesis (H*) as evidence.\n"
    "- List any Tier-3 hypothesis IDs that are NOT established as source facts in unsupported_hypotheses.\n"
    "- Use only numbers and periods that appear in the input. Set confidence in [0.0, 1.0] = calibrated probability that is_misleading is TRUE.\n"
    "Return ONLY valid JSON with exact keys:\n"
    '{{"is_misleading": true or false, '
    '"explanation": "1-2 sentences naming the concrete misleading framing/omission or why balancing disclosures make it complete", '
    '"evidence_used": [{{"id": "S1", "tier": "stated"}}], '
    '"unsupported_hypotheses": ["H1"], '
    '"confidence": 0.5}}'
)

GRAPH_DECIDE_T3 = (
    "You are a forensic accounting analyst adjudicating Task 3 (Fraud Pattern Classification) over a verified three-tier audit graph.\n"
    "Use ONLY the case narrative and verified graph below.\n\n"
    "{task3_definitions}\n\n"
    "VERIFIED THREE-TIER AUDIT GRAPH:\n{tiered_graph}\n\n"
    "{task_rule}"
    "Adjudication discipline:\n"
    "- Resolve competing categories by the dominant financial-impact accounting mechanism (not keyword count).\n"
    "- Cite ONLY Tier-1 (S*) or Tier-2 (N*) IDs in evidence_used. NEVER cite a Tier-3 hypothesis (H*) as evidence.\n"
    "- List any Tier-3 hypothesis IDs rejected or not established as source facts in unsupported_hypotheses.\n"
    "- Explain the accounting mechanism (what was done to which account and period), NOT statutes violated.\n"
    "- Set confidence in [0.0, 1.0] = calibrated probability that your chosen fraud_category is the dominant mechanism.\n"
    "Return ONLY valid JSON with exact keys:\n"
    '{{"fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", '
    '"explanation": "1-2 sentences naming the dominant accounting mechanism grounded in the narrative", '
    '"evidence_used": [{{"id": "S1", "tier": "stated"}}], '
    '"unsupported_hypotheses": ["H1"], '
    '"confidence": 0.5}}'
)

GRAPH_REVISE_TEMPLATE = (
    "An automatic mechanical verifier found concrete provenance or grounding defect(s) in your previous answer:\n"
    "{defects}\n\n"
    "ORIGINAL TASK AND VERIFIED GRAPH (unchanged):\n{decide_prompt}\n\n"
    "YOUR PREVIOUS ANSWER:\n{previous_answer}\n\n"
    "Return ONLY the corrected JSON object with the exact same five keys ({label_key}, explanation, evidence_used, "
    "unsupported_hypotheses, confidence). Fix EVERY defect listed above: remove any Tier-3 hypothesis ID from evidence_used "
    "(move unverified inferences to unsupported_hypotheses), cite only valid S*/N* IDs, and use only numbers and periods "
    "present in or derivable from the source. Keep the label unless a defect directly contradicts it."
)

GRAPH_TEMPLATES = {
    "extract": GRAPH_EXTRACT_TEMPLATE,
    "decide_t1": GRAPH_DECIDE_T1,
    "decide_t2": GRAPH_DECIDE_T2,
    "decide_t3": GRAPH_DECIDE_T3,
    "revise": GRAPH_REVISE_TEMPLATE,
}


def graph_template_hash() -> str:
    return hash_obj(GRAPH_TEMPLATES)


def format_source_block(task: str, inputs: dict[str, Any], graph: AuditGraph | None = None) -> str:
    if task == "task1":
        base = (
            f"Reported financials (P1):\n{compact_json(inputs['reported_financials'])}\n"
            f"Restated financials (P2):\n{compact_json(inputs['restated_financials'])}\n"
            f"Management attribution narrative (P3):\n{inputs['management_attribution']}"
        )
    elif task == "task2":
        base = f"Disclosure passage (P1):\n{inputs['passage']}"
    elif task == "task3":
        base = f"Misconduct description:\n{inputs['misconduct_description']}"
    else:
        raise ValueError(f"unknown task {task!r}")

    if graph is not None and graph.evidence_augmented:
        aug = [p for p in graph.passages if p.is_augmented]
        if aug:
            aug_lines = ["\n\nCONTEMPORANEOUS ORIGINAL-FILING CONTEXT (E-condition; same filing date or earlier):"]
            for p in aug:
                aug_lines.append(f"[{p.node_id} | {p.label}]\n{p.text}")
            base += "\n".join(aug_lines)
    return base


def render_graph_facts_prompt(task: str, inputs: dict[str, Any], graph: AuditGraph) -> str:
    """C1 (`graph_facts`): 1-call prompt adding deterministic Tier-1/Tier-2 symbolic graph + concise task rules."""
    base = render_prompt(task, inputs)
    rule = {"task1": T1_RULE, "task2": T2_RULE, "task3": T3_RULES}[task]
    block = graph.render_tiered_context(
        include_hierarchy=False, include_stated=(task == "task1"), include_normalized=True, include_hypotheses=False
    )
    marker = "Return your answer as valid JSON"
    head, sep, tail = base.partition(marker)
    if not sep:
        raise ValueError("paper prompt lacks the output-schema line")
    return f"{head}\n{block}\n\n{rule}{sep}{tail}"


def render_extract_prompt(task: str, inputs: dict[str, Any], graph: AuditGraph, *, include_hypotheses: bool, max_hypotheses: int) -> str:
    det_graph = graph.render_tiered_context(
        include_hierarchy=True, include_stated=True, include_normalized=True, include_hypotheses=False
    )
    if include_hypotheses:
        spec = {"task1": _T1_HYP_SPEC, "task2": _T2_HYP_SPEC, "task3": _T3_HYP_SPEC}[task].format(k=max_hypotheses)
        hyp_instr = f"3. {spec}"
        hyp_schema = _HYP_JSON_SCHEMA
    else:
        hyp_instr = "3. Do NOT generate hypotheses; extract ONLY verbatim-grounded entities and stated_relations."
        hyp_schema = ""
    return GRAPH_EXTRACT_TEMPLATE.format(
        entity_types=_ENTITY_TYPE_LIST,
        source_block=format_source_block(task, inputs, graph),
        det_graph=det_graph,
        hyp_instruction=hyp_instr,
        hyp_schema=hyp_schema,
    )


def render_decide_prompt(task: str, inputs: dict[str, Any], graph: AuditGraph, *, include_hypotheses: bool) -> str:
    tiered = graph.render_tiered_context(
        include_hierarchy=True, include_stated=True, include_normalized=True, include_hypotheses=include_hypotheses
    )
    if task == "task1":
        return GRAPH_DECIDE_T1.format(source_block=format_source_block(task, inputs, graph), tiered_graph=tiered, task_rule=T1_RULE)
    if task == "task2":
        return GRAPH_DECIDE_T2.format(source_block=format_source_block(task, inputs, graph), tiered_graph=tiered, task_rule=T2_RULE)
    # Reuse verbatim category definitions from TASK3_TEMPLATE
    defs_block = TASK3_TEMPLATE.format(input_text=inputs["misconduct_description"]).partition("\nTask:\n")[0]
    return GRAPH_DECIDE_T3.format(task3_definitions=defs_block, tiered_graph=tiered, task_rule=T3_RULES)


def render_revise_prompt(task: str, decide_prompt: str, previous_answer: str, defects: list[str]) -> str:
    return GRAPH_REVISE_TEMPLATE.format(
        defects="\n".join(f"- {d}" for d in defects),
        decide_prompt=decide_prompt,
        previous_answer=previous_answer,
        label_key=TASK_LABEL_KEY[task],
    )
