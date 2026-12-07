"""Document-grounded context (track E-DOC): section-routed passages from the SAME original filing plus deterministic
cross-section checks (ICFR conclusion, auditor change, legal/regulatory disclosures, XBRL forensic ratios, narrative-vs-
statement consistency). Used ONLY by the bannered conditions ``rules_doc`` and ``audit_graph_doc``; the passage-only
track (baseline / rules / graph_* / audit_graph) never sees any of it.

Why a frozen artifact: the context is built ONCE, offline after one cached SEC pass, by ``scripts/recon/data/build_doc_context.py``
into ``<dataset>/doc_context.jsonl``. Runs read that file (no network at run time), so the exact model-visible context
can be inspected and leakage-audited before any paid call, and its SHA-256 is part of the run plan.

Anti-leakage contract (checked again by ``audit_doc_context``):
  1. Text comes ONLY from the source(s) that supplied the example's ``input_source`` evidence, and only when that
     source is an original 10-K / 10-Q / 20-F (never 10-K/A, 10-Q/A, 8-K, AAER, SEC orders, later filings).
  2. XBRL facts are only those whose accession number equals that filing's accession (the numbers as reported in that
     very filing, comparatives included); nothing filed later.
  3. No routed paragraph may share an 8-word shingle with any label-support / explanation-support quote, the gold or
     proposed explanation, or the model-visible input itself (the target passage is excluded; we want *elsewhere*).
  4. Paragraphs matching the hindsight regex (AAER, restatement-of-previously-issued, Item 4.02, ...) are dropped.

Thresholds: the three Beneish (1999) ratios are flagged against the manipulator-sample means reported there
(DSRI 1.465, GMI 1.193, SGI 1.607, TATA 0.031). Every other quantity is reported without a flag.
"""
from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path
from typing import Any, Callable

from ..audit.numbers import extract_amounts
from ..schemas import EvidenceRole, SourceKind, TaskExample
from ..util import hash_obj, sha256_text
from .builder import _HINDSIGHT_RE, _content_tokens, _split_paragraphs

DOC_CONTEXT_VERSION = "doc-context-v1"
DOC_CONTEXT_FILE = "doc_context.jsonl"
ALLOWED_KINDS = {SourceKind.f10k, SourceKind.f10q, SourceKind.f20f}

MAX_PASSAGES = 6
MAX_CHARS = 700
BUDGET = {"FS_NOTE": 2, "MDNA": 1, "RISK": 1, "LEGAL": 1, "CONTROLS": 1, "DOC": 3}
BENEISH = {"DSRI": 1.465, "GMI": 1.193, "SGI": 1.607, "TATA": 0.031}  # Beneish (1999) manipulator-sample means

# ---------------------------------------------------------------------------------------------------------------
# 1. Section routing
# ---------------------------------------------------------------------------------------------------------------
_ITEM_RE = re.compile(r"^\s*ITEM\s+(\d+[A-C]?)\b", re.I)
_PART_RE = re.compile(r"^\s*PART\s+([IVX]+)\b", re.I)
# logical section -> {form family: [(part, item)]}; part None = any
ROUTES: dict[str, dict[str, list[tuple[str | None, str]]]] = {
    "MDNA": {"10-K": [(None, "7")], "10-Q": [("I", "2")]},
    "FS": {"10-K": [(None, "8")], "10-Q": [("I", "1")]},
    "CONTROLS": {"10-K": [(None, "9A")], "10-Q": [("I", "4")]},
    "RISK": {"10-K": [(None, "1A")], "10-Q": [("II", "1A")]},
    "LEGAL": {"10-K": [(None, "3")], "10-Q": [("II", "1")]},
    "ACCOUNTANTS": {"10-K": [(None, "9")], "10-Q": []},
    "GOVERNANCE": {"10-K": [(None, "10")], "10-Q": []},
}
SECTION_TITLES = {"MDNA": "MD&A", "FS": "Financial statements and notes", "CONTROLS": "Controls and procedures",
                  "RISK": "Risk factors", "LEGAL": "Legal proceedings", "ACCOUNTANTS": "Changes in accountants",
                  "GOVERNANCE": "Directors, officers and governance", "DOC": "Same filing (item not identified)"}


def _form_family(kind: SourceKind) -> str:
    return "10-Q" if kind == SourceKind.f10q else "10-K"


