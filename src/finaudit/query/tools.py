"""Task 5 tools: the three walking tools plus two structured queries an auditor asks all the time."""
from __future__ import annotations

import re
from typing import Any

from ..agents.tools import GraphTools
from ..redflags.tables import cur_prior, growth
from ..redflags.detectors import _section


class QueryTools(GraphTools):
    def __init__(self, g, seeds):
        super().__init__(g, seeds)
        self.computed: dict[str, list[float]] = {}  # row id -> numbers the tools computed for it (current, prior, % change)

    def find_change(self, min_pct: float = 0.25, direction: str = "up", label: str = "", min_abs: float = 0.0,
                    limit: int = 15) -> list[dict[str, Any]]:
        """Rows whose current-year value moved by more than min_pct (0.25 = 25%) vs the prior year.
        direction: up | down | either. label: words that must all appear in the row label. min_abs: dollars (after units)."""
        words = [w for w in re.findall(r"[a-z0-9]+", label.lower()) if len(w) > 2]
        hits = []
        for n in self.g.nodes.values():
            if n.type != "ROW" or not n.data.get("label"):
                continue
            cp = cur_prior(self.g, n.id, strict=True)
            if not cp or cp[1] == 0:
                continue
            gr = growth(cp)
            lab = n.data["label"].lower()
            if gr is None or max(abs(cp[0]), abs(cp[1])) < min_abs or not all(w in lab for w in words):
                continue
            if (direction == "up" and gr > min_pct) or (direction == "down" and gr < -min_pct) or \
               (direction == "either" and abs(gr) > min_pct):
                hits.append((abs(gr), n.id, cp, gr))
        out = []
        for _, nid, cp, gr in sorted(hits, reverse=True)[:limit]:
            self.read_ids.add(nid)
            self._seen(nid, None)
            tid = next((o for r, o, d in self.g.neighbors(nid) if r == "contains" and d == "in"), None)
            self.computed[nid] = [cp[0], cp[1], round(gr * 100, 1)]
            out.append({"id": nid, "label": self.g.nodes[nid].data["label"][:80], "current": cp[0], "prior": cp[1],
                        "change_pct": round(gr * 100, 1), "section": _section(self.g, nid),
                        "columns": (self.g.nodes[tid].data.get("header", "")[:100] if tid else "")})
        return out

    def find_rows(self, label: str, limit: int = 8) -> list[dict[str, Any]]:
        """Rows whose label contains all the words, with their current and prior values."""
        words = [w for w in re.findall(r"[a-z0-9]+", label.lower()) if len(w) > 2]
        out = []
        for n in self.g.nodes.values():
            if n.type == "ROW" and words and all(w in n.data.get("label", "").lower() for w in words):
                cp = cur_prior(self.g, n.id)
                if cp:
                    self.computed[n.id] = [cp[0], cp[1]]
                self.read_ids.add(n.id)
                self._seen(n.id, None)
                out.append({"id": n.id, "label": n.data["label"][:80], "current": cp[0] if cp else None,
                            "prior": cp[1] if cp else None, "section": _section(self.g, n.id)})
                if len(out) >= limit:
                    break
        return out
