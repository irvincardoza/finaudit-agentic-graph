"""Decision-threshold selection for binary scores, with an honest small-data estimate (offline, no model calls).

A score threshold fitted on the same items it is scored on overstates performance. Two guards are provided:
* ``fit_on_dev_apply_to_test``: fit on a development split only, apply unchanged to a separate split;
* ``leave_group_out``: for each group (issuer) fit on all OTHER groups and predict the held-out group, so matched passages from the
  same company never sit on both sides of the split.

Criterion: balanced accuracy (mean of TPR and TNR), which is not moved by class imbalance. Ties are resolved toward the candidate
closest to 0.5, then the lower value, so the result is deterministic. All numbers are provisional when labels are unreviewed.
"""
from __future__ import annotations

from typing import Any, Sequence

from .metrics import roc_auc


def balanced_accuracy(y_true: Sequence[bool], y_pred: Sequence[bool]) -> float | None:
    p = [(t, q) for t, q in zip(y_true, y_pred) if t]
    n = [(t, q) for t, q in zip(y_true, y_pred) if not t]
    if not p or not n:
        return None
    return (sum(1 for _, q in p if q) / len(p) + sum(1 for _, q in n if not q) / len(n)) / 2


def _candidates(scores: Sequence[float]) -> list[float]:
    u = sorted(set(scores))
    mids = [(a + b) / 2 for a, b in zip(u, u[1:])]
    return [u[0] - 1e-9] + mids + [u[-1] + 1e-9]  # predict-all-positive ... predict-all-negative


def fit_threshold(y_true: Sequence[bool], scores: Sequence[float]) -> float | None:
    """Threshold t maximising balanced accuracy of (score >= t) on the given items; None if a class is absent."""
    if len(y_true) != len(scores) or not y_true or all(y_true) or not any(y_true):
        return None
    best: tuple[float, float, float] | None = None
    for t in _candidates(scores):
        ba = balanced_accuracy(y_true, [s >= t for s in scores])
        key = (ba, -abs(t - 0.5), -t)
        if best is None or key > best[:3]:
            best = (ba, -abs(t - 0.5), -t, t)  # type: ignore[assignment]
    return best[3] if best else None  # type: ignore[index]


def _summ(y_true: list[bool], y_pred: list[bool], scores: list[float]) -> dict[str, Any]:
    tp = sum(1 for t, q in zip(y_true, y_pred) if t and q)
    tn = sum(1 for t, q in zip(y_true, y_pred) if not t and not q)
    np_, nn = sum(y_true), len(y_true) - sum(y_true)
    return {"n": len(y_true), "n_pos": np_, "n_neg": nn, "tpr": tp / np_ if np_ else None, "tnr": tn / nn if nn else None,
            "balanced_accuracy": balanced_accuracy(y_true, y_pred), "roc_auc": roc_auc(y_true, scores)}


def fit_on_dev_apply_to_test(dev: tuple[list[bool], list[float]], test: tuple[list[bool], list[float]]) -> dict[str, Any]:
    t = fit_threshold(*dev)
    if t is None:
        return {"threshold": None, "reason": "development split lacks one class"}
    y, s = test
    return {"threshold": t, "fixed_0.5": _summ(y, [x >= 0.5 for x in s], s), "dev_fitted": _summ(y, [x >= t for x in s], s)}


def leave_group_out(y_true: Sequence[bool], scores: Sequence[float], groups: Sequence[str]) -> dict[str, Any]:
    """Each group's items are predicted with a threshold fitted on all other groups. Folds whose training part lacks a class use 0.5
    and are listed in ``folds_fallback_to_0.5`` (never silently)."""
    y, s, g = list(y_true), list(scores), list(groups)
    preds: list[bool | None] = [None] * len(y)
    folds: dict[str, float | None] = {}
    for grp in sorted(set(g)):
        tr = [i for i in range(len(y)) if g[i] != grp]
        t = fit_threshold([y[i] for i in tr], [s[i] for i in tr])
        folds[grp] = t
        for i in range(len(y)):
            if g[i] == grp:
                preds[i] = s[i] >= (0.5 if t is None else t)
    fb = [k for k, v in folds.items() if v is None]
    out = _summ(y, [bool(p) for p in preds], s)
    out.update({"n_groups": len(folds), "thresholds_by_held_out_group": folds, "folds_fallback_to_0.5": fb,
                "fixed_0.5": _summ(y, [x >= 0.5 for x in s], s)})
    return out
