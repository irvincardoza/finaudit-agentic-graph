"""Deterministic Task 4 gold candidates from an issuer's own restatement tables.

A restatement table is a pipe-rendered table (``extraction/text.py``: one row per line, ' | ' between cells) whose
header names an originally reported column ('As previously reported' / 'As originally reported' / 'As reported') and a
corrected column ('As restated' / 'As revised' / 'Restated' / 'Adjustment(s)'). It is kept only when the 2,000 chars
before it cite an error or restatement, and dropped when the nearby context is a standards adoption or
reclassification with no error language (e.g. ASC 606 transition tables share the same header).

Per row: original = first numeric cell of a column group, corrected = last; one group per 'previously reported'
occurrence in the header (side-by-side periods). Direction compares magnitudes; contra rows (allowances, accumulated
depreciation) invert it, since a smaller allowance means an overstated net asset.
"""
from __future__ import annotations

import re
from typing import Any

from ..audit.numbers import parse_table_row
from .accounts import account_of_row

_ORIG = re.compile(r"(as )?previously reported|as originally reported|originally reported|\bas reported\b", re.I)
_CORR = re.compile(r"restat|revised|\badjust|correction", re.I)
_ERROR_CTX = re.compile(r"restat|error|misstat|correct(ion|ed|ing)? (of|the|an|these|prior)|revision|revised", re.I)
_SKIP_TABLE = re.compile(r"cash flows?|stockholders.? equity|shareholders.? equity|changes in (total )?equity|comprehensive (income|loss)", re.I)
_ADOPTION_CTX = re.compile(r"ASC\s*(606|842|326)|ASU\s*20\d\d|adoption of|newly adopted|reclassif|discontinued operation", re.I)


def _cells(line: str) -> list[str]:
    return [c.strip() for c in line.split("|")]


_AMOUNT_IN_HEADER = re.compile(r"\d{1,3}(,\d{3})+|\(\d{2,}")  # '(13,057' is an amount; footnote markers '(1)' are not
_RESTATED_CELL = re.compile(r"restated|revised|as adjusted|corrected", re.I)
_EXCLUDED_ADJ = re.compile(r"reclassif|gross.{0,6}net|net.{0,6}gross|presentation|discontinued", re.I)


def _column_plan(header: str) -> dict[str, Any]:
    """Header cell roles: indexes of 'originally reported' and 'restated' cells, adjustment cells excluded from the
    correction (presentation / reclassification / discontinued operations), and whether the original comes last."""
    cells = [c.strip() for c in header.split("|") if c.strip()]
    orig = [n for n, c in enumerate(cells) if _ORIG.search(c)]
    rest = [n for n, c in enumerate(cells) if _RESTATED_CELL.search(c) and not _ORIG.search(c)]
    pairs = []
    for o in orig:  # pair each original column with the nearest restated column after it (or before it if reversed)
        after = [r for r in rest if r > o and not any(o < x < r for x in orig)]
        before = [r for r in rest if r < o and not any(r < x < o for x in orig)]
        if after:
            pairs.append((o, after[0]))
        elif before:
            pairs.append((o, before[-1]))
    excluded = {n for n, c in enumerate(cells) if _EXCLUDED_ADJ.search(c) and n not in orig and n not in rest}
    return {"n_cells": len(cells), "pairs": pairs, "excluded": excluded}


def _groups(vals: list[float], plan: dict[str, Any], k: int) -> list[list[float]] | None:
    """[[original, corrected], ...] for one row. Header-aligned when the row has one value per header cell (minus
    leading caption cells); otherwise the equal-split fallback (original = first, corrected = last of each group)."""
    off = plan["n_cells"] - len(vals)
    if plan["pairs"] and 0 <= off <= 2 and all(0 <= o - off < len(vals) and 0 <= r - off < len(vals) for o, r in plan["pairs"]):
        out = []
        for o, r in plan["pairs"]:
            orig, corr = vals[o - off], vals[r - off]
            lo, hi = sorted((o, r))
            exc = [vals[c - off] for c in range(lo + 1, hi) if c in plan["excluded"] and 0 <= c - off < len(vals)]
            mid = [vals[c - off] for c in range(lo + 1, hi) if 0 <= c - off < len(vals)]
            if exc and mid and abs(orig + sum(mid) - corr) <= 0.01 * max(abs(corr), 1.0):
                corr = corr - sum(exc)  # drop presentation / reclassification adjustments from the correction
            out.append([orig, corr])
        return out
    if len(vals) >= 2 * k and len(vals) % k == 0:
        g = len(vals) // k
        grp = [[vals[q * g], vals[q * g + g - 1]] for q in range(k)]
        if plan["pairs"] and plan["pairs"][0][1] < plan["pairs"][0][0]:
            grp = [[b, a] for a, b in grp]  # 'As Restated | As Previously Reported' order
        return grp
    return None


