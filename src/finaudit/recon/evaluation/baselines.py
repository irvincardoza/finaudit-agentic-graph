"""Diagnostic (non-model) baselines. They quantify what a trivial predictor scores on the
SAME frozen examples; they are not competing methods."""
from __future__ import annotations

from collections import Counter
from typing import Any, Sequence

from ..models.prompts import DECLARED_LABELS
from .metrics import classification_report


def constant_label_baselines(task: str, gold: Sequence[Any], **kw: Any) -> dict[str, Any]:
    """Tasks 1 and 2: always-True and always-False predictors."""
    if task not in ("task1", "task2"):
        raise ValueError("constant-label baselines are defined for tasks 1 and 2")
    out = {}
    for const in (True, False):
        out[f"constant_{str(const).lower()}"] = classification_report(
            gold, [const] * len(gold), DECLARED_LABELS[task], **kw
        )
    return out


def majority_class_baseline(
    task: str, gold: Sequence[Any], train_gold: Sequence[Any] | None = None, **kw: Any
) -> dict[str, Any]:
    """Task 3: predict the most frequent label. If ``train_gold`` is given the majority comes
    from it (legitimate baseline); otherwise from the evaluation gold itself and the result is
    flagged ``oracle_on_eval_set`` (an upper bound for any constant predictor, not a fair baseline).
    Ties are broken by declared-label order."""
    declared = list(DECLARED_LABELS[task])
    source = list(train_gold) if train_gold is not None else list(gold)
    if not source:
        raise ValueError("cannot compute a majority class from an empty label list")
    counts = Counter(source)
    best = max(declared, key=lambda l: (counts.get(l, 0), -declared.index(l)))
    rep = classification_report(gold, [best] * len(gold), declared, **kw)
    rep["majority_label"] = best
    rep["oracle_on_eval_set"] = train_gold is None
    return rep