def section_spans(text: str, sections: list[dict[str, Any]], kind: SourceKind) -> dict[str, tuple[int, int]]:
    """Logical section -> (start, end) in the extracted text.

    Each heading line 'ITEM n' (tracked under its PART) starts a span; consecutive spans with the same (part, item) are
    merged (running page headers repeat the heading); the longest merged span wins (table-of-contents entries are
    short). 10-Q financial statements without their own 'ITEM 1' line fall back to the PART I span before MD&A."""
    fam = _form_family(kind)
    part = None
    keyed: list[tuple[tuple[str | None, str], int, int]] = []
    part_spans: list[tuple[str, int, int]] = []
    for s in sections:
        lab = s.get("label", "")
        pm, im = _PART_RE.match(lab), _ITEM_RE.match(lab)
        if pm:
            part = pm.group(1).upper()
            part_spans.append((part, s["char_start"], s["char_end"]))
            continue
        if im:
            key = (part if fam == "10-Q" else None, im.group(1).upper())
            if keyed and keyed[-1][0] == key and keyed[-1][2] == s["char_start"]:
                keyed[-1] = (key, keyed[-1][1], s["char_end"])
            else:
                keyed.append((key, s["char_start"], s["char_end"]))
    best: dict[tuple[str | None, str], tuple[int, int]] = {}
    for key, a, b in keyed:
        if key not in best or (b - a) > (best[key][1] - best[key][0]):
            best[key] = (a, b)
    out: dict[str, tuple[int, int]] = {}
    for logical, fams in ROUTES.items():
        for key in fams.get(fam, []):
            if key in best and best[key][1] - best[key][0] > 200:
                out[logical] = best[key]
                break
    if "FS" not in out and fam == "10-Q":
        big = [p for p in part_spans if p[0] == "I" and p[2] - p[1] > 5000]
        if big:
            a, b = max(big, key=lambda p: p[2] - p[1])[1:]
            if "MDNA" in out and out["MDNA"][0] > a:
                b = min(b, out["MDNA"][0])
            out["FS"] = (a, b)
    return out


# ---------------------------------------------------------------------------------------------------------------
# 2. Topic routing + passage selection
# ---------------------------------------------------------------------------------------------------------------
# topic -> (regex over the model-visible input, regex for a financial-statement note heading)
TOPICS: dict[str, tuple[str, str]] = {
    "revenue": (r"\b(revenues?|net sales|sales|bookings|subscriptions?|licen[cs]e)\b", r"revenue recognition|\brevenues?\b"),
    "backlog": (r"\b(backlog|unearned|deferred revenue|remaining performance)\b", r"deferred revenue|unearned revenue|revenue recognition|remaining performance"),
    "margin": (r"\b(gross (margin|profit)|cost of (sales|revenues?|goods))\b", r"inventor|cost of (sales|revenue)"),
    "tax": (r"\b(tax(es)?|effective (tax )?rate)\b", r"income taxes"),
    "depreciation": (r"\b(depreciation|residual values?|useful li(fe|ves)|fleet)\b", r"depreciation|property|revenue earning (vehicles|equipment)|fleet"),
    "goodwill": (r"\b(goodwill|impairment|intangible)\b", r"goodwill|intangible"),
    "liquidity": (r"\b(liquidity|cash (and|resources|flows?)|capital resources|prepayments?|credit facility)\b", r"debt|liquidity|commitments|prepayment"),
    "credit": (r"\b(past due|nonaccrual|non-accrual|allowance|charge-offs?|loans?)\b", r"allowance for (loan|credit)|loans?\b"),
    "related_party": (r"\brelated[- ]part(y|ies)\b", r"related[- ]part"),
    "reserves": (r"\b(reserves?|rebates?|medicaid|contingenc(y|ies)|accru(al|ed))\b", r"contingenc|commitments|rebate|accrued"),
    "security": (r"\b(security|breach(es)?|cyber|hack|unauthori[sz]ed|data privacy|personal (data|information))\b", r""),
    "compliance": (r"\b(complian(ce|t)|regulat(ion|ory)|FDA|license[ds]?|inspection)\b", r"contingenc|commitments"),
    "other_income": (r"\bother \(?(income|expense)", r"other (income|expense)"),
    "income": (r"\b(net income|operating income|net loss|earnings)\b", r""),
}
_LEGAL_RE = re.compile(r"Securities and Exchange Commission|\bSEC\b[^.]{0,60}\b(investigation|inquiry|subpoena)|subpoena|Department of Justice|"
                       r"class action|derivative (action|lawsuit|complaint)|Wells notice|whistleblower", re.I)
_SENT_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z(])")


def input_text(ex: TaskExample) -> str:
    if ex.task == "task1":
        fin = " ".join(str(k) for d in (ex.inputs.get("reported_financials") or {}, ) for k in d)
        return f"{ex.inputs.get('management_attribution', '')}\n{fin.replace('_', ' ')}"
    return ex.inputs.get("passage") or ""


def active_topics(text: str) -> list[str]:
    return [t for t, (q, _h) in TOPICS.items() if re.search(q, text, re.I)]


def _shingles(text: str, n: int = 8) -> set[tuple[str, ...]]:
    toks = re.findall(r"[a-z0-9]+", (text or "").lower())
    return {tuple(toks[i:i + n]) for i in range(max(0, len(toks) - n + 1))}


def _trim(text: str, limit: int = MAX_CHARS) -> str:
    if len(text) <= limit:
        return text
    cut = text[:limit]
    j = max(cut.rfind(". "), cut.rfind(".\n"))
    return cut[: j + 1] if j > limit * 0.5 else cut.rstrip() + " …"


