# Data card: `task4_v1` (Task 4, misstatement localization)

| Field | Value |
|---|---|
| Built by | `scripts/recon/data/build_task4.py`. It uses live SEC (cached, rate-limited, declared User-Agent) and no LLM. Build report: `docs/recon/reports/collection/task4_v1/collection_report.md` |
| Cases | 50 kept of 103 Task 3 cases from `dev50` and `batch_02`. Excluded: 27 with no resolvable CIK (EDGAR exact-name match only), 26 with no restatement table whose Task 3 label is not NARRATIVE_DISTORTION |
| Input | The Task 3 misconduct description (SEC order or litigation-release excerpt), unchanged |
| Label | A set of `ACCOUNT:direction` pairs over 18 statement-line accounts (`src/finaudit/recon/task4/accounts.py`). The direction refers to the originally reported amount. The empty set means no booked account was misstated |
| Label candidates | Deterministic, from the issuer's own restatement tables in the corrective 10-K/A, 10-Q/A or next 10-K, filed within [AAER − 6y, AAER + 1y] (rules below). Each proposed account carries up to 5 verbatim table rows as `label_support` evidence with verified offsets |
| Label distribution (candidates) | 10 empty; set sizes 1-8 (median 2). The most frequent accounts are accrued liabilities/reserves, revenue, cost of revenue, goodwill/intangibles and receivables (17 of 18 accounts occur) |
| Review status | **All 50 UNREVIEWED.** Gold requires a human pruning pass (`docs/recon/annotation/TASK4_REVIEW.md`, about 2-3 minutes per item) through `afb review-import`. 11 items carry a `review_flags` warning, where the table direction contradicts the narrative's own account words |
| Shortcut baselines (on candidates) | Keyword (accounts named in the text, earnings-inflating direction): F1 0.151. Majority set (empty): F1 0.200 |
| Known limitations | (1) Combined adjustment columns can mix the misconduct with presentation changes; Volt's gross-net gross-up is the example, and these cases are flagged for the reviewer. (2) The 32 candidates whose Task 3 label is still an unreviewed draft. (3) Pre-XBRL and non-registrant cases drop out for lack of a CIK. (4) The restatement can cover more than the AAER's mechanism, which the human pruning step removes |
| Leakage | The restatement filings are label evidence only and never model-visible. The input is the same text as Task 3. `afb validate` reports 0 errors |

**Candidate rules (`src/finaudit/recon/task4/restatement.py`):**
- **Which tables count.**
  - A table qualifies when its header names an originally reported column and a corrected or adjustment column, and the 2,000 chars before it cite an error or restatement.
  - Excluded: adoption or reclassification tables without error language (checked on the header plus the 300 chars before it), cash-flow, equity and comprehensive-income tables, and headers that contain amounts.
- **Which columns count.**
  - Original/restated column pairs come from the header cell positions.
  - Presentation, reclassification and discontinued-operations adjustment columns are removed from the correction when the cells align and the row sums check.
- **How rows become accounts.**
  - Totals and derived lines are excluded.
  - Contra rows (allowances, accumulated depreciation) invert the direction.
- **Which accounts are proposed.**
  - An account is proposed when it holds at least 5% of the case's total adjustment (25% for tax lines, which move in almost every restatement as a knock-on).
  - Each account gets one direction, set by the net signed misstatement.
