"""Closed accounting vocabulary: account hub name -> alias regex (case-insensitive).

Every ACCOUNT node in a filing graph comes from this list, so the same filing always gives the same graph.
Add a topic by adding one line here; nothing else changes.
"""
from __future__ import annotations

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
