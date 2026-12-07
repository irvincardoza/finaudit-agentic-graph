"""Run the agentic full-filing graph (protocol item 9) on Task 1 or Task 2 examples.

Free plan (no calls):  PYTHONPATH=src uv run --no-sync python scripts/recon/experiments/agent_run.py CONFIG
PAID (approval):       ... CONFIG --live --confirm-plan <id from the free plan>
Score + failure analysis (analyst calls are paid too, only on wrong answers): ... CONFIG --live --confirm-plan <id> --analyse

CONFIG (toml): [run] mode (agent | council | council_keyword | council_checklist | full_filing | no_graph), dataset_dir, task, example_ids,
threshold, max_rounds, min_rounds, max_cost_usd;
[judge], [extractor], [analyst]: model blocks (same keys as ModelConfig) each with prompt_per_mtok, completion_per_mtok.
Writes runs/agent/<name>_<plan>/records.jsonl (one transcript per example) and RESULTS.md.
"""
from __future__ import annotations

import argparse
import json
import sys
import tomllib
from pathlib import Path

from finaudit.recon.docgraph import agent as A
from finaudit.recon.docgraph.build import GRAPH_VERSION, build_docgraph, original_source, seed_nodes
from finaudit.recon.util import hash_obj, load_dotenv

EST = {"judge": (11000, 700), "critic": (10000, 500), "extractor": (4000, 300), "analyst": (4000, 400)}  # generous tokens per call


def model_cfg(block: dict):
    from finaudit.recon.models.openrouter import ModelConfig
    keep = {k: v for k, v in block.items() if k not in ("prompt_per_mtok", "completion_per_mtok")}
    return ModelConfig(**keep)


def _council_prompts():
    from finaudit.recon.docgraph import council as C
    return [C.JUDGE_COUNCIL_TAIL, C.CRITIC, C.ANALYST, C.CHECKS, C.CHECKLIST_TAIL, C.T2_READING]


def _tok(rec, key):
    return sum(v.get(key, 0) for role, v in (rec.get("usage") or {}).items() if role != "analyst")


