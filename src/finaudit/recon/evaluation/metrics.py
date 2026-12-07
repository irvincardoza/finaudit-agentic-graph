"""Classification metrics with EXPLICIT conventions (no hidden defaults).

Conventions (documented in docs/recon/benchmark/PROTOCOL.md):
* ``pred`` entries are a valid label or ``None`` (= invalid/unparseable model output).
* invalid_policy="count_as_wrong" (default): invalid outputs stay in every denominator, count as a
  miss for their gold class, and are never a false positive for any class.
  invalid_policy="exclude" drops them from classification metrics but the number dropped is
  always returned (``n_invalid``, ``invalid_rate``) and the result is flagged ``invalid_excluded``.
* precision/recall with a zero denominator are reported as 0.0 AND flagged ``*_defined=False``.
* macro-F1 is returned under all three class-universe settings so none is chosen silently.
"""
from __future__ import annotations

from typing import Any, Sequence

INVALID_COL = "__INVALID__"
UNIVERSES = ("declared", "gold_present", "gold_or_pred_present")


def label_key(label: Any) -> str:
    if isinstance(label, bool):
        return "true" if label else "false"
    return str(label)


def _prf(tp: int, fp: int, fn: int) -> dict[str, Any]:
    p_def = (tp + fp) > 0
    r_def = (tp + fn) > 0
    p = tp / (tp + fp) if p_def else 0.0
    r = tp / (tp + fn) if r_def else 0.0
    f1 = 2 * p * r / (p + r) if (p + r) > 0 else 0.0
    return {"precision": p, "recall": r, "f1": f1, "precision_defined": p_def, "recall_defined": r_def}


def classification_report(
    gold: Sequence[Any],
    pred: Sequence[Any | None],
    declared_labels: Sequence[Any],
    invalid_policy: str = "count_as_wrong",
    primary_universe: str = "declared",
    positive_label: Any | None = None,
) -> dict[str, Any]:
    if len(gold) != len(pred):
        raise ValueError("gold and pred must have equal length")
    if invalid_policy not in ("count_as_wrong", "exclude"):
        raise ValueError(f"unknown invalid_policy {invalid_policy!r}")
    if primary_universe not in UNIVERSES:
        raise ValueError(f"unknown class universe {primary_universe!r}")
    declared = list(declared_labels)
    for g in gold:
        if g not in declared:
            raise ValueError(f"gold label {g!r} not in declared label set {declared}")
    for p in pred:
        if p is not None and p not in declared:
            raise ValueError(f"predicted label {p!r} not in declared label set (should be None=invalid)")

    n_total = len(gold)
    n_invalid = sum(1 for p in pred if p is None)
    pairs = list(zip(gold, pred))
    if invalid_policy == "exclude":
        pairs = [(g, p) for g, p in pairs if p is not None]
    n = len(pairs)

    correct = sum(1 for g, p in pairs if p is not None and g == p)
    accuracy = correct / n if n else 0.0

    gold_set = {g for g, _ in pairs}
    pred_set = {p for _, p in pairs if p is not None}
    universes = {
        "declared": declared,
        "gold_present": [l for l in declared if l in gold_set],
        "gold_or_pred_present": [l for l in declared if l in gold_set or l in pred_set],
    }

    per_class: dict[str, dict[str, Any]] = {}
    for lab in declared:
        tp = sum(1 for g, p in pairs if g == lab and p == lab)
        fp = sum(1 for g, p in pairs if g != lab and p == lab)
        fn = sum(1 for g, p in pairs if g == lab and p != lab)  # includes invalid outputs
        per_class[label_key(lab)] = {
            "support": sum(1 for g, _ in pairs if g == lab),
            "predicted": sum(1 for _, p in pairs if p == lab),
            "tp": tp,
            "fp": fp,
            "fn": fn,
            **_prf(tp, fp, fn),
        }

    macro = {}
    for name, labs in universes.items():
        f1s = [per_class[label_key(l)]["f1"] for l in labs]
        macro[name] = sum(f1s) / len(f1s) if f1s else 0.0

    cols = [label_key(l) for l in declared] + [INVALID_COL]
    confusion = {label_key(g): {c: 0 for c in cols} for g in declared}
    for g, p in pairs:
        confusion[label_key(g)][INVALID_COL if p is None else label_key(p)] += 1

    out: dict[str, Any] = {
        "n_total": n_total,
        "n_evaluated": n,
        "n_invalid": n_invalid,
        "invalid_rate": n_invalid / n_total if n_total else 0.0,
        "invalid_policy": invalid_policy,
        "invalid_excluded": invalid_policy == "exclude" and n_invalid > 0,
        "accuracy": accuracy,
        "per_class": per_class,
        "class_universes": {k: [label_key(l) for l in v] for k, v in universes.items()},
        "macro_f1_by_universe": macro,
        "primary_universe": primary_universe,
        "macro_f1": macro[primary_universe],
        "gold_class_count": len(gold_set),
        "single_class_gold": len(gold_set) <= 1,
        "confusion_matrix": confusion,
    }
    out["detection"] = detection_metrics(gold, pred, declared, positive_label=positive_label) if invalid_policy == "count_as_wrong" else \
        detection_metrics([g for g, _ in pairs], [p for _, p in pairs], declared, positive_label=positive_label)
    if positive_label is not None:
        out["binary_diagnostic"] = {
            "positive_label": label_key(positive_label),
            "positive_class_f1": per_class[label_key(positive_label)]["f1"],
            "note": "binary F1 of the positive class only; differs from macro-F1 whenever the "
            "other class has no gold support (macro then includes a 0.0 class).",
        }
    return out


