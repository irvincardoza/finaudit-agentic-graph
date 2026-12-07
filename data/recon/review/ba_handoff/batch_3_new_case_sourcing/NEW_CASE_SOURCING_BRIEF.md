# Wave 3: New-Case Sourcing Brief (Completing the Issuer-Disjoint Test Set)

> **Goal:** Expand our already-built **119 items** (`51` Dev + `68` Disjoint Test Task 3) into a balanced, **~230–270 human-verified item ACL benchmark** with **zero issuer overlap** between Dev (`dev50`) and Test.

---

## 1. Exact Quotas Needed to Complete the Test Set

We already have **68 issuer-disjoint Task 3 items** ready for review in `batch_2a` + `batch_2b`, broken down as:
- `REVENUE_TIMING`: **25** *(enough for a 20/class balanced test set!)*
- `ACCOUNTING_ESTIMATE`: **23** *(enough!)*
- `NARRATIVE_DISTORTION`: **17** *(nearly enough — 3–5 more nice to have)*
- `EXPENSE_DEFERRAL`: **3** *(BIGGEST GAP — need ~17 more!)*
- `EARNINGS_SMOOTHING`: **0** *(BIGGEST GAP — need ~20 more!)*

### Priority Order for New-Case Sourcing

| Priority | Target Split & Category | Need | Why It Matters Most |
|---|---|---:|---|
| **P1A** | **Task 3 Test — `EXPENSE_DEFERRAL`** | **~17 SEC AAER cases** | Balances Test Task 3 to ~20/class across all 5 fraud categories (100 total). |
| **P1B** | **Task 3 Test — `EARNINGS_SMOOTHING`** | **~20 SEC AAER cases** | Currently 0 in the Test pool! Needed for balanced 5-class macro-F1. |
| **P1C** | **Task 2 Test — Contrastive Matched Pairs** | **~35–40 pairs (= 70–80 items)** | Biggest weakness in AuditFraudBench (100% positive in original paper!). Pairs enable **Pair Accuracy** & McNemar/clustered significance tests. |
| **P2** | **Task 1 Test — Balanced Profit Attribution** | **~25–36 items (~50/50 `true`/`false`)** | Dev currently has only n=4! Adding ~30 balanced restatement items makes Task 1 statistically meaningful (or keeps Task 2+3 as flagship if timeline tightens). |

---

## 2. HARD CONSTRAINT: Strict Issuer Disjointness!

**NEVER pick any of the 39 issuers already in `dev50` for the Test Set!**
Check **`dev50_issuer_exclusion_list.csv`** before logging any lead (especially avoid **Kraft Heinz, Rollins, Synchronoss, Mattel, Compass Minerals**, and the 34 other `dev50` Task 3 companies).

> **HUGE SHORTCUT FOR TASK 2 & TASK 1!**
> The **68 issuers in `batch_2a` & `batch_2b`** are ALREADY issuer-disjoint from `dev50` AND their SEC AAER orders are ALREADY downloaded in our repository!
> You can immediately mine **15–25 Task 2 matched pairs and 10–15 Task 1 restatement items directly from those 68 `batch_02` issuers** (for example: *Plug Power AAER-4452, CPI Aerostructures AAER-4510, Under Armour AAER-4220, Super Micro AAER-4161, Pareteum AAER-4247, HF Foods AAER-4506, Lordstown Motors AAER-4490, Cronos Group AAER-4357, UPS AAER-4542, Comscore AAER-4091, Weatherford AAER-3806, Hertz AAER-4012 [wait: Hertz is in dev50 — check exclusion list!]*).

---

## 3. Warm Leads Already Waiting in `existing_uncollected_leads.csv`

Before searching SEC.gov from scratch, check **`existing_uncollected_leads.csv`** in this folder! It contains **13 pre-filtered, issuer-disjoint SEC AAER leads** already extracted from our candidate inventory (0 overlap with `dev50` or `batch_02`), including high-value P1 leads:
- **Healthcare Services Group, Inc.** (`AAER-4244`, 2021-08-24) — unaccrued litigation loss contingencies → prime **`EXPENSE_DEFERRAL`** (or `EARNINGS_SMOOTHING` if tied to EPS targets; verify PDF!).
- **National Energy Services Reunited Corp.** (`AAER-4514`, 2024-08-28) — understated accounts payable & accrued liabilities → prime **`EXPENSE_DEFERRAL`**.
- **Barrett Business Services, Inc.** (`AAER-3977`, 2018-09-20) — misclassified/underreported workers' comp expense + restated FY2013/2014 → prime **`EXPENSE_DEFERRAL` + Task 1 + Task 2**!
- **Koppers Holdings Inc.** (`AAER-4360`, 2022-11-01) — delayed $48.1M vendor payments to meet debt/leverage targets → check **`EARNINGS_SMOOTHING` / `NARRATIVE_DISTORTION`**.
- **Fluor Corporation** (`SEC 2023-170`, Release `34-98292`) — omitted known project costs + restated FY2016–FY2018 → prime **Task 1 + Task 2 + Task 3**.
- **Archer-Daniels-Midland (ADM)** (2026 settlement, restated 2023 10-K/A) — Nutrition segment attribution → prime **Task 1 + Task 2**.
- **General Electric (`AAER-4194`)**, **HP Inc. (`AAER-4183`)**, **Tandy Leather (`AAER-4228`)**, **AAR Corp. (`AAER-4550`)**, **Barclays (`AAER-4344`)**.

---

## 4. SEC Search Recipes (How to Find Clean Additional Cases Fast)