def bal_acc(pairs):
    pos = [p == g for p, g in pairs if g is True]
    neg = [p == g for p, g in pairs if g is False]
    if not pos or not neg:
        return None
    return (sum(pos) / len(pos) + sum(neg) / len(neg)) / 2


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("config")
    ap.add_argument("--live", action="store_true")
    ap.add_argument("--confirm-plan")
    ap.add_argument("--analyse", action="store_true")
    a = ap.parse_args()
    cfg = tomllib.load(open(a.config, "rb"))
    run, task = cfg["run"], cfg["run"]["task"]
    d = run["dataset_dir"]
    rows = [json.loads(l) for l in open(Path(d) / "task_examples.jsonl")]
    rows = [r for r in rows if r["task"] == task and (not run.get("example_ids") or r["example_id"] in run["example_ids"])]
    rounds = run.get("max_rounds", 10)
    worst = 0.0
    mode = run.get("mode", "agent")
    if mode not in ("agent", "council", "council_keyword", "council_checklist", "full_filing", "no_graph"):
        raise SystemExit(f"unknown mode {mode}")
    single = mode in ("no_graph", "full_filing")
    council = mode in ("council", "council_keyword", "council_checklist")
    per_role = [("judge", 1 if single else rounds), ("extractor", 0 if single else (3 if council else 1) * (rounds - 1)),
                ("critic", rounds - 1 if council else 0), ("analyst", 1 if a.analyse else 0)]
    filing_chars = {}
    if mode == "full_filing":  # the real prompt size: the whole filing (about 3.5 characters per token, rounded up)
        for r in rows:
            filing_chars[r["example_id"]] = len(original_source(d, r["case_id"])[1])
    for role, n in per_role:
        if role in cfg:
            pin, pout = EST[role]
            if role == "judge" and mode == "full_filing":
                worst += sum((c / 3.0 + pin) * cfg[role]["prompt_per_mtok"] + pout * cfg[role]["completion_per_mtok"]
                             for c in filing_chars.values()) / 1e6
                continue
            worst += len(rows) * n * (pin * cfg[role]["prompt_per_mtok"] + pout * cfg[role]["completion_per_mtok"]) / 1e6
    plan = hash_obj({"cfg": cfg, "ids": [r["example_id"] for r in rows], "analyse": a.analyse, "graph": GRAPH_VERSION,
                     "prompts": [A.JUDGE_TAIL, A.JUDGE_TAIL_NOGRAPH, A.JUDGE_TAIL_FULL, A.EXTRACTOR, A.FAILURE, A.RULES]
                     + (_council_prompts() if council else [])})[:16]
    print("MODE: " + {"no_graph": "no-graph control (same judge, no filing evidence)",
                      "full_filing": "full-filing control (same judge, the WHOLE original filing in one prompt)",
                      "council": f"multi-agent council over the document graph ({GRAPH_VERSION})",
                      "council_keyword": "keyword-only council control (same agents, no graph edges)",
                      "council_checklist": f"council over the document graph ({GRAPH_VERSION}) with the red-flag checklist",
                      "agent": f"two-agent loop over the document graph ({GRAPH_VERSION})"}[mode])
    if filing_chars:
        print("filing sizes (characters): " + ", ".join(f"{k}: {v:,}" for k, v in filing_chars.items()))
    print(f"task {task}: {len(rows)} examples, {run.get('min_rounds', 2)} to {rounds} rounds, threshold {run.get('threshold', 0.8)}")
    print(" | ".join(f"{r} {cfg[r]['model']}" for r in ("judge", "critic", "extractor", "analyst") if r in cfg and (r != "analyst" or a.analyse)))
    print(f"worst-case cost (every case uses every round): ${worst:.3f}; cap ${run['max_cost_usd']}")
    print("PLAN ID:", plan)
    if not a.live:
        return 0
    if a.confirm_plan != plan:
        print(f"--confirm-plan must equal {plan}")
        return 2
    load_dotenv(".env")
    from finaudit.recon.models.openrouter import OpenRouterClient
    client = OpenRouterClient(cache_dir="runs/agent_cache")
    models = {role: model_cfg(cfg[role]) for role in ("judge", "critic", "extractor", "analyst") if role in cfg}
    spent = {"usd": 0.0}
    usage: dict[str, dict] = {}  # per example, per role: calls, reported tokens, cost (reset for every example)

    def ask(role: str, prompt: str) -> str:
        role = "extractor" if role.startswith("analyst_") else role
        resp = client.complete(prompt, models[role])
        if resp.cost_usd is None and not resp.from_cache:
            raise SystemExit("a call returned no cost; stopping (never treated as zero)")
        u = usage.setdefault(role, {"calls": 0, "prompt_tokens": 0, "completion_tokens": 0, "cost_usd": 0.0, "cached": 0})
        u["calls"] += 1
        u["prompt_tokens"] += int((resp.usage or {}).get("prompt_tokens") or 0)
        u["completion_tokens"] += int((resp.usage or {}).get("completion_tokens") or 0)
        u["cost_usd"] += resp.cost_usd or 0.0
        u["cached"] += int(bool(resp.from_cache))
        spent["usd"] += resp.cost_usd or 0.0
        if spent["usd"] > run["max_cost_usd"]:
            raise SystemExit(f"cost cap reached (${spent['usd']:.4f})")
        return resp.text or ""

    out_dir = Path("runs/agent") / f"{Path(a.config).stem}_{plan}"
    out_dir.mkdir(parents=True, exist_ok=True)
    vk = A.VERDICT_KEY[task]
    pairs, recs = [], []
    with open(out_dir / "records.jsonl", "w") as f:
        for r in rows:
            usage.clear()
            if council:
                from finaudit.recon.docgraph.council import run_council
                sid, txt = original_source(d, r["case_id"])
                g = build_docgraph(txt, sid)
                seeds = seed_nodes(g, r["inputs"])
                res = run_council(task, r["inputs"], g, seeds, ask, run.get("threshold", 0.8), rounds, run.get("min_rounds", 2),
                                  use_graph=(mode != "council_keyword"), checklist=(mode == "council_checklist"))
            elif mode == "full_filing":
                sid, txt = original_source(d, r["case_id"])
                seeds = []
                res = A.run_case_full(task, r["inputs"], txt, ask)
            elif mode == "no_graph":
                sid, seeds = None, []
                res = A.run_case_nograph(task, r["inputs"], ask)
            else:
                sid, txt = original_source(d, r["case_id"])
                g = build_docgraph(txt, sid)
                seeds = seed_nodes(g, r["inputs"])
                res = A.run_case(task, r["inputs"], g, seeds, ask, run.get("threshold", 0.8), rounds, run.get("min_rounds", 2))
            pred = (res["final"] or {}).get(vk)
            rec = {"example_id": r["example_id"], "gold": r["gold_label"], "pred": pred, "source_id": sid, "seeds": seeds,
                   "mode": mode, "graph_version": GRAPH_VERSION if mode in ("agent", "council", "council_keyword", "council_checklist") else None,
                   **res}
            if a.analyse and pred is not None and pred != r["gold_label"]:
                rec["failure_analysis"] = A.failure_analysis(task, res, r["gold_label"], ask)
            rec["usage"] = {k: dict(v) for k, v in usage.items()}
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            f.flush()
            pairs.append((pred, r["gold_label"]))
            recs.append(rec)
            print(f"{r['example_id']}: gold {r['gold_label']} pred {pred} rounds {res['n_rounds']} evidence {len(res['evidence_final'])}")
    ba = bal_acc([(p, g) for p, g in pairs if p is not None])
    invalid = sum(1 for p, _ in pairs if p is None)
    lines = [f"# Agentic full-filing graph: {Path(a.config).stem}", "",
             f"Track T1-X/T2-X (protocol item 9). Plan {plan}. Reported cost ${spent['usd']:.4f}.", "",
             f"- examples: {len(pairs)}, invalid final answers: {invalid} (counted as wrong below)",
             f"- balanced accuracy (valid only): {ba if ba is None else round(ba, 3)}",
             f"- accuracy (invalid = wrong): {sum(1 for p, g in pairs if p == g) / len(pairs):.3f}",
             f"- mean rounds: {sum(r['n_rounds'] for r in recs) / len(recs):.2f}",
             f"- mean evidence nodes at the end: {sum(len(r['evidence_final']) for r in recs) / len(recs):.1f}",
             f"- mean reported input tokens per case (all roles, failure analyst excluded): "
             f"{sum(_tok(r, 'prompt_tokens') for r in recs) / len(recs):,.0f}",
             f"- mean reported cost per case (failure analyst excluded): ${sum(_tok(r, 'cost_usd') for r in recs) / len(recs):.4f}", "",
             "| example | gold | pred | rounds | stop | evidence | input tokens | judge input tokens | cost $ | failure cause |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    for r in recs:
        stop = r["rounds"][-1].get("stop", "") if r["rounds"] else ""
        lines.append(f"| {r['example_id']} | {r['gold']} | {r['pred']} | {r['n_rounds']} | {stop} | {len(r['evidence_final'])} | "
                     f"{_tok(r, 'prompt_tokens'):,.0f} | {r['usage'].get('judge', {}).get('prompt_tokens', 0):,} | "
                     f"{_tok(r, 'cost_usd'):.4f} | {(r.get('failure_analysis') or {}).get('cause', '')} |")
    edges: dict[str, int] = {}
    for r in recs:
        for rd in r["rounds"]:
            for x in rd.get("added_detail") or []:
                edges[x["edge"]] = edges.get(x["edge"], 0) + 1
    if edges:
        lines += ["", "How added evidence was reached (edge type: nodes): "
                  + ", ".join(f"{k}: {v}" for k, v in sorted(edges.items(), key=lambda kv: -kv[1]))]
    (out_dir / "RESULTS.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:11]))
    print(f"written: {out_dir}/records.jsonl and RESULTS.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
