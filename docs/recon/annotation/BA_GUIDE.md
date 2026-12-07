# Business Analyst Annotation Guide (`afbrecon` SEC Audit Benchmark)

> **Welcome & Thank You!** Your independent domain review is the single most important part of this research project. Every label currently in the dataset was drafted by an AI assistant from SEC documents and is **UNREVIEWED** — AI drafts frequently miss subtle accounting rules, table units, or framing issues. **Nothing becomes ground truth until a human reviewer verifies it against the original SEC source.**

No coding, Git, or command-line tools are required to complete this work. Everything you need is plain HTML (opens in Chrome/Edge/Safari) and CSV spreadsheets (opens in Excel or Google Sheets).

---

## 1. What Is in Your Handoff Folder (`data/recon/review/ba_handoff/`)

| Folder / File | Items | What It Is & When to Do It |
|---|---:|---|
| `00_START_HERE_BA_GUIDE.md` / `.html` | — | **Read this first.** Complete rules, cheat sheet, and column definitions. |
| **`batch_1_dev50/`** | **51** | **START HERE (Dev Set).** Contains:<br>1. `PACKET_blind_kappa_subset.html` + `review_sheet_blind_kappa_subset.csv` (**20 items** — do **Pass 1 BLIND** first; Items 1–5 are done live in kickoff!).<br>2. `PACKET_adjudication.html` + `review_sheet_adjudication.csv` (**all 51 items** — do **Pass 2 ADJUDICATION** after finishing the blind sheet). |
| **`batch_2_test_t3_blind_kappa/`** | **18** | **Test Pool Blind Pass.** Stratified 26% blind subset of the 68 new Task 3 cases (issuer-disjoint from `dev50`). Do **before** opening Batch 2A/2B adjudication packets! |
| **`batch_2a_test_t3_part1/`** | **34** | **Test Pool Task 3 (Part 1).** Full adjudication packet + CSV. |
| **`batch_2b_test_t3_part2/`** | **34** | **Test Pool Task 3 (Part 2).** Full adjudication packet + CSV. |
| **`batch_3_new_case_sourcing/`** | Target: ~110 new | **Wave 3 — Completing the Benchmark.** Brief, `dev50` issuer exclusion list, warm SEC candidate leads, and intake template to collect missing `EXPENSE_DEFERRAL`, `EARNINGS_SMOOTHING`, Task 2 contrastive pairs, and Task 1 items. |

