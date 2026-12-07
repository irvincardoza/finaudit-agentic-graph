"""Run an APPROVED matrix plan under one global USD budget.

    .venv/Scripts/python -X utf8 scripts/recon/experiments/run_budget.py --plan configs/recon/experiments/dev50/PLAN.json --budget-usd 14 [--dry-run-only]

Every run is the normal gated command `afb run <config> --allow-unreviewed-dev --live --confirm-plan <plan id>` plus
`--stop-at-usd <reserve>`, a runtime-only lower stop. Budget rule: a run starts only if
    spent_so_far + reserves_of_runs_in_flight + its_reserve <= budget,
where reserve = max(min_reserve, factor x calibrated expected cost) and "spent" is the OpenRouter-reported cost summed from the
predictions of every run in the plan (unknown cost is never counted as zero: a run with unknown-cost rows blocks the budget check).
Runs go in priority order (baseline, rules, procedure, concepts, procedure_vote5; cheapest first within a condition), one worker
per model profile. A run that hits its reserve stops early and is reported as incomplete; nothing is retried beyond `--passes`.
Writes runs/budget_log.jsonl and prints a final spend table.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PRIORITY = {
    "baseline": 0, "rules": 1, "procedure": 2, "concepts": 3, "procedure_vote5": 4,
    "graph_facts": 5, "graph_hierarchy": 6, "audit_graph": 7, "audit_graph_ext": 8,
}
# actual/expected cost ratios measured on the 2026-11-15 v2_draft matrix (median over models); reasoning-heavy profiles higher
RATIO = {
    "baseline": 1.0, "rules": 1.0, "concepts": 1.0, "procedure": 0.45, "procedure_vote5": 0.54,
    "graph_facts": 1.0, "graph_hierarchy": 0.85, "audit_graph": 0.70, "audit_graph_ext": 0.70,
}
RATIO_OVERRIDE = {("deepseek-v4-pro", "baseline"): 3.7, ("deepseek-v4-pro", "rules"): 3.7, ("deepseek-v4-pro", "concepts"): 3.7,
                  ("qwen3-32b-r", "baseline"): 2.8, ("qwen3-32b-r", "rules"): 2.8, ("qwen3-32b-r", "concepts"): 2.8,
                  ("qwen3.5-9b-r", "baseline"): 9.7, ("qwen3.5-9b-r", "rules"): 9.7, ("qwen3.5-9b-r", "concepts"): 9.7,
                  ("qwen3.5-9b-r", "procedure"): 1.2, ("qwen3.5-9b-r", "procedure_vote5"): 1.4, ("gpt-5.5", "baseline"): 1.2,
                  ("deepseek-v4-pro", "procedure"): 0.8}


def projected(e: dict) -> float:
    return e["cost_expected"] * RATIO_OVERRIDE.get((e["profile"], e["condition"]), RATIO[e["condition"]])


def run_dir(e: dict) -> Path | None:
    prefix = e.get("run_prefix") or f"d50_{e['profile']}__{e['condition']}"
    hits = sorted((ROOT / "runs").glob(f"{prefix}_*_live_{e['plan_id'][:8]}"))
    return hits[0] if hits else None


def spent_of(e: dict) -> tuple[float, int]:
    d = run_dir(e)
    if d is None or not (d / "predictions.jsonl").exists():
        return 0.0, 0
    tot, unknown = 0.0, 0
    for line in (d / "predictions.jsonl").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)["response"]
        c = r.get("cost_usd")
        if c is None:
            c = r.get("cost_usd_known_partial")
            unknown += 1
        tot += c or 0.0
    return tot, unknown


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", required=True); ap.add_argument("--budget-usd", type=float, required=True)
    ap.add_argument("--factor", type=float, default=2.5); ap.add_argument("--min-reserve", type=float, default=0.05)
    ap.add_argument("--profiles"); ap.add_argument("--conditions"); ap.add_argument("--passes", type=int, default=2)
    ap.add_argument("--print-only", action="store_true", help="show the schedule and reserves; send nothing")
    a = ap.parse_args()
    plan = json.loads((ROOT / a.plan).read_text(encoding="utf-8"))
    if a.profiles:
        plan = [e for e in plan if e["profile"] in a.profiles.split(",")]
    if a.conditions:
        plan = [e for e in plan if e["condition"] in a.conditions.split(",")]
    for e in plan:
        e["projected"] = projected(e)
        e["reserve"] = round(max(a.min_reserve, a.factor * e["projected"]), 4)
    plan.sort(key=lambda e: (PRIORITY[e["condition"]], e["projected"]))
    print(f"{len(plan)} runs; projected ${sum(e['projected'] for e in plan):.2f}; reserves ${sum(e['reserve'] for e in plan):.2f}; budget ${a.budget_usd:.2f}")
    for e in plan:
        print(f"  {e['profile']:18} {e['condition']:16} projected ${e['projected']:.3f} reserve ${e['reserve']:.3f} plan {e['plan_id']}")
    if a.print_only:
        return
    lock = threading.Lock()
    in_flight: dict[str, float] = {}
    log = ROOT / "runs" / "budget_log.jsonl"
    log.parent.mkdir(exist_ok=True)

    def total_spent() -> tuple[float, int]:
        s, u = 0.0, 0
        for e in plan:
            x, y = spent_of(e)
            s, u = s + x, u + y
        return s, u

    def run_one(e: dict) -> dict:
        key = f"{e['profile']}|{e['condition']}"
        with lock:
            spent, unknown = total_spent()
            already, _ = spent_of(e)
            if unknown:
                return {"run": key, "skipped": f"{unknown} rows with unknown cost; budget cannot be checked"}
            need = max(0.0, e["reserve"] - already)
            if spent + sum(in_flight.values()) + need > a.budget_usd:
                return {"run": key, "skipped": f"budget: spent ${spent:.3f} + in flight ${sum(in_flight.values()):.3f} + reserve ${need:.3f} > ${a.budget_usd}"}
            in_flight[key] = need
        res = {"run": key, "plan_id": e["plan_id"], "reserve": e["reserve"], "passes": []}
        try:
            for i in range(a.passes):
                cmd = [sys.executable, "-X", "utf8", "-m", "finaudit.recon", "run", e["config"], "--allow-unreviewed-dev", "--live",
                       "--confirm-plan", e["plan_id"], "--stop-at-usd", f"{e['reserve']:.4f}"]
                t0 = time.time()
                p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace",
                                   env={**os.environ, "PYTHONPATH": str(ROOT / "src")})
                last = [l for l in p.stdout.splitlines() if l.startswith("run dir:")]
                summ = last[-1] if last else None
                res["passes"].append({"rc": p.returncode, "s": round(time.time() - t0, 1), "summary": summ,
                                      "err": (p.stdout[-400:] + p.stderr[-400:]) if (p.returncode or not summ) else None})
                with log.open("a", encoding="utf-8") as fh:
                    fh.write(json.dumps({**res, "pass": i + 1}) + "\n")
                if p.returncode or not summ:
                    break
                done = summ.split("completed ")[1].split()[0]
                x, y = done.split("/")
                if x == y or "max_cost" in summ:
                    break
        finally:
            with lock:
                in_flight.pop(key, None)
        res["spent"] = spent_of(e)[0]
        return res

    by_profile: dict[str, list[dict]] = {}
    for e in plan:
        by_profile.setdefault(e["profile"], []).append(e)
    with ThreadPoolExecutor(max_workers=len(by_profile)) as ex:
        results = [r for rs in ex.map(lambda es: [run_one(e) for e in es], by_profile.values()) for r in rs]
    spent, unknown = total_spent()
    for r in results:
        s = r.get("skipped") or (r["passes"][-1]["summary"] or r["passes"][-1]["err"])
        print(f"{r['run']:40} ${r.get('spent', 0):.4f}  {s}")
    print(f"TOTAL reported spend ${spent:.4f} (rows with unknown cost: {unknown}); budget ${a.budget_usd}")


if __name__ == "__main__":
    main()
