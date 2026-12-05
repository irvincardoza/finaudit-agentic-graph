"""A starter question set for Task 5 and its scorer.

`make_questions(graph)` writes questions whose gold node IDs are computed by code from the filing's own tables
(`find_change`, `find_rows`). They test whether an agent can USE the graph to find the right places. They are NOT
independent truth: a human (Nick) must check or replace the gold before any number is reported. Hand-written questions
go in the same JSONL format (`qid, source_id, question, gold_ids`, optional `kind`).
"""
from __future__ import annotations

from typing import Any

from ..graph.build import DocGraph
from .tools import QueryTools

TEMPLATES = [
    ("change_up", "Which line items increased by more than {pct}% compared with the prior year (rows with amounts above ${abs:,})?",
     {"direction": "up", "min_pct": 0.5, "min_abs": 5e7}),
    ("change_down", "Which line items decreased by more than {pct}% compared with the prior year (rows with amounts above ${abs:,})?",
     {"direction": "down", "min_pct": 0.3, "min_abs": 5e7}),
]


def make_questions(g: DocGraph, per_kind: int = 10) -> list[dict[str, Any]]:
    qs = []
    t = QueryTools(g, [])
    for kind, tpl, p in TEMPLATES:
        gold = [h["id"] for h in t.find_change(p["min_pct"], p["direction"], "", p["min_abs"], limit=per_kind)]
        if gold:
            qs.append({"qid": f"{g.source_id}:{kind}", "source_id": g.source_id, "kind": kind,
                       "question": tpl.format(pct=int(p["min_pct"] * 100), abs=int(p["min_abs"])), "gold_ids": gold,
                       "gold_status": "computed_by_code_unverified"})
    return qs


def score_answer(result: dict[str, Any], gold_ids: list[str]) -> dict[str, Any]:
    cited, gold = set(result.get("cited") or []), set(gold_ids)
    hit = cited & gold
    return {"valid": bool(result.get("valid")), "recall": round(len(hit) / len(gold), 3) if gold else None,
            "precision": round(len(hit) / len(cited), 3) if cited else 0.0, "cited": len(cited), "gold": len(gold)}
