"""Baselines that use no graph walking, to compare the agents against (see docs/tasks.md).

    passage         the task prompt exactly as AuditFraudBench gives it: no filing, no rules
    passage_rules   the same plus the team's decision rules
    whole           the rules prompt plus the whole original filing (cut at WHOLE_MAX_CHARS, and said so in the record)
    bm25            the rules prompt plus the BM25-best paragraphs and table rows of the filing for the passage
    react           the graph tools with ONE agent: no planner, no critic, no code check on notes (a generic tool-using agent)

Every method returns the same record fields as the graph walk, so the same scorer reads them all.
"""
from __future__ import annotations

import math
import re
from collections import Counter
from typing import Any

from .graph.build import DocGraph
from .tasks.prompts import render_prompt

METHODS = ("walk", "react", "passage", "passage_rules", "whole", "bm25")
NEEDS_FILING = ("walk", "react", "whole", "bm25")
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


def build_prompt(method: str, task: str, inputs: dict[str, Any], g: DocGraph | None = None, filing_text: str = "") -> tuple[str, dict[str, Any]]:
    """(prompt, extra record fields) for a one-call method."""
    if method == "passage":
        return render_prompt(task, inputs), {}
    if method == "passage_rules":
        return render_prompt(task, inputs, rules=True), {}
    base = render_prompt(task, inputs, rules=True)
    head, sep, tail = base.partition("Return your answer as valid JSON")
    if method == "whole":
        text = filing_text[:WHOLE_MAX_CHARS]
        ctx = f"ORIGINAL FILING (full text):\n{text}\n\n"
        return head + ctx + sep + tail, {"truncated": len(filing_text) > WHOLE_MAX_CHARS, "filing_chars": len(text)}
    if method == "bm25":
        assert g is not None
        ids = bm25_top(g, query_text(task, inputs))
        lines = [f"[{i}] {_WS.sub(' ', g.nodes[i].text)[:900]}" for i in ids]
        ctx = "RETRIEVED PASSAGES FROM THE ORIGINAL FILING:\n" + "\n".join(lines) + "\n\n"
        return head + ctx + sep + tail, {"retrieved": ids}
    raise ValueError(f"{method!r} is not a one-call method")