def _note_heading_hits(text: str, span: tuple[int, int], topics: list[str]) -> list[tuple[int, str, str]]:
    """(char offset of the paragraph after the heading, heading line, topic) for note headings in the FS span."""
    hits = []
    a, b = span
    seg = text[a:b]
    pos = 0
    for line in seg.split("\n"):
        ln = line.strip()
        if 4 <= len(ln) <= 110 and not ln.endswith(".") and "|" not in ln:
            for t in topics:
                h = TOPICS[t][1]
                if h and re.search(h, ln, re.I) and (re.match(r"^(note\s*)?\d{1,2}\s*[.:\-—–)]", ln, re.I) or ln[:1].isupper()):
                    hits.append((a + pos + len(line) + 1, ln, t))
                    break
        pos += len(line) + 1
    return hits


def select_passages(text: str, spans: dict[str, tuple[int, int]], query: str, topics: list[str],
                    forbidden: set[tuple[str, ...]]) -> list[dict[str, Any]]:
    """Deterministic, auditable passage routing. Returns <= MAX_PASSAGES dicts with section, offsets, text, why."""
    qtok = _content_tokens(query)
    qsh = _shingles(query)
    topic_res = [re.compile(TOPICS[t][0], re.I) for t in topics]

    def ok(par: str) -> bool:
        # prose only: no table rows, no table captions ("... was as follows:"), nothing hindsight-flavoured or leaky
        if (len(par) < 80 or par.count("|") > 3 or re.search(r":[\W_]*$", par) or re.match(r"^\(\w{1,3}\)\s*\|", par)
                or _HINDSIGHT_RE.search(par)):
            return False
        sh = _shingles(par)
        return not (sh & forbidden) and not (sh & qsh)

    def score(par: str) -> float:
        ptok = _content_tokens(par)
        overlap = len(qtok & ptok)
        topic_hits = sum(1 for r in topic_res if r.search(par))
        return overlap / (len(ptok) ** 0.5 + 1.0) + 0.6 * topic_hits + (0.25 if extract_amounts(par) else 0.0)

    out: list[dict[str, Any]] = []
    used: set[int] = set()

    def add(section: str, cs: int, par: str, why: str, focus: re.Pattern[str] | None = None) -> None:
        off, txt = _best_window(par, score if focus is None else (lambda s: 1.0 if focus.search(s) else 0.0))
        out.append({"section": section, "section_title": SECTION_TITLES[section], "char_start": cs + off,
                    "char_end": cs + off + len(txt.removesuffix(" …")), "text": txt, "why": why})
        used.add(cs)

    # (a) financial-statement notes whose heading matches an active topic (first prose paragraph after the heading)
    if "FS" in spans and topics:
        n = 0
        for start, heading, t in _note_heading_hits(text, spans["FS"], topics):
            if n >= BUDGET["FS_NOTE"]:
                break
            for par, cs, _ce in _split_paragraphs(text[start:min(spans["FS"][1], start + 6000)]):
                cs += start
                if cs in used or not ok(par):
                    continue
                add("FS", cs, par, f"note heading '{heading[:60]}' matches topic '{t}'")
                n += 1
                break
    # (b) best-scoring paragraph per remaining section (topic + lexical overlap with the input). When the filing's item
    # headings could not be found (exhibit-style annual reports, headings inside tables), fall back to the whole filing.
    routed = [s for s in ("MDNA", "RISK", "LEGAL") if s in spans]
    if "MDNA" not in spans and "FS" not in spans:
        spans = {**spans, "DOC": (0, len(text))}
        routed.append("DOC")
    for section in routed:
        if len(out) >= MAX_PASSAGES:
            continue
        a, b = spans[section]
        cands = []
        for par, cs, _ce in _split_paragraphs(text[a:b]):
            cs += a
            if cs in used or not ok(par):
                continue
            if section == "LEGAL" and not (_LEGAL_RE.search(par) or score(par) >= 1.0):
                continue
            sc = score(par) + (1.0 if section == "LEGAL" and _LEGAL_RE.search(par) else 0.0)
            if sc >= 0.9:
                cands.append((sc, cs, par))
        cands.sort(key=lambda x: (-x[0], x[1]))
        for sc, cs, par in cands[: BUDGET[section]]:
            add(section, cs, par, f"score {sc:.2f} (topic/lexical match)")
    # (c) controls: the routine "controls are effective" conclusion is already quoted by the ICFR check, so a passage is
    # added only when the section discloses a weakness / an ineffective conclusion (window starts at that sentence)
    if "CONTROLS" in spans and len(out) < MAX_PASSAGES:
        a, b = spans["CONTROLS"]
        for par, cs, _ce in _split_paragraphs(text[a:b]):
            if _WEAKNESS_RE.search(par) and ok(par):
                add("CONTROLS", cs + a, par, "controls section discloses a weakness / ineffective conclusion", focus=_WEAKNESS_RE)
                break
    return out[:MAX_PASSAGES]


