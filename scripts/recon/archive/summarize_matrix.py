"""Summarise the model x condition matrix into docs/recon/reports/archive/results_v2_draft/RESULTS.md (+ results.json).

    .venv/Scripts/python scripts/recon/archive/summarize_matrix.py

Primary scores use each run's own strict parse (paper-faithful). A secondary block re-scores the same stored answers with
the lenient parser (accepts a ```json fence). Deltas are paired against the SAME model's baseline on identical examples.
Pooled McNemar adds discordant pairs over all models: model rows share examples, so it is descriptive, not an independent test.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))

from finaudit.recon.evaluation.compare import compare_runs, load_run, mcnemar_exact  # noqa: E402
from finaudit.recon.evaluation.table2_check import TABLE2  # noqa: E402
from finaudit.recon.experiments.evaluate_run import evaluate_rows  # noqa: E402
from finaudit.recon.util import read_jsonl  # noqa: E402

OUT = ROOT / "docs" / "recon" / "reports" / "archive" / "results_v2_draft"
PAPER_NAME = {"gpt-5.5": "GPT-5.5", "gpt-4.1": "GPT-4.1", "deepseek-v4-pro": "Deepseek-v4-pro", "deepseek-v4-flash": "Deepseek-v4-flash",
              "qwen3-32b": "Qwen3-32b", "qwen3-32b-r": "Qwen3-32b-R", "qwen3.5-9b": "Qwen3-8b", "qwen3.5-9b-r": "Qwen3-8b-R"}
CONDS = ["baseline", "facts", "procedure", "procedure_vote5"]


def run_dir(entry: dict) -> Path | None:
    hits = sorted((ROOT / "runs").glob(f"m_{entry['profile']}__{entry['condition']}_*_live_{entry['plan_id'][:8]}"))
    ok = hits and (hits[0] / "predictions.jsonl").exists() and (hits[0] / "manifest.json").exists() and (hits[0] / "metrics.json").exists()
    return hits[0] if ok else None  # runs still in progress have no manifest yet


def task_stats(rows: list[dict], settings: dict) -> dict:
    m = evaluate_rows(rows, settings)
    out = {}
    for t, b in m["tasks"].items():
        c = b["classification"]
        rl = b["explanation"]["stemmer_false"]["scores"]["rougeL"]["fmeasure"]
        fa = b.get("explanation_faithfulness") or {}
        out[t] = {"n": b["n"], "acc": c["accuracy"], "macro_f1": c["macro_f1"], "invalid": c["n_invalid"],
                  "binary_f1": (c.get("binary_diagnostic") or {}).get("positive_class_f1"),
                  "rougeL_gated": rl["gated"], "rougeL_cond": rl["conditional"],
                  "unsupported": fa.get("any_unsupported_rate"),
                  "baselines": {k: v["accuracy"] for k, v in b["baselines"].items()}}
    known = [r["response"].get("cost_usd") for r in rows]
    return {"tasks": out, "cost_known": sum(x for x in known if x is not None), "n_cost_unknown": sum(1 for x in known if x is None)}


def f(x, d=3):
    return "–" if x is None else f"{x:.{d}f}"


def main() -> None:
    plan = json.loads((ROOT / "configs/recon/experiments/archive/matrix/PLAN.json").read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    res: dict = {"runs": {}, "deltas": {}, "pooled": {}}
    dirs: dict[tuple[str, str], Path] = {}
    for e in plan:
        d = run_dir(e)
        key = f"{e['profile']}|{e['condition']}"
        if d is None:
            res["runs"][key] = {"missing": True}
            continue
        dirs[(e["profile"], e["condition"])] = d
        man, rows, met = load_run(d)
        _, lrows, _ = load_run(d, reparse="lenient")
        fails = len(list(read_jsonl(d / "api_failures.jsonl"))) if (d / "api_failures.jsonl").exists() else 0
        res["runs"][key] = {"dir": str(d.relative_to(ROOT)), "n_rows": len(rows), "api_failure_events": fails,
                            "strict": task_stats(rows, met["settings"]), "lenient": task_stats(lrows, met["settings"])}
    pooled = defaultdict(lambda: {"b": 0, "c": 0, "n": 0})
    for (prof, cond), d in dirs.items():
        if cond == "baseline" or (prof, "baseline") not in dirs:
            continue
        for mode in ("strict", "lenient"):
            c = compare_runs(dirs[(prof, "baseline")], d, n_boot=1000, reparse=None if mode == "strict" else "lenient")
            res["deltas"][f"{prof}|{cond}|{mode}"] = {t: {"n": v["n"], "dacc": v["accuracy"]["diff"], "dacc_ci": v["accuracy"]["ci95"],
                                                         "df1": v["macro_f1"]["diff"], "p": v["mcnemar"]["p_value_exact"],
                                                         "b": v["mcnemar"]["only_a_correct"], "c": v["mcnemar"]["only_b_correct"]}
                                                     for t, v in c["tasks"].items()}
            for t, v in c["tasks"].items():
                k = f"{cond}|{mode}|{t}"
                pooled[k]["b"] += v["mcnemar"]["only_a_correct"]
                pooled[k]["c"] += v["mcnemar"]["only_b_correct"]
                pooled[k]["n"] += v["n"]
    res["pooled"] = {k: {**v, "p": mcnemar_exact(v["b"], v["c"])} for k, v in pooled.items()}
    (OUT / "results.json").write_text(json.dumps(res, indent=2, default=str), encoding="utf-8")
    (OUT / "RESULTS.md").write_text(render(res, plan), encoding="utf-8")
    print(f"wrote {OUT / 'RESULTS.md'}")


def render(res: dict, plan: list[dict]) -> str:
    profiles = list(dict.fromkeys(e["profile"] for e in plan))
    L = ["# Results on v2_draft (REAL MODELS / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL)", "",
         "14 examples (Task 1: 4, Task 2: 5, Task 3: 5), labels are LLM-drafted and NOT human-reviewed. n is far too small for "
         "significance claims; differences of one example move accuracy by 20-25 points. Published Table 2 numbers are on a different, "
         "larger dataset and are shown only for orientation.", "",
         "Primary = strict JSON parsing (paper-faithful; invalid counted wrong). Secondary = the same stored answers re-scored leniently.", ""]
    for mode in ("strict", "lenient"):
        L += [f"## Accuracy by model and condition ({mode})", "",
              "| model | task | paper acc (their data) | baseline | facts | procedure | procedure+vote5 |", "|---|---|---|---|---|---|---|"]
        for p in profiles:
            for t in ("task1", "task2", "task3"):
                cells = []
                for c in CONDS:
                    r = res["runs"].get(f"{p}|{c}", {})
                    s = (r.get(mode) or {}).get("tasks", {}).get(t)
                    cells.append("missing" if r.get("missing") else (f"{f(s['acc'], 2)} ({s['invalid']} inv)" if s else "–"))
                paper = TABLE2.get(PAPER_NAME[p], {}).get(t)
                L.append(f"| {p} | {t} | {f(paper[0], 3) if paper else '–'} | " + " | ".join(cells) + " |")
        L.append("")
    L += ["## Macro-F1 (declared labels) and explanation quality, strict", "",
          "| model | condition | T1 F1 | T2 F1 | T3 F1 | T3 ROUGE-L gated | unsupported-claim rate T1/T2/T3 | cost USD |", "|---|---|---|---|---|---|---|---|"]
    for p in profiles:
        for c in CONDS:
            r = res["runs"].get(f"{p}|{c}", {})
            if r.get("missing"):
                L.append(f"| {p} | {c} | missing |  |  |  |  |  |")
                continue
            t = r["strict"]["tasks"]
            g = lambda k, m: f((t.get(k) or {}).get(m))  # noqa: E731
            L.append(f"| {p} | {c} | {g('task1', 'macro_f1')} | {g('task2', 'macro_f1')} | {g('task3', 'macro_f1')} | {g('task3', 'rougeL_gated')} | "
                     f"{g('task1', 'unsupported')}/{g('task2', 'unsupported')}/{g('task3', 'unsupported')} | {r['strict']['cost_known']:.4f} |")
    L += ["", "## Pooled paired comparison vs each model's own baseline (all models summed; descriptive)", "",
          "| condition | parse | task | pairs | only baseline correct | only condition correct | net | exact McNemar p |", "|---|---|---|---|---|---|---|---|"]
    for k, v in sorted(res["pooled"].items()):
        cond, mode, t = k.split("|")
        L.append(f"| {cond} | {mode} | {t} | {v['n']} | {v['b']} | {v['c']} | {v['c'] - v['b']:+d} | {v['p']:.3g} |")
    L += ["", "Constant baselines on this data (strict): " + "; ".join(
        f"{t}: " + ", ".join(f"{k}={f(v, 2)}" for k, v in s["baselines"].items())
        for t, s in next((r["strict"]["tasks"] for r in res["runs"].values() if not r.get("missing")), {}).items())]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
