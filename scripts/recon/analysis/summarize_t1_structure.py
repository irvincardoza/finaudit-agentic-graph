"""Score the Task 1 same-prompt structure ablation (configs/recon/experiments/t1_structure) against the human-reviewed labels,
next to the AG2 baseline and rules runs of the same models and the no-AI 'numbers unchanged' rule, on the SAME
example ids (the cases that pass the visibility guard). Offline; stored predictions only (lenient parse, as configured).
Run: PYTHONPATH=src uv run --no-sync python scripts/recon/analysis/summarize_t1_structure.py
"""
import glob
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))
from finaudit.recon.datasets.store import load_dataset  # noqa: E402
from finaudit.recon.datasets.visibility import check_visibility  # noqa: E402

MODELS = ["deepseek-v4-flash", "llama-4-scout", "qwen3-32b"]
CONDS = [("baseline (paper prompt)", "ag2_t1_{m}__baseline_"), ("rules (AG2 run)", "ag2_t1_{m}__rules_"),
         ("+ numbers", "t1s_{m}__t1s_numeric_"), ("+ numbers, no shortcut line", "t1s_{m}__t1s_numeric_noflag_"),
         ("+ graph", "t1s_{m}__t1s_graph_"), ("+ shuffled graph", "t1s_{m}__t1s_graph_shuf_")]


def flat(d, p=""):
    o = {}
    for k, v in d.items():
        o.update(flat(v, p + k + "/") if isinstance(v, dict) else {p + k: v})
    return o


def score(y, p):  # positive = explanation does NOT hold (attribution_correct False); invalid = wrong
    P = [i for i, t in enumerate(y) if t is False]
    N = [i for i, t in enumerate(y) if t is True]
    tpr = sum(1 for i in P if p[i] is False) / len(P)
    tnr = sum(1 for i in N if p[i] is True) / len(N)
    return tpr, tnr, (tpr + tnr) / 2


def main() -> None:
    ds = load_dataset(ROOT / "data/recon/irvin_t1_v2_refetch")
    ids = sorted(e.example_id for e in ds.examples.values() if not check_visibility(ds, e) and e.gold_label is not None)
    gold = [ds.examples[i].gold_label for i in ids]
    rule = [flat(ds.examples[i].inputs["reported_financials"]) == flat(ds.examples[i].inputs["restated_financials"]) for i in ids]
    out = [f"# Task 1 structure ablation (same prompt; {len(ids)} human-reviewed, quote-traceable cases)", "",
           "Positive class = explanation does not hold. Lenient parse; invalid = wrong. Models: " + ", ".join(MODELS) + ".", "",
           "| condition | " + " | ".join(MODELS) + " | mean BA |", "|---|" + "---|" * (len(MODELS) + 1)]
    t, n, b = score(gold, rule)
    out.append(f"| no-AI rule: numbers unchanged -> holds | " + " | ".join([f"{b:.2f} ({t:.2f}/{n:.2f})"] * len(MODELS)) + f" | {b:.2f} |")
    for name, pat in CONDS:
        cells, bas = [], []
        for m in MODELS:
            dirs = [d for d in glob.glob(str(ROOT / "runs" / (pat.format(m=m) + "*_live_*"))) if Path(d, "predictions.jsonl").exists()]
            dirs = [d for d in dirs if "__s1" not in d and "__s2" not in d and "_doc" not in d.split(pat.format(m=m))[1][:4]]
            if not dirs:
                cells.append("n/a"); continue
            rows = {json.loads(l)["example_id"]: json.loads(l) for l in open(Path(sorted(dirs)[0], "predictions.jsonl"))}
            if not all(i in rows for i in ids):
                cells.append("incomplete"); continue
            pred = [rows[i]["pred_label"] if rows[i]["valid"] else None for i in ids]
            t, n, b = score(gold, pred)
            cells.append(f"{b:.2f} ({t:.2f}/{n:.2f})"); bas.append(b)
        out.append(f"| {name} | " + " | ".join(cells) + f" | {sum(bas) / len(bas):.2f} |" if bas else f"| {name} | " + " | ".join(cells) + " | n/a |")
    out += ["", "Cells: balanced accuracy (TPR / TNR). On these cases the no-AI rule is perfect, so the table measures how strongly",
            "each evidence format leads the model to that shortcut, not whether it reads management's explanation."]
    text = "\n".join(out) + "\n"
    Path(ROOT / "docs/recon/reports/results/t1_structure").mkdir(parents=True, exist_ok=True)
    Path(ROOT / "docs/recon/reports/results/t1_structure/RESULTS.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
