"""Summarize the irvin_t1 Task 1 matrix (11 models x baseline/rules/graph_facts/audit_graph) offline.

Writes docs/recon/reports/results/irvin_t1/RESULTS.md + results.json.

Primary statistic is EXAMPLE-LEVEL (models share the same 22 examples, so (model, example) pairs are not independent):
  * per-example score = mean correctness over the paired models
  * sign-flip permutation test on per-example differences vs a reference condition
  * label-stratified cluster bootstrap (resample examples) for the mean-over-models balanced-accuracy difference
Pooled McNemar is reported only as a secondary, anti-conservative number.
Also reports non-LLM reference rules (constant labels; "numbers unchanged -> holds up") and a sensitivity analysis
without Diamond Foods (M9, flagged input-insufficient by the reviewer).

Run:  PYTHONPATH=src .venv/Scripts/python.exe -X utf8 scripts/recon/analysis/summarize_irvin_t1.py
"""
from __future__ import annotations

import json
import statistics
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts" / "recon" / "analysis"))

from finaudit.recon.datasets.store import load_dataset  # noqa: E402
from finaudit.recon.evaluation.compare import load_run, mcnemar_exact  # noqa: E402
from summarize_tns_dev50 import fmt, reparse_lenient, summarize_rows  # noqa: E402

PLAN = ROOT / "configs" / "recon" / "experiments" / "irvin_t1" / "PLAN.json"
DS = ROOT / "data" / "recon" / "irvin_t1"
OUT = ROOT / "docs" / "recon" / "reports" / "results" / "irvin_t1"
CONDS = ["baseline", "rules", "graph_facts", "audit_graph"]
SKIPPED = {"gemma-4-26b", "qwen3-32b-r", "mistral-small-2603"}  # not run on irvin_t1: slowest per-call latency on dev50 (user asked to skip)
N_PERM, N_BOOT, SEED = 200_000, 10_000, 13


def find_run_dir(e: dict) -> Path | None:
    hits = sorted((ROOT / "runs").glob(f"irv_t1_{e['profile']}__{e['condition']}_*_live_{e['plan_id'][:8]}"))
    ok = hits and all((hits[0] / f).exists() for f in ("predictions.jsonl", "manifest.json", "metrics.json"))
    return hits[0] if ok else None


def correct(r: dict) -> int:
    return int(bool(r.get("valid")) and r.get("pred_label") == r["gold_label"])


def bacc(gold: np.ndarray, corr: np.ndarray) -> float:
    """Balanced accuracy from per-example correctness; positive class = misleading (gold False)."""
    pos, neg = gold == 0, gold == 1
    return 0.5 * (corr[pos].mean() + corr[neg].mean())


def sign_flip_p(d: np.ndarray, rng: np.random.Generator) -> float:
    obs = abs(d.mean())
    if not np.any(d):
        return 1.0
    flips = rng.choice([-1.0, 1.0], size=(N_PERM, d.size))
    null = np.abs((flips * d).mean(axis=1))
    return float((np.sum(null >= obs - 1e-12) + 1) / (N_PERM + 1))


