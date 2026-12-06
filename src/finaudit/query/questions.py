"""A starter question set for Task 5 and its scorer.

`make_questions(graph)` writes questions whose gold node IDs are computed by code from the filing's own tables. Two
kinds come from `find_change` (the tool the agent also has, so those are an easy, partly circular test of whether the agent
uses its tool) and two kinds (`lookup_*`, `margin_change`) from the red-flag row finder, a different code path, so the agent
has to find and read the right rows itself. All of them are NOT independent truth: they share the table parser with the
agent's tools, and a human must check or replace the gold before any number is reported. A real benchmark needs
human-written multi-hop questions; they go in the same JSONL format (`qid, source_id, question, gold_ids`, optional
`kind`, `gold_values`) and are scored by the same `score_answer`.
"""
from __future__ import annotations

from typing import Any

import re

from ..graph.build import DocGraph
from ..redflags import detectors as D
from ..redflags.tables import cur_prior, find_row, table_of
from ..verify import numbers
from .tools import QueryTools

TEMPLATES = [
    ("change_up", "Which line items increased by more than {pct}% compared with the prior year (rows with amounts above ${abs:,})?",
     {"direction": "up", "min_pct": 0.5, "min_abs": 5e7}),
    ("change_down", "Which line items decreased by more than {pct}% compared with the prior year (rows with amounts above ${abs:,})?",
     {"direction": "down", "min_pct": 0.3, "min_abs": 5e7}),
]


LOOKUPS = [("lookup_revenue", "What were total revenues (net sales) in the current period and in the prior period?", D.REV, None),
           ("lookup_net_income", "What was net income (loss) in the current period and in the prior period?", D.NI, r"per share|margin|%|continuing"),
           ("lookup_total_assets", "What were total assets at the latest balance sheet date and at the prior date?", D.TA, None)]


def _independent(g: DocGraph) -> list[dict[str, Any]]:
    """Questions answered from the red-flag row finder, not from find_change: single-row lookups and a two-row margin change."""
    qs = []
    for kind, text, pat, exc in LOOKUPS:
        rid = find_row(g, pat, exc, allow_cashflow=False)
        cp = cur_prior(g, rid) if rid else None
        if rid and cp:
            qs.append({"qid": f"{g.source_id}:{kind}", "source_id": g.source_id, "kind": kind, "question": text, "gold_ids": [rid],
                       "gold_values": [cp[0], cp[1]], "gold_status": "computed_by_code_unverified"})
    rev = find_row(g, D.REV)
    cost = find_row(g, D.COST, in_table=table_of(g, rev)) if rev else None
    if rev and cost and (a := cur_prior(g, rev)) and (b := cur_prior(g, cost)) and a[0] and a[1]:
        gm = [round((1 - b[0] / a[0]) * 100, 1), round((1 - b[1] / a[1]) * 100, 1)]
        qs.append({"qid": f"{g.source_id}:margin_change", "source_id": g.source_id, "kind": "margin_change",
                   "question": "By how many percentage points did the gross margin (revenue minus cost of revenue, as a share of revenue) change "
                               "between the prior and the current period? Give both margins.",
                   "gold_ids": [rev, cost], "gold_values": gm, "gold_status": "computed_by_code_unverified"})
    return qs


def make_questions(g: DocGraph, per_kind: int = 10) -> list[dict[str, Any]]:
    qs = []
    t = QueryTools(g, [])
    for kind, tpl, p in TEMPLATES:
        gold = [h["id"] for h in t.find_change(p["min_pct"], p["direction"], "", p["min_abs"], limit=per_kind)]
        if gold:
            qs.append({"qid": f"{g.source_id}:{kind}", "source_id": g.source_id, "kind": kind,
                       "question": tpl.format(pct=int(p["min_pct"] * 100), abs=int(p["min_abs"])), "gold_ids": gold,
                       "gold_status": "computed_by_code_unverified"})
    return qs + _independent(g)


def _value_hit(answer: str, v: float) -> bool:
    for _, x, dec in numbers(answer):
        for k in (1.0, 1e3, 1e6):
            if abs(abs(x) * k - abs(v)) <= 0.5 * 10 ** -dec * k + 1e-9 or abs(abs(x) - abs(v) / k) <= 0.5 * 10 ** -dec + 1e-9:
                return True
    return False


def score_answer(result: dict[str, Any], gold_ids: list[str], gold_values: list[float] | None = None) -> dict[str, Any]:
    """Node recall / precision of the cited nodes; with gold_values also the share of them the answer text states."""
    cited, gold = set(result.get("cited") or []), set(gold_ids)
    hit = cited & gold
    extra = {}
    if gold_values:
        ans = str(result.get("answer") or "")
        extra["values_stated"] = round(sum(_value_hit(ans, v) for v in gold_values) / len(gold_values), 3)
    return {**extra, "valid": bool(result.get("valid")), "recall": round(len(hit) / len(gold), 3) if gold else None,
            "precision": round(len(hit) / len(cited), 3) if cited else 0.0, "cited": len(cited), "gold": len(gold)}