Use the SEC AAER index (`https://www.sec.gov/divisions/enforce/friactions`) or EDGAR Full-Text Search (`https://www.sec.gov/edgar/search/`):

### A. Finding `EXPENSE_DEFERRAL` AAERs (Need ~17)
Search SEC AAERs (2015–2025) for these phrases:
- `"improperly capitalized"` / `"capitalized operating expenses"` / `"moved expenses to prepaid"`
- `"failed to accrue"` / `"unrecorded liabilities"` / `"loss contingency"` / `"failed to record expenses"`
- `"delayed impairment"` / `"failed to record goodwill impairment"` / `"untimely impairment"`
- `"prematurely recognized"` + `"rebates"` / `"vendor credits"` / `"cost reductions"` / `"understated cost of goods sold"`

### B. Finding `EARNINGS_SMOOTHING` AAERs (Need ~20)
Search SEC AAERs (2015–2025) — especially the **SEC "EPS Initiative"** (2020–2024)! — for:
- `"EPS Initiative"` / `"consensus EPS"` / `"meet or exceed"` + `"analysts' estimates"`
- `"cookie jar"` / `"cookie-jar"` / `"excess reserves"` / `"released reserves"` / `"unsupported manual"` + `"adjustments"`
- `"round up"` + `"EPS"` / `"penny"` + `"consensus"` / `"earnings management"` + `"reserves"`
- *Note:* Always confirm the order ties the reserve/accrual adjustment to hitting an earnings/EPS target (Guideline **T3-R2**).

### C. Building High-Value **Task 2 Contrastive Pairs** (Need ~35–40 Pairs = 70–80 Items)
Each pair MUST have **1 Positive (`true`) + 1 Matched Control (`false`)** of roughly similar length (1–3 paragraphs from MD&A or earnings/10-K/10-Q narrative):

- **CRITICAL SCIENTIFIC DESIGN GOAL FOR TASK 2:**
  In `dev50`, 4 of 7 positives were completely undetectable from the passage alone (`input_evidence_sufficient = no`), which makes *every* model fail equally. For our Test Set, aim for **at least 50–60% of Task 2 pairs to be `input_evidence_sufficient = yes` (passage-detectable!)**, where a sharp analyst reading the passage CAN spot red flags such as:
  1. **Quantified-vs-vague or selective framing:** Highlighting a flattering non-GAAP/adjusted figure while burying or contradicting GAAP numbers/costs mentioned in the same paragraph.
  2. **Internal numeric tension / arithmetic mismatch:** Claiming strong organic/margin growth while quoted component numbers in the passage show acquisition/one-time/cost-shift drivers or declining cash/margins.
  3. **Omitted baseline / cherry-picked metric comparison:** Touting a streak or percentage jump without disclosing a changed methodology or one-time benefit hinted in the passage.
  - Keep ~30–40% as **external-evidence-dependent (`input_evidence_sufficient = no`)** (classic Rollins-style cases) too — because measuring model accuracy **stratified by `input_evidence_sufficient = yes` vs `no`** is one of our paper's sharpest contributions!

- **Matched Control Recipes (pick (a) or (b) whenever possible — same issuer!):**
  - **(a) `corrected_narrative` (BEST!):** Same issuer's restated 10-K/A or later 10-K MD&A discussing the **exact same fiscal period**, now transparently stating the corrected drivers and numbers.
  - **(b) `clean_period`:** Same issuer's MD&A for a fiscal period strictly **outside** all AAER and restated periods, with similar topic/length.
  - **(c) `matched_peer`:** Peer company with the **same 4-digit SIC code and fiscal year**, verified to have **no AAER** and **no Item 4.02 restatement 8-K within 3 years**.

### D. Building Balanced **Task 1 Profit Attribution** Items (Need ~25–36 Items)
Prefer cases with a **clear restatement footnote bridge** ("As Previously Reported" | "Adjustments" | "As Restated") in a 10-K/A or subsequent 10-K:
- **Positives (`attribution_correct = false`, ~15–18 items):** Original MD&A attributes a revenue/operating-income/margin change to organic/operational drivers, while the restatement table + AAER show the change came from improper accounting or a different driver.
- **Negatives (`attribution_correct = true`, ~15–18 items):**
  - **`unrelated_restatement` (T1-R7(b)):** In the same restatement table, pick a major line item (e.g., a clean segment or clean line) whose adjustment column is **`0` / `—`**, paired with management's original MD&A explanation of that line!
  - **`right_driver_wrong_amount` (T1-R3):** Management identified the right driver, only the dollar magnitude was misstated (`task_fit = boundary`).

---

## 5. How to Log Leads in `new_case_sourcing_template.csv`

You do **NOT** need to write JSON or copy giant text blocks! Just fill one row per candidate item in `new_case_sourcing_template.csv` with:
1. `target_task` (`task1`, `task2_pos`, `task2_ctrl`, or `task3`) & `target_label_or_control`
2. `issuer_name`, `cik`, and confirm `verified_not_in_dev50 = yes`
3. Direct SEC URLs (`aaer_url`, `original_filing_url`, `restated_or_control_filing_url`)
4. `key_passage_or_finding_pointer` (page number / Item 7 heading + first 10 words of the quote so our pipeline can auto-extract & quote-verify the exact substring!)
5. `expected_input_evidence_sufficient` (`yes` / `no` / `unclear`) & `financial_impact_usd`

Send the sheet back in batches of 15–20 leads — our engineering pipeline (`afb collect build` + `afb audit`) will download the SEC filings, verify 100% exact quotes, and generate clean HTML adjudication packets for your final human sign-off!
