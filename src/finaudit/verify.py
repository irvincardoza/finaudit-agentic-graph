"""The code check on numbers: a model's sentence may only use numbers it can trace to the cited filing text.

`unsupported_number(claim, source_numbers)` returns the first number in `claim` that cannot be traced, or None.

What counts as traced (a number is checked when it has 3+ digits, a decimal point, or a % sign):
  1. the same number appears as a whole token in the source ("476,750" matches 476750 but not 4760), or
  2. it equals a source number rescaled by 1,000 or 1,000,000 ("$476.8 million" for a row of 476,750 in thousands),
     within the rounding of the digits written, or
  3. it is the sum, difference, ratio or percentage change of two source numbers (derived arithmetic), within rounding.

What is NOT checked, so "verified" never means more than this: the sign ((476,750) cited as +476,750), which of two
columns a number came from, whether the unit word (million / billion) is right beyond the 1,000x rescaling above, and
any number with fewer than 3 digits and no decimal point or % sign (counts, "2 segments").
Node IDs ("P204", "T8.R14") are not numbers and are removed first.
"""
from __future__ import annotations

import re

NODE_ID = re.compile(r"\b(?:P\d+|T\d+(?:\.R\d+)?|SEC\d+|F\d+|N\d+|C\d+|[AE]:[A-Z&_]+)\b")
_TOKEN = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?%?")
SCALES = (1.0, 1e3, 1e6, 1e-3, 1e-6)


def numbers(text: str) -> list[tuple[str, float, int]]:
    """(token as written, value, decimals written) for each number in text."""
    out = []
    for m in _TOKEN.finditer(NODE_ID.sub(" ", text)):
        raw = m.group(0).rstrip("%")
        digits = raw.replace(",", "")
        try:
            out.append((m.group(0), float(digits), len(digits.split(".")[1]) if "." in digits else 0))
        except ValueError:
            continue
    return out


def _checked(tok: str, decimals: int) -> bool:
    digits = re.sub(r"\D", "", tok)
    return len(digits) >= 3 or decimals > 0 or tok.endswith("%")


def _close(x: float, y: float, decimals: int) -> bool:
    """x (written with `decimals` decimals) equals y once y is rounded the same way."""
    return abs(x - y) <= 0.5 * 10 ** -decimals + 1e-9


def unsupported_number(claim: str, source_numbers: list[float]) -> str | None:
    src = sorted({abs(v) for v in source_numbers})
    exact = {v for v in src}
    for tok, val, dec in numbers(claim):
        if not _checked(tok, dec):
            continue
        v = abs(val)
        if v in exact:
            continue
        if any(_close(v, s * k, dec) for s in src for k in SCALES):
            continue
        if _derived(v, dec, src):
            continue
        return tok
    return None


def _derived(v: float, dec: int, src: list[float]) -> bool:
    # years (2015, 2016) are labels, not amounts: 2016 - 2015 = 1 must not license "$1,000,000"
    pool = [x for x in src if not (x == int(x) and 1990 <= x <= 2039)][:60]  # a passage has a few dozen numbers; keeps the pairwise check cheap
    for a in pool:
        for b in pool:
            if a == b:
                continue
            cands = [a + b, abs(a - b)]
            if b:
                cands += [a / b, a / b * 100, abs(a - b) / b * 100]
            for c in cands:
                for k in (1.0, 1e3, 1e6, 1e-3, 1e-6):
                    if _close(v, c * k, dec):
                        return True
    return False


def source_numbers(texts: list[str], extra: list[float] | None = None) -> list[float]:
    return [val for t in texts for _, val, _ in numbers(t)] + list(extra or [])
