"""Task 2 probability-output condition ``probability_t2`` (one call, passage only, paper instruction text unchanged).

Why: balanced accuracy at the model's own yes/no threshold conflates two things: how well the model RANKS passages and where its
implicit cut-off sits. Our completeness and graph runs moved the cut-off without clearly improving the ranking. This condition adds one
output key, ``probability_misleading`` in [0, 1], so ROC-AUC (ranking, threshold-free) can be reported and a decision threshold can be
chosen on a DEVELOPMENT split only (``evaluation/threshold.py``) and applied unchanged to held-out data.

The instruction paragraph is Template 2 verbatim; only the output contract gains the extra key. No outside evidence, no label hints.
"""
from __future__ import annotations

from typing import Any

from ..util import hash_obj

PROBABILITY_METHODS = ("probability_t2",)
SCORE_KEY = "probability_misleading"
VERSION = "probability_t2_v1"
EXTRA_INFERENCE_CALLS = 0

_TEMPLATE = ("You are a financial disclosure analyst.\nInput passage:\n{passage}\nTask:\n"
             "Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, "
             "and explain your judgment. Also give your probability that the passage is misleading, as a number between 0 and 1.\n"
             "Return your answer as valid JSON with exactly these keys:\n"
             '{{ "is_misleading": true or false, "probability_misleading": a number between 0 and 1, "explanation": "brief explanation" }}')


def score_key_for(method: str | None) -> str | None:
    return SCORE_KEY if method in PROBABILITY_METHODS else None


def template_hash() -> str:
    return hash_obj({"template": _TEMPLATE, "version": VERSION})


def render(method: str, task: str, inputs: dict[str, Any]) -> str:
    if method not in PROBABILITY_METHODS:
        raise ValueError(f"unknown probability method {method!r}")
    if task != "task2":
        raise ValueError(f"{method} is defined for task2 only (got {task!r})")
    return _TEMPLATE.format(passage=inputs["passage"])