_MW_NEGATED = re.compile(r"\b(no|not|did not|has not|have not|without|any)\b[^.]{0,60}material weakness|"
                         r"material weakness(es)?[^.]{0,40}\b(was|were|has|have) not\b|\bis a deficiency\b|"
                         r"\brisk that a material weakness exists?\b", re.I)  # auditor-report boilerplate
_WEAKNESS_RE = re.compile(r"material weakness(es)?\b[^.]{0,200}\b(identified|existed|exists|did not maintain|as a result)|"
                          r"\b(were|was|are|is) not effective\b|\bineffective\b", re.I)


def _best_window(par: str, scorer: Callable[[str], float], limit: int = MAX_CHARS) -> tuple[int, str]:
    """(offset within par, text) of a <= limit window that starts at the best-scoring sentence (or the paragraph start
    when it fits). The text is always a verbatim slice of par, plus ' …' when cut mid-sentence."""
    if len(par) <= limit:
        return 0, par
    starts = [0] + [m.end() for m in _SENT_RE.finditer(par)]
    best = max(starts, key=lambda s: (scorer(par[s:s + 300]), -s))
    # keep one sentence of lead-in when it still fits
    prev = [s for s in starts if s < best]
    st = prev[-1] if prev and best - prev[-1] < limit // 3 else best
    return st, _trim(par[st:], limit)


# ---------------------------------------------------------------------------------------------------------------
# 3. Deterministic text checks
# ---------------------------------------------------------------------------------------------------------------
def text_checks(text: str, spans: dict[str, tuple[int, int]]) -> list[dict[str, Any]]:
    checks: list[dict[str, Any]] = []
    if "CONTROLS" in spans:
        seg = text[slice(*spans["CONTROLS"])]
        sents = _SENT_RE.split(re.sub(r"\s+", " ", seg))
        concl = [s for s in sents if re.search(r"\b(concluded|determined)\b", s, re.I) and re.search(r"\beffective\b", s, re.I)]
        mw_all = [s for s in sents if re.search(r"material weakness", s, re.I) and not _MW_NEGATED.search(s)]
        mw = [s for s in mw_all if re.search(r"\b(identified|existed|exists|did not maintain|as a result of|due to|because of)\b", s, re.I)
              and not re.search(r"\bremediat", s, re.I)]
        remediated = [s for s in mw_all if re.search(r"\bremediat", s, re.I)]
        not_eff = [s for s in concl if re.search(r"\bnot effective\b|\bineffective\b", s, re.I)]
        if not_eff:
            status, ev, flag = "not_effective", not_eff[0], True
        elif mw:
            status, ev, flag = "material_weakness_disclosed", mw[0], True
        elif remediated:
            status, ev, flag = "prior_weakness_remediation_described", remediated[0], None
        elif concl:
            status, ev, flag = "effective", concl[0], False
        else:
            status, ev, flag = "no_conclusion_found", "", None
        checks.append({"id": "ICFR", "name": "Controls conclusion (Item 9A / 10-Q Item 4)", "value": status, "flag": flag,
                       "evidence": _trim(ev, 300)})
    if "ACCOUNTANTS" in spans:
        body = re.sub(r"\s+", " ", text[slice(*spans["ACCOUNTANTS"])]).strip()
        body = re.sub(r"^ITEM\s+9\.?[^|]*?(Financial Disclosure|Accountants)[\s|.]*", "", body, flags=re.I)
        none = bool(re.search(r"\b(none|not applicable|no (changes|disagreements))\b", body[:300], re.I)) or len(body) < 40
        checks.append({"id": "AUDITOR_CHANGE", "name": "Changes in / disagreements with accountants (Item 9)",
                       "value": "none_reported" if none else "disclosed", "flag": not none, "evidence": _trim(body, 300)})
    hits: list[str] = []
    for sec in ("LEGAL", "RISK"):
        if sec in spans:
            seg = re.sub(r"\s+", " ", text[slice(*spans[sec])])
            hits += [s for s in _SENT_RE.split(seg) if _LEGAL_RE.search(s)]
    checks.append({"id": "REGULATORY_MENTIONS", "name": "Sentences in Legal proceedings / Risk factors naming SEC, DOJ, "
                   "subpoenas, class or derivative actions", "value": len(hits), "flag": None,
                   "evidence": _trim(hits[0], 300) if hits else ""})
    return checks


# ---------------------------------------------------------------------------------------------------------------
# 4. XBRL forensic checks (facts of THIS accession only)
# ---------------------------------------------------------------------------------------------------------------
CONCEPTS = {
    "revenue": ["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax", "SalesRevenueNet", "SalesRevenueGoodsNet",
                "RevenueFromContractWithCustomerIncludingAssessedTax", "SalesRevenueServicesNet"],
    "receivables": ["AccountsReceivableNetCurrent", "ReceivablesNetCurrent", "AccountsReceivableNet"],
    "net_income": ["NetIncomeLoss", "ProfitLoss"],
    "ocf": ["NetCashProvidedByUsedInOperatingActivities", "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations"],
    "cogs": ["CostOfRevenue", "CostOfGoodsAndServicesSold", "CostOfGoodsSold", "CostOfServices"],
    "gross_profit": ["GrossProfit"],
    "inventory": ["InventoryNet"],
    "assets": ["Assets"],
    "tax": ["IncomeTaxExpenseBenefit"],
    "pretax": ["IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest",
               "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments"],
}


