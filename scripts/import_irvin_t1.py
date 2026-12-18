"""Add Irvin's own Task 1 cases (afbrecon data/versions/irvin_t1_v2, 32 cases) to data/task1/.

    python scripts/import_irvin_t1.py /path/to/afbrecon/data/versions/irvin_t1_v2

Irvin labelled these himself with an LLM draft visible (reviewer "Irvin Cardoza" in reviews.jsonl); the auditor has not
checked them (a blind check of all 32 is under way). So they get their own label source: `review_status =
author_labelled` (gold_source `author_labelled`, dataset `irvin_t1`) and are never pooled silently with the auditor's
labels. Two cases repeat batch 3 cases (Pareteum FY2018 revenue, Synchronoss FY2016 net revenues) and are left out, so
`--dataset task1_all` has no duplicate. Only the ORIGINAL filings' texts are shipped: restated filings, SEC orders and
8-Ks keep their record (url, hashes) but get no text_path or raw_path, so nothing downloads or reads them.
No example, label, input or quote is changed.
"""
import json
import shutil
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "data" / "task1"
DUPLICATES = {"ex_case_irv_aaer4247_t1": "ex_case_pareteum_aaer4247_b3_t1_pare_01",
              "ex_case_irv_t1sncr_t1": "ex_case_sncr_aaer4302_t1"}
NOTE = ("Labelled by Irvin Cardoza (project author) with an LLM draft visible; not checked by the auditor "
        "(blind check pending).")


def rd(p: Path) -> list[dict]:
    return [json.loads(l) for l in open(p, encoding="utf-8")] if p.exists() else []


def main(src_dir: str) -> None:
    src = Path(src_dir)
    have = {r["example_id"] for r in rd(OUT / "task_examples.jsonl")}
    ex = [e for e in rd(src / "task_examples.jsonl") if e["example_id"] not in DUPLICATES]
    assert all(e["task"] == "task1" and e["review_status"] == "accepted" for e in ex)
    assert not have & {e["example_id"] for e in ex}, "already imported"
    ids, cases = {e["example_id"] for e in ex}, {e["case_id"] for e in ex}
    evids = {i for e in ex for i in e.get("evidence_ids") or []}
    rows = []
    for e in ex:
        rows.append({**e, "review_status": "author_labelled", "label_note": NOTE,
                     "afbrecon_review_status": e["review_status"], "afbrecon_dataset": src.name})
    ev = [r for r in rd(src / "evidence.jsonl") if r["evidence_id"] in evids]
    srcs, ntext = [], 0
    for s in rd(src / "sources.jsonl"):
        if s["case_id"] not in cases:
            continue
        keep = s["source_id"].endswith("_orig")
        if keep:
            (OUT / s["text_path"]).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src / s["text_path"], OUT / s["text_path"]); ntext += 1
        srcs.append({**s, "raw_path": None, **({} if keep else {"text_path": None})})
    cs = [c for c in rd(src / "cases.jsonl") if c["case_id"] in cases]
    rv = [r for r in rd(src / "reviews.jsonl") if r["example_id"] in ids]
    for name, new in (("task_examples", rows), ("evidence", ev), ("sources", srcs), ("cases", cs), ("reviews", rv)):
        with open(OUT / f"{name}.jsonl", "a", encoding="utf-8") as f:
            for r in new:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"added {len(rows)} examples ({sum(bool(r['gold_label']) for r in rows)} holds / "
          f"{sum(not r['gold_label'] for r in rows)} doesn't), {len(ev)} quotes, {len(srcs)} sources ({ntext} texts), "
          f"{len(cs)} cases, {len(rv)} reviews; left out duplicates {sorted(DUPLICATES)}")


if __name__ == "__main__":
    main(sys.argv[1])
