"""One-off (run once, at commit 20fcda0): merge data/auditor_reviewed_v1 + data/auditor_sourced_batch3 into data/task1,
data/task2, data/task3 and data/SPLIT.json. Kept to show how the per-task folders were made; the old folders are gone.

    python scripts/merge_data_by_task.py .
"""
import json, shutil, sys, collections
from pathlib import Path

D = Path(sys.argv[1]) / "data"
OLD = [D / "auditor_reviewed_v1", D / "auditor_sourced_batch3"]
rd = lambda p: [json.loads(l) for l in open(p)] if p.exists() else []
ex, ev, src, cs, rv, q = [], {}, [], {}, [], {}
for o in OLD:
    ex += rd(o / "task_examples.jsonl")
    ev.update({e["evidence_id"]: e for e in rd(o / "evidence.jsonl")})
    src += [{**s, "_from": o} for s in rd(o / "sources.jsonl")]
    cs.update({c["case_id"]: c for c in rd(o / "cases.jsonl")})
    rv += rd(o / "reviews.jsonl")
    if (o / "quality.json").exists():
        q.update(json.load(open(o / "quality.json")))
stats = {}
for task in ("task1", "task2", "task3"):
    out = D / task
    out.mkdir(exist_ok=False)
    tex = [e for e in ex if e["task"] == task]
    ids = {e["example_id"] for e in tex}
    cases = {e["case_id"] for e in tex}
    evids = {i for e in tex for i in (e.get("evidence_ids") or [])}
    tev = [ev[i] for i in sorted(evids) if i in ev]
    missing_ev = sorted(evids - set(ev))
    srcids = {e["source_id"] for e in tev}
    tsrc = [s for s in src if s["case_id"] in cases or s["source_id"] in srcids]
    w = lambda name, rows: (out / name).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    w("task_examples.jsonl", tex)
    w("evidence.jsonl", tev)
    w("sources.jsonl", [{k: v for k, v in s.items() if k != "_from"} for s in tsrc])
    w("cases.jsonl", [cs[c] for c in sorted(cases) if c in cs])
    trv = [r for r in rv if r["example_id"] in ids]
    if trv:
        w("reviews.jsonl", trv)
    tq = {k: v for k, v in q.items() if k in ids}
    (out / "quality.json").write_text(json.dumps(tq, indent=1, sort_keys=True) + "\n")
    ntext = 0
    for s in tsrc:
        tp = s.get("text_path")
        if tp and (s["_from"] / tp).exists():
            (out / tp).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(s["_from"] / tp, out / tp); ntext += 1
    stats[task] = dict(examples=len(tex), status=dict(collections.Counter(e["review_status"] for e in tex)),
                       evidence=len(tev), missing_evidence=len(missing_ev), sources=len(tsrc), cases=len(cases),
                       reviews=len(trv), quality=len(tq), texts=ninput if (ninput := ntext) else 0)
shutil.copy2(D / "auditor_sourced_batch3" / "SPLIT.json", D / "SPLIT.json")
# coverage: every example, review and quality flag lands in exactly one task folder
assert sum(s["examples"] for s in stats.values()) == len(ex) == 223, len(ex)
assert sum(s["reviews"] for s in stats.values()) == len(rv), (len(rv))
assert sum(s["quality"] for s in stats.values()) == len(q)
unused_cases = sorted(set(cs) - {e["case_id"] for e in ex})
print(json.dumps(stats, indent=1)); print("cases with no example (dropped):", len(unused_cases), unused_cases[:8])
