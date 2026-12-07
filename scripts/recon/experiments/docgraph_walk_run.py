"""Run the graph-walking agents (src/finaudit/recon/docgraph/walk.py) on Task 1 or Task 2 examples.

Free plan, no calls:  PYTHONPATH=src uv run --no-sync python scripts/recon/experiments/docgraph_walk_run.py CONFIG
Paid (approval):      ... CONFIG --live --confirm-plan <PLAN ID printed by the free plan>

CONFIG (toml): [run] dataset_dir, task, example_ids, max_cost_usd, source ("original", default: the case's `_orig`/
`_filing` source; or "input_evidence": the filing the input was quoted from, via its input_source evidence); model blocks [planner], [explorer], [judge],
[critic] (ModelConfig keys + prompt_per_mtok, completion_per_mtok). Writes runs/docgraph_walk/<config>_<plan>/
records.jsonl (one full trace per example: plan, every explorer step with its thought, notebook, dropped notes,
challenges, draft and final answer, tokens and cost per role) and RESULTS.md. A missing cost stops the run.
"""
from __future__ import annotations

import argparse
import json
import sys
import tomllib
from collections import Counter
from pathlib import Path

from finaudit.recon.docgraph import walk as W
from finaudit.recon.docgraph.build import build_docgraph, input_source_for, original_source, seed_nodes
from finaudit.recon.util import hash_obj, load_dotenv

ROLES = ("planner", "explorer", "judge", "critic")
# generous calls and tokens per case for the worst-case estimate: (calls, prompt tokens, completion tokens)
EST = {"planner": (1, 9000, 800), "explorer": (W.MAX_SUBQ * W.MAX_STEPS + W.MAX_CHALLENGES * W.MAX_FOLLOW_STEPS, 6000, 250),
       "judge": (2, 9000, 900), "critic": (1, 7000, 400)}


