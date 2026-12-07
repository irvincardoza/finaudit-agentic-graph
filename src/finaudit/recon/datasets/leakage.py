"""Label / hidden-evidence leakage checks on model-visible inputs and rendered prompts."""
from __future__ import annotations

import re
from typing import Any

from ..extraction.quotes import normalize_quote
from ..models.prompts import TASK3_LABELS, render_prompt
from ..schemas import INPUT_MODELS, Evidence, EvidenceRole, TaskExample
from .issues import Issue

FREE_TEXT_FIELD = {"task1": "management_attribution", "task2": "passage", "task3": "misconduct_description",
                   "task4": "misconduct_description"}
MIN_EXPL_LEN = 25
MIN_QUOTE_LEN = 40
_ENFORCEMENT_RE = re.compile(
    r"\b(AAER|accounting and auditing enforcement|enforcement action|cease[- ]and[- ]desist|"
    r"order instituting|restate(?:d|ment)? (?:was|were) (?:required|necessary))\b", re.I)


def _n(s: str) -> str:
    return normalize_quote(s).lower()


def check_leakage(ex: TaskExample, evidence: dict[str, Evidence]) -> list[Issue]:
    issues: list[Issue] = []
    ref = ex.example_id
    allowed = set(INPUT_MODELS[ex.task].model_fields)
    if set(ex.inputs) != allowed:
        issues.append(Issue("error", "input_fields_mismatch", ref, f"inputs {sorted(ex.inputs)} != {sorted(allowed)}"))
    free = _n(str(ex.inputs.get(FREE_TEXT_FIELD[ex.task], "")))

    for name in ("gold_explanation", "proposed_explanation"):
        expl = getattr(ex, name)
        if expl and len(_n(expl)) >= MIN_EXPL_LEN and _n(expl) in free:
            issues.append(Issue("error", "explanation_in_input", ref, f"{name} appears inside the model-visible input"))

    for eid in ex.evidence_ids:
        ev = evidence.get(eid)
        if ev and ev.role != EvidenceRole.input_source and len(_n(ev.quote)) >= MIN_QUOTE_LEN and _n(ev.quote) in free:
            issues.append(Issue("error", "hidden_evidence_in_input", ref,
                                f"{ev.role.value} quote {eid} appears in the model-visible input"))

    if ex.task == "task3":
        for lab in TASK3_LABELS:
            if lab in str(ex.inputs.get("misconduct_description", "")):
                issues.append(Issue("error", "label_identifier_in_input", ref, f"contains label identifier {lab}"))
            elif lab.replace("_", " ").lower() in free:
                issues.append(Issue("warning", "label_phrase_in_input", ref, f"contains phrase '{lab.replace('_', ' ').lower()}'"))
    elif ex.task == "task4":  # enforcement narrative input (as Task 3): only the output key must not appear
        if "affected_accounts" in free:
            issues.append(Issue("error", "schema_key_in_input", ref, "contains output key 'affected_accounts'"))
    else:
        for key in ("attribution_correct", "is_misleading"):
            if key in free:
                issues.append(Issue("error", "schema_key_in_input", ref, f"contains output key '{key}'"))
        if _ENFORCEMENT_RE.search(str(ex.inputs.get(FREE_TEXT_FIELD[ex.task], ""))):
            issues.append(Issue("warning", "enforcement_language_in_input", ref,
                                "input mentions enforcement/restatement language; confirm it is original-filing text"))

    try:
        prompt = render_prompt(ex.task, ex.inputs)
    except Exception as exc:  # malformed inputs
        issues.append(Issue("error", "prompt_render_failed", ref, repr(exc)))
        return issues
    for name in ("gold_explanation", "proposed_explanation"):
        expl = getattr(ex, name)
        if expl and len(_n(expl)) >= MIN_EXPL_LEN and _n(expl) in _n(prompt):
            issues.append(Issue("error", "explanation_in_prompt", ref, f"{name} appears in the rendered prompt"))
    return issues
