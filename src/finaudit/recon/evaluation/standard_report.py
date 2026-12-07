"""One standard evaluation table for binary tasks (Task 1, Task 2) from STORED runs (offline, no model calls).

Per run and parse mode it reports: n, valid-output rate, the two constant-answer baselines, accuracy (invalid = wrong), balanced accuracy,
MCC, TPR/TNR, ROC-AUC when scores exist, Wilson 95% intervals for proportions and a bootstrap 95% interval for balanced accuracy.
Strict and fence-tolerant parsing are both shown (never one silently). Optional strata (task, issuer, or an example_id->stratum CSV)
repeat the table per stratum so a shortcut cannot hide inside the pooled number. Labels from unreviewed data stay provisional.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path
from typing import Any, Sequence

from ..evaluation.metrics import bootstrap_ci, roc_auc
from ..evaluation.reanalysis import reparse_rows
from ..experiments.evaluate_run import POSITIVE_LABEL

BANNER = "PROVISIONAL: labels are UNREVIEWED unless a run says otherwise; small n; no ranking or significance claim"


def wilson(k: int, n: int, z: float = 1.96) -> list[float] | None:
    if n == 0:
        return None
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [max(0.0, c - h), min(1.0, c + h)]


def _bal(y: Sequence[bool], q: Sequence[bool]) -> float | None:
    P = [i for i, t in enumerate(y) if t]
    N = [i for i, t in enumerate(y) if not t]
    if not P or not N:
        return None
    return (sum(q[i] for i in P) / len(P) + sum(not q[i] for i in N) / len(N)) / 2


def mcc_binary(tp: int, tn: int, fp: int, fn: int) -> float | None:
    den = math.sqrt((tp + fp) * (tp + fn) * (tn + fp) * (tn + fn))
    return None if den == 0 else (tp * tn - fp * fn) / den


def cluster_bootstrap_ci(groups: Sequence[str], stat, n_boot: int = 2000, seed: int = 13) -> list[float] | None:
    """95% percentile interval resampling whole GROUPS (issuers) with replacement: items from one company are not independent."""
    import random
    members: dict[str, list[int]] = {}
    for i, g in enumerate(groups):
        members.setdefault(g, []).append(i)
    keys = sorted(members)
    if len(keys) < 2:
        return None
    rng = random.Random(seed)
    vals = []
    for _ in range(n_boot):
        idx = [i for k in (keys[rng.randrange(len(keys))] for _ in keys) for i in members[k]]
        v = stat(idx)
        if v is not None:
            vals.append(v)
    if not vals:
        return None
    vals.sort()
    return [vals[int(0.025 * (len(vals) - 1))], vals[int(0.975 * (len(vals) - 1))]]


def binary_table(rows: list[dict[str, Any]], pos_label: bool, group_of: dict[str, str] | None = None) -> dict[str, Any]:
    """rows: stored prediction rows (gold_label, valid, pred_label, optional confidence_positive). Invalid output counts as wrong."""
    y = [r["gold_label"] == pos_label for r in rows]
    # a valid prediction of the positive label is True; an invalid output is neither class, so it is wrong for both
    q = [bool(r["valid"] and r["pred_label"] == pos_label) for r in rows]
    qn = [bool(r["valid"] and r["pred_label"] != pos_label) for r in rows]
    n = len(rows)
    tp = sum(1 for a, b in zip(y, q) if a and b)
    fn = sum(1 for a in y if a) - tp
    tn = sum(1 for a, b in zip(y, qn) if not a and b)
    fp = sum(1 for a, b in zip(y, q) if not a and b)
    npos, nneg = sum(y), n - sum(y)
    correct = tp + tn
    scored = [(a, float(r["confidence_positive"])) for a, r in zip(y, rows) if r.get("confidence_positive") is not None]
    ba = ((tp / npos if npos else None), (tn / nneg if nneg else None))
    bal = None if None in ba else (ba[0] + ba[1]) / 2
    def stat(idx: list[int]) -> float | None:
        return _bal_idx(y, q, qn, idx)

    return {"n": n, "n_pos": npos, "n_neg": nneg, "n_valid": sum(1 for r in rows if r["valid"]),
            "always_positive_accuracy": npos / n if n else None, "always_negative_accuracy": nneg / n if n else None,
            "accuracy": correct / n if n else None, "accuracy_wilson95": wilson(correct, n),
            "tpr": ba[0], "tpr_wilson95": wilson(tp, npos), "tnr": ba[1], "tnr_wilson95": wilson(tn, nneg),
            "balanced_accuracy": bal, "balanced_accuracy_boot95": (cluster_bootstrap_ci([group_of.get(r["example_id"], r["example_id"]) for r in rows], stat) if group_of
                                         else bootstrap_ci(n, stat)) if bal is not None else None,
            "bootstrap_unit": "issuer (cluster)" if group_of else "item (assumes independent items)",
            "mcc": mcc_binary(tp, tn, fp, fn), "roc_auc": roc_auc([a for a, _ in scored], [s for _, s in scored]) if scored else None,
            "n_scored": len(scored)}


def _bal_idx(y: list[bool], q: list[bool], qn: list[bool], idx: list[int]) -> float | None:
    P = [i for i in idx if y[i]]
    N = [i for i in idx if not y[i]]
    if not P or not N:
        return None
    return (sum(q[i] for i in P) / len(P) + sum(qn[i] for i in N) / len(N)) / 2


def load_strata(path: str | Path) -> dict[str, str]:
    with open(path, newline="") as fh:
        return {r["example_id"]: r["stratum"] for r in csv.DictReader(fh)}


def build_report(runs: dict[str, str | Path], task: str, modes: Sequence[str] = ("strict", "fence_tolerant"),
                 strata: dict[str, str] | None = None, group_of: dict[str, str] | None = None) -> dict[str, Any]:
    pos = POSITIVE_LABEL[task]
    out: dict[str, Any] = {"banner": BANNER, "task": task, "positive_class": "attribution_correct=false" if task == "task1" else "is_misleading=true", "runs": {}}
    for label, d in runs.items():
        d = Path(d)
        per_mode: dict[str, Any] = {}
        for mode in modes:
            rows = [r for r in reparse_rows(d, mode) if r["task"] == task]
            block: dict[str, Any] = {"pooled": binary_table(rows, pos, group_of)}
            if strata:
                groups: dict[str, list[dict[str, Any]]] = {}
                for r in rows:
                    groups.setdefault(strata.get(r["example_id"], "unassigned"), []).append(r)
                block["strata"] = {k: binary_table(v, pos, group_of) for k, v in sorted(groups.items())}
            per_mode[mode] = block
        out["runs"][label] = per_mode
    return out


def _f(x: Any) -> str:
    return "n/a" if x is None else f"{x:.2f}"


def _ci(x: Any) -> str:
    return "" if not x else f" [{x[0]:.2f}, {x[1]:.2f}]"


def render_markdown(rep: dict[str, Any]) -> str:
    unit = next(iter(next(iter(rep["runs"].values())).values()))["pooled"]["bootstrap_unit"] if rep["runs"] else "items"
    L = [f"# Standard evaluation report: {rep['task']}", "", f"**{rep['banner']}**", "",
         f"Positive class: `{rep['positive_class']}`. Invalid output counts as wrong. Intervals: Wilson 95% (proportions, treats items as independent), bootstrap 95% for balanced accuracy resampling " + unit + ".", "",
         "| run | parse | n (pos/neg) | valid | always-pos / always-neg acc | accuracy | TPR | TNR | balanced acc | MCC | AUC (n scored) |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    def row(name: str, mode: str, t: dict[str, Any]) -> str:
        return (f"| {name} | {mode} | {t['n']} ({t['n_pos']}/{t['n_neg']}) | {t['n_valid']}/{t['n']} | {_f(t['always_positive_accuracy'])} / {_f(t['always_negative_accuracy'])} | "
                f"{_f(t['accuracy'])}{_ci(t['accuracy_wilson95'])} | {_f(t['tpr'])}{_ci(t['tpr_wilson95'])} | {_f(t['tnr'])}{_ci(t['tnr_wilson95'])} | "
                f"{_f(t['balanced_accuracy'])}{_ci(t['balanced_accuracy_boot95'])} | {_f(t['mcc'])} | {_f(t['roc_auc'])} ({t['n_scored']}) |")
    for name, modes in rep["runs"].items():
        for mode, blk in modes.items():
            L.append(row(name, mode, blk["pooled"]))
            for sk, t in (blk.get("strata") or {}).items():
                L.append(row(f"&nbsp;&nbsp;{name} / {sk}", mode, t))
    L += ["", "Read with care: at these sample sizes the intervals are wide; a balanced accuracy near 0.5 means the answers carry no usable signal for this class pair, "
          "and a high accuracy next to a high always-positive baseline shows nothing."]
    return "\n".join(L) + "\n"
