"""AuditGraph v2 deterministic spine (zero LLM calls).

For a Task 1 / Task 2 example on the document track the spine is built ONCE, offline, into
``<dataset>/ag2_spine.jsonl`` (``scripts/recon/data/build_ag2_spine.py``): the input filing is cut into sentence and table-row
*units* with stable IDs and exact character offsets, every unit gets account and period tags, and units elsewhere in the
same filing are routed to the example by account (the claim's account hubs and the accounts that can test its stated
drivers), not by bag-of-words overlap. The v1 anti-leakage contract (graph/doc_context.py) applies to every unit.

For Task 3 the spine is the misconduct description itself, split into paragraph.sentence units (built on the fly).
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from ..audit.numbers import extract_amounts, parse_table_row
from ..graph.builder import _HINDSIGHT_RE, _split_paragraphs
from ..graph.doc_context import (_WEAKNESS_RE, ALLOWED_KINDS, _forbidden, _shingles, filing_ids, input_sources,
                                 section_spans)
from ..schemas import SourceKind, TaskExample
from ..util import hash_obj, sha256_text
from . import vocab as V

SPINE_FILE = "ag2_spine.jsonl"
SPINE_VERSION = "ag2-spine-v1"
SEC_PREFIX = {"MDNA": "m", "FS": "n", "CONTROLS": "c", "RISK": "r", "LEGAL": "l"}
SEC_TITLE = {"MDNA": "MD&A", "FS": "Financial statements / notes", "CONTROLS": "Controls and procedures",
             "RISK": "Risk factors", "LEGAL": "Legal proceedings", "INPUT": "Model-visible input"}
CAPS = {"sentences": 40, "rows": 15, "per_section": {"MDNA": 14, "FS": 14, "CONTROLS": 2, "RISK": 4, "LEGAL": 4}, "neighbours": 6}
MAX_UNIT_CHARS = 600
_SENT_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z(\"“])")
_YEAR_CELL = re.compile(r"^\(?((19|20)\d\d)\)?$")
_EXCLUDED_CHECKS = {"AMOUNTS_IN_STATEMENTS"}  # account-agnostic amount matching (v1 defect): not used by AG2
_FS_FALLBACK = re.compile(r"NOTES TO (THE )?(CONDENSED )?(CONSOLIDATED )?FINANCIAL STATEMENTS|"
                          r"CONSOLIDATED (BALANCE SHEETS?|STATEMENTS? OF (OPERATIONS|INCOME|EARNINGS))", re.I)


def spine_config_hash() -> str:
    return hash_obj({"v": SPINE_VERSION, "caps": CAPS, "max": MAX_UNIT_CHARS, "sent": _SENT_RE.pattern, "excl": sorted(_EXCLUDED_CHECKS),
                     "fs": _FS_FALLBACK.pattern, "vocab": V.vocab_hash()})


# ------------------------------------------------------------------------------------------------ sections
def section_spans_v2(text: str, sections: list[dict[str, Any]], kind: SourceKind) -> dict[str, tuple[int, int]]:
    """v1 section_spans plus a table-of-contents guard and a financial-statement fallback.

    v1 accepted the longest ITEM span above 200 chars, which on several filings is the TOC entry (e.g. Hertz 10-Q FS =
    658 chars). A span shorter than max(8000 chars, 2% of the document) is rejected; FS is then re-found from the first
    'NOTES TO ... FINANCIAL STATEMENTS' / statement heading after the TOC, ending at MD&A (10-Q) or the next section."""
    n = len(text)
    floor = max(8000, int(0.02 * n))
    v1 = section_spans(text, sections, kind)
    out: dict[str, tuple[int, int]] = {}
    for k, (a, b) in v1.items():
        if k in ("CONTROLS", "RISK", "LEGAL"):
            if b - a > 200:
                out[k] = (a, b)
        elif b - a >= floor:
            out[k] = (a, b)
    if "FS" not in out:
        # end of the table of contents = end of the leading run of short section entries
        toc_end = 0
        for s in sections:
            if s["char_end"] - s["char_start"] < 2000:
                toc_end = s["char_end"]
            else:
                break
        lo = toc_end
        hi = out["MDNA"][0] if (kind == SourceKind.f10q and "MDNA" in out and out["MDNA"][0] > lo) else n
        m = None
        for mm in _FS_FALLBACK.finditer(text, lo, hi):
            ls = text.rfind("\n", 0, mm.start()) + 1
            le = text.find("\n", mm.end())
            if len(text[ls:le if le > 0 else n].strip()) <= 140:  # a heading line, not a sentence mentioning it
                m = mm
                break
        if m:
            a = text.rfind("\n", 0, m.start()) + 1
            ends = [s["char_start"] for s in sections if s["char_start"] > a + floor]
            if "MDNA" in out and out["MDNA"][0] > a:
                ends.append(out["MDNA"][0])
            b = min(ends) if ends else min(n, a + 400_000)
            if b - a >= floor:
                out["FS"] = (a, b)
    return out


# ------------------------------------------------------------------------------------------------ units
def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip().lower()


def _is_header_row(line: str) -> bool:
    cells = [c.strip() for c in line.split("|") if c.strip()]
    years = [c for c in cells if _YEAR_CELL.match(c)]
    return bool(cells) and (len(years) >= 2 or bool(re.search(r"months ended|year ended|as of", line, re.I)))


def _header_periods(header: str) -> list[str]:
    return [m.group(1) for c in header.split("|") if (m := _YEAR_CELL.match(c.strip()))]


def make_unit(uid: str, sec: str, start: int, text: str, row: bool = False, header: str | None = None,
              caption: str | None = None) -> dict[str, Any]:
    u: dict[str, Any] = {"id": uid, "sec": sec, "start": start, "end": start + len(text), "text": text, "row": row,
                         "accts": V.accounts_of(text if not row else f"{caption or ''} {text}"), "periods": V.canon_periods(text)}
    if row:
        u["header"] = header
        u["caption"] = caption
        u["values"] = _row_values(text, header)
    else:
        u["has_amount"] = bool(extract_amounts(text))
    return u


def _row_values(row: str, header: str | None) -> dict[str, Any]:
    """Aligned numeric cells: only when the row's numeric cells match the header's period columns one-to-one."""
    r = parse_table_row(row)
    nums = [0.0 if v is None else v for v in r.values]  # an explicit dash cell is a zero
    pers = _header_periods(header or "")
    if pers and len(nums) == len(pers):
        return {"aligned": True, "label": r.label, "cols": [[p, v] for p, v in zip(pers, nums)]}
    return {"aligned": False, "label": r.label}


def segment(text: str, a: int, b: int, sec: str, prefix: str) -> list[dict[str, Any]]:
    """Sentences of prose paragraphs and single table rows of text[a:b], with exact offsets (unit text == text[start:end])."""
    units: list[dict[str, Any]] = []
    k = 0
    last_caption: str | None = None
    for par, cs, _ce in _split_paragraphs(text[a:b]):
        cs += a
        header: str | None = None
        pos = 0
        for line in par.split("\n"):
            loff = par.find(line, pos)
            pos = loff + len(line)
            ln = line.strip()
            if not ln:
                continue
            lstart = cs + loff + line.find(ln)
            if " | " in ln or ln.count("|") >= 2:
                if _is_header_row(ln):
                    header = ln
                    continue
                if not re.search(r"\d", ln) or len(ln) > MAX_UNIT_CHARS:
                    continue
                k += 1
                units.append(make_unit(f"{prefix}{k}", sec, lstart, ln, row=True, header=header, caption=last_caption))
                continue
            cur = 0
            for sent in _SENT_RE.split(ln):
                s = sent.strip()
                off = ln.find(s, cur)
                cur = off + len(s)
                if len(s) < 25 or len(s) > MAX_UNIT_CHARS:
                    continue
                k += 1
                units.append(make_unit(f"{prefix}{k}", sec, lstart + off, s))
            last_caption = ln[:160]
    return units


def _locate(text: str, needle: str) -> tuple[int, int] | None:
    """Exact location of the input passage in the filing (whitespace-normalised fallback on the first 80 chars)."""
    needle = (needle or "").split("…")[0].strip()
    if len(needle) < 30:
        return None
    i = text.find(needle)
    if i >= 0:
        return i, i + len(needle)
    head = re.escape(needle[:80]).replace(r"\ ", r"\s+")
    m = re.search(head, text)
    return (m.start(), m.start() + len(needle)) if m else None


def input_units(task: str, inputs: dict[str, Any]) -> list[dict[str, Any]]:
    """IDs for the model-visible input: Task 2 passage -> t1..; Task 1 attribution -> a1..; Task 3 -> p.s units."""
    if task in ("task3", "task4"):
        return t3_units(inputs.get("misconduct_description") or "")
    raw = inputs.get("passage") if task == "task2" else inputs.get("management_attribution")
    pre = "t" if task == "task2" else "a"
    out, k, cur = [], 0, 0
    raw = raw or ""
    for sent in _SENT_RE.split(raw):
        s = sent.strip()
        if not s:
            continue
        off = raw.find(s, cur)
        cur = off + len(s)
        k += 1
        out.append(make_unit(f"{pre}{k}", "INPUT", off, s))
    return out


_PARA_MARK = re.compile(r"(?:(?<=\s)|^)(\d{1,2})\.\s+(?=[A-Z])")
_BOILER = re.compile(r"\b(Section \d+\(|Rule \d|Exchange Act|Securities Act|U\.S\.C\.|the Commission finds|Respondents?\b[^.]{0,40}consent)", re.I)
_RESIDUE = re.compile(r"MAIN CONTENT|Text Goes here|Skip to main|official website|Return to top", re.I)


def t3_units(desc: str) -> list[dict[str, Any]]:
    """Task 3 spine: paragraph.sentence IDs (p<para>.<sent>) with statute/boilerplate/residue/truncation flags."""
    marks = [(m.start(), m.group(1), m.end()) for m in _PARA_MARK.finditer(desc)]
    bounds = [(0, "0", 0)] + marks if not marks or marks[0][0] > 0 else marks
    out: list[dict[str, Any]] = []
    for i, (_ms, pno, st) in enumerate(bounds):  # st = first char after the 'N. ' paragraph marker
        en = bounds[i + 1][0] if i + 1 < len(bounds) else len(desc)
        seg = desc[st:en]
        cur, k = 0, 0
        for sent in _SENT_RE.split(seg):
            s = sent.strip()
            if not s:
                continue
            off = seg.find(s, cur)
            cur = off + len(s)
            k += 1
            u = make_unit(f"p{pno}.{k}", "INPUT", st + off, s)
            u["flags"] = [f for f, rx in (("statute", _BOILER), ("web_residue", _RESIDUE)) if rx.search(s)]
            out.append(u)
    if out and not re.search(r"[.!?\"”)]\s*$", desc.strip()):
        out[-1].setdefault("flags", []).append("truncated")
    return out


# ------------------------------------------------------------------------------------------------ routing
def wanted_accounts(task: str, inputs: dict[str, Any]) -> tuple[list[str], list[str]]:
    txt = inputs.get("passage") if task == "task2" else inputs.get("management_attribution", "")
    if task == "task1":
        txt = f"{txt} " + " ".join(k.replace("_", " ") for k in (inputs.get("reported_financials") or {}))
    claim = V.accounts_of(txt or "")
    drv = [a for d in V.driver_kinds_of(txt or "") for a in V.TESTABLE_BY[d]]
    return claim, sorted(set(drv) - set(claim))


def route(units: list[dict[str, Any]], target: tuple[int, int] | None, claim_accts: list[str], driver_accts: list[str],
          input_periods: list[str], ok: Any) -> list[dict[str, Any]]:
    """Graph-guided routing: neighbours of the target, then units on the claim's / drivers' account hubs, per-section caps."""
    want = set(claim_accts) | set(driver_accts)
    fam_want = {V.family(a) for a in want}
    chosen: list[dict[str, Any]] = []
    seen: set[str] = set()

    def take(u: dict[str, Any], why: str) -> None:
        key = _norm(u["text"])
        if key in seen or not ok(u):
            return
        seen.add(key)
        chosen.append({**u, "why": why})

    if target is not None:
        near = [u for u in units if u["sec"] == "MDNA" and not u["row"] and abs(u["start"] - target[0]) < 4000
                and not (u["start"] < target[1] and u["end"] > target[0])]
        near.sort(key=lambda u: abs(u["start"] - target[0]))
        for u in near[:CAPS["neighbours"]]:
            take(u, "neighbour of the input passage")

    def score(u: dict[str, Any]) -> float:
        hit = len(set(u["accts"]) & want) + 0.5 * len({V.family(a) for a in u["accts"]} & fam_want)
        if not hit:
            return 0.0
        per = 1.0 if set(u["periods"]) & set(input_periods) else 0.0
        amt = 1.0 if (u.get("has_amount") or (u["row"] and u["values"].get("aligned"))) else 0.0
        claim_bonus = 1.0 if set(u["accts"]) & set(claim_accts) else 0.0
        return 2.0 * hit + per + amt + claim_bonus

    per_sec: dict[str, int] = {}
    n_rows = sum(1 for c in chosen if c["row"])
    n_sent = sum(1 for c in chosen if not c["row"])
    for u in sorted((u for u in units if score(u) > 0), key=lambda u: (-score(u), u["start"])):
        sec = u["sec"]
        if per_sec.get(sec, 0) >= CAPS["per_section"].get(sec, 0):
            continue
        if u["row"] and n_rows >= CAPS["rows"]:
            continue
        if not u["row"] and n_sent >= CAPS["sentences"]:
            continue
        before = len(chosen)
        take(u, f"account hub {','.join(sorted(set(u['accts']) & want)) or 'family'}")
        if len(chosen) > before:
            per_sec[sec] = per_sec.get(sec, 0) + 1
            n_rows += u["row"]
            n_sent += not u["row"]
    for u in units:  # controls weakness disclosures are always routed (v1 rule)
        if u["sec"] == "CONTROLS" and not u["row"] and _WEAKNESS_RE.search(u["text"]):
            take(u, "controls section discloses a weakness")
    chosen.sort(key=lambda u: u["start"])
    return chosen


# ------------------------------------------------------------------------------------------------ build / audit / load
def build_spine(ds: Any, ex: TaskExample, doc_context: dict[str, Any] | None = None) -> dict[str, Any]:
    """Offline: everything comes from the dataset's stored filing text and the frozen doc_context checks."""
    if ex.task == "task3":
        return {"example_id": ex.example_id, "status": "not_applicable", "reason": "Task 3 spine is built from the input"}
    srcs = [s for s in input_sources(ds, ex) if s.kind in ALLOWED_KINDS]
    if not srcs:
        return {"example_id": ex.example_id, "task": ex.task, "status": "no_original_filing"}
    src = srcs[0]
    text = ds.text_of(src) or ""
    spans = section_spans_v2(text, src.sections or [], src.kind)
    units: list[dict[str, Any]] = []
    for sec, (a, b) in spans.items():
        if sec in SEC_PREFIX:
            units += segment(text, a, b, sec, SEC_PREFIX[sec])
    needle = ex.inputs.get("passage") if ex.task == "task2" else ex.inputs.get("management_attribution")
    target = _locate(text, needle or "")
    forb = _forbidden(ds, ex)
    in_sh = _shingles(needle or "")

    def ok(u: dict[str, Any]) -> bool:
        if _HINDSIGHT_RE.search(u["text"]):
            return False
        sh = _shingles(u["text"])
        return not (sh & forb) and not (sh & in_sh)

    claim_accts, driver_accts = wanted_accounts(ex.task, ex.inputs)
    in_units = input_units(ex.task, ex.inputs)
    in_periods = sorted({p for u in in_units for p in u["periods"]})
    routed = route(units, target, claim_accts, driver_accts, in_periods, ok)
    cik, accn = filing_ids(src)
    checks = [c for c in (doc_context or {}).get("checks", []) if c.get("id") not in _EXCLUDED_CHECKS]
    return {
        "example_id": ex.example_id, "task": ex.task, "status": "ok", "version": SPINE_VERSION, "config_hash": spine_config_hash(),
        "source_id": src.source_id, "kind": src.kind.value, "accession_number": accn, "cik": cik, "text_sha256": src.text_sha256,
        "sections_found": {k: list(v) for k, v in spans.items()}, "target_span": list(target) if target else None,
        "claim_accounts": claim_accts, "driver_accounts": driver_accts, "input_periods": in_periods,
        "n_units_total": len(units), "units": routed, "checks": checks,
    }


