"""Write a self-contained interactive 3D view of a filing graph (one .html file, open it in any browser).

Uses the 3d-force-graph library from the jsDelivr CDN, so the page needs internet when opened (the data is inside the
file). Drag to rotate, scroll to zoom, hover a node to read its text, click a node to fly to it.

    write_html3d(graph, "graph3d.html", max_nodes=1500, highlight={"P390": 0, "T9.R3": 1})

`highlight` maps node IDs to layers (0 = where the task input sits); those nodes are drawn large and coloured by layer.
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

from ..graph.build import DocGraph

COLORS = {"FILING": "#ffffff", "SECTION": "#f5a623", "PARAGRAPH": "#4a90d9", "TABLE": "#7ed321", "ROW": "#50e3c2",
          "ACCOUNT": "#d0021b", "ENTITY": "#bd10e0"}
LAYER_COLORS = ["#ff2d55", "#ff9500", "#ffd60a", "#32d74b", "#64d2ff"]
# edges that carry meaning first; `contains` and `next` are structure
KEEP_PRIORITY = {"same_number": 0, "refers_to": 1, "about": 2, "mentions": 3, "next": 4, "contains": 5}


def pick_nodes(g: DocGraph, max_nodes: int, must: set[str]) -> set[str]:
    """Always keep hubs and sections; fill the rest with the nodes that have the most meaningful edges."""
    keep = {n.id for n in g.nodes.values() if n.type in ("FILING", "SECTION", "ACCOUNT", "ENTITY")} | {m for m in must if m in g.nodes}
    score: dict[str, float] = {}
    for a, rel, b in g.edges:
        w = {"same_number": 6, "refers_to": 5, "about": 3, "mentions": 2, "next": 1}.get(rel, 0)
        for x in (a, b):
            score[x] = score.get(x, 0) + w
    for nid, _ in sorted(score.items(), key=lambda kv: -kv[1]):
        if len(keep) >= max_nodes:
            break
        if g.nodes[nid].type in ("PARAGRAPH", "ROW", "TABLE"):
            keep.add(nid)
    return keep


def graph_payload(g: DocGraph, max_nodes: int = 1500, highlight: dict[str, int] | None = None) -> dict:
    highlight = highlight or {}
    keep = pick_nodes(g, max_nodes, set(highlight))
    nodes = []
    for nid in keep:
        n = g.nodes[nid]
        layer = highlight.get(nid)
        text = n.data.get("label") if n.type == "ROW" and n.data.get("label") else n.text
        nodes.append({"id": nid, "type": n.type, "layer": layer,
                      "color": LAYER_COLORS[min(layer, 4)] if layer is not None else COLORS[n.type],
                      "val": 12 if layer is not None else {"FILING": 14, "SECTION": 6, "ACCOUNT": 8, "ENTITY": 6}.get(n.type, 1.5),
                      "name": f"{nid} ({n.type.lower()}): " + re.sub(r"\s+", " ", text or "")[:240]})
    links = [{"source": a, "target": b, "rel": r} for a, r, b in g.edges if a in keep and b in keep]
    return {"nodes": nodes, "links": links, "total_nodes": len(g.nodes), "total_edges": len(g.edges)}


PAGE = """<!doctype html>
<html><head><meta charset="utf-8"><title>{title}</title>
<style>
 html,body{{margin:0;height:100%;background:#0b0f19;color:#dfe6f2;font:13px system-ui,sans-serif}}
 #g{{width:100vw;height:100vh}} #legend{{position:fixed;top:12px;left:12px;background:#111a2ecc;padding:10px 12px;border-radius:8px;max-width:330px}}
 #legend b{{display:block;margin-bottom:6px}} .dot{{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:6px}}
 #legend div{{margin:2px 0}} #hint{{opacity:.7;margin-top:6px}}
</style></head><body>
<div id="g"></div>
<div id="legend"><b>{title}</b>{legend}<div id="hint">{shown} of {total_nodes} nodes shown, {nlinks} edges. Drag = rotate, scroll = zoom, click = fly to node.</div></div>
<script src="https://cdn.jsdelivr.net/npm/3d-force-graph"></script>
<script>
const data = {data};
const REL = {{same_number:"#ff2d55", refers_to:"#ffd60a", about:"#d0021b", mentions:"#6b7a99", next:"#3b4a6b", contains:"#26334d"}};
const G = ForceGraph3D()(document.getElementById('g'))
  .graphData(data).backgroundColor('#0b0f19')
  .nodeLabel('name').nodeColor('color').nodeVal('val').nodeOpacity(0.95)
  .linkColor(l => REL[l.rel] || '#444').linkOpacity(0.5)
  .linkWidth(l => l.rel === 'same_number' || l.rel === 'refers_to' ? 1.6 : 0.3)
  .linkDirectionalParticles(l => l.rel === 'same_number' ? 2 : 0).linkDirectionalParticleWidth(1.5)
  .onNodeClick(n => {{ const d = 80, r = 1 + d / Math.hypot(n.x, n.y, n.z);
     G.cameraPosition({{x: n.x * r, y: n.y * r, z: n.z * r}}, n, 1200); }});
</script></body></html>
"""


def write_html3d(g: DocGraph, out: str | Path, max_nodes: int = 1500, highlight: dict[str, int] | None = None,
                 title: str | None = None) -> dict:
    p = graph_payload(g, max_nodes, highlight)
    legend = "".join(f'<div><span class="dot" style="background:{c}"></span>{t.lower()}</div>' for t, c in COLORS.items())
    if highlight:
        legend += "".join(f'<div><span class="dot" style="background:{c}"></span>layer {i}</div>' for i, c in enumerate(LAYER_COLORS[:3]))
    data = json.dumps({"nodes": p["nodes"], "links": p["links"]}).replace("</", "<\\/")
    Path(out).write_text(PAGE.format(title=html.escape(title or g.source_id), legend=legend, shown=len(p["nodes"]),
                                     total_nodes=p["total_nodes"], nlinks=len(p["links"]), data=data), encoding="utf-8")
    return {"nodes_shown": len(p["nodes"]), "edges_shown": len(p["links"]), "nodes_total": p["total_nodes"]}
