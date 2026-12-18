"""Build data/auditor_sourced_batch3/ from the afbrecon reconstruction's batch 3 (the 104 cases the auditor sourced).

HISTORICAL: that folder was merged into data/task1, data/task2, data/task3 by scripts/merge_data_by_task.py; running
this again recreates the old folder, which the loader no longer reads.

    python scripts/import_afbrecon_batch3.py /path/to/AuditFraudBench

Reads, from the afbrecon checkout: data/versions/batch_03/{task_examples,cases,evidence,sources}.jsonl,
data/versions/reviewed_v2/SPLIT.json and review/ba_handoff/batch_3_confirm/review_packet.csv (for the automated input
flags). Writes the same file layout as data/auditor_reviewed_v1/ (no filing texts; see data/README.md).

The only change to an example: the auditor's own label (`proposed_label`, written by him on his sourcing sheet) is copied
into `gold_label`, its note into `gold_explanation`, and `review_status` becomes `auditor_sourced`, so `load_examples`
keeps these rows and every record says where its gold came from (`gold_source`). Nothing else is edited; `proposed_label`
and the original status stay in the row (`afbrecon_review_status`). Standard library only; offline.
"""
from __future__ import annotations

import ast
import csv
import json
import sys
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "data" / "auditor_sourced_batch3"
FLAG_NAME = {"page_residue": "page_residue", "no_sentence_end": "truncated"}   # names as in auditor_reviewed_v1/quality.json
LABEL_NOTE = ("auditor's own label from his batch 3 sourcing sheet; model-visible input cut from the filing by code and "
              "verified word for word against it; the cut passage was not checked by the auditor")


def rows(p: Path) -> list[dict]:
    return [json.loads(l) for l in p.open(encoding="utf-8")]


def main(src_root: str) -> None:
    root = Path(src_root)
    b3 = root / "data" / "versions" / "batch_03"
    ex = rows(b3 / "task_examples.jsonl")
    if len(ex) != 104 or any(e["review_status"] != "unreviewed" or e["annotation_origin"] != "human" for e in ex):
        raise SystemExit("expected the 104 batch 3 rows (review_status unreviewed, annotation_origin human)")
    out = []
    for e in ex:
        if e["proposed_label"] is None:
            raise SystemExit(f"{e['example_id']}: no sourcing label")
        extra = e.get("extra")
        if isinstance(extra, str):
            extra = ast.literal_eval(extra)    # stored as a Python literal in afbrecon; plain JSON here
        out.append({**e, "extra": extra, "gold_label": e["proposed_label"], "gold_explanation": e["proposed_explanation"],
                    "review_status": "auditor_sourced", "afbrecon_review_status": e["review_status"], "label_note": LABEL_NOTE})
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "task_examples.jsonl").open("w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")
    for name in ("cases", "evidence", "sources"):
        (OUT / f"{name}.jsonl").write_text((b3 / f"{name}.jsonl").read_text(encoding="utf-8"), encoding="utf-8")
    (OUT / "SPLIT.json").write_text((root / "data" / "versions" / "reviewed_v2" / "SPLIT.json").read_text(encoding="utf-8"),
                                    encoding="utf-8")
    flags: dict[str, list[str]] = {}
    with (root / "review" / "ba_handoff" / "batch_3_confirm" / "review_packet.csv").open(newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            fl = sorted({FLAG_NAME.get(x.strip(), x.strip()) for x in r["automated_flags"].split(";") if x.strip() not in ("", "none")})
            if fl:
                flags[r["example_id"]] = fl
    (OUT / "quality.json").write_text(json.dumps(dict(sorted(flags.items())), indent=1) + "\n", encoding="utf-8")
    print(f"{len(out)} examples {dict(Counter(r['task'] for r in out))}, {len(flags)} with an input flag -> {OUT}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
