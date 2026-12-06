"""Prompt templates for AuditFraudBench Tasks 1-3 (arXiv:2606.08345, Appendix D) and the decision rules.

The three templates are the paper's, with only obvious interpolation placeholders fixed. `RULES` are the team's
decision rules that the judge in the agent pipeline receives next to the task text.
"""
from __future__ import annotations

import json
from typing import Any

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


TASK3_LABELS = ("REVENUE_TIMING", "ACCOUNTING_ESTIMATE", "EARNINGS_SMOOTHING", "EXPENSE_DEFERRAL", "NARRATIVE_DISTORTION")
LABEL_KEY = {"task1": "attribution_correct", "task2": "is_misleading", "task3": "fraud_category"}


def compact_json(obj: Any) -> str:
    return json.dumps(obj, separators=(",", ":"), ensure_ascii=False)


T3_RULES = (
    "Decision rules for overlapping definitions:\n"
    "R1. If the falsified figure is an operational metric or a public statement rather than a recognised revenue/expense amount, "
    "choose NARRATIVE_DISTORTION even if words like 'fictitious sales' appear. If fictitious transactions were booked as revenue, "
    "choose REVENUE_TIMING.\n"
    "R2. Reserve or accrual changes made to hit consensus EPS or other targets, or cookie-jar reserves built and released across "
    "periods: EARNINGS_SMOOTHING. An unsupported or miscalculated estimate without a target-driven pattern: ACCOUNTING_ESTIMATE.\n"
    "R3. A loss known to be required but postponed (including delayed impairment): EXPENSE_DEFERRAL. Manipulated inputs or "
    "assumptions of an estimate or impairment test: ACCOUNTING_ESTIMATE.\n"
    "R4. Choose NARRATIVE_DISTORTION only when no specific accounting entry is the dominant mechanism; misleading statements that "
    "merely repeat a misstated entry take the entry's category.\n"
    "R5. Premature recognition of cost reductions or supplier rebates understates expenses: EXPENSE_DEFERRAL, not REVENUE_TIMING.\n"
)

T1_RULE = (
    "Decision rule: attribution_correct = true if the stated drivers still account for the performance change after the "
    "restatement (the explained items were unaffected, or only their amounts changed while the stated source remains the true "
    "source). attribution_correct = false if the restated figures show that the change, or a material part of it, came from a "
    "source other than the one management stated (for example improper revenue recognition, reserve or estimate changes, "
    "acquisitions, one-time items), or that the stated driver itself was inflated.\n"
)
T2_RULE = (
    "Judge it as an auditor would. is_misleading = true when the passage's main performance claims rest on "
    "drivers that are unquantified, selectively emphasised or framed so that a reader would infer sustainable operating "
    "performance the passage does not substantiate, and the balancing context does not offset this. is_misleading = false when "
    "the claims are specific and quantified and the passage discloses the negatives, offsets or one-off items needed for a "
    "complete picture of what it discusses.\n"
)
RULES = {"task1": T1_RULE, "task2": T2_RULE, "task3": T3_RULES}


_JSON_MARK = "Return your answer as valid JSON"


def with_rules(task: str, prompt: str) -> str:
    """The same prompt with the team's decision rules inserted just before the output instruction (`passage_rules` etc.)."""
    head, sep, tail = prompt.partition(_JSON_MARK)
    return head + RULES[task] + sep + tail if sep else prompt + "\n" + RULES[task]


def render_prompt(task: str, inputs: dict[str, Any], rules: bool = False) -> str:
    """The model-visible prompt from model-visible inputs only. rules=True adds the team's decision rules."""
    text = _render(task, inputs)
    return with_rules(task, text) if rules else text


def _render(task: str, inputs: dict[str, Any]) -> str:
    if task == "task1":
        return TASK1_TEMPLATE.format(reported_financials_json=compact_json(inputs["reported_financials"]),
                                     restated_financials_json=compact_json(inputs["restated_financials"]),
                                     management_attribution=inputs["management_attribution"])
    if task == "task2":
        return TASK2_TEMPLATE.format(passage=inputs["passage"])
    if task == "task3":
        return TASK3_TEMPLATE.format(input_text=inputs["misconduct_description"])
    raise ValueError(f"unknown task {task!r}")
