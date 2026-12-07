"""Summarise the dev50 matrix into docs/recon/reports/results/dev50/RESULTS.md (+ results.json). Offline; no API calls.

    .venv/Scripts/python -X utf8 scripts/recon/analysis/summarize_dev50.py

Reported per model x condition x task (strict parse; invalid = wrong):
* accuracy, balanced accuracy, MCC (threshold-honest; a constant answer scores 1/K and 0), macro-F1 (declared labels);
* Tasks 1-2: TPR (= what AuditFraudBench's all-positive test set measures as "accuracy"), TNR on the matched controls, and the
  predicted-positive rate, so a shifted decision threshold is visible instead of being read as a gain;
* pooled paired McNemar vs each model's own baseline (descriptive: models share examples);
* offline cross-model panel: majority vote of stored runs of one condition over several models (no new calls).
All labels are UNREVIEWED LLM drafts: every number is development-only.
"""
from __future__ import annotations

import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))

from finaudit.recon.evaluation.compare import load_run, mcnemar_exact  # noqa: E402
from finaudit.recon.evaluation.metrics import bootstrap_ci, detection_metrics  # noqa: E402
from finaudit.recon.experiments.evaluate_run import POSITIVE_LABEL, evaluate_rows  # noqa: E402
from finaudit.recon.models.prompts import DECLARED_LABELS  # noqa: E402

PLAN = ROOT / "configs/recon/experiments/dev50/PLAN.json"
OUT = ROOT / "docs" / "recon" / "reports" / "results" / "dev50"
CONDS = ["baseline", "rules", "procedure", "procedure_vote5", "concepts"]
TASKS = ["task1", "task2", "task3"]
PAPER_T = {"gpt-5.5": "GPT-5.5", "gpt-4.1": "GPT-4.1", "deepseek-v4-pro": "Deepseek-v4-pro", "deepseek-v4-flash": "Deepseek-v4-flash",
           "qwen3-32b": "Qwen3-32b", "qwen3-32b-r": "Qwen3-32b-R", "qwen3.5-9b": "Qwen3-8b", "qwen3.5-9b-r": "Qwen3-8b-R"}


def run_dir(e: dict) -> Path | None:
    hits = sorted((ROOT / "runs").glob(f"d50_{e['profile']}__{e['condition']}_*_live_{e['plan_id'][:8]}"))
    ok = hits and all((hits[0] / f).exists() for f in ("predictions.jsonl", "manifest.json", "metrics.json"))
    return hits[0] if ok else None


def pred(r: dict):
    return r["pred_label"] if r.get("valid") else None


def stats(rows: list[dict], settings: dict) -> dict:
    m = evaluate_rows(rows, settings)
    out = {}
    for t, b in m["tasks"].items():
        c = b["classification"]
        d = c["detection"]
        tr = [r for r in rows if r["task"] == t]
        gold = [r["gold_label"] for r in tr]
        pr = [pred(r) for r in tr]
        ci = bootstrap_ci(len(tr), lambda idx: detection_metrics([gold[i] for i in idx], [pr[i] for i in idx], DECLARED_LABELS[t],
                                                                 POSITIVE_LABEL.get(t))["balanced_accuracy"], n_boot=1000)
        out[t] = {"n": b["n"], "acc": c["accuracy"], "bacc": d["balanced_accuracy"], "bacc_ci": ci, "mcc": d["mcc"], "macro_f1": c["macro_f1"],
                  "invalid": c["n_invalid"], "tpr": d.get("tpr"), "tnr": d.get("tnr"), "ppr": d.get("predicted_positive_rate"),
                  "n_pos": d.get("n_pos"), "n_neg": d.get("n_neg"),
                  "unsupported": (b.get("explanation_faithfulness") or {}).get("any_unsupported_rate"),
                  "rougeL_gated": b["explanation"]["stemmer_false"]["scores"]["rougeL"]["fmeasure"]["gated"],
                  "baselines": {k: v["accuracy"] for k, v in b["baselines"].items()}}
    known = [r["response"].get("cost_usd") for r in rows]
    return {"tasks": out, "cost_known": sum(x for x in known if x is not None), "n_cost_unknown": sum(1 for x in known if x is None),
            "n_rows": len(rows)}


def panel(rows_by_model: dict[str, list[dict]]) -> list[dict]:
    """Majority vote per example over models (ties -> no answer = invalid, never a silent pick)."""
    by_ex: dict[str, list[dict]] = defaultdict(list)
    for rows in rows_by_model.values():
        for r in rows:
            by_ex[r["example_id"]].append(r)
    out = []
    n_models = len(rows_by_model)
    for eid, rs in sorted(by_ex.items()):
        if len(rs) != n_models:
            continue
        votes: dict[str, int] = defaultdict(int)
        for r in rs:
            if r.get("valid"):
                votes[json.dumps(r["pred_label"])] += 1
        top = max(votes.values()) if votes else 0
        win = [k for k, v in votes.items() if v == top]
        base = dict(rs[0])
        if len(win) == 1:
            base.update(valid=True, pred_label=json.loads(win[0]), pred_explanation=next(r["pred_explanation"] for r in rs if r.get("valid") and json.dumps(r["pred_label"]) == win[0]))
        else:
            base.update(valid=False, pred_label=None, pred_explanation=None, invalid_reason="panel_tie" if votes else "all_invalid")
        base["response"] = {"cost_usd": sum((r["response"].get("cost_usd") or 0) for r in rs), "n_calls": 0}
        base.pop("explanation_check", None)
        out.append(base)
    return out