def _d(s: str) -> date:
    return date.fromisoformat(s)


def _facts_for(cf: dict[str, Any], concept: str, accn: str) -> list[dict[str, Any]]:
    node = (cf.get("facts", {}).get("us-gaap", {}) or {}).get(concept) or {}
    out = []
    for it in (node.get("units") or {}).get("USD", []):
        if it.get("accn") == accn:
            out.append({"concept": concept, "start": it.get("start"), "end": it["end"], "val": it["val"], "accn": accn,
                        "form": it.get("form"), "filed": it.get("filed"), "fy": it.get("fy"), "fp": it.get("fp")})
    return out


def _flow_pair(cf: dict[str, Any], key: str, accn: str) -> tuple[dict, dict] | None:
    """(current, prior-year) duration facts of the same length for the first concept in CONCEPTS[key] that has both."""
    for c in CONCEPTS[key]:
        fs = [f for f in _facts_for(cf, c, accn) if f["start"]]
        if not fs:
            continue
        end = max(_d(f["end"]) for f in fs)
        cur = sorted([f for f in fs if _d(f["end"]) == end], key=lambda f: -(_d(f["end"]) - _d(f["start"])).days)
        for f in cur:
            dur = (_d(f["end"]) - _d(f["start"])).days
            for p in fs:
                pdur = (_d(p["end"]) - _d(p["start"])).days
                if abs(pdur - dur) <= 20 and 345 <= (end - _d(p["end"])).days <= 385:
                    return f, p
    return None


def _instant_pair(cf: dict[str, Any], key: str, accn: str, end: date) -> tuple[dict, dict] | None:
    """(at `end`, ~one year earlier) instant facts; None when this filing does not report a year-earlier balance."""
    for c in CONCEPTS[key]:
        fs = [f for f in _facts_for(cf, c, accn) if not f["start"]]
        cur = [f for f in fs if _d(f["end"]) == end]
        prv = [f for f in fs if 345 <= (end - _d(f["end"])).days <= 385]
        if cur and prv:
            return cur[0], prv[0]
    return None


def _instant_at(cf: dict[str, Any], key: str, accn: str, end: date) -> dict | None:
    for c in CONCEPTS[key]:
        for f in _facts_for(cf, c, accn):
            if not f["start"] and _d(f["end"]) == end:
                return f
    return None


