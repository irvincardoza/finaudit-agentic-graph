"""Per-example VALIDITY RECORDS + a short review queue for dataset v3_draft. Everything here is ASSISTANT-PROPOSED and UNREVIEWED.
Tier rule (fixed before looking at any model result): out_of_scope > disputed > evidence_limited (B != yes) > boundary (C != core or A != yes) > core_preliminary.
Run: PYTHONPATH=src uv run --no-sync python review/v3/make_validity.py"""
import csv, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from afbrecon.datasets.store import load_dataset  # noqa: E402

ds = load_dataset(ROOT / "data/versions/v3_draft")
audit = json.loads((ROOT / "review/v3/audit_notes.json").read_text())["examples"]
recs = []
for ex in ds.examples.values():
    a = audit[ex.example_id]
    links = ds.links_for(ex.example_id)
    notes = (ex.extra or {}).get("drafting_notes", {})
    A, B, C = a["A"]["prelim"], a["B"]["prelim"], a["C"]["prelim"]
    buckets = a["buckets"]
    if C == "out_of_scope": tier, why = "out_of_scope", "task fit is out_of_scope"
    elif "disputed" in buckets: tier, why = "disputed", "label depends on an unapproved rule"
    elif B != "yes": tier, why = "evidence_limited", f"model-visible input sufficient = {B}"
    elif C != "core" or A != "yes": tier, why = "boundary", f"task_fit={C}, full evidence supports label={A}"
    else: tier, why = "core_preliminary", "single mechanism, supported, input sufficient (assistant view only)"
    reviews = ds.reviews_for(ex.example_id)
    recs.append({
        "example_id": ex.example_id, "task": ex.task, "issuer": ds.cases[ex.case_id].issuer_name, "aaer": ds.cases[ex.case_id].aaer_number,
        "proposed_label": ex.proposed_label, "label_origin": ex.annotation_origin,
        "model_input_evidence_ids": [l.evidence_id for l in links if l.visibility.value != "hidden"],
        "hidden_supporting_evidence_ids": [l.evidence_id for l in links if l.visibility.value == "hidden"],
        "task_fit": C, "full_evidence_supports_label": A, "model_visible_input_sufficient": B,
        "human_review_status": ex.review_status.value, "n_human_review_records": len(reviews),
        "ambiguities": notes.get("ambiguities", []) + a.get("extra_ambiguities", []), "alternative_categories": notes.get("alternatives", []),
        "must_decide": a["must_decide"], "evaluation_tier": tier, "tier_reason": why, "gold_label": ex.gold_label})
out = ROOT / "review/v3"
(out / "validity_records.json").write_text(json.dumps({"status": "ASSISTANT-PROPOSED, UNREVIEWED. No human approval exists for any record.", "tier_rule": __doc__.split("\n")[1], "records": recs}, indent=2, ensure_ascii=False) + "\n")
flat_cols = ["example_id", "task", "issuer", "aaer", "proposed_label", "task_fit", "full_evidence_supports_label", "model_visible_input_sufficient", "human_review_status", "evaluation_tier", "tier_reason", "alternative_categories", "ambiguities"]
with open(out / "validity_records.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(flat_cols)
    for r in recs: w.writerow([("; ".join(r[c]) if isinstance(r[c], list) else r[c]) for c in flat_cols])

tiers = {}
for r in recs: tiers.setdefault(r["evaluation_tier"], []).append(r)
L = ["# Review queue: resolve these labels (dataset v3_draft)", "",
     "**Status: assistant's proposals. 0 of %d examples are human-reviewed; nothing is approved; `gold_label` is empty everywhere.** Full per-example fields: `validity_records.csv` (15 rows). "
     "Full packets: `REVIEW_PACKET_blind.html` (do this first) then `REVIEW_PACKET_adjudication.html`." % len(recs), "",
     "## A. Tier counts under the fixed rule", "", "| tier | n | examples |", "|---|---|---|"]
for t in ("core_preliminary", "boundary", "evidence_limited", "disputed", "out_of_scope"):
    rs = tiers.get(t, [])
    L.append(f"| {t} | {len(rs)} | " + "; ".join(f"{r['issuer'].split(',')[0].split(' Inc')[0]} {r['task']}" for r in rs) + " |")
core = tiers.get("core_preliminary", [])
L += ["", f"Task coverage of the core tier: " + ", ".join(f"{t}={sum(1 for r in core if r['task']==t)}" for t in ("task1", "task2", "task3")) + ". **Tasks 1 and 2 have no core-preliminary example**, so any Task 1/2 development result is exploratory and must say so.", "",
      "## B. Four quick confirmations (answer yes / no / escalate; each unlocks a core item)", ""]
for r in core:
    L.append(f"- `{r['example_id']}`: is the dominant mechanism in the description best labelled **{r['proposed_label']}**? (alternatives the assistant saw: {', '.join(r['alternative_categories']) or 'none'})")
L += ["", "## C. Four rule decisions that unlock the rest (one decision each, not one per example)", ""]
def ids(pred): return ", ".join(f"`{r['example_id'].replace('ex_case_', '')}`" for r in recs if pred(r))
L += [f"1. **Task 1 reading and driver-vs-amount rule.** Compare the narrative with the original change (R1) or with the true driver of the restated performance (R2)? If the driver is right and the amount is wrong, is it `true`? Unlocks: {ids(lambda r: r['task']=='task1')}.",
      f"2. **Task 2 scope.** Are passage-only items acceptable when the decisive evidence is outside the passage, and are numeric-only errors in scope? Unlocks: {ids(lambda r: r['task']=='task2')}.",
      f"3. **Task 3 overlap policy.** When two definitions both fit (e.g. impairment, reserve releases, channel stuffing vs nondisclosure) is the item out of scope, double-labelled, or decided by the dominant mechanism? Unlocks: {ids(lambda r: r['task']=='task3' and r['evaluation_tier']=='boundary')}.",
      "4. **Reviewer standard.** Who may approve an example, and how many independent reviewers? (No agreement has been measured; a single LLM-drafted label with a single reviewer is the current ceiling.)", "",
      "## D. How to record answers", "Fill `review_sheet_adjudication.csv` (reviewer name + date required), then `afb review-import <copy of dataset> review/v3/review_sheet_adjudication.csv`. Blind sheets are never imported as approvals. "
      "Until an import happens every example stays `unreviewed` and formal runs reject it.", ""]
(out / "REVIEW_QUEUE.md").write_text("\n".join(L))
print({t: len(v) for t, v in tiers.items()})
