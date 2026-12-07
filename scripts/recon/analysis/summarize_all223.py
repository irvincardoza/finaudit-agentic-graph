"""Summarize the all223 matrix (configs/recon/experiments/all223/PLAN.json) into docs/results_all223/.

Offline: reads the stored run outputs only, makes no model call. Writes
  RESULTS.md           tables per task x subset x condition x model, with n, invalid count and gold source
  results.json         every number in RESULTS.md
  confusion/*.csv      confusion matrices per task x subset x condition (pooled over models) and per model
  tables/*.tex         booktabs tables for the paper (Overleaf)
  figures/*.tex        pgfplots bar charts (one per task x subset), compile with \\usepackage{pgfplots}

Metrics (pre-registered, PROTOCOL.md): Task 3 accuracy and macro-recall over gold-present classes; Tasks 1-2 balanced
accuracy with positive = "does not hold up" (Task 1 attribution_correct = false) / "misleading" (Task 2 is_misleading = true),
plus TPR and TNR. An invalid output is its own column and is always wrong (never dropped, never repaired).
Graph conditions (ag2*, Tasks 1-2) are the T1-X / T2-X cross-section track: shown in their own table, never pooled.
Batch 3 labels are BA-1's own sourcing labels; the passages were cut by code and not passage-checked (PROTOCOL 2026-12-06).
Run:  PYTHONPATH=src uv run --no-sync python scripts/recon/analysis/summarize_all223.py
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
import sys  # noqa: E402
sys.path.insert(0, str(ROOT / "src"))
from finaudit.recon.evaluation.clustered import holm, paired_test  # noqa: E402
PLAN = ROOT / "configs" / "recon" / "experiments" / "all223" / "PLAN.json"
SPLIT = ROOT / "data" / "recon" / "reviewed_v2" / "SPLIT.json"
OUT = ROOT / "docs" / "results_all223"
T3_LABELS = ["REVENUE_TIMING", "EXPENSE_DEFERRAL", "ACCOUNTING_ESTIMATE", "EARNINGS_SMOOTHING", "NARRATIVE_DISTORTION"]
COND_ORDER = {"task3": ["baseline", "rules", "t3_guided_v1", "ag2_t3", "ag2_t3_guided"],
              "task1": ["baseline", "rules", "t1_guided_v1", "ag2", "ag2_guided"],
              "task2": ["baseline", "rules", "t2_guided_v1", "ag2", "ag2_guided"]}
COND_NAME = {"baseline": "paper prompt", "rules": "rules prompt", "t1_guided_v1": "improved prompt",
             "t2_guided_v1": "improved prompt", "t3_guided_v1": "improved prompt", "ag2": "graph", "ag2_t3": "graph",
             "ag2_guided": "graph + improved", "ag2_t3_guided": "graph + improved"}
GRAPH_DOC = ("ag2", "ag2_guided")
MODEL_ORDER = ["deepseek-v4-flash", "llama-4-scout", "qwen3-32b", "gpt-6-luna", "claude-haiku-5.5"]
INVALID = "INVALID"
BANNER = ("DEVELOPMENT RESULTS: batch 3 gold = the reviewer's own sourcing labels (BA-1); passages cut by code and verified "
          "verbatim against the filing, not passage-checked by the reviewer (PROTOCOL 2026-12-06). Batches 1-2 = reviewed gold.")


def read_jsonl(p: Path) -> list[dict]:
    return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()] if p.is_file() else []


def positive(task: str, label) -> bool | None:
    """Tasks 1-2 positive class: Task 1 'does not hold up' (attribution_correct = False), Task 2 misleading (True)."""
    if label is None:
        return None
    if isinstance(label, str):
        label = {"true": True, "false": False}.get(label.lower(), label)
    return (label is False) if task == "task1" else (label is True)


def load_run(row: dict) -> dict:
    d = ROOT / row["run_dir"]
    preds = read_jsonl(d / "predictions.jsonl")
    raw = read_jsonl(d / "raw_responses.jsonl")
    metrics = json.loads((d / "metrics.json").read_text()) if (d / "metrics.json").is_file() else {}
    by_id = {}
    for p in preds:
        valid = p.get("valid") in (True, "True", "true")
        by_id[p["example_id"]] = {"gold": p.get("gold_label"), "pred": p.get("pred_label") if valid else None,
                                  "gold_source": p.get("gold_source")}
    cost = sum((r.get("response") or {}).get("cost_usd") or 0 for r in raw)
    rtok = sum((((r.get("response") or {}).get("usage") or {}).get("completion_tokens_details") or {}).get("reasoning_tokens") or 0
               for r in raw)
    return {"preds": by_id, "n_planned": row["n_examples"], "n_done": len(by_id), "calls": len(raw), "cost_usd": cost,
            "reasoning_tokens": rtok, "stop_reason": metrics.get("stop_reason"), "exists": d.is_dir()}


def score(task: str, items: list[tuple]) -> dict:
    """items: (gold, pred-or-None). Invalid predictions are always wrong."""
    n = len(items)
    if n == 0:
        return {"n": 0}
    inv = sum(1 for _, p in items if p is None)
    if task == "task3":
        acc = sum(1 for g, p in items if p == g) / n
        rec = []
        for c in sorted({g for g, _ in items}):
            gi = [(g, p) for g, p in items if g == c]
            rec.append(sum(1 for g, p in gi if p == g) / len(gi))
        return {"n": n, "invalid": inv, "accuracy": acc, "macro_recall": sum(rec) / len(rec)}
    pos = [(g, p) for g, p in items if positive(task, g)]
    neg = [(g, p) for g, p in items if not positive(task, g)]
    tpr = sum(1 for _, p in pos if p is not None and positive(task, p)) / len(pos) if pos else None
    tnr = sum(1 for _, p in neg if p is not None and not positive(task, p)) / len(neg) if neg else None
    acc = sum(1 for g, p in items if p is not None and positive(task, p) == positive(task, g)) / n
    ba = (tpr + tnr) / 2 if tpr is not None and tnr is not None else None
    return {"n": n, "invalid": inv, "accuracy": acc, "balanced_accuracy": ba, "tpr": tpr, "tnr": tnr,
            "n_pos": len(pos), "n_neg": len(neg)}


def confusion(task: str, items: list[tuple]) -> tuple[list, list, list[list[int]]]:
    if task == "task3":
        rows, cols = T3_LABELS, T3_LABELS + [INVALID]
        key = lambda x: x if x is not None else INVALID  # noqa: E731
    else:
        names = ("holds up", "does not hold up") if task == "task1" else ("not misleading", "misleading")
        rows, cols = list(names), list(names) + [INVALID]
        key = lambda x: INVALID if x is None else names[1] if positive(task, x) else names[0]  # noqa: E731
    c = Counter((key(g), key(p)) for g, p in items)
    return rows, cols, [[c[(r, k)] for k in cols] for r in rows]


def main() -> None:
    plan = json.loads(PLAN.read_text())
    split = json.loads(SPLIT.read_text())
    pre = set(split["flags"]["pre2011"])
    b3 = {"task3": set(split["test_t3_b3"]), "task1": set(split["test_t1_b3"]), "task2": set(split["test_t2_b3"])}
    graph_ids = {t: set(v) for t, v in plan.get("graph_ids", {}).items()}
    ids = {t: set(v) for t, v in plan["ids"].items()}
    subsets = {
        "task3": {"test_t3 (frozen test, reviewed gold)": ids["task3"] & set(split["test_t3"]),
                  "test_t3_b3 (batch 3 test, reviewer-sourced labels)": ids["task3"] & b3["task3"],
                  "dev (reviewed gold)": ids["task3"] & set(split["dev"]),
                  "all Task 3 (mixed gold; contains dev items)": ids["task3"],
                  "all Task 3 without pre2011": ids["task3"] - pre},
        "task1": {"all Task 1 (mixed gold)": ids["task1"], "batch 3 (reviewer-sourced labels)": ids["task1"] & b3["task1"],
                  "reviewed_v1 (reviewed gold)": ids["task1"] - b3["task1"]},
        "task2": {"all Task 2 (mixed gold)": ids["task2"], "batch 3 (reviewer-sourced labels)": ids["task2"] & b3["task2"],
                  "reviewed_v1 (reviewed gold)": ids["task2"] - b3["task2"]},
    }
    for t in ("task1", "task2"):  # same-items table for the cross-section track
        subsets[t]["graph items (all 5 conditions on the same items; graph = cross-section track)"] = graph_ids.get(t, set())
    runs = {(r["task"], r["condition"], r["profile"]): (r, load_run(r)) for r in plan["runs"]}
    res: dict = {"banner": BANNER, "runs": {}, "tables": {}}
    for (t, c, m), (r, lr) in runs.items():
        res["runs"][f"{t}|{c}|{m}"] = {k: lr[k] for k in ("n_planned", "n_done", "calls", "cost_usd", "reasoning_tokens", "stop_reason")}
    md = [f"# all223 results (reviewed_v2: reviewed_v1 + batch 3)\n", f"**{BANNER}**\n",
          "Metrics: Task 3 accuracy / macro-recall; Tasks 1-2 balanced accuracy (positive = does not hold up / misleading). "
          "Invalid outputs count as wrong. Cells: metric (n scored; invalid). `-` = run missing or not finished.\n"]
    (OUT / "confusion").mkdir(parents=True, exist_ok=True)
    (OUT / "tables").mkdir(parents=True, exist_ok=True)
    (OUT / "figures").mkdir(parents=True, exist_ok=True)
    for t in ("task3", "task1", "task2"):
        metric = "accuracy" if t == "task3" else "balanced_accuracy"
        md.append(f"\n## {t.replace('task', 'Task ')}\n")
        for sname, sids in subsets[t].items():
            graph_table = sname.startswith("graph items")
            conds = [c for c in COND_ORDER[t] if graph_table or t == "task3" or c not in GRAPH_DOC]
            if not sids:
                continue
            md.append(f"\n### {sname}: {len(sids)} items\n")
            if t != "task3" and not graph_table:
                md.append("Passage-only track. The graph conditions are in the 'graph items' table below (cross-section track).\n")
            if graph_table:
                md.append("**EVIDENCE-AUGMENTED (T1-X / T2-X): graph rows use the original filing; never pooled with the "
                          "passage-only rows above.** All five conditions scored on the same items.\n")
            head = "| condition | " + " | ".join(MODEL_ORDER) + " | mean |"
            md += [head, "|" + "---|" * (len(MODEL_ORDER) + 2)]
            tab = {}
            for c in conds:
                cells, vals, pooled = [], [], []
                for m in MODEL_ORDER:
                    if (t, c, m) not in runs:
                        cells.append("-"); continue
                    lr = runs[(t, c, m)][1]
                    items = [(v["gold"], v["pred"]) for i, v in lr["preds"].items() if i in sids]
                    s = score(t, items)
                    tab[f"{c}|{m}"] = s
                    pooled += items
                    complete = s["n"] == len(sids & set(ids[t]) & (graph_ids.get(t, sids) if c in GRAPH_DOC else sids))
                    if s["n"] and s.get(metric) is not None:
                        if complete:
                            vals.append(s[metric])
                        extra = f" / {s['macro_recall']:.2f}" if t == "task3" else ""
                        cells.append(f"{s[metric]:.2f}{extra} ({s['n']}{'' if complete else '*'}; {s['invalid']})")
                    else:
                        cells.append("-")
                    rows_, cols_, mat = confusion(t, items)
                    _write_conf(OUT / "confusion" / f"{t}__{_slug(sname)}__{c}__{m}.csv", rows_, cols_, mat)
                mean = f"{sum(vals) / len(vals):.2f}" if vals and len(vals) == len(MODEL_ORDER) else "-"
                md.append(f"| {COND_NAME[c]} (`{c}`) | " + " | ".join(cells) + f" | {mean} |")
                rows_, cols_, mat = confusion(t, pooled)
                _write_conf(OUT / "confusion" / f"{t}__{_slug(sname)}__{c}__pooled.csv", rows_, cols_, mat)
                tab[f"{c}|pooled"] = score(t, pooled)
            res["tables"][f"{t}|{sname}"] = tab
            md.append("\n`*` = run not finished on every item of this subset.\n")
            md += _tests(t, sids, conds, runs, graph_table, res, sname)
            _write_tex(OUT / "tables" / f"{t}__{_slug(sname)}.tex", t, sname, conds, tab, metric)
            _write_fig(OUT / "figures" / f"{t}__{_slug(sname)}.tex", t, sname, conds, tab, metric)
        # pooled confusion matrices of the headline subset, in the markdown
        head_s = next(iter(subsets[t]))
        md.append(f"\n### Confusion matrices, {head_s}, pooled over the 5 models (rows = gold, columns = predicted)\n")
        for c in COND_ORDER[t]:
            if t != "task3" and c in GRAPH_DOC:
                continue
            items = [(v["gold"], v["pred"]) for m in MODEL_ORDER if (t, c, m) in runs
                     for i, v in runs[(t, c, m)][1]["preds"].items() if i in subsets[t][head_s]]
            if not items:
                continue
            rows_, cols_, mat = confusion(t, items)
            md += [f"\n{COND_NAME[c]} (`{c}`), n = {len(items)}\n", "| gold \\ pred | " + " | ".join(cols_) + " |",
                   "|" + "---|" * (len(cols_) + 1)] + [f"| {r} | " + " | ".join(map(str, row)) + " |" for r, row in zip(rows_, mat)]
    md.append("\n## Run status and cost\n")
    md += ["| task | condition | model | done / planned | calls | cost (USD) | reasoning tokens | stop |", "|---|---|---|---|---|---|---|---|"]
    tot = 0.0
    for (t, c, m), (r, lr) in sorted(runs.items(), key=lambda kv: (kv[0][0], COND_ORDER[kv[0][0]].index(kv[0][1]), MODEL_ORDER.index(kv[0][2]))):
        tot += lr["cost_usd"]
        md.append(f"| {t} | {c} | {m} | {lr['n_done']} / {lr['n_planned']} | {lr['calls']} | {lr['cost_usd']:.4f} | "
                  f"{lr['reasoning_tokens']} | {lr['stop_reason'] or ('running or not started' if not lr['n_done'] else '')} |")
    md.append(f"\nTotal cost of the plan's runs: ${tot:.4f} (aborted runs before the reasoning pin are not in PLAN.json and not counted).\n")
    res["total_cost_usd"] = tot
    (OUT / "RESULTS.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (OUT / "results.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(f"wrote {OUT}/RESULTS.md, results.json, confusion/, tables/, figures/; total cost ${tot:.4f}")


def _contrasts(t: str, conds: list, graph_table: bool) -> list[tuple[str, str]]:
    out = [("baseline", c) for c in conds if c != "baseline"]
    guided = {"task1": "t1_guided_v1", "task2": "t2_guided_v1", "task3": "t3_guided_v1"}[t]
    g, gg = ("ag2_t3", "ag2_t3_guided") if t == "task3" else ("ag2", "ag2_guided")
    if t == "task3" or graph_table:
        out += [("rules", g), (guided, gg)]   # graph vs the same instructions without the graph
    return [(a, b) for a, b in out if a in conds and b in conds]


def _tests(t: str, sids: set, conds: list, runs: dict, graph_table: bool, res: dict, sname: str) -> list[str]:
    """Paired sign-flip tests over examples (scores averaged over the 5 models), Holm within this table.
    Task 3: accuracy (uniform weights); Tasks 1-2: balanced accuracy (class-weighted). Only examples scored for every
    model under both conditions enter (n shown)."""
    def corr(v):
        if v["pred"] is None:
            return 0.0
        return float(v["pred"] == v["gold"]) if t == "task3" else float(positive(t, v["pred"]) == positive(t, v["gold"]))
    rows, pv = [], {}
    for a, b in _contrasts(t, conds, graph_table):
        if not all((t, c, m) in runs for c in (a, b) for m in MODEL_ORDER):
            continue
        P = {(c, m): runs[(t, c, m)][1]["preds"] for c in (a, b) for m in MODEL_ORDER}
        common = sorted(set.intersection(*[set(p) & sids for p in P.values()]))
        if len(common) < 5:
            continue
        gold = None if t == "task3" else [positive(t, P[(a, MODEL_ORDER[0])][i]["gold"]) for i in common]
        A = np.array([[corr(P[(a, m)][i]) for i in common] for m in MODEL_ORDER])
        B = np.array([[corr(P[(b, m)][i]) for i in common] for m in MODEL_ORDER])
        r = paired_test(gold, A, B, n_perm=20000, n_boot=4000)
        key = f"{b} vs {a}"
        pv[key] = r["p_sign_flip"]
        rows.append((key, r, len(common)))
    if not rows:
        return []
    h = holm(pv)
    met = "accuracy" if t == "task3" else "balanced accuracy"
    md = [f"\nPaired tests ({met}, mean over 5 models; sign-flip p, Holm within this table; CI = stratified bootstrap 95%):\n",
          "| contrast | n | difference | 95% CI | models up / down | p | Holm |", "|---|---|---|---|---|---|---|"]
    for key, r, n in rows:
        md.append(f"| {key} | {n} | {r['diff']:+.3f} | [{r['ci95'][0]:+.3f}, {r['ci95'][1]:+.3f}] | "
                  f"{r['models_positive']} / {r['models_negative']} | {r['p_sign_flip']:.3f} | "
                  f"{'significant' if h[key]['reject'] else 'n.s.'} |")
    res.setdefault("tests", {})[f"{t}|{sname}"] = {k: {**r, "n": n, "holm_reject": h[k]["reject"]} for k, r, n in rows}
    return md


def _slug(s: str) -> str:
    return "".join(ch if ch.isalnum() else "_" for ch in s.split(":")[0].split("(")[0].strip().lower()).strip("_")


def _write_conf(p: Path, rows: list, cols: list, mat: list) -> None:
    p.write_text("gold\\pred," + ",".join(cols) + "\n" + "".join(f"{r}," + ",".join(map(str, row)) + "\n" for r, row in zip(rows, mat)),
                 encoding="utf-8")


def _tex_escape(s: str) -> str:
    return s.replace("_", r"\_").replace("%", r"\%").replace("&", r"\&")


def _write_tex(p: Path, t: str, sname: str, conds: list, tab: dict, metric: str) -> None:
    lab = "Acc." if t == "task3" else "BA"
    L = [r"% GENERATED by scripts/recon/analysis/summarize_all223.py -- " + BANNER, r"\begin{table}[t]\centering\small",
         r"\caption{" + _tex_escape(f"{t.replace('task', 'Task ')}, {sname}: {lab} per model (invalid = wrong).") + "}",
         r"\begin{tabular}{l" + "c" * (len(MODEL_ORDER) + 1) + "}", r"\toprule",
         "Condition & " + " & ".join(_tex_escape(m) for m in MODEL_ORDER) + r" & Mean \\", r"\midrule"]
    for c in conds:
        vals = [tab.get(f"{c}|{m}", {}).get(metric) for m in MODEL_ORDER]
        cells = [f"{v:.2f}" if v is not None else "--" for v in vals]
        mean = f"{sum(vals) / len(vals):.2f}" if all(v is not None for v in vals) else "--"
        L.append(_tex_escape(COND_NAME[c]) + " & " + " & ".join(cells) + f" & {mean} " + r"\\")
    L += [r"\bottomrule", r"\end{tabular}", r"\end{table}"]
    p.write_text("\n".join(L) + "\n", encoding="utf-8")


def _write_fig(p: Path, t: str, sname: str, conds: list, tab: dict, metric: str) -> None:
    lab = "Accuracy" if t == "task3" else "Balanced accuracy"
    L = [r"% GENERATED by scripts/recon/analysis/summarize_all223.py -- " + BANNER, r"% needs \usepackage{pgfplots}",
         r"\begin{tikzpicture}\begin{axis}[ybar, bar width=4pt, width=\linewidth, height=5cm, ymin=0, ymax=1,",
         "  ylabel={" + lab + "}, symbolic x coords={" + ",".join(MODEL_ORDER) + "}, xtick=data,",
         r"  x tick label style={rotate=20, anchor=east, font=\scriptsize}, legend style={font=\scriptsize, at={(0.5,1.02)}, anchor=south, legend columns=3}]"]
    for c in conds:
        pts = " ".join(f"({m},{tab[f'{c}|{m}'][metric]:.3f})" for m in MODEL_ORDER
                       if tab.get(f"{c}|{m}", {}).get(metric) is not None)
        L.append(r"\addplot coordinates {" + pts + "};")
    L.append(r"\legend{" + ",".join(_tex_escape(COND_NAME[c]) for c in conds) + "}")
    L += [r"\end{axis}\end{tikzpicture}"]
    p.write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
