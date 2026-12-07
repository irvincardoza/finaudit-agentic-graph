"""Task 4 closed statement-line vocabulary and restatement-row -> account mapping.

18 source accounts. Totals, subtotals and derived lines (gross profit, operating income, net income, EPS, retained
earnings, equity totals, cash-flow lines) are excluded: every booked misstatement moves them, so they carry no
localization signal. Direction is always about the ORIGINALLY reported amount: ``overstated`` means the original was
larger in magnitude than the corrected amount.
"""
from __future__ import annotations

import re
from typing import Any

from ..util import hash_obj

DIRECTIONS = ("overstated", "understated")

# account -> (description shown to models, row-label regex). Order matters: the first match wins.
T4_ACCOUNTS: dict[str, tuple[str, str]] = {
    "TAX_ASSETS_LIABILITIES": ("deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance",
                               r"deferred (income )?tax|income taxes? (payable|receivable)|valuation allowance|taxes payable"),
    "DEFERRED_REVENUE": ("deferred / unearned revenue, contract liabilities",
                         r"deferred revenue|unearned revenue|contract liabilit|customer deposits|deferred income\b"),
    "COST_OF_REVENUE": ("cost of sales / revenue / goods sold, cost of services",
                        r"cost of (sales|revenues?|goods|products|services|operations)|costs? of (net )?revenue"),
    "CREDIT_LOSS_PROVISION": ("provision for loan / credit losses, bad-debt expense",
                              r"provision for (loan|credit|doubtful)|bad debt|credit loss expense"),
    "LOANS_AND_ALLOWANCE": ("loans receivable and the allowance for loan losses (banks, lenders)",
                            r"allowance for (loan|credit) losses|\bloans?\b(?!.*payable)|leases? receivable|finance receivables"),
    "RECEIVABLES": ("accounts / trade receivable, unbilled receivables, allowance for doubtful accounts",
                    r"receivable|unbilled|allowance for doubtful|contract assets?"),
    "OPERATING_EXPENSES": ("selling, general and administrative, R&D and other operating expenses",
                           r"selling|general and administrative|administrative|research and development|operating expenses?|"
                           r"marketing|compensation|salaries|restructuring|professional fees"),
    "REVENUE": ("revenue, net sales, sales (including segment / product revenue)",
                r"revenues?\b(?![- ]earning)|net sales|\bsales\b(?! and marketing)|fees? income|commission income"),
    "DEPRECIATION_AMORTIZATION": ("depreciation and amortization expense",
                                  r"depreciation|amortization"),
    "IMPAIRMENT_WRITEDOWN": ("impairment charges, write-downs, write-offs of assets",
                             r"impairment|write-?downs?|write-?offs?"),
    "INCOME_TAX_EXPENSE": ("income tax expense / benefit (provision for income taxes)",
                           r"income tax|tax (expense|provision|benefit)"),
    "INVENTORY": ("inventories", r"inventor(y|ies)"),
    "PREPAID_AND_OTHER_ASSETS": ("prepaid expenses and other current / non-current assets",
                                 r"prepaid|other (current |non-?current |long-term )?assets|deferred (costs?|charges|commissions)"),
    "PROPERTY_EQUIPMENT": ("property, plant and equipment, capitalized software, rental / revenue earning equipment",
                           r"property|plant|equipment|capitali[sz]ed software|leasehold|fixed assets|revenue[- ]earning"),
    "GOODWILL_INTANGIBLES": ("goodwill and intangible assets", r"goodwill|intangible"),
    "ACCRUED_LIABILITIES_RESERVES": ("accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals",
                                     r"accrued|accounts payable|payables?\b|reserves?\b|warrant(y|ies)|accruals?|rebates?|"
                                     r"other (current |non-?current |long-term )?liabilities"),
    "DEBT_AND_OTHER_LIABILITIES": ("debt, borrowings, lease and other financing liabilities",
                                   r"\bdebt\b|borrowings|notes payable|credit facility|lease liabilit|convertible"),
    "OTHER_INCOME_EXPENSE": ("other income / expense, interest, gains and losses",
                             r"other (income|expense)|interest (income|expense)|gains?\b|losses? on|equity in (earnings|losses)"),
}
_ACC_RES = {k: re.compile(v[1], re.I) for k, v in T4_ACCOUNTS.items()}
T4_LABELS = tuple(f"{a}:{d}" for a in T4_ACCOUNTS for d in DIRECTIONS)

_EXCLUDE = re.compile(
    r"^\s*(total|subtotal)\b|gross (profit|margin)|operating (income|loss|profit)|income \(loss\) from operations|"
    r"(loss|income|earnings) (from|before)|net (income|loss|earnings)|comprehensive|per (common )?share|\beps\b|"
    r"retained earnings|accumulated (deficit|other)|stockholders|shareholders|equity\b|"
    r"net cash|cash (provided|used)|weighted[- ]average|shares (outstanding|used)|attributable to|"
    r"diluted|basic|\bebitda\b|adjusted|margin\b|%", re.I)
_CONTRA = re.compile(r"allowance for (doubtful|loan|credit)|accumulated depreciation|accumulated amortization", re.I)


def account_of_row(label: str) -> tuple[str | None, bool]:
    """(account, is_contra) for a restatement-table row label; (None, False) for totals / derived / unmapped lines."""
    lab = (label or "").strip()
    if not lab or _EXCLUDE.search(lab):
        return None, False
    for acc, rx in _ACC_RES.items():
        if rx.search(lab):
            return acc, bool(_CONTRA.search(lab))
    return None, False


def parse_t4_label(raw: Any) -> list[str]:
    """Normalise a Task 4 label: a JSON list or a ';'/','-separated string of ACCOUNT:direction -> sorted unique list.
    Raises ValueError on any unknown account or direction (never silently drops)."""
    if raw is None:
        raise ValueError("Task 4 label is missing")
    items = raw if isinstance(raw, list) else [x for x in re.split(r"[;,\n]", str(raw)) if x.strip()]
    out = set()
    for it in items:
        s = str(it).strip().strip('"').strip()
        if s.lower() in ("", "none", "[]", "no booked account"):
            continue
        acc, _, d = s.partition(":")
        acc, d = acc.strip().upper(), d.strip().lower()
        if acc not in T4_ACCOUNTS or d not in DIRECTIONS:
            raise ValueError(f"Task 4 label item must be ACCOUNT:overstated|understated from the 18 accounts, got {s!r}")
        out.add(f"{acc}:{d}")
    return sorted(out)


def t4_vocab_hash() -> str:
    return hash_obj({"acc": T4_ACCOUNTS, "dir": DIRECTIONS, "excl": _EXCLUDE.pattern, "contra": _CONTRA.pattern})
