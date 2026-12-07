"""Task 4 metrics and shortcut baselines (pre-registered in docs/recon/benchmark/PROTOCOL.md, task change 8).

Primary: per-example direction-aware set F1, averaged over examples (an invalid output scores 0; two empty sets score
1). Also direction-agnostic F1 (accounts only), exact match, and per-account recall. Shortcut baselines: accounts
named in the text with the earnings-inflating direction ('keyword'), and the training-free majority set.
"""
from __future__ import annotations

import re
from collections import Counter
from typing import Any, Sequence

from .accounts import T4_ACCOUNTS

# earnings-inflating direction per account (assets/revenue up, expenses/liabilities down)
INFLATING = {a: ("understated" if a in {"COST_OF_REVENUE", "CREDIT_LOSS_PROVISION", "OPERATING_EXPENSES",
                                       "DEPRECIATION_AMORTIZATION", "IMPAIRMENT_WRITEDOWN", "INCOME_TAX_EXPENSE",
                                       "DEFERRED_REVENUE", "ACCRUED_LIABILITIES_RESERVES", "DEBT_AND_OTHER_LIABILITIES"}
                 else "overstated") for a in T4_ACCOUNTS}
_KEYWORD = {a: re.compile(v[1], re.I) for a, v in T4_ACCOUNTS.items()}


def set_f1(gold: Sequence[str], pred: Sequence[str] | None, directed: bool = True) -> float:
    if pred is None:
        return 0.0
    g = set(gold) if directed else {x.split(":")[0] for x in gold}
    p = set(pred) if directed else {x.split(":")[0] for x in pred}
    if not g and not p:
        return 1.0
    if not g or not p:
        return 0.0
    tp = len(g & p)
    return 2 * tp / (len(g) + len(p))


def keyword_baseline(text: str) -> list[str]:
    return sorted(f"{a}:{INFLATING[a]}" for a, rx in _KEYWORD.items() if rx.search(text or ""))


def majority_set(golds: Sequence[Sequence[str]]) -> list[str]:
    """The single most frequent full gold set (ties -> lexicographically smallest)."""
    c = Counter(tuple(sorted(g)) for g in golds)
    if not c:
        return []
    top = max(c.values())
    return list(min(k for k, v in c.items() if v == top))


def task4_block(rows: list[dict[str, Any]]) -> dict[str, Any]:
    gold = [r["gold_label"] or [] for r in rows]
    pred = [r["pred_label"] if r.get("valid") else None for r in rows]
    n = len(rows) or 1
    f1d = [set_f1(g, p, True) for g, p in zip(gold, pred)]
    f1a = [set_f1(g, p, False) for g, p in zip(gold, pred)]
    exact = [int(p is not None and set(p) == set(g)) for g, p in zip(gold, pred)]
    acc_rec: dict[str, list[int]] = {}
    for g, p in zip(gold, pred):
        for item in g:
            acc_rec.setdefault(item.split(":")[0], []).append(int(p is not None and item.split(":")[0] in {x.split(":")[0] for x in p}))
    maj = majority_set(gold)
    return {"n": len(rows), "n_invalid": sum(1 for p in pred if p is None),
            "f1_directed_mean": sum(f1d) / n, "f1_accounts_mean": sum(f1a) / n, "exact_match": sum(exact) / n,
            "per_example_f1_directed": f1d,
            "per_account_recall": {a: sum(v) / len(v) for a, v in sorted(acc_rec.items())},
            "empty_gold_share": sum(1 for g in gold if not g) / n,
            "baselines": {"majority_set": {"set": maj, "f1_directed_mean": sum(set_f1(g, maj) for g in gold) / n},
                          "note": "the keyword baseline needs the input text; see scripts/recon/analysis/summarize_ag2.py"}}
