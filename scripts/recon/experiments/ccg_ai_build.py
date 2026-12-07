"""Agent 1 (builder): build AI Claim-Check graphs for Task 1 or Task 2 examples (task from the config) and save them for the judge (method t1s_ccg_ai).

Free plan (no calls):   PYTHONPATH=src uv run --no-sync python scripts/recon/experiments/ccg_ai_build.py CONFIG
PAID (needs approval):  ... CONFIG --live --confirm-plan <id printed by the free plan>

CONFIG is any run config: its dataset, example_ids, [model], [pricing] and [limits].max_cost_usd are used.
Output: docs/recon/reports/results/ccg_ai/graphs.jsonl (one graph per example, keyed by a hash of the inputs, with every AI call
and every dropped item), which the judge reads. No labels are shown to the builder.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from finaudit.recon.ccg import ai_build
from finaudit.recon.ccg.render import to_text
from finaudit.recon.experiments.config import load_config
from finaudit.recon.util import hash_obj, load_dotenv

OUT = Path("docs/recon/reports/results/ccg_ai/graphs.jsonl")
CALLS_PER_EXAMPLE = 4
EST_PROMPT_TOK, EST_OUT_TOK = 700, 600  # per call, generous


def input_key(inputs: dict) -> str:
    return hash_obj(inputs)[:16]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("config")
    ap.add_argument("--live", action="store_true")
    ap.add_argument("--confirm-plan")
    a = ap.parse_args()
    cfg = load_config(a.config)
    rows = [json.loads(l) for l in open(Path(cfg.dataset_dir) / "task_examples.jsonl")]
    task = cfg.tasks[0]
    rows = [r for r in rows if r["task"] == task and (not cfg.example_ids or r["example_id"] in cfg.example_ids)]
    if task == "task1":
        templates, build, calls = [ai_build.P_STATEMENTS, ai_build.P_LINES, ai_build.P_REASONS, ai_build.P_LINKS], ai_build.build_task1_ai, 4
    else:
        templates, build, calls = [ai_build.P2_CLAIMS, ai_build.P2_REASONS, ai_build.P2_ANSWERS], ai_build.build_task2_ai, 3
    plan_id = hash_obj({"model": cfg.model.public_dict(), "inputs": [input_key(r["inputs"]) for r in rows],
                        "templates": templates})[:16]
    n_calls = calls * len(rows)
    pr = cfg.pricing or {}
    est = n_calls * (EST_PROMPT_TOK * pr.get("prompt_per_mtok", 0) + EST_OUT_TOK * pr.get("completion_per_mtok", 0)) / 1e6
    cap = cfg.max_cost_usd
    print(f"builder model: {cfg.model.model}   examples: {len(rows)}   AI calls: {n_calls}")
    print(f"estimated cost: ${est:.4f}   cap: ${cap}")
    print("PLAN ID:", plan_id)
    if not a.live:
        print(f"\nTo build live (PAID; needs explicit approval):\n  ... {a.config} --live --confirm-plan {plan_id}")
        return 0
    if a.confirm_plan != plan_id:
        print(f"--confirm-plan must equal {plan_id}")
        return 2
    load_dotenv(".env")
    from finaudit.recon.models.openrouter import OpenRouterClient
    client = OpenRouterClient(cache_dir="runs/ccg_ai_cache")
    spent = 0.0
    done = {json.loads(l)["key"] for l in open(OUT)} if OUT.exists() else set()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "a") as f:
        for r in rows:
            key = input_key(r["inputs"])
            if key in done:
                continue

            def ask(prompt: str) -> str:
                nonlocal spent
                resp = client.complete(prompt, cfg.model)
                if resp.cost_usd is None and not resp.from_cache:
                    raise SystemExit("cost unknown for a call; stopping (a missing cost is never treated as zero)")
                spent += resp.cost_usd or 0.0
                if cap is not None and spent > cap:
                    raise SystemExit(f"cost cap ${cap} reached (${spent:.4f}); stopping")
                return resp.text or ""

            g = build(r["inputs"], ask)
            rec = {"key": key, "example_id": r["example_id"], "builder_model": cfg.model.model, "plan_id": plan_id,
                   "graph": ai_build.graph_to_json(g), "calls": g.calls, "rendered": to_text(g)}
            f.write(json.dumps(rec) + "\n")
            f.flush()
            print(f"{r['example_id']}: {len(g.nodes)} nodes, {len(g.edges)} edges, {len(g.dropped)} dropped")
    print(f"done; reported cost ${spent:.4f}; graphs in {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
