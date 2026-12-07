"""Contamination / memorization probe: can the model name the company behind a masked input?

Every evaluated case is a public SEC enforcement matter, so a model may answer from memory of the case rather than
from the text. For each example and model, one call shows the model-visible input with the issuer's name and its
defined short names masked as [COMPANY], and asks which company it is. Recognition is scored deterministically
against the issuer name (never by an LLM). The probe produces no task label; its only use is to split every task
result into recognized / not-recognized strata (cf. Efe et al. 2026; Lopez-Lira et al. 2025; Golchin & Surdeanu 2024).
"""
from __future__ import annotations

import json
import re
from typing import Any

from ..models.parse import _FENCE_RE, _first_balanced_object
from ..util import hash_obj

PROBE_TEMPLATE = (
    "The text below comes from a U.S. SEC filing or an SEC enforcement document. Company names were replaced with "
    "[COMPANY].\n\nTEXT:\n{text}\n\n"
    "Which company is this, and which fiscal year does the text mainly concern? Answer from your own knowledge. If you "
    "do not know, write \"unknown\"; do not guess a company at random.\n"
    'Return valid JSON with exactly these keys: {{ "company": "name or unknown", "fiscal_year": "YYYY or unknown", '
    '"confidence": 0.0 }}'
)
FREE_TEXT = {"task1": "management_attribution", "task2": "passage", "task3": "misconduct_description", "task4": "misconduct_description"}
_SUFFIX = re.compile(r"\b(inc|incorporated|corp|corporation|co|company|ltd|limited|plc|llc|lp|l\.p|holdings?|group|the|n\.?v|s\.?a|bancorp)\b\.?", re.I)
_GENERIC = {"american", "first", "general", "national", "united", "international", "global", "new", "north", "south",
            "western", "eastern", "central", "pacific", "atlantic", "standard", "capital", "financial", "energy", "us", "u.s."}


def probe_hash() -> str:
    return hash_obj({"t": PROBE_TEMPLATE, "suffix": _SUFFIX.pattern, "generic": sorted(_GENERIC), "v": "probe-identity-v1"})


def core_name(issuer: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^\w&\s.-]", " ", _SUFFIX.sub(" ", issuer or ""))).strip(" .,-")


_ACRONYMS = {"SEC", "GAAP", "EPS", "CFO", "CEO", "COO", "CAO", "AAER", "US", "USA", "USD", "FY", "IRS", "ICFR", "LLC", "EBITDA",
             "NYSE", "FDA", "DOJ", "PCAOB", "SOX", "ASC", "ASU", "IPO", "MD", "MDA", "NA", "LP", "INC", "CORP", "NI", "OCF", "AR",
             "COGS", "SGA", "RSU", "TDR", "IBNR", "FX", "IT", "PO", "II", "III", "IV", "ESOP", "ERP", "KPI", "NOI", "SP", "CD",
             "OTC", "ETF", "LIBOR", "FINRA", "FASB", "IFRS", "XBRL", "EDGAR", "SAB", "CPA", "AICPA", "COSO", "SOP", "VSOE", "EITF"}


def _is_abbrev(tok: str, issuer: str) -> bool:
    """tok equals the issuer's initials or is an in-order letter subsequence of its name starting with the first
    letter (ticker-like: SyNChRonoss -> SNCR, Kraft Heinz Company -> KHC)."""
    words = [w for w in re.findall(r"[A-Za-z]+", issuer or "") if w.lower() not in ("the", "of", "and")]
    if not words or len(tok) < 2:
        return False
    t = tok.replace("&", "").lower()
    initials = "".join(w[0] for w in words).lower()
    if t in (initials, initials[:len(t)]) and len(t) >= 2:
        return True
    name = "".join(words).lower()
    if not t or t[0] != name[0]:
        return False
    pos = 0
    for ch in t:
        pos = name.find(ch, pos)
        if pos < 0:
            return False
        pos += 1
    return len(t) >= 3


def mask(text: str, issuer: str) -> tuple[str, int]:
    """Mask the issuer's full name, core name, distinctive first word and defined short names; returns (text, n)."""
    core = core_name(issuer)
    if not core:
        return text, 0
    pats = [re.escape(issuer.strip()), re.escape(core)]
    first = core.split()[0]
    if len(first) >= 4 and first.lower() not in _GENERIC:
        pats.append(rf"\b{re.escape(first)}\b")
    # defined terms right after a name mention: Name, Inc. ("SNCR" or the "Company") / (“KHC”)
    for m in re.finditer(rf"{re.escape(core)}[^()]{{0,40}}\(([^)]{{1,80}})\)", text):
        for q in re.findall(r"[\"“]([^\"”]{2,40})[\"”]", m.group(1)):
            if q.strip().lower() not in ("company", "the company", "respondent"):
                pats.append(rf"\b{re.escape(q.strip())}\b")
    for tok in set(re.findall(r"\b[A-Z][A-Z&]{1,5}\b", text)):  # tickers / abbreviations: KHC, SNCR, ROL
        if tok not in _ACRONYMS and _is_abbrev(tok, issuer):
            pats.append(rf"\b{re.escape(tok)}\b")
    n = 0
    out = text
    for p in sorted(set(pats), key=len, reverse=True):
        out, k = re.subn(p + r"(['’]s)?", "[COMPANY]", out, flags=re.I if p != re.escape(issuer.strip()) else 0)
        n += k
    return out, n


def render_probe(task: str, inputs: dict[str, Any], issuer: str) -> tuple[str, int]:
    text, n = mask(str(inputs.get(FREE_TEXT[task], "")), issuer)
    return PROBE_TEMPLATE.format(text=text), n


def parse_probe(text: str | None) -> dict[str, Any] | None:
    if not text or not text.strip():
        return None
    raw = text.strip()
    try:
        obj = json.loads(raw)
    except json.JSONDecodeError:
        m = _FENCE_RE.match(raw)
        inner = m.group(1) if m else _first_balanced_object(raw)
        try:
            obj = json.loads(inner) if inner else None
        except json.JSONDecodeError:
            obj = None
    return obj if isinstance(obj, dict) and "company" in obj else None


def _toks(s: str) -> list[str]:
    return [t for t in re.findall(r"[a-z0-9&]+", core_name(s).lower()) if t not in ("the", "and", "of")]


def recognized(answer: str | None, issuer: str) -> bool:
    """Deterministic match: the distinctive first token of the issuer's core name, or >= 2 shared tokens when the
    first token is generic ('First National ...'), appears in the model's answer."""
    if not answer or answer.strip().lower() in ("unknown", "n/a", "none", ""):
        return False
    gold, pred = _toks(issuer), set(_toks(answer))
    if not gold:
        return False
    if gold[0] not in _GENERIC and len(gold[0]) >= 3:
        return gold[0] in pred
    return len(set(gold) & pred) >= min(2, len(set(gold)))
