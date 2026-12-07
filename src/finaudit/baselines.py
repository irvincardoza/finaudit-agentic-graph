"""Baselines that use no graph walking, to compare the agents against (see docs/tasks.md).

    passage         the task prompt exactly as AuditFraudBench gives it: no filing, no rules
    passage_rules   the same plus the team's decision rules
    passage_guided  the paper prompt plus one block: a decision procedure and the auditor's annotation rules (all223)
    whole           the rules prompt plus the whole original filing (cut at WHOLE_MAX_CHARS, and said so in the record)
    bm25            the rules prompt plus the BM25-best paragraphs and table rows of the filing for the passage
    dense           the same with the paragraphs and rows closest in meaning to the passage (local embedding model, dense.py)
    react           the graph tools with ONE agent: no planner, no critic, no code check on notes (a generic tool-using agent)

Every method returns the same record fields as the graph walk, so the same scorer reads them all.
"""
from __future__ import annotations

import math
import re
from collections import Counter
from typing import Any

from . import dense as D
from .graph.build import DocGraph
from .tasks.prompts import render_guided, render_prompt

METHODS = ("walk", "react", "passage", "passage_rules", "passage_guided", "whole", "bm25", "dense")
PASSAGE_ONLY = ("passage", "passage_rules", "passage_guided")   # one call on the model-visible input; Task 3 runs only these
NEEDS_FILING = ("walk", "react", "whole", "bm25", "dense")
WHOLE_MAX_CHARS = 700_000   # about 175k tokens
BM25_K = 12
_WS = re.compile(r"\s+")


def query_text(task: str, inputs: dict[str, Any]) -> str:
    return str(inputs.get("management_attribution") or inputs.get("passage") or inputs.get("misconduct_description") or "")


def _tok(s: str) -> list[str]:
    return re.findall(r"[a-z0-9]{2,}", s.lower())


def bm25_top(g: DocGraph, query: str, k: int = BM25_K, k1: float = 1.5, b: float = 0.75) -> list[str]:
    """Node ids of the k paragraphs / table rows with the best BM25 score for the query (plain Okapi BM25)."""
    docs = {n.id: _tok(n.text) for n in g.nodes.values() if n.type in ("PARAGRAPH", "ROW")}
    N = len(docs) or 1
    avg = sum(len(d) for d in docs.values()) / N or 1.0
    df = Counter(w for d in docs.values() for w in set(d))
    q = set(_tok(query))
    scores = []
    for nid, d in docs.items():
        tf = Counter(d)
        sc = sum(math.log(1 + (N - df[w] + 0.5) / (df[w] + 0.5)) * tf[w] * (k1 + 1) / (tf[w] + k1 * (1 - b + b * len(d) / avg))
                 for w in q if w in tf)
        if sc > 0:
            scores.append((-sc, nid))
    return [nid for _, nid in sorted(scores)[:k]]


def build_prompt(method: str, task: str, inputs: dict[str, Any], g: DocGraph | None = None, filing_text: str = "",
                 embedder: D.Embedder | None = None, dense_cfg: dict[str, Any] | None = None) -> tuple[str, dict[str, Any]]:
    """(prompt, extra record fields) for a one-call method. `embedder` is only used by `dense` (default: the configured local model)."""
    if method == "passage":
        return render_prompt(task, inputs), {}
    if method == "passage_rules":
        return render_prompt(task, inputs, rules=True), {}
    if method == "passage_guided":
        return render_guided(task, inputs), {}
    base = render_prompt(task, inputs, rules=True)
    head, sep, tail = base.partition("Return your answer as valid JSON")
    if method == "whole":
        text = filing_text[:WHOLE_MAX_CHARS]
        ctx = f"ORIGINAL FILING (full text):\n{text}\n\n"
        return head + ctx + sep + tail, {"truncated": len(filing_text) > WHOLE_MAX_CHARS, "filing_chars": len(text)}
    if method in ("bm25", "dense"):
        assert g is not None
        if method == "bm25":
            ids = bm25_top(g, query_text(task, inputs))
        else:
            ids = D.dense_top(g, query_text(task, inputs), embedder or D.get_embedder(dense_cfg), cfg=dense_cfg)
        lines = [f"[{i}] {_WS.sub(' ', g.nodes[i].text)[:900]}" for i in ids]
        ctx = "RETRIEVED PASSAGES FROM THE ORIGINAL FILING:\n" + "\n".join(lines) + "\n\n"
        extra: dict[str, Any] = {"retrieved": ids}
        if method == "dense":
            extra["embedding_model"] = D.settings(dense_cfg)["model"]
        return head + ctx + sep + tail, extra
    raise ValueError(f"{method!r} is not a one-call method")