def xbrl_checks(cf: dict[str, Any] | None, accn: str | None) -> dict[str, Any]:
    if not cf or not accn:
        return {"status": "unavailable", "reason": "no companyfacts or no accession number", "checks": [], "facts_used": []}
    used: list[dict[str, Any]] = []
    checks: list[dict[str, Any]] = []
    n_any = sum(len(_facts_for(cf, c, accn)) for cs in CONCEPTS.values() for c in cs)
    if n_any == 0:
        return {"status": "unavailable", "reason": "no XBRL facts tagged with this accession", "checks": [], "facts_used": []}
    rev = _flow_pair(cf, "revenue", accn)
    sgi = None
    if rev:
        (r1, r0) = rev
        used += [r1, r0]
        end = _d(r1["end"])
        period = f"{r1['start']}..{r1['end']} vs {r0['start']}..{r0['end']}"
        sgi = r1["val"] / r0["val"] if r0["val"] else None
        if sgi is not None:
            checks.append({"id": "SGI", "name": "Sales growth index (revenue_t / revenue_t-1)", "value": round(sgi, 3),
                           "threshold": BENEISH["SGI"], "flag": sgi > BENEISH["SGI"], "period": period,
                           "inputs": [r1["concept"]]})
        ar = _instant_pair(cf, "receivables", accn, end)
        if ar and sgi:
            used += list(ar)
            dsri = (ar[0]["val"] / r1["val"]) / (ar[1]["val"] / r0["val"]) if ar[1]["val"] and r1["val"] else None
            if dsri is not None:
                checks.append({"id": "DSRI", "name": "Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1)",
                               "value": round(dsri, 3), "threshold": BENEISH["DSRI"], "flag": dsri > BENEISH["DSRI"],
                               "period": f"AR at {ar[0]['end']} vs {ar[1]['end']}", "inputs": [ar[0]["concept"], r1["concept"]]})
        gp = _flow_pair(cf, "gross_profit", accn)
        cg = None if gp else _flow_pair(cf, "cogs", accn)
        gm1 = gm0 = None
        if gp and gp[0]["end"] == r1["end"] and r1["val"] and r0["val"]:
            used += list(gp)
            gm1, gm0 = gp[0]["val"] / r1["val"], gp[1]["val"] / r0["val"]
        elif cg and cg[0]["end"] == r1["end"] and r1["val"] and r0["val"]:
            used += list(cg)
            gm1, gm0 = (r1["val"] - cg[0]["val"]) / r1["val"], (r0["val"] - cg[1]["val"]) / r0["val"]
        if gm1 and gm0 and gm1 > 0:
            gmi = gm0 / gm1
            checks.append({"id": "GMI", "name": "Gross margin index (gross margin_t-1 / gross margin_t)", "value": round(gmi, 3),
                           "threshold": BENEISH["GMI"], "flag": gmi > BENEISH["GMI"], "period": period,
                           "gross_margin_t": round(gm1, 4), "gross_margin_t-1": round(gm0, 4)})
        inv = _instant_pair(cf, "inventory", accn, end)
        if inv and inv[1]["val"] and sgi:
            used += list(inv)
            checks.append({"id": "INVENTORY_VS_SALES", "name": "Inventory growth minus revenue growth",
                           "value": round(inv[0]["val"] / inv[1]["val"] - sgi, 4), "flag": None,
                           "period": f"inventory at {inv[0]['end']} vs {inv[1]['end']}"})
    ni, ocf = _flow_pair(cf, "net_income", accn), _flow_pair(cf, "ocf", accn)
    if ni and ocf and ni[0]["end"] == ocf[0]["end"]:
        used += [ni[0], ocf[0]]
        n1, o1 = ni[0]["val"], ocf[0]["val"]
        checks.append({"id": "OCF_VS_NI", "name": "Operating cash flow vs net income (same period)", "value":
                       {"net_income": n1, "operating_cash_flow": o1, "ocf_minus_ni": o1 - n1},
                       "flag": bool(n1 > 0 and o1 < 0), "flag_rule": "net income positive while operating cash flow negative",
                       "period": f"{ni[0]['start']}..{ni[0]['end']}"})
        ta = _instant_at(cf, "assets", accn, _d(ni[0]["end"]))
        if ta and ta["val"]:
            used.append(ta)
            tata = (n1 - o1) / ta["val"]
            annual = (_d(ni[0]["end"]) - _d(ni[0]["start"])).days >= 300  # Beneish's TATA is an annual ratio
            checks.append({"id": "TATA", "name": "Total accruals to total assets ((net income - OCF) / assets)",
                           "value": round(tata, 4), "threshold": BENEISH["TATA"] if annual else None,
                           "flag": (tata > BENEISH["TATA"]) if annual else None,
                           "period": f"{ni[0]['start']}..{ni[0]['end']}; assets at {ta['end']}"
                                     + ("" if annual else " (interim period: not compared with the annual threshold)")})
    tx, pt = _flow_pair(cf, "tax", accn), _flow_pair(cf, "pretax", accn)
    if tx and pt and tx[0]["end"] == pt[0]["end"] and pt[0]["val"] and pt[1]["val"]:
        used += [tx[0], tx[1], pt[0], pt[1]]
        checks.append({"id": "EFFECTIVE_TAX_RATE", "name": "Effective tax rate from XBRL (tax / pre-tax income)",
                       "value": {"t": round(tx[0]["val"] / pt[0]["val"], 4), "t-1": round(tx[1]["val"] / pt[1]["val"], 4)},
                       "flag": None, "period": f"{pt[0]['start']}..{pt[0]['end']} vs {pt[1]['start']}..{pt[1]['end']}"})
    uniq = {(f["concept"], f["start"], f["end"], f["val"]): f for f in used}
    return {"status": "ok" if rev else "partial", "reason": "" if rev else "no current/prior revenue pair (e.g. bank)",
            "checks": checks, "facts_used": list(uniq.values()), "revenue_pair": list(rev) if rev else None}


def narrative_consistency(query: str, cf: dict[str, Any] | None, accn: str | None, xb: dict[str, Any]) -> list[dict[str, Any]]:
    """MD&A-vs-statement cross-check: (a) stated dollar amounts found among THIS filing's XBRL values (rounding to the
    stated precision); (b) stated revenue direction vs the XBRL revenue change."""
    out: list[dict[str, Any]] = []
    if not cf or not accn or xb.get("status") == "unavailable":
        return out
    vals: list[tuple[float, str]] = []
    for cs in CONCEPTS.values():
        for c in cs:
            vals += [(float(f["val"]), c) for f in _facts_for(cf, c, accn)]
    node = cf.get("facts", {}).get("us-gaap", {}) or {}
    for c, n in node.items():  # all USD facts of this accession, not only the forensic concepts
        for it in (n.get("units") or {}).get("USD", []):
            if it.get("accn") == accn:
                vals.append((float(it["val"]), c))
    amts = [a for a in extract_amounts(query) if a.has_currency and not a.is_percent and a.value >= 1e5][:8]
    if amts:
        found, missing = [], []
        for a in amts:
            tol = max(abs(a.value) * 0.005, 0.5 * a.multiplier * (0.1 if "." in a.raw else 1.0))
            hit = next((c for v, c in vals if abs(abs(v) - abs(a.value)) <= tol), None)
            (found if hit else missing).append({"amount": a.raw, "concept": hit} if hit else {"amount": a.raw})
        out.append({"id": "AMOUNTS_IN_STATEMENTS", "name": "Dollar amounts in the input that match a value tagged in this "
                    "filing's financial statements (XBRL)", "value": {"matched": found, "unmatched": missing}, "flag": None})
    rp = xb.get("revenue_pair")
    if rp and re.search(TOPICS["revenue"][0], query, re.I):
        up = re.search(r"\b(increas|grew|grow|rose|higher|improv)", query, re.I)
        down = re.search(r"\b(decreas|declin|fell|lower|down)\b", query, re.I)
        xup = rp[0]["val"] > rp[1]["val"]
        if up or down:
            stated = "up" if up and not down else "down" if down and not up else "mixed"
            out.append({"id": "REVENUE_DIRECTION", "name": "Direction words in the input vs XBRL revenue change",
                        "value": {"stated": stated, "xbrl": "up" if xup else "down"},
                        "flag": stated in ("up", "down") and stated != ("up" if xup else "down")})
    return out


