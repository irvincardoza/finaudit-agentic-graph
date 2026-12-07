# Collection and live-source validation report

> Real public SEC documents, downloaded through the rate-limited, cached SEC client. **All labels/explanations are UNREVIEWED drafts (LLM-proposed). A successful download or quote match is not a verified label.**

Spec `curation/additions_v1.json` sha256 `0b5f758bbd86727a…`; built 2026-11-15T11:36:57+00:00.

## 1. Real documents downloaded

| source_id | kind | form | accession | doc date | bytes | sha256 (first 16) | retrieved_at (UTC) | text extraction |
|---|---|---|---|---|---|---|---|---|
| src_case_khc_aaer4248_aaer | AAER | AAER order (corrected) | - | 2021-09-03 | 239,051 | 6a707435b3af5def | 2026-11-15T11:33:37+00:00 | ok |
| src_case_khc_aaer4248_orig10k | 10-K | 10-K FY2017 (original) | 0001637459-18-000015 | 2018-02-16 | 4,524,281 | 2645b00b5f2c5723 | 2026-11-15T11:34:16+00:00 | ok |
| src_case_khc_aaer4248_rest10k | 10-K | 10-K FY2018 (contains the restatement of FY2015-FY2018 quarters) | 0001637459-19-000049 | 2019-06-07 | 11,894,093 | 2639316a15ec1ca8 | 2026-11-15T11:34:17+00:00 | ok |
| src_case_rol_aaer4294_aaer | AAER | AAER order | - | 2022-04-18 | 289,134 | c842e3195c41a79f | 2026-11-15T11:33:39+00:00 | ok |
| src_case_rol_aaer4294_orig10q | 10-Q | 10-Q Q1 2016 (original; the order says it contained misstated net income and EPS) | 0001552781-16-001596 | 2016-04-28 | 266,300 | 7bb0611ef35f2d73 | 2026-11-15T11:34:25+00:00 | ok |

URLs:
- `src_case_khc_aaer4248_aaer`: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- `src_case_khc_aaer4248_orig10k`: https://www.sec.gov/Archives/edgar/data/1637459/000163745918000015/form10-k2017.htm
- `src_case_khc_aaer4248_rest10k`: https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm
- `src_case_rol_aaer4294_aaer`: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- `src_case_rol_aaer4294_orig10q`: https://www.sec.gov/Archives/edgar/data/84839/000155278116001596/e00254_rol-10q.htm

## 2. Quotations verified against extracted text

19 quotations: verified_normalized=15, verified_exact=4
(verified_exact = identical substring; verified_normalized = equal after Unicode/whitespace normalization; offsets index the versioned extracted text, not raw bytes.)

## 3. Draft examples per task (all UNREVIEWED)

task1=0, task2=1, task3=2 (total 3)

## 4. Case x task availability

| case | AAER | task1 | task2 | task3 |
|---|---|---|---|---|
| case_khc_aaer4248 | AAER-4248 | NOT CONSTRUCTED (see §5) | NOT CONSTRUCTED (see §5) | draft: `EXPENSE_DEFERRAL` |
| case_rol_aaer4294 | AAER-4294 | NOT CONSTRUCTED (see §5) | draft: `True` | draft: `EARNINGS_SMOOTHING` |

## 5. Missing inputs / unsupported tasks (not invented)

- **case_khc_aaer4248 / task1**: PENDING, not constructed. The restated FY2017 cost of products sold combines several corrections: supplier rebates (+$94M, the AAER's subject) and a customer-incentive misclassification (-$139M), giving a net -$44M. A clean 'management's explanation vs corrected driver' comparison needs the original MD&A cost explanation (none found in the original 10-K text by keyword search) and a decomposition the collected evidence does not isolate. Comparable original/restated rows are collected as explanation_support evidence for a later decision.
- **case_khc_aaer4248 / task2**: Not constructed: no specific misleading disclosure passage identified in the order or located in the filings in this pass.
- **case_rol_aaer4294 / task1**: Not constructed: the order does not describe a restatement or corrected financial statements, so there is no corrected financial evidence to compare with management's explanation; none was collected.

## 6. XBRL comparability checks (candidates only; never auto-treated as corrections)


## 7. Candidate log (≤10 reviewed; ≤3 accepted)

| AAER | issuer | decision | reason |
|---|---|---|---|
| AAER-4248 | The Kraft Heinz Co. | **accepted (Task 3 only; Task 1 pending)** | Clear restatement and mechanism (premature recognition of procurement cost savings); Task 1 comparison is confounded by offsetting restatement items. |
| AAER-4294 | Rollins, Inc. | **accepted (Tasks 2 and 3)** | Cookie-jar reserve mechanism absent from v0; specific 10-Q passage; Task 3 overlaps two categories. |

Listed in AAER index screening but not opened: 

## 8. HTTP events (retries / denials)

This build run: none (no retries, no denials)

Discovery-phase notes:
- Discovery source was the third-party HF file (separate record in curation/candidates); SEC originals were fetched through the shared client: HTTP 200, no retries or denials in this pass.

## 9. Human-review requirements

Every example needs a reviewer to: (a) confirm each quote in the real document (not only the extracted text); (b) decide accept/reject/revise for the proposed label; (c) read `drafting_notes` (ambiguities, alternative Task 3 categories); (d) for Task 2 confirm that the passage itself, not only the issuer's enforcement history, supports 'misleading'; (e) for Task 1 confirm comparability of reported vs restated figures (periods, units, basis). Use `review/real/review_packet.csv`, then `afb review-import`.
