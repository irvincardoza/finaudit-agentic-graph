# Kickoff Meeting Agenda & Decision Checklist (Host Guide — 45 Minutes)

> **For the meeting host (you).** Use this agenda in today's meeting with the Business Analyst (BA) to align on rules, lock the 6 open guideline choices, calibrate live on 5 real examples, and kick off labeling with zero ambiguity.

---

## 0. Before the Meeting (2-Minute Prep)
1. Share the entire folder **`review/ba_handoff/`** with the BA (zip it or upload to Google Drive / OneDrive / GitHub).
2. Open two browser tabs ready for screen-share:
   - `review/ba_handoff/00_START_HERE_BA_GUIDE.html`
   - `review/ba_handoff/batch_1_dev50/PACKET_blind_kappa_subset.html`
3. Open `review/ba_handoff/batch_1_dev50/review_sheet_blind_kappa_subset.csv` in Excel or Google Sheets.
4. Keep **TWO separate copies** of every `review_sheet_blind_kappa_subset.csv` — one for the BA (`..._BA.csv`) and one for the second annotator (you or a teammate, `..._Annotator2.csv`) so neither sees the other's blind answers!

---

## 1. Meeting Walkthrough (45 Minutes)

### Part A — Context & Goals (Minutes 0–8)
- **Why we need their expertise:** We are building an ACL-grade SEC financial audit benchmark + neuro-symbolic auditing framework (`TNS-AuditGraph`). Currently we have **119 SEC-sourced items drafted by an AI** (`51` dev + `68` issuer-disjoint test Task 3) — **0 are human-verified**. Peer reviewers require verified human gold labels, inter-annotator agreement (Cohen's κ ≥ 0.70), and clean issuer-disjoint test data (~220–270 items total by **Dec 5**).
- **What makes their work uniquely valuable:**
  1. Verifying labels & accounting mechanisms against real SEC filings/orders.
  2. Rating **`input_evidence_sufficient`** (Question B — whether a passage is detectably misleading on its own vs. requiring external SEC evidence). This is a core scientific contribution of our paper.
  3. Helping source/verify the missing issuer-disjoint SEC cases (`EXPENSE_DEFERRAL`, `EARNINGS_SMOOTHING`, and Task 2 matched pairs).

### Part B — Lock the 6 Guideline `[choice]` Rules Together (Minutes 8–20)
Walk through the 6 explicitly marked `[choice]` rules from `docs/annotation/GUIDELINE.md` and confirm the BA agrees (record any edits in `docs/annotation/GUIDELINE.md` right after the meeting so the guideline is **frozen as v1.0**!):

| # | Rule ID | Question to Confirm | Recommended Default (Lock This Unless BA Objects) |
|---|---|---|---|
| 1 | **G4** | **"No fraud found" / pure accounting error cases** (e.g., Mattel tax valuation allowance error where the audit committee explicitly found no fraud) | Keep as `task_fit = boundary` in Task 1/3; for **Task 2**, prefer `reject` / `out_of_scope` unless the SEC order explicitly calls the narrative misleading. |
| 2 | **T1-R1** | **Task 1 interpretation** (Reading R1: did original MD&A explain the future restatement? vs. Reading R2: does management's stated driver still hold after restatement?) | **Reading R2** (R1 makes 100% of original filings `false` trivially). |
| 3 | **T1-R3** | **Task 1 "Right driver, wrong amount"** (e.g., Mattel named the tax valuation allowance as the driver, but understated its dollar amount by $109M) | **`true` + `task_fit = boundary`** (tests *source attribution*, not measurement; also gives natural balanced negatives). |
| 4 | **T2-R3** | **Task 2 "Numeric-only error"** (accurate narrative reasoning, just a wrong dollar amount due to an accounting error, no framing finding) | **Exclude (`reject` / `out_of_scope`)** or mark `boundary` (Task 2 tests *misleading narrative framing*, not arithmetic errors). |
| 5 | **T3-R1/R2/R3** | **Task 3 Overlap Tie-Breakers** (non-GAAP metric → `NARRATIVE_DISTORTION`; target-driven cookie-jar reserves → `EARNINGS_SMOOTHING`; delayed impairment or premature supplier rebates → `EXPENSE_DEFERRAL`; largest financial impact wins multi-mechanism orders) | **Adopt all 3 tie-breakers verbatim** + log runner-up in `reviewer_comment` as `secondary_category=<LABEL>`. |
| 6 | **T3-R8** | **Task 3 gold explanation style** (accounting mechanism vs. SEC statute citations) | **Accounting mechanism** (what was done to which account in which period; omit SEC statute numbers). |

### Part C — Live Calibration on 5 Real Examples (Minutes 20–38)
Open `batch_1_dev50/PACKET_blind_kappa_subset.html` — Items 1 through 5 are specifically curated as **`LIVE_CALIBRATION_5`**! Walk through all 5 live with the BA (don't look at the adjudication sheet yet; look at the blind input & SEC evidence, discuss what each of you would choose, and then confirm against the rules):

1. **Item 1 — `ex_case_sncr_aaer4302_t1` (Synchronoss, Task 1):**
   - *Teaching point:* Revenue STILL grew after restatement (+$48.6M reported → +$53.7M restated), **yet** management credited "new customers / new licenses" while the restated driver was the Openwave acquisition (+$40.9M). Demonstrates **T1-R2 (direction ≠ driver)** → `false`, and check **Question B** (can you see the true driver from the reported vs. restated table alone without the hidden footnote? Probably `no` or `unclear` — align!).
2. **Item 2 — `ex_case_rol_aaer4294_t2` (Rollins Q1 2016, Task 2 Positive):**
   - *Teaching point:* Passage says *"40th consecutive quarter of improved revenues and earnings."* SEC order explicitly calls this misleading (**T2-R1** → `true`), **AND** Question B is **`input_evidence_sufficient = no`** because no analyst reading only that paragraph could detect hidden quarter-end reserve cuts!
3. **Item 3 — `ex_case_sncr_aaer4302_t2_ctrl` (Synchronoss Restated FY2016, Task 2 Control):**
   - *Teaching point:* Corrected narrative from the restating 10-K (**T2-R4(a)** → `false`). Also mention that in Pass 2 adjudication, an automated audit flag (`explanation_amount_unsupported`) catches a wrong number in the AI's draft explanation — showing why we MUST verify AI drafts and use `revise` when needed!
4. **Item 4 — `ex_case_rol_aaer4294_t3` (Rollins, Task 3):**
   - *Teaching point:* **Trap 2 (T3-R2)** — mentions reserves, which could look like `ACCOUNTING_ESTIMATE`, **but** the SEC order ties the reserve cuts directly to meeting Wall Street consensus EPS → **`EARNINGS_SMOOTHING`** (note `secondary_category=ACCOUNTING_ESTIMATE` in comment).
5. **Item 5 — `ex_case_khc_aaer4248_t3` (Kraft Heinz, Task 3):**
   - *Teaching point:* **Trap 3 (T3-R6)** — uses the word *"premature"* (which fools people into `REVENUE_TIMING`), **but** it was premature recognition of *supplier rebates / cost reductions* (understating COGS) → **`EXPENSE_DEFERRAL`**!

### Part D — Milestones, Ownership & Next Check-In (Minutes 38–45)
Agree on concrete deliverables and dates (targeting full reviewed benchmark ready by **Dec 3–5** so final model runs & ACL writing have a full 10 days!):

| Wave | Deliverable | Items | Owner(s) | Target Date |
|---|---|---:|---|---|
| **Wave 1A** | `batch_1_dev50` Blind Pass (Items 6–20) + Cohen's κ check | 15 | BA + 2nd Annotator (independent!) | **Nov 24–25** |
| **Wave 1B** | `batch_1_dev50` Full Adjudication (all 51 items) + `afb review-import` | 51 | BA (+ 20-min adjudication call on disagreements) | **Nov 26–27** |
| **Wave 2A** | `batch_2_test_t3_blind_kappa` (18 items) + Cohen's κ check | 18 | BA + 2nd Annotator (independent!) | **Nov 28–29** |
| **Wave 2B** | `batch_2a` (34) + `batch_2b` (34) Full Adjudication (all 68 disjoint Test T3) | 68 | BA | **Nov 30–Dec 1** |
| **Wave 3** | New-case sourcing (`batch_3_new_case_sourcing`): ~17 `EXPENSE_DEFERRAL`, ~20 `EARNINGS_SMOOTHING`, ~40 issuer-disjoint Task 2 pairs (starting from the 68 `batch_02` issuers + warm leads!), ~25–36 Task 1 items → pipeline build → BA review | ~100–130 | BA (sourcing + review) + Team (running `afb collect build` & `afb audit`) | **Nov 27–Dec 5** (in parallel with Wave 2!) |

---

## 2. Commands YOU Run After the BA Sends Back CSVs

```powershell
# 1. Compute Cohen's kappa on the independent blind pass (excluding the 5 live calibration items):
$env:PYTHONPATH="src"
.venv\Scripts\python.exe scripts\analysis\compute_agreement.py `
    review\ba_handoff\batch_1_dev50\review_sheet_blind_BA.csv `
    review\ba_handoff\batch_1_dev50\review_sheet_blind_Annotator2.csv `
    --exclude-calibration `
    --out reports\agreement_dev50.md

# 2. Validate & import the BA's completed dev50 adjudication CSV (dry-check errors first automatically):
.venv\Scripts\python.exe -m afbrecon.cli review-import `
    data\versions\dev50 `
    review\ba_handoff\batch_1_dev50\review_sheet_adjudication_BA.csv

# 3. Validate & import the BA's completed batch_02 (Test Pool Task 3) adjudication CSVs:
.venv\Scripts\python.exe -m afbrecon.cli review-import `
    data\versions\batch_02 `
    review\ba_handoff\batch_2a_test_t3_part1\review_sheet_adjudication_BA.csv

.venv\Scripts\python.exe -m afbrecon.cli review-import `
    data\versions\batch_02 `
    review\ba_handoff\batch_2b_test_t3_part2\review_sheet_adjudication_BA.csv

# 4. Check formal dataset readiness (verifies 0 blocking issues and counts human-accepted items):
.venv\Scripts\python.exe -m afbrecon.cli validate data\versions\dev50
```

> **Privacy Reminder:** Before pushing to GitHub, remember that filled review CSVs contain `reviewer_name` — keep filled sheets out of public commits if the BA prefers privacy (or agree on an anonymized reviewer ID like `BA_01` and `ANNOTATOR_02` during today's meeting!).
