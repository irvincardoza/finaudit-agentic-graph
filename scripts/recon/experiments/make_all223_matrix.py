"""Configs and plan for the combined run on data/recon/reviewed_v2 (223 examples: reviewed_v1 + batch 3).

One run per model x task x condition over ALL eligible examples of that task, so every condition sees the same items:
  * eligible = reviewed_v1 items the BA accepted (accept or revise) + every batch 3 item (BA-1 sourcing labels, unreviewed).
    Items the BA rejected or escalated are left out and listed in PLAN.json.
  * Task 3: baseline, rules, t3_guided_v1 (improved prompt), ag2_t3 (graph), ag2_t3_guided (graph + improved prompt;
    reuses the same model's ag2_t3 index, so it must run after it).
  * Tasks 1 and 2: baseline, rules, t1_guided_v1 / t2_guided_v1 (improved prompt) on every eligible item (passage-only track),
    and ag2 (graph) and ag2_guided (graph + improved prompt; reuses the same model's ag2 index) on the eligible items whose
    input was cut from an original filing with an ok, audited <dataset>/ag2_spine.jsonl row. The graph pair is the T1-X / T2-X
    cross-section track: bannered, reported separately, never pooled with passage-only results (AGENTS.md rule 3).
mode = "development" because batch 3 labels are not yet confirmed: every record says whether its gold came from a
reviewed decision ("reviewed_gold") or BA-1's sourcing label ("UNREVIEWED_proposed"), and reports split them
(SPLIT.json: dev / test_t3 / test_t3_b3 / test_t1_b3 / test_t2_b3). Same panel templates, decoding and lenient-primary
parsing as the AG2 matrix. Offline: writes configs/recon/experiments/all223/*.toml, PLAN.json and run_all.sh; no model call.

Reasoning is pinned OFF (effort "none") for gpt-6-luna and claude-haiku-5.5: both reason by default (catalog default effort
medium), which the runner's reasoning guard holds on; DeepSeek runs with reasoning disabled too (docs/recon/paper/MODEL_PANEL.md:
"pin the reasoning effort explicitly for every model").

Run: PYTHONPATH=src uv run --no-sync python scripts/recon/experiments/make_all223_matrix.py [--only-models m ...]
  --only-models rewrites ONLY those profiles' configs, replaces their rows in PLAN.json and writes run_<profile>.sh;
  nothing else is touched (safe while other profiles are running from run_all.sh).
"""
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts" / "recon" / "experiments"))
import make_ag2_matrix as AG2  # noqa: E402
from finaudit.recon.datasets.store import load_dataset  # noqa: E402
from finaudit.recon.experiments.config import load_config  # noqa: E402
from finaudit.recon.experiments.method_runner import build_method_plan  # noqa: E402

DS = "reviewed_v2"
OUT = ROOT / "configs" / "recon" / "experiments" / "all223"
MODELS = ["deepseek-v4-flash", "llama-4-scout", "qwen3-32b", "gpt-6-luna", "claude-haiku-5.5"]
REASONING = {"gpt-6-luna": 'effort = "none"', "claude-haiku-5.5": 'effort = "none"'}   # pinned OFF (see docstring)


def pin_reasoning(text: str, slug: str) -> str:
    if slug not in REASONING:
        return text
    if "[model.reasoning]" in text:
        raise SystemExit(f"{slug}: source config already has [model.reasoning]; review before pinning")
    out, n = re.subn(r"^\[model\.provider\]$", f"[model.reasoning]\n{REASONING[slug]}\n[model.provider]", text, count=1, flags=re.M)
    assert n == 1, slug
    return out
# condition -> (source template, calls per example, reuses-index-of, prompt method set under [experiment])
CONDS = {
    "task3": {"baseline": ("baseline", 1, None, None), "rules": ("rules", 1, None, None),
              "t3_guided_v1": ("baseline", 1, None, "t3_guided_v1"), "ag2_t3": ("rules", 3, None, None),
              "ag2_t3_guided": ("rules", 1, "ag2_t3", None)},
    "task1": {"baseline": ("baseline", 1, None, None), "rules": ("rules", 1, None, None),
              "t1_guided_v1": ("baseline", 1, None, "t1_guided_v1"), "ag2": ("rules", 3, None, None),
              "ag2_guided": ("rules", 1, "ag2", None)},
    "task2": {"baseline": ("baseline", 1, None, None), "rules": ("rules", 1, None, None),
              "t2_guided_v1": ("baseline", 1, None, "t2_guided_v1"), "ag2": ("rules", 3, None, None),
              "ag2_guided": ("rules", 1, "ag2", None)},
}
GRAPH_DOC = ("ag2", "ag2_guided")   # Tasks 1-2 graph conditions: only items with an ok ag2 spine row


def spine_ok_ids() -> set[str]:
    p = ROOT / "data" / "recon" / DS / "ag2_spine.jsonl"
    if not p.is_file():
        raise SystemExit(f"{p} missing: build doc_context.jsonl and ag2_spine.jsonl for {DS} first")
    rows = [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]
    return {r["example_id"] for r in rows if r.get("status") == "ok" and r.get("audit", {}).get("ok")}