def f(x, d=2):
    return "–" if x is None else f"{x:.{d}f}"


def main() -> None:
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    res: dict = {"runs": {}, "pooled": {}, "panels": {}}
    rows_of: dict[tuple[str, str], list[dict]] = {}
    settings = None
    for e in plan:
        d = run_dir(e)
        key = f"{e['profile']}|{e['condition']}"
        if d is None:
            res["runs"][key] = {"missing": True}
            continue
        man, rows, met = load_run(d)
        _, lrows, _ = load_run(d, reparse="lenient")
        settings = met["settings"]
        rows_of[(e["profile"], e["condition"])] = rows
        res["runs"][key] = {"dir": str(d.relative_to(ROOT)), "family": e["family"], "label": e["label"], "complete": len(rows),
                            "planned": met.get("n_planned"), "stop": met.get("stop_reason"), **stats(rows, met["settings"]),
                            "lenient": stats(lrows, met["settings"])["tasks"]}
    # pooled McNemar vs own baseline on shared examples
    pooled = defaultdict(lambda: {"b": 0, "c": 0, "n": 0, "models": 0})
    for (prof, cond), rows in rows_of.items():
        base = rows_of.get((prof, "baseline"))
        if cond == "baseline" or base is None:
            continue
        B = {r["example_id"]: r for r in base}
        for t in TASKS:
            shared = [r for r in rows if r["task"] == t and r["example_id"] in B]
            if not shared:
                continue
            k = f"{cond}|{t}"
            pooled[k]["models"] += 1
            for r in shared:
                a_ok, b_ok = pred(B[r["example_id"]]) == r["gold_label"], pred(r) == r["gold_label"]
                pooled[k]["b"] += a_ok and not b_ok
                pooled[k]["c"] += b_ok and not a_ok
                pooled[k]["n"] += 1
    res["pooled"] = {k: {**v, "p": mcnemar_exact(v["b"], v["c"])} for k, v in pooled.items()}
    # panels: cheap open/cheap models, per condition (needs all members complete)
    members = ["deepseek-v4-flash", "qwen3-32b", "gpt-oss-120b", "gpt-6-luna", "claude-haiku-5.5"]
    for cond in ("baseline", "rules", "procedure", "procedure_vote5"):
        rb = {m: rows_of[(m, cond)] for m in members if (m, cond) in rows_of}
        if len(rb) >= 3 and settings:
            prow = panel(rb)
            res["panels"][f"cheap_panel|{cond}"] = {"members": sorted(rb), **stats(prow, settings)}
    (OUT / "results.json").write_text(json.dumps(res, indent=2, default=str), encoding="utf-8")
    (OUT / "RESULTS.md").write_text(render(res, plan), encoding="utf-8")
    print(f"wrote {OUT / 'RESULTS.md'}")