def audit_spine(ds: Any, ex: TaskExample, row: dict[str, Any]) -> list[str]:
    """Anti-leakage re-check: verbatim slices of the input filing, no hindsight, no shingle with label evidence/input."""
    if row.get("status") != "ok":
        return []
    probs: list[str] = []
    src = ds.sources.get(row["source_id"])
    if src is None or src.kind not in ALLOWED_KINDS or src.source_id not in {s.source_id for s in input_sources(ds, ex)}:
        return [f"source {row['source_id']} is not the example's original input filing"]
    if src.text_sha256 != row.get("text_sha256"):
        probs.append("text_sha256 changed since the spine was built")
    text = ds.text_of(src) or ""
    forb = _forbidden(ds, ex)
    for u in row["units"]:
        if text[u["start"]:u["end"]] != u["text"]:
            probs.append(f"unit {u['id']} is not a verbatim slice of the input filing")
        if _shingles(u["text"]) & forb:
            probs.append(f"unit {u['id']} shares an 8-word shingle with label/explanation evidence")
        if _HINDSIGHT_RE.search(u["text"]):
            probs.append(f"unit {u['id']} matches the hindsight regex")
    return probs


def load_spines(dataset_dir: str | Path) -> tuple[dict[str, dict[str, Any]], str]:
    p = Path(dataset_dir) / SPINE_FILE
    raw = p.read_text(encoding="utf-8")
    return {r["example_id"]: r for r in (json.loads(x) for x in raw.splitlines() if x.strip())}, sha256_text(raw)
