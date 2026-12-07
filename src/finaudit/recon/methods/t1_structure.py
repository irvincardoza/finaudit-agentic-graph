"""Task 1 evidence-STRUCTURE ablation: one fixed prompt (paper Template 1, unchanged), only the evidence representation varies.

Answers the advisor's question "what did the graph make visible that the raw data did not?" with a same-prompt design:
every condition is the paper's Template 1 rendered exactly as the baseline, plus (except the baseline itself) ONE extra
block inserted immediately before "Task:". Instructions, output contract and call count (1) are identical.

Conditions (the baseline is the existing `baseline` method):
* ``t1s_numeric``          the deterministic Tier-2 facts computed by code (restatement deltas, YoY change, growth-survives,
                           zero-adjustment flags) as plain lines.
* ``t1s_numeric_noflag``   the same, minus the lines that state the "numbers unchanged" shortcut explicitly
                           (``arith_zero_adjustment``, ``arith_all_items_unadjusted``). The tables above still show the numbers.
* ``t1s_graph``            the deterministic graph (hierarchy, Tier-1 stated facts, Tier-2 derived facts), the same text the
                           TNS-AuditGraph shows before any LLM extraction step.
* ``t1s_graph_shuf``       ``t1s_graph`` with the Tier-2 statements permuted across their slots (seeded per example): same tokens,
                           broken linkage. If it scores like ``t1s_graph``, the structure is not what helps.

No LLM is used to build any block; nothing from the label, review or hidden evidence enters it (inputs are the
visibility-checked task inputs only).
"""
from __future__ import annotations

import random
from typing import Any

from ..models.prompts import render_prompt
from ..util import hash_obj, sha256_text

T1S_METHODS = ("t1s_numeric", "t1s_numeric_noflag", "t1s_graph", "t1s_graph_shuf")
VERSION = "t1_structure_v1"
EXTRA_INFERENCE_CALLS = 0
SHORTCUT_RULES = ("arith_zero_adjustment", "arith_all_items_unadjusted")
HEADERS = {
    "numeric": "Computed facts (calculated by code from the figures above; no interpretation):",
    "graph": "Evidence graph (built by code from the inputs above; S = quoted facts, N = facts calculated from them):",
}


def template_hash() -> str:
    return hash_obj({"version": VERSION, "headers": HEADERS, "shortcut_rules": SHORTCUT_RULES})


def _graph(inputs: dict[str, Any]):
    from ..graph.builder import build_deterministic_graph
    return build_deterministic_graph("task1", inputs)


def block(method: str, inputs: dict[str, Any], example_key: str = "") -> str:
    g = _graph(inputs)
    if method in ("t1s_numeric", "t1s_numeric_noflag"):
        rels = [n for n in g.normalized if not (method == "t1s_numeric_noflag" and n.rule_id in SHORTCUT_RULES)]
        lines = [f"- {n.summary}" for n in rels] or ["- (no computed facts)"]
        return HEADERS["numeric"] + "\n" + "\n".join(lines)
    if method in ("t1s_graph", "t1s_graph_shuf"):
        if method == "t1s_graph_shuf" and len(g.normalized) > 1:
            summaries = [n.summary for n in g.normalized]
            rng = random.Random(int(sha256_text("t1s_graph_shuf|" + example_key)[:8], 16))
            for _ in range(10):  # a permutation that actually moves something
                rng.shuffle(summaries)
                if any(s != n.summary for s, n in zip(summaries, g.normalized)):
                    break
            for n, s in zip(g.normalized, summaries):
                n.summary = s
        text = g.render_tiered_context(include_hierarchy=True, include_stated=True, include_normalized=True, include_hypotheses=False)
        return HEADERS["graph"] + "\n" + text
    raise ValueError(f"unknown Task 1 structure method {method!r}")


def render(method: str, task: str, inputs: dict[str, Any], example_key: str = "") -> str:
    if method not in T1S_METHODS:
        raise ValueError(f"unknown Task 1 structure method {method!r}")
    if task != "task1":
        raise ValueError(f"{method} is defined for task1 only (got {task!r})")
    base = render_prompt("task1", inputs)
    head, sep, tail = base.partition("Task:\n")
    if not sep:
        raise ValueError("paper Template 1 lacks the 'Task:' line")
    return f"{head}{block(method, inputs, example_key)}\n{sep}{tail}"
