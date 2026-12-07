"""Task 4 prompt (our task, so this is our baseline; written in the style of the paper's Appendix D templates) and
the Task 4 guideline rules used by the `rules` and AG2 conditions. Hashed separately from the paper templates so the
Task 1-3 plan ids of already-reported runs are unchanged."""
from __future__ import annotations

from ..util import hash_obj
from .accounts import T4_ACCOUNTS

TASK4_LABEL_KEY = "affected_accounts"


def _menu() -> str:
    return "\n".join(f'"{k}": {v[0]}' for k, v in T4_ACCOUNTS.items())


TASK4_TEMPLATE = (
    "You are a forensic accounting analyst.\n"
    "Case narrative:\n"
    "{input_text}\n"
    "Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct "
    "described, including the other side of each misstated entry, and for each account whether the originally "
    "reported amount was overstated or understated (larger or smaller than the correct amount). Use only these "
    "accounts:\n"
    "{account_menu}\n"
    "Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a "
    "misleading statement or omission with no misstated accounting entry, return an empty list.\n"
    "Return your answer as valid JSON with exactly these keys:\n"
    '{{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }}'
)

TASK4_RULES = (
    "Decision rules (accounting double entry):\n"
    "R1 Revenue recognized early or without a real sale: REVENUE overstated, and its other side, usually RECEIVABLES "
    "overstated or DEFERRED_REVENUE understated.\n"
    "R2 A reserve, allowance or accrual reduced or released improperly: the liability (ACCRUED_LIABILITIES_RESERVES) or "
    "the allowance's asset (RECEIVABLES / LOANS_AND_ALLOWANCE) is misstated, and the matching expense "
    "(OPERATING_EXPENSES, COST_OF_REVENUE, CREDIT_LOSS_PROVISION) is understated.\n"
    "R3 Costs capitalized instead of expensed: the asset (PROPERTY_EQUIPMENT, PREPAID_AND_OTHER_ASSETS, INVENTORY) "
    "overstated and the expense understated.\n"
    "R4 A known loss or impairment postponed: IMPAIRMENT_WRITEDOWN or CREDIT_LOSS_PROVISION understated and the asset "
    "overstated.\n"
    "R5 Supplier rebates or cost savings recognized early: COST_OF_REVENUE understated, with a receivable or prepaid "
    "asset overstated or an accrued liability understated.\n"
    "R6 Tax errors (e.g. valuation allowance): INCOME_TAX_EXPENSE and TAX_ASSETS_LIABILITIES.\n"
    "R7 Fictitious or falsified non-GAAP or operating metrics, or misleading statements only: empty list.\n"
    "R8 List only accounts the narrative supports; do not add an account just because it is common.\n\n"
)


def render_task4(inputs: dict) -> str:
    return TASK4_TEMPLATE.format(input_text=inputs["misconduct_description"], account_menu=_menu())


def task4_template_hash() -> str:
    return hash_obj({"t": TASK4_TEMPLATE, "menu": _menu(), "rules": TASK4_RULES})
