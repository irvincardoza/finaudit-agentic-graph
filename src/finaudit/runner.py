"""Run Tasks 1-3 over the auditor's reviewed examples, with a free plan first and a cost cap (see docs/tasks.md)."""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from pathlib import Path
from typing import Any

from .agents import walk as W
from .data import DEFAULT_DATASET, graph_source, load_examples
from .graph.build import build_docgraph
from .graph.seeds import seed_nodes
from .llm import Client
from .tasks.prompts import LABEL_KEY, render_prompt

ROLES = ("planner", "explorer", "judge", "critic")
# generous per-example worst case: (calls, prompt tokens, completion tokens)
EST = {"planner": (1, 9000, 800), "explorer": (W.MAX_SUBQ * W.MAX_STEPS + W.MAX_CHALLENGES * W.MAX_FOLLOW_STEPS, 6000, 250),
       "judge": (2, 9000, 900), "critic": (1, 7000, 400)}
EST_TASK3 = (1, 900, 300)


def plan_id(cfg: dict[str, Any], task: str, ids: list[str], extra: Any = None) -> str:
    blob = json.dumps({"cfg": cfg, "task": task, "ids": ids, "extra": extra,
                       "prompts": [W.PLANNER, W.EXPLORER, W.JUDGE, W.CRITIC]}, sort_keys=True, default=str)
    return hashlib.sha256(blob.encode()).hexdigest()[:16]


def worst_case_usd(cfg: dict[str, Any], task: str, n: int) -> float:
    m = cfg["models"]
    if task == "task3":
        c, pi, po = EST_TASK3
        return n * c * (pi * m["judge"]["prompt_per_mtok"] + po * m["judge"]["completion_per_mtok"]) / 1e6
    return sum(n * c * (pi * m[r]["prompt_per_mtok"] + po * m[r]["completion_per_mtok"]) / 1e6 for r, (c, pi, po) in EST.items())


def run_task(task: str, examples: list[dict[str, Any]], client: Client, out_dir: Path,
             dataset_dir: str | Path = DEFAULT_DATASET) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    key = LABEL_KEY[task]
    recs, skipped = [], []
    with open(out_dir / "records.jsonl", "w") as f:
        for ex in examples:
            client.reset_usage()
            if task == "task3":
                raw = client.ask("judge", render_prompt(task, ex["inputs"]))
                m = re.search(r"\{.*\}", raw, re.S)
                try:
                    pred = json.loads(m.group(0)).get(key) if m else None
                except json.JSONDecodeError:
                    pred = None
                rec = {"example_id": ex["example_id"], "gold": ex["gold_label"], "pred": pred, "raw": raw}
            else:
                try:
                    sid, txt = graph_source(dataset_dir, ex)
                    g = build_docgraph(txt, sid, input_source=True)
                except (FileNotFoundError, ValueError) as e:
                    skipped.append({"example_id": ex["example_id"], "why": str(e)[:200]})
                    continue
                res = W.run_walk(task, ex["inputs"], g, seed_nodes(g, ex["inputs"]), client.ask)
                rec = {"example_id": ex["example_id"], "gold": ex["gold_label"], "pred": (res["final"] or {}).get(key),
                       "source_id": sid, **res}
            rec["usage"] = client.snapshot()
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            f.flush()
            recs.append(rec)
            print(f"{ex['example_id']}: gold {rec['gold']} pred {rec['pred']}")
    (out_dir / "skipped.json").write_text(json.dumps(skipped, indent=1))
    summary = summarize(task, recs, skipped, client.spent)
    (out_dir / "RESULTS.md").write_text(summary)
    return {"records": recs, "skipped": skipped, "summary": summary}


def summarize(task: str, recs: list[dict[str, Any]], skipped: list[dict[str, Any]], spent: float) -> str:
    n = len(recs)
    ok = sum(r["pred"] == r["gold"] for r in recs)
    L = [f"# {task} run", "", f"Reported cost ${spent:.4f}. Examples run {n}; skipped {len(skipped)} (see skipped.json).", "",
         f"- correct {ok}/{n}; invalid answers {sum(r['pred'] is None for r in recs)} (counted as wrong)"]
    if task != "task3" and n:
        depth = Counter("search jump" if v is None else f"layer {v}" for r in recs for nt in r["notebook"] for v in nt["layers"].values())
        L += [f"- mean verified notes {sum(len(r['notebook']) for r in recs) / n:.1f}; mean dropped notes "
              f"{sum(len(r['dropped_notes']) for r in recs) / n:.1f}; mean nodes read {sum(len(r['read']) for r in recs) / n:.1f}",
              "- where cited evidence sat: " + ", ".join(f"{k} {v}" for k, v in sorted(depth.items()))]
    L += ["", "| example | gold | pred | input tokens | cost $ |", "|---|---|---|---|---|"]
    for r in recs:
        u = r["usage"].values()
        L.append(f"| {r['example_id']} | {r['gold']} | {r['pred']} | {sum(v['prompt_tokens'] for v in u):,.0f} | {sum(v['cost_usd'] for v in u):.4f} |")
    return "\n".join(L) + "\n"
