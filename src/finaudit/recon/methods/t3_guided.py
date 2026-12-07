"""Task 3 'guided' prompt, frozen 2026-11-30 BEFORE its first run on any data: ``t3_guided_v1``.

The paper's Template 3 is kept word for word (persona, the five category definitions, task sentence and output
contract). ONE block is inserted immediately before "Task:": a short decision procedure plus the project's annotation
rules for overlapping categories (docs/recon/annotation/GUIDELINE.md, T3-R1 to T3-R6 and T3-R8). Those rules were written
before the BA reviewed the test split and are the same rules the reviewer applied, so the block clarifies the task's
category boundaries; it does not add evidence, examples, category hints computed by code, or anything from a test item.
One call per example; same output keys as the paper.

Caveat to report with any result: because the human labels were made under these rules, a prompt that states them
aligns the model with the annotation protocol. Compare it with the paper prompt AND with the existing `rules` prompt.
"""
from __future__ import annotations

from typing import Any

from ..models.prompts import render_prompt
from ..util import hash_obj

T3G_METHODS = ("t3_guided_v1",)
VERSION = "t3_guided_v1"
EXTRA_INFERENCE_CALLS = 0

BLOCK = (
    "How to decide (follow these steps before answering):\n"
    "1. List every distinct misconduct finding in the narrative. For each, note what was done, to which account or "
    "disclosure, in which period, and any dollar amount or percentage the narrative gives.\n"
    "2. Pick the DOMINANT finding: the one with the largest stated financial impact on reported results. Only if no impact "
    "is stated, pick the first-listed primary finding. Do not simply pick the first finding mentioned when a later one is larger.\n"
    "3. Classify that dominant finding using the definitions above and these rules for overlapping cases:\n"
    "   - A falsified operational metric or public statement (users, backlog, capacity, core sales growth) that is not a booked "
    "GAAP revenue or expense amount is NARRATIVE_DISTORTION, even if words like 'fictitious sales' appear. Fictitious sales "
    "booked as revenue are REVENUE_TIMING.\n"
    "   - Reserve or accrual changes made to hit consensus EPS or internal targets, or reserves built and released across periods, "
    "are EARNINGS_SMOOTHING. An unsupported or miscalculated estimate with no target-driven pattern is ACCOUNTING_ESTIMATE.\n"
    "   - Postponing a loss or impairment already known to be required, failing to accrue a known liability, capitalizing costs "
    "that should be expensed, or booking supplier rebates or cost savings early to lower costs is EXPENSE_DEFERRAL. Biased inputs "
    "or assumptions inside an estimate or impairment model are ACCOUNTING_ESTIMATE.\n"
    "   - Use NARRATIVE_DISTORTION only when no specific booked accounting entry is the dominant mechanism. Misleading statements "
    "that merely repeat a misstated entry take that entry's category.\n"
    "4. In the explanation, state the mechanism (what was done to which account, in which period) and why it beats the closest "
    "alternative category. Do not cite statute numbers.\n"
)


def template_hash() -> str:
    return hash_obj({"version": VERSION, "block": BLOCK})


def render(method: str, task: str, inputs: dict[str, Any]) -> str:
    if method not in T3G_METHODS:
        raise ValueError(f"unknown Task 3 guided method {method!r}")
    if task != "task3":
        raise ValueError(f"{method} is defined for task3 only (got {task!r})")
    base = render_prompt("task3", inputs)
    head, sep, tail = base.partition("Task:\n")
    if not sep:
        raise ValueError("paper Template 3 lacks the 'Task:' line")
    return f"{head}{BLOCK}\n{sep}{tail}"
