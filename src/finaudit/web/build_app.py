"""Build a one-file web app (HTML) that shows Task 4 and Task 5 for one filing. No server needed: open the file.

    finaudit app example:ex_case_sncr_aaer4302_t2 --out app.html --title "Synchronoss Technologies, original 10-K"

Everything is computed here by the same code the command line uses and embedded in the page: the graph, the red flags
(Task 4) and every table row with its current and prior-year value (Task 5 queries run in the browser).
The page loads the 3d-force-graph library from the jsDelivr CDN.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from ..graph.build import DocGraph
from ..redflags.catalog import BY_ID
from ..redflags.detectors import _section
from ..redflags.localize import localize
from ..redflags.tables import cur_prior, table_of
from ..viz.html3d import COLORS, graph_payload


def app_data(g: DocGraph, title: str) -> dict:
    loc = localize(g, top_k=1000)
    flags = [{"rank": f["rank"], "rule": f["rule"], "name": f["rule_name"], "kind": BY_ID[f["rule"]].kind,
              "nodes": f["nodes"], "section": f["section"], "detail": f["detail"], "source": f["source"],
              "meaning": BY_ID[f["rule"]].meaning, "score": f["score"]} for f in loc["flags"]]
    texts, rows = {}, []
    for n in g.nodes.values():
        if n.type == "PARAGRAPH":
            texts[n.id] = {"t": re.sub(r"\s+", " ", n.text)[:900], "s": _section(g, n.id), "k": "paragraph"}
        elif n.type == "ROW":
            texts[n.id] = {"t": re.sub(r"\s+", " ", n.text)[:300], "s": _section(g, n.id), "k": "row"}
            cp = cur_prior(g, n.id, strict=True)
            if cp and n.data.get("label"):
                tid = table_of(g, n.id)
                rows.append({"id": n.id, "label": n.data["label"][:90], "cur": cp[0], "prior": cp[1], "section": _section(g, n.id),
                             "cols": (g.nodes[tid].data.get("header", "")[:110] if tid else "")})
    links = {}
    for a, r, b in g.edges:
        if r in ("same_number", "refers_to"):
            links.setdefault(a, []).append([r, b])
            links.setdefault(b, []).append([r, a])
    payload = graph_payload(g, max_nodes=len(g.nodes))
    whole = sum(len(n.text) for n in g.nodes.values() if n.type in ("PARAGRAPH", "ROW")) // 4
    return {"title": title, "source": g.source_id, "stats": g.stats(), "tokens_whole": whole, "flags": flags,
            "n_candidates": loc["n_candidates"], "texts": texts, "rows": rows, "links": links, "graph": payload, "colors": COLORS}


def write_app(g: DocGraph, out: str | Path, title: str) -> dict:
    d = app_data(g, title)
    html = (Path(__file__).parent / "app_template.html").read_text(encoding="utf-8")
    Path(out).write_text(html.replace("__TITLE__", title).replace("__DATA__", json.dumps(d).replace("</", "<\\/")), encoding="utf-8")
    return {"flags": len(d["flags"]), "rows": len(d["rows"]), "bytes": Path(out).stat().st_size}
