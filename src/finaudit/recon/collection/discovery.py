"""Candidate discovery for better Task 1 / Task 2 examples (LIVE SEC through the shared SECClient; no LLM).

Task 1 needs a restatement with a by-cause bridge *and* an enforcement record; Task 2 negatives need matched
controls. Two official SEC sources are combined:

* EDGAR full-text search (efts.sec.gov) for 8-Ks with **Item 4.02** ("Non-Reliance on Previously Issued
  Financial Statements"), i.e. announced restatements, with filer CIK, name, SIC and date;
* the official AAER index (``collection.aaer_index``).

``cross_reference`` joins them by CIK when the AAER row carries one, else by normalised issuer name, and ranks
issuers that appear in both (restatement + enforcement = Task 1 candidates). Restatement filers *without* an
AAER are possible Task 1 negatives under guideline T1-R7(b) only after reading the restatement note, and
same-SIC/same-year issuers with neither are candidate matched peers for Task 2 negatives (T2-R4(c)).
Everything returned is a CANDIDATE to be verified against the filings; nothing is a label.

The full-text-search JSON layout was taken from the public EDGAR FTS web interface and is parsed defensively;
it is tested with mocked responses only (not live-verified in this repository).
"""
from __future__ import annotations

import re
from dataclasses import asdict, dataclass, field
from typing import Any, Iterable
from urllib.parse import urlencode

from ..sec.client import SECClient
from .aaer_index import AAERRow, fetch_index_page

FTS_URL = "https://efts.sec.gov/LATEST/search-index"
_SUFFIX_RE = re.compile(r"\b(incorporated|inc|corporation|corp|company|co|ltd|limited|holdings?|group|plc|llc|lp|n\.?v|s\.?a|the)\b\.?", re.I)
_PAREN_RE = re.compile(r"\([^)]*\)")


def normalize_name(name: str) -> str:
    s = _PAREN_RE.sub(" ", name or "").lower().replace("&", " and ")
    s = _SUFFIX_RE.sub(" ", s)
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


@dataclass
class FTSHit:
    accession: str
    form: str
    file_date: str
    ciks: list[str]
    names: list[str]
    sics: list[str] = field(default_factory=list)
    items: list[str] = field(default_factory=list)
    document: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def parse_fts(payload: dict[str, Any]) -> tuple[list[FTSHit], int]:
    hits_obj = payload.get("hits") or {}
    total = hits_obj.get("total")
    total_n = total.get("value", 0) if isinstance(total, dict) else int(total or 0)
    out: list[FTSHit] = []
    for h in hits_obj.get("hits", []) or []:
        src = h.get("_source") or {}
        hid = str(h.get("_id", ""))
        acc, _, doc = hid.partition(":")
        out.append(FTSHit(accession=src.get("adsh") or acc, form=src.get("form") or src.get("root_form") or "",
                          file_date=src.get("file_date", ""), ciks=[str(c).lstrip("0") for c in src.get("ciks", []) or []],
                          names=[str(n) for n in src.get("display_names", []) or []], sics=[str(s) for s in src.get("sics", []) or []],
                          items=[str(i) for i in src.get("items", []) or []], document=doc or None))
    return out, total_n


def fts_url(query: str, forms: str, start: str, end: str, offset: int = 0) -> str:
    return FTS_URL + "?" + urlencode({"q": query, "forms": forms, "dateRange": "custom", "startdt": start, "enddt": end, "from": offset})


def restatement_8ks(client: SECClient, start: str, end: str, max_pages: int = 10, page_size: int = 100) -> list[FTSHit]:
    """8-K filings mentioning "Item 4.02"; keeps hits whose item list includes 4.02 when the list is present."""
    out: list[FTSHit] = []
    for page in range(max_pages):
        hits, total = parse_fts(client.get_json(fts_url('"Item 4.02"', "8-K", start, end, page * page_size)))
        out += [h for h in hits if not h.items or "4.02" in h.items]
        if not hits or (page + 1) * page_size >= total:
            break
    seen, uniq = set(), []
    for h in out:
        if h.accession not in seen:
            seen.add(h.accession)
            uniq.append(h)
    return uniq


def aaer_rows(client: SECClient, years: Iterable[int], max_pages_per_year: int = 20) -> list[AAERRow]:
    rows: list[AAERRow] = []
    for y in years:
        for p in range(max_pages_per_year):
            page = fetch_index_page(client, y, p)
            if not page:
                break
            rows += page
    return rows


def cross_reference(restatements: list[FTSHit], aaers: list[AAERRow]) -> list[dict[str, Any]]:
    """One candidate per issuer; ranked: restatement+AAER first, then by number of Item 4.02 filings."""
    by_issuer: dict[str, dict[str, Any]] = {}
    for h in restatements:
        for cik, name in zip(h.ciks or [""], h.names or [""]):
            key = cik or normalize_name(name)
            c = by_issuer.setdefault(key, {"cik": cik or None, "name": _PAREN_RE.sub("", name).strip(), "norm": normalize_name(name),
                                           "sics": sorted(set(h.sics)), "item_402_filings": [], "aaers": []})
            c["item_402_filings"].append({"accession": h.accession, "file_date": h.file_date, "document": h.document})
    norm_index: dict[str, list[str]] = {}
    for k, c in by_issuer.items():
        norm_index.setdefault(c["norm"], []).append(k)
    unmatched_aaers = []
    for r in aaers:
        if not r.looks_like_entity:
            continue
        n = normalize_name(r.respondent)
        keys = norm_index.get(n, [])
        rec = {"aaer": r.aaer_number, "date": r.date, "respondent": r.respondent, "url": r.url, "match": "normalized_name"}
        if keys:
            for k in keys:
                by_issuer[k]["aaers"].append(rec)
        else:
            unmatched_aaers.append(rec)
    out = []
    for c in by_issuer.values():
        c["has_restatement"] = bool(c["item_402_filings"])
        c["has_aaer"] = bool(c["aaers"])
        c["task_use"] = ("task1_and_task2_positive_candidate" if c["has_aaer"] else
                         "task1_negative_or_task2_control_candidate (read restatement note first; guideline T1-R7, T2-R4)")
        c["status"] = "CANDIDATE: verify against SEC filings; not a label"
        out.append(c)
    out.sort(key=lambda c: (not c["has_aaer"], -len(c["item_402_filings"]), c["name"]))
    return out + [{"name": a["respondent"], "aaers": [a], "has_restatement": False, "has_aaer": True,
                   "task_use": "task3 candidate (no Item 4.02 found in the searched window)", "status": "CANDIDATE"} for a in unmatched_aaers]
