"""Score the frozen Task 3 TEST runs (configs/recon/experiments/t3_test) on reviewed_v1: accuracy and macro-F1 with 95%
intervals from an issuer-clustered bootstrap, constant baselines, per-class recall, and a split by the identity probe
(did the model name the masked company?). Stored predictions only (lenient parse, as configured). No model call.
Run: PYTHONPATH=src uv run --no-sync python scripts/recon/analysis/summarize_t3_test.py
"""
import glob
import json
import random
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))
from finaudit.recon.datasets.store import load_dataset  # noqa: E402

L = ["REVENUE_TIMING", "ACCOUNTING_ESTIMATE", "EARNINGS_SMOOTHING", "EXPENSE_DEFERRAL", "NARRATIVE_DISTORTION"]
MODELS = ["deepseek-v4-flash", "llama-4-scout", "qwen3-32b"]
CONDS = ["baseline", "rules", "ag2_t3", "ag2_t3_flat", "ag2_t3_shuf", "t3_guided_v1"]


def acc(y, p, idx):
    return sum(y[i] == p[i] for i in idx) / len(idx)


def macro_f1(y, p, idx):
    f = []
    for c in L:
        tp = sum(1 for i in idx if y[i] == c and p[i] == c)
        fp = sum(1 for i in idx if y[i] != c and p[i] == c)
        fn = sum(1 for i in idx if y[i] == c and p[i] != c)
        f.append(0.0 if tp == 0 else 2 * tp / (2 * tp + fp + fn))
    return sum(f) / len(L)


def cluster_ci(groups, stat, n_boot=2000, seed=13):
    members = {}
    for i, g in enumerate(groups):
        members.setdefault(g, []).append(i)
    keys = sorted(members)
    rng = random.Random(seed)
    vals = sorted(stat([i for _ in keys for i in members[keys[rng.randrange(len(keys))]]]) for _ in range(n_boot))
    return vals[int(0.025 * (n_boot - 1))], vals[int(0.975 * (n_boot - 1))]


def load(m, c):
    pat = f"t3g_{m}__{c}_*_live_*" if c == "t3_guided_v1" else f"ag2_t3t_{m}__{c}_*_live_*"
    d = [x for x in glob.glob(str(ROOT / "runs" / pat)) if Path(x, "manifest.json").exists()]
    return {json.loads(l)["example_id"]: json.loads(l) for l in open(Path(sorted(d)[0], "predictions.jsonl"))}


def main() -> None:
    ds = load_dataset(ROOT / "data/recon/reviewed_v1")
    split = json.loads((ROOT / "data/recon/reviewed_v1/SPLIT.json").read_text())
    ids = [i for i in split["test_t3"] if ds.examples[i].review_status.value == "accepted"]
    y = [ds.examples[i].gold_label for i in ids]
    groups = [ds.examples[i].case_id for i in ids]
    allidx = list(range(len(ids)))
    maj = Counter(y).most_common(1)[0]
    out = [f"# Task 3 frozen TEST split: results ({len(ids)} BA-accepted items, {len(set(groups))} issuers)", "",
           f"Gold distribution: {dict(Counter(y))}. Always predicting the majority class ({maj[0]}) scores accuracy {maj[1] / len(ids):.2f}, macro-F1 "
           f"{macro_f1(y, [maj[0]] * len(y), allidx):.2f}. Lenient parse; invalid = wrong. Intervals: 95% issuer-clustered bootstrap.", "",
           "| model | condition | accuracy [95% CI] | macro-F1 [95% CI] | invalid |", "|---|---|---|---|---|"]
    table = {}
    for m in MODELS:
        for c in CONDS:
            rows = load(m, c)
            p = [rows[i]["pred_label"] if rows[i]["valid"] else None for i in ids]
            table[(m, c)] = p
            a, f = acc(y, p, allidx), macro_f1(y, p, allidx)
            alo, ahi = cluster_ci(groups, lambda ix: acc(y, p, ix))
            flo, fhi = cluster_ci(groups, lambda ix: macro_f1(y, p, ix))
            out.append(f"| {m} | {c} | {a:.2f} [{alo:.2f}, {ahi:.2f}] | {f:.2f} [{flo:.2f}, {fhi:.2f}] | {sum(x is None for x in p)} |")
    out += ["", "## Mean over the three models", "", "| condition | accuracy | macro-F1 |", "|---|---|---|"]
    for c in CONDS:
        out.append(f"| {c} | {sum(acc(y, table[(m, c)], allidx) for m in MODELS) / 3:.3f} | {sum(macro_f1(y, table[(m, c)], allidx) for m in MODELS) / 3:.3f} |")
    out += ["", "## Per-class recall, mean over models", "", "| condition | " + " | ".join(L) + " |", "|---|" + "---|" * len(L)]
    for c in CONDS:
        cells = []
        for lab in L:
            ix = [i for i in allidx if y[i] == lab]
            cells.append(f"{sum(sum(1 for i in ix if table[(m, c)][i] == lab) / len(ix) for m in MODELS) / 3:.2f} (n={len(ix)})")
        out.append(f"| {c} | " + " | ".join(cells) + " |")
    out += ["", "## Identity probe (company masked; did the model name it?)", ""]
    for m in MODELS:
        pr = load(m, "probe_identity")
        rec = [bool(((pr[i].get("method") or {}).get("graph") or {}).get("probe", {}).get("recognized")) for i in ids]
        k = sum(rec)
        line = f"- {m}: recognized {k}/{len(ids)}."
        if 0 < k < len(ids):
            ri = [i for i in allidx if rec[i]]
            ni = [i for i in allidx if not rec[i]]
            line += f" Baseline accuracy recognized {acc(y, table[(m, 'baseline')], ri):.2f} vs not {acc(y, table[(m, 'baseline')], ni):.2f}."
        out.append(line)
    text = "\n".join(out) + "\n"
    Path(ROOT / "docs/recon/reports/results/t3_test").mkdir(parents=True, exist_ok=True)
    Path(ROOT / "docs/recon/reports/results/t3_test/RESULTS.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
