# Better Task 1 / Task 2 examples: candidates and how to collect them (audit v3, 2026-11-15)

Everything here is a **candidate**: verify each one against the SEC order and filings before drafting (AGENTS.md rule 1).
Rule IDs refer to `docs/annotation/GUIDELINE.md`.

## A. Already added to `data/versions/v2_draft` (offline, from documents already downloaded; all UNREVIEWED)

| Example | Task | Proposed | Why it is better | How found |
|---|---|---|---|---|
| `ex_case_sncr_aaer4302_t1` (+ new label evidence) | 1 | false | The restating 10-K says restated FY2016 growth (+$53.7M) came mainly from the **Openwave acquisition (+$40.9M)**; the original MD&A credited new customers and new licences. The true driver is now supported by a verified quote. | `afb find-passages` on the restating 10-K |
| `ex_case_sncr_aaer4302_t2_ctrl` | 2 | **false** (control) | Corrected-narrative negative for the same issuer and year as the positive `..._t2` (T2-R4(a)). | same |
| `ex_case_mat_aaer4355_t1_ctrl` | 1 | **true** (control) | Q3 2017 net sales were **not** adjusted by the tax-only restatement (10-K/A: 1,560,983 \| — \| 1,560,983), so management's sales explanation holds (T1-R7(b)). | 10-K/A restatement table |
| `ex_case_khc_aaer4248_t1` | 1 | false (boundary) | Original FY2017 10-K credits operating-income growth to Integration Program savings; the order finds cost savings recognised prematurely; FY2017 operating income restated 6,773 → 6,693. The repo's old shortlist said no such passage existed. | `afb find-passages` on the original 10-K |
| `ex_case_khc_aaer4248_t2` | 2 | true | EBITDA growth credited to savings; the order says the touted savings inflated EBITDA (T2-R2). | same |

Result: Task 1 now has 2 `false` + 2 `true`, Task 2 has 4 `true` + 1 `false`. The paper's Tasks 1–2 are single-class, so any balance is new.

## B. New cases to collect next (from SEC press releases; orders and filings not yet downloaded)

| Case | Lead (SEC page surfaced by web search; confirm the exact release number when downloading) | Best use | Why |
|---|---|---|---|
| Newell Brands (2023, $12.5M penalty) | [SEC 2023-234](https://www.sec.gov/newsroom/press-releases/2023-234) (unconfirmed match) | **Task 2 positive** (order addresses the "core sales growth" claims); Task 3 NARRATIVE_DISTORTION under T3-R1 (non-GAAP metric) | Misleading growth narrative, the paper's weakest task and category |
| Archer-Daniels-Midland (executives settled; restated 2023 10-K/A filed 2024-11-18) | [SEC 2024-186](https://www.sec.gov/newsroom/press-releases/2024-186) (unconfirmed match) | **Task 1** (Nutrition segment growth attribution vs restated intersegment sales), Task 2 | Segment-growth explanation plus a restating 10-K/A with a bridge |
| Interface Inc. (2020, first EPS-Initiative case) | [SEC 2020-226](https://www.sec.gov/newsroom/press-releases/2020-226) | Task 2 (EPS claims), Task 3 EARNINGS_SMOOTHING | Unsupported manual adjustments when forecasts showed a consensus-EPS miss; Rollins-like, the order is specific |
| Healthcare Services Group (2021, $6M penalty) | [SEC 2021-162](https://www.sec.gov/newsroom/press-releases/2021-162), [8-K](https://www.sec.gov/Archives/edgar/data/731012/000073101221000071/ex991-prxsecmatterresoluti.htm) | Task 3 **EXPENSE_DEFERRAL** (loss contingencies not recorded in the proper quarter) | Clean "failure to record liabilities" example; few in the paper |
| Fluor (2023, $14.5M penalty) | release not identified; find via the AAER index (`afb collect aaer-index --year 2023`) | Task 3 ACCOUNTING_ESTIMATE (project estimates), possibly Task 1 | Estimate-driven earnings overstatement |
| Plug Power (AAER-4452), CPI Aerostructures (AAER-4510), Barrett Business Services (AAER-3977) | repo shortlist (`SHORTLIST.md`): orders + accessions verified, filings not downloaded | Task 1 | Restatements with by-item bridges |

## C. How to collect more at scale (new tooling on this branch)

```bash
# 1. Restatement announcements (Item 4.02 8-Ks) x AAER index -> ranked candidates (LIVE SEC, needs SEC_USER_AGENT in .env)
afb collect discover --start 2015-01-01 --end 2024-12-31 --aaer-years 2016-2025 --out curation/candidates/discovery.json
# issuers with BOTH a restatement and an AAER = Task 1/2 positives; restatements without an AAER = Task 1 negative candidates (T1-R7(b))

# 2. After downloading a filing (afb sec fetch / afb collect build), list candidate driver sentences and performance claims
afb find-passages data/research --source-id <source_id> --limit 20 --out curation/candidates/<case>_passages.json
# the JSON holds curation-spec evidence stubs (exact substrings, so quote verification passes)

# 3. Build the spec (see curation/archive/make_additions_spec.py), then audit before review
afb collect build curation/<spec>.json --out data/research --report-dir reports/collection --force
afb audit data/research --out review/v4
```

The discovery command parses EDGAR full-text-search JSON defensively. It is tested only with mocked responses. On its first live run, check a few hits by hand.

## D. Negative (control) recipes, so Tasks 1–2 stop being single-class

* **Task 2, corrected narrative (T2-R4(a)):** the restating filing's MD&A for the same period. Example: Synchronoss restated FY2016 paragraph.
* **Task 2, clean period (T2-R4(b)):** the same issuer's MD&A for a quarter outside the order's relevant period and outside every restated period.
* **Task 2, matched peer (T2-R4(c)):** same SIC code and fiscal year, no AAER, no Item 4.02 within 3 years. `afb collect discover` lists Item 4.02 filers by SIC.
* **Task 1, unrelated restatement (T1-R7(b)):** explained line shows a zero adjustment in the restatement table. Example: Mattel Q3 2017 net sales.
* **Task 1, right driver, wrong amount (T1-R3):** example Mattel valuation allowance.
