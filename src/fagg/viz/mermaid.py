"""A small Mermaid diagram of the neighbourhood of one node (paste into GitHub, Notion or mermaid.live)."""
from __future__ import annotations

import re

from ..graph.build import DocGraph

SHAPE = {"FILING": ("[[", "]]"), "SECTION": ("[/", "/]"), "PARAGRAPH": ("(", ")"), "TABLE": ("[", "]"), "ROW": ("[", "]"),
         "ACCOUNT": ("{{", "}}"), "ENTITY": ("((", "))")}


def _label(g: DocGraph, nid: str) -> str:
    n = g.nodes[nid]
    text = n.data.get("label") if n.type == "ROW" else n.text
    text = re.sub(r'["\[\]\(\)\{\}<>|#]', " ", re.sub(r"\s+", " ", text or ""))[:48]
    return f"{nid}: {text}"


def neighborhood_mermaid(g: DocGraph, center: str, depth: int = 1, max_nodes: int = 25) -> str:
    if center not in g.nodes:
        raise KeyError(f"no node {center!r}")
    keep, frontier = [center], [center]
    for _ in range(depth):
        nxt = []
        for n in frontier:
            for rel, o, d in g.neighbors(n):
                if o not in keep and len(keep) < max_nodes and g.nodes[o].type != "FILING":
                    keep.append(o)
                    nxt.append(o)
        frontier = nxt
    ks = set(keep)
    ids = {n: f"n{i}" for i, n in enumerate(keep)}
    lines = ["flowchart LR"]
    for n in keep:
        a, b = SHAPE[g.nodes[n].type]
        lines.append(f'    {ids[n]}{a}"{_label(g, n)}"{b}')
    for a, rel, b in g.edges:
        if a in ks and b in ks:
            lines.append(f"    {ids[a]} -->|{rel}| {ids[b]}")
    lines.append(f"    style {ids[center]} stroke-width:3px")
    return "\n".join(lines)