def render(res: dict, plan: list[dict]) -> str:
    from finaudit.recon.evaluation.table2_check import TABLE2
    profiles = list(dict.fromkeys(e["profile"] for e in plan))
    any_run = next((r for r in res["runs"].values() if not r.get("missing")), None)
    L = ["# dev50 results (REAL MODELS / UNREVIEWED LLM-DRAFTED LABELS / DEVELOPMENT ONLY)", "",
         "51 examples: Task 1 = 4 (2 misleading / 2 not), Task 2 = 12 (7 misleading / 5 matched controls), Task 3 = 35 (7 per category). "
         "Labels are LLM drafts, not human-reviewed. With n = 12 (Task 2) one example moves accuracy by 8 points; Task 1 (n = 4) is "
         "anecdotal. Strict parsing; invalid outputs count as wrong.", "",
         "**How to read Tasks 1-2.** AuditFraudBench's binary test sets contain only positives, so its 'accuracy' equals our **TPR** column. "
         "A method that simply answers 'misleading' more often raises TPR and lowers TNR; balanced accuracy and MCC do not reward that.", ""]
    for t in TASKS:
        L += [f"## {t}", "", "| model | condition | n | acc | bal. acc [95% CI] | MCC | macro-F1 | TPR (paper-style) | TNR (controls) | pred.-pos. rate | invalid | paper acc |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for p in profiles:
            for c in CONDS:
                r = res["runs"].get(f"{p}|{c}")
                if r is None:
                    continue
                if r.get("missing"):
                    L.append(f"| {p} | {c} | missing |  |  |  |  |  |  |  |  |  |")
                    continue
                s = r["tasks"].get(t)
                if not s:
                    continue
                ci = s["bacc_ci"]
                paper = TABLE2.get(PAPER_T.get(p, ""), {}).get(t)
                L.append(f"| {p} | {c} | {s['n']} | {f(s['acc'])} | {f(s['bacc'])} [{f(ci[0]) if ci else '–'}, {f(ci[1]) if ci else '–'}] | {f(s['mcc'])} | "
                         f"{f(s['macro_f1'])} | {f(s['tpr'])} | {f(s['tnr'])} | {f(s['ppr'])} | {s['invalid']} | {f(paper[0], 3) if (paper and c == 'baseline') else ''} |")
        for k, v in res["panels"].items():
            s = v["tasks"].get(t)
            if s:
                L.append(f"| **{k.split('|')[0]}** ({len(v['members'])} models, majority) | {k.split('|')[1]} | {s['n']} | {f(s['acc'])} | {f(s['bacc'])} | {f(s['mcc'])} | "
                         f"{f(s['macro_f1'])} | {f(s['tpr'])} | {f(s['tnr'])} | {f(s['ppr'])} | {s['invalid']} |  |")
        if any_run and t in any_run["tasks"]:
            L += ["", "Constant baselines (accuracy): " + ", ".join(f"{k}={f(v)}" for k, v in any_run["tasks"][t]["baselines"].items()) +
                  " (balanced accuracy of any constant = " + ("0.50" if t != "task3" else "0.20") + ", MCC = 0).", ""]
    for mode in ("strict", "lenient"):
        L += [f"## Paired condition effect vs each model's own baseline ({mode} parse; only models with a complete run of both)", "",
              "Mean over models of (condition - baseline). MCC undefined (constant answers) is treated as 0 here. "
              + ("Strict = paper-faithful; invalid (e.g. a ```json fence) counts as wrong." if mode == "strict" else
                 "Lenient re-scores the SAME stored answers, accepting a ```json fence; secondary."), "",
              "| condition | task | models | base bal. acc | cond. bal. acc | Δ bal. acc | Δ MCC | Δ TPR | Δ TNR | Δ pred.-pos. | Δ invalid |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
        for c in CONDS[1:]:
            for t in TASKS:
                pairs = []
                for p in profiles:
                    rb, rc = res["runs"].get(f"{p}|baseline"), res["runs"].get(f"{p}|{c}")
                    if not rb or not rc or rb.get("missing") or rc.get("missing") or rc["complete"] != rc["planned"]:
                        continue
                    sb = (rb["tasks"] if mode == "strict" else rb["lenient"]).get(t)
                    sc = (rc["tasks"] if mode == "strict" else rc["lenient"]).get(t)
                    if sb and sc:
                        pairs.append((sb, sc))
                if not pairs:
                    continue
                def md(k, zero_none=False):
                    v = [((b[k] if b[k] is not None else 0.0) if zero_none else b[k], (a[k] if a[k] is not None else 0.0) if zero_none else a[k]) for b, a in pairs]
                    v = [(x, y) for x, y in v if x is not None and y is not None]
                    return statistics.mean(y - x for x, y in v) if v else None
                mb = statistics.mean(b["bacc"] for b, _ in pairs)
                mc = statistics.mean(a["bacc"] for _, a in pairs)
                L.append(f"| {c} | {t} | {len(pairs)} | {f(mb)} | {f(mc)} | {md('bacc'):+.2f} | {md('mcc', True):+.2f} | "
                         + " | ".join("–" if md(k) is None else f"{md(k):+.2f}" for k in ("tpr", "tnr", "ppr")) + f" | {md('invalid'):+.1f} |")
        L.append("")
    L += ["", "## Pooled paired comparison vs each model's own baseline (descriptive; models share examples)", "",
          "| condition | task | models | pairs | only baseline correct | only condition correct | net | exact McNemar p |", "|---|---|---|---|---|---|---|---|"]
    for k, v in sorted(res["pooled"].items()):
        c, t = k.split("|")
        L.append(f"| {c} | {t} | {v['models']} | {v['n']} | {v['b']} | {v['c']} | {v['c'] - v['b']:+d} | {v['p']:.3g} |")
    L += ["", "## Cost (OpenRouter-reported, USD)", "", "| model | " + " | ".join(CONDS) + " | total |", "|---|" + "---|" * (len(CONDS) + 1)]
    tot = 0.0
    for p in profiles:
        cells, s = [], 0.0
        for c in CONDS:
            r = res["runs"].get(f"{p}|{c}")
            if r is None:
                cells.append("")
            elif r.get("missing"):
                cells.append("missing")
            else:
                cells.append(f"{r['cost_known']:.3f}" + (f" ({r['n_cost_unknown']} unknown)" if r["n_cost_unknown"] else ""))
                s += r["cost_known"]
        tot += s
        L.append(f"| {p} | " + " | ".join(cells) + f" | {s:.3f} |")
    L += ["", f"Total reported spend: ${tot:.3f}. Unknown costs are listed, never counted as zero.", "",
          "Incomplete runs: " + (", ".join(f"{k} ({r['complete']}/{r['planned']}, stop: {r['stop']})" for k, r in res["runs"].items()
                                          if not r.get("missing") and r["complete"] != r["planned"]) or "none")]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
