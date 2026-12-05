"""Read current and prior-year values from table rows of a filing graph (code only)."""
from __future__ import annotations

import re

from ..graph.build import DocGraph, _num

_YEAR = re.compile(r"\b(19[9]\d|20[0-3]\d)\b")


def table_of(g: DocGraph, rid: str) -> str | None:
    return next((o for r, o, d in g.neighbors(rid) if r == "contains" and d == "in" and g.nodes[o].type == "TABLE"), None)


def clean_values(g: DocGraph, rid: str) -> list[float]:
    """The dollar values of a row in dollars, without percentage cells ("476,750 | 100 | %" keeps only 476,750)."""
    n = g.nodes[rid]
    cells = [c.strip() for c in n.text.split("|")][1:]
    out: list[float] = []
    for i, c in enumerate(cells):
        nxt = next((x for x in cells[i + 1:] if x), "")
        if not c or c == "$" or "%" in c or nxt.startswith("%"):
            continue
        v = _num(c)
        if v is not None:
            out.append(v * n.data.get("unit", 1.0))
    return out


def cur_prior(g: DocGraph, rid: str, strict: bool = False) -> tuple[float, float] | None:
    """(current, prior) in dollars, using the table header's years to tell which column is which.
    Without years in the header the first two numbers are taken as (current, prior).
    strict=True returns a result only when the header names at least two different years and the row is not a
    "balance at" roll-forward line: that is what makes two columns a year-over-year pair (a table of "cost / gains /
    losses / fair value" is not one)."""
    n = g.nodes[rid]
    vals = clean_values(g, rid)
    if len(vals) < 2:
        return None
    tid = table_of(g, rid)
    years = [int(y) for y in _YEAR.findall(g.nodes[tid].data.get("header", ""))] if tid else []
    if strict and (len(set(years)) < 2 or "balance at" in n.data.get("label", "").lower()):
        return None
    if len(years) >= 2 and years[0] < years[1]:  # oldest first: the last value is the current year
        return vals[min(len(years), len(vals)) - 1], vals[0] if len(vals) < len(years) else vals[len(years) - 2]
    return vals[0], vals[1]


def find_row(g: DocGraph, include: str, exclude: str | None = None, max_label: int = 60, in_table: str | None = None, allow_cashflow: bool = False) -> str | None:
    """A row whose label matches `include` (and not `exclude`) and that has two usable numbers.
    Rows in the primary financial statements (Item 8, before the notes) win over the same label elsewhere, such as in
    Selected Financial Data or a note. `in_table` limits the search to one table (so revenue and cost of revenue come
    from the same income statement)."""
    inc, exc = re.compile(include, re.I), (re.compile(exclude, re.I) if exclude else None)
    first = None
    for n in g.nodes.values():
        if n.type != "ROW" or (in_table and table_of(g, n.id) != in_table):
            continue
        lab = n.data.get("label", "")
        if not allow_cashflow and re.search(r"operating activities|cash flows?", g.nodes[table_of(g, n.id) or "F"].data.get("header", ""), re.I):
            continue  # a cash-flow line ("Receivables (22.7)") is a change in the balance, not the balance
        if lab and len(lab) <= max_label and inc.search(lab) and not (exc and exc.search(lab)) and cur_prior(g, n.id, strict=True):
            sec = _sec_title(g, n.id)
            if re.search(r"^item 8|financial statements", sec, re.I) and not re.search(r"^\d+\.", sec):
                return n.id
            first = first or n.id
    return first


def _sec_title(g: DocGraph, nid: str) -> str:
    cur = nid
    for _ in range(3):
        parent = next((o for r, o, d in g.neighbors(cur) if r == "contains" and d == "in"), None)
        if parent is None:
            return ""
        if g.nodes[parent].type == "SECTION":
            return g.nodes[parent].text
        cur = parent
    return ""


def growth(cp: tuple[float, float]) -> float | None:
    cur, prior = cp
    return None if prior == 0 else (cur - prior) / abs(prior)
