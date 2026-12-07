"""Task 1 and Task 2 'guided' prompts, frozen 2026-12-06 BEFORE their first run on any data: ``t1_guided_v1``, ``t2_guided_v1``.

Built the same way as ``t3_guided_v1`` (PROTOCOL.md, 2026-12-06 entry). The paper's Template 1 / Template 2 is kept word
for word (persona, inputs, task sentence and output contract). ONE block is inserted immediately before "Task:": a short
decision procedure plus the annotation-guideline rules the reviewer labelled with that a model can apply to the visible
input (docs/recon/annotation/GUIDELINE.md):
  * Task 1: T1-R2, T1-R3, T1-R5, T1-R6, T1-R7b, and the existing ``rules`` sentence.
  * Task 2: the existing ``rules`` sentence and T2-R5. T2-R1, T2-R2 and T2-R4 need the enforcement record or the restating
    filing, which the model never sees (Task 2 input stays the passage only), so they are left out.
No evidence, examples, code-computed hints or anything from a dataset item is added. One call per example; same output keys.

Caveats to report with any result: (1) the blocks state rules the reviewer labelled with, so they align the model with the
annotation protocol (compare with the paper prompt AND ``rules``); (2) they were written after earlier Task 1/2 results on
dev and Irvin's sets had been seen, so they are not blind to those.
"""
from __future__ import annotations

from typing import Any

from ..models.prompts import render_prompt
from ..util import hash_obj

T12G_METHODS = ("t1_guided_v1", "t2_guided_v1")
TASK_OF = {"t1_guided_v1": "task1", "t2_guided_v1": "task2"}
EXTRA_INFERENCE_CALLS = 0

T1_BLOCK = (
    "How to decide (follow these steps before answering):\n"
    "1. Identify the performance change the narrative explains (which line item, which periods, how much) and every driver "
    "management credits for it.\n"
    "2. Compare the reported and restated figures. Use only figures with the same line item, period length and unit. For "
    "each line tied to a stated driver, note whether the restatement changed it, by how much and in which direction: a "
    "positive adjustment increases the item, a negative one reduces it.\n"
    "3. Decide with these rules:\n"
    "   - The question is whether the STATED SOURCE of the change is right, not whether the change still exists. A change that "
    "survives the restatement can still be wrongly attributed if the restatement shows part of it came from somewhere else.\n"
    "   - If the stated driver is the true driver and only its amount was misstated, the attribution is correct "
    "(attribution_correct = true).\n"
    "   - If the restatement did not adjust the line management explains, while other lines were adjusted, the explanation "
    "still holds (attribution_correct = true).\n"
    "   - attribution_correct = false if the restated figures show that the change, or a material part of it, came from a "
    "source other than the one management stated (for example improper revenue recognition, reserve or estimate changes, "
    "acquisitions, one-time items), or that the stated driver itself was inflated.\n"
    "4. In the explanation, name the line(s) and figures you compared, the direction of each adjustment you cite, and which "
    "source actually explains the change.\n"
)

T2_BLOCK = (
    "How to decide (follow these steps before answering):\n"
    "1. List the passage's main performance claims and the driver it credits for each.\n"
    "2. For each claim, check: is the driver specific and quantified? Does the passage present one-off, non-recurring or "
    "unsustainable items as ongoing performance? Does it emphasise favourable framing (records, streaks, adjusted or "
    "non-GAAP measures, results exactly meeting targets, control or compliance assurances) over the underlying results? "
    "Does it leave out negatives, offsets or one-off items a reader would need to judge the claim?\n"
    "3. Decide with this rule: is_misleading = true when the passage's main performance claims rest on drivers that are "
    "unquantified, selectively emphasised or framed so that a reader would infer sustainable operating performance the "
    "passage does not substantiate, and the balancing context does not offset this. is_misleading = false when the claims "
    "are specific and quantified and the passage discloses the negatives, offsets or one-off items needed for a complete "
    "picture of what it discusses.\n"
    "4. In the explanation, name the misleading element (selective emphasis, omitted context, favourable framing or "
    "inconsistency) and the claim it affects; or, if not misleading, say why the passage is complete for its claims.\n"
)

BLOCKS = {"task1": T1_BLOCK, "task2": T2_BLOCK}


def template_hash() -> str:
    return hash_obj({"version": "t12_guided_v1", "blocks": BLOCKS})


def render(method: str, task: str, inputs: dict[str, Any]) -> str:
    if method not in T12G_METHODS:
        raise ValueError(f"unknown Task 1/2 guided method {method!r}")
    if task != TASK_OF[method]:
        raise ValueError(f"{method} is defined for {TASK_OF[method]} only (got {task!r})")
    base = render_prompt(task, inputs)
    head, sep, tail = base.partition("Task:\n")
    if not sep:
        raise ValueError(f"paper template for {task} lacks the 'Task:' line")
    return f"{head}{BLOCKS[task]}\n{sep}{tail}"


def render_for_task(task: str, inputs: dict[str, Any]) -> str:
    """The guided prompt for a task (used by ag2_guided)."""
    return render({"task1": "t1_guided_v1", "task2": "t2_guided_v1"}[task], task, inputs)
