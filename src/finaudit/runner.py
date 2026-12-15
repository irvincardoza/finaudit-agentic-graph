"""Run Tasks 1-3 over the auditor's reviewed examples, with a free plan first and a cost cap (see docs/tasks.md).

`method` picks what answers each example: the graph walk (`walk`), the same walk cut down to one generic agent (`react`),
or a baseline with no walking (`passage`, `passage_rules`, `passage_guided`, `whole`, `bm25`, `dense`, `graph`; see baselines.py). `ablate` switches off parts of
the walk (agents/walk.py ABLATIONS). Every record carries its method, ablations, latency and the model's stated confidence."""
from __future__ import annotations

import hashlib
import json
import re
import time
from collections import Counter
from pathlib import Path
from typing import Any

from .agents import walk as W
from .data import gold_source, graph_source, load_examples
from .baselines import GRAPH_MAX_HOPS, METHODS, NEEDS_FILING, PASSAGE_ONLY, WHOLE_MAX_CHARS, build_prompt
from .graph.ablate import shuffled, without
from .graph.build import build_docgraph
from .graph.seeds import seed_nodes
from .llm import Client
from .tasks.prompts import LABEL_KEY

ROLES = ("planner", "explorer", "judge", "critic")
# generous per-example worst case: (calls, prompt tokens, completion tokens)
EST = {"planner": (1, 9000, 800), "explorer": (W.MAX_SUBQ * W.MAX_STEPS + W.MAX_CHALLENGES * W.MAX_FOLLOW_STEPS, 6000, 250),
       "judge": (2, 9000, 900), "critic": (1, 7000, 400)}
