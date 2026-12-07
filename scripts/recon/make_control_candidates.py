"""Step C of docs/recon/CONTROL_COLLECTION_PLAN.md (offline): propose candidate Task 2 control passages from the downloaded filings.
Deterministic rules fixed in the plan, blind to any model output: MD&A region only; a paragraph with length 0.5x-2x of the same issuer's existing positive passage, a comparison cue, a stated-cause cue
and a dollar or percent figure; up to 2 per filing, closest in length to the positive (Barrett has no Task 2 positive: 800 characters). Every row is an UNREVIEWED CANDIDATE: a human must decide 'not misleading' / 'misleading' / 'unusable'.
Run: PYTHONPATH=src uv run --no-sync python scripts/recon/make_control_candidates.py"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from finaudit.recon.extraction.text import extract_html  # noqa: E402

from finaudit.recon.datasets.store import load_dataset  # noqa: E402

_ds = load_dataset(ROOT / "data/recon/dev50")
_lens: dict[str, list[int]] = {}
for _e in _ds.examples.values():
    if _e.task == "task2" and _e.proposed_label is True:
        _lens.setdefault(_ds.cases[_e.case_id].cik, []).append(len(_e.inputs["passage"]))
TARGET = {k: sorted(v)[len(v) // 2] for k, v in _lens.items()}
STAGE = ROOT / "data" / "staging" / "control_candidates"
man = json.loads((STAGE / "MANIFEST.json").read_text())
ISSUER = {"0000084839": "Rollins", "0000063276": "Mattel", "0000902791": "Barrett Business Services", "0001131554": "Synchronoss",
          "0001227654": "Compass Minerals", "0001637459": "Kraft Heinz"}
COMP = re.compile(r"\b(increas|decreas|declin|improv|grew|growth|higher|lower|compared (?:to|with)|rose|fell)\w*", re.I)
CAUSE = re.compile(r"\b(due to|primarily|driven by|as a result of|attributable to|mainly|resulting from|because)\b", re.I)
FIG = re.compile(r"\$\s?\d|\d\s?%|percent", re.I)
rows = []
for f in man["files"]:
    ex = extract_html((ROOT / f["path"]).read_bytes())
    text = ex.text
    starts = [m.start() for m in re.finditer(r"item\s*7[\s.|]*management.s discussion", text, re.I)]
    ends = [m.start() for m in re.finditer(r"item\s*7[\s.]*a\b", text, re.I)]
    if not starts:
        print("no MD&A start found:", f["path"]); continue
    # the body (not the table of contents) is the start whose following span up to the next 7A is longest
    best = max(((s, min([e for e in ends if e > s] or [len(text)])) for s in starts), key=lambda p: p[1] - p[0])
    lo, hi = best
    cands = []
    # blocks = runs of consecutive prose lines (>= 60 chars, no table pipes); some filings split one paragraph over several lines.
    # A passage is the exact text slice of a block (offsets map back to the extracted text); a block ends at a short line or a table row.
    blocks, cur, pos = [], None, 0
    for line in text.split("\n"):
        s0 = pos
        pos += len(line) + 1
        prose = len(line) >= 60 and " | " not in line
        if prose and cur is None:
            cur = [s0, s0 + len(line)]
        elif prose:
            cur[1] = s0 + len(line)
        elif cur is not None:
            blocks.append(tuple(cur))
            cur = None
    if cur is not None:
        blocks.append(tuple(cur))
    tgt = TARGET.get(f["cik"], 800)
    for b0, b1 in blocks:
        line = text[b0:b1]
        if not (lo <= b0 < hi) or not 0.5 * tgt <= len(line) <= 2 * tgt or len(line) < 150:
            continue
        if COMP.search(line) and CAUSE.search(line) and FIG.search(line):
            cands.append((abs(len(line) - tgt), b0, line))
    cands.sort()
    for k, (_, s0, line) in enumerate(cands[:2]):
        rows.append({"candidate_id": f"ctl_{f['cik']}_{f['accession'].replace('-', '')}_{k}", "cik": f["cik"], "issuer": ISSUER[f["cik"]], "accession": f["accession"],
                     "filed": f["filed"], "source_sha256": f["sha256"], "text_sha256": ex.text_sha256, "char_start": s0, "char_end": s0 + len(line), "n_chars": len(line),
                     "starts_mid_sentence": line[:1].islower(), "passage": line, "status": "UNREVIEWED_CANDIDATE", "human_decision": "", "reviewer": "", "reviewed_at": "", "notes": ""})
    print(f"{ISSUER[f['cik']]:26s} {f['filed']}: MD&A chars {hi - lo:,}; qualifying paragraphs {len(cands)}; kept {min(2, len(cands))}")
out = STAGE / "CANDIDATES.csv"
with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
print(len(rows), "candidates ->", out.relative_to(ROOT))
