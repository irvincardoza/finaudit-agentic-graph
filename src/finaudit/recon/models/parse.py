"""Strict parsing/validation of model outputs against the per-task JSON schema.

Invalid outputs are NEVER dropped: they get an ``invalid_reason`` and are counted downstream.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from typing import Any

from .prompts import TASK3_LABELS, TASK_LABEL_KEY

_FENCE_RE = re.compile(r"^\s*```(?:json|JSON)?\s*\n?(.*?)\n?```\s*$", re.DOTALL)


# fence_tolerant: exactly ONE complete outer Markdown fence (``` or ```json) wrapping the whole response may be removed; nothing else.
_ONE_FENCE_RE = re.compile(r"\A```(?:json|JSON)?[ \t]*\r?\n(.*?)\r?\n?```\Z", re.DOTALL)
PARSE_MODES = ("strict", "fence_tolerant", "lenient")


@dataclass
class ParsedOutput:
    ok: bool
    label: bool | str | None = None
    explanation: str | None = None
    invalid_reason: str | None = None
    obj: dict | None = None
    fence_removed: bool = False  # True only in fence_tolerant mode when one outer fence was stripped
    score: float | None = None  # only for conditions that declare a score key (e.g. probability_misleading), validated to [0, 1]


def strip_one_outer_fence(text: str) -> str | None:
    """Return the inside of a single complete outer Markdown code fence, or None when the text is not exactly one fenced block
    (no fence, unterminated fence, prose outside the fence, or more than one fence / a nested fence)."""
    m = _ONE_FENCE_RE.match(text.strip())
    if not m or "```" in m.group(1):
        return None
    return m.group(1).strip()


def _first_balanced_object(text: str) -> str | None:
    start = text.find("{")
    while start != -1:
        depth, in_str, esc = 0, False, False
        for i in range(start, len(text)):
            ch = text[i]
            if in_str:
                if esc:
                    esc = False
                elif ch == "\\":
                    esc = True
                elif ch == '"':
                    in_str = False
            elif ch == '"':
                in_str = True
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    return text[start : i + 1]
        start = text.find("{", start + 1)
    return None


def parse_output(task: str, text: str | None, mode: str = "strict", score_key: str | None = None) -> ParsedOutput:
    """mode='strict': the whole response must be one JSON object (the paper's 'valid JSON').
    mode='fence_tolerant': strict, after removing exactly one complete outer Markdown fence (nothing else is repaired).
    mode='lenient': additionally accept a ```json fence or a single embedded JSON object (secondary analysis only)."""
    if mode not in PARSE_MODES:
        raise ValueError(f"unknown parse mode {mode!r}")
    if text is None or not text.strip():
        return ParsedOutput(False, invalid_reason="empty_response")
    candidate = text.strip()
    obj: Any
    fence_removed = False
    try:
        obj = json.loads(candidate)
    except json.JSONDecodeError:
        obj = None
        if mode == "fence_tolerant":
            inner = strip_one_outer_fence(candidate)
            if inner:
                try:
                    obj, fence_removed = json.loads(inner), True
                except json.JSONDecodeError:
                    obj = None
        if mode == "lenient":
            m = _FENCE_RE.match(candidate)
            inner = m.group(1) if m else _first_balanced_object(candidate)
            if inner:
                try:
                    obj = json.loads(inner)
                except json.JSONDecodeError:
                    obj = None
        if obj is None:
            return ParsedOutput(False, invalid_reason="not_json")
    if not isinstance(obj, dict):
        return ParsedOutput(False, invalid_reason="not_object")

    label_key = TASK_LABEL_KEY[task]
    expected = {label_key, "explanation"} | ({score_key} if score_key else set())
    missing = sorted(expected - obj.keys())
    if missing:
        return ParsedOutput(False, invalid_reason=f"missing_key:{','.join(missing)}", obj=obj)
    extra = sorted(obj.keys() - expected)
    if extra:
        return ParsedOutput(False, invalid_reason=f"extra_keys:{','.join(extra)}", obj=obj)

    label = obj[label_key]
    if task in ("task1", "task2"):
        if not isinstance(label, bool):
            return ParsedOutput(False, invalid_reason="wrong_type:label_not_bool", obj=obj)
    elif task == "task4":
        from ..task4.accounts import parse_t4_label
        if not isinstance(label, list) or not all(isinstance(x, str) for x in label):
            return ParsedOutput(False, invalid_reason="wrong_type:label_not_list_of_strings", obj=obj)
        try:
            label = parse_t4_label(label)  # sorted, de-duplicated; any unknown item makes the output invalid
        except ValueError:
            return ParsedOutput(False, invalid_reason="bad_label", obj=obj)
    else:
        if not isinstance(label, str):
            return ParsedOutput(False, invalid_reason="wrong_type:label_not_string", obj=obj)
        if label not in TASK3_LABELS:
            return ParsedOutput(False, invalid_reason="bad_label", obj=obj)
    expl = obj["explanation"]
    if not isinstance(expl, str):
        return ParsedOutput(False, invalid_reason="wrong_type:explanation_not_string", obj=obj)
    if not expl.strip():
        return ParsedOutput(False, invalid_reason="empty_explanation", obj=obj)
    score = None
    if score_key:
        v = obj[score_key]
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not 0.0 <= float(v) <= 1.0:
            return ParsedOutput(False, invalid_reason=f"bad_score:{score_key}", obj=obj)
        score = float(v)
    return ParsedOutput(True, label=label, explanation=expl, obj=obj, fence_removed=fence_removed, score=score)
