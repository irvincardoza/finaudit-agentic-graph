"""Add the afbrecon reconstruction's batch 4 (50 new Task 1 cases the auditor sourced, 2026-12-11) to data/task1/.

    python scripts/import_afbrecon_batch4.py /path/to/AuditFraudBench

Reads data/versions/batch_04/{task_examples,cases,evidence,sources}.jsonl from the afbrecon checkout and APPENDS its rows
to data/task1/ (refuses if any of its ids is already there, so it runs once).

Labels: the auditor's own label from his sourcing sheet (`proposed_label`) is copied into `gold_label`, its note into
`gold_explanation`, and `review_status` becomes `auditor_sourced_b4`: its own gold source, so `all223`, `sourced_batch3`
and `task1_all` keep exactly the cases they had (see DATASETS in src/finaudit/data.py). `proposed_label` and the
afbrecon status stay in the row. The model-visible inputs were cut from the filings by code and verified word for word;
the auditor has not checked the cut inputs.

Texts: the original filing each example's input was quoted from (the one the graph reads) ships in data/task1/text/,
because 14 of these filings are old EDGAR .txt files and re-extraction needs the extractor fix of the same commit.
Two original filings (Weatherford FY2011, Xerox FY2000) also restated EARLIER years and say so in their form
description, so the run-time leakage guard refuses them; their examples are skipped (and logged) by the filing-reading
methods and kept by the prompt-only ones. The guard is not changed.
Every other source (the restating filing) keeps its record (url, hashes) but gets no text_path or raw_path, so nothing
downloads or reads it, as for scripts/import_irvin_t1.py. Standard library only; offline.
"""
from __future__ import annotations

import ast
import json
import re
import shutil
import sys
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "data" / "task1"
STATUS = "auditor_sourced_b4"
LABEL_NOTE = ("auditor's own label from his batch 4 sourcing sheet (2026-12-11); model-visible input cut from the filing "
              "by code and verified word for word against it; the cut input was not checked by the auditor")


def rows(p: Path) -> list[dict]:
    return [json.loads(l) for l in p.open(encoding="utf-8")]


def restating(s: dict) -> bool:  # make_batch4_spec.py labels every restating document "restating filing"
    return s.get("extra", {}).get("form_description") == "restating filing"


def guard_refuses(s: dict) -> bool:  # the test input_source_for (src/finaudit/data.py) applies at run time
    return bool(re.search(r"restat|amend", f"{s.get('extra', {}).get('form_description', '')} {s.get('kind', '')}", re.I))


def main(src_root: str) -> None:
    b4 = Path(src_root) / "data" / "versions" / "batch_04"
    ex, cases, ev, src = (rows(b4 / f"{n}.jsonl") for n in ("task_examples", "cases", "evidence", "sources"))
    if len(ex) != 50 or any(e["task"] != "task1" or e["review_status"] != "unreviewed" or e["annotation_origin"] != "human"
                            or e["proposed_label"] is None for e in ex):
        raise SystemExit("expected the 50 batch 4 Task 1 rows (unreviewed, annotation_origin human, with a sourcing label)")
    have = {n: {r[k] for r in rows(OUT / f"{n}.jsonl")} for n, k in
            (("task_examples", "example_id"), ("cases", "case_id"), ("evidence", "evidence_id"), ("sources", "source_id"))}
    clash = [i for n, k, rs in (("task_examples", "example_id", ex), ("cases", "case_id", cases),
                                ("evidence", "evidence_id", ev), ("sources", "source_id", src)) for i in (r[k] for r in rs) if i in have[n]]
    if clash:
        raise SystemExit(f"already in data/task1 (run once only): {clash[:5]}")

    evd = {e["evidence_id"]: e for e in ev}
    srcd = {s["source_id"]: s for s in src}
    ship: set[str] = set()
    for e in ex:  # the one non-restated filing each example's input was quoted from
        ids = {evd[i]["source_id"] for i in e["evidence_ids"] if evd[i].get("role") == "input_source"}
        own = {i for i in ids if not restating(srcd[i])}
        if len(own) != 1:
            raise SystemExit(f"{e['example_id']}: expected one original input filing, found {sorted(own)}")
        ship |= own

    out_ex = []
    for e in ex:
        extra = ast.literal_eval(e["extra"]) if isinstance(e.get("extra"), str) else e.get("extra")
        out_ex.append({**e, "extra": extra, "gold_label": e["proposed_label"], "gold_explanation": e["proposed_explanation"],
                       "review_status": STATUS, "afbrecon_review_status": e["review_status"], "label_note": LABEL_NOTE})
    out_src = []
    for s in src:
        if s["source_id"] in ship:
            (OUT / s["text_path"]).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(b4 / s["text_path"], OUT / s["text_path"])
            out_src.append({**s, "raw_path": None})
        else:
            out_src.append({**s, "raw_path": None, "text_path": None})

    for name, rs in (("task_examples", out_ex), ("cases", cases), ("evidence", ev), ("sources", out_src)):
        with (OUT / f"{name}.jsonl").open("a", encoding="utf-8") as f:
            for r in rs:
                f.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")
    refused = sorted(e["example_id"] for e in ex if any(guard_refuses(srcd[i]) for i in ship
                     if i in {evd[j]["source_id"] for j in e["evidence_ids"]}))
    if refused:  # original filings whose description also mentions an earlier restatement: the guard skips them
        print(f"note: the leakage guard will skip {len(refused)} example(s) in filing-reading methods: {refused}")
    print(f"appended {len(out_ex)} examples, {len(cases)} cases, {len(ev)} evidence, {len(out_src)} sources "
          f"({len(ship)} original-filing texts shipped); labels {dict(Counter(str(e['gold_label']) for e in out_ex))}")


if __name__ == "__main__":
    main(sys.argv[1])