# ---------------------------------------------------------------------------------------------------------------
# 5. Build / audit / load
# ---------------------------------------------------------------------------------------------------------------
def _forbidden(ds: Any, ex: TaskExample) -> set[tuple[str, ...]]:
    sh: set[tuple[str, ...]] = set()
    for eid in ex.evidence_ids:
        ev = ds.evidence.get(eid)
        if ev is not None and ev.role != EvidenceRole.input_source:
            sh |= _shingles(ev.quote)
    for s in (ex.gold_explanation, ex.proposed_explanation):
        sh |= _shingles(s or "")
    return sh


def input_sources(ds: Any, ex: TaskExample) -> list[Any]:
    sids = sorted({ds.evidence[e].source_id for e in ex.evidence_ids if e in ds.evidence and ds.evidence[e].role == EvidenceRole.input_source})
    return [ds.sources[s] for s in sids if s in ds.sources]


_EDGAR_RE = re.compile(r"/Archives/edgar/data/(\d+)/(\d{18})/")


def filing_ids(src: Any) -> tuple[str | None, str | None]:
    """(CIK, accession) from the source record, else from its EDGAR archive URL; None when neither has it."""
    cik, accn = (src.extra or {}).get("cik"), src.accession_number
    m = _EDGAR_RE.search(src.url or "")
    if m:
        cik = cik or m.group(1)
        accn = accn or f"{m.group(2)[:10]}-{m.group(2)[10:12]}-{m.group(2)[12:]}"
    return cik, accn


def build_doc_context(ds: Any, ex: TaskExample, get_companyfacts: Callable[[str], dict[str, Any] | None]) -> dict[str, Any]:
    if ex.task == "task3":
        return {"example_id": ex.example_id, "status": "not_applicable", "reason": "Task 3 input is the enforcement narrative"}
    srcs = [s for s in input_sources(ds, ex) if s.kind in ALLOWED_KINDS]
    if not srcs:
        return {"example_id": ex.example_id, "status": "no_original_filing", "reason": "no 10-K/10-Q/20-F input source"}
    src = srcs[0]
    text = ds.text_of(src) or ""
    spans = section_spans(text, src.sections or [], src.kind)
    query = input_text(ex)
    topics = active_topics(query)
    passages = select_passages(text, spans, query, topics, _forbidden(ds, ex))
    cik, accn = filing_ids(src)
    cf = get_companyfacts(cik) if cik and accn else None
    xb = xbrl_checks(cf, accn)
    checks = text_checks(text, spans) + xb["checks"] + narrative_consistency(query, cf, accn, xb)
    return {
        "example_id": ex.example_id, "task": ex.task, "status": "ok", "version": DOC_CONTEXT_VERSION,
        "source_id": src.source_id, "kind": src.kind.value, "document_date": src.document_date,
        "accession_number": accn, "cik": cik, "text_sha256": src.text_sha256, "topics": topics,
        "sections_found": {k: list(v) for k, v in spans.items()},
        "passages": passages, "checks": checks,
        "xbrl": {"status": xb["status"], "reason": xb["reason"], "facts_used": xb["facts_used"]},
    }


def audit_doc_context(ds: Any, ex: TaskExample, ctx: dict[str, Any]) -> list[str]:
    """Re-check the anti-leakage contract on a built context. Returns problems (empty = clean)."""
    if ctx.get("status") != "ok":
        return []
    probs: list[str] = []
    src = ds.sources.get(ctx["source_id"])
    if src is None or src.kind not in ALLOWED_KINDS:
        probs.append(f"source {ctx['source_id']} is not an original 10-K/10-Q/20-F")
        return probs
    if src.source_id not in {s.source_id for s in input_sources(ds, ex)}:
        probs.append("context source is not the example's input source")
    text = ds.text_of(src) or ""
    if src.text_sha256 != ctx.get("text_sha256"):
        probs.append("text_sha256 changed since the context was built")
    forb = _forbidden(ds, ex)
    for p in ctx["passages"]:
        body = p["text"].removesuffix(" …")
        if text[p["char_start"]:p["char_start"] + len(body)] != body:
            probs.append(f"passage at {p['char_start']} is not a verbatim slice of the input filing")
        if _shingles(p["text"]) & forb:
            probs.append(f"passage at {p['char_start']} shares an 8-word shingle with label/explanation evidence")
        if _HINDSIGHT_RE.search(p["text"]):
            probs.append(f"passage at {p['char_start']} matches the hindsight regex")
    _cik, accn = filing_ids(src)
    for f in ctx["xbrl"]["facts_used"]:
        if f["accn"] != accn:
            probs.append(f"XBRL fact {f['concept']} from accession {f['accn']} (filing is {accn})")
        if src.document_date and f.get("filed") and f["filed"] > src.document_date:
            probs.append(f"XBRL fact {f['concept']} filed {f['filed']} after the filing date {src.document_date}")
    return probs


