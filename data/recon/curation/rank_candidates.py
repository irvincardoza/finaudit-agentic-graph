"""Re-rank the existing 30-issuer/event candidate inventory (HF discovery + official SEC AAER URLs) and record verification outcomes.
Reuses curation/candidates/candidate_inventory.json; does not download anything. Scores (0-2 each) are the assistant's judgement and are only given for
candidates whose SEC order summary was actually read; all others stay 'unscreened' (no score invented).
    PYTHONPATH=src uv run --no-sync python curation/rank_candidates.py"""
import csv, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from afbrecon.datasets.store import load_dataset  # noqa: E402

inv = json.loads((ROOT / "curation/candidates/candidate_inventory.json").read_text())
ds = load_dataset(ROOT / "data/versions/v3_draft")
in_ds = {c.aaer_number for c in ds.cases.values()}
# (task_fit, evidence_availability, task1_gap, task3_gap) in 0..2; overlap handled separately (already in dataset => excluded from ranking)
SCREEN = {
    "AAER-4244": ((2, 2, 0, 2), "ACCEPTED", "single mechanism (unrecorded loss contingencies); order-only evidence; fills a second, cleaner EXPENSE_DEFERRAL"),
    "AAER-4542": ((1, 2, 0, 2), "ACCEPTED (boundary)", "single mechanism; ACCOUNTING_ESTIMATE/EXPENSE_DEFERRAL definitions both name impairment"),
    "AAER-4537": ((1, 2, 0, 1), "ACCEPTED (boundary; Task 2 rejected)", "nondisclosure vs channel stuffing overlap; Task 2 passage not linked to order"),
    "AAER-3977": ((1, 2, 2, 1), "ACCEPTED (Task 1 + Task 3, boundary/disputed)", "clean original vs restated figures and MD&A explanation (rare); multi-mechanism order; Task 1 reading-dependent"),
    "AAER-4452": ((0, 1, 1, 0), "REJECTED", "multi-item restatement (leases, R&D->cost of revenue, loss accruals): no single driver, no dominant mechanism"),
    "AAER-4510": ((0, 1, 1, 0), "reserve", "multiple restatements across revenue, inventory, loss reserves, taxes"),
    "AAER-4228": ((0, 1, 1, 0), "reserve (out_of_scope for Task 3)", "inventory-system/control failure causing restatement; no manipulation alleged (accounting error)"),
    "AAER-4469": ((2, 1, 0, 1), "reserve (promising)", "misleading non-GAAP 'core sales growth'; strong Task 2/Task 3 NARRATIVE_DISTORTION candidate; not yet collected"),
    "AAER-4169": ((2, 1, 0, 0), "reserve", "fictitious/early revenue (REVENUE_TIMING already represented by Synchronoss)"),
    "AAER-4248": (None, "IN DATASET (additions_v1)", "Kraft Heinz"), "AAER-4294": (None, "IN DATASET (additions_v1)", "Rollins"),
}
rows = []
for r in inv:
    a = r["AAER_ID"].split(";")[0].strip()
    sc = SCREEN.get(a)
    row = {"candidate_id": r["candidate_id"], "issuer_name": r["issuer_name"], "AAER_ID": r["AAER_ID"], "aaer_dates": r["aaer_dates"], "CIK": r["CIK"], "SEC_URL": r["SEC_URL"].split(";")[0],
           "hf_rank_score_heuristic": r["rank_score"], "status": sc[1] if sc else "unscreened (order summary not read this pass)", "note": sc[2] if sc else "",
           "task_fit": sc[0][0] if sc and sc[0] else None, "evidence_availability": sc[0][1] if sc and sc[0] else None, "task1_gap": sc[0][2] if sc and sc[0] else None, "task3_gap": sc[0][3] if sc and sc[0] else None}
    row["screen_total_of_8"] = sum(sc[0]) if sc and sc[0] else None
    rows.append(row)
