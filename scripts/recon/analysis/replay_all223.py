"""Replay the 75 all223 runs offline and check that this code builds, byte for byte, every prompt those runs sent.

    python scripts/recon/analysis/replay_all223.py            # all runs
    python scripts/recon/analysis/replay_all223.py --runs 3   # the first 3 runs of each condition (fast)

For each run in configs/recon/experiments/all223/PLAN.json it loads the run's config and dataset (data/recon/reviewed_v2) and
re-runs every example with a stand-in model that answers with the reply recorded in the run's raw_responses.jsonl. Each
prompt the code produces is compared with the one recorded in method_prompts.jsonl (one-call and AG2 conditions: index,
decision and repair steps) or prompts.jsonl (the paper prompt and the improved prompts). Conditions that reuse an AG2 index read it from the
extractor run in docs/results_all223/run_records/, as the original runs did. Nothing is sent anywhere. Exit code 1 on any
mismatch.
"""
from __future__ import annotations

import argparse
import ast
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))

from finaudit.recon.datasets.store import load_dataset  # noqa: E402
from finaudit.recon.experiments.config import load_config  # noqa: E402
from finaudit.recon.experiments.method_runner import AG2_DOC_METHODS, ag2_spine_for, frozen_indexes  # noqa: E402
from finaudit.recon.method.pipeline import run_method  # noqa: E402
from finaudit.recon.methods.structured_facts import render_method_prompt  # noqa: E402
from finaudit.recon.models.prompts import render_prompt  # noqa: E402

PLAN = ROOT / "configs" / "recon" / "experiments" / "all223" / "PLAN.json"
RECORDS = ROOT / "docs" / "results_all223" / "run_records"


def _rows(p: Path) -> list[dict]:
    return [json.loads(l) for l in p.open(encoding="utf-8") if l.strip()] if p.exists() else []


def _response(raw) -> dict:
    return raw if isinstance(raw, dict) else ast.literal_eval(raw)   # stored as a Python literal by older writers


def replay(run: dict, ds) -> Counter:
    d = ROOT / run["run_dir"]
    cfg = load_config(ROOT / run["config"])
    ex = ds.examples   # {example_id: TaskExample}
    out: Counter = Counter()
    if cfg.method is None or cfg.method.name == "baseline":
        for r in _rows(d / "prompts.jsonl"):   # one call: the paper prompt, or an evidence-presentation condition
            e = ex[r["example_id"]]
            mine = (render_prompt(e.task, e.inputs) if cfg.evidence_method == "baseline"
                    else render_method_prompt(cfg.evidence_method, e.task, e.inputs, e.example_id))
            out["same" if mine == r["prompt"] else "DIFFERENT"] += 1
        return out
    sent = defaultdict(list)
    for r in _rows(d / "method_prompts.jsonl"):
        sent[(r["example_id"], r["step"])].append(r["prompt"])
    replies = defaultdict(list)
    for r in _rows(d / "raw_responses.jsonl"):
        if r.get("kind") == "method_step":
            replies[(r["example_id"], r["step"])].append(_response(r["response"]))
    frozen = None
    if cfg.method.reuse_extraction_run:
        frozen = frozen_indexes(RECORDS / Path(cfg.method.reuse_extraction_run).name)[0]
    for eid in dict.fromkeys(k[0] for k in sent):
        e = ex[eid]
        seen: Counter = Counter()

        def call(step, prompt, _opts, eid=eid):
            i = seen[step]
            seen[step] += 1
            want = sent[(eid, step)]
            out["same" if i < len(want) and want[i] == prompt else "DIFFERENT"] += 1
            rep = replies[(eid, step)][i] if i < len(replies[(eid, step)]) else {"text": None}
            return SimpleNamespace(**{**rep, "text": rep.get("text")})

        spine = ag2_spine_for(ds, e) if cfg.method.name in AG2_DOC_METHODS else None
        run_method(cfg.method, e.task, e.inputs, call, cfg.parse_mode, example_id=eid, ag2_spine=spine,
                   frozen_index_text=(frozen.get(eid) or "") if frozen is not None else None)
        recorded = sum(len(v) for k, v in sent.items() if k[0] == eid)
        if sum(seen.values()) != recorded:
            out["STEP COUNT DIFFERS"] += 1
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--runs", type=int, help="only the first N runs of each condition")
    a = ap.parse_args()
    plan = json.loads(PLAN.read_text())["runs"]
    if a.runs:
        keep, n = [], Counter()
        for r in plan:
            n[(r["task"], r["condition"])] += 1
            if n[(r["task"], r["condition"])] <= a.runs:
                keep.append(r)
        plan = keep
    ds = load_dataset(ROOT / "data" / "recon" / "reviewed_v2")
    total: Counter = Counter()
    by_cond: dict[tuple, Counter] = defaultdict(Counter)
    for r in plan:
        c = replay(r, ds)
        total.update(c)
        by_cond[(r["task"], r["condition"])].update(c)
    for k, c in sorted(by_cond.items()):
        print(f"{k[0]} {k[1]:16} " + ", ".join(f"{n} {v}" for n, v in sorted(c.items())))
    print(f"{len(plan)} runs: {sum(total.values())} prompts, {total['same']} identical, "
          f"{sum(v for k, v in total.items() if k != 'same')} not")
    return 0 if set(total) == {"same"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
