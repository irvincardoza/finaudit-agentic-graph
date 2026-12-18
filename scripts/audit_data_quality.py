"""Find defects in the inputs of the reviewed data and write them to data/task{1,2,3}/quality.json.

    python scripts/audit_data_quality.py            # writes quality.json, prints counts

Checks (plain rules, no model), on the model-visible text of every accepted example: `truncated` (Task 3 only: no
sentence-ending punctuation at the end), `html_residue` (raw HTML tags or SEC web-page navigation text copied with the
quote), `field_residue` (extraction markers such as "Field: Page; Sequence: 15" inside a Task 1-2 passage),
`heading_tail` (Task 3: ends on a stray RESPONDENTS heading). The inputs
themselves are NOT edited: they are the verbatim quotes the auditor reviewed. `finaudit run ... --skip-flagged` leaves the
flagged examples out, so a result can be reported with and without them.
"""
import json
import re
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TASK_DIRS = [DATA / t for t in ("task1", "task2", "task3")]
HTML = re.compile(r"</?[a-z][a-z0-9]*(?:\s[^>]*)?>|&nbsp;|Return to top|SEC homepage|Commission Votes|Search SEC\.gov|Careers\s+Commission", re.I)
END = re.compile(r"[.!?\"”')\]]\s*$")
TAIL = re.compile(r"\bRESPONDENTS?\b\W*$")
FIELD = re.compile(r"Field:\s*(?:/?Page|Sequence)|;\s*Sequence:\s*\d+", re.I)
TEXT = {"task1": "management_attribution", "task2": "passage", "task3": "misconduct_description"}


def audit(rows):
    out = {}
    for r in rows:
        if r.get("review_status") != "accepted" or r.get("gold_label") is None:
            continue
        t = str(r["inputs"].get(TEXT[r["task"]], ""))
        t3 = r["task"] == "task3"
        flags = [name for name, bad in (("truncated", t3 and not END.search(t)), ("html_residue", bool(HTML.search(t))),
                                        ("field_residue", bool(FIELD.search(t))), ("heading_tail", t3 and bool(TAIL.search(t)))) if bad]
        if flags:
            out[r["example_id"]] = flags
    return out


if __name__ == "__main__":
    # Batch 3 (auditor_sourced) flags come from scripts/import_afbrecon_batch3.py and are kept as they are.
    q, n = {}, 0
    for d in TASK_DIRS:
        rows = [json.loads(l) for l in open(d / "task_examples.jsonl")]
        accepted = {r["example_id"] for r in rows if r.get("review_status") == "accepted"}
        old = json.loads((d / "quality.json").read_text()) if (d / "quality.json").exists() else {}
        found = audit(rows)
        merged = {k: v for k, v in old.items() if k not in accepted} | found
        (d / "quality.json").write_text(json.dumps(merged, indent=1, sort_keys=True) + "\n")
        q |= found
        n += sum(1 for r in rows if r.get("review_status") == "accepted" and r.get("gold_label") is not None)
    print(f"{len(q)} of {n} accepted examples flagged -> data/task*/quality.json")
    for k in ("truncated", "html_residue", "field_residue", "heading_tail"):
        print(f"  {k}: {sum(k in v for v in q.values())}")
    sys.exit(0)
