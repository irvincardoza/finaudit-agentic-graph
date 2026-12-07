"""Task 2 instruction conditions: ``completeness_t2`` and its length-matched control ``completeness_control_t2``.

Motivation (paper Appendix C.3.4, "omission blindness"): models check whether any sentence is false, not whether the
passage is complete. The paper's own Task 2 definition already says a passage is misleading if it "omitted material
context, downplayed unsustainable or non-recurring drivers, or framed performance in a way that obscured the underlying
misconduct", so the treatment only re-states that definition as the question the model asks. It adds NO outside
evidence, no hidden restatement or enforcement text, and no label hints (Task 2 input stays the passage alone;
AGENTS.md rule 3). One inference call; the output contract (keys, types) is byte-identical to the paper template.

* ``completeness_t2``: instruction asks what a reader would need that the passage does not say, then to decide.
* ``completeness_control_t2``: an instruction of about the same length that asks for careful, neutral reading and
  carries no completeness question. If the treatment beats the baseline but not this control, the gain is prompt
  length or wording, not the completeness question.

Only Task 2 is defined; other tasks raise. The templates are hashed separately from ``structured_facts`` so the
approved plan IDs and provenance audits of the earlier ``dev_cmp_v3`` runs stay valid.
"""
from __future__ import annotations

from typing import Any

from ..util import hash_obj

COMPLETENESS_METHODS = ("completeness_t2", "completeness_control_t2")
EXTRA_INFERENCE_CALLS = 0
VERSION = "completeness_t2_v1"

_HEAD = "You are a financial disclosure analyst.\nInput passage:\n{passage}\nTask:\n"
_TAIL = ("\nReturn your answer as valid JSON with exactly these keys:\n"
         '{{ "is_misleading": true or false, "explanation": "brief explanation" }}')

_TREATMENT = ("Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, "
              "and explain your judgment. A passage can mislead without any false sentence: by selective emphasis, by omitting material "
              "context, by downplaying unsustainable or non-recurring drivers, or by framing performance so that the underlying "
              "cause is obscured. Before deciding, ask what a reader would need to know to judge the performance or condition the "
              "passage describes, and whether the passage gives it. Base your judgment only on the passage.")
_CONTROL = ("Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, "
            "and explain your judgment. Read the passage carefully and in full. Consider what it says, how it is worded and how it is "
            "organised, and the context of financial reporting in which it appears, before you reach a decision. "
            "Base your judgment only on the passage.")

_TEMPLATES = {"completeness_t2": _HEAD + _TREATMENT + _TAIL, "completeness_control_t2": _HEAD + _CONTROL + _TAIL}


def template_hash() -> str:
    return hash_obj({"templates": _TEMPLATES, "version": VERSION})


def render(method: str, task: str, inputs: dict[str, Any]) -> str:
    if method not in COMPLETENESS_METHODS:
        raise ValueError(f"unknown completeness method {method!r}")
    if task != "task2":
        raise ValueError(f"{method} is defined for task2 only (got {task!r})")
    return _TEMPLATES[method].format(passage=inputs["passage"])