def main() -> None:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--only-models", nargs="+")
    only = ap.parse_args().only_models
    ds = load_dataset(ROOT / "data" / "recon" / DS)
    split = json.loads((ROOT / "data" / "recon" / DS / "SPLIT.json").read_text())
    b3 = set(split["test_t3_b3"] + split["test_t1_b3"] + split["test_t2_b3"])
    ids, left_out = {}, {}
    for task in CONDS:
        ids[task] = sorted(e.example_id for e in ds.examples.values()
                           if e.task == task and (e.example_id in b3 or e.review_status.value == "accepted"))
        left_out[task] = {e.example_id: e.review_status.value for e in ds.examples.values()
                          if e.task == task and e.example_id not in ids[task]}
    spine = spine_ok_ids()
    graph_ids = {t: [i for i in ids[t] if i in spine] for t in ("task1", "task2")}
    for task in CONDS:
        print(f"{task}: {len(ids[task])} eligible ({sum(i in b3 for i in ids[task])} batch 3); left out {len(left_out[task])}")
    print("graph (ag2, ag2_guided) items:", {t: len(v) for t, v in graph_ids.items()})
    AG2.MODE[DS] = "development"
    OUT.mkdir(parents=True, exist_ok=True)
    if not only:
        for old in OUT.glob("*.toml"):
            old.unlink()
    rows = []
    for slug in (only or MODELS):
        for task, conds in CONDS.items():
            index_dir = None
            for cond, (tmpl, calls, reuse_of, prompt_method) in conds.items():
                src = AG2.source_cfg(slug, tmpl).read_text(encoding="utf-8")
                pipe = cond if prompt_method is None else tmpl
                reuse = index_dir if reuse_of else None
                out = OUT / f"a223__{task}__{slug}__{cond}.toml"

                def render(cap: float) -> str:
                    use = graph_ids[task] if cond in GRAPH_DOC and task in graph_ids else ids[task]
                    t = AG2.rewrite(src, f"a223_{task}", slug, pipe, tmpl, DS, task, len(use) * calls, cap, reuse, use)
                    t = re.sub(r'^name = ".*"$', f'name = "a223_{task}_{slug}__{cond}"', t, count=1, flags=re.M)
                    if prompt_method:
                        t = re.sub(r"^(tasks = \[.*\])$", lambda m: m.group(1) + f'\nmethod = "{prompt_method}"', t, count=1, flags=re.M)
                    t = pin_reasoning(t, slug)
                    return re.sub(r"^# GENERATED.*$", f"# GENERATED by scripts/recon/experiments/make_all223_matrix.py: {slug} x {task} x {cond} on {DS}.",
                                  t, count=1, flags=re.M)

                out.write_text(render(1000.0), encoding="utf-8", newline="\n")
                est0 = build_method_plan(load_config(out), ds, True, dry_run=False).estimate
                worst, expected = float(est0.get("cost_usd_worst_case_no_retries") or 0), float(est0.get("cost_usd_expected") or 0)
                cap = max(0.03, math.ceil(worst * 1.05 * 100) / 100)
                stop = max(0.03, math.ceil(min(worst * 1.05, AG2.CAP_X_EXPECTED * expected) * 100) / 100)
                out.write_text(render(cap), encoding="utf-8", newline="\n")
                cfg = load_config(out)
                plan = build_method_plan(cfg, ds, True, dry_run=False)
                run_dir = AG2.run_dir_of(out, plan.plan_id)
                if cond in ("ag2_t3", "ag2"):
                    index_dir = run_dir
                rows.append({"profile": slug, "task": task, "condition": cond, "config": out.relative_to(ROOT).as_posix(),
                             "model": cfg.model.model, "n_examples": len(plan.examples), "max_requests": cfg.max_requests,
                             "cost_expected": plan.estimate.get("cost_usd_expected"), "cost_worst": plan.estimate.get("cost_usd_worst_case_no_retries"),
                             "max_cost_usd": cfg.max_cost_usd, "stop_at_usd": stop, "plan_id": plan.plan_id, "mode": cfg.mode,
                             "reuse_extraction_run": reuse, "run_dir": run_dir})
    if only:
        old = json.loads((OUT / "PLAN.json").read_text())
        rows = [r for r in old["runs"] if r["profile"] not in only] + rows
        rows.sort(key=lambda r: MODELS.index(r["profile"]))
    (OUT / "PLAN.json").write_text(json.dumps({"dataset": DS, "ids": ids, "graph_ids": graph_ids, "left_out": left_out, "runs": rows},
                                              indent=2), encoding="utf-8")
    lines = ["#!/usr/bin/env bash", "# PAID: runs every all223 config live with its plan id. Run only after the plan ids are approved.",
             "# Development mode (--allow-unreviewed-dev): batch 3 labels are BA-1's sourcing labels until review-import.",
             "# Order matters: a model's ag2_t3 / ag2 run must finish before its ag2_t3_guided / ag2_guided run (it reuses the index).",
             "set -u", "export PYTHONPATH=src", 'PY="${PY:-.venv/bin/python}"', 'ONLY="${1:-}"']
    for r in rows:
        lines.append(f'[ -z "$ONLY" ] || [ "$ONLY" = "{r["profile"]}" ] && {{ $PY -m afbrecon run {r["config"]} --live --allow-unreviewed-dev '
                     f'--confirm-plan {r["plan_id"]} --stop-at-usd {r["stop_at_usd"]} || echo "FAILED {r["config"]}"; }}')
    if only:
        for m in only:
            sel = [x for x in lines if f'"{m}" ]' in x]
            (OUT / f"run_{m}.sh").write_text("\n".join(lines[:8] + sel) + "\n", encoding="utf-8", newline="\n")
    else:
        (OUT / "run_all.sh").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    tot = lambda k, f=lambda r: True: sum((r[k] or 0) for r in rows if f(r))  # noqa: E731
    print(f"{len(rows)} configs | expected ${tot('cost_expected'):.2f} | worst ${tot('cost_worst'):.2f} | runtime stops ${tot('stop_at_usd'):.2f}")
    for m in MODELS:
        print(f"  {m:18} expected ${tot('cost_expected', lambda r, m=m: r['profile'] == m):.3f}  worst ${tot('cost_worst', lambda r, m=m: r['profile'] == m):.3f}")


if __name__ == "__main__":
    main()
