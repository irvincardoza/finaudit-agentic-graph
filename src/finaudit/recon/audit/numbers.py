"""Number handling shared by the audit checks and the method's fact builder.

* ``parse_table_row``: SEC tables are flattened by the extractor into pipe-separated rows such as
  ``Net revenues | $ | 476,750 | $ | (39,492 | ) | $ | 9,435 | $ | 426,294``. Parenthesised values are
  negative; a dash is an explicit empty cell (``None``).
* ``extract_amounts``: monetary/plain amounts mentioned in free text ("$48.6 million", "$426.3M",
  "-$50.5M", "$0.15 per diluted share", "5.4%"), normalised to a base unit.
* ``supported``: is an amount from an explanation backed (within rounding) by any value in a pool?
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Iterable, Sequence

_DASHES = {"—", "–", "-", "— ", "−"}
SCALE = {"thousand": 1e3, "thousands": 1e3, "k": 1e3, "million": 1e6, "millions": 1e6, "m": 1e6, "mm": 1e6, "mn": 1e6,
         "billion": 1e9, "billions": 1e9, "bn": 1e9, "b": 1e9}


@dataclass
class Row:
    label: str
    values: list[float | None]  # one entry per numeric/dash cell, in order


def _cell_number(cell: str) -> float | None | str:
    """Return a float, None for an explicit dash cell, or '' when the cell is not numeric."""
    c = cell.strip()
    if not c or c in ("$", ")", "%", "(", "$ ("):
        return ""
    if c in _DASHES:
        return None
    neg = c.startswith("(") or c.startswith("−") or (c.startswith("-") and len(c) > 1)
    c = c.strip("()$−- ").replace(",", "")
    if c.endswith("%"):
        c = c[:-1]
    try:
        v = float(c)
    except ValueError:
        return ""
    return -v if neg else v


def parse_table_row(row: str) -> Row:
    cells = [c for c in row.split("|")]
    label_parts: list[str] = []
    values: list[float | None] = []
    for c in cells:
        v = _cell_number(c)
        if v == "":
            if not values and c.strip() not in ("$", ")", "("):
                label_parts.append(c.strip())
            continue
        values.append(v)  # type: ignore[arg-type]
    return Row(label=" ".join(p for p in label_parts if p).strip(), values=values)


def looks_like_table_row(text: str) -> bool:
    return text.count("|") >= 2 and any(ch.isdigit() for ch in text)


_AMOUNT_RE = re.compile(
    r"(?<![A-Za-z0-9.,])(?P<neg>[-−]|\()?\s*(?P<cur>\$|USD\s?)?\s*(?P<num>\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)\s*"
    r"(?P<scale>thousands?|millions?|billions?|bn|mm|mn|[MBK])?(?P<pct>\s?%|\s?percent)?(?![A-Za-z0-9])",
    re.IGNORECASE,
)


@dataclass
class Amount:
    raw: str
    value: float  # in base units (dollars, shares, plain number); percentages stay as the percentage number
    is_percent: bool
    has_scale_word: bool
    has_currency: bool
    multiplier: float = 1.0  # scale word multiplier ("million" -> 1e6)


def extract_amounts(text: str) -> list[Amount]:
    out: list[Amount] = []
    for m in _AMOUNT_RE.finditer(text or ""):
        num = m.group("num")
        # skip years and ordinals that are clearly not amounts (e.g. 2016, 40th is excluded by the lookahead)
        if not m.group("cur") and not m.group("scale") and not m.group("pct") and re.fullmatch(r"(19|20)\d\d", num):
            continue
        v = float(num.replace(",", ""))
        sc = (m.group("scale") or "").lower()
        mult = SCALE.get(sc, 1.0)
        val = v * mult
        if m.group("neg") and m.group("neg") != "(":
            val = -val
        out.append(Amount(raw=m.group(0).strip(), value=val, is_percent=bool(m.group("pct")), has_scale_word=bool(sc),
                          has_currency=bool(m.group("cur")), multiplier=mult))
    return out


def _decimals(raw: str) -> int:
    m = re.search(r"\d+\.(\d+)", raw)
    return len(m.group(1)) if m else 0


def supported(a: Amount, pool: Iterable[float], unit_multipliers: Sequence[float] = (1.0,), rel_tol: float = 0.006) -> bool:
    """True if ``a`` matches some pool value (optionally rescaled, sign-insensitive) within rounding.

    Rounding tolerance follows the decimals shown: "$50.5 million" may stand for 50,456 thousand.
    """
    target = abs(a.value)
    if target == 0:
        return True
    half_step = 0.5 * (10 ** -_decimals(a.raw)) * a.multiplier
    for v in pool:
        for m in unit_multipliers:
            x = abs(v * m)
            if x == 0:
                continue
            if abs(x - target) <= max(half_step * 1.0001, rel_tol * target):
                return True
    return False
