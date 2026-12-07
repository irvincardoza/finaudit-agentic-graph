"""Deterministic verification of a model explanation against the model-visible input (no LLM).

Used (a) inside the proposed method to decide whether one bounded revision call is justified, and (b) as an
explanation-faithfulness DIAGNOSTIC for every run (baseline included): the share of explanations that state amounts
or periods that do not occur in the input or in arithmetic derived from it (the "unsupported claims" problem).
"""
from __future__ import annotations

import re
from typing import Any

from ..audit.financials import analyze_task1, flatten
from ..audit.numbers import extract_amounts, looks_like_table_row, parse_table_row, supported
from ..models.prompts import TASK3_LABELS

_PERIOD_RE = re.compile(r"\b(?:FY\s?)?((?:19|20)\d{2})\b|\bQ([1-4])\s?((?:19|20)\d{2})\b", re.I)


def numeric_pool(task: str, inputs: dict[str, Any]) -> list[float]:
    pool: list[float] = list(flatten(inputs).values())
    for v in inputs.values():
        if isinstance(v, str):
            pool += [a.value for a in extract_amounts(v)]
            for line in v.splitlines():
                if looks_like_table_row(line):
                    pool += [x for x in parse_table_row(line).values if x is not None]
    if task == "task1":
        pool += analyze_task1(inputs).numeric_pool
    # small pairwise differences/sums of stated numbers (e.g. "up $1.6M" from 31.9 and 30.3) are derivable, so allowed
    base = list(dict.fromkeys(abs(x) for x in pool if x))[:40]  # first 40 distinct stated numbers, in order of appearance
    pool += [a - b for i, a in enumerate(base) for b in base[i + 1:]] + [a + b for i, a in enumerate(base) for b in base[i + 1:]]
    return pool


def _years(text: str) -> set[str]:
    return {m.group(1) or m.group(3) for m in _PERIOD_RE.finditer(text or "") if (m.group(1) or m.group(3))}


def _input_text(inputs: dict[str, Any]) -> str:
    import json
    return " ".join(v if isinstance(v, str) else json.dumps(v) for v in inputs.values())


def check_explanation(task: str, inputs: dict[str, Any], label: Any, explanation: str | None,
                      pool: list[float] | None = None) -> dict[str, Any]:
    """Return {"defects": [...], "n_amounts": int, "unsupported_amounts": [...], "unsupported_years": [...]}."""
    expl = explanation or ""
    pool = numeric_pool(task, inputs) if pool is None else pool
    amounts = [a for a in extract_amounts(expl) if not a.is_percent]
    unsupported = [a.raw for a in amounts if not supported(a, pool, (1.0, 1e3, 1e6, 1e9))]
    years_in = _years(_input_text(inputs))
    bad_years = sorted(_years(expl) - years_in) if years_in else []
    defects: list[str] = []
    if unsupported:
        defects.append(f"the explanation states amounts that do not occur in, and cannot be derived from, the input: {unsupported}")
    if bad_years:
        defects.append(f"the explanation refers to periods not present in the input: {bad_years}")
    if task == "task3" and isinstance(label, str):
        named = [c for c in TASK3_LABELS if c in expl and c != label]
        if named and label not in expl:
            defects.append(f"the explanation argues for {named} but the selected category is {label}")
    if task == "task2" and label is False and re.search(r"\bis (materially )?misleading\b", expl, re.I) and not re.search(r"\bnot (materially )?misleading\b", expl, re.I):
        defects.append("the explanation says the passage is misleading but is_misleading is false")
    if task == "task2" and label is True and re.search(r"\b(is )?not misleading\b", expl, re.I):
        defects.append("the explanation says the passage is not misleading but is_misleading is true")
    return {"defects": defects, "n_amounts": len(amounts), "unsupported_amounts": unsupported, "unsupported_years": bad_years}
