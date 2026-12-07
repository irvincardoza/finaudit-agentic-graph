"""Configs and plan for the frozen Task 3 TEST split on data/recon/reviewed_v1 (BA batch 2 imported).

Same model panel, condition ladder, templates, decoding and lenient-primary parsing as the AG2 matrix
(scripts/recon/experiments/make_ag2_matrix.py, track `t3t`), but the dataset is reviewed_v1 and the examples are the test
items the BA ACCEPTED. Items the BA escalated or rejected are listed and left out, never silently dropped.
Offline: writes configs/recon/experiments/t3_test/*.toml, PLAN.json and run_all.sh; makes no model call.

Run: PYTHONPATH=src uv run --no-sync python scripts/recon/experiments/make_t3_test_matrix.py [--conditions baseline rules ...]
"""
import argparse
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts" / "recon" / "experiments"))
import make_ag2_matrix as AG2  # noqa: E402  (reuses its panel, templates and config rewriting)
from finaudit.recon.datasets.store import load_dataset  # noqa: E402
from finaudit.recon.experiments.config import load_config  # noqa: E402
from finaudit.recon.experiments.method_runner import build_method_plan  # noqa: E402

DS = "reviewed_v1"
OUT = ROOT / "configs" / "recon" / "experiments" / "t3_test"
COND_ORDER = ["baseline", "rules", "ag2_t3", "ag2_t3_flat", "ag2_t3_shuf"]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--conditions", nargs="+", default=COND_ORDER + ["probe_identity"])
    ap.add_argument("--models", nargs="+", default=AG2.MODELS)
    a = ap.parse_args()
    ds = load_dataset(ROOT / "data" / "recon" / DS)
    split = json.loads((ROOT / "data" / "recon" / DS / "SPLIT.json").read_text())
    ids = [i for i in split["test_t3"] if ds.examples[i].review_status.value == "accepted"]
    left_out = {i: ds.examples[i].review_status.value for i in split["test_t3"] if i not in ids}
    print(f"test items accepted by the BA: {len(ids)}; left out: {left_out}")
    AG2.MODE[DS] = "formal"
    OUT.mkdir(parents=True, exist_ok=True)
    conds = {**AG2.T3, **AG2.PROBE}
    rows = []
    for slug in a.models:
        extractor_dir = None
        for cond in [c for c in COND_ORDER + ["probe_identity"] if c in a.conditions]:
            tmpl, calls, reuse_of = conds[cond]
            src = AG2.source_cfg(slug, tmpl).read_text(encoding="utf-8")
            reuse = extractor_dir if reuse_of else None
            out = OUT / f"t3t__{slug}__{cond}.toml"
            out.write_text(AG2.rewrite(src, "t3t", slug, cond, tmpl, DS, "task3", len(ids) * calls, 1000.0, reuse, ids), encoding="utf-8", newline="\n")
            est0 = build_method_plan(load_config(out), ds, False, dry_run=False).estimate
            worst, expected = float(est0.get("cost_usd_worst_case_no_retries") or 0), float(est0.get("cost_usd_expected") or 0)
            cap = max(0.03, math.ceil(worst * 1.05 * 100) / 100)
            stop = max(0.03, math.ceil(min(worst * 1.05, AG2.CAP_X_EXPECTED * expected) * 100) / 100)
            out.write_text(AG2.rewrite(src, "t3t", slug, cond, tmpl, DS, "task3", len(ids) * calls, cap, reuse, ids), encoding="utf-8", newline="\n")
            cfg = load_config(out)
            plan = build_method_plan(cfg, ds, False, dry_run=False)
            run_dir = AG2.run_dir_of(out, plan.plan_id)
            if cond == "ag2_t3":
                extractor_dir = run_dir
            rows.append({"profile": slug, "condition": cond, "config": out.relative_to(ROOT).as_posix(), "model": cfg.model.model,
                         "n_examples": len(plan.examples), "max_requests": cfg.max_requests, "cost_expected": plan.estimate.get("cost_usd_expected"),
                         "cost_worst": plan.estimate.get("cost_usd_worst_case_no_retries"), "max_cost_usd": cfg.max_cost_usd,
                         "stop_at_usd": stop, "plan_id": plan.plan_id, "mode": cfg.mode, "reuse_extraction_run": reuse, "run_dir": run_dir})
    (OUT / "PLAN.json").write_text(json.dumps({"dataset": DS, "test_ids": ids, "left_out": left_out, "runs": rows}, indent=2), encoding="utf-8")
    lines = ["#!/usr/bin/env bash", "# PAID: runs every Task 3 TEST config live with its plan id. Run only after the plan ids are approved.",
             "# Order matters: a model's ag2_t3 run must finish before its ag2_t3_flat / ag2_t3_shuf runs (they reuse its extraction).",
             "set -u", "export PYTHONPATH=src", 'PY="${PY:-.venv/bin/python}"', 'ONLY="${1:-}"']
    for r in rows:
        lines.append(f'[ -z "$ONLY" ] || [ "$ONLY" = "{r["profile"]}" ] && {{ $PY -m afbrecon run {r["config"]} --live --confirm-plan {r["plan_id"]} '
                     f'--stop-at-usd {r["stop_at_usd"]} || echo "FAILED {r["config"]}"; }}')
    (OUT / "run_all.sh").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    tot = lambda k, f=lambda r: True: sum((r[k] or 0) for r in rows if f(r))  # noqa: E731
    print(f"{len(rows)} configs | expected ${tot('cost_expected'):.2f} | worst ${tot('cost_worst'):.2f} | runtime stops ${tot('stop_at_usd'):.2f}")
    for c in a.conditions:
        print(f"  {c:16} expected ${tot('cost_expected', lambda r, c=c: r['condition'] == c):.3f}  worst ${tot('cost_worst', lambda r, c=c: r['condition'] == c):.3f}")
    for m in a.models:
        print(f"  {m:20} expected ${tot('cost_expected', lambda r, m=m: r['profile'] == m):.3f}")


if __name__ == "__main__":
    main()
