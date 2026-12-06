"""Read finished runs and report them with the statistics in stats.py:  `finaudit report runs/A runs/B ...`

A path is either one run (a folder holding records.jsonl) or a folder of repeats (run1/, run2/, ... each with records.jsonl).
For every method: accuracy with a Wilson interval, balanced accuracy with an issuer-clustered bootstrap interval, TPR, TNR,
MCC (two-class tasks), the share of answers that parsed, mean latency and money, and Brier / ECE of the stated confidence.
Then each later method is compared with the first: examples where only one is right, an exact sign test (Holm-adjusted over
all comparisons), and the balanced-accuracy difference with its clustered interval. Repeats are averaged per example first.
"""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path
from typing import Any

from . import stats as S


def load_runs(path: str | Path) -> list[list[dict[str, Any]]]:
    p = Path(path)
    files = [p / "records.jsonl"] if (p / "records.jsonl").exists() else sorted(p.glob("run*/records.jsonl"))
    if not files:
        raise FileNotFoundError(f"{path}: no records.jsonl or run*/records.jsonl")
    return [[json.loads(l) for l in open(f) if l.strip()] for f in files]


def _mean_correct(runs: list[list[dict[str, Any]]]) -> dict[str, float]:
    by: dict[str, list[bool]] = defaultdict(list)
    for run in runs:
        for r in run:
            by[r["example_id"]].append(r["pred"] == r["gold"])
    return {k: sum(v) / len(v) for k, v in by.items()}


def describe(runs: list[list[dict[str, Any]]]) -> dict[str, Any]:
    """Metrics of the FIRST run plus the spread over repeats (never a pooled count of repeated answers)."""
    first = runs[0]
    gold, pred = [r["gold"] for r in first], [r["pred"] for r in first]
    ok = sum(g == p for g, p in zip(gold, pred))
    two_class = {g for g in gold} <= {True, False}
    m = S.binary_metrics(gold, pred) if two_class else {}
    cost = [sum(v["cost_usd"] for v in r["usage"].values()) for r in first]
    out = {"n": len(first), "correct": ok, "accuracy": ok / len(first) if first else None, "accuracy_ci95_wilson": S.wilson(ok, len(first)),
           "balanced_accuracy": S.macro_recall(gold, pred),
           "balanced_accuracy_ci95_issuer_bootstrap": S.cluster_bootstrap(first, S.balanced_accuracy_of),
           "tpr": m.get("tpr"), "tnr": m.get("tnr"), "mcc": m.get("mcc"),
           "parse_rate": sum(p is not None for p in pred) / len(pred) if pred else None,
           "mean_latency_s": sum(r.get("latency_s", 0) for r in first) / len(first) if first else None,
           "mean_cost_usd": sum(cost) / len(cost) if cost else None,
           "brier": S.brier([r.get("confidence") for r in first], [r["pred"] == r["gold"] for r in first]),
           "ece": S.ece([r.get("confidence") for r in first], [r["pred"] == r["gold"] for r in first]),
           "repeats": len(runs)}
    if len(runs) > 1:
        accs = [sum(r["pred"] == r["gold"] for r in run) / len(run) for run in runs if run]
        mu = sum(accs) / len(accs)
        out["accuracy_over_repeats"] = {"mean": mu, "sd": (sum((a - mu) ** 2 for a in accs) / (len(accs) - 1)) ** 0.5}
    return out


def compare(a: list[list[dict[str, Any]]], b: list[list[dict[str, Any]]]) -> dict[str, Any]:
    ca, cb = _mean_correct(a), _mean_correct(b)
    shared = sorted(set(ca) & set(cb))
    t = S.sign_test([ca[k] - cb[k] for k in shared])
    d = S.paired_difference_ci(a[0], b[0])
    return {"n_shared": len(shared), "first_better": t["a_better"], "second_better": t["b_better"], "p": t["p"],
            "balanced_accuracy_diff": d["diff"], "diff_ci95_issuer_bootstrap": d["ci"]}


def report(paths: list[str]) -> str:
    runs = {Path(p).name: load_runs(p) for p in paths}
    names = list(runs)
    L = ["| method | n | acc [95% Wilson] | bal.acc [95% issuer bootstrap] | TPR | TNR | MCC | parsed | latency s | $/example | Brier | ECE |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    f = lambda x, d=3: "-" if x is None else f"{x:.{d}f}"
    for n in names:
        d = describe(runs[n])
        L.append(f"| {n} | {d['n']} | {d['accuracy']:.3f} [{d['accuracy_ci95_wilson'][0]:.3f}, {d['accuracy_ci95_wilson'][1]:.3f}] | "
                 f"{f(d['balanced_accuracy'])} [{f(d['balanced_accuracy_ci95_issuer_bootstrap'][0])}, {f(d['balanced_accuracy_ci95_issuer_bootstrap'][1])}] | "
                 f"{f(d['tpr'])} | {f(d['tnr'])} | {f(d['mcc'])} | {d['parse_rate']:.2f} | {f(d['mean_latency_s'], 1)} | {f(d['mean_cost_usd'], 4)} | {f(d['brier'])} | {f(d['ece'])} |")
    if len(names) > 1:
        cmp = {n: compare(runs[names[0]], runs[n]) for n in names[1:]}
        adj = S.holm([c["p"] for c in cmp.values()])
        L += ["", f"Each method against `{names[0]}` (paired by example; repeats averaged inside an example):", "",
              "| method | shared n | only first right | only this right | exact sign-test p | Holm p | bal.acc difference [95% issuer bootstrap] |", "|---|---|---|---|---|---|---|"]
        for (n, c), pa in zip(cmp.items(), adj):
            L.append(f"| {n} | {c['n_shared']} | {c['first_better']} | {c['second_better']} | {c['p']:.4f} | {pa:.4f} | "
                     f"{f(c['balanced_accuracy_diff'])} [{f(c['diff_ci95_issuer_bootstrap'][0])}, {f(c['diff_ci95_issuer_bootstrap'][1])}] |")
    return "\n".join(L) + "\n"
