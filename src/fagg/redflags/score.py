"""Score Task 4 against Nick's reviewed labels. Offline: the detectors are code.

Answer key (no new labels are created): in Nick's accepted examples, the passage a reviewer judged misleading
(Task 2 gold = true) or the passage whose management explanation he judged wrong (Task 1 gold = false) is a POSITIVE
location in its original filing; a passage he judged fine (Task 2 gold = false) is a NEGATIVE location.
Hits are counted in the top-k flags of that filing, by exact node and by section. The key is tiny (see the output
counts), so treat results as a check that the tool works, not as a benchmark score.
"""
from __future__ import annotations

from collections import defaultdict
from pathlib import Path
from typing import Any

from ..data import DEFAULT_DATASET, graph_source, load_examples
from ..graph.build import build_docgraph
from ..graph.seeds import seed_nodes
from .detectors import _section
from .localize import localize


def answer_key(dataset_dir: str | Path = DEFAULT_DATASET) -> dict[str, dict[str, Any]]:
    """{example_id: {"positive": bool, "task": ..., "source_id": ...}} for examples whose original filing is usable."""
    key: dict[str, dict[str, Any]] = {}
    for task in ("task1", "task2"):
        for ex in load_examples(dataset_dir, task):
            pos = (ex["gold_label"] is False) if task == "task1" else (ex["gold_label"] is True)
            neg = (ex["gold_label"] is True) if task == "task1" else (ex["gold_label"] is False)
            # Task 1 gold true means the explanation held up: that says nothing about red flags, so it is not a negative
            if task == "task1" and neg:
                continue
            key[ex["example_id"]] = {"positive": pos, "task": task}
    return key


def evaluate(dataset_dir: str | Path = DEFAULT_DATASET, ks: tuple[int, ...] = (5, 10, 20)) -> dict[str, Any]:
    key = answer_key(dataset_dir)
    skipped, rows = [], []
    graphs: dict[str, Any] = {}
    for ex in load_examples(dataset_dir):
        if ex["example_id"] not in key:
            continue
        try:
            sid, txt = graph_source(dataset_dir, ex)
        except (FileNotFoundError, ValueError) as e:
            skipped.append({"example_id": ex["example_id"], "why": str(e)[:200]})
            continue
        if sid not in graphs:
            g = build_docgraph(txt, sid, input_source=True)
            graphs[sid] = (g, localize(g, top_k=max(ks)))
        g, loc = graphs[sid]
        seeds = seed_nodes(g, ex["inputs"])
        if not seeds:
            skipped.append({"example_id": ex["example_id"], "why": "input text not found in the filing graph"})
            continue
        row = {"example_id": ex["example_id"], "positive": key[ex["example_id"]]["positive"], "source_id": sid,
               "n_flags": loc["n_candidates"]}
        for k in ks:
            top = loc["flags"][:k]
            nodes = {n for f in top for n in f["nodes"]}
            secs = {_section(g, n) for n in nodes}
            row[f"node_hit@{k}"] = bool(set(seeds) & nodes)
            row[f"section_hit@{k}"] = any(_section(g, s) in secs for s in seeds)
        rows.append(row)
    summary: dict[str, Any] = {"examples_scored": len(rows), "skipped": skipped}
    by = defaultdict(list)
    for r in rows:
        by["positives" if r["positive"] else "negatives"].append(r)
    for name, rs in by.items():
        summary[name] = {"n": len(rs), "mean_flags_per_filing": round(sum(r["n_flags"] for r in rs) / len(rs), 1)}
        for k in ks:
            for m in ("node_hit", "section_hit"):
                summary[name][f"{m}@{k}"] = f"{sum(r[f'{m}@{k}'] for r in rs)}/{len(rs)}"
    summary["rows"] = rows
    return summary
