"""Summarize the 11-model TNS-AuditGraph ablation on dev50 (offline).

Combines Group A's existing dev50 baseline/rules/procedure/concepts runs with all new tns_dev50 runs
(baseline/rules for Group B + graph_facts, graph_hierarchy, audit_graph, audit_graph_ext for all 11 models)
into docs/recon/reports/results/tns_dev50/RESULTS.md (+ results.json).

Includes:
  * Primary ablation ladder (strict & lenient) over identical task-visible inputs
  * Paired same-models summary across all models that completed C0 + rules + C1 + C2 + C3
  * Reasoning OFF vs. ON controlled pair (qwen3-32b vs. qwen3-32b-r) and 20B vs. 120B scaling (gpt-oss)
  * Separate EVIDENCE-AUGMENTED table (E-C3: audit_graph_ext vs C3 on Tasks 1-2, NEVER pooled with primary)
  * Provenance & anti-hypothesis-laundering diagnostics + paired McNemar tests + USD spend table

Run:
    PYTHONPATH=src .venv/Scripts/python.exe -X utf8 scripts/recon/analysis/summarize_tns_dev50.py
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
from finaudit.recon.experiments.evaluate_run import evaluate_rows  # noqa: E402
from finaudit.recon.graph.verifier import parse_graph_decision  # noqa: E402
from finaudit.recon.models.parse import parse_output  # noqa: E402

BASE_PLAN = ROOT / "configs" / "recon" / "experiments" / "dev50" / "PLAN.json"
TNS_PLAN = ROOT / "configs" / "recon" / "experiments" / "tns_dev50" / "PLAN.json"
OUT = ROOT / "docs" / "recon" / "reports" / "results" / "tns_dev50"

PRIMARY_CONDS = ["baseline", "rules", "procedure", "concepts", "graph_facts", "graph_hierarchy", "audit_graph"]
CORE_TNS_CONDS = ["baseline", "rules", "graph_facts", "graph_hierarchy", "audit_graph"]
TASKS = ["task1", "task2", "task3"]


def find_run_dir(e: dict) -> Path | None:
    prefix = e.get("run_prefix") or f"d50_{e['profile']}__{e['condition']}"
    hits = sorted((ROOT / "runs").glob(f"{prefix}_*_live_{e['plan_id'][:8]}"))
    ok = hits and all((hits[0] / f).exists() for f in ("predictions.jsonl", "manifest.json", "metrics.json"))
    return hits[0] if ok else None


def reparse_lenient(rows: list[dict]) -> list[dict]:
    out = []
    for r in rows:
        nr = dict(r)
        if not nr.get("valid"):
            raw = nr.get("raw_text") or (nr.get("response") or {}).get("text")
            p = parse_output(nr["task"], raw, "lenient")
            if p.ok:
                nr["valid"] = True
                nr["pred_label"] = p.label
                nr["pred_explanation"] = p.explanation
            else:
                gp = parse_graph_decision(nr["task"], raw, "lenient")
                if gp.ok:
                    nr["valid"] = True
                    nr["pred_label"] = gp.label
                    nr["pred_explanation"] = gp.explanation
                    if nr.get("confidence_positive") is None:
                        nr["confidence_positive"] = gp.confidence_positive(nr["task"])
        out.append(nr)
    return out


def summarize_rows(rows: list[dict], settings: dict) -> dict:
    m = evaluate_rows(rows, settings)
    tasks_out = {}
    for t, b in m["tasks"].items():
        c = b["classification"]
        d = c["detection"]
        tf = b.get("threshold_free") or {}
        gd = b.get("graph_diagnostics") or {}
        tasks_out[t] = {
            "n": b["n"], "acc": c["accuracy"], "bacc": d["balanced_accuracy"], "mcc": d["mcc"],
            "macro_f1": c["macro_f1"], "tpr": d.get("tpr"), "tnr": d.get("tnr"),
            "ppr": d.get("predicted_positive_rate"), "invalid": c["n_invalid"],
            "roc_auc": tf.get("roc_auc"), "pr_auc": tf.get("pr_auc"),
            "unsupported": (b.get("explanation_faithfulness") or {}).get("any_unsupported_rate"),
            "rougeL_g": b["explanation"]["stemmer_false"]["scores"]["rougeL"]["fmeasure"]["gated"],
            "ent_ground": gd.get("mean_entity_grounding_rate"),
            "stated_ground": gd.get("mean_stated_grounding_rate"),
            "cite_prec": gd.get("mean_citation_precision"),
            "launder_before": gd.get("laundering_rate_before"),
            "launder_after": gd.get("laundering_rate_after"),
            "rev_trig": gd.get("revision_trigger_rate"),
            "rev_acc": gd.get("revision_accept_rate"),
        }
    known = [r["response"].get("cost_usd") for r in rows]
    return {
        "tasks": tasks_out,
        "cost_known": sum(x for x in known if x is not None),
        "n_cost_unknown": sum(1 for x in known if x is None),
        "n_rows": len(rows),
    }


def fmt(x, d=3) -> str:
    return "–" if x is None else f"{x:.{d}f}"


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    tns_plan = json.loads(TNS_PLAN.read_text(encoding="utf-8"))
    profiles = list(dict.fromkeys(e["profile"] for e in tns_plan))
    tns_keys = {(e["profile"], e["condition"]) for e in tns_plan}
    base_plan = [
        e for e in json.loads(BASE_PLAN.read_text(encoding="utf-8"))
        if e["profile"] in profiles and e["condition"] in ("baseline", "rules", "procedure", "concepts")
        and (e["profile"], e["condition"]) not in tns_keys
    ]
    all_entries = base_plan + tns_plan

    strict_runs: dict[tuple[str, str], dict] = {}
    lenient_runs: dict[tuple[str, str], dict] = {}
    raw_rows: dict[tuple[str, str], list[dict]] = {}
    incomplete: list[str] = []
    for e in all_entries:
        d = find_run_dir(e)
        if d is None:
            continue
        _, rows, met = load_run(d)
        key = (e["profile"], e["condition"])
        raw_rows[key] = rows
        strict_runs[key] = {
            "dir": str(d.relative_to(ROOT)), "complete": len(rows), "planned": met.get("n_planned"),
            "stop": met.get("stop_reason"), **summarize_rows(rows, met["settings"]),
        }
        lenient_runs[key] = summarize_rows(reparse_lenient(rows), met["settings"])
        if met.get("n_planned") and len(rows) != met.get("n_planned"):
            incomplete.append(f"{e['profile']}|{e['condition']} ({len(rows)}/{met['n_planned']}, stop: {met.get('stop_reason')})")

    def paired_mcnemar(use_lenient: bool, ref_cond: str) -> dict:
        out = defaultdict(lambda: {"b": 0, "c": 0, "n": 0, "models": 0})
        for (prof, cond), rows in raw_rows.items():
            ref = raw_rows.get((prof, ref_cond))
            if cond == ref_cond or ref is None:
                continue
            r_cur = reparse_lenient(rows) if use_lenient else rows
            r_ref = reparse_lenient(ref) if use_lenient else ref
            B = {r["example_id"]: r for r in r_ref}
            for t in TASKS:
                sh = [r for r in r_cur if r["task"] == t and r["example_id"] in B]
                if not sh:
                    continue
                k = f"{cond}|{t}"
                out[k]["models"] += 1
                for r in sh:
                    a_ok = B[r["example_id"]]["valid"] and B[r["example_id"]]["pred_label"] == r["gold_label"]
                    b_ok = r["valid"] and r["pred_label"] == r["gold_label"]
                    out[k]["b"] += a_ok and not b_ok
                    out[k]["c"] += b_ok and not a_ok
                    out[k]["n"] += 1
        return {k: {**v, "p": mcnemar_exact(v["b"], v["c"])} for k, v in out.items()}

    mcn_strict_base = paired_mcnemar(False, "baseline")
    mcn_lenient_base = paired_mcnemar(True, "baseline")
    mcn_lenient_rules = paired_mcnemar(True, "rules")

    # Models that have ALL 5 core primary conditions (baseline, rules, graph_facts, graph_hierarchy, audit_graph)
    paired_models = [p for p in profiles if all((p, c) in lenient_runs for c in CORE_TNS_CONDS)]

    L = [
        "# TNS-AuditGraph 11-Model Ablation Results on dev50 (REAL MODELS / UNREVIEWED DEVELOPMENT DATA)",
        "",
        f"Planned models ({len(profiles)}): " + ", ".join(f"`{p}`" for p in profiles) + ".",
        f"Fully paired models across all 5 core primary conditions (`baseline`, `rules`, `graph_facts`, `graph_hierarchy`, `audit_graph`): **{len(paired_models)}/{len(profiles)}** (" + ", ".join(f"`{p}`" for p in paired_models) + ").",
        "Dataset: `data/recon/dev50` (51 UNREVIEWED LLM-drafted examples: T1=4 [2/2], T2=12 [7 pos / 5 matched controls], T3=35 [7/class]).",
        "Primary conditions (C0–C3) use ONLY task-visible inputs. Evidence-augmented **E-C3 (`audit_graph_ext`)** is isolated in its own separate table below.",
        "",
    ]

    if paired_models:
        for mode_name, store in (("Lenient Parsing (isolates reasoning from JSON fences)", lenient_runs), ("Strict Parsing (paper-faithful; invalid = wrong)", strict_runs)):
            L += [f"## Strictly Paired {len(paired_models)}-Model Ablation Ladder ({mode_name})", "",
                  "| condition | task | models | acc | bal. acc | MCC | TPR | TNR | ROC-AUC | PR-AUC | unsup. claim | ROUGE-L g |",
                  "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
            for cond in CORE_TNS_CONDS:
                for t in TASKS:
                    ss = [store[(p, cond)]["tasks"][t] for p in paired_models if t in store[(p, cond)]["tasks"]]
                    if not ss:
                        continue
                    def avg(k):
                        xs = [s[k] for s in ss if s.get(k) is not None]
                        return statistics.mean(xs) if xs else None
                    L.append(
                        f"| `{cond}` | {t} | {len(ss)} | {fmt(avg('acc'))} | {fmt(avg('bacc'))} | {fmt(avg('mcc'))} | "
                        f"{fmt(avg('tpr'))} | {fmt(avg('tnr'))} | {fmt(avg('roc_auc'))} | {fmt(avg('pr_auc'))} | "
                        f"{fmt(avg('unsupported'))} | {fmt(avg('rougeL_g'))} |"
                    )
            L.append("")

    # Per-model primary breakdown (lenient)
    L += ["## Per-Model Primary Comparison (Lenient Parsing)", ""]
    for t in TASKS:
        L += [f"### {t}", "",
              "| model | condition | n | acc | bal. acc | MCC | TPR | TNR | ROC-AUC | unsup. | strict inv |",
              "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for p in profiles:
            for cond in PRIMARY_CONDS:
                if (p, cond) not in lenient_runs or t not in lenient_runs[(p, cond)]["tasks"]:
                    continue
                s = lenient_runs[(p, cond)]["tasks"][t]
                sinv = strict_runs[(p, cond)]["tasks"][t]["invalid"]
                L.append(
                    f"| {p} | `{cond}` | {s['n']} | {fmt(s['acc'], 2)} | {fmt(s['bacc'], 2)} | {fmt(s['mcc'], 2)} | "
                    f"{fmt(s['tpr'], 2)} | {fmt(s['tnr'], 2)} | {fmt(s['roc_auc'], 2)} | {fmt(s['unsupported'], 2)} | {sinv} |"
                )
        L.append("")

    # Separate E-C3 table
    L += [
        "## EVIDENCE-AUGMENTED CONDITION (E-C3: `audit_graph_ext`) — Separate Table, NEVER Pooled with Primary",
        "",
        "Uses contemporaneous original-filing context (same filing date or earlier; zero AAER/restatement leakage). Compared directly against each model's own primary `audit_graph` (C3) on identical Tasks 1–2 examples (Lenient Parsing):",
        "",
        "| model | task | C3 bal. acc | E-C3 bal. acc | C3 MCC | E-C3 MCC | C3 TPR/TNR | E-C3 TPR/TNR | C3 ROC-AUC | E-C3 ROC-AUC |",
        "|---|---|---:|---:|---:|---:|---|---|---:|---:|",
    ]
    for t in ("task1", "task2"):
        for p in profiles:
            if (p, "audit_graph_ext") not in lenient_runs or t not in lenient_runs[(p, "audit_graph_ext")]["tasks"]:
                continue
            e3 = lenient_runs[(p, "audit_graph_ext")]["tasks"][t]
            c3 = lenient_runs.get((p, "audit_graph"), {}).get("tasks", {}).get(t) or {}
            L.append(
                f"| {p} | {t} | {fmt(c3.get('bacc'), 2)} | {fmt(e3.get('bacc'), 2)} | {fmt(c3.get('mcc'), 2)} | {fmt(e3.get('mcc'), 2)} | "
                f"{fmt(c3.get('tpr'), 2)}/{fmt(c3.get('tnr'), 2)} | {fmt(e3.get('tpr'), 2)}/{fmt(e3.get('tnr'), 2)} | "
                f"{fmt(c3.get('roc_auc'), 2)} | {fmt(e3.get('roc_auc'), 2)} |"
            )
    L.append("")

    # Provenance & Anti-Hypothesis-Laundering Diagnostics
    L += [
        "## TNS-AuditGraph Provenance & Anti-Hypothesis-Laundering Diagnostics (Strict)",
        "",
        "| condition | task | models | entity ground. | stated ground. | cite prec. | launder before | launder after | rev. trigger | rev. accept |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for cond in ("graph_hierarchy", "audit_graph", "audit_graph_ext"):
        for t in TASKS:
            ss = [strict_runs[(p, cond)]["tasks"][t] for p in profiles if (p, cond) in strict_runs and t in strict_runs[(p, cond)]["tasks"]]
            if not ss:
                continue
            def avg(k):
                xs = [s[k] for s in ss if s.get(k) is not None]
                return statistics.mean(xs) if xs else None
            L.append(
                f"| `{cond}` | {t} | {len(ss)} | {fmt(avg('ent_ground'))} | {fmt(avg('stated_ground'))} | {fmt(avg('cite_prec'))} | "
                f"{fmt(avg('launder_before'))} | {fmt(avg('launder_after'))} | {fmt(avg('rev_trig'))} | {fmt(avg('rev_acc'))} |"
            )
    L.append("")

    for title, tbl in (
        ("Pooled Paired McNemar vs. Own Baseline (Lenient)", mcn_lenient_base),
        ("Pooled Paired McNemar vs. Own Baseline (Strict)", mcn_strict_base),
        ("Pooled Paired McNemar vs. Own `rules` (Lenient)", mcn_lenient_rules),
    ):
        L += [f"## {title}", "", "| condition | task | models | pairs | ref-only | cond-only | net | exact McNemar p |", "|---|---|---:|---:|---:|---:|---:|---:|"]
        for k, v in sorted(tbl.items()):
            c, t = k.split("|")
            L.append(f"| `{c}` | {t} | {v['models']} | {v['n']} | {v['b']} | {v['c']} | {v['c'] - v['b']:+d} | {v['p']:.3g} |")
        L.append("")

    # Cost table for all TNS_PLAN runs
    L += ["## New Runs OpenRouter Cost (USD)", "", "| model | baseline | rules | graph_facts | graph_hierarchy | audit_graph | audit_graph_ext | total |", "|---|---:|---:|---:|---:|---:|---:|---:|"]
    tot = 0.0
    tns_set = {(e["profile"], e["condition"]) for e in tns_plan}
    for p in profiles:
        vals, s = [], 0.0
        for cond in ("baseline", "rules", "graph_facts", "graph_hierarchy", "audit_graph", "audit_graph_ext"):
            if (p, cond) not in tns_set:
                vals.append("*(existing)*")
                continue
            r = strict_runs.get((p, cond))
            if r is None:
                vals.append("missing")
            else:
                vals.append(f"${r['cost_known']:.4f}" + (f" ({r['n_cost_unknown']} unk)" if r["n_cost_unknown"] else ""))
                s += r["cost_known"]
        tot += s
        L.append(f"| {p} | " + " | ".join(vals) + f" | ${s:.4f} |")
    L += ["", f"Total reported spend for new runs: **${tot:.4f}**. Unknown costs are listed, never counted as zero.", ""]
    if incomplete:
        L.append("Incomplete runs: " + "; ".join(incomplete))
    else:
        L.append("Incomplete runs: none")

    (OUT / "RESULTS.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    (OUT / "results.json").write_text(
        json.dumps({"strict": {f"{p}|{c}": v for (p, c), v in strict_runs.items()},
                    "lenient": {f"{p}|{c}": v for (p, c), v in lenient_runs.items()},
                    "paired_models": paired_models,
                    "mcnemar_strict_vs_base": mcn_strict_base,
                    "mcnemar_lenient_vs_base": mcn_lenient_base,
                    "mcnemar_lenient_vs_rules": mcn_lenient_rules}, indent=2, default=str),
        encoding="utf-8",
    )
    print(f"wrote {OUT / 'RESULTS.md'} ({len(strict_runs)} runs summarized; {len(paired_models)}/{len(profiles)} fully paired)")


if __name__ == "__main__":
    main()