def boot_bacc_diff(gold: np.ndarray, A: np.ndarray, B: np.ndarray, rng: np.random.Generator) -> tuple[float, float, float]:
    """A, B: (models, examples) correctness. Stratified resample of examples; diff of mean-over-models bacc (B - A)."""
    pos, neg = np.where(gold == 0)[0], np.where(gold == 1)[0]
    diffs = np.empty(N_BOOT)
    for i in range(N_BOOT):
        idx = np.concatenate([rng.choice(pos, pos.size), rng.choice(neg, neg.size)])
        g = gold[idx]
        diffs[i] = np.mean([bacc(g, B[m, idx]) - bacc(g, A[m, idx]) for m in range(A.shape[0])])
    point = float(np.mean([bacc(gold, B[m]) - bacc(gold, A[m]) for m in range(A.shape[0])]))
    lo, hi = np.percentile(diffs, [2.5, 97.5])
    return point, float(lo), float(hi)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    ds = load_dataset(DS)
    exs = sorted(ds.examples.values(), key=lambda e: (e.extra["card"][0], int(e.extra["card"][1:])))
    ex_ids = [e.example_id for e in exs]
    card = {e.example_id: e.extra["card"] for e in exs}
    company = {e.example_id: ds.cases[e.case_id].issuer_name for e in exs}
    unchanged = {e.example_id: bool(e.extra["numbers_unchanged"]) for e in exs}
    gold = {e.example_id: e.gold_label for e in exs}
    assert all(v is not None for v in gold.values()), "gold labels missing: run review import first"
    profiles = list(dict.fromkeys(e["profile"] for e in plan))

    runs, missing, incomplete, spend = {}, [], [], {}
    for e in plan:
        d = find_run_dir(e)
        key = (e["profile"], e["condition"])
        if d is None:
            if e["profile"] in SKIPPED:
                continue
            missing.append(f"{key[0]}|{key[1]}")
            continue
        _, rows, met = load_run(d)
        if len(rows) != len(ex_ids):
            incomplete.append(f"{key[0]}|{key[1]} ({len(rows)}/{len(ex_ids)}, stop: {met.get('stop_reason')})")
        runs[key] = {"dir": str(d.relative_to(ROOT)), "settings": met["settings"], "strict": rows, "lenient": reparse_lenient(rows)}
        costs = [r["response"].get("cost_usd") for r in rows]
        spend[key] = (sum(c for c in costs if c is not None), sum(c is None for c in costs))

    paired = [p for p in profiles if all((p, c) in runs and len(runs[(p, c)]["strict"]) == len(ex_ids) for c in CONDS)]
    G = np.array([int(gold[x]) for x in ex_ids])
    rng = np.random.default_rng(SEED)

    def mat(cond: str, mode: str, models: list[str], ids: list[str]) -> np.ndarray:
        out = []
        for p in models:
            by = {r["example_id"]: r for r in runs[(p, cond)][mode]}
            out.append([correct(by[x]) if x in by else 0 for x in ids])
        return np.array(out)

    res: dict = {"paired_models": paired, "missing": missing, "incomplete": incomplete}
    L = [
        "# irvin_t1: Task 1 results on Irvin's 22 human-reviewed cases (REAL MODELS)",
        "",
        "Dataset `data/recon/irvin_t1`: 22 Task 1 examples, **10 doesn't-hold-up (misleading, positive class) / 12 holds-up**,"
        " labelled by one reviewer (Irvin Cardoza), imported with `afb review-import`. Inputs: verbatim management quote from the"
        " original filing + reported vs restated numbers for the explained line. Nothing from the SEC order or 8-K is model-visible.",
        f"Models planned: {len(profiles)}; fully paired across {', '.join(CONDS)}: **{len(paired)}** ({', '.join(f'`{p}`' for p in paired)}).",
    ]
    L.append(f"Skipped (slowest models, by choice): {', '.join(f'`{p}`' for p in sorted(SKIPPED))}.")
    if missing:
        L.append(f"Missing runs: {', '.join(missing)}.")
    if incomplete:
        L.append(f"Incomplete runs: {', '.join(incomplete)}.")
    L.append("")

    # ---- reference rules (no LLM)
    n = len(ex_ids)
    heur = np.array([int((not unchanged[x]) != bool(gold[x])) for x in ex_ids])  # predict misleading iff numbers changed
    L += ["## Non-LLM reference rules", "",
          "| rule | acc | bal. acc | TPR (misleading) | TNR (holds up) |", "|---|---:|---:|---:|---:|"]
    refs = {
        "always 'doesn't hold up' (the paper's all-false label set)": (G == 0).astype(int),
        "always 'holds up'": (G == 1).astype(int),
        "numbers unchanged -> holds up, else doesn't hold up": heur,
    }
    for name, c in refs.items():
        L.append(f"| {name} | {fmt(c.mean())} | {fmt(bacc(G, c))} | {fmt(c[G == 0].mean())} | {fmt(c[G == 1].mean())} |")
    L += ["", f"{sum(unchanged.values())}/{n} examples have identical reported and restated numbers (all are holds-up)."
          " The 'numbers unchanged' rule needs no reading of the explanation, so an LLM condition has to beat it to show it reads the explanation.", ""]
    res["reference_rules"] = {k: {"acc": float(v.mean()), "bacc": bacc(G, v)} for k, v in refs.items()}

    # ---- mean over paired models
    for mode, title in (("lenient", "lenient parsing (primary here: isolates reasoning from JSON formatting)"), ("strict", "strict parsing (paper-faithful; invalid = wrong)")):
        L += [f"## Mean over {len(paired)} paired models, {title}", "",
              "| condition | acc | bal. acc | MCC | TPR (misleading) | TNR (holds up) | pred. misleading rate | invalid (count of 22) | ROC-AUC |",
              "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
        res[f"mean_{mode}"] = {}
        for c in CONDS:
            ss = [summarize_rows(runs[(p, c)][mode], runs[(p, c)]["settings"])["tasks"]["task1"] for p in paired]
            def avg(k):
                xs = [s[k] for s in ss if s.get(k) is not None]
                return statistics.mean(xs) if xs else None
            res[f"mean_{mode}"][c] = {k: avg(k) for k in ("acc", "bacc", "mcc", "tpr", "tnr", "ppr", "invalid", "roc_auc")}
            L.append(f"| `{c}` | {fmt(avg('acc'))} | {fmt(avg('bacc'))} | {fmt(avg('mcc'))} | {fmt(avg('tpr'))} | {fmt(avg('tnr'))} | "
                     f"{fmt(avg('ppr'))} | {fmt(avg('invalid'), 2)} | {fmt(avg('roc_auc'))} |")
        L.append("")

    # ---- example-level paired tests
    def tests(ids: list[str], label: str) -> None:
        g = np.array([int(gold[x]) for x in ids])
        L.extend([f"### {label} (n = {len(ids)} examples, {len(paired)} models)", "",
                  "| comparison | mean acc diff | sign-flip p | bal. acc diff [95% CI, cluster bootstrap] | pooled McNemar b/c (p, anti-conservative) |",
                  "|---|---:|---:|---:|---:|"])
        for ref in ("baseline", "rules"):
            for c in CONDS:
                if c == ref or (ref == "rules" and c == "baseline"):
                    continue
                A, B = mat(ref, "lenient", paired, ids), mat(c, "lenient", paired, ids)
                d = B.mean(0) - A.mean(0)
                p = sign_flip_p(d, rng)
                pt, lo, hi = boot_bacc_diff(g, A, B, rng)
                b_, c_ = int(((A == 1) & (B == 0)).sum()), int(((A == 0) & (B == 1)).sum())
                L.append(f"| `{c}` vs `{ref}` | {d.mean():+.3f} | {p:.3f} | {pt:+.3f} [{lo:+.3f}, {hi:+.3f}] | {b_}/{c_} ({mcnemar_exact(b_, c_):.3f}) |")
                res.setdefault("tests", {})[f"{label}|{c}_vs_{ref}"] = {"acc_diff": float(d.mean()), "sign_flip_p": p, "bacc_diff": pt, "ci": [lo, hi]}
        L.append("")

    if paired:
        L += ["## Paired tests, example-level (lenient)", ""]
        tests(ex_ids, "All 22 examples")
        no_m9 = [x for x in ex_ids if card[x] != "M9"]
        tests(no_m9, "Without Diamond Foods (M9, input-insufficient)")
        changed = [x for x in ex_ids if not unchanged[x]]
        g_ch = np.array([int(gold[x]) for x in changed])
        L += ["## Numbers-changed subset only (where the shortcut does not decide the label)", "",
              f"{len(changed)} examples: {int((g_ch == 0).sum())} doesn't-hold-up, {int((g_ch == 1).sum())} holds-up (M8, M10, C2, C3)."
              " On this subset 'numbers changed -> doesn't hold up' gets "
              f"{fmt(heur[[ex_ids.index(x) for x in changed]].mean())} accuracy and 0.500 balanced accuracy.", "",
              "| condition | acc | bal. acc | TNR on the 4 holds-up |", "|---|---:|---:|---:|"]
        for c in CONDS:
            M = mat(c, "lenient", paired, changed)
            L.append(f"| `{c}` | {fmt(M.mean())} | {fmt(np.mean([bacc(g_ch, M[m]) for m in range(M.shape[0])]))} | {fmt(M[:, g_ch == 1].mean())} |")
        L.append("")

        # ---- per-example
        L += ["## Per-example correctness (share of paired models correct, lenient)", "",
              "| card | company | gold | numbers unchanged | " + " | ".join(f"`{c}`" for c in CONDS) + " |",
              "|---|---|---|---|" + "---:|" * len(CONDS)]
        mats = {c: mat(c, "lenient", paired, ex_ids) for c in CONDS}
        res["per_example"] = {}
        for i, x in enumerate(ex_ids):
            vals = [mats[c][:, i].mean() for c in CONDS]
            res["per_example"][card[x]] = dict(zip(CONDS, map(float, vals)))
            L.append(f"| {card[x]} | {company[x]} | {'holds up' if gold[x] else 'doesnt hold up'} | {'yes' if unchanged[x] else ''} | "
                     + " | ".join(fmt(v, 2) for v in vals) + " |")
        L.append("")

    # ---- per-model
    L += ["## Per-model balanced accuracy (lenient / strict)", "", "| model | " + " | ".join(f"`{c}`" for c in CONDS) + " |", "|---|" + "---:|" * len(CONDS)]
    for p in profiles:
        cells = []
        for c in CONDS:
            if (p, c) not in runs:
                cells.append("–")
                continue
            s = summarize_rows(runs[(p, c)]["strict"], runs[(p, c)]["settings"])["tasks"]["task1"]["bacc"]
            le = summarize_rows(runs[(p, c)]["lenient"], runs[(p, c)]["settings"])["tasks"]["task1"]["bacc"]
            cells.append(f"{fmt(le)} / {fmt(s)}")
        L.append(f"| `{p}` | " + " | ".join(cells) + " |")
    L.append("")

    tot = sum(v[0] for v in spend.values())
    unk = sum(v[1] for v in spend.values())
    L += ["## Spend", "", f"Known OpenRouter cost over {len(spend)} runs: **${tot:.4f}**; {unk} responses had no reported cost (unknown, not zero).", ""]
    res["spend_known_usd"], res["n_cost_unknown"] = tot, unk
    res["runs"] = {f"{k[0]}|{k[1]}": v["dir"] for k, v in runs.items()}

    (OUT / "RESULTS.md").write_text("\n".join(L), encoding="utf-8")
    (OUT / "results.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