def load_doc_contexts(dataset_dir: str | Path) -> tuple[dict[str, dict[str, Any]], str]:
    """{example_id: context}, sha256 of the file. Raises FileNotFoundError when the artifact was never built."""
    p = Path(dataset_dir) / DOC_CONTEXT_FILE
    raw = p.read_text(encoding="utf-8")
    rows = [json.loads(line) for line in raw.splitlines() if line.strip()]
    return {r["example_id"]: r for r in rows}, sha256_text(raw)


def _fmt_val(v: Any) -> str:
    if isinstance(v, dict):
        return ", ".join(f"{k}={_fmt_val(x)}" for k, x in v.items())
    if isinstance(v, list):
        return "; ".join(_fmt_val(x) for x in v) or "none"
    if isinstance(v, float):
        return f"{v:,.4g}"
    if isinstance(v, int) and abs(v) >= 10000:
        return f"{v:,}"
    return str(v)


def render_checks(ctx: dict[str, Any]) -> str:
    """Plain-text block of the deterministic checks (numbers are model-visible and citable)."""
    lines = [f"Deterministic checks computed from the same filing ({ctx.get('kind')} filed {ctx.get('document_date') or 'undated'}; "
             f"XBRL: {ctx['xbrl']['status']}{(' - ' + ctx['xbrl']['reason']) if ctx['xbrl'].get('reason') else ''}):"]
    for c in ctx.get("checks", []):
        thr = f" (Beneish 1999 manipulator mean {c['threshold']})" if c.get("threshold") is not None else ""
        flag = "" if c.get("flag") is None else ("  [FLAG]" if c["flag"] else "  [no flag]")
        per = f" [{c['period']}]" if c.get("period") else ""
        ev = f' Evidence: "{c["evidence"]}"' if c.get("evidence") else ""
        lines.append(f"- {c['id']}: {c['name']} = {_fmt_val(c['value'])}{thr}{per}{flag}.{ev}")
    return "\n".join(lines)


def to_extra_passages(ctx: dict[str, Any]) -> list[dict[str, Any]]:
    """Context -> the extra_passages format of build_deterministic_graph (E-mode); checks become one passage too."""
    if ctx.get("status") != "ok":
        return []
    out = [{"source_id": ctx["source_id"], "kind": ctx["kind"], "title": f"{ctx['kind']} filed {ctx.get('document_date') or 'undated'}",
            "section": p["section_title"], "label": f"{ctx['kind']} {p['section_title']} chars {p['char_start']}-{p['char_end']}",
            "text": p["text"], "char_start": p["char_start"], "char_end": p["char_end"], "text_sha256": ctx["text_sha256"]}
           for p in ctx["passages"]]
    if ctx.get("checks"):
        out.append({"source_id": f"{ctx['source_id']}#checks", "kind": ctx["kind"], "title": "Deterministic cross-section checks",
                    "section": "Deterministic checks (Item 8 XBRL, Item 9A, Item 9, Item 1A/3)", "label": "deterministic checks",
                    "text": render_checks(ctx), "char_start": None, "char_end": None, "text_sha256": None})
    return out


def render_doc_block(ctx: dict[str, Any]) -> str:
    """Context block for the one-call ``rules_doc`` prompt."""
    if ctx.get("status") != "ok":
        return f"ADDITIONAL CONTEXT FROM THE SAME FILING: none available ({ctx.get('reason', ctx.get('status'))})."
    parts = [f"ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING ({ctx['kind']} filed {ctx.get('document_date') or 'undated'}; "
             "nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself."]
    for i, p in enumerate(ctx["passages"], 1):
        parts.append(f"[C{i} | {p['section_title']}]\n{p['text']}")
    if ctx.get("checks"):
        parts.append(render_checks(ctx))
    return "\n\n".join(parts)


def doc_context_hash() -> str:
    """Hash of the routing/check configuration (goes into the method's public_dict)."""
    return hash_obj({"v": DOC_CONTEXT_VERSION, "routes": ROUTES, "topics": TOPICS, "budget": BUDGET, "beneish": BENEISH,
                     "max": [MAX_PASSAGES, MAX_CHARS], "concepts": CONCEPTS})
