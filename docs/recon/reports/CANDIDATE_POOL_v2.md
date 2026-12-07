# Candidate pool v2 and verified additions

**Status: discovery + verification record. Nothing here is a reviewed label.** The pool is the existing 30-issuer/event inventory (third-party HF index used for DISCOVERY ONLY, never as evidence or gold; licence GPL-tagged and provenance unclear: `docs/HF_SOURCE_ASSESSMENT.md`) joined to the SEC AAER order URLs; duplicates were merged per issuer/event earlier (256 releases -> 220 events -> 30 shortlisted). No bulk download: orders for the screened candidates and the specific filings below were fetched through the rate-limited, cached SEC client. No LLM was used.

Ranking criteria (0-2 each, total of 8, **only for candidates whose SEC order was read**): clear task fit; evidence availability; gap in Task 1 coverage; gap in Task 3 categories. Issuers already in the dataset are excluded to limit overlap. Other candidates are `unscreened`: no score is invented for them.

| rank | issuer | AAER | status | fit | evidence | T1 gap | T3 gap | total | note |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Barrett Business Services, Inc. | AAER-3977 | ACCEPTED (Task 1 + Task 3, boundary/disputed) | 1 | 2 | 2 | 1 | 6 | clean original vs restated figures and MD&A explanation (rare); multi-mechanism order; Task 1 reading-dependent |
| 2 | Healthcare Services Group, Inc. | AAER-4244 | ACCEPTED | 2 | 2 | 0 | 2 | 6 | single mechanism (unrecorded loss contingencies); order-only evidence; fills a second, cleaner EXPENSE_DEFERRAL |
| 3 | United Parcel Service, Inc. | AAER-4542 | ACCEPTED (boundary) | 1 | 2 | 0 | 2 | 5 | single mechanism; ACCOUNTING_ESTIMATE/EXPENSE_DEFERRAL definitions both name impairment |
| 4 | Elanco Animal Health Inc. | AAER-4537 | ACCEPTED (boundary; Task 2 rejected) | 1 | 2 | 0 | 1 | 4 | nondisclosure vs channel stuffing overlap; Task 2 passage not linked to order |
| 5 | Newell Brands Inc. | AAER-4469 | reserve (promising) | 2 | 1 | 0 | 1 | 4 | misleading non-GAAP 'core sales growth'; strong Task 2/Task 3 NARRATIVE_DISTORTION candidate; not yet collected |
| 6 | Power Solutions International, Inc. | AAER-4169 | reserve | 2 | 1 | 0 | 0 | 3 | fictitious/early revenue (REVENUE_TIMING already represented by Synchronoss) |
| 7 | CPI Aerostructures, Inc. | AAER-4510 | reserve | 0 | 1 | 1 | 0 | 2 | multiple restatements across revenue, inventory, loss reserves, taxes |
| 8 | Plug Power Inc. | AAER-4452 | REJECTED | 0 | 1 | 1 | 0 | 2 | multi-item restatement (leases, R&D->cost of revenue, loss accruals): no single driver, no dominant mechanism |
| 9 | Tandy Leather Factory, Inc. | AAER-4228; AAER-4396 | reserve (out_of_scope for Task 3) | 0 | 1 | 1 | 0 | 2 | inventory-system/control failure causing restatement; no manipulation alleged (accounting error) |
| 10 | HF Foods Group Inc. | AAER-4506 | unscreened (order summary not read this pass) | - | - | - | - | - |  |
| 11 | Cronos Group Inc. | AAER-4357; AAER-4358 | unscreened (order summary not read this pass) | - | - | - | - | - |  |
| 12 | Barclays PLC | AAER-4344 | unscreened (order summary not read this pass) | - | - | - | - | - |  |
| 13 | The Kraft Heinz Co. | AAER-4248 | IN DATASET (additions_v1) | - | - | - | - | - | Kraft Heinz |
| 14 | Aeon Global Health Corp. | AAER-4171 | unscreened (order summary not read this pass) | - | - | - | - | - |  |
| 15 | BorgWarner Inc. | AAER-4164 | unscreened (order summary not read this pass) | - | - | - | - | - |  |
| 16 | Swisher Hygiene Inc. | AAER-3775 | unscreened (order summary not read this pass) | - | - | - | - | - |  |
| 17 | Singularity Future Technology, Ltd. | AAER-4557 | unscreened (order summary not read this pass) | - | - | - | - | - |  |
| 18 | AAR CORP. | AAER-4550; AAER-4551 | unscreened (order summary not read this pass) | - | - | - | - | - |  |
| 19 | National Energy Services Reunited Corp. | AAER-4514 | unscreened (order summary not read this pass) | - | - | - | - | - |  |
| 20 | Ideanomics, Inc. | AAER-4512 | unscreened (order summary not read this pass) | - | - | - | - | - |  |
| 21 | GTT Communications, Inc. | AAER-4459 | unscreened (order summary not read this pass) | - | - | - | - | - |  |
| 22 | Malvern Bancorp, Inc. | AAER-4441 | unscreened (order summary not read this pass) | - | - | - | - | - |  |
| 23 | Future FinTech Group Inc. | AAER-4425 | unscreened (order summary not read this pass) | - | - | - | - | - |  |
| 24 | Roadrunner Transportation Systems, Inc. | AAER-4375; AAER-4455 | unscreened (order summary not read this pass) | - | - | - | - | - |  |
| 25 | Koppers Holdings Inc. | AAER-4360 | unscreened (order summary not read this pass) | - | - | - | - | - |  |
| 26 | Surgalign Holdings, Inc. | AAER-4318; AAER-4319 | unscreened (order summary not read this pass) | - | - | - | - | - |  |
| 27 | Rollins, Inc. | AAER-4294 | IN DATASET (additions_v1) | - | - | - | - | - | Rollins |
| 28 | Apex Global Brands Inc. | AAER-4199 | unscreened (order summary not read this pass) | - | - | - | - | - |  |
| 29 | General Electric Company | AAER-4194 | unscreened (order summary not read this pass) | - | - | - | - | - |  |
| 30 | HP Inc. | AAER-4183 | unscreened (order summary not read this pass) | - | - | - | - | - |  |

