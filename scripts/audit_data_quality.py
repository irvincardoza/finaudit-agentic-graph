"""Find defects in the Task 3 inputs of the reviewed data and write data/auditor_reviewed_v1/quality.json.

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

D = Path(__file__).resolve().parents[1] / "data" / "auditor_reviewed_v1"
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
    rows = [json.loads(l) for l in open(D / "task_examples.jsonl")]
    q = audit(rows)
    (D / "quality.json").write_text(json.dumps(q, indent=1, sort_keys=True) + "\n")
    n = sum(1 for r in rows if r.get("review_status") == "accepted" and r.get("gold_label") is not None)
    print(f"{len(q)} of {n} accepted examples flagged -> {D / 'quality.json'}")
    for k in ("truncated", "html_residue", "field_residue", "heading_tail"):
        print(f"  {k}: {sum(k in v for v in q.values())}")
    sys.exit(0)
