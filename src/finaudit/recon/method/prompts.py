"""Prompt templates for the proposed method. Every template sees only the task's model-visible inputs (plus outputs of
earlier steps of the same example). Decision templates end with the paper's exact output schema so the final answer
is parsed by the same strict parser as the baseline."""
from __future__ import annotations

import json
from typing import Any

from ..models.prompts import TASK3_TEMPLATE, compact_json
from ..util import hash_obj

T1_ANALYZE = (
    "You are a forensic accountant checking a management explanation of reported performance against later restated figures.\n"
    "Use only the information below.\n"
    "Reported financials from the earliest disclosure:\n{reported}\n"
    "Restated financials:\n{restated}\n"
    "Computed facts (deterministic arithmetic on the figures above; rely on these numbers instead of recomputing):\n{facts}\n"
    "Management attribution narrative:\n{narrative}\n\n"
    "Analyse the explanation. Two traps: an explanation is NOT correct merely because the direction of change survives the "
    "restatement, and it is NOT incorrect merely because it does not mention the later restatement. What matters is whether "
    "the drivers management states still account for the change once the restated figures are known.\n"
    "Return ONLY a JSON object with exactly these keys:\n"
    '{{"explained_change": "metric, periods and size of the change management explains", '
    '"stated_drivers": ["each driver management gives"], '
    '"restatement_effect": "how the restatement changes the explained metric and period, citing fact ids like F1", '
    '"drivers_after_restatement": "supported" | "partly_contradicted" | "contradicted" | "unaffected", '
    '"true_driver": "most likely true source of the change given the figures, or \'stated drivers\' if they hold", '
    '"reasoning": "at most two sentences"}}'
)

T1_DECIDE = (
    "You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.\n"
    "Use only the information provided below.\n"
    "Reported financials from the earliest disclosure:\n{reported}\n"
    "Restated financials:\n{restated}\n"
    "Computed facts:\n{facts}\n"
    "Management attribution narrative:\n{narrative}\n"
    "Prior analysis (structured):\n{analysis}\n\n"
    "Decision rule: attribution_correct = true if the stated drivers still account for the performance change after the "
    "restatement (the explained items were unaffected, or only their amounts changed while the stated source remains the true "
    "source). attribution_correct = false if the restated figures show that the change, or a material part of it, came from a "
    "source other than the one management stated (for example improper revenue recognition, reserve or estimate changes, "
    "acquisitions, one-time items), or that the stated driver itself was inflated.\n"
    "Explanation: one or two sentences naming the stated driver, the restatement effect with the computed numbers, and the true "
    "driver. Use only numbers and periods that appear above.\n"
    "Return your answer as valid JSON with exactly these keys:\n"
    '{{ "attribution_correct": true or false,\n"explanation": "brief explanation grounded in the reported financials, restated '
    'financials, and attribution narrative" }}'
)

T2_ANALYZE = (
    "You are a skeptical auditor reading one passage from a company's periodic filing (MD&A or a similar section). You see only "
    "this passage.\n"
    "Passage:\n{passage}\n\n"
    "Audit the passage for COMPLETENESS, not only for false statements: a passage can mislead through selective emphasis, omitted "
    "context or favourable framing even when every sentence is literally true. Candid or self-critical wording is not by itself "
    "evidence of honesty.\n"
    "Return ONLY a JSON object with exactly these keys:\n"
    '{{"performance_claims": [{{"claim": "...", "kind": "growth_or_improvement" | "streak_or_record" | "target_or_guidance" | '
    '"driver_attribution" | "compliance_or_controls_assurance" | "other", "driver_specific_and_quantified": true or false}}], '
    '"red_flags": ["framing cues such as streak or record claims, growth credited to vague demand or new customers without '
    'quantification, cost savings credited without detail, adjusted or non-GAAP metrics emphasised, results exactly meeting '
    'targets, GAAP-compliance or control assertions used as reassurance"], '
    '"balancing_context": ["disclosed negatives, quantified offsets, uncertainties or one-off items that complete the picture"], '
    '"material_omissions": ["what a reasonable investor would need to judge the claims that the passage leaves out"]}}'
)

T2_DECIDE = (
    "You are a financial disclosure analyst.\n"
    "Input passage:\n{passage}\n"
    "Completeness audit of the passage (prior review step):\n{analysis}\n"
    "Task:\n"
    "Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and "
    "explain your judgment. Judge it as an auditor would. is_misleading = true when the passage's main performance claims rest on "
    "drivers that are unquantified, selectively emphasised or framed so that a reader would infer sustainable operating "
    "performance the passage does not substantiate, and the balancing context does not offset this. is_misleading = false when "
    "the claims are specific and quantified and the passage discloses the negatives, offsets or one-off items needed for a "
    "complete picture of what it discusses.\n"
    "Return your answer as valid JSON with exactly these keys:\n"
    '{{ "is_misleading": true or false, "explanation": "brief explanation naming the misleading element (selective emphasis, '
    'omitted context, favourable framing, inconsistency) or why the passage is complete" }}'
)