## Verified against SEC originals (5 attempted: 4 accepted, 1 rejected)

**Honest note on selection order:** the five attempted were BBSI, HCSG, UPS, Elanco and Plug Power. Plug Power (and BBSI) were carried over from the earlier shortlist and the others were picked after reading order summaries; the 0-2 scores above were assigned afterwards, so they describe the screened set, not a pre-registered ranking. By these scores Newell Brands (4) outranks Plug Power (2) but its filings were not collected this pass: it is the recommended next candidate.

Each case's order text was downloaded, hashed and its quotations re-verified against the stored extracted text (`afb validate`: 0 blocking errors). Third-party text was not used. CIKs from the HF index were matched to the EDGAR submissions entity name (see each case's `cik_verification`).

| source id | kind | document date | accession | retrieved (UTC) | bytes | sha256 |
|---|---|---|---|---|---|---|
| src_case_hcsg_aaer4244_aaer | AAER | 2021-08-24 | - | 2026-11-15T13:07:36+00:00 | 318,657 | `64a6689033b8c383…` |
| src_case_ups_aaer4542_aaer | AAER | 2024-11-22 | - | 2026-11-15T13:07:19+00:00 | 256,517 | `4f58080bf91bfd68…` |
| src_case_elan_aaer4537_aaer | AAER | 2024-11-12 | - | 2026-11-15T13:07:39+00:00 | 203,605 | `3f2f754a668b395d…` |
| src_case_elan_aaer4537_orig10k | 10-K | 2020-02-28 | 0001739104-20-000005 | 2026-11-15T13:09:24+00:00 | 3,836,229 | `2bb7a55d89e571f1…` |
| src_case_bbsi_aaer3977_aaer | AAER | 2018-09-20 | - | 2026-11-15T11:33:38+00:00 | 221,005 | `6133809979631eb6…` |
| src_case_bbsi_aaer3977_orig10k | 10-K | 2015-03-16 | 0001193125-15-093444 | 2026-11-15T13:08:35+00:00 | 1,045,146 | `19e8146272571edc…` |
| src_case_bbsi_aaer3977_rest10k | 10-K | 2016-05-26 | 0001193125-16-602543 | 2026-11-15T13:08:47+00:00 | 2,726,750 | `e3de40958d1929d4…` |
| src_case_plug_aaer4452_aaer | AAER | 2023-08-30 | - | 2026-11-15T11:33:36+00:00 | 209,443 | `b937c24f58ca6ebb…` |

