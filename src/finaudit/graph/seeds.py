"""Layer 0: find where a task's input text sits in the filing graph."""
from __future__ import annotations

import re
from typing import Any

from .build import DocGraph, _norm


def seed_nodes(g: DocGraph, inputs: dict[str, Any]) -> list[str]:
    """Layer 0: the paragraph(s) holding the input text and, for Task 1, the table rows holding the reported numbers."""
    text = inputs.get("management_attribution") or inputs.get("passage") or ""
    pieces = [p for p in re.split(r"\s*(?:\[…\]|…|\.\.\.)\s*", text) if len(p) > 30]
    seeds = []
    paras = [n for n in g.nodes.values() if n.type in ("PARAGRAPH", "ROW")]
    for piece in pieces:
        for k in (80, 40):  # the start of the quote; some quotes were lightly trimmed when the case was made
            key = _norm(piece)[:k]
            hit = next((n for n in paras if key and key in _norm(n.text)), None)
            if hit:
                if hit.id not in seeds:
                    seeds.append(hit.id)
                break
    rep = inputs.get("reported_financials") or {}
    want = []
    for key, periods in rep.items():
        for v in (periods.values() if isinstance(periods, dict) else [periods]):
            if isinstance(v, (int, float)) and abs(v) >= 1:
                want.append(abs(float(v)))
    if want:
        for n in g.nodes.values():
            if n.type == "ROW" and n.data.get("values"):
                vals = [abs(x) for x in n.data["values"]]
                hits = sum(1 for w in want if any(abs(x - w) <= max(0.051, 0.0005 * w) for x in vals))
                if hits >= min(2, len(want)) and n.id not in seeds:
                    seeds.append(n.id)
    return seeds
