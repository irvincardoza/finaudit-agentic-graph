"""AuditGraph v2: closed accounting vocabularies (frozen; their hash is part of every AG2 plan id).

Every node the deterministic spine creates carries account tags from ``ACCOUNTS``. The LLM extractor may only write
values from these menus. Nothing here is a label hint: no menu item names a Task 1-3 answer.
"""
from __future__ import annotations

import re

from ..util import hash_obj

AG2_VERSION = "auditgraph-v2.0"

# account code -> alias regex (applied case-insensitively to unit text)
ACCOUNTS: dict[str, str] = {
    "REVENUE": r"\b(revenues?|net sales|sales|bookings|top[- ]line)\b(?![- ]earning)",
    "SEGMENT_OR_PRODUCT_REVENUE": r"\b(segment|product line|product revenue|subscription|licen[cs]e revenue|service revenue)\b",
    "RECEIVABLES": r"\b(receivables?|days sales outstanding|DSO|billed|unbilled)\b",
    "DEFERRED_REVENUE_BACKLOG": r"\b(deferred revenue|unearned|backlog|remaining performance obligations?|bookings)\b",
    "COST_OF_REVENUE_GROSS_MARGIN": r"\b(cost of (sales|revenues?|goods( sold)?|products sold)|gross (margin|profit)|COGS)\b",
    "OPEX_SGA": r"\b(selling, general|SG&A|operating expenses?|overhead|administrative expenses?)\b",
    "DEPRECIATION_AMORTIZATION": r"\b(depreciation|amortization|residual values?|useful li(fe|ves)|disposal of|holding period)\b",
    "RESERVES_ALLOWANCES": r"\b(reserves?|allowances?|rebates?|returns?|provision for (loan|credit|doubtful)|charge-offs?)\b",
    "INVENTORY": r"\b(inventor(y|ies)|obsolescence)\b",
    "GOODWILL_IMPAIRMENT_INTANGIBLES": r"\b(goodwill|impairments?|intangible|write-?downs?|acquisitions?|acquired)\b",
    "CAPITALIZED_COSTS": r"\b(capitali[sz]ed|capitali[sz]ation|prepaid)\b",
    "LIABILITIES_ACCRUALS": r"\b(accru(als?|ed)|liabilit(y|ies)|contingenc(y|ies)|warrant(y|ies)|litigation reserve)\b",
    "TAX": r"\b(income tax(es)?|tax (expense|benefit|rate)|effective (tax )?rate|valuation allowance|deferred tax)\b",
    "OTHER_INCOME": r"\b(other (income|expense)|gains? on|losses? on|non-?recurring|one-?time)\b",
    "NET_INCOME_EPS": r"\b(net (income|loss|earnings)|earnings per share|EPS|operating income|operating (profit|loss)|EBITDA)\b",
    "CASH_FLOW": r"\b(cash flows?|operating cash|free cash flow|liquidity)\b",
    "OPERATIONAL_METRIC": r"\b(units?|users?|subscribers?|customers?|capacity|volume|vehicles?|fleet|per vehicle|tons?|stores?)\b",
    "CONTROLS": r"\b(internal control|disclosure controls|material weakness|significant deficiency)\b",
    "LEGAL_REGULATORY": r"\b(SEC|Securities and Exchange Commission|subpoena|investigation|Department of Justice|class action|"
                        r"compl(y|iance)|regulat(ion|ions|ory)|governmental? authorit(y|ies)|FDA|FDCA|statutes?|licens(e|ing) requirements?)\b",
    "LOANS_CREDIT": r"\b(loans?|leases?|past due|non-?accru(al|ing)|charge-?offs?|credit quality|allowance for (loan|credit)|delinquen(t|cy))\b",
    "RELATED_PARTY": r"\b(related[- ]part(y|ies)|conflicts? of interest|affiliates?|ownership interests?)\b",
    "OTHER": r"(?!x)x",  # extractor menu only (e.g. reputational / operational-risk claims); never auto-tagged
}
_ACCOUNT_RES = {k: re.compile(v, re.I) for k, v in ACCOUNTS.items()}
ACCOUNT_FAMILY = {"SEGMENT_OR_PRODUCT_REVENUE": "REVENUE", "DEFERRED_REVENUE_BACKLOG": "REVENUE", "RECEIVABLES": "REVENUE"}

