"""The red-flag catalogue for Task 4. Every rule cites the published work it comes from.

kind "numeric": computed from two table rows (current vs prior year), thresholds are arguments, not hidden constants.
kind "text":    a regular expression over one paragraph.
`weight` only orders flags of different rules when ranking; it is not a probability.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Rule:
    id: str
    name: str
    kind: str
    source: str
    meaning: str
    weight: float
    threshold: float | None = None
    pattern: str | None = None


BENEISH = "Beneish (1999), The Detection of Earnings Manipulation, Financial Analysts Journal 55(5)"
DECHOW = "Dechow, Ge, Larson & Sloan (2011), Predicting Material Accounting Misstatements, Contemporary Accounting Research 28(1)"
SLOAN = "Sloan (1996), Do Stock Prices Fully Reflect Information in Accruals and Cash Flows about Future Earnings?, The Accounting Review 71(3)"
SCHILIT = "Schilit & Perler, Financial Shenanigans (McGraw-Hill)"
AS2110 = "PCAOB AS 2110 / AICPA AU-C 240 (SAS 99), fraud risk factors"
SEC33_8350 = "SEC Release 33-8350 (2003), Commission Guidance Regarding MD&A"
DOYLE = "Doyle, Ge & McVay (2007), Determinants of weaknesses in internal control over financial reporting, Journal of Accounting and Economics 44"

RULES: list[Rule] = [
    Rule("N1", "Receivables grow faster than revenue", "numeric", f"{BENEISH} (DSRI); {DECHOW} (change in receivables)",
         "Receivables up much more than revenue can mean revenue booked before cash is likely to arrive.", 3.0, 0.20),
    Rule("N2", "Inventory grows faster than cost of revenue", "numeric", f"{BENEISH} (AQI/GMI context); {DECHOW} (change in inventory); {SCHILIT}",
         "Inventory building faster than cost of sales can mean unsold or overvalued stock.", 2.0, 0.20),
    Rule("N3", "Gross margin deteriorates", "numeric", f"{BENEISH} (GMI)",
         "Prior-year gross margin divided by current: above the threshold means margin fell, a pressure to manage earnings.", 2.0, 1.10),
    Rule("N4", "Very high revenue growth", "numeric", f"{BENEISH} (SGI)",
         "Fast growth raises pressure to keep growing and the chance of aggressive recognition.", 1.5, 1.30),
    Rule("N5", "Accruals large relative to assets", "numeric", f"{SLOAN}; {BENEISH} (TATA)",
         "(Net income - operating cash flow) / total assets: profit not backed by cash.", 3.0, 0.10),
    Rule("N6", "Deferred revenue falls while revenue grows", "numeric", SCHILIT,
         "Releasing deferred revenue can pull future revenue forward.", 2.0, 0.10),
    Rule("N7", "Positive income, negative operating cash flow", "numeric", f"{SLOAN}; {DECHOW}",
         "Reported profit with cash going out.", 2.5, None),
    Rule("T1", "Going-concern doubt", "text", AS2110, "Financial pressure on the company.", 2.0, None,
         r"\bsubstantial doubt\b|\bgoing concern\b"),
    Rule("T2", "Internal-control weakness", "text", f"{DOYLE}; {AS2110}", "Controls that failed or were not effective.", 3.0, None,
         r"\bmaterial weakness(es)?\b|\bnot effective\b|\bineffective\b.{0,40}\bcontrols?\b"),
    Rule("T3", "Auditor change or disagreement", "text", AS2110, "A change in auditors, or a disagreement with them.", 2.0, None,
         r"\b(dismiss(ed|al)|resign(ed|ation)|engaged)\b.{0,80}\b(independent registered|auditor|accounting firm)\b|\bdisagreements? with\b.{0,40}\b(accountants|auditors?)\b"),
    Rule("T4", "Related-party dealings", "text", AS2110, "Dealings with insiders or affiliates outside the ordinary course.", 1.5, None,
         r"\brelated[- ]part(y|ies)\b"),
    Rule("T5", "Change in accounting policy or estimate", "text", f"{SCHILIT}; {AS2110}", "A new policy or estimate that moves reported earnings.", 2.0, None,
         r"\bchange in (accounting )?(estimate|principle|policy)\b|\bchanged (its|our) (estimate|assumption|method)\b|\bchange in useful li(fe|ves)\b|\brevis(ed|ion of) (its|our)? ?estimates?\b"),
    Rule("T6", "Unquantified driver in MD&A", "text", SEC33_8350,
         "A change is attributed to a driver with no amount (MD&A should quantify the reasons for material changes).", 1.0, None,
         r"^(?!.*\d).*\b(increase[sd]?|decrease[sd]?|improve(d|ment)|decline[sd]?)\b.{0,80}\b(primarily|mainly|largely|principally) (due to|attributable to|driven by|result of)\b"),
    Rule("T7", "Earnings-target pressure", "text", f"{DECHOW} (incentives); {AS2110}", "Language about meeting expectations or guidance.", 1.5, None,
         r"\b(meet|met|exceed|missed?)\b.{0,40}\b(analyst|consensus|expectations|guidance|earnings targets?)\b"),
    Rule("T8", "Regulatory inquiry or restatement", "text", AS2110, "A subpoena, SEC inquiry or restatement is mentioned.", 3.0, None,
         r"\bsubpoena\b|\bWells notice\b|\bformal (order of )?investigation\b|\brestate(d|ment)\b|\bSEC (inquiry|investigation)\b"),
    Rule("T9", "Unusual or non-recurring gain", "text", SCHILIT, "A one-off item that lifts earnings.", 1.5, None,
         r"\b(one[- ]time|non[- ]?recurring|unusual or infrequent)\b.{0,60}\b(gain|benefit|income|credit)\b"),
]
BY_ID = {r.id: r for r in RULES}
