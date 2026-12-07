"""Deterministic analysis of Task 1 financial inputs (no LLM).

Turns ``reported_financials`` / ``restated_financials`` (arbitrary nested JSON) into explicit, checkable
facts: per-item restatement deltas, year-over-year changes on both bases, whether the reported growth
survives restatement, units and period granularity. Used by the audit (to flag ambiguous examples) and
by the method (as a "computed facts" block, so the model never has to do arithmetic itself).
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any

UNIT_RE = re.compile(r"usd_(thousands|millions|billions)|in_(thousands|millions|billions)", re.I)
UNIT_MULT = {"thousands": 1e3, "millions": 1e6, "billions": 1e9}
_PERIOD_PATTERNS = [
    (re.compile(r"^(FY|fy)\d{4}$"), "annual"),
    (re.compile(r"(^|_)(fy|annual|year)(_|$)|^fy\d{2,4}", re.I), "annual"),
    (re.compile(r"(^|_)q[1-4](_|$)|^q[1-4]\s?\d{4}|three_months|quarter", re.I), "quarter"),
    (re.compile(r"six_months|h[12](_|$)|half", re.I), "six_months"),
    (re.compile(r"nine_months|9m", re.I), "nine_months"),
]
_YEAR_RE = re.compile(r"(19|20)\d{2}")


def granularity(token: str) -> str | None:
    for rx, g in _PERIOD_PATTERNS:
        if rx.search(token):
            return g
    return None


def is_period_token(token: str) -> bool:
    return granularity(token) is not None or bool(re.fullmatch(r"(FY|Q[1-4]\s?)?(19|20)\d{2}(Q[1-4])?", token, re.I))


def flatten(obj: Any, path: tuple[str, ...] = ()) -> dict[tuple[str, ...], float]:
    out: dict[tuple[str, ...], float] = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            out.update(flatten(v, path + (str(k),)))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            out.update(flatten(v, path + (str(i),)))
    elif isinstance(obj, (int, float)) and not isinstance(obj, bool):
        out[path] = float(obj)
    return out


def _context_strings(obj: Any) -> dict[str, str]:
    """Top-level string fields (e.g. ``"period": "FY2099"``) give context to numeric leaves."""
    return {str(k): v for k, v in obj.items() if isinstance(v, str)} if isinstance(obj, dict) else {}


def unit_of(path: tuple[str, ...]) -> tuple[str | None, float]:
    for p in path:
        m = UNIT_RE.search(p)
        if m:
            word = (m.group(1) or m.group(2)).lower()
            return f"USD {word}", UNIT_MULT[word]
    return None, 1.0


def describe(path: tuple[str, ...]) -> str:
    return " / ".join(path)


@dataclass
class Fact:
    fact_id: str
    kind: str  # restatement_delta | yoy_change | growth_survives | flag
    text: str
    values: dict[str, Any] = field(default_factory=dict)


@dataclass
class Task1Analysis:
    facts: list[Fact]
    flags: list[dict[str, str]]
    numeric_pool: list[float]  # every input number, delta and change, in the STATED units and in base units

    def facts_block(self) -> str:
        return "\n".join(f"[{f.fact_id}] {f.text}" for f in self.facts)


def _fmt(v: float) -> str:
    return f"{v:,.0f}" if abs(v - round(v)) < 1e-9 else f"{v:,.2f}"


def _pct(a: float, b: float) -> str:
    return f"{(b - a) / abs(a) * 100:+.1f}%" if a else "n/a"


def analyze_task1(inputs: dict[str, Any]) -> Task1Analysis:
    rep_raw, rest_raw = inputs.get("reported_financials", {}), inputs.get("restated_financials", {})
    rep, rest = flatten(rep_raw), flatten(rest_raw)
    ctx = {**_context_strings(rep_raw), **{f"restated.{k}": v for k, v in _context_strings(rest_raw).items()}}
    facts: list[Fact] = []
    flags: list[dict[str, str]] = []
    pool: list[float] = []
    n = 0

    def add(kind: str, text: str, **values: Any) -> None:
        nonlocal n
        n += 1
        facts.append(Fact(f"F{n}", kind, text, values))

    # units
    units = {unit_of(p)[0] for p in list(rep) + list(rest)}
    if None in units:
        flags.append({"code": "unit_not_stated", "severity": "warning",
                      "message": "some financial items do not state their unit (e.g. *_usd_thousands); amounts may be misread"})
    # period granularity mixing (e.g. a nine-month cash-flow item next to three-month income-statement items)
    grans = set()
    for p in list(rep) + list(rest):
        for tok in p:
            g = granularity(tok)
            if g:
                grans.add(g)
    for v in ctx.values():
        g = granularity(str(v).replace(" ", "_"))
        if g:
            grans.add(g)
    if len(grans) > 1:
        flags.append({"code": "mixed_period_granularity", "severity": "warning",
                      "message": f"financial items mix period lengths {sorted(grans)}; deltas across them are not comparable"})
    period_ctx = ctx.get("period")
    # per-item restatement deltas
    common = [p for p in rep if p in rest]
    for p in common:
        a, b = rep[p], rest[p]
        unit, mult = unit_of(p)
        pool += [a, b, b - a, a * mult, b * mult, (b - a) * mult]
        where = f" ({period_ctx})" if period_ctx and not any(is_period_token(t) for t in p) else ""
        add("restatement_delta",
            f"{describe(p)}{where}: reported {_fmt(a)} -> restated {_fmt(b)}; restatement change {_fmt(b - a)} ({_pct(a, b)})"
            + (f" [{unit}]" if unit else " [unit not stated]"),
            path=list(p), reported=a, restated=b, delta=b - a, unit=unit)
    only_rep = [p for p in rep if p not in rest]
    only_rest = [p for p in rest if p not in rep]
    for p in only_rep + only_rest:
        side = "reported" if p in rep else "restated"
        v = rep.get(p, rest.get(p))
        pool += [v, v * unit_of(p)[1]]
        add("unmatched_item", f"{describe(p)} appears only in the {side} figures: {_fmt(v)}", path=list(p), side=side, value=v)
    if only_rep or only_rest:
        flags.append({"code": "unmatched_items", "severity": "warning",
                      "message": f"{len(only_rep) + len(only_rest)} item(s) appear on one side only; reported vs restated are not item-aligned"})
    # year-over-year changes: same path except a period token in the last position
    groups: dict[tuple[str, ...], list[tuple[str, tuple[str, ...]]]] = {}
    for p in common:
        if p and is_period_token(p[-1]):
            groups.setdefault(p[:-1], []).append((p[-1], p))
    for metric, items in groups.items():
        if len(items) < 2:
            continue
        items.sort(key=lambda t: (_YEAR_RE.search(t[0]).group(0) if _YEAR_RE.search(t[0]) else t[0], t[0]))
        (p0_tok, p0), (p1_tok, p1) = items[-2], items[-1]
        unit, mult = unit_of(p0)
        rc, sc = rep[p1] - rep[p0], rest[p1] - rest[p0]
        pool += [rc, sc, rc * mult, sc * mult, sc - rc, (sc - rc) * mult]
        add("yoy_change", f"{describe(metric)} {p0_tok}->{p1_tok}: reported change {_fmt(rc)} ({_pct(rep[p0], rep[p1])}); "
                          f"restated change {_fmt(sc)} ({_pct(rest[p0], rest[p1])})" + (f" [{unit}]" if unit else ""),
            metric=list(metric), reported_change=rc, restated_change=sc)
        survives = (rc > 0 and sc > 0) or (rc < 0 and sc < 0)
        add("growth_survives", f"{describe(metric)}: the direction of the {p0_tok}->{p1_tok} change "
            + ("SURVIVES restatement" if survives else "does NOT survive restatement")
            + (f"; the restated change is {'larger' if abs(sc) > abs(rc) else 'smaller'} than reported" if survives else ""),
            survives=survives, reported_change=rc, restated_change=sc)
        if survives:
            flags.append({"code": "growth_survives_restatement", "severity": "warning",
                          "message": f"{describe(metric)}: the reported {p0_tok}->{p1_tok} direction survives restatement "
                                     f"(reported {_fmt(rc)}, restated {_fmt(sc)}). A 'misleading' label must rest on the stated "
                                     "drivers, not on the direction of change (guideline T1-R2)."})
    if not common:
        flags.append({"code": "no_aligned_items", "severity": "error",
                      "message": "no financial item appears in both the reported and restated figures"})
    for f in [*rep.values(), *rest.values()]:
        pool.append(f)
    return Task1Analysis(facts=facts, flags=flags, numeric_pool=pool)