def model_cfg(block: dict):
    from finaudit.recon.models.openrouter import ModelConfig
    return ModelConfig(**{k: v for k, v in block.items() if k not in ("prompt_per_mtok", "completion_per_mtok")})


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("config")
    ap.add_argument("--live", action="store_true")
    ap.add_argument("--confirm-plan")
    a = ap.parse_args()
    cfg = tomllib.load(open(a.config, "rb"))
    run, task = cfg["run"], cfg["run"]["task"]
    d = run["dataset_dir"]
    rows = [json.loads(l) for l in open(Path(d) / "task_examples.jsonl")]
    rows = [r for r in rows if r["task"] == task and (not run.get("example_ids") or r["example_id"] in run["example_ids"])]
    worst = sum(len(rows) * n * (pin * cfg[role]["prompt_per_mtok"] + pout * cfg[role]["completion_per_mtok"]) / 1e6
                for role, (n, pin, pout) in EST.items())
    for r in rows:  # fail before any paid call if a case has no usable original filing
        (input_source_for(d, r) if run.get("source") == "input_evidence" else original_source(d, r["case_id"]))
    plan = hash_obj({"cfg": cfg, "ids": [r["example_id"] for r in rows],
                     "prompts": [W.PLANNER, W.EXPLORER, W.JUDGE, W.CRITIC],
                     "limits": [W.MAX_SUBQ, W.MAX_STEPS, W.MAX_FOLLOW_STEPS, W.MAX_CHALLENGES]})[:16]
    print(f"graph-walking agents | {task}: {len(rows)} examples | " + " | ".join(f"{r} {cfg[r]['model']}" for r in ROLES))
    print(f"worst-case cost: ${worst:.2f}; cap ${run['max_cost_usd']}")
    print("PLAN ID:", plan)
    if not a.live:
        return 0
    if a.confirm_plan != plan:
        print(f"--confirm-plan must equal {plan}")
        return 2
    load_dotenv(".env")
    from finaudit.recon.models.openrouter import OpenRouterClient
    client = OpenRouterClient(cache_dir="runs/docgraph_walk_cache")
    models = {r: model_cfg(cfg[r]) for r in ROLES}
    spent = {"usd": 0.0}
    usage: dict[str, dict] = {}

    def ask(role: str, prompt: str) -> str:
        resp = client.complete(prompt, models[role])
        if resp.cost_usd is None and not resp.from_cache:
            raise SystemExit("a call returned no cost; stopping (never treated as zero)")
        u = usage.setdefault(role, {"calls": 0, "prompt_tokens": 0, "completion_tokens": 0, "cost_usd": 0.0})
        u["calls"] += 1
        u["prompt_tokens"] += int((resp.usage or {}).get("prompt_tokens") or 0)
        u["completion_tokens"] += int((resp.usage or {}).get("completion_tokens") or 0)
        u["cost_usd"] += resp.cost_usd or 0.0
        spent["usd"] += resp.cost_usd or 0.0
        if spent["usd"] > run["max_cost_usd"]:
            raise SystemExit(f"cost cap reached (${spent['usd']:.4f})")
        return resp.text or ""

    out_dir = Path("runs/docgraph_walk") / f"{Path(a.config).stem}_{plan}"
    out_dir.mkdir(parents=True, exist_ok=True)
    vk = W.VERDICT_KEY[task]
    recs = []
    with open(out_dir / "records.jsonl", "w") as f:
        for r in rows:
            usage.clear()
            if run.get("source") == "input_evidence":
                sid, txt = input_source_for(d, r)
                g = build_docgraph(txt, sid, input_source=True)
            else:
                sid, txt = original_source(d, r["case_id"])
                g = build_docgraph(txt, sid)
            res = W.run_walk(task, r["inputs"], g, seed_nodes(g, r["inputs"]), ask)
            pred = (res["final"] or {}).get(vk)
            rec = {"example_id": r["example_id"], "gold": r["gold_label"], "pred": pred, "source_id": sid, **res,
                   "usage": {k: dict(v) for k, v in usage.items()}}
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            f.flush()
            recs.append(rec)
            print(f"{r['example_id']}: gold {r['gold_label']} pred {pred} notes {len(res['notebook'])} "
                  f"dropped {len(res['dropped_notes'])} read {len(res['read'])}")
    n = len(recs)
    pos = [x for x in recs if x["gold"] is True]
    neg = [x for x in recs if x["gold"] is False]
    tp, tn = sum(x["pred"] is True for x in pos), sum(x["pred"] is False for x in neg)
    depth = Counter("search jump" if v is None else f"layer {v}" for x in recs for nt in x["notebook"]
                    for v in nt["layers"].values())
    lines = [f"# Graph-walking agents: {Path(a.config).stem}", "", f"Plan {plan}. Reported cost ${spent['usd']:.4f}.", "",
             f"- examples {n}; invalid final answers {sum(x['pred'] is None for x in recs)} (counted as wrong)",
             f"- correct {tp + tn}/{n}; positives caught {tp}/{len(pos)}; negatives correct {tn}/{len(neg)}",
             f"- mean verified notes {sum(len(x['notebook']) for x in recs) / n:.1f}; "
             f"mean dropped notes {sum(len(x['dropped_notes']) for x in recs) / n:.1f}; "
             f"mean nodes read {sum(len(x['read']) for x in recs) / n:.1f}",
             f"- mean input tokens per case {sum(v['prompt_tokens'] for x in recs for v in x['usage'].values()) / n:,.0f}",
             "- where cited evidence sat: " + ", ".join(f"{k} {v}" for k, v in sorted(depth.items())), "",
             "| example | gold | pred | notes | dropped | read | input tokens | cost $ |", "|---|---|---|---|---|---|---|---|"]
    for x in recs:
        lines.append(f"| {x['example_id']} | {x['gold']} | {x['pred']} | {len(x['notebook'])} | {len(x['dropped_notes'])} | "
                     f"{len(x['read'])} | {sum(v['prompt_tokens'] for v in x['usage'].values()):,} | "
                     f"{sum(v['cost_usd'] for v in x['usage'].values()):.4f} |")
    (out_dir / "RESULTS.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:9]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
