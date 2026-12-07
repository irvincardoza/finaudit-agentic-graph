"""Task 1 Claim-Check Graph condition (``t1s_ccg``), same-prompt design as ``t1_structure``.

The paper's Template 1 is rendered exactly as the baseline, plus ONE block inserted before "Task:" holding the
Claim-Check Graph (src/finaudit/recon/ccg) built by code from the visible task inputs only. No LLM builds the block;
nothing from the label, review or hidden evidence enters it. One call per example.
"""
from __future__ import annotations

from typing import Any

from ..models.prompts import render_prompt
from ..util import hash_obj

CCG_METHODS = ("t1s_ccg", "t1s_ccg_ai", "t2_ccg_ai")
AI_GRAPHS = "docs/recon/reports/results/ccg_ai/graphs.jsonl"  # written by scripts/recon/experiments/ccg_ai_build.py (builder agent)
VERSION = "t1_ccg_v1"
HEADER = ("Claim-Check graph (built by code from the inputs above; S = sentence the company wrote, L = table line, "
          "N = number, R = reason the company gives, K = check calculated by code):")


HEADER2 = ("Claim-Check graph (built from the passage above; S = sentence, C = claim and its kind, R = reason, "
           "Q = checklist question with the answer found in the passage):")


def template_hash() -> str:
    return hash_obj({"version": VERSION, "header": HEADER, "header2": HEADER2})


def render(method: str, task: str, inputs: dict[str, Any], example_key: str = "") -> str:
    from ..ccg.build import build_task1
    from ..ccg.render import to_text
    if method not in CCG_METHODS:
        raise ValueError(f"unknown Claim-Check method {method!r}")
    want = "task2" if method == "t2_ccg_ai" else "task1"
    if task != want:
        raise ValueError(f"{method} is defined for {want} only (got {task!r})")
    base = render_prompt(task, inputs)
    head, sep, tail = base.partition("Task:\n")
    if not sep:
        raise ValueError("paper Template 1 lacks the 'Task:' line")
    if method in ("t1s_ccg_ai", "t2_ccg_ai"):
        g = _ai_graph(inputs)
    else:
        g = build_task1(inputs)
    header = HEADER2 if task == "task2" else HEADER
    return f"{head}{header}\n{to_text(g)}\n\n{sep}{tail}"


def _ai_graph(inputs: dict[str, Any]):
    """The judge reads the graph the builder agent saved; it never calls the builder itself."""
    import json
    from pathlib import Path
    from ..ccg.ai_build import graph_from_json
    key = hash_obj(inputs)[:16]
    p = Path(AI_GRAPHS)
    if p.exists():
        for line in p.open():
            rec = json.loads(line)
            if rec["key"] == key:
                return graph_from_json(rec["graph"])
    raise FileNotFoundError(f"no AI-built graph for this example in {AI_GRAPHS}; run scripts/recon/experiments/ccg_ai_build.py first")
