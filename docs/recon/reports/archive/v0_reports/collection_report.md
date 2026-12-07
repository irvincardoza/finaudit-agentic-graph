# Collection and live-source validation report

> Real public SEC documents, downloaded through the rate-limited, cached SEC client. **All labels/explanations are UNREVIEWED drafts (LLM-proposed). A successful download or quote match is not a verified label.**

Spec `curation/pilot_v0.json` sha256 `a12e34e2eaef5478…`; built 2026-11-15T10:37:03+00:00.

## 1. Real documents downloaded

| source_id | kind | form | accession | doc date | bytes | sha256 (first 16) | retrieved_at (UTC) | text extraction |
|---|---|---|---|---|---|---|---|---|
| src_case_sncr_aaer4302_aaer | AAER | AAER order | - | 2022-06-07 | 480,773 | 8ca45be5da51506c | 2026-11-15T10:26:39+00:00 | ok |
| src_case_sncr_aaer4302_orig10k | 10-K | 10-K FY2016 (original) | 0001131554-17-000037 | 2017-02-27 | 2,677,212 | 98f40a2d419dc4a9 | 2026-11-15T10:30:31+00:00 | ok |
| src_case_sncr_aaer4302_rest10k | 10-K | 10-K FY2017 (contains restated FY2015/FY2016; filed late) | 0001131554-18-000025 | 2018-07-02 | 8,305,847 | 801cff0b92091e6e | 2026-11-15T10:30:32+00:00 | ok |
| src_case_cmp_aaer4340_aaer | AAER | AAER order | - | 2022-09-23 | 223,644 | e996053056c0fcaf | 2026-11-15T10:26:37+00:00 | ok |
| src_case_cmp_aaer4340_orig10k | 10-K | 10-K FY2017 (screened; hedged cost-savings statement; not a charged statement) | 0001227654-18-000031 | 2018-02-27 | 2,824,172 | 837d7270edcbc699 | 2026-11-15T10:30:36+00:00 | ok |
| src_case_mat_aaer4355_aaer | AAER | AAER order | - | 2022-10-21 | 340,873 | 594bbdd52b936e23 | 2026-11-15T10:26:35+00:00 | ok |
| src_case_mat_aaer4355_orig10q | 10-Q | 10-Q Q3 2017 (original) | 0001628280-17-010230 | 2017-10-26 | 1,955,112 | 35222eb20ca96d8f | 2026-11-15T10:30:37+00:00 | ok |
| src_case_mat_aaer4355_amend10ka | 10-K/A | 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) | 0001628280-19-013975 | 2019-11-12 | 4,296,329 | b4e1ea142d06bc06 | 2026-11-15T10:30:38+00:00 | ok |
| src_case_sncr_aaer4302_companyfacts | companyfacts | XBRL JSON (comparability only) | - | - | - | 34971f5aeba96356 | - | not extracted |
| src_case_mat_aaer4355_companyfacts | companyfacts | XBRL JSON (comparability only) | - | - | - | 4e7350bf3f52fc00 | - | not extracted |

URLs:
- `src_case_sncr_aaer4302_aaer`: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- `src_case_sncr_aaer4302_orig10k`: https://www.sec.gov/Archives/edgar/data/1131554/000113155417000037/sncr-12311610xk.htm
- `src_case_sncr_aaer4302_rest10k`: https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm
- `src_case_cmp_aaer4340_aaer`: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- `src_case_cmp_aaer4340_orig10k`: https://www.sec.gov/Archives/edgar/data/1227654/000122765418000031/cmp-20171231x10k.htm
- `src_case_mat_aaer4355_aaer`: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- `src_case_mat_aaer4355_orig10q`: https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm
- `src_case_mat_aaer4355_amend10ka`: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm

## 2. Quotations verified against extracted text

34 quotations: verified_exact=16, verified_normalized=18
(verified_exact = identical substring; verified_normalized = equal after Unicode/whitespace normalization; offsets index the versioned extracted text, not raw bytes.)

## 3. Draft examples per task (all UNREVIEWED)

task1=2, task2=2, task3=3 (total 7)

## 4. Case x task availability

| case | AAER | task1 | task2 | task3 |
|---|---|---|---|---|
| case_sncr_aaer4302 | AAER-4302 | draft: `False` | draft: `True` | draft: `REVENUE_TIMING` |
| case_cmp_aaer4340 | AAER-4340 | NOT CONSTRUCTED (see §5) | NOT CONSTRUCTED (see §5) | draft: `NARRATIVE_DISTORTION` |
| case_mat_aaer4355 | AAER-4355 | draft: `True` | draft: `True` | draft: `ACCOUNTING_ESTIMATE` |