EST_TASK3 = (1, 900, 300)
EST_ONE_CALL = {"passage": (1, 1500, 400), "passage_rules": (1, 2200, 400), "passage_guided": (1, 2600, 500), "bm25": (1, 8000, 400), "dense": (1, 8000, 400), "graph": (1, 8000, 400),
                "whole": (1, WHOLE_MAX_CHARS // 4, 400)}   # (calls, prompt tokens, completion tokens) per example, worst case
REACT_ABLATE = frozenset({"no_planner", "no_critic", "no_codecheck"})


def plan_id(cfg: dict[str, Any], task: str, ids: list[str], extra: Any = None) -> str:
    """Fixed by everything that changes what the run does: models and prices, task, examples, prompts, and `extra`
    (method, ablations, number of runs, temperature, seed)."""
    blob = json.dumps({"cfg": cfg, "task": task, "ids": ids, "extra": extra,
                       "prompts": [W.PLANNER, W.EXPLORER, W.JUDGE, W.CRITIC]}, sort_keys=True, default=str)
    return hashlib.sha256(blob.encode()).hexdigest()[:16]


def worst_case_usd(cfg: dict[str, Any], task: str, n: int, method: str = "walk") -> float:
    m = cfg["models"]
    if task == "task3" and method not in PASSAGE_ONLY:
        method = "passage"
    if method in EST_ONE_CALL:
        c, pi, po = EST_ONE_CALL[method]
        return n * c * (pi * m["judge"]["prompt_per_mtok"] + po * m["judge"]["completion_per_mtok"]) / 1e6
    return sum(n * c * (pi * m[r]["prompt_per_mtok"] + po * m[r]["completion_per_mtok"]) / 1e6 for r, (c, pi, po) in EST.items())


def _parse(raw: str, key: str) -> dict[str, Any]:
    m = re.search(r"\{.*\}", raw, re.S)
    try:
        return json.loads(m.group(0)) if m else {}
    except json.JSONDecodeError:
        return {}


def run_task(task: str, examples: list[dict[str, Any]], client: Client, out_dir: Path,
             dataset_dir: str | Path | None = None, method: str = "walk", ablate: frozenset[str] | set[str] = frozenset(),
             seed: int = 0, embedder: Any = None, dense_cfg: dict[str, Any] | None = None) -> dict[str, Any]:
    if method not in METHODS:
        raise ValueError(f"unknown method {method!r}; choose from {METHODS}")
    if task == "task3":
        method = method if method in PASSAGE_ONLY else "passage"  # Task 3's input is not part of any filing
    ablate = frozenset(ablate) | (REACT_ABLATE if method == "react" else frozenset())
    if method == "dense" and embedder is None:
        from .dense import get_embedder
        embedder = get_embedder(dense_cfg)      # load the model once for the whole run, not once per example
    out_dir.mkdir(parents=True, exist_ok=True)
    key = LABEL_KEY[task]
    recs, skipped = [], []
    with open(out_dir / "records.jsonl", "w") as f:
        for ex in examples:
            client.reset_usage()
            t0 = time.time()
            base = {"example_id": ex["example_id"], "case_id": ex.get("case_id"), "gold": ex["gold_label"], "method": method,
                    "ablate": sorted(ablate), "gold_source": gold_source(ex)}
            g = None
            sid = txt = ""
            if method in NEEDS_FILING:
                try:
                    sid, txt = graph_source(ex.get("_dataset_dir") or dataset_dir, ex)
                    g = build_docgraph(txt, sid, input_source=True)
                except (FileNotFoundError, ValueError) as e:
                    skipped.append({"example_id": ex["example_id"], "why": str(e)[:200]})
                    continue
                base["source_id"] = sid
            if method in ("walk", "react"):
                res = W.run_walk(task, ex["inputs"], g, seed_nodes(g, ex["inputs"]), client.ask, ablate, seed)
                final = res["final"] or {}
                rec = {**base, "pred": final.get(key), "confidence": final.get("confidence"), **res}
            else:
                seeds = None
                if method == "graph":
                    seeds = seed_nodes(g, ex["inputs"])          # layer 0 comes from text matching, not from edges
                    if "shuffle_edges" in ablate:
                        g = shuffled(g, seed)
                    if "no_same_number" in ablate:
                        g = without(g, ("same_number",))
                hops = 0 if "anchors_only" in ablate else GRAPH_MAX_HOPS   # anchor-only control: layer 0 + BM25 fill
                prompt, extra = build_prompt(method, task, ex["inputs"], g, txt, embedder, dense_cfg, seeds=seeds, hops=hops)
                raw = client.ask("judge", prompt)
                parsed = _parse(raw, key)
                rec = {**base, "pred": parsed.get(key), "confidence": parsed.get("confidence"), "raw": raw, **extra}
            rec["latency_s"] = round(time.time() - t0, 2)
            rec["usage"] = client.snapshot()
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            f.flush()
            recs.append(rec)
            print(f"{ex['example_id']}: gold {rec['gold']} pred {rec['pred']}")
    (out_dir / "skipped.json").write_text(json.dumps(skipped, indent=1))
    summary = summarize(task, recs, skipped, client.spent, client.replayed, method, ablate)
    (out_dir / "RESULTS.md").write_text(summary)
    return {"records": recs, "skipped": skipped, "summary": summary}


def summarize(task: str, recs: list[dict[str, Any]], skipped: list[dict[str, Any]], spent: float, replayed: float = 0.0,
              method: str = "walk", ablate: frozenset[str] | set[str] = frozenset()) -> str:
    n = len(recs)
    ok = sum(r["pred"] == r["gold"] for r in recs)
    how = method + (f" with ablation {', '.join(sorted(ablate))}" if ablate and method in ("walk", "graph") else "")
    L = [f"# {task} run ({how})", "",
         f"Money spent ${spent:.4f}" + (f" (plus ${replayed:.4f} of cache replays, not charged)" if replayed else "") +
         f". Examples run {n}; skipped {len(skipped)} (see skipped.json).", "",
         f"- correct {ok}/{n}; invalid answers {sum(r['pred'] is None for r in recs)} (counted as wrong)"]
    if method in ("walk", "react") and n:
        depth = Counter("search jump" if v is None else f"layer {v}" for r in recs for nt in r["notebook"] for v in nt["layers"].values())
        L += [f"- mean verified notes {sum(len(r['notebook']) for r in recs) / n:.1f}; mean dropped notes "
              f"{sum(len(r['dropped_notes']) for r in recs) / n:.1f}; mean nodes read {sum(len(r['read']) for r in recs) / n:.1f}",
              "- where cited evidence sat: " + ", ".join(f"{k} {v}" for k, v in sorted(depth.items()))]
    L += ["", "| example | gold | pred | input tokens | cost $ |", "|---|---|---|---|---|"]
    for r in recs:
        u = r["usage"].values()
        L.append(f"| {r['example_id']} | {r['gold']} | {r['pred']} | {sum(v['prompt_tokens'] for v in u):,.0f} | {sum(v['cost_usd'] for v in u):.4f} |")
    return "\n".join(L) + "\n"