def mcc_multiclass(gold: Sequence[Any], pred: Sequence[Any | None]) -> float | None:
    """Matthews correlation (Gorodkin's K-class form). An invalid output (None) is its own predicted column, so it is always
    wrong and never credited to any class. Returns None when undefined (single-class gold or a single predicted column)."""
    s = len(gold)
    if s == 0:
        return None
    keys = [json_key(g) for g in gold]
    pk = [None if p is None else json_key(p) for p in pred]
    c = sum(1 for g, p in zip(keys, pk) if p is not None and g == p)
    t: dict[str, int] = {}
    for g in keys:
        t[g] = t.get(g, 0) + 1
    p_: dict[Any, int] = {}
    for p in pk:
        p_[p] = p_.get(p, 0) + 1
    cov = c * s - sum(p_.get(k, 0) * t[k] for k in t)
    den = (s * s - sum(v * v for v in p_.values())) * (s * s - sum(v * v for v in t.values()))
    return cov / den ** 0.5 if den > 0 else None


def json_key(x: Any) -> str:
    return label_key(x)


def detection_metrics(gold: Sequence[Any], pred: Sequence[Any | None], declared_labels: Sequence[Any],
                      positive_label: Any | None = None) -> dict[str, Any]:
    """Threshold-honest metrics that a constant answer cannot game.

    * balanced_accuracy: mean recall over classes PRESENT in gold (invalid = miss). A constant answer scores 1/K.
    * mcc: Matthews correlation (K-class); a constant answer scores 0 (or undefined), invalid is always wrong.
    * Binary tasks also get TPR/TNR and the predicted-positive rate, which exposes a shifted decision threshold
      (e.g. a method that 'improves' by answering positive more often)."""
    labs = [l for l in declared_labels if any(g == l for g in gold)]
    recalls = []
    for l in labs:
        sup = sum(1 for g in gold if g == l)
        recalls.append(sum(1 for g, p in zip(gold, pred) if g == l and p == l) / sup)
    out: dict[str, Any] = {"balanced_accuracy": (sum(recalls) / len(recalls)) if recalls else None,
                           "balanced_accuracy_classes": [label_key(l) for l in labs],
                           "mcc": mcc_multiclass(gold, pred), "mcc_defined": mcc_multiclass(gold, pred) is not None,
                           "invalid_convention": "invalid outputs are always wrong (a separate predicted column)"}
    if positive_label is not None:
        pos = [g == positive_label for g in gold]
        n_pos, n_neg = sum(pos), len(pos) - sum(pos)
        tp = sum(1 for g, p in zip(gold, pred) if g == positive_label and p == positive_label)
        tn = sum(1 for g, p in zip(gold, pred) if g != positive_label and p is not None and p != positive_label)
        out.update({"positive_label": label_key(positive_label), "n_pos": n_pos, "n_neg": n_neg,
                    "tpr": tp / n_pos if n_pos else None, "tnr": tn / n_neg if n_neg else None,
                    "predicted_positive_rate": sum(1 for p in pred if p == positive_label) / len(pred) if pred else None})
    return out


def bootstrap_ci(n: int, stat, n_boot: int = 2000, seed: int = 13) -> list[float] | None:
    """Percentile 95% CI of ``stat(indices)`` over example resamples. ``stat`` may return None (skipped)."""
    import random
    if n == 0:
        return None
    rng = random.Random(seed)
    vals = []
    for _ in range(n_boot):
        v = stat([rng.randrange(n) for _ in range(n)])
        if v is not None:
            vals.append(v)
    if not vals:
        return None
    vals.sort()
    return [vals[int(0.025 * (len(vals) - 1))], vals[int(0.975 * (len(vals) - 1))]]


def roc_auc(y_true: Sequence[bool], y_score: Sequence[float]) -> float | None:
    """Exact binary ROC-AUC (Mann-Whitney U with midranks for ties). Returns None if single-class."""
    if len(y_true) != len(y_score) or not y_true:
        return None
    n_pos = sum(1 for y in y_true if y)
    n_neg = len(y_true) - n_pos
    if n_pos == 0 or n_neg == 0:
        return None
    pairs = sorted(zip(y_score, y_true), key=lambda x: x[0])
    rank_sum_pos = 0.0
    i = 0
    n = len(pairs)
    while i < n:
        j = i + 1
        while j < n and pairs[j][0] == pairs[i][0]:
            j += 1
        avg_rank = 0.5 * (i + 1 + j)  # 1-based midrank
        for k in range(i, j):
            if pairs[k][1]:
                rank_sum_pos += avg_rank
        i = j
    return (rank_sum_pos - n_pos * (n_pos + 1) / 2.0) / (n_pos * n_neg)


def pr_auc(y_true: Sequence[bool], y_score: Sequence[float]) -> float | None:
    """Exact binary average precision (PR-AUC, tie-grouped). Returns None if single-class."""
    if len(y_true) != len(y_score) or not y_true:
        return None
    n_pos = sum(1 for y in y_true if y)
    n_neg = len(y_true) - n_pos
    if n_pos == 0 or n_neg == 0:
        return None
    pairs = sorted(zip(y_score, y_true), key=lambda x: -x[0])
    ap = 0.0
    tp = 0
    seen = 0
    i = 0
    n = len(pairs)
    while i < n:
        j = i + 1
        while j < n and pairs[j][0] == pairs[i][0]:
            j += 1
        group_pos = sum(1 for k in range(i, j) if pairs[k][1])
        seen += j - i
        if group_pos:
            tp += group_pos
            ap += (group_pos / n_pos) * (tp / seen)
        i = j
    return ap