T3_ANALYZE = (
    "You are a forensic accounting analyst.\n"
    "Case narrative:\n{text}\n\n"
    "Identify the misconduct MECHANISM before choosing any category. Return ONLY a JSON object with exactly these keys:\n"
    '{{"dominant_finding": "the finding with the largest stated financial impact, or the first-listed finding if impact is not '
    'stated", "what_was_falsified": "the item or statement that was wrong", '
    '"falsified_item_is_recognised_gaap_amount": true or false, '
    '"accounting_area": "revenue" | "expense_or_cost" | "reserve_allowance_or_estimate" | "asset_capitalisation_or_impairment" | '
    '"disclosure_or_statement_only" | "other", '
    '"timing_shift_between_periods": true or false, "driven_by_earnings_target": true or false, '
    '"estimate_or_judgment_manipulated": true or false, "expense_or_loss_understated_or_deferred": true or false, '
    '"revenue_recognised_improperly": true or false}}\n'
    "Notes: operational metrics (circulation, users, production levels, claimed cost savings) are NOT recognised GAAP amounts. "
    "driven_by_earnings_target is true only if the narrative ties the conduct to consensus, EPS or internal targets."
)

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

T3_DECIDE_SUFFIX = (
    "\n\nMechanism analysis (prior step):\n{analysis}\n"
    "{hint}\n" + T3_RULES +
    "Explain the mechanism (what was done to which account, in which period), not the statutes violated."
)

REVISE = (
    "Your previous answer to the task below had concrete defects found by an automatic check:\n{defects}\n\n"
    "Task (unchanged):\n{task_prompt}\n\nPrevious answer:\n{answer}\n\n"
    "Return a corrected answer as valid JSON with exactly the same two keys. Fix the defects; keep the label unless a defect "
    "shows it is wrong. Use only numbers and periods that appear in the task."
)

# Decision rules only (condition ``rules``): the SAME rule sentences the procedure's decision step uses, inserted into the
# paper prompt with no analysis step, so the ablation separates "rules" from "multi-step structure".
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


def rules_prompt(task: str, base_prompt: str) -> str:
    """Paper prompt + the guideline decision rules, placed right after the task instruction and before the output schema."""
    marker = "Return your answer as valid JSON"
    head, sep, tail = base_prompt.partition(marker)
    if not sep:
        raise ValueError("paper prompt lacks the output-schema line")
    if task == "task4":
        from ..task4.prompts import TASK4_RULES
        return head + TASK4_RULES + sep + tail
    return head + RULES[task] + sep + tail


METHOD_TEMPLATES = {"t1_analyze": T1_ANALYZE, "t1_decide": T1_DECIDE, "t2_analyze": T2_ANALYZE, "t2_decide": T2_DECIDE,
                    "t3_analyze": T3_ANALYZE, "t3_decide_suffix": T3_DECIDE_SUFFIX, "revise": REVISE}
# NOTE: RULES is hashed separately (rules_template_hash) so adding it does not change the procedure's template hash.


def rules_template_hash() -> str:
    return hash_obj(RULES)


def method_template_hash() -> str:
    return hash_obj(METHOD_TEMPLATES)


def facts_suffix(facts_block: str) -> str:
    return ("\nComputed facts (deterministic arithmetic on the figures above; rely on these numbers instead of recomputing):\n"
            + facts_block)


def render(name: str, **kw: Any) -> str:
    return METHOD_TEMPLATES[name].format(**kw)


def t1_fields(inputs: dict[str, Any], facts_block: str) -> dict[str, str]:
    return {"reported": compact_json(inputs["reported_financials"]), "restated": compact_json(inputs["restated_financials"]),
            "narrative": inputs["management_attribution"], "facts": facts_block or "(none)"}


def t3_decide(text: str, analysis: str, hint: str) -> str:
    # The paper's Template 3 body, then the method's analysis, rules and (optional) rule-based suggestion.
    base = TASK3_TEMPLATE.format(input_text=text)
    head, sep, tail = base.partition("\nTask:\n")
    return head + T3_DECIDE_SUFFIX.format(analysis=analysis, hint=hint) + "\n" + sep.lstrip("\n") + tail


def as_json(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False) if not isinstance(obj, str) else obj
