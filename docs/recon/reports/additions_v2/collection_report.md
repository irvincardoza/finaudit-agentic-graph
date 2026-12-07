# Collection and live-source validation report

> Real public SEC documents, downloaded through the rate-limited, cached SEC client. **All labels/explanations are UNREVIEWED drafts (LLM-proposed). A successful download or quote match is not a verified label.**

Spec `curation/additions_v2.json` sha256 `70bc9b110edbad38…`; built 2026-11-15T13:12:07+00:00.

## 1. Real documents downloaded

| source_id | kind | form | accession | doc date | bytes | sha256 (first 16) | retrieved_at (UTC) | text extraction |
|---|---|---|---|---|---|---|---|---|
| src_case_hcsg_aaer4244_aaer | AAER | AAER order | - | 2021-08-24 | 318,657 | 64a6689033b8c383 | 2026-11-15T13:07:36+00:00 | ok |
| src_case_ups_aaer4542_aaer | AAER | AAER order | - | 2024-11-22 | 256,517 | 4f58080bf91bfd68 | 2026-11-15T13:07:19+00:00 | ok |
| src_case_elan_aaer4537_aaer | AAER | AAER order | - | 2024-11-12 | 203,605 | 3f2f754a668b395d | 2026-11-15T13:07:39+00:00 | ok |
| src_case_elan_aaer4537_orig10k | 10-K | 10-K FY2019 (original; the order says it described revenue as driven by demand) | 0001739104-20-000005 | 2020-02-28 | 3,836,229 | 2bb7a55d89e571f1 | 2026-11-15T13:09:24+00:00 | ok |
| src_case_bbsi_aaer3977_aaer | AAER | AAER order | - | 2018-09-20 | 221,005 | 6133809979631eb6 | 2026-11-15T11:33:38+00:00 | ok |
| src_case_bbsi_aaer3977_orig10k | 10-K | 10-K FY2014 (original) | 0001193125-15-093444 | 2015-03-16 | 1,045,146 | 19e8146272571edc | 2026-11-15T13:08:35+00:00 | ok |
| src_case_bbsi_aaer3977_rest10k | 10-K | 10-K FY2015 (contains restated FY2014 and FY2013) | 0001193125-16-602543 | 2016-05-26 | 2,726,750 | e3de40958d1929d4 | 2026-11-15T13:08:47+00:00 | ok |
| src_case_plug_aaer4452_aaer | AAER | AAER order | - | 2023-08-30 | 209,443 | b937c24f58ca6ebb | 2026-11-15T11:33:36+00:00 | ok |

URLs:
- `src_case_hcsg_aaer4244_aaer`: https://www.sec.gov/files/litigation/admin/2021/33-10967.pdf
- `src_case_ups_aaer4542_aaer`: https://www.sec.gov/files/litigation/admin/2024/33-11328.pdf
- `src_case_elan_aaer4537_aaer`: https://www.sec.gov/files/litigation/admin/2024/33-11326.pdf
- `src_case_elan_aaer4537_orig10k`: https://www.sec.gov/Archives/edgar/data/1739104/000173910420000005/elan-20191231.htm
- `src_case_bbsi_aaer3977_aaer`: https://www.sec.gov/files/litigation/admin/2018/33-10557.pdf
- `src_case_bbsi_aaer3977_orig10k`: https://www.sec.gov/Archives/edgar/data/902791/000119312515093444/d838375d10k.htm
- `src_case_bbsi_aaer3977_rest10k`: https://www.sec.gov/Archives/edgar/data/902791/000119312516602543/d62398d10k.htm
- `src_case_plug_aaer4452_aaer`: https://www.sec.gov/files/litigation/admin/2023/34-98243.pdf

## 2. Quotations verified against extracted text

29 quotations: verified_normalized=28, verified_exact=1
(verified_exact = identical substring; verified_normalized = equal after Unicode/whitespace normalization; offsets index the versioned extracted text, not raw bytes.)

## 3. Draft examples per task (all UNREVIEWED)

task1=1, task2=0, task3=4 (total 5)

## 4. Case x task availability

| case | AAER | task1 | task2 | task3 |
|---|---|---|---|---|
| case_hcsg_aaer4244 | AAER-4244 | NOT CONSTRUCTED (see §5) | NOT CONSTRUCTED (see §5) | draft: `EXPENSE_DEFERRAL` |
| case_ups_aaer4542 | AAER-4542 | NOT CONSTRUCTED (see §5) | NOT CONSTRUCTED (see §5) | draft: `ACCOUNTING_ESTIMATE` |
| case_elan_aaer4537 | AAER-4537 | NOT CONSTRUCTED (see §5) | NOT CONSTRUCTED (see §5) | draft: `NARRATIVE_DISTORTION` |
| case_bbsi_aaer3977 | AAER-3977 | draft: `False` | NOT CONSTRUCTED (see §5) | draft: `EXPENSE_DEFERRAL` |
| case_plug_aaer4452 | AAER-4452 | NOT CONSTRUCTED (see §5) | NOT CONSTRUCTED (see §5) | NOT CONSTRUCTED (see §5) |