# driver kind -> keyword regex (prefill/routing only; the LLM picks the kind) and the accounts that can TEST it
DRIVER_KINDS: dict[str, tuple[str, tuple[str, ...]]] = {
    "volume_or_demand": (r"\b(volume|demand|units? sold|higher sales of|growth in)\b", ("REVENUE", "OPERATIONAL_METRIC", "RECEIVABLES")),
    "price_or_mix": (r"\b(pric(e|es|ing)|mix|rates?)\b", ("REVENUE", "COST_OF_REVENUE_GROSS_MARGIN")),
    "acquisition_or_divestiture": (r"\b(acqui(red|sition)|divest|disposition)\b", ("SEGMENT_OR_PRODUCT_REVENUE", "GOODWILL_IMPAIRMENT_INTANGIBLES")),
    "new_contracts_or_customers": (r"\b(new (customers?|contracts?|agreements?|licen[cs]es?)|expansion with)\b",
                                   ("REVENUE", "DEFERRED_REVENUE_BACKLOG", "RECEIVABLES")),
    "cost_savings_or_synergies": (r"\b(savings|synerg(y|ies)|cost reductions?|efficienc(y|ies)|lower (overhead|costs?))\b",
                                  ("COST_OF_REVENUE_GROSS_MARGIN", "OPEX_SGA", "LIABILITIES_ACCRUALS")),
    "residual_value_or_estimate_change": (r"\b(residual values?|useful li(fe|ves)|estimates?|assumptions?)\b",
                                          ("DEPRECIATION_AMORTIZATION", "RESERVES_ALLOWANCES")),
    "reserve_or_allowance_change": (r"\b(reserves?|allowances?|provisions?)\b", ("RESERVES_ALLOWANCES",)),
    "tax_item": (r"\b(tax)\b", ("TAX",)),
    "one_time_item": (r"\b(one-?time|non-?recurring|gain on|settlement)\b", ("OTHER_INCOME", "GOODWILL_IMPAIRMENT_INTANGIBLES")),
    "fx": (r"\b(foreign (currency|exchange)|currency)\b", ("REVENUE",)),
    "asset_or_fleet_mix": (r"\b(fleet|non-program|vehicles?|asset mix)\b", ("DEPRECIATION_AMORTIZATION", "OPERATIONAL_METRIC")),
    "other": (r"(?!x)x", ()),
}
TESTABLE_BY = {k: v[1] for k, v in DRIVER_KINDS.items()}

RELATIONS = {
    "SUPPORTS": "a fact consistent with the claim or driver (same account and period)",
    "CONTRADICTS": "a fact inconsistent with the claim or driver",
    "QUALIFIES": "a caveat, offset, estimate change or limitation that bears on the claim or driver",
    "OTHER_FACTOR": "a different cause of the same account change in the same period that the claim does not state",
    "REPEATS": "the same management claim restated elsewhere (not independent evidence)",
}
DIRECTIONS = ("up", "down", "flat", "na")

# Task 3 finding attributes (closed menus; none of them is a category name)
T3_ACCT = ("REVENUE", "COST_OF_REVENUE", "OPEX", "RESERVES_ALLOWANCES", "ASSET_CAPITALISATION_IMPAIRMENT",
           "LIABILITIES_ACCRUALS", "TAX", "DISCLOSURE_OR_OPERATIONAL_METRIC")
T3_ACT = ("recognized_early", "fictitious_or_unsupported_booking", "reserve_reduced_or_released", "reserve_built_for_later_release",
          "estimate_input_manipulated", "cost_capitalized", "loss_or_impairment_postponed", "expense_or_liability_unrecorded",
          "cost_reduction_recognized_early", "unsupported_adjustment", "metric_falsified", "statement_or_omission",
          "control_failure_only")
T3_EFFECT = ("revenue_overstated", "revenue_shifted", "expense_understated", "expense_shifted", "earnings_smoothed", "none")


def accounts_of(text: str) -> list[str]:
    return [k for k, r in _ACCOUNT_RES.items() if r.search(text or "")]


def family(acct: str) -> str:
    return ACCOUNT_FAMILY.get(acct, acct)


def driver_kinds_of(text: str) -> list[str]:
    return [k for k, (rx, _t) in DRIVER_KINDS.items() if k != "other" and re.search(rx, text or "", re.I)]


_MONTHS = "january|february|march|april|may|june|july|august|september|october|november|december"
_PERIOD_RES = [
    (re.compile(rf"\b(three|six|nine|twelve) months ended ({_MONTHS}) \d{{1,2}}, ((?:19|20)\d\d)", re.I),
     lambda m: f"{ {'three': 3, 'six': 6, 'nine': 9, 'twelve': 12}[m.group(1).lower()]}M-{m.group(3)}"),
    (re.compile(r"\b(?:fiscal(?: year)?|FY)\s*((?:19|20)\d\d)\b", re.I), lambda m: f"FY{m.group(1)}"),
    (re.compile(r"\b(?:Q([1-4])|(first|second|third|fourth) quarter(?: of)?)\s*(?:of\s*)?((?:19|20)\d\d)\b", re.I),
     lambda m: f"Q{m.group(1) or {'first': 1, 'second': 2, 'third': 3, 'fourth': 4}[m.group(2).lower()]}-{m.group(3)}"),
    (re.compile(r"\b(?:year|years) ended ({_MONTHS}) \d{1,2}, ((?:19|20)\d\d)".replace("{_MONTHS}", _MONTHS), re.I),
     lambda m: f"FY{m.group(2)}"),
]


def canon_periods(text: str) -> list[str]:
    """Canonical period keys mentioned in a text ('6M-2013', 'FY2016', 'Q3-2012'), in order, de-duplicated."""
    out: list[str] = []
    for rx, f in _PERIOD_RES:
        for m in rx.finditer(text or ""):
            k = f(m)
            if k not in out:
                out.append(k)
    return out


def vocab_hash() -> str:
    return hash_obj({"v": AG2_VERSION, "acc": ACCOUNTS, "fam": ACCOUNT_FAMILY, "drv": {k: [v[0], list(v[1])] for k, v in DRIVER_KINDS.items()},
                     "rel": RELATIONS, "dir": DIRECTIONS, "t3": [T3_ACCT, T3_ACT, T3_EFFECT]})
