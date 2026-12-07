"""Batch 3 quick check (PROTOCOL.md, 2026-12-06 quick-check entry): the 25 rows of the batch 3 confirmation sheet whose
cut is most likely to differ from what BA-1 pointed to.

  * every Task 1 row (16): the reported / restated figures were picked from the restatement table by code;
  * every row with an automated flag (11): a PDF page header inside the passage (page_residue, 10) or a passage that stops
    mid-sentence (no_sentence_end, 1). Two Task 1 rows are also flagged, so 25 rows in all.

Writes data/recon/review/ba_handoff/batch_3_quick_check/{quick_check.csv, quick_check.md}. The CSV keeps every column of
data/recon/review/ba_handoff/batch_3_confirm/review_packet.csv (so `afb review-import` reads it unchanged) plus `what_to_check`.
Offline. Run: python scripts/recon/review/make_batch3_quick_check.py
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / "data" / "recon" / "review" / "ba_handoff" / "batch_3_confirm"
OUT = ROOT / "data" / "recon" / "review" / "ba_handoff" / "batch_3_quick_check"
ASK = {
    "task1": "Are the reported and restated figures taken from the right rows of the restatement table you named? "
             "Is the management paragraph the one you meant? Does your label still hold?",
    "page_residue": "A PDF page header (e.g. 'Case 1:21-cv-...') sits inside the passage. Is the passage still usable, "
                    "and is it the one you meant? Does your label still hold?",
    "no_sentence_end": "The passage stops mid-sentence. Is it still usable, and is it the one you meant? Does your label still hold?",
}


def main() -> None:
    with open(SRC / "review_packet.csv", newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        cols = list(reader.fieldnames or [])
        rows = list(reader)
    pick = []
    for r in rows:
        flags = [f for f in (r.get("automated_flags") or "").split(";") if f.strip() and f.strip() != "none"]
        why = ([ASK["task1"]] if r["task"] == "task1" else []) + [ASK[f.strip()] for f in flags if f.strip() in ASK]
        if why:
            pick.append({**r, "what_to_check": " ".join(dict.fromkeys(why))})
    if len(pick) != 25:
        raise SystemExit(f"expected 25 quick-check rows, got {len(pick)}")
    OUT.mkdir(parents=True, exist_ok=True)
    out_cols = cols[:cols.index("automated_flags") + 1] + ["what_to_check"] + cols[cols.index("automated_flags") + 1:]
    with open(OUT / "quick_check.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=out_cols)
        w.writeheader()
        w.writerows(pick)
    md = (SRC / "review_packet.md").read_text(encoding="utf-8")
    sections = {m.group(1): m.group(0) for m in re.finditer(r"^## (\S+) .*?(?=^## |\Z)", md, flags=re.M | re.S)}
    body = ["# Batch 3 quick check (25 rows)\n",
            "Fill `decision`, `reviewer` (BA-1) and `reviewed_at` in quick_check.csv. See README.md.\n"]
    for r in pick:
        body.append(f"\n**What to check:** {r['what_to_check']}\n")
        body.append(sections[r["example_id"]])
    (OUT / "quick_check.md").write_text("\n".join(body), encoding="utf-8")
    print(f"{len(pick)} rows -> {OUT}")


if __name__ == "__main__":
    main()