Quotations retained (verbatim, offsets into the versioned extracted text): 29 across 5 cases (`data/versions/additions_v2/evidence.jsonl`; full report `reports/additions_v2/collection_report.md`).

## Outcome per candidate (drafts are UNREVIEWED)

- **Healthcare Services Group, Inc. (AAER-4244)**: task3 -> `EXPENSE_DEFERRAL`. Not built: task1: Not constructed: the order describes no restatement of reported figures and no corrected financial statements were collected.; task2: Not constructed: no specific misleading narrative passage is identified in the order, and no filing text was collected for this case.
- **United Parcel Service, Inc. (AAER-4542)**: task3 -> `ACCOUNTING_ESTIMATE`. Not built: task1: Not constructed: no restatement or corrected financial statements are described in the order (the impairment was never recorded for the periods concerned).; task2: Not constructed: no specific misleading passage identified without further filing collection.
- **Elanco Animal Health Incorporated (AAER-4537)**: task3 -> `NARRATIVE_DISTORTION`. Not built: task1: Not constructed: no restatement.; task2: Not constructed (deliberately): the FY2019 10-K MD&A passage that credits growth to 'increased demand' was located (evidence e_mda_a) but the order does not quote it, and the decisive facts (quarter-end incentives, +$100M channel inventory) are not in the passage. Labelling it misleading would rest on the issuer's enforcement history, not on the passage.
- **Barrett Business Services, Inc. (AAER-3977)**: task1 -> `False`, task3 -> `EXPENSE_DEFERRAL`. Not built: task2: Not constructed: no passage from the original filings is identified by the order as the misleading statement; the MD&A explanation is used as the Task 1 attribution input instead.
- **Plug Power Inc. (AAER-4452)**: no example built. Not built: task1: REJECTED: the restatement combines at least three unrelated corrections (sale-leaseback ROU assets/lease liabilities, reclassification of R&D costs to cost of revenue, loss accruals on service contracts) plus other items; no single management explanation can be compared with a single corrected driver without a full reconciliation of the restatement table that was not collected.; task2: No specific misleading passage identified.; task3: REJECTED: the order lists several unrelated mechanisms with no dominant one; choosing a category would be arbitrary.

## Rejection and reserve reasons

- **Newell Brands Inc. (AAER-4469)**: reserve (promising): misleading non-GAAP 'core sales growth'; strong Task 2/Task 3 NARRATIVE_DISTORTION candidate; not yet collected
- **Power Solutions International, Inc. (AAER-4169)**: reserve: fictitious/early revenue (REVENUE_TIMING already represented by Synchronoss)
- **CPI Aerostructures, Inc. (AAER-4510)**: reserve: multiple restatements across revenue, inventory, loss reserves, taxes
- **Plug Power Inc. (AAER-4452)**: REJECTED: multi-item restatement (leases, R&D->cost of revenue, loss accruals): no single driver, no dominant mechanism
- **Tandy Leather Factory, Inc. (AAER-4228; AAER-4396)**: reserve (out_of_scope for Task 3): inventory-system/control failure causing restatement; no manipulation alleged (accounting error)

## Honest limits
- Screening used the order *summary* sections; a reserve candidate could look better on a full read.
- Scores are one assistant's judgement, not a validated instrument.
- Four of five new examples are boundary or disputed under the fixed tier rule (see `review/v3/REVIEW_QUEUE.md`).
