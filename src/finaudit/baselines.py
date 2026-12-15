"""Baselines that use no graph walking, to compare the agents against (see docs/tasks.md).

    passage         the task prompt exactly as AuditFraudBench gives it: no filing, no rules
    passage_rules   the same plus the team's decision rules
    passage_guided  the paper prompt plus one block: a decision procedure and the auditor's annotation rules (all223)
    whole           the rules prompt plus the whole original filing (cut at WHOLE_MAX_CHARS, and said so in the record)
    bm25            the rules prompt plus the BM25-best paragraphs and table rows of the filing for the passage
    dense           the same with the paragraphs and rows closest in meaning to the passage (local embedding model, dense.py)
    graph           the same prompt and the same number of passages as bm25, but the passages are chosen by the GRAPH: the
                    input's own nodes (layer 0) and then their neighbours, breadth first over tie-out (same_number),
                    cross-reference (refers_to), reading-order (next) and topic (mentions / about, through hubs) edges.
                    With --ablate shuffle_edges the same selection runs on the shuffled graph, so `graph` against its
                    shuffled twin tests the edges at a fixed token budget, and `graph` against `bm25` tests graph against
                    lexical retrieval. One call, no agents.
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

METHODS = ("walk", "react", "passage", "passage_rules", "passage_guided", "whole", "bm25", "dense", "graph")
PASSAGE_ONLY = ("passage", "passage_rules", "passage_guided")   # one call on the model-visible input; Task 3 runs only these
NEEDS_FILING = ("walk", "react", "whole", "bm25", "dense", "graph")
WHOLE_MAX_CHARS = 700_000   # about 175k tokens
BM25_K = 12
_WS = re.compile(r"\s+")


def query_text(task: str, inputs: dict[str, Any]) -> str:
    return str(inputs.get("management_attribution") or inputs.get("passage") or inputs.get("misconduct_description") or "")


def _tok(s: str) -> list[str]:
    return re.findall(r"[a-z0-9]{2,}", s.lower())


def bm25_scores(g: DocGraph, query: str, k1: float = 1.5, b: float = 0.75) -> dict[str, float]:
    """Okapi BM25 score of every paragraph / table row for the query (nodes with score 0 are left out)."""
    docs = {n.id: _tok(n.text) for n in g.nodes.values() if n.type in ("PARAGRAPH", "ROW")}
    N = len(docs) or 1
    avg = sum(len(d) for d in docs.values()) / N or 1.0
    df = Counter(w for d in docs.values() for w in set(d))
    q = set(_tok(query))
    out = {}
    for nid, d in docs.items():
        tf = Counter(d)
        sc = sum(math.log(1 + (N - df[w] + 0.5) / (df[w] + 0.5)) * tf[w] * (k1 + 1) / (tf[w] + k1 * (1 - b + b * len(d) / avg))
                 for w in q if w in tf)
        if sc > 0:
            out[nid] = sc
    return out


# edge priority for `graph`: lower is taken first inside one hop
GRAPH_REL_PRIORITY = {"same_number": 0, "refers_to": 1, "next": 2, "mentions": 3, "about": 3}
GRAPH_HUB_FANOUT = 8      # members taken from one hub / section / table, best BM25 first (as traverse does)
GRAPH_MAX_HOPS = 3
_CONTENT = ("PARAGRAPH", "ROW")
_CONTAINERS = ("ACCOUNT", "ENTITY", "SECTION", "TABLE")


def graph_top(g: DocGraph, seeds: list[str], query: str, k: int = BM25_K, hops: int = GRAPH_MAX_HOPS) -> tuple[list[str], int]:
    """(node ids, how many of them the graph chose) for the `graph` method.

    Layer 0 first, then breadth first from it. Inside one hop, candidates are ordered by edge priority and then by BM25
    score for the input, so lexical scores only break ties between nodes the graph already offers. A hub, section or
    table reached by an edge is opened to its GRAPH_HUB_FANOUT best members. If the neighbourhood runs out before k
    nodes, the rest is filled from the BM25 ranking, so every method sees the same number of passages; the record says
    how many came from the graph. hops=0 is the anchor-only control: layer 0, then BM25, no edge is followed."""
    score = bm25_scores(g, query)
    chosen = [s for s in seeds if s in g.nodes and g.nodes[s].type in _CONTENT][:k]
    visited, frontier = set(seeds), list(seeds)
    for _ in range(hops):
        if len(chosen) >= k or not frontier:
            break
        cand: dict[str, tuple[int, float]] = {}
        for u in frontier:
            for rel, v, _dir in g.neighbors(u):
                if rel not in GRAPH_REL_PRIORITY or v in visited or v not in g.nodes:
                    continue
                pri, t = GRAPH_REL_PRIORITY[rel], g.nodes[v].type
                if t in _CONTENT:
                    members = [v]
                elif t in _CONTAINERS:
                    members = sorted((m for r2, m, d2 in g.neighbors(v) if r2 in ("mentions", "about", "contains")
                                      and m in g.nodes and g.nodes[m].type in _CONTENT and m not in visited),
                                     key=lambda m: -score.get(m, 0.0))[:GRAPH_HUB_FANOUT]
                    visited.add(v)
                else:
                    continue
                for m in members:
                    key = (pri, -score.get(m, 0.0))
                    if m not in cand or key < cand[m]:
                        cand[m] = key
        frontier = []
        for m, _key in sorted(cand.items(), key=lambda kv: (kv[1], kv[0])):
            if m in visited:
                continue
            visited.add(m)
            frontier.append(m)
            if len(chosen) < k:
                chosen.append(m)
    n_graph = len(chosen)
    if n_graph < k:
        for nid, _ in sorted(score.items(), key=lambda kv: (-kv[1], kv[0])):
            if nid not in chosen:
                chosen.append(nid)
            if len(chosen) >= k:
                break
    return chosen, n_graph


def bm25_top(g: DocGraph, query: str, k: int = BM25_K, k1: float = 1.5, b: float = 0.75) -> list[str]:
    """Node ids of the k paragraphs / table rows with the best BM25 score for the query (plain Okapi BM25)."""
    return [nid for nid, _ in sorted(bm25_scores(g, query, k1, b).items(), key=lambda kv: (-kv[1], kv[0]))[:k]]


def build_prompt(method: str, task: str, inputs: dict[str, Any], g: DocGraph | None = None, filing_text: str = "",
                 embedder: D.Embedder | None = None, dense_cfg: dict[str, Any] | None = None,
                 seeds: list[str] | None = None, hops: int = GRAPH_MAX_HOPS) -> tuple[str, dict[str, Any]]:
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
    if method in ("bm25", "dense", "graph"):
        assert g is not None
        n_graph = None
        if method == "bm25":
            ids = bm25_top(g, query_text(task, inputs))
        elif method == "graph":
            ids, n_graph = graph_top(g, seeds or [], query_text(task, inputs), hops=hops)
        else:
            ids = D.dense_top(g, query_text(task, inputs), embedder or D.get_embedder(dense_cfg), cfg=dense_cfg)
        lines = [f"[{i}] {_WS.sub(' ', g.nodes[i].text)[:900]}" for i in ids]
        ctx = "RETRIEVED PASSAGES FROM THE ORIGINAL FILING:\n" + "\n".join(lines) + "\n\n"
        extra: dict[str, Any] = {"retrieved": ids}
        if n_graph is not None:
            extra["from_graph"] = n_graph
        if method == "dense":
            extra["embedding_model"] = D.settings(dense_cfg)["model"]
        return head + ctx + sep + tail, extra
    raise ValueError(f"{method!r} is not a one-call method")
