"""Statistics for comparing runs, standard library only. All functions are small and tested against hand-worked cases.

Why these and not others: with a few dozen examples and a handful of issuers, (1) examples from one issuer are not
independent, so intervals resample whole issuers (`cluster_bootstrap`); (2) two methods answer the SAME examples, so they are
compared per example (`mcnemar_exact`, an exact sign test on the examples where exactly one method is right), never by
pooling their accuracies; (3) repeats of one method on one example share that example, so repeats are averaged inside an
example before testing (`finaudit report` does this) and are never pooled as if they were new examples.
"""
from __future__ import annotations

import math
import random
import re
from collections import defaultdict
from typing import Any, Callable, Sequence


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def mcnemar_exact(a_correct: Sequence[bool], b_correct: Sequence[bool]) -> dict[str, Any]:
    """Exact two-sided McNemar test: b = A right and B wrong, c = A wrong and B right, p from Binomial(b + c, 1/2)."""
    b = sum(1 for x, y in zip(a_correct, b_correct) if x and not y)
    c = sum(1 for x, y in zip(a_correct, b_correct) if y and not x)
    n = b + c
    if n == 0:
        return {"a_only": b, "b_only": c, "p": 1.0}
    tail = sum(math.comb(n, i) for i in range(0, min(b, c) + 1)) / 2 ** n
    return {"a_only": b, "b_only": c, "p": min(1.0, 2 * tail)}


def holm(pvals: Sequence[float]) -> list[float]:
    """Holm-Bonferroni adjusted p-values, in the input order."""
    order = sorted(range(len(pvals)), key=lambda i: pvals[i])
    adj = [0.0] * len(pvals)
    run = 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (len(pvals) - rank) * pvals[i]))
        adj[i] = run
    return adj


def confusion(gold: Sequence[Any], pred: Sequence[Any]) -> dict[str, int]:
    """Binary confusion counts; a missing or invalid prediction (None) counts as wrong for both classes."""
    tp = sum(1 for g, p in zip(gold, pred) if g is True and p is True)
    fn = sum(1 for g, p in zip(gold, pred) if g is True and p is not True)
    tn = sum(1 for g, p in zip(gold, pred) if g is False and p is False)
    fp = sum(1 for g, p in zip(gold, pred) if g is False and p is not False)
    return {"tp": tp, "fn": fn, "tn": tn, "fp": fp}


def binary_metrics(gold: Sequence[Any], pred: Sequence[Any]) -> dict[str, Any]:
    c = confusion(gold, pred)
    P, N = c["tp"] + c["fn"], c["tn"] + c["fp"]
    tpr = c["tp"] / P if P else None
    tnr = c["tn"] / N if N else None
    den = math.sqrt((c["tp"] + c["fp"]) * (c["tp"] + c["fn"]) * (c["tn"] + c["fp"]) * (c["tn"] + c["fn"]))
    mcc = (c["tp"] * c["tn"] - c["fp"] * c["fn"]) / den if den else None
    bal = (tpr + tnr) / 2 if tpr is not None and tnr is not None else None
    return {**c, "tpr": tpr, "tnr": tnr, "balanced_accuracy": bal, "mcc": mcc}


def macro_recall(gold: Sequence[Any], pred: Sequence[Any]) -> float | None:
    """Balanced accuracy for any number of classes: mean over gold classes of the share predicted right."""
    by: dict[Any, list[bool]] = defaultdict(list)
    for g, p in zip(gold, pred):
        by[g].append(p == g)
    return sum(sum(v) / len(v) for v in by.values()) / len(by) if by else None


def brier(conf: Sequence[float], correct: Sequence[bool]) -> float | None:
    pairs = [(c, o) for c, o in zip(conf, correct) if isinstance(c, (int, float))]
    return sum((c - o) ** 2 for c, o in pairs) / len(pairs) if pairs else None