**Total existing items ready for review right now:** **119 items** (`51` Dev + `68` Disjoint Test Task 3), including **38 blind double-annotation items** for inter-annotator agreement (Cohen's κ).

---

## 2. The Two-Pass Workflow (Why Order Matters!)

To meet top NLP/AI conference peer-review standards (ACL/EMNLP), we must prove that human labels are reliable and **not rubber-stamped from AI drafts**. Therefore we follow a strict **two-pass protocol**:

1. **Step 1 — Live Calibration (Items 1–5 of `batch_1_dev50` Blind Packet, done together in kickoff):**
   - We walk through 5 representative items together (1 Task 1, 2 Task 2, 2 Task 3) so we agree on every edge case and lock the guideline rules.
2. **Step 2 — Pass 1: Independent BLIND Pass (`PACKET_blind_kappa_subset.html` + `review_sheet_blind_kappa_subset.csv`):**
   - **DO NOT open the adjudication packet/CSV until you finish the blind CSV!**
   - The blind view hides the AI's proposed label, proposed explanation, control tags, and audit flags.
   - A second team member independently completes the exact same blind CSV. We then compute **Cohen's κ** (target κ ≥ 0.70 per task) and resolve every disagreement together.
3. **Step 3 — Pass 2: Full ADJUDICATION Pass (`PACKET_adjudication.html` + `review_sheet_adjudication.csv`):**
   - Open `PACKET_adjudication.html` in your browser alongside `review_sheet_adjudication.csv` in Excel/Google Sheets.
   - For each item: click the **SEC URL**, verify the quote & numbers in the original SEC filing/order (especially table headers, units like `$ in thousands` vs `$ in millions`, and time periods!), read the automated audit warnings, and fill in your verdict.
4. **Step 4 — Return Your Completed CSVs:**
   - Send back the filled `.csv` files (keep exact column headers and `example_id` values unchanged — save as **UTF-8 CSV**, not `.xlsx` if possible, or send `.xlsx` and we will export UTF-8 CSV).

---

## 3. The Three Separate Questions (CRITICAL FOR THE PAPER!)

Every adjudication row asks **three completely independent questions — A, B, and C**. Do NOT conflate them! An item can easily be `A=yes`, `B=no`, `C=core`!

| Question | CSV Column | Allowed Values | Exact Meaning |
|---|---|---|---|
| **A. Supported by full SEC record?** | `annotation_supported` | `yes` / `no` / `unclear` | Looking at **ALL** evidence (model-visible input + hidden SEC order / restatement filings), is the proposed label factually supported? |
| **B. Answerable from model input ALONE?** *(CRITICAL!)* | `input_evidence_sufficient` | `yes` / `no` / `unclear` | Pretend you ONLY see **Section 1 (Model-Visible Input)** — you do NOT know there was an SEC enforcement action or restatement. Could a sharp financial analyst reasonably detect/justify the right label from Section 1 alone? |
| **C. Fits the benchmark task?** | `task_fit` | `core` / `boundary` / `out_of_scope` / `unclear` | Does this example cleanly measure the task as defined in Section 4 below? (`boundary` = valid edge case such as an error-without-fraud or right-driver-wrong-amount case; `out_of_scope` = doesn't belong in this task). |

> **Why Question B (`input_evidence_sufficient`) is HUGE for our paper:**
> Look at **Rollins Q1 2016 (Task 2)**: the passage simply says *"This marks our 40th consecutive quarter of improved revenues and earnings."* The SEC order explicitly calls this misleading because the CFO secretly reduced reserves at quarter-end to hit EPS.
> - **A (`annotation_supported`) = `yes`** (the SEC order quotes this exact sentence as misleading).
> - **B (`input_evidence_sufficient`) = `no`** (a reader seeing ONLY that passage has zero way to know reserves were manipulated behind the scenes!).
> - **C (`task_fit`) = `core`** (classic SEC-cited misleading statement).
>
> Marking **B** honestly allows our paper to separate **passage-detectable misleading narratives** from **external-evidence-dependent cases** — a major scientific finding!

---

## 4. One-Page Decision-Rule Cheat Sheet

### General Rules (All Tasks)
- **G1 — Cite verified evidence only:** Every judgment must rest on specific `Evidence ID(s)` verified against the SEC document. Never guess.
- **G2 — Check the original SEC document (not just flattened text):** Tables in extracted text appear as `a | b | c`. Always check the original SEC PDF/HTML for column headers (`As Previously Reported` vs `As Restated`), units (`thousands` vs `millions`), and periods (`3 months` vs `9 months` vs `FY`).
- **G3 — Settled SEC orders count as ground truth:** Almost all SEC AAERs are settled *"without admitting or denying the findings."* Do **not** reject an example because it was settled.
- **G4 — "No fraud found" / Accounting Error cases:** If the SEC order or audit committee states no fraud was found (e.g., Mattel tax calculation error), do **not** infer fraud intent. Mark `task_fit = boundary` (and for Task 2, prefer `reject` / `out_of_scope` unless the order itself calls the narrative misleading).
- **G5 — Never invent a 6th label:** Never write "unknown", "insufficient evidence", or a custom category in `reviewer_label`. If two rules genuinely conflict or you lack technical certainty, set `reviewer_decision = escalate` and explain why in `reviewer_comment`.

---

### Task 1 — Profit Source Attribution (`attribution_correct`: `true` or `false`)
*Model sees:* `reported_financials`, `restated_financials`, and `management_attribution` (from the original filing's MD&A).

| Rule | Decision Rule |
|---|---|
| **T1-R1 (Reading R2)** | Ask whether management's **stated driver** of the period-over-period performance change still holds once the restated numbers and SEC order are known. *(Do NOT mark `false` merely because original MD&A didn't predict a future restatement.)* |
| **T1-R2 (Direction ≠ Driver)** | Even if revenue still grew after restatement (e.g., Synchronoss FY2016: reported +$48.6M, restated +$53.7M), label `false` if the **stated driver** ("new customers / new licenses") is contradicted by the restated driver ("Openwave acquisition +$40.9M; license revenue improperly recognized"). |
| **T1-R3 (Right Driver, Wrong Amount = `true`)** | If management identified the **true driver** (e.g., Mattel Q3 2017 tax valuation allowance), even though the dollar amount was misstated, label **`true`** and mark `task_fit = boundary`. |
| **T1-R5 & T1-R6 (Units & Signs)** | Verify reported vs. restated figures match the same concept, period length, and unit. Check adjustment **signs** (`+` increases a line, `-` decreases it). |
| **T1-R7 (Balanced Negatives = `true`)** | Valid `true` examples include: (a) right-driver-wrong-amount (`T1-R3`), and (b) **unrelated restatement** where the specific line item management explained had **zero adjustment** in the restatement bridge (e.g., Mattel net sales). |

---

### Task 2 — Misleading Narrative Detection (`is_misleading`: `true` or `false`)
*Model sees:* **`passage` ONLY** (zero restatement numbers, zero SEC order text).

| Rule | Decision Rule |
|---|---|
| **T2-R1 (Strong Positive = `true`)** | The SEC order directly quotes or paraphrases this passage and finds it false/misleading → `true`, `task_fit = core`. |
| **T2-R2 (Inferred Positive = `true`)** | Order doesn't quote the passage verbatim, but the passage's **specific claim** depends directly on the misstated item (e.g., touting EBITDA growth driven by procurement savings that the SEC found were prematurely booked) → `true` (`core` if concrete, else `boundary`). |
| **T2-R3 (Numeric-Only Error)** | If the narrative reasoning is accurate and only a single figure was off due to an accounting error with no SEC framing finding → prefer `reject` (`out_of_scope`) or flag `boundary` in comment. |
| **T2-R4 (Matched Controls = `false`)** | Valid `false` negatives must come from real filings (never fabricated): **(a) `corrected_narrative`** (same issuer's restated 10-K/A or later 10-K discussing the same period with corrected drivers), **(b) `clean_period`** (same issuer, outside all AAER & restated periods), or **(c) `matched_peer`** (same SIC + fiscal year, no AAER, no Item 4.02 restatement within 3 years). Verify the control condition actually holds in the filing! |
| **Question B Check** | Always set `input_evidence_sufficient = no` when a passage sounds completely normal on its own and can only be flagged using hidden SEC/restatement knowledge; set `yes` when the passage itself shows selective omission, internal contradiction, or suspicious/unreconciled framing. |

---

### Task 3 — Fraud Pattern Classification (`fraud_category`: EXACTLY 5 Labels)
*Model sees:* `misconduct_description` (SEC order / litigation release excerpt).
Copy-paste one of these **exact UPPER_SNAKE_CASE strings** (no spaces, no typos):

1. `REVENUE_TIMING`
2. `ACCOUNTING_ESTIMATE`
3. `EARNINGS_SMOOTHING`
4. `EXPENSE_DEFERRAL`
5. `NARRATIVE_DISTORTION`

#### The 3 Overlap Traps (Read Carefully!)

| Trap | If the SEC Finding Is... | Choose THIS Label | Why / Example |
|---|---|---|---|
| **Trap 1 (T3-R1): Fictitious Metrics vs. Booked Revenue** | Falsified **non-GAAP or operational metric** (users, circulation, backlog, core sales growth, production capacity) | **`NARRATIVE_DISTORTION`** | Not a GAAP revenue line item (e.g., Newell Brands core sales growth, Compass Minerals capacity). If fictitious sales were **booked as GAAP revenue**, use **`REVENUE_TIMING`**. |
| **Trap 2 (T3-R2): Reserves** | Reserve built/released ("cookie-jar") or manual quarter-end adjustments **explicitly tied to hitting consensus EPS or internal targets** | **`EARNINGS_SMOOTHING`** | Target-driven smoothing across periods (e.g., Rollins, Interface). If the finding is simply an **unsupported/erroneous reserve calculation** with NO target-hitting pattern, use **`ACCOUNTING_ESTIMATE`**. |
| **Trap 3 (T3-R3 & T3-R6): Impairments & Cost Reductions** | **Postponing** a loss/impairment already known to be required, failing to accrue known liabilities, improperly capitalizing expenses, OR **prematurely booking supplier rebates/cost savings** to lower COGS | **`EXPENSE_DEFERRAL`** | Timing/understatement of expenses (e.g., Kraft Heinz rebates, Fifth Third delayed loan impairment, GTT moving expenses to prepaid). If the finding is about biased **inputs/assumptions** of an impairment model, use **`ACCOUNTING_ESTIMATE`**. |

#### Two Extra Task 3 Rules
- **T3-R4 (`NARRATIVE_DISTORTION` is NOT a catch-all):** Almost every AAER says filings were "materially misleading." Use `NARRATIVE_DISTORTION` **only** when NO specific booked accounting entry is the dominant mechanism. If a revenue/expense/estimate misstatement happened and disclosures merely repeated it, label the accounting entry's category!
- **T3-R5 (Multi-mechanism orders):** Pick the mechanism with the **largest stated financial impact** (if impact is unstated, pick the first-listed primary finding). Write the runner-up in `reviewer_comment` as `secondary_category=<LABEL>` (for analysis only — never in `reviewer_label`).
- **T3-R8 (Explanations):** Explanations should state the **accounting mechanism** (what was done to which account in which period), **not** SEC statute numbers (e.g., Section 17(a)).

---

## 5. Exact Spreadsheet Rules (So Your CSV Imports Cleanly on Try #1)

Our automated validation script (`afb review-import`) checks every row strictly. Following these 6 rules guarantees **zero import errors**:

1. **Do NOT edit read-only columns** (`sheet_type`, `example_id`, `task`, `case_id`, `issuer`, `model_visible_input_json`, `proposed_label`, `proposed_explanation`).
2. **Every reviewed row MUST fill these 3 identity fields:**
   - `reviewer_name`: Your name or agreed consistent ID (e.g., `Alex_BA` — same exact spelling on every row!).
   - `reviewed_at`: ISO date `YYYY-MM-DD` (e.g., `2026-11-24`).
   - `reviewer_background`: Brief truthful credentials (e.g., `Business Analyst, 5 yrs financial analysis & audit`). Copy down every row.
3. **Choosing `reviewer_decision` (Adjudication CSV ONLY):**
   - `approve` → You agree with BOTH `proposed_label` AND `proposed_explanation`.
     - **MUST** fill `annotation_supported` (`yes`/`unclear`, NEVER `no`), `task_fit` (`core`/`boundary`/`unclear`, NEVER `out_of_scope`), and `input_evidence_sufficient` (`yes`/`no`/`unclear`).
     - **MUST leave `reviewer_label` and `reviewer_explanation` BLANK!** (The importer rejects `approve` if you put an override in either column.)
   - `revise` → You want to keep the item in the benchmark, but change the label, the explanation, or both!
     - **MUST** fill `reviewer_label` (if changing label — use `true`/`false` or exact UPPER_SNAKE_CASE Task 3 label) and/or `reviewer_explanation` (if fixing the explanation, e.g., fixing an unsupported number or mechanism).
     - Also fill `annotation_supported`, `task_fit`, and `input_evidence_sufficient`.
   - `reject` → Item is factually wrong, out of scope, broken control, or unusable. Explain briefly in `reviewer_comment`.
   - `escalate` → Two guideline rules conflict, SEC filing is ambiguous, or you want the team/professor to review together. Write the conflicting rule IDs in `reviewer_comment`.
   - *(Leave `reviewer_decision` completely BLANK if you haven't reviewed that row yet — blank rows are safely ignored.)*
4. **`supporting_evidence_ids`:** Copy-paste one or more exact Evidence IDs from the `evidence_ids_in_packet` column (or Section 2 of the HTML packet), separated by commas (e.g., `ev_case_rol_aaer4294_rol_aaer1, ev_case_rol_aaer4294_rol_10q`). Exact spelling matters — no invented IDs!
5. **`reviewer_comment`:** Always note the rule ID(s) you used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE; verified on p.4 of AAER PDF`).
6. **Excel Auto-Format Warning (Task 1 & Task 2):** Excel sometimes auto-capitalizes `true`/`false` to `TRUE`/`FALSE` — that's fine (our importer handles case-insensitively), **just don't let Excel turn dates into `MM/DD/YY`** if avoidable (`YYYY-MM-DD` is best; format `reviewed_at` as Text).

---

## 6. Per-Item Checklist (Target Pace: 3–6 Minutes / Item)

1. Open the HTML packet in your browser and the matching CSV in Excel/Google Sheets side-by-side.
2. Read **Section 1 (Model-Visible Input)** first — immediately ask yourself **Question B**: *"If I only saw this text, could I tell the answer?"*
3. Click the **SEC URL** in Section 2 and `Ctrl+F` the quoted phrase to confirm the quote, numbers, units, and period headers in the real SEC document (Rule G2).
4. *(Pass 2 Adjudication only)* Read the **AI Draft Proposal** and any yellow **Automated Audit Flags** (`category_cue_overlap`, `explanation_amount_unsupported`, `multi_mechanism_order`, `no_fraud_finding`). Never blindly agree with the AI!
5. Fill Questions **A, B, C**, `supporting_evidence_ids`, `reviewer_decision` (plus overrides if `revise`), and `reviewer_comment` with rule IDs.
6. Flag anything genuinely ambiguous with `escalate` — we will resolve escalated items together in a quick 20-minute adjudication call.

---

## 7. Quick Verification Example (How a Completed Row Looks)

| Field | Example 1: Rollins T2 (`approve` with `B=no`) | Example 2: Rollins T3 (`approve` with overlap note) | Example 3: Fixing an AI draft (`revise`) |
|---|---|---|---|
| `annotation_supported` | `yes` | `yes` | `no` |
| `task_fit` | `core` | `core` | `core` |
| `input_evidence_sufficient` | `no` | `yes` | `yes` |
| `reviewer_label` | *(blank — approving draft)* | *(blank — approving draft)* | `EXPENSE_DEFERRAL` |
| `reviewer_explanation` | *(blank — approving draft)* | *(blank — approving draft)* | `Prematurely recognized supplier rebates tied to future commitments, understating COGS.` |
| `supporting_evidence_ids` | `ev_case_rol_aaer4294_rol_10q, ev_case_rol_aaer4294_rol_aaer1` | `ev_case_rol_aaer4294_rol_aaer1` | `ev_case_example_aaer1` |
| `reviewer_decision` | `approve` | `approve` | `revise` |
| `reviewer_background` | `Business Analyst, financial reporting` | `Business Analyst, financial reporting` | `Business Analyst, financial reporting` |
| `reviewer_comment` | `T2-R1; SEC order quotes sentence p.3; passage alone gives no clue (B=no)` | `T3-R2; reserve cuts tied to consensus EPS; secondary_category=ACCOUNTING_ESTIMATE` | `T3-R6; AI mislabeled as REVENUE_TIMING; mechanism is COGS understatement` |
| `reviewer_name` | `BA_1` | `BA_1` | `BA_1` |
| `reviewed_at` | `2026-11-24` | `2026-11-24` | `2026-11-24` |