rows.sort(key=lambda x: (x["screen_total_of_8"] is None, -(x["screen_total_of_8"] or 0), -x["hf_rank_score_heuristic"]))
for i, r in enumerate(rows, 1): r["rank"] = i
(ROOT / "curation/candidates/candidate_inventory_v2.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n")
with open(ROOT / "curation/candidates/candidate_inventory_v2.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

# verified-source table from the built additions
add = load_dataset(ROOT / "data/versions/additions_v2")
L = ["# Candidate pool v2 and verified additions", "",
     "**Status: discovery + verification record. Nothing here is a reviewed label.** The pool is the existing 30-issuer/event inventory (third-party HF index used for DISCOVERY ONLY, never as evidence or gold; "
     "licence GPL-tagged and provenance unclear: `docs/HF_SOURCE_ASSESSMENT.md`) joined to the SEC AAER order URLs; duplicates were merged per issuer/event earlier (256 releases -> 220 events -> 30 shortlisted). "
     "No bulk download: orders for the screened candidates and the specific filings below were fetched through the rate-limited, cached SEC client. No LLM was used.", "",
     "Ranking criteria (0-2 each, total of 8, **only for candidates whose SEC order was read**): clear task fit; evidence availability; gap in Task 1 coverage; gap in Task 3 categories. "
     "Issuers already in the dataset are excluded to limit overlap. Other candidates are `unscreened`: no score is invented for them.", "",
     "| rank | issuer | AAER | status | fit | evidence | T1 gap | T3 gap | total | note |", "|---|---|---|---|---|---|---|---|---|---|"]
for r in rows[:30]:
    L.append(f"| {r['rank']} | {r['issuer_name']} | {r['AAER_ID']} | {r['status']} | {r['task_fit'] if r['task_fit'] is not None else '-'} | {r['evidence_availability'] if r['evidence_availability'] is not None else '-'} | "
             f"{r['task1_gap'] if r['task1_gap'] is not None else '-'} | {r['task3_gap'] if r['task3_gap'] is not None else '-'} | {r['screen_total_of_8'] if r['screen_total_of_8'] is not None else '-'} | {r['note']} |")
L += ["", "## Verified against SEC originals (5 attempted: 4 accepted, 1 rejected)", "",
      "**Honest note on selection order:** the five attempted were BBSI, HCSG, UPS, Elanco and Plug Power. Plug Power (and BBSI) were carried over from the earlier shortlist and the others were picked after reading order summaries; the 0-2 scores above were assigned afterwards, so they describe the screened set, not a pre-registered ranking. "
      "By these scores Newell Brands (4) outranks Plug Power (2) but its filings were not collected this pass: it is the recommended next candidate.", "",
      "Each case's order text was downloaded, hashed and its quotations re-verified against the stored extracted text (`afb validate`: 0 blocking errors). Third-party text was not used. "
      "CIKs from the HF index were matched to the EDGAR submissions entity name (see each case's `cik_verification`).", "",
      "| source id | kind | document date | accession | retrieved (UTC) | bytes | sha256 |", "|---|---|---|---|---|---|---|"]
for s in add.sources.values():
    L.append(f"| {s.source_id} | {s.kind.value} | {s.document_date} | {s.accession_number or '-'} | {s.retrieved_at} | {s.byte_length:,} | `{s.sha256[:16]}…` |")
L += ["", "Quotations retained (verbatim, offsets into the versioned extracted text): " + str(len(add.evidence)) + f" across {len(add.cases)} cases (`data/versions/additions_v2/evidence.jsonl`; full report `reports/additions_v2/collection_report.md`).", "",
      "## Outcome per candidate (drafts are UNREVIEWED)", ""]
for c in add.cases.values():
    exs = [e for e in add.examples.values() if e.case_id == c.case_id]
    L.append(f"- **{c.issuer_name} ({c.aaer_number})**: " + (", ".join(f"{e.task} -> `{e.proposed_label}`" for e in exs) or "no example built") + ". Not built: " + "; ".join(f"{k}: {v}" for k, v in (c.extra.get('unsupported_tasks') or {}).items()))
L += ["", "## Rejection and reserve reasons", ""] + [f"- **{r['issuer_name']} ({r['AAER_ID']})**: {r['status']}: {r['note']}" for r in rows if r["status"].startswith(("REJECTED", "reserve"))]
L += ["", "## Honest limits", "- Screening used the order *summary* sections; a reserve candidate could look better on a full read.", "- Scores are one assistant's judgement, not a validated instrument.",
      "- Four of five new examples are boundary or disputed under the fixed tier rule (see `review/v3/REVIEW_QUEUE.md`).", ""]
(ROOT / "reports/CANDIDATE_POOL_v2.md").write_text("\n".join(L))
print("ranked", len(rows), "wrote reports/CANDIDATE_POOL_v2.md")
