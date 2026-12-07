"""Write data/recon/reviewed_v2/SPLIT.json (protocol entry 2026-12-06, batch 3).

reviewed_v2 = reviewed_v1 (copied unchanged by `afb dataset-merge`) + batch_03. This script checks that the reviewed_v1
example records are byte-identical in reviewed_v2, then writes the split:
  dev          reviewed_v1 dev (unchanged)
  test_t3      the frozen 68-item Task 3 test split (unchanged, same sha256)
  test_t3_b3   the 30 batch 3 Task 3 items (no issuer in reviewed_v1), frozen here before any run
  test_t1_b3, test_t2_b3   batch 3 Task 1 / Task 2 items; checked issuer-disjoint from every dev item
  flags        pre2011 example ids (reported with and without)
Offline. Run: PYTHONPATH=src uv run --no-sync python scripts/recon/data/make_reviewed_v2_split.py
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
V1, V2 = ROOT / "data/recon/reviewed_v1", ROOT / "data/recon/reviewed_v2"


def rows(p: Path) -> dict:
    return {json.loads(l)["example_id"]: l.strip() for l in p.read_text(encoding="utf-8").splitlines() if l.strip()}


def issuer_keys(case: dict) -> set:
    k = {"name:" + "".join(ch for ch in (case.get("issuer_name") or "").lower() if ch.isalnum())[:12]}
    return k | ({"cik:" + str(int(case["cik"]))} if case.get("cik") else set())


def main() -> None:
    v1s = json.loads((V1 / "SPLIT.json").read_text())
    e1, e2 = rows(V1 / "task_examples.jsonl"), rows(V2 / "task_examples.jsonl")
    changed = [i for i in e1 if json.loads(e1[i]) != json.loads(e2.get(i, "null"))]
    if changed:
        raise SystemExit(f"reviewed_v1 examples changed in reviewed_v2: {changed[:5]}")
    cases = {json.loads(l)["case_id"]: json.loads(l) for l in (V2 / "cases.jsonl").read_text().splitlines() if l.strip()}
    ex = {i: json.loads(v) for i, v in e2.items()}
    new = sorted(set(e2) - set(e1))
    by_task = {t: [i for i in new if ex[i]["task"] == t] for t in ("task1", "task2", "task3")}
    dev_iss = set().union(*(issuer_keys(cases[ex[i]["case_id"]]) for i in v1s["dev"]))
    test_iss = set().union(*(issuer_keys(cases[ex[i]["case_id"]]) for i in v1s["test_t3"]))
    for t, ids in by_task.items():
        hit = sorted({i for i in ids if issuer_keys(cases[ex[i]["case_id"]]) & dev_iss})
        if hit:
            raise SystemExit(f"{t}: batch 3 items share an issuer with dev: {hit}")
    t3_overlap = [i for i in by_task["task3"] if issuer_keys(cases[ex[i]["case_id"]]) & test_iss]
    if t3_overlap:
        raise SystemExit(f"batch 3 Task 3 items share an issuer with test_t3: {t3_overlap}")
    pre = sorted(i for i in new if "pre2011" in ex[i].get("extra", {}).get("drafting_notes", {}).get("flags", []))
    split = {
        "dataset": "reviewed_v2", "built_from": ["reviewed_v1 (unchanged)", "batch_03"],
        "dev": v1s["dev"], "test_t3": v1s["test_t3"], "test_t3_split_sha256": v1s["test_t3_split_sha256"],
        "test_t3_b3": by_task["task3"], "test_t1_b3": by_task["task1"], "test_t2_b3": by_task["task2"],
        "test_t3_b3_sha256": hashlib.sha256(json.dumps(by_task["task3"]).encode()).hexdigest(),
        "flags": {"pre2011": pre},
        "rule": v1s["rule"] + "; test_t3_b3, test_t1_b3, test_t2_b3 were fixed on 2026-12-06 before any run on them "
                "(issuer-disjoint from dev; test_t3_b3 also from test_t3). Their labels are BA-1's sourcing labels, "
                "unreviewed until `afb review-import`; runs on them are development mode until then.",
    }
    (V2 / "SPLIT.json").write_text(json.dumps(split, indent=1) + "\n", encoding="utf-8")
    print({k: len(v) for k, v in split.items() if isinstance(v, list)}, "pre2011", len(pre))


if __name__ == "__main__":
    main()