def ece(conf: Sequence[float], correct: Sequence[bool], bins: int = 10) -> float | None:
    """Expected calibration error: gap between stated confidence and accuracy, averaged over confidence bins."""
    pairs = [(min(max(float(c), 0.0), 1.0), o) for c, o in zip(conf, correct) if isinstance(c, (int, float))]
    if not pairs:
        return None
    tot = 0.0
    for b in range(bins):
        lo, hi = b / bins, (b + 1) / bins
        sel = [(c, o) for c, o in pairs if lo <= c < hi or (b == bins - 1 and c == 1.0)]
        if sel:
            tot += len(sel) / len(pairs) * abs(sum(c for c, _ in sel) / len(sel) - sum(o for _, o in sel) / len(sel))
    return tot


def issuer_of(rec: dict[str, Any]) -> str:
    """The company an example belongs to ("case_khc_aaer4248_x" -> "khc"), so its examples are resampled together."""
    m = re.match(r"(?:ex_)?case_([a-z0-9]+)_", str(rec.get("case_id") or rec.get("example_id") or ""))
    return m.group(1) if m else str(rec.get("case_id") or rec.get("example_id"))


def cluster_bootstrap(recs: list[dict[str, Any]], metric: Callable[[list[dict[str, Any]]], float | None], reps: int = 2000,
                      seed: int = 0, alpha: float = 0.05) -> tuple[float | None, float | None]:
    """Percentile interval for `metric` when whole issuers are resampled with replacement."""
    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in recs:
        groups[issuer_of(r)].append(r)
    keys = list(groups)
    rng = random.Random(seed)
    vals = []
    for _ in range(reps):
        sample = [r for k in (rng.choice(keys) for _ in keys) for r in groups[k]]
        v = metric(sample)
        if v is not None:
            vals.append(v)
    if not vals:
        return (None, None)
    vals.sort()
    return (vals[int(alpha / 2 * len(vals))], vals[min(len(vals) - 1, int((1 - alpha / 2) * len(vals)))])


def balanced_accuracy_of(recs: list[dict[str, Any]]) -> float | None:
    return macro_recall([r["gold"] for r in recs], [r["pred"] for r in recs])


def paired_difference_ci(a: list[dict[str, Any]], b: list[dict[str, Any]], reps: int = 2000, seed: int = 0) -> dict[str, Any]:
    """Balanced accuracy of A minus B on the examples both answered, with an issuer-clustered bootstrap interval."""
    bm = {r["example_id"]: r for r in b}
    pairs = [(r, bm[r["example_id"]]) for r in a if r["example_id"] in bm]
    if not pairs:
        return {"n": 0, "diff": None, "ci": (None, None)}
    groups: dict[str, list[tuple[dict, dict]]] = defaultdict(list)
    for x, y in pairs:
        groups[issuer_of(x)].append((x, y))

    def diff(ps: list[tuple[dict, dict]]) -> float | None:
        da = balanced_accuracy_of([x for x, _ in ps])
        db = balanced_accuracy_of([y for _, y in ps])
        return None if da is None or db is None else da - db
    keys = list(groups)
    rng = random.Random(seed)
    vals = sorted(v for v in (diff([p for k in (rng.choice(keys) for _ in keys) for p in groups[k]]) for _ in range(reps)) if v is not None)
    lo, hi = (vals[int(0.025 * len(vals))], vals[min(len(vals) - 1, int(0.975 * len(vals)))]) if vals else (None, None)
    return {"n": len(pairs), "diff": diff(pairs), "ci": (lo, hi)}


def sign_test(diffs: Sequence[float]) -> dict[str, Any]:
    """Exact two-sided sign test on paired differences (ties dropped). With 0/1 correctness this IS the exact McNemar test;
    with the mean correctness over repeated runs it compares two methods without treating repeats as new examples."""
    pos, neg = sum(1 for d in diffs if d > 0), sum(1 for d in diffs if d < 0)
    n = pos + neg
    if n == 0:
        return {"a_better": pos, "b_better": neg, "p": 1.0}
    return {"a_better": pos, "b_better": neg, "p": min(1.0, 2 * sum(math.comb(n, i) for i in range(0, min(pos, neg) + 1)) / 2 ** n)}
