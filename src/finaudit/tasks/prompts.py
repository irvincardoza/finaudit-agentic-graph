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


# ------------------------------------------------------------------------------------------------ passage_guided
# The "improved prompt" condition of the all223 results (docs/results_all223/). Copied word for word from the afbrecon
# reconstruction (methods/t12_guided.py, methods/t3_guided.py: t1_guided_v1, t2_guided_v1, t3_guided_v1); the Task 3
# block was frozen on 2026-11-30 and the Task 1-2 blocks on 2026-12-06, each before its first run. The paper's template is
# kept word for word and ONE block (a short decision procedure plus the annotation rules the auditor labelled with) is put
# immediately before its "Task:" line. Nothing from an example is added. Because the blocks state the rules the labels were
# made under, report `passage_guided` next to `passage` and `passage_rules`, never alone.
T1_GUIDED_BLOCK = (
    'How to decide (follow these steps before answering):\n'
    '1. Identify the performance change the narrative explains (which line item, which periods, how much) and every driver management credits for it.\n'
    '2. Compare the reported and restated figures. Use only figures with the same line item, period length and unit. For each line tied to a stated driver, note whether the restatement changed it, by how much and in which direction: a positive adjustment increases the item, a negative one reduces it.\n'
    '3. Decide with these rules:\n'
    '   - The question is whether the STATED SOURCE of the change is right, not whether the change still exists. A change that survives the restatement can still be wrongly attributed if the restatement shows part of it came from somewhere else.\n'
    '   - If the stated driver is the true driver and only its amount was misstated, the attribution is correct (attribution_correct = true).\n'
    '   - If the restatement did not adjust the line management explains, while other lines were adjusted, the explanation still holds (attribution_correct = true).\n'
    '   - attribution_correct = false if the restated figures show that the change, or a material part of it, came from a source other than the one management stated (for example improper revenue recognition, reserve or estimate changes, acquisitions, one-time items), or that the stated driver itself was inflated.\n'
    '4. In the explanation, name the line(s) and figures you compared, the direction of each adjustment you cite, and which source actually explains the change.\n'
)
T2_GUIDED_BLOCK = (
    'How to decide (follow these steps before answering):\n'
    "1. List the passage's main performance claims and the driver it credits for each.\n"
    '2. For each claim, check: is the driver specific and quantified? Does the passage present one-off, non-recurring or unsustainable items as ongoing performance? Does it emphasise favourable framing (records, streaks, adjusted or non-GAAP measures, results exactly meeting targets, control or compliance assurances) over the underlying results? Does it leave out negatives, offsets or one-off items a reader would need to judge the claim?\n'
    "3. Decide with this rule: is_misleading = true when the passage's main performance claims rest on drivers that are unquantified, selectively emphasised or framed so that a reader would infer sustainable operating performance the passage does not substantiate, and the balancing context does not offset this. is_misleading = false when the claims are specific and quantified and the passage discloses the negatives, offsets or one-off items needed for a complete picture of what it discusses.\n"
    '4. In the explanation, name the misleading element (selective emphasis, omitted context, favourable framing or inconsistency) and the claim it affects; or, if not misleading, say why the passage is complete for its claims.\n'
)
T3_GUIDED_BLOCK = (
    'How to decide (follow these steps before answering):\n'
    '1. List every distinct misconduct finding in the narrative. For each, note what was done, to which account or disclosure, in which period, and any dollar amount or percentage the narrative gives.\n'
    '2. Pick the DOMINANT finding: the one with the largest stated financial impact on reported results. Only if no impact is stated, pick the first-listed primary finding. Do not simply pick the first finding mentioned when a later one is larger.\n'
    '3. Classify that dominant finding using the definitions above and these rules for overlapping cases:\n'
    "   - A falsified operational metric or public statement (users, backlog, capacity, core sales growth) that is not a booked GAAP revenue or expense amount is NARRATIVE_DISTORTION, even if words like 'fictitious sales' appear. Fictitious sales booked as revenue are REVENUE_TIMING.\n"
    '   - Reserve or accrual changes made to hit consensus EPS or internal targets, or reserves built and released across periods, are EARNINGS_SMOOTHING. An unsupported or miscalculated estimate with no target-driven pattern is ACCOUNTING_ESTIMATE.\n'
    '   - Postponing a loss or impairment already known to be required, failing to accrue a known liability, capitalizing costs that should be expensed, or booking supplier rebates or cost savings early to lower costs is EXPENSE_DEFERRAL. Biased inputs or assumptions inside an estimate or impairment model are ACCOUNTING_ESTIMATE.\n'
    "   - Use NARRATIVE_DISTORTION only when no specific booked accounting entry is the dominant mechanism. Misleading statements that merely repeat a misstated entry take that entry's category.\n"
    '4. In the explanation, state the mechanism (what was done to which account, in which period) and why it beats the closest alternative category. Do not cite statute numbers.\n'
)
GUIDED_BLOCKS = {"task1": T1_GUIDED_BLOCK, "task2": T2_GUIDED_BLOCK, "task3": T3_GUIDED_BLOCK}


def render_guided(task: str, inputs: dict[str, Any]) -> str:
    """The paper's prompt with the task's guided block inserted just before "Task:" (`passage_guided`)."""
    head, sep, tail = _render(task, inputs).partition("Task:\n")
    if not sep:
        raise ValueError(f"the {task} template lacks its 'Task:' line")
    return f"{head}{GUIDED_BLOCKS[task]}\n{sep}{tail}"
