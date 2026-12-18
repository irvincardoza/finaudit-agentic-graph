"""The three tools an agent uses to walk a filing graph: search, traverse, read. Pure code, no model.

Tracks which nodes were read (an agent may only cite nodes it read) and each node's layer:
layer 0 = the input's own nodes; a node first reached by `traverse` from a layer-k node is layer k+1;
a node first reached by `search` has no layer (a jump).
"""
from __future__ import annotations

import re

from ..graph.build import DocGraph, _norm

HUB_FANOUT, PREVIEW, READ_CAP, NOTE_CAP = 8, 160, 1500, 40
EDGE_TYPES = ("same_number", "refers_to", "about", "mentions", "same_table", "next", "section")

# ----------------------------------------------------------------------------------------------------------- tools
class GraphTools:
    """The three tools the explorers use. Pure code over the graph; also tracks what was read and each node's layer."""

    def __init__(self, g: DocGraph, seeds: list[str], search: str = "words"):
        if search not in ("words", "bm25"):
            raise ValueError(f"search must be 'words' or 'bm25', not {search!r}")
        self.search_mode = search
        self.g = g
        self.read_ids: set[str] = set(seeds)
        self.layer: dict[str, int | None] = {s: 0 for s in seeds}

    def _section(self, nid: str) -> str:
        cur = nid
        for _ in range(3):
            parent = next((o for r, o, d in self.g.neighbors(cur) if r == "contains" and d == "in"), None)
            if parent is None:
                return ""
            if self.g.nodes[parent].type == "SECTION":
                return self.g.nodes[parent].text[:60]
            cur = parent
        return ""

    def _preview(self, nid: str, n: int = PREVIEW) -> str:
        t = re.sub(r"\s+", " ", self.g.nodes[nid].text)
        return t if len(t) <= n else t[: n - 1] + "…"

    def _seen(self, nid: str, layer: int | None) -> None:
        if nid not in self.layer:
            self.layer[nid] = layer

    def outline(self) -> str:
        lines = []
        for n in self.g.nodes.values():
            if n.type == "SECTION":
                kids = [o for r, o, d in self.g.neighbors(n.id) if r == "contains" and d == "out"]
                n_p = sum(1 for k in kids if self.g.nodes[k].type == "PARAGRAPH")
                n_t = sum(1 for k in kids if self.g.nodes[k].type == "TABLE")
                lines.append(f"{n.id} | {n.text[:70]} | {n_p} paragraphs, {n_t} tables")
        return "\n".join(lines)

    def search(self, query: str, k: int = 6) -> list[dict]:
        if self.search_mode == "bm25":
            # fix `bm25_search`: rank by BM25 (rare words count more, ties do not fall back to document order) and
            # ignore quotes, which made 19-26% of word-count searches return nothing
            from ..baselines import bm25_top
            ids = bm25_top(self.g, str(query), k)
        else:
            words = [w for w in re.findall(r"[a-z0-9&]+", str(query).lower()) if len(w) > 2]
            if not words:
                return []
            need = max(1, (len(words) + 1) // 2)
            scored = []
            for n in self.g.nodes.values():
                if n.type not in ("PARAGRAPH", "ROW"):
                    continue
                t = _norm(n.text)
                hits = sum(1 for w in set(words) if w in t)
                if hits >= need:
                    scored.append((-hits, n.id))
            ids = [nid for _, nid in sorted(scored)[:k]]
        out = []
        for nid in ids:
            self._seen(nid, None)
            out.append({"id": nid, "how": f"search '{query}'", "section": self._section(nid), "text": self._preview(nid)})
        return out

    def traverse(self, ids: list[str], edges: list[str] | None = None, k: int = 12) -> list[dict]:
        # models sometimes send edges as one string or as objects: keep the edge-type names, else use every type
        edges = [edges] if isinstance(edges, str) else edges if isinstance(edges, list) else []
        want = {e for e in edges if isinstance(e, str)} or set(EDGE_TYPES)
        out: dict[str, dict] = {}

        def add(nid: str, how: str, src: str) -> None:
            if nid in out or nid in ids or self.g.nodes[nid].type not in ("PARAGRAPH", "ROW"):
                return
            src_layer = self.layer.get(src)
            self._seen(nid, None if src_layer is None else src_layer + 1)
            out[nid] = {"id": nid, "how": f"{how} from {src}", "section": self._section(nid), "text": self._preview(nid)}

        for src in ids:
            if src not in self.g.nodes:
                continue
            # a section or table is entered through its own children: the planner starts from outline IDs (SEC3, T12)
            stype = self.g.nodes[src].type
            kids = [x for r2, x, d2 in self.g.neighbors(src) if r2 == "contains" and d2 == "out"]
            if stype == "SECTION" and "section" in want:
                for x in [x for x in kids if self.g.nodes[x].type == "PARAGRAPH"][:6]:
                    add(x, "section start", src)
            if stype == "TABLE" and "same_table" in want:
                for x in [x for x in kids if self.g.nodes[x].type == "ROW"][:8]:
                    add(x, "table row", src)
            for rel, o, d in self.g.neighbors(src):
                t = self.g.nodes[o].type
                if rel in ("same_number", "next") and rel in want:
                    add(o, rel, src)
                elif rel == "refers_to" and "refers_to" in want and t == "SECTION":
                    first = next((x for r2, x, d2 in self.g.neighbors(o) if r2 == "contains" and d2 == "out"
                                  and self.g.nodes[x].type == "PARAGRAPH"), None)
                    if first:
                        add(first, f"refers_to section '{self.g.nodes[o].text[:40]}'", src)
                elif rel == "mentions" and t in ("ACCOUNT", "ENTITY"):
                    if t == "ACCOUNT" and "about" in want:
                        for r2, sec, d2 in self.g.neighbors(o):
                            if r2 == "about":
                                first = next((x for r3, x, d3 in self.g.neighbors(sec) if r3 == "contains" and d3 == "out"
                                              and self.g.nodes[x].type == "PARAGRAPH"), None)
                                if first:
                                    add(first, f"about: note '{self.g.nodes[sec].text[:40]}' on {self.g.nodes[o].text}", src)
                    if "mentions" in want:
                        members = sorted((x for r2, x, d2 in self.g.neighbors(o) if r2 == "mentions" and x != src),
                                         key=lambda x: (self.g.nodes[x].type != "ROW", x))
                        for x in members[:HUB_FANOUT]:
                            add(x, f"shares {t.lower()} {self.g.nodes[o].text}", src)
                elif rel == "contains" and d == "in" and t in ("TABLE", "SECTION"):
                    if t == "TABLE" and "same_table" in want:
                        for r2, x, d2 in self.g.neighbors(o):
                            if r2 == "contains" and d2 == "out":
                                add(x, "same_table", src)
                    if t == "SECTION" and "section" in want:
                        kids = [x for r2, x, d2 in self.g.neighbors(o) if r2 == "contains" and d2 == "out"
                                and self.g.nodes[x].type == "PARAGRAPH"]
                        for x in kids[:3]:
                            add(x, "same section (start)", src)
        return list(out.values())[:k]

    def read(self, ids: list[str]) -> list[dict]:
        out = []
        for nid in ids[:6]:
            if nid not in self.g.nodes:
                out.append({"id": nid, "error": "no such node"})
                continue
            n = self.g.nodes[nid]
            body = n.text if len(n.text) <= READ_CAP else n.text[:READ_CAP] + "…"
            if n.type == "SECTION":  # a heading alone says little: list what the section starts with
                kids = [o for r, o, d in self.g.neighbors(nid) if r == "contains" and d == "out"
                        and self.g.nodes[o].type in ("PARAGRAPH", "TABLE")][:8]
                body = f"section '{n.text}' starts with: " + " | ".join(f"{k}: {self._preview(k, 100)}" for k in kids)
            if n.type == "ROW":
                tbl = next((o for r, o, d in self.g.neighbors(nid) if r == "contains" and d == "in"), None)
                if tbl and self.g.nodes[tbl].data.get("header"):
                    body = f"table columns: {self.g.nodes[tbl].data['header']}\nrow: {body}"
            self.read_ids.add(nid)
            self._seen(nid, None)
            out.append({"id": nid, "type": n.type.lower(), "section": self._section(nid), "layer": self.layer.get(nid),
                        "text": body})
        return out