## 5. Missing inputs / unsupported tasks (not invented)

- **case_cmp_aaer4340 / task1**: No supported comparison for management's cost-savings explanation: the AAER's only restatement concerns interim salt-inventory costing (quarterly segment results Q1 2019-Q1 2021), for which no management attribution of a performance change was collected and the restated 10-Q/A or later-period documents were not downloaded in this pass. Not constructed (nothing invented); could be revisited by collecting those filings.
- **case_cmp_aaer4340 / task2**: The statements charged by the AAER were made on earnings calls (May 2017, Feb 2018, May 2018), which are not SEC filings and were not collected; the FY2017 10-K passage that was downloaded is hedged and is not identified in the AAER as a charged statement. Labeling it misleading merely because of the enforcement action would be unsupported.

## 6. XBRL comparability checks (candidates only; never auto-treated as corrections)

- `case_sncr_aaer4302` us-gaap:Revenues 2016-01-01..2016-12-31: **comparable_candidate**; original=476750000 later=426294000 unit=USD; available_original=None available_later=None
- `case_mat_aaer4355` us-gaap:IncomeTaxExpenseBenefit 2017-07-01..2017-09-30: **comparable_candidate**; original=664510000 later=777308000 unit=USD; available_original=None available_later=None

## 7. Candidate log (≤10 reviewed; ≤3 accepted)

| AAER | issuer | decision | reason |
|---|---|---|---|
| AAER-4302 | Synchronoss Technologies, Inc. | **accepted** | Clear original 10-K and restated figures (restatement bridge table); revenue-recognition findings; supports Tasks 1-3. |
| AAER-4340 | Compass Minerals International, Inc. | **accepted** | Task 3 (narrative distortion) well documented; Tasks 1-2 deliberately unsupported (see case); adds a non-restatement case. |
| AAER-4355 | Mattel, Inc. | **accepted** | Original 10-Q vs 10-K/A restated quarter with quantified differences; AAER explicit about cause; adds an ambiguous/possibly 'correct attribution' Task 1 case. |
| AAER-4318 | Surgalign Holdings, Inc. (formerly RTI Surgical) | **deferred** | Order states an amended Form 10-K was filed June 8, 2020 and appears suitable, but the post-reorganization registrant filed under a different CIK than 1100441 (old CIK 1100441, RTI Surgical, Inc., shows no 10-K/10-Q after March 2019 and Form 15-12G / S-8 POS filings on 2019-03-11/19, consistent with a holding-company reorganization; inferred, not confirmed). The successor CIK could not be resolved: EDGAR company-browse returned 503/timeouts, the SEC ticker file has no entry. Not guessed; see manual checklist. |
| AAER-4357 | Cronos Group Inc. | **deferred** | Foreign-private-issuer period (IFRS, 6-K/40-F) then US GAAP; the restated quarters span different form types and standards, so 'original vs restated' comparability needs more verification than this pass allowed. |
| AAER-4343 | Tupperware Brands Corporation | **deferred** | Screening text mentions restating the ICFR report rather than restated financial statements; no clear corrected financial comparison found in the order's text search. Not read in depth. |

Listed in AAER index screening but not opened: AAER-4368 Honeywell; AAER-4360 Koppers; AAER-4344 Barclays; AAER-4333 VMware; AAER-4330 CHS; AAER-4323 The Bancorp; AAER-4321 Eagle Bancorp; AAER-4283/4/5 Baxter; AAER-4294 Rollins

## 8. HTTP events (retries / denials)

This build run: none (no retries, no denials)

Discovery-phase notes:
- AAER index (www.sec.gov) fetched for year=2022 page 0 (88 rows; page 1 empty) with the shared client: HTTP 200, no retries.
- EDGAR company browse (cgi-bin/browse-edgar, Surgalign lookup): attempt 1 ReadTimeout x5 (bounded retries exhausted); attempt 2 (max_retries=1) HTTP 503 then give-up. Not retried further; no denial (403) was received.
- https://www.sec.gov/files/company_tickers.json: HTTP 200, no Surgalign/RTI entry.
- Document and submissions downloads: HTTP 200, no 403/429; 1 request/second limiter; all cached under .cache/sec.

## 9. Human-review requirements

Every example needs a reviewer to: (a) confirm each quote in the real document (not only the extracted text); (b) decide accept/reject/revise for the proposed label; (c) read `drafting_notes` (ambiguities, alternative Task 3 categories); (d) for Task 2 confirm that the passage itself, not only the issuer's enforcement history, supports 'misleading'; (e) for Task 1 confirm comparability of reported vs restated figures (periods, units, basis). Use `review/real/review_packet.csv`, then `afb review-import`.
