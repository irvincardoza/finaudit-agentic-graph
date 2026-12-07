"""Run the APPROVED model x condition matrix written by scripts/recon/archive/make_model_matrix.py (configs/recon/experiments/archive/matrix/PLAN.json).

    .venv/Scripts/python scripts/recon/archive/run_matrix.py [--profiles a,b] [--conditions baseline,procedure] [--workers 8]

Each run is the normal gated command: `afb run <config> --allow-unreviewed-dev --live --confirm-plan <plan id from PLAN.json>`.
If the config changed since PLAN.json was written, its plan id no longer matches and the CLI refuses (nothing is sent).
Each config's own [limits] (max_requests, max_cost_usd) still apply. Runs are resumable, so each one gets up to
`--passes` invocations: a second pass retries examples logged in api_failures.jsonl (rate limits / provider errors).
One worker per model profile; conditions of a profile run in sequence. Output: runs/<name>_<model>_live_<plan>/ and
runs/matrix_log.jsonl.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def run_one(entry: dict, passes: int, log: Path) -> dict:
    cmd = [sys.executable, "-X", "utf8", "-m", "finaudit.recon", "run", entry["config"], "--allow-unreviewed-dev", "--live",
           "--confirm-plan", entry["plan_id"]]
    res = {"profile": entry["profile"], "condition": entry["condition"], "plan_id": entry["plan_id"], "passes": []}
    for i in range(passes):
        t0 = time.time()
        p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace",
                           env={**__import__("os").environ, "PYTHONPATH": str(ROOT / "src")})
        last = [l for l in p.stdout.splitlines() if l.startswith("run dir:")]
        res["passes"].append({"returncode": p.returncode, "seconds": round(time.time() - t0, 1), "summary": last[-1] if last else None,
                              "stderr_tail": p.stderr[-600:] if p.returncode else None,
                              "refused": next((l for l in p.stdout.splitlines() if "refus" in l or "must equal" in l), None)})
        with log.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps({**res, "pass": i + 1}) + "\n")
        done = last and "completed" in last[-1] and (lambda s: s.split("completed ")[1].split()[0])(last[-1])
        if p.returncode != 0 or not done:
            break
        a, b = done.split("/")
        if a == b:
            break
    return res


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--profiles"); ap.add_argument("--conditions"); ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--passes", type=int, default=2)
    a = ap.parse_args()
    plan = json.loads((ROOT / "configs/recon/experiments/archive/matrix/PLAN.json").read_text(encoding="utf-8"))
    if a.profiles:
        plan = [e for e in plan if e["profile"] in a.profiles.split(",")]
    if a.conditions:
        plan = [e for e in plan if e["condition"] in a.conditions.split(",")]
    log = ROOT / "runs" / "matrix_log.jsonl"
    log.parent.mkdir(exist_ok=True)
    by_profile: dict[str, list[dict]] = {}
    for e in plan:
        by_profile.setdefault(e["profile"], []).append(e)

    def worker(entries: list[dict]) -> list[dict]:
        return [run_one(e, a.passes, log) for e in entries]

    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        results = [r for rs in ex.map(worker, by_profile.values()) for r in rs]
    for r in results:
        last = r["passes"][-1]
        print(f"{r['profile']:18} {r['condition']:16} rc={last['returncode']} {last['summary'] or last['refused'] or last['stderr_tail']}")


if __name__ == "__main__":
    main()