def find_tables(text: str, max_rows: int = 120) -> list[dict[str, Any]]:
    """Restatement tables in a filing text: [{start, header, context, rows: [{label, groups: [[orig, corr]], line}]}]."""
    lines = text.split("\n")
    offs, pos = [], 0
    for ln in lines:
        offs.append(pos)
        pos += len(ln) + 1
    out: list[dict[str, Any]] = []
    i = 0
    while i < len(lines):
        ln = lines[i]
        if ("|" in ln and _ORIG.search(ln) and (_CORR.search(ln) or (i + 1 < len(lines) and _CORR.search(lines[i + 1])))
                and not _AMOUNT_IN_HEADER.search(ln)):  # a header never carries monetary amounts (else it is a data row)
            ctx = text[max(0, offs[i] - 2000):offs[i]]
            near = text[max(0, offs[i] - 300):offs[i]] + ln  # the header and its own lead-in only
            if not _ERROR_CTX.search(ctx) or (_ADOPTION_CTX.search(near) and not re.search(r"restat|error|misstat", near, re.I)):
                i += 1
                continue
            if _SKIP_TABLE.search(text[max(0, offs[i] - 300):offs[i]] + ln):  # cash-flow / equity rollforwards
                i += 1
                continue
            k = max(1, len(_ORIG.findall(ln)))
            plan = _column_plan(ln)
            rows = []
            j = i + 1
            gap = 0  # consecutive non-table lines tolerated: unit captions '(in thousands)', sub-headers 'Balance Sheet'
            while j < len(lines) and len(rows) < max_rows:
                row = lines[j]
                if "|" not in row:
                    if len(row.strip()) > 160:  # prose: the table is over
                        break
                    gap += 1 if row.strip() else 0
                    if gap > 3:
                        break
                    j += 1
                    continue
                gap = 0
                if _ORIG.search(row) and rows:  # the next restatement table starts here
                    break
                if re.search(r"\d", row) and not _ORIG.search(row):
                    r = parse_table_row(row)
                    vals = [0.0 if v is None else v for v in r.values]
                    grp = _groups(vals, plan, k) if r.label else None
                    if grp:
                        rows.append({"label": r.label, "line": row, "start": offs[j], "groups": grp})
                j += 1
            if rows:
                out.append({"start": offs[i], "header": ln, "context": ctx[-300:], "rows": rows})
            i = j
            continue
        i += 1
    return out


TAX_KNOCK_ON_SHARE = 0.25


def affected_accounts(tables: list[dict[str, Any]], rel_floor: float = 1e-4, min_share: float = 0.05) -> dict[str, Any]:
    """Compact candidate gold. Per account: score = sum of |adjustment| over all kept rows/periods; the net signed
    misstatement (original magnitude - corrected magnitude, inverted for contra rows) sets ONE direction. Accounts below
    ``min_share`` of the case's total adjustment are listed as ``minor`` (shown to the reviewer, not proposed)."""
    agg: dict[str, dict[str, Any]] = {}
    unmapped: list[str] = []
    for t in tables:
        for r in t["rows"]:
            acc, contra = account_of_row(r["label"])
            for orig, corr in r["groups"]:
                if orig == corr or abs(orig - corr) <= rel_floor * max(abs(orig), abs(corr), 1.0):
                    continue
                if acc is None:
                    unmapped.append(r["label"])
                    continue
                signed = abs(orig) - abs(corr)
                if contra:
                    signed = -signed
                a = agg.setdefault(acc, {"score": 0.0, "net": 0.0, "rows": []})
                a["score"] += abs(orig - corr)
                a["net"] += signed
                if len(a["rows"]) < 5:
                    a["rows"].append({"row": r["line"][:200], "start": r["start"], "original": orig, "corrected": corr})
    total = sum(a["score"] for a in agg.values()) or 1.0
    ranked = sorted(agg.items(), key=lambda kv: -kv[1]["score"])
    labels, minor = [], []
    for acc, a in ranked:
        lab = f"{acc}:{'overstated' if a['net'] > 0 else 'understated'}"
        share = a["score"] / total
        # tax lines move with almost every restatement (knock-on effect): proposed only when tax dominates the case
        need = TAX_KNOCK_ON_SHARE if acc in ("INCOME_TAX_EXPENSE", "TAX_ASSETS_LIABILITIES") else min_share
        (labels if share >= need and a["net"] != 0 else minor).append(lab)
    return {"labels": sorted(labels), "minor": minor, "share": {acc: round(a["score"] / total, 4) for acc, a in ranked},
            "rows": {acc: a["rows"] for acc, a in agg.items()}, "unmapped": sorted(set(unmapped))}
