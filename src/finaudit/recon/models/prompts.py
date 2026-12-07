"""Prompt templates copied from AuditFraudBench Appendix D (Templates 1-3).

Only OBVIOUS template-interpolation placeholders were fixed; every change is listed in
``TEMPLATE_FIXES`` and in docs/recon/benchmark/PROTOCOL.md. Rendering uses ``str.format`` exactly as the
paper's ``{{ ... }}`` escapes imply, so ``{{``/``}}`` become literal braces.
"""
from __future__ import annotations

import json
from typing import Any

from ..schemas import FraudCategory
from ..util import hash_obj

TASK1_TEMPLATE = (
    "You are evaluating whether a company's stated explanation correctly attributes the source "
    "of a profit/restatement change.\n"
    "Use only the information provided below.\n"
    "Reported financials from the earliest disclosure:\n"
    "{reported_financials_json}\n"
    "Restated financials:\n"
    "{restated_financials_json}\n"
    "Management attribution narrative:\n"
    "{management_attribution}\n"
    "Task:\n"
    "Determine whether the management attribution narrative correctly explains the source of the "
    "change from the reported financials to the restated financials. If the attribution is "
    "incorrect or incomplete in a materially misleading way, explain why.\n"
    "Return your answer as valid JSON with exactly these keys:\n"
    '{{ "attribution_correct": true or false,\n'
    '"explanation": "brief explanation grounded in the reported financials, restated financials, '
    'and attribution narrative" }}'
)

TASK2_TEMPLATE = (
    "You are a financial disclosure analyst.\n"
    "Input passage:\n"
    "{passage}\n"
    "Task:\n"
    "Determine whether this passage is a misleading/fraudulent narrative statement in the context "
    "of financial reporting, and explain your judgment.\n"
    "Return your answer as valid JSON with exactly these keys:\n"
    '{{ "is_misleading": true or false, "explanation": "brief explanation" }}'
)

TASK3_TEMPLATE = (
    "You are a forensic accounting analyst.\n"
    "Case narrative:\n"
    "{input_text}\n"
    "Classify the case into exactly one dominant fraud pattern category, using the following "
    "definitions:\n"
    '(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or '
    "recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold "
    'transactions, channel stuffing, or recognizing revenue before required criteria were met.",\n'
    '(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of '
    "accounting estimates or judgments, such as improper reserve releases, allowance manipulation, "
    "depreciation or amortization estimate changes, impairment judgments, or other discretionary "
    'estimates used to affect reported earnings.",\n'
    '(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or '
    "expenses across periods to reduce earnings volatility or meet performance targets, including "
    'cookie-jar reserves or other practices designed to smooth reported results.",\n'
    '(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, '
    "capitalizing, or otherwise understating expenses or losses, such as improper capitalization of "
    "costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary "
    'operating expenses.",\n'
    '(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading '
    "disclosures, omission of material information, or deceptive narrative framing intended to "
    "distort investors' understanding of the firm's performance, risks, or financial "
    'condition."\n'
    "\n"
    "Task:\n"
    "Choose the single best category and provide a brief explanation for your choice. The "
    "explanation is required.\n"
    "Return your answer as valid JSON with exactly these keys:\n"
    '{{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | '
    '"EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected '
    'category" }}'
)

TEMPLATES = {"task1": TASK1_TEMPLATE, "task2": TASK2_TEMPLATE, "task3": TASK3_TEMPLATE}

TEMPLATE_FIXES = [
    "T1: '{compact_json(reported_financials)}' is a function call, not a valid format field -> "
    "'{reported_financials_json}'; compact_json defined as json.dumps(obj, separators=(',',':'), "
    "ensure_ascii=False), key order preserved (the paper does not define compact_json).",
    "T1: same fix for restated_financials -> '{restated_financials_json}'.",
    "T2: bare token 'passage' (uninterpolated placeholder) -> '{passage}'.",
    "T3: bare token 'input_text' (uninterpolated placeholder) -> '{input_text}'.",
    "All: PDF line-wrap hyphenation ('explana-tion', 'mis-conduct', 'EARN-INGS_SMOOTHING') rejoined; "
    "original whitespace/line breaks inside the boxes are not recoverable from the PDF, so lines "
    "are rebuilt from sentence boundaries; typographic apostrophes -> ASCII; the surrounding \"\"\" "
    "Python string delimiters are not part of the prompt text.",
    "All: no system message is specified by the paper; the rendered text is sent as ONE user message.",
    "T3: category set/definitions copied verbatim (five categories; no sixth, no 'unknown').",
]

TASK_LABEL_KEY = {"task1": "attribution_correct", "task2": "is_misleading", "task3": "fraud_category",
                  "task4": "affected_accounts"}  # Task 4: our task (task4/prompts.py)
TASK3_LABELS: tuple[str, ...] = tuple(c.value for c in FraudCategory)

# Class universes (declared label sets). Task 1/2 labels are booleans in the JSON schema.
DECLARED_LABELS: dict[str, tuple[Any, ...]] = {
    "task1": (True, False),  # attribution_correct
    "task2": (True, False),  # is_misleading
    "task3": TASK3_LABELS,
}


def _t4_labels() -> tuple[str, ...]:
    from ..task4.accounts import T4_LABELS
    return T4_LABELS


def compact_json(obj: Any) -> str:
    return json.dumps(obj, separators=(",", ":"), ensure_ascii=False)


def render_prompt(task: str, inputs: dict[str, Any]) -> str:
    """Render the model-visible prompt from model-visible inputs ONLY."""
    if task == "task1":
        return TASK1_TEMPLATE.format(
            reported_financials_json=compact_json(inputs["reported_financials"]),
            restated_financials_json=compact_json(inputs["restated_financials"]),
            management_attribution=inputs["management_attribution"],
        )
    if task == "task2":
        return TASK2_TEMPLATE.format(passage=inputs["passage"])
    if task == "task3":
        return TASK3_TEMPLATE.format(input_text=inputs["misconduct_description"])
    if task == "task4":
        from ..task4.prompts import render_task4
        return render_task4(inputs)
    raise ValueError(f"unknown task {task!r}")


def prompt_template_hash() -> str:
    """Hash of the paper's Task 1-3 templates (unchanged by Task 4; see task4_template_hash for Task 4 runs)."""
    return hash_obj(TEMPLATES)
