"""Example-clustered paired tests (the pre-registered primary statistics; no pooled McNemar).

Inputs are correctness matrices of shape (models, examples) on the SAME examples for two conditions A and B.
Each example i gets the class weight w_i = 1 / (K * n_class(i)), so that sum_i w_i * mean_m(B - A)_{m,i} is exactly
the difference in balanced accuracy (K = 2) or macro-recall (K = #classes present), averaged over models.

- p-value: paired sign-flip permutation over examples of the weighted per-example differences (two-sided).
- CI: class-stratified bootstrap over examples (95% percentile).
"""
from __future__ import annotations

from collections import Counter
from typing import Any, Sequence

import numpy as np


def class_weights(gold: Sequence[Any]) -> np.ndarray:
    c = Counter(map(_key, gold))
    k = len(c)
    return np.array([1.0 / (k * c[_key(g)]) for g in gold])


def _key(g: Any) -> str:
    return repr(g)


def macro_recall(gold: Sequence[Any], corr: np.ndarray) -> float:
    """corr: (examples,) 0/1. Balanced accuracy for binary gold, macro-recall over present classes otherwise."""
    return float(np.sum(class_weights(gold) * corr))


def paired_test(gold: Sequence[Any] | None, A: np.ndarray, B: np.ndarray, n_perm: int = 20000, n_boot: int = 10000,
                seed: int = 13) -> dict[str, Any]:
    """B - A on the class-weighted metric, averaged over models. A, B: (models, examples) arrays of 0/1.
    gold=None: per-example scores in [0, 1] (e.g. Task 4 set F1) with uniform weights 1/n (plain mean difference)."""
    if gold is None:
        gold = ["_"] * np.atleast_2d(A).shape[1]  # one stratum -> class_weights gives 1/n
    A, B = np.atleast_2d(np.asarray(A, float)), np.atleast_2d(np.asarray(B, float))
    if A.shape != B.shape or A.shape[1] != len(gold):
        raise ValueError(f"shape mismatch: A{A.shape} B{B.shape} gold {len(gold)}")
    rng = np.random.default_rng(seed)
    w = class_weights(gold)
    d = w * (B - A).mean(axis=0)                     # per-example weighted difference
    point = float(d.sum())
    if not np.any(d):
        p = 1.0
    else:
        flips = rng.choice([-1.0, 1.0], size=(n_perm, d.size))
        null = np.abs(flips @ d)
        p = float((np.sum(null >= abs(point) - 1e-12) + 1) / (n_perm + 1))
    keys = [_key(g) for g in gold]
    strata = {k: np.array([i for i, x in enumerate(keys) if x == k]) for k in sorted(set(keys))}
    diffs = np.empty(n_boot)
    for b in range(n_boot):
        idx = np.concatenate([rng.choice(ix, ix.size) for ix in strata.values()])
        g = [gold[i] for i in idx]
        wb = class_weights(g)
        diffs[b] = float(np.sum(wb * (B[:, idx] - A[:, idx]).mean(axis=0)))
    lo, hi = np.percentile(diffs, [2.5, 97.5])
    per_model = [macro_recall(gold, B[m]) - macro_recall(gold, A[m]) for m in range(A.shape[0])]
    # minimum detectable effect, 80% power, two-sided alpha = 0.05: under the sign-flip null the statistic sum(eps_i d_i)
    # has variance sum(d_i^2), so MDE ~ (z_0.975 + z_0.80) * sqrt(sum d_i^2) = 2.80 * sqrt(sum d_i^2)
    mde = float(2.8016 * np.sqrt(np.sum(d ** 2)))
    return {"diff": point, "ci95": [float(lo), float(hi)], "p_sign_flip": p, "n_examples": len(gold), "n_models": A.shape[0],
            "models_positive": int(sum(x > 0 for x in per_model)), "models_negative": int(sum(x < 0 for x in per_model)),
            "per_model_diff": per_model, "mde80": mde}


def holm(pvals: dict[str, float], alpha: float = 0.05) -> dict[str, dict[str, Any]]:
    """Holm-Bonferroni over named p-values."""
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    m = len(items)
    out, still = {}, True
    for i, (k, p) in enumerate(items):
        thr = alpha / (m - i)
        still = still and p <= thr
        out[k] = {"p": p, "threshold": thr, "reject": still}
    return out