## 5. Missing inputs / unsupported tasks (not invented)

- **case_hcsg_aaer4244 / task1**: Not constructed: the order describes no restatement of reported figures and no corrected financial statements were collected.
- **case_hcsg_aaer4244 / task2**: Not constructed: no specific misleading narrative passage is identified in the order, and no filing text was collected for this case.
- **case_ups_aaer4542 / task1**: Not constructed: no restatement or corrected financial statements are described in the order (the impairment was never recorded for the periods concerned).
- **case_ups_aaer4542 / task2**: Not constructed: no specific misleading passage identified without further filing collection.
- **case_elan_aaer4537 / task1**: Not constructed: no restatement.
- **case_elan_aaer4537 / task2**: Not constructed (deliberately): the FY2019 10-K MD&A passage that credits growth to 'increased demand' was located (evidence e_mda_a) but the order does not quote it, and the decisive facts (quarter-end incentives, +$100M channel inventory) are not in the passage. Labelling it misleading would rest on the issuer's enforcement history, not on the passage.
- **case_bbsi_aaer3977 / task2**: Not constructed: no passage from the original filings is identified by the order as the misleading statement; the MD&A explanation is used as the Task 1 attribution input instead.
- **case_plug_aaer4452 / task1**: REJECTED: the restatement combines at least three unrelated corrections (sale-leaseback ROU assets/lease liabilities, reclassification of R&D costs to cost of revenue, loss accruals on service contracts) plus other items; no single management explanation can be compared with a single corrected driver without a full reconciliation of the restatement table that was not collected.
- **case_plug_aaer4452 / task3**: REJECTED: the order lists several unrelated mechanisms with no dominant one; choosing a category would be arbitrary.
- **case_plug_aaer4452 / task2**: No specific misleading passage identified.

## 6. XBRL comparability checks (candidates only; never auto-treated as corrections)


## 7. Candidate log (≤10 reviewed; ≤3 accepted)

| AAER | issuer | decision | reason |
|---|---|---|---|
| AAER-4244 | Healthcare Services Group | **accepted (Task 3)** | Single clear mechanism (loss contingencies not accrued); order-only evidence; no restatement so no Task 1. |
| AAER-4542 | United Parcel Service | **accepted (Task 3, boundary)** | Single mechanism (goodwill impairment test) but definitions of ACCOUNTING_ESTIMATE and EXPENSE_DEFERRAL both name impairment. |
| AAER-4537 | Elanco Animal Health | **accepted (Task 3, boundary); Task 2 rejected** | Order frames the violation as nondisclosure; Task 2 passage located but not linked to the order's findings. |
| AAER-3977 | Barrett Business Services | **accepted (Task 1 + Task 3, both boundary)** | Clean original/restated figures and management explanation; Task 1 reading ambiguity; multi-mechanism order. |
| AAER-4452 | Plug Power | **REJECTED for all tasks (documents retained)** | Multi-item restatement: no single driver for Task 1; no dominant mechanism for Task 3. |
| AAER-4510 | CPI Aerostructures | **reserve** | Order summary read: multiple restatements across revenue, inventory, loss reserves and taxes; multi-mechanism. |
| AAER-4228 | Tandy Leather Factory | **reserve (out_of_scope for fraud-category Task 3)** | Order summary read: inventory-system and control failures causing a restatement, no manipulation alleged: an accounting error, not a fraud pattern. |
| AAER-4469 | Newell Brands | **reserve (promising Task 3/Task 2)** | Order summary read: misleading non-GAAP 'core sales growth' statements with undisclosed pull-forward and accrual reductions; not yet collected. |

Listed in AAER index screening but not opened: 

## 8. HTTP events (retries / denials)

This build run: none (no retries, no denials)

Discovery-phase notes:
- Candidates came from the third-party HF inventory plus SEC AAER order URLs; SEC originals fetched through the shared SECClient (<=1 req/s, cached).

## 9. Human-review requirements

Every example needs a reviewer to: (a) confirm each quote in the real document (not only the extracted text); (b) decide accept/reject/revise for the proposed label; (c) read `drafting_notes` (ambiguities, alternative Task 3 categories); (d) for Task 2 confirm that the passage itself, not only the issuer's enforcement history, supports 'misleading'; (e) for Task 1 confirm comparability of reported vs restated figures (periods, units, basis). Use `review/real/review_packet.csv`, then `afb review-import`.
