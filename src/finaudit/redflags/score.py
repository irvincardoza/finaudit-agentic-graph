"""Task 4 is independent of Tasks 1-3: it is not scored against their labels.

Two tools, both offline:

`summarize()`  descriptive only, no answer key: for each reviewed filing, how many flags each rule raises. Shows the
               workload an auditor would face and which rules are noisy. It makes no accuracy claim.
`score_key()`  scores the top-k flags against a human key you provide (JSONL, one line per located problem):
                   {"source_id": "...", "node_ids": ["P123", "T4.R7"], "note": "why a person flagged it"}
               Filings with no line in the key are not scored. Nobody has produced such a key yet; the intended source is
               a reviewer tagging places in the full filings (see docs/tasks.md).
"""
from __future__ import annotations

import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from ..data import gold_source, graph_source, load_examples
from ..graph.build import DocGraph, build_docgraph
from .detectors import _section
from .localize import localize


def reviewed_filings(dataset_dir: str | Path | None = None) -> dict[str, DocGraph]:
    """The original filings in the data folder, as graphs (restated filings are never included). One graph per distinct
    TEXT: the same filing can sit in the data under two source ids (Kraft Heinz FY2017 does), and it must count once.
    No folder = the auditor-reviewed examples of all task folders (batch 3 is left out, as before)."""
    out: dict[str, DocGraph] = {}
    texts: set[str] = set()
    for ex in load_examples(dataset_dir):
        if dataset_dir is None and gold_source(ex) != "auditor_reviewed":
            continue
        if ex["task"] == "task3":
            continue
        try:
            sid, txt = graph_source(dataset_dir, ex)
        except (FileNotFoundError, ValueError):
            continue
        digest = hashlib.sha256(txt.encode()).hexdigest()
        if sid not in out and digest not in texts:
            texts.add(digest)
            out[sid] = build_docgraph(txt, sid, input_source=True)
    return out


def summarize(dataset_dir: str | Path | None = None, top_k: int = 10) -> dict[str, Any]:
    rows = {}
    for sid, g in reviewed_filings(dataset_dir).items():
        loc = localize(g, top_k=1000)
        rows[sid] = {"nodes": len(g.nodes), "flags": loc["n_candidates"],
                     "by_rule": dict(Counter(f["rule"] for f in loc["flags"]))}
    return {"filings": len(rows), "per_filing": rows,
            "mean_flags_per_filing": round(sum(r["flags"] for r in rows.values()) / max(1, len(rows)), 1)}


def score_key(key_path: str | Path, filings: dict[str, DocGraph], ks: tuple[int, ...] = (5, 10, 20)) -> dict[str, Any]:
    key: dict[str, list[list[str]]] = defaultdict(list)
    for line in open(key_path):
        if line.strip():
            d = json.loads(line)
            key[d["source_id"]].append(d["node_ids"])
    res: dict[str, Any] = {"filings_scored": 0, "located_problems": 0, "missing_filings": []}
    hits = {k: {"node": 0, "section": 0} for k in ks}
    for sid, problems in key.items():
        g = filings.get(sid)
        if g is None:
            res["missing_filings"].append(sid)
            continue
        loc = localize(g, top_k=max(ks))
        res["filings_scored"] += 1
        for nodes in problems:
            res["located_problems"] += 1
            for k in ks:
                flagged = {n for f in loc["flags"][:k] for n in f["nodes"]}
                secs = {_section(g, n) for n in flagged}
                hits[k]["node"] += bool(set(nodes) & flagged)
                hits[k]["section"] += any(_section(g, n) in secs for n in nodes)
    n = res["located_problems"]
    for k in ks:
        res[f"node_hit@{k}"] = f"{hits[k]['node']}/{n}"
        res[f"section_hit@{k}"] = f"{hits[k]['section']}/{n}"
    return res
