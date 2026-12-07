# Collection and live-source validation report

> Real public SEC documents, downloaded through the rate-limited, cached SEC client. **All labels/explanations are UNREVIEWED drafts (LLM-proposed). A successful download or quote match is not a verified label.**

Spec `C:\Users\daksh\Downloads\auditfraudbench-recon\curation\dev50\spec_t2_pairs.json` sha256 `67526fd3739e4ed4…`; built 2026-11-21T22:35:01+00:00.

## 1. Real documents downloaded

| source_id | kind | form | accession | doc date | bytes | sha256 (first 16) | retrieved_at (UTC) | text extraction |
|---|---|---|---|---|---|---|---|---|
| src_case_rol_aaer4294_x_rol_q2_2017 | 10-Q | 10-Q Q2 2017 (relevant period) | - | 2017-07-28 | 301,387 | f94e976b70452a27 | 2026-11-21T22:32:49+00:00 | ok |
| src_case_rol_aaer4294_x_rol_q1_2019 | 10-Q | 10-Q Q1 2019 (clean period) | - | 2019-04-26 | 365,739 | 91504fe750a99d82 | 2026-11-21T22:32:22+00:00 | ok |
| src_case_rol_aaer4294_x_rol_aaer | AAER | AAER-4294 order | - | 2022-04-18 | 289,134 | c842e3195c41a79f | 2026-11-21T22:34:52+00:00 | ok |
| src_case_cmp_aaer4340_x_cmp_fy2017 | 10-K | 10-K FY2017 (charged statement) | - | 2018-02-27 | 2,824,173 | aadfa19dd0898986 | 2026-11-21T22:34:53+00:00 | ok |
| src_case_cmp_aaer4340_x_cmp_fy2020 | 10-K | 10-K FY2020 (after the charged period; capacity definition revised) | - | None | 3,757,271 | fcab3c466986b3cd | 2026-11-21T22:32:23+00:00 | ok |
| src_case_cmp_aaer4340_x_cmp_aaer | AAER | AAER-4340 order | - | 2022-09-23 | 223,644 | e996053056c0fcaf | 2026-11-21T22:34:55+00:00 | ok |
| src_case_khc_aaer4248_x_khc_fy2017 | 10-K | 10-K FY2017 (original) | - | 2018-02-16 | 4,524,282 | dc80ebe63aaf5a36 | 2026-11-21T22:34:56+00:00 | ok |
| src_case_khc_aaer4248_x_khc_fy2021 | 10-K | 10-K FY2021 (clean period) | - | 2022-02-17 | 5,255,280 | 1536d5e2a9c556cb | 2026-11-21T22:33:44+00:00 | ok |
| src_case_khc_aaer4248_x_khc_aaer | AAER | AAER-4248 order | - | 2021-09-03 | 239,051 | 6a707435b3af5def | 2026-11-21T22:35:00+00:00 | ok |
| src_case_sncr_aaer4302_x_sncr_fy2021 | 10-K | 10-K FY2021 (clean period) | - | None | 3,098,551 | f31b072e6e68d60b | 2026-11-21T22:32:24+00:00 | ok |

URLs:
- `src_case_rol_aaer4294_x_rol_q2_2017`: https://www.sec.gov/Archives/edgar/data/84839/000117120017000339/i17365_rol-10q.htm
- `src_case_rol_aaer4294_x_rol_q1_2019`: https://www.sec.gov/Archives/edgar/data/84839/000117120019000188/i19231_rol-10q.htm
- `src_case_rol_aaer4294_x_rol_aaer`: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- `src_case_cmp_aaer4340_x_cmp_fy2017`: https://www.sec.gov/Archives/edgar/data/1227654/000122765418000031/cmp-20171231x10k.htm
- `src_case_cmp_aaer4340_x_cmp_fy2020`: https://www.sec.gov/Archives/edgar/data/1227654/000122765421000037/cmp-20201231.htm
- `src_case_cmp_aaer4340_x_cmp_aaer`: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- `src_case_khc_aaer4248_x_khc_fy2017`: https://www.sec.gov/Archives/edgar/data/1637459/000163745918000015/form10-k2017.htm
- `src_case_khc_aaer4248_x_khc_fy2021`: https://www.sec.gov/Archives/edgar/data/1637459/000163745922000018/khc-20211225.htm
- `src_case_khc_aaer4248_x_khc_aaer`: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- `src_case_sncr_aaer4302_x_sncr_fy2021`: https://www.sec.gov/Archives/edgar/data/1131554/000113155422000018/sncr-20211231.htm

## 2. Quotations verified against extracted text

10 quotations: verified_exact=10
(verified_exact = identical substring; verified_normalized = equal after Unicode/whitespace normalization; offsets index the versioned extracted text, not raw bytes.)

## 3. Draft examples per task (all UNREVIEWED)

task1=0, task2=7, task3=0 (total 7)

## 4. Case x task availability

| case | AAER | task1 | task2 | task3 |
|---|---|---|---|---|
| case_rol_aaer4294_x | AAER-4294 | no example | draft: `True` | no example |
| case_cmp_aaer4340_x | AAER-4340 | no example | draft: `True` | no example |
| case_khc_aaer4248_x | AAER-4248 | no example | draft: `True` | no example |
| case_sncr_aaer4302_x | AAER-4302 | no example | draft: `False` | no example |

## 5. Missing inputs / unsupported tasks (not invented)

- none

## 6. XBRL comparability checks (candidates only; never auto-treated as corrections)


## 7. Candidate log (≤10 reviewed; ≤3 accepted)

| AAER | issuer | decision | reason |
|---|---|---|---|

Listed in AAER index screening but not opened: 

## 8. HTTP events (retries / denials)

This build run: none (no retries, no denials)

Discovery-phase notes:

## 9. Human-review requirements

Every example needs a reviewer to: (a) confirm each quote in the real document (not only the extracted text); (b) decide accept/reject/revise for the proposed label; (c) read `drafting_notes` (ambiguities, alternative Task 3 categories); (d) for Task 2 confirm that the passage itself, not only the issuer's enforcement history, supports 'misleading'; (e) for Task 1 confirm comparability of reported vs restated figures (periods, units, basis). Use `review/archive/v0_original_packet/review_packet.csv`, then `afb review-import`.
