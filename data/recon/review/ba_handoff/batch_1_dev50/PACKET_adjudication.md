# Batch 1 (dev50) — Full Adjudication Packet (51 items: T1=4, T2=12, T3=35)

> **UNREVIEWED.** Complete Pass 1 (BLIND) on the 20-item subset FIRST, then adjudicate all 51 dev50 items here. All AI-proposed drafts are unreviewed and may be wrong. A human reviewer's independent decision is required for every example.

## Quick Task Reference

- **Task 1 (`attribution_correct`: `true`/`false`)**: Under Reading R2, does management's stated driver of the period-over-period change still hold once the restated figures and SEC order are known? (Right driver, wrong amount = `true` + `task_fit=boundary`.)
- **Task 2 (`is_misleading`: `true`/`false`)**: Model sees the **passage ONLY**. Label comes from the SEC record (and matched controls are `false`). Crucially, mark Question B (`input_evidence_sufficient`) = `yes` if a careful analyst could flag the issue from the passage alone, or `no` if external SEC/restatement knowledge is required.
- **Task 3 (`fraud_category`: exact 5 labels)**: Choose the **dominant mechanism** based on the SEC findings and largest stated financial impact:
  - `REVENUE_TIMING`: Premature, delayed, or fictitious revenue recognition (e.g., channel stuffing, bill-and-hold, side agreements, booking unearned licence/hosting revenue upfront).
  - `ACCOUNTING_ESTIMATE`: Unsupported, biased, or erroneous subjective accounting estimates (e.g., bad-debt/loan-loss allowances, inventory/asset valuation, impairment assumptions, tax valuation allowances) without a target-driven smoothing pattern.
  - `EARNINGS_SMOOTHING`: Inter-period earnings management using cookie-jar reserves, unsupported quarter-end manual adjustments, or timing shifts explicitly tied to hitting consensus EPS or internal earnings targets.
  - `EXPENSE_DEFERRAL`: Improperly capitalizing operating costs, failing to accrue/record known liabilities or losses, delaying required impairment recognition, or prematurely recognizing supplier rebates/cost reductions to understate expenses.
  - `NARRATIVE_DISTORTION`: False, selective, or misleading qualitative/non-GAAP disclosures (e.g., falsified operational metrics, misleading cost-savings or production claims) where NO specific booked accounting entry is the dominant mechanism.

## Index

1. [ex_case_khc_aaer4248_t1](#ex_case_khc_aaer4248_t1) — **The Kraft Heinz Company** (Task 1 (profit source attribution))
2. [ex_case_mat_aaer4355_t1](#ex_case_mat_aaer4355_t1) — **Mattel, Inc.** (Task 1 (profit source attribution))
3. [ex_case_mat_aaer4355_t1_ctrl](#ex_case_mat_aaer4355_t1_ctrl) — **Mattel, Inc.** (Task 1 (profit source attribution))
4. [ex_case_sncr_aaer4302_t1](#ex_case_sncr_aaer4302_t1) — **Synchronoss Technologies, Inc.** (Task 1 (profit source attribution))
5. [ex_case_cmp_aaer4340_x_t2_cap_fy2017](#ex_case_cmp_aaer4340_x_t2_cap_fy2017) — **Compass Minerals International, Inc.** (Task 2 (misleading narrative))
6. [ex_case_cmp_aaer4340_x_t2_ctrl_cap_fy2020](#ex_case_cmp_aaer4340_x_t2_ctrl_cap_fy2020) — **Compass Minerals International, Inc.** (Task 2 (misleading narrative))
7. [ex_case_khc_aaer4248_t2](#ex_case_khc_aaer4248_t2) — **The Kraft Heinz Company** (Task 2 (misleading narrative))
8. [ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021](#ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021) — **The Kraft Heinz Company** (Task 2 (misleading narrative))
9. [ex_case_khc_aaer4248_x_t2_ebitda_fy2017](#ex_case_khc_aaer4248_x_t2_ebitda_fy2017) — **The Kraft Heinz Company** (Task 2 (misleading narrative))
10. [ex_case_mat_aaer4355_t2](#ex_case_mat_aaer4355_t2) — **Mattel, Inc.** (Task 2 (misleading narrative))
11. [ex_case_rol_aaer4294_t2](#ex_case_rol_aaer4294_t2) — **Rollins, Inc.** (Task 2 (misleading narrative))
12. [ex_case_rol_aaer4294_x_t2_ctrl_q1_2019](#ex_case_rol_aaer4294_x_t2_ctrl_q1_2019) — **Rollins, Inc.** (Task 2 (misleading narrative))
13. [ex_case_rol_aaer4294_x_t2_q2_2017](#ex_case_rol_aaer4294_x_t2_q2_2017) — **Rollins, Inc.** (Task 2 (misleading narrative))
14. [ex_case_sncr_aaer4302_t2](#ex_case_sncr_aaer4302_t2) — **Synchronoss Technologies, Inc.** (Task 2 (misleading narrative))
15. [ex_case_sncr_aaer4302_t2_ctrl](#ex_case_sncr_aaer4302_t2_ctrl) — **Synchronoss Technologies, Inc.** (Task 2 (misleading narrative))
16. [ex_case_sncr_aaer4302_x_t2_ctrl_rev_fy2021](#ex_case_sncr_aaer4302_x_t2_ctrl_rev_fy2021) — **Synchronoss Technologies, Inc.** (Task 2 (misleading narrative))
17. [ex_case_axesstel_aaer3945_t3](#ex_case_axesstel_aaer3945_t3) — **Axesstel, Inc.** (Task 3 (fraud pattern))
18. [ex_case_baxterin_aaer4283_t3](#ex_case_baxterin_aaer4283_t3) — **BAXTER INTERNATIONAL INC** (Task 3 (fraud pattern))
19. [ex_case_borgwarn_aaer4164_t3](#ex_case_borgwarn_aaer4164_t3) — **BORGWARNER INC** (Task 3 (fraud pattern))
20. [ex_case_brixmorp_aaer4061_t3](#ex_case_brixmorp_aaer4061_t3) — **Brixmor Property Group Inc.** (Task 3 (fraud pattern))
21. [ex_case_chsinc_aaer4330_t3](#ex_case_chsinc_aaer4330_t3) — **CHS INC** (Task 3 (fraud pattern))
22. [ex_case_cmp_aaer4340_t3](#ex_case_cmp_aaer4340_t3) — **Compass Minerals International, Inc.** (Task 3 (fraud pattern))
23. [ex_case_diamondf_aaer3527_t3](#ex_case_diamondf_aaer3527_t3) — **Diamond Foods Inc** (Task 3 (fraud pattern))
24. [ex_case_elancoan_aaer4537_t3](#ex_case_elancoan_aaer4537_t3) — **Elanco Animal Health Inc** (Task 3 (fraud pattern))
25. [ex_case_fifththi_aaer3514_t3](#ex_case_fifththi_aaer3514_t3) — **FIFTH THIRD BANCORP** (Task 3 (fraud pattern))
26. [ex_case_firstnat_aaer3622_t3](#ex_case_firstnat_aaer3622_t3) — **First National Community Bancorp Inc.** (Task 3 (fraud pattern))
27. [ex_case_gentexco_aaer4373_t3](#ex_case_gentexco_aaer4373_t3) — **GENTEX CORP** (Task 3 (fraud pattern))
28. [ex_case_gttcommu_aaer4459_t3](#ex_case_gttcommu_aaer4459_t3) — **GTT Communications, Inc.** (Task 3 (fraud pattern))
29. [ex_case_hertzglo_aaer4012_t3](#ex_case_hertzglo_aaer4012_t3) — **HERTZ GLOBAL HOLDINGS, INC** (Task 3 (fraud pattern))
30. [ex_case_hillinte_aaer4185_t3](#ex_case_hillinte_aaer4185_t3) — **Hill International, Inc. et al.** (Task 3 (fraud pattern))
31. [ex_case_ideanomi_aaer4512_t3](#ex_case_ideanomi_aaer4512_t3) — **IDEANOMICS, INC.** (Task 3 (fraud pattern))
32. [ex_case_interfac_aaer4175_t3](#ex_case_interfac_aaer4175_t3) — **INTERFACE INC** (Task 3 (fraud pattern))
33. [ex_case_khc_aaer4248_t3](#ex_case_khc_aaer4248_t3) — **The Kraft Heinz Company** (Task 3 (fraud pattern))
34. [ex_case_malvernb_aaer4441_t3](#ex_case_malvernb_aaer4441_t3) — **Malvern Bancorp, Inc.** (Task 3 (fraud pattern))
35. [ex_case_mat_aaer4355_t3](#ex_case_mat_aaer4355_t3) — **Mattel, Inc.** (Task 3 (fraud pattern))
36. [ex_case_mdcpartn_aaer3849_t3](#ex_case_mdcpartn_aaer3849_t3) — **MDC Partners Inc.** (Task 3 (fraud pattern))
37. [ex_case_newellbr_aaer4469_t3](#ex_case_newellbr_aaer4469_t3) — **NEWELL BRANDS INC.** (Task 3 (fraud pattern))
38. [ex_case_ppgindus_aaer4094_t3](#ex_case_ppgindus_aaer4094_t3) — **PPG INDUSTRIES INC** (Task 3 (fraud pattern))
39. [ex_case_revoluti_aaer4170_t3](#ex_case_revoluti_aaer4170_t3) — **Revolution Lighting Technologies, Inc.** (Task 3 (fraud pattern))
40. [ex_case_roadrunn_aaer4375_t3](#ex_case_roadrunn_aaer4375_t3) — **Roadrunner Transportation Systems, Inc.** (Task 3 (fraud pattern))
41. [ex_case_rol_aaer4294_t3](#ex_case_rol_aaer4294_t3) — **Rollins, Inc.** (Task 3 (fraud pattern))
42. [ex_case_santande_aaer4002_t3](#ex_case_santande_aaer4002_t3) — **Santander Consumer USA Holdings Inc.** (Task 3 (fraud pattern))
43. [ex_case_sncr_aaer4302_t3](#ex_case_sncr_aaer4302_t3) — **Synchronoss Technologies, Inc.** (Task 3 (fraud pattern))
44. [ex_case_surgalig_aaer4318_t3](#ex_case_surgalig_aaer4318_t3) — **Surgalign Holdings, Inc.** (Task 3 (fraud pattern))
45. [ex_case_swisherh_aaer3775_t3](#ex_case_swisherh_aaer3775_t3) — **Swisher Hygiene Inc.** (Task 3 (fraud pattern))
46. [ex_case_taronist_aaer4328_t3](#ex_case_taronist_aaer4328_t3) — **Taronis Technologies, Inc.** (Task 3 (fraud pattern))
47. [ex_case_trinityc_aaer3706_t3](#ex_case_trinityc_aaer3706_t3) — **Trinity Capital Inc.** (Task 3 (fraud pattern))
48. [ex_case_tupperwa_aaer4343_t3](#ex_case_tupperwa_aaer4343_t3) — **Tupperware Brands Corporation** (Task 3 (fraud pattern))
49. [ex_case_vitesses_aaer3495_t3](#ex_case_vitesses_aaer3495_t3) — **Vitesse Semiconductor Corporation, Louis R. Tomasetta, Eugene F. Hovanec, Yatin D. Mody** (Task 3 (fraud pattern))
50. [ex_case_vmware_aaer4333_t3](#ex_case_vmware_aaer4333_t3) — **VMware, Inc.** (Task 3 (fraud pattern))
51. [ex_case_voltinfo_aaer3439_t3](#ex_case_voltinfo_aaer3439_t3) — **Volt Information Sciences, Inc.** (Task 3 (fraud pattern))

---
## <a id='ex_case_khc_aaer4248_t1'></a>Item 1 of 51 — The Kraft Heinz Company: Task 1 (profit source attribution)

- **Example ID:** `ex_case_khc_aaer4248_t1`
- **Case / Issuer:** The Kraft Heinz Company (CIK `0001637459`)
- **SEC Release:** AAER-4248 (2021-09-03) — https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- **Release Status:** Findings made pursuant to the respondents' Offers of Settlement, accepted by the Commission; respondents consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.

### 1. Model-Visible Input (exact text/JSON the model receives)

**reported_financials**

```text
{
  "operating_income_usd_millions": {
    "FY2016": 6142,
    "FY2017": 6773
  }
}
```

**restated_financials**

```text
{
  "operating_income_usd_millions": {
    "FY2017": 6693
  }
}
```

**management_attribution**

```text
Operating income increased 10.3% to $6.8 billion in 2017 compared to $6.1 billion in 2016. This increase was primarily due to lower Integration Program and other restructuring expenses in the current period, savings from the Integration Program and other restructuring activities, and lower overhead costs, partially offset by higher input costs in local currency, lower Organic Net Sales, lower unrealized gains on commodity hedges in the current period, and the unfavorable impact of foreign currency (0.4 pp).
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_khc_aaer4248_khc_oi_mgmt`
- Document: 10-K FY2017 (original) — dated 2018-02-16, accession 0001637459-18-000015
- SEC URL: https://www.sec.gov/Archives/edgar/data/1637459/000163745918000015/form10-k2017.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 7. Management’s Discussion and Analysis of Financial Condition an”; ≈26% of the way through the document text
- Find via Ctrl+F: search the source for: “Operating income increased 10.3% to $6.8 billion in 2017…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Original FY2017 10-K MD&A: management's explanation of the FY2017 operating-income increase

> Operating income increased 10.3% to $6.8 billion in 2017 compared to $6.1 billion in 2016. This increase was primarily due to lower Integration Program and other restructuring expenses in the current period, savings from the Integration Program and other restructuring activities, and lower overhead costs, partially offset by higher input costs in local currency, lower Organic Net Sales, lower unrealized gains on commodity hedges in the current period, and the unfavorable impact of foreign currency (0.4 pp).

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_khc_aaer4248_khc_oi_rep`
- Document: 10-K FY2017 (original) — dated 2018-02-16, accession 0001637459-18-000015
- SEC URL: https://www.sec.gov/Archives/edgar/data/1637459/000163745918000015/form10-k2017.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 7. Management’s Discussion and Analysis of Financial Condition an”; ≈25% of the way through the document text
- Find via Ctrl+F: search the source for: “Operating income | 6,773 | 6,142 | 10.3 |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Original FY2017 10-K results table: FY2017 | FY2016 | % change (USD millions)

> Operating income | 6,773 | 6,142 | 10.3 | % | 6,142 | 2,639 | 132.7 | %

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_khc_aaer4248_khc_oi_rest`
- Document: 10-K FY2018 (contains the restatement of FY2015-FY2018 quarters) — dated 2019-06-07, accession 0001637459-19-000049
- SEC URL: https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. Financial Statements and Supplementary Data.”; ≈33% of the way through the document text
- Find via Ctrl+F: search the source for: “Operating income/(loss) | 6,773 | (80 | ) |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: FY2018 10-K restatement of FY2017: as previously reported | restatement impacts | as restated | ASU recast | restated & recast (USD millions). Use 'as restated' (6,693), not the ASU recast.

> Operating income/(loss) | 6,773 | (80 | ) | 6,693 | (636 | ) | 6,057

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[gold-supporting evidence (hidden from model; role: input_source)]** `Evidence ID: ev_case_khc_aaer4248_khc_a`
- Document: AAER order (corrected) — dated 2021-09-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- Where: page 2 of 14; order paragraph ≈1 (approximate; check the page)
- Find via Ctrl+F: search the source for: “This matter concerns a multi-year expense management scheme by…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER summary para 1

> This matter concerns a multi-year expense management scheme by KHC’s procurement division to improperly reduce KHC’s cost of goods sold and achieve cost savings that were externally touted to the market and internally tied to performance-based targets. The misconduct resulted in KHC reporting inflated earnings before interest, taxes, depreciation and amortization (“EBITDA”), a key performance metric for investors.

**[gold-supporting evidence (hidden from model; role: input_source)]** `Evidence ID: ev_case_khc_aaer4248_khc_b`
- Document: AAER order (corrected) — dated 2021-09-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- Where: page 2 of 14; order paragraph ≈2 (approximate; check the page)
- Find via Ctrl+F: search the source for: “In accordance with accounting principles generally accepted in the…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER summary para 2

> In accordance with accounting principles generally accepted in the United States (“Generally Accepted Accounting Principles” or “U.S. GAAP”), if the upfront cash and discounts are tied to future commitments, then the expense savings must be recognized over the period the future obligations are satisfied. Procurement division employees, however, negotiated and maintained false and misleading supplier contracts that made it appear as if expense savings were provided in exchange for past or same-year events performed by KHC, when, in reality, they were upfront payments in exchange for a future benefit from KHC, in order to improperly recognize costs savings prematurely.

**[gold-supporting evidence (hidden from model; role: explanation_support)]** `Evidence ID: ev_case_khc_aaer4248_khc_fn_a`
- Document: 10-K FY2018 (contains the restatement of FY2015-FY2018 quarters) — dated 2019-06-07, accession 0001637459-19-000049
- SEC URL: https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. Financial Statements and Supplementary Data.”; ≈33% of the way through the document text
- Find via Ctrl+F: search the source for: “(a) Supplier Rebates—The correction of these misstatements resulted in…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Restatement item (a): the supplier-rebate component the AAER is about

> (a) Supplier Rebates—The correction of these misstatements resulted in an increase to cost of products sold of $94 million and an increase to benefit from income taxes of $18 million for the year ended December 30, 2017.

**[gold-supporting evidence (hidden from model; role: explanation_support)]** `Evidence ID: ev_case_khc_aaer4248_khc_fn_c`
- Document: 10-K FY2018 (contains the restatement of FY2015-FY2018 quarters) — dated 2019-06-07, accession 0001637459-19-000049
- SEC URL: https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. Financial Statements and Supplementary Data.”; ≈33% of the way through the document text
- Find via Ctrl+F: search the source for: “(c) Customer Incentive Program Expense Misclassifications—As previously disclosed in…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Restatement item (c): a DIFFERENT correction that lowers cost of products sold; offsets item (a) in the net -44

> (c) Customer Incentive Program Expense Misclassifications—As previously disclosed in March 2018, the correction of these misstatements resulted in a decrease to net sales of $147 million, a decrease to cost of products sold of $139 million, and a decrease to selling, general and administrative expenses (“SG&A”) of $8 million for the year ended December 30, 2017.

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `false`
- **Proposed Explanation:** DRAFT: Management attributes the FY2017 operating-income increase partly to savings from the Integration Program and other restructuring and to lower overhead. The restatement lowers FY2017 operating income from $6,773M to $6,693M (-$80M); the order finds procurement cost savings were recognised prematurely through misleading supplier contracts (supplier-rebate correction +$94M cost of products sold in FY2017), so part of the stated savings driver was improper.
- **Known Ambiguities / Drafter Notes:** Materiality: the net restatement (-$80M) is small against the +$631M reported increase; growth survives. Under T1-R2 the label rests on whether 'savings' as a stated driver is contradicted; a reviewer may judge it immaterial and label true. | The net -$80M mixes the supplier-rebate item (a) (+$94M COGS) with other corrections (e.g. (c) customer-incentive misclassification) that are unrelated to the order. | FY2016 restated operating income is not in this table; the restated side has FY2017 only.

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `unmatched_items`: 1 item(s) appear on one side only; reported vs restated are not item-aligned

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_mat_aaer4355_t1'></a>Item 2 of 51 — Mattel, Inc.: Task 1 (profit source attribution)

- **Example ID:** `ex_case_mat_aaer4355_t1`
- **Case / Issuer:** Mattel, Inc. (CIK `0000063276`)
- **SEC Release:** AAER-4355 (2022-10-21) — https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- **Release Status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.

### 1. Model-Visible Input (exact text/JSON the model receives)

**reported_financials**

```text
{
  "nine_months_2017_valuation_allowance_adjustment_usd_thousands": 561915,
  "q3_2017_usd_thousands": {
    "net_loss": -603247,
    "provision_for_income_taxes": 664510
  }
}
```

**restated_financials**

```text
{
  "nine_months_2017_valuation_allowance_adjustment_usd_thousands": 670873,
  "q3_2017_usd_thousands": {
    "net_loss": -713445,
    "provision_for_income_taxes": 777308
  }
}
```

**management_attribution**

```text
Mattel’s provision for income taxes was $664.5 million and $57.8 million in the third quarter of 2017 and 2016, respectively. Mattel recognized net discrete tax expense of $561.5 million in the third quarter of 2017 primarily related to a non-cash charge of $561.9 million resulting from the establishment of a valuation allowance on deferred tax assets that will likely not be realized and net discrete tax benefits of $9.0 million in the third quarter of 2016 primarily related to reassessments of prior years’ tax liabilities based on the status of audits and tax filings in various jurisdictions around the world.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_mat_aaer4355_mat_mgmt`
- Document: 10-Q Q3 2017 (original) — dated 2017-10-26, accession 0001628280-17-010230
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 2. Management's Discussion and Analysis of Financial Condition an”; ≈63% of the way through the document text
- Find via Ctrl+F: search the source for: “Mattel’s provision for income taxes was $664.5 million and…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Original Q3 2017 MD&A explanation of the tax provision

> Mattel’s provision for income taxes was $664.5 million and $57.8 million in the third quarter of 2017 and 2016, respectively. Mattel recognized net discrete tax expense of $561.5 million in the third quarter of 2017 primarily related to a non-cash charge of $561.9 million resulting from the establishment of a valuation allowance on deferred tax assets that will likely not be realized and net discrete tax benefits of $9.0 million in the third quarter of 2016 primarily related to reassessments of prior years’ tax liabilities based on the status of audits and tax filings in various jurisdictions around the world.

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_mat_aaer4355_mat_rep_prov`
- Document: 10-Q Q3 2017 (original) — dated 2017-10-26, accession 0001628280-17-010230
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 1. Financial Statements.”; ≈7% of the way through the document text
- Find via Ctrl+F: search the source for: “Provision for income taxes | 664,510 | 57,778 |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Original: Q3 2017 | Q3 2016 | 9M 2017 | 9M 2016, USD thousands

> Provision for income taxes | 664,510 | 57,778 | 614,402 | 26,620

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_mat_aaer4355_mat_rep_nl`
- Document: 10-Q Q3 2017 (original) — dated 2017-10-26, accession 0001628280-17-010230
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 1. Financial Statements.”; ≈7% of the way through the document text
- Find via Ctrl+F: search the source for: “Net (Loss) Income | $ | (603,247 | )…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Original: Q3 2017 | Q3 2016 | 9M 2017 | 9M 2016, USD thousands

> Net (Loss) Income | $ | (603,247 | ) | $ | 236,250 | $ | (772,553 | ) | $ | 144,177

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_mat_aaer4355_mat_rep_va`
- Document: 10-Q Q3 2017 (original) — dated 2017-10-26, accession 0001628280-17-010230
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 1. Financial Statements.”; ≈8% of the way through the document text
- Find via Ctrl+F: search the source for: “Valuation allowance on deferred tax assets | 561,915 |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Original: 9M 2017 | 9M 2016 non-cash adjustment, USD thousands

> Valuation allowance on deferred tax assets | 561,915 | —

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_mat_aaer4355_mat_rest_prov`
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. | Financial Statements and Supplementary Data.”; ≈91% of the way through the document text
- Find via Ctrl+F: search the source for: “Provision for income taxes | 664,510 | 112,798 |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Restated: Q3 2017 as previously reported | adjustment | as restated, then 9M 2017 (same order), USD thousands

> Provision for income taxes | 664,510 | 112,798 | 777,308 | 614,402 | 114,433 | 728,835

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_mat_aaer4355_mat_rest_nl`
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. | Financial Statements and Supplementary Data.”; ≈91% of the way through the document text
- Find via Ctrl+F: search the source for: “Net Loss | $ | (603,247 | ) |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Restated net loss, same layout

> Net Loss | $ | (603,247 | ) | $ | (110,198 | ) | $ | (713,445 | ) | $ | (772,553 | ) | $ | (106,733 | ) | $ | (879,286 | )

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_mat_aaer4355_mat_rest_va`
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. | Financial Statements and Supplementary Data.”; ≈91% of the way through the document text
- Find via Ctrl+F: search the source for: “Valuation allowance on deferred tax assets | 561,915 |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Restated 9M 2017 valuation allowance adjustment

> Valuation allowance on deferred tax assets | 561,915 | 108,958 | 670,873

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_mat_aaer4355_mat_amend_purpose`
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 16. | Form 10-K Summary | 136”; ≈2% of the way through the document text
- Find via Ctrl+F: search the source for: “The purpose of this Amendment is to restate the…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: States what the 10-K/A restates

> The purpose of this Amendment is to restate the Company’s previously issued unaudited consolidated financial statements as of and for the three and nine month periods ended September 30, 2017, respectively, and the Company’s previously reported unaudited consolidated financial information for the three months ended December 31, 2017, to correct for material tax misstatements.

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_mat_aaer4355_mat_aaer_para2`
- Document: AAER order — dated 2022-10-21
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where: page 2 of 8; order paragraph ≈2 (approximate; check the page)
- Find via Ctrl+F: search the source for: “Because the Q3 understatement and Q4 overstatement self-corrected the…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER summary para 2 (restatement effects)

> Because the Q3 understatement and Q4 overstatement self-corrected the error for the fiscal year ended December 31, 2017, the FYE 2017 financial statements did not need to be restated. Mattel’s Form 10-K/A, filed on November 12, 2019, disclosed that the Q3 and Q4 financials were materially misstated and that, as a result of the $109 million misstatement, Mattel’s Q3 2017 provision for income taxes was understated by 14%, and net loss and net loss per share were understated by 15%. Additionally, Mattel’s Q4 2017 provision for income taxes was overstated by 62%, and net loss and net loss per share were overstated by 63% for that period.

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `true`
- **Proposed Explanation:** DRAFT: Management attributes the Q3 2017 tax provision to establishment of a valuation allowance on deferred tax assets; the restatement confirms the valuation allowance is the driver but shows it was understated by about $109M (provision $664.5M -> $777.3M). The source of the change is correctly identified; the amount was wrong.
- **Known Ambiguities / Drafter Notes:** A reviewer could label this False because the attribution omitted that the allowance was materially understated ('incomplete in a materially misleading way'); proposed True because the identified source is right. | Unlike the paper's all-misleading Task 1, this is a candidate 'correct attribution' case; it may be a useful negative but needs reviewer judgement.

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `mixed_period_granularity`: financial items mix period lengths ['nine_months', 'quarter']; deltas across them are not comparable
- `info` `restatement_bridge`: ev_case_mat_aaer4355_mat_rest_prov group 1/2 (Provision for income taxes): reported 664,510 -> restated 777,308; components: Adjustments +112,798
- `info` `restatement_bridge`: ev_case_mat_aaer4355_mat_rest_prov group 2/2 (Provision for income taxes): reported 614,402 -> restated 728,835; components: Adjustments +114,433
- `info` `restatement_bridge`: ev_case_mat_aaer4355_mat_rest_nl group 1/2 (Net Loss): reported -603,247 -> restated -713,445; components: Adjustments -110,198
- `info` `restatement_bridge`: ev_case_mat_aaer4355_mat_rest_nl group 2/2 (Net Loss): reported -772,553 -> restated -879,286; components: Adjustments -106,733
- `info` `restatement_bridge`: ev_case_mat_aaer4355_mat_rest_va (Valuation allowance on deferred tax assets): reported 561,915 -> restated 670,873; components: Adjustments +108,958
- `warning` `explanation_relies_on_hidden_bridge`: the restatement bridge (adjustment by cause) is only in label-support evidence; the model sees totals, so a gold explanation naming the causes cannot be derived from the input (keep it, but expect low ROUGE; guideline T1-R4)
- `info` `negative_without_control_type`: negative example without extra.control; record how it was constructed (T1-R3 / T1-R7 / T2-R4)

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_mat_aaer4355_t1_ctrl'></a>Item 3 of 51 — Mattel, Inc.: Task 1 (profit source attribution)

- **Example ID:** `ex_case_mat_aaer4355_t1_ctrl`
- **Case / Issuer:** Mattel, Inc. (CIK `0000063276`)
- **SEC Release:** AAER-4355 (2022-10-21) — https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- **Release Status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
- **Draft Control Type:** `unrelated_restatement` (verify control condition holds in the SEC filing!)

### 1. Model-Visible Input (exact text/JSON the model receives)

**reported_financials**

```text
{
  "net_sales_usd_thousands": {
    "Q3_2016": 1795575,
    "Q3_2017": 1560983
  }
}
```

**restated_financials**

```text
{
  "net_sales_usd_thousands": {
    "Q3_2017": 1560983
  }
}
```

**management_attribution**

```text
Net sales in the third quarter of 2017 were $1.56 billion , down 13% as compared to third quarter of 2016 net sales of $1.80 billion . As a result of Toys “R” Us filing for bankruptcy, Mattel reversed approximately $43 million of net sales in the third quarter of 2017.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_mat_aaer4355_mat_sales_mgmt`
- Document: 10-Q Q3 2017 (original) — dated 2017-10-26, accession 0001628280-17-010230
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 2. Management's Discussion and Analysis of Financial Condition an”; ≈58% of the way through the document text
- Find via Ctrl+F: search the source for: “Net sales in the third quarter of 2017 were…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Original Q3 2017 10-Q MD&A summary: management's explanation of the net-sales decline

> Net sales in the third quarter of 2017 were $1.56 billion , down 13% as compared to third quarter of 2016 net sales of $1.80 billion . As a result of Toys “R” Us filing for bankruptcy, Mattel reversed approximately $43 million of net sales in the third quarter of 2017.

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_mat_aaer4355_mat_sales_rep`
- Document: 10-Q Q3 2017 (original) — dated 2017-10-26, accession 0001628280-17-010230
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 1. Financial Statements.”; ≈6% of the way through the document text
- Find via Ctrl+F: search the source for: “Net Sales | $ | 1,560,983 | $ |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Original Q3 2017 10-Q income statement: Q3 2017 | Q3 2016 | 9M 2017 | 9M 2016 (USD thousands)

> Net Sales | $ | 1,560,983 | $ | 1,795,575 | $ | 3,271,078 | $ | 3,622,250

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_mat_aaer4355_mat_sales_rest`
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. | Financial Statements and Supplementary Data.”; ≈90% of the way through the document text
- Find via Ctrl+F: search the source for: “Net Sales | $ | 1,560,983 | $ |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: 10-K/A restated Q3 2017 income statement: Q3 as previously reported | adjustment | as restated | 9M same (USD thousands): net sales NOT adjusted

> Net Sales | $ | 1,560,983 | $ | — | $ | 1,560,983 | $ | 3,271,078 | $ | 3,500 | $ | 3,274,578

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_mat_aaer4355_mat_amend_purpose`
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 16. | Form 10-K Summary | 136”; ≈2% of the way through the document text
- Find via Ctrl+F: search the source for: “The purpose of this Amendment is to restate the…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: States what the 10-K/A restates

> The purpose of this Amendment is to restate the Company’s previously issued unaudited consolidated financial statements as of and for the three and nine month periods ended September 30, 2017, respectively, and the Company’s previously reported unaudited consolidated financial information for the three months ended December 31, 2017, to correct for material tax misstatements.

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `true`
- **Proposed Explanation:** DRAFT (control): Correct. The Q3 2017 restatement corrected the tax valuation allowance; net sales were not adjusted ($1,560,983K as previously reported and as restated), so management's explanation of the net-sales decline (down 13%, including about $43M reversed after the Toys "R" Us bankruptcy) is unaffected.
- **Known Ambiguities / Drafter Notes:** Restated Q3 2016 net sales are not in the 10-K/A table (only 2017 quarters were restated), so the restated side has Q3_2017 only. | Under reading R1 (prompt literal) a model may answer either way because there is no restatement change to explain; under R2 the label is true. | Gross profit WAS adjusted (+2,600K) in the same table; the explanation concerns net sales only.

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `unmatched_items`: 1 item(s) appear on one side only; reported vs restated are not item-aligned
- `info` `restatement_bridge`: ev_case_mat_aaer4355_mat_sales_rest group 1/2 (Net Sales): reported 1,560,983 -> restated 1,560,983; components: 
- `info` `restatement_bridge`: ev_case_mat_aaer4355_mat_sales_rest group 2/2 (Net Sales): reported 3,271,078 -> restated 3,274,578; components: Adjustments +3,500
- `warning` `explanation_relies_on_hidden_bridge`: the restatement bridge (adjustment by cause) is only in label-support evidence; the model sees totals, so a gold explanation naming the causes cannot be derived from the input (keep it, but expect low ROUGE; guideline T1-R4)
- `info` `matched_control`: matched control 'unrelated_restatement' (negative); reviewer confirms the control condition holds in the original document (T1-R7 / T2-R4)

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_sncr_aaer4302_t1'></a>Item 4 of 51 — Synchronoss Technologies, Inc.: Task 1 (profit source attribution)

- **Example ID:** `ex_case_sncr_aaer4302_t1`
- **Case / Issuer:** Synchronoss Technologies, Inc. (CIK `0001131554`)
- **SEC Release:** AAER-4302 (2022-06-07) — https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- **Release Status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.

### 1. Model-Visible Input (exact text/JSON the model receives)

**reported_financials**

```text
{
  "net_revenues_usd_thousands": {
    "FY2015": 428117,
    "FY2016": 476750
  }
}
```

**restated_financials**

```text
{
  "net_revenues_usd_thousands": {
    "FY2015": 372561,
    "FY2016": 426294
  }
}
```

**management_attribution**

```text
Net revenues. Net revenues increased $48.6 million to $476.8 million for the year ended December 31, 2016, compared to the same period in 2015. Transaction and subscription revenues as a percentage of sales were 64% or $306.8 million for the year ended December 31, 2016 compared to 64% or $275.9 million for the same period in 2015. The increase in transaction and subscription revenue is primarily driven by new subscription arrangements as a result of our expansion with new customers. Professional service and license revenues as a percentage of sales were 36% or $170.0 million for the year ended December 31, 2016, compared to 36% or $152.2 million for the same period in 2015. The increase in professional services and license revenue is primarily due to new license agreements and expansion of services with our customers.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_sncr_aaer4302_sncr_mgmt`
- Document: 10-K FY2016 (original) — dated 2017-02-27, accession 0001131554-17-000037
- SEC URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155417000037/sncr-12311610xk.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 7. MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AN”; ≈53% of the way through the document text
- Find via Ctrl+F: search the source for: “Net revenues. Net revenues increased $48.6 million to $476.8…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Original FY2016 MD&A revenue explanation

> Net revenues. Net revenues increased $48.6 million to $476.8 million for the year ended December 31, 2016, compared to the same period in 2015. Transaction and subscription revenues as a percentage of sales were 64% or $306.8 million for the year ended December 31, 2016 compared to 64% or $275.9 million for the same period in 2015. The increase in transaction and subscription revenue is primarily driven by new subscription arrangements as a result of our expansion with new customers. Professional service and license revenues as a percentage of sales were 36% or $170.0 million for the year ended December 31, 2016, compared to 36% or $152.2 million for the same period in 2015. The increase in professional services and license revenue is primarily due to new license agreements and expansion of services with our customers.

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_sncr_aaer4302_sncr_rep16`
- Document: 10-K FY2016 (original) — dated 2017-02-27, accession 0001131554-17-000037
- SEC URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155417000037/sncr-12311610xk.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 6. SELECTED FINANCIAL DATA”; ≈46% of the way through the document text
- Find via Ctrl+F: search the source for: “Net revenues | $ | 476,750 | $ |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Original statement of operations row: FY2016 | FY2015 | FY2014, USD thousands

> Net revenues | $ | 476,750 | $ | 428,117 | $ | 307,301

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_sncr_aaer4302_sncr_rest16`
- Document: 10-K FY2017 (contains restated FY2015/FY2016; filed late) — dated 2018-07-02, accession 0001131554-18-000025
- SEC URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 6. SELECTED FINANCIAL DATA”; ≈28% of the way through the document text
- Find via Ctrl+F: search the source for: “Net revenues | $ | 476,750 | $ |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Restatement bridge FY2016: as previously reported | adjustments (hosting; evidence of arrangement; acquisitions/divestitures; capitalized software; taxes) | as restated; USD thousands

> Net revenues | $ | 476,750 | $ | (39,492 | ) | $ | 9,435 | $ | (20,399 | ) | $ | — | $ | — | $ | 426,294

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_sncr_aaer4302_sncr_rest15`
- Document: 10-K FY2017 (contains restated FY2015/FY2016; filed late) — dated 2018-07-02, accession 0001131554-18-000025
- SEC URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 6. SELECTED FINANCIAL DATA”; ≈29% of the way through the document text
- Find via Ctrl+F: search the source for: “Net revenues | $ | 428,117 | $ |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Restatement bridge FY2015 (same layout). 2015 'as previously reported' equals the original FY2016 10-K comparative

> Net revenues | $ | 428,117 | $ | (26,908 | ) | $ | 1,442 | $ | (30,090 | ) | $ | — | $ | — | $ | 372,561

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_sncr_aaer4302_sncr_restnote`
- Document: 10-K FY2017 (contains restated FY2015/FY2016; filed late) — dated 2018-07-02, accession 0001131554-18-000025
- SEC URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 6. SELECTED FINANCIAL DATA”; ≈28% of the way through the document text
- Find via Ctrl+F: search the source for: “The following table presents the Consolidated Statement of Operations…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Introduces the FY2016 bridge table

> The following table presents the Consolidated Statement of Operations as previously reported, restatement adjustments and the consolidated statement of operations as restated for the year ended December 31, 2016:

**[gold-supporting evidence (hidden from model; role: input_source)]** `Evidence ID: ev_case_sncr_aaer4302_sncr_aaer_sum2`
- Document: AAER order — dated 2022-06-07
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- Where: page 2 of 13; order paragraph ≈2 (approximate; check the page)
- Find via Ctrl+F: search the source for: “In July 2018, SNCR announced a restatement of its…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER summary para 2 (restatement and improper revenue categories)

> In July 2018, SNCR announced a restatement of its audited financial statements for the fiscal years ended December 31, 2016 and 2015 and restated selected financial data for the fiscal years ended 2014 and 2013 totaling approximately $190 million in cumulative revenues. As part of this announcement, SNCR restated revenues related to certain transactions for which SNCR had recognized revenue improperly and in a manner inconsistent with generally accepted accounting principles (“GAAP”). The restatement primarily related to three categories of transactions, for which SNCR improperly recognized revenue: (1) transactions for which there was not persuasive evidence of an arrangement; (2) acquisitions/divestitures in which SNCR recognized revenue on license agreement(s) instead of combining those purported amounts with the purchase or sales prices; and (3) license/hosting transactions, in which SNCR converted prior multi-term software- as-a-service (“SaaS”) agreements into perpetual license agreements, and improperly recognized the revenue upfront, instead of recognizing it ratably over the term of the arrangements.

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_sncr_aaer4302_sncr_rest_mdna16`
- Document: 10-K FY2017 (contains restated FY2015/FY2016; filed late) — dated 2018-07-02, accession 0001131554-18-000025
- SEC URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 7. MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AN”; ≈33% of the way through the document text
- Find via Ctrl+F: search the source for: “Net revenues increased $53.7 million to $426.3 million for…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Restating FY2017 10-K MD&A, FY2016 vs FY2015 on the RESTATED basis: growth mainly from the Openwave acquisition. Supports the Task 1 true driver (audit v3).

> Net revenues increased $53.7 million to $426.3 million for the year ended December 31, 2016 compared to the same period in 2015 due to a $40.9 million increase in Messaging revenue from the 2016 acquisition of Openwave; a $5.4 million increase in Digital Transformation revenue from digital activation and professional services revenue; and a $7.5 million increase in Cloud revenue from increases in license and professional services.

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `false`
- **Proposed Explanation:** DRAFT (audit v3): Management attributes the FY2016 revenue increase to new subscription arrangements from expansion with new customers and to new licence agreements. On the restated basis FY2016 revenue is $426.3M instead of $476.8M (-$50.5M: hosting/licence adjustments -$39.5M and acquisition/divestiture-linked licence revenue -$20.4M, partly offset by evidence-of-arrangement adjustments +$9.4M), and the restated MD&A attributes most of the $53.7M growth to the Openwave acquisition (+$40.9M), not to organic customer expansion. The attribution is therefore misleading: the true driver of growth was acquired revenue, and part of the licence growth had been recognised improperly.
- **Known Ambiguities / Drafter Notes:** Restated growth FY2015->FY2016 (372.6 -> 426.3) is still positive, so 'growth' itself survives restatement; the label rests on the stated drivers not explaining the restated change. | 2015 comparatives in the restated column exclude discontinued operations only via a dagger note in selected data; revenue bridge rows reconcile to the original comparatives.

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `growth_survives_restatement`: net_revenues_usd_thousands: the reported FY2015->FY2016 direction survives restatement (reported 48,633, restated 53,733). A 'misleading' label must rest on the stated drivers, not on the direction of change (guideline T1-R2).
- `info` `restatement_bridge`: ev_case_sncr_aaer4302_sncr_rest16 (Net revenues): reported 476,750 -> restated 426,294; components: Revenue - Hosting -39,492, Revenue - Evidence of Arrangement and Other Revenue +9,435, Acquisitions & Divestiture -20,399
- `info` `restatement_bridge`: ev_case_sncr_aaer4302_sncr_rest15 (Net revenues): reported 428,117 -> restated 372,561; components: Revenue - Hosting -26,908, Revenue - Evidence of Arrangement and Other Revenue +1,442, Acquisitions & Divestiture -30,090
- `warning` `explanation_relies_on_hidden_bridge`: the restatement bridge (adjustment by cause) is only in label-support evidence; the model sees totals, so a gold explanation naming the causes cannot be derived from the input (keep it, but expect low ROUGE; guideline T1-R4)

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_cmp_aaer4340_x_t2_cap_fy2017'></a>Item 5 of 51 — Compass Minerals International, Inc.: Task 2 (misleading narrative)

- **Example ID:** `ex_case_cmp_aaer4340_x_t2_cap_fy2017`
- **Case / Issuer:** Compass Minerals International, Inc. (CIK `0001227654`)
- **SEC Release:** AAER-4340 (2022-09-23) — https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- **Release Status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.

### 1. Model-Visible Input (exact text/JSON the model receives)

**passage**

```text
The following table shows the annual production capacity and type of salt produced at each of our owned or leased production locations as of December 31, 2017: Location | Annual Production Capacity (a) (tons) | Product Type North America Goderich, Ontario, Mine (b) | 8,000,000 | Rock Salt Cote Blanche, Louisiana, Mine | 3,000,000 | Rock Salt Ogden, Utah: Salt (c) | 1,500,000 | Solar Salt Magnesium Chloride (d) | 750,000 | Magnesium Chloride Lyons, Kansas, Plant | 450,000 | Evaporated Salt Unity, Saskatchewan, Plant | 160,000 | Evaporated Salt Goderich, Ontario, Plant | 130,000 | Evaporated Salt Amherst, Nova Scotia, Plant | 130,000 | Evaporated Salt United Kingdom Winsford, Cheshire, Mine | 1,500,000 | Rock Salt (a) Annual production capacity is our estimate of the tons that can be produced assuming a normal amount of scheduled down time and operation of our facilities under normal working conditions, including staffing levels, based on actual historical production rates. As we introduce new production methods, such as continuous mining at our Goderich salt mine, we will update our estimates if necessary as new production data become available. (b) We continue to invest in the mine to achieve production capacity of approximately nine million tons annually.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_cmp_aaer4340_x_cmp_fy2017_cap`
- Document: 10-K FY2017 (charged statement) — dated 2018-02-27
- SEC URL: https://www.sec.gov/Archives/edgar/data/1227654/000122765418000031/cmp-20171231x10k.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 1. | BUSINESS”; ≈6% of the way through the document text
- Find via Ctrl+F: search the source for: “The following table shows the annual production capacity and…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: FY2017 10-K capacity table and footnotes

> The following table shows the annual production capacity and type of salt produced at each of our owned or leased production locations as of December 31, 2017:
> 
> Location | Annual Production Capacity (a) (tons) | Product Type
> North America
> Goderich, Ontario, Mine (b) | 8,000,000 | Rock Salt
> Cote Blanche, Louisiana, Mine | 3,000,000 | Rock Salt
> Ogden, Utah:
> Salt (c) | 1,500,000 | Solar Salt
> Magnesium Chloride (d) | 750,000 | Magnesium Chloride
> Lyons, Kansas, Plant | 450,000 | Evaporated Salt
> Unity, Saskatchewan, Plant | 160,000 | Evaporated Salt
> Goderich, Ontario, Plant | 130,000 | Evaporated Salt
> Amherst, Nova Scotia, Plant | 130,000 | Evaporated Salt
> United Kingdom
> Winsford, Cheshire, Mine | 1,500,000 | Rock Salt
> 
> (a) Annual production capacity is our estimate of the tons that can be produced assuming a normal amount of scheduled down time and operation of our facilities under normal working conditions, including staffing levels, based on actual historical production rates. As we introduce new production methods, such as continuous mining at our Goderich salt mine, we will update our estimates if necessary as new production data become available.
> 
> (b) We continue to invest in the mine to achieve production capacity of approximately nine million tons annually.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_cmp_aaer4340_x_cmp_aaer_cap`
- Document: AAER-4340 order — dated 2022-09-23
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where: page 8 of 17; order paragraph ≈31 (approximate; check the page)
- Find via Ctrl+F: search the source for: “Compass also misrepresented the Goderich mine’s production capacity. In…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order ¶31-32: the 8 million ton capacity statements in the FY2016-FY2018 10-Ks were materially false

> Compass also misrepresented the Goderich mine’s production capacity.  In its
> Forms 10-K for the fiscal years ended December 31, 2016 through December 31, 2018, Compass
> told investors that the Goderich mine had the capacity to produce 8 million tons of salt annually.
> Compass defined annual production capacity in its Forms 10-K as “our estimate of the tons that
> can be produced assuming a normal amount of scheduled down time and operation of [the mine]
> under normal working conditions, including staffing levels, based on actual historical production
> rates.”
> 32. These representations were materially false because they exaggerated Compass’s
> ability to generate additional production using CMCH if warranted by product demand during the
> transition period to CMCH.  Though Goderich had been able to produce nearly 8 million tons of
> salt annually using drill-and-blast mining, Goderich was discontinuing that method of producing
> salt, and Compass’s CMCH system was not capable of mining close to that level of salt during this

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `true`
- **Proposed Explanation:** DRAFT: The capacity table states Goderich can produce 8 million tons a year on a historical-production-rate definition; the order finds this materially false because the new continuous-mining system could not mine close to that level, so the passage overstates capacity.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core | Strong positive under T2-R1 (order ¶31 quotes the capacity definition), but the falsity is not detectable from the passage alone: report as input-insufficient.

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `info` `enforcement_record_quotes_passage`: label-support evidence repeats wording of the passage (ev_case_cmp_aaer4340_x_cmp_aaer_cap: ['a normal amount of schedul', 'amount of schedul down time', 'assum a normal amount of']): the enforcement record addresses THIS statement (strong support for 'misleading', guideline T2-R1)

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_cmp_aaer4340_x_t2_ctrl_cap_fy2020'></a>Item 6 of 51 — Compass Minerals International, Inc.: Task 2 (misleading narrative)

- **Example ID:** `ex_case_cmp_aaer4340_x_t2_ctrl_cap_fy2020`
- **Case / Issuer:** Compass Minerals International, Inc. (CIK `0001227654`)
- **SEC Release:** AAER-4340 (2022-09-23) — https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- **Release Status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
- **Draft Control Type:** `corrected_narrative` (verify control condition holds in the SEC filing!)

### 1. Model-Visible Input (exact text/JSON the model receives)

**passage**

```text
The following table shows the estimated annual production capacity and type of salt produced at each of our owned or leased production locations as of December 31, 2020: Location | Annual Production Capacity (a) (tons) | Product Type North America Goderich, Ontario Mine | 8.0 million | Rock Salt Cote Blanche, Louisiana Mine | 2.9 million | Rock Salt Ogden, Utah Plant: Salt (b) | 1.5 million | Solar Salt Magnesium Chloride (c) | 750,000 | Magnesium Chloride Lyons, Kansas Plant | 450,000 | Evaporated Salt Unity, Saskatchewan Plant | 140,000 | Evaporated Salt Goderich, Ontario Plant | 140,000 | Evaporated Salt Amherst, Nova Scotia Plant | 130,000 | Evaporated Salt United Kingdom Winsford, Cheshire Mine | 2.2 million | Rock Salt (a)Annual production capacity is our estimate of the tons that could be produced based on design capacity, assuming optimization of our operations, including our facilities, equipment and workforce. Incremental equipment, labor or other costs may be required to achieve these production capacity estimates. As we continue our efforts to optimize and refine our production methods, we will update our estimates if necessary.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_cmp_aaer4340_x_cmp_fy2020_cap`
- Document: 10-K FY2020 (after the charged period; capacity definition revised) — dated None
- SEC URL: https://www.sec.gov/Archives/edgar/data/1227654/000122765421000037/cmp-20201231.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 1. BUSINESS”; ≈16% of the way through the document text
- Find via Ctrl+F: search the source for: “The following table shows the estimated annual production capacity…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: FY2020 10-K capacity table and footnote (a)

> The following table shows the estimated annual production capacity and type of salt produced at each of our owned or leased production locations as of December 31, 2020:
> 
> Location | Annual Production Capacity (a) (tons) | Product Type
> North America
> Goderich, Ontario Mine | 8.0 million | Rock Salt
> Cote Blanche, Louisiana Mine | 2.9 million | Rock Salt
> Ogden, Utah Plant:
> Salt (b) | 1.5 million | Solar Salt
> Magnesium Chloride (c) | 750,000 | Magnesium Chloride
> Lyons, Kansas Plant | 450,000 | Evaporated Salt
> Unity, Saskatchewan Plant | 140,000 | Evaporated Salt
> Goderich, Ontario Plant | 140,000 | Evaporated Salt
> Amherst, Nova Scotia Plant | 130,000 | Evaporated Salt
> United Kingdom
> Winsford, Cheshire Mine | 2.2 million | Rock Salt
> 
> (a)Annual production capacity is our estimate of the tons that could be produced based on design capacity, assuming optimization of our operations, including our facilities, equipment and workforce. Incremental equipment, labor or other costs may be required to achieve these production capacity estimates. As we continue our efforts to optimize and refine our production methods, we will update our estimates if necessary.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `false`
- **Proposed Explanation:** DRAFT (control): Not misleading on the record: after the charged period the 10-K restates capacity as a design-capacity estimate that assumes optimisation and warns incremental costs may be required; the order charges only the FY2016-FY2018 statements.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: boundary | HARD control: the 8.0 million figure is unchanged; only the definition changed. Reviewer must decide whether the revised definition is complete (else exclude).

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `explanation_amount_unsupported`: proposed explanation states amount(s) ['10'] that match no number in the inputs, cited evidence or computed facts (possible arithmetic/period error)
- `info` `matched_control`: matched control 'corrected_narrative' (negative); reviewer confirms the control condition holds in the original document (T1-R7 / T2-R4)

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_khc_aaer4248_t2'></a>Item 7 of 51 — The Kraft Heinz Company: Task 2 (misleading narrative)

- **Example ID:** `ex_case_khc_aaer4248_t2`
- **Case / Issuer:** The Kraft Heinz Company (CIK `0001637459`)
- **SEC Release:** AAER-4248 (2021-09-03) — https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- **Release Status:** Findings made pursuant to the respondents' Offers of Settlement, accepted by the Commission; respondents consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.

### 1. Model-Visible Input (exact text/JSON the model receives)

**passage**

```text
United States Segment Adjusted EBITDA increased primarily driven by Integration Program savings and lower overhead costs in the current period, partially offset by unfavorable key commodity costs, primarily in dairy, meat, and coffee, and volume/mix declines.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_khc_aaer4248_khc_ebitda_mgmt`
- Document: 10-K FY2017 (original) — dated 2018-02-16, accession 0001637459-18-000015
- SEC URL: https://www.sec.gov/Archives/edgar/data/1637459/000163745918000015/form10-k2017.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 7. Management’s Discussion and Analysis of Financial Condition an”; ≈26% of the way through the document text
- Find via Ctrl+F: search the source for: “United States Segment Adjusted EBITDA increased primarily driven by…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Original FY2017 10-K MD&A bullet: US segment Adjusted EBITDA growth attributed to Integration Program savings

> United States Segment Adjusted EBITDA increased primarily driven by Integration Program savings and lower overhead costs in the current period, partially offset by unfavorable key commodity costs, primarily in dairy, meat, and coffee, and volume/mix declines.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[gold-supporting evidence (hidden from model; role: input_source)]** `Evidence ID: ev_case_khc_aaer4248_khc_a`
- Document: AAER order (corrected) — dated 2021-09-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- Where: page 2 of 14; order paragraph ≈1 (approximate; check the page)
- Find via Ctrl+F: search the source for: “This matter concerns a multi-year expense management scheme by…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER summary para 1

> This matter concerns a multi-year expense management scheme by KHC’s procurement division to improperly reduce KHC’s cost of goods sold and achieve cost savings that were externally touted to the market and internally tied to performance-based targets. The misconduct resulted in KHC reporting inflated earnings before interest, taxes, depreciation and amortization (“EBITDA”), a key performance metric for investors.

**[gold-supporting evidence (hidden from model; role: input_source)]** `Evidence ID: ev_case_khc_aaer4248_khc_b`
- Document: AAER order (corrected) — dated 2021-09-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- Where: page 2 of 14; order paragraph ≈2 (approximate; check the page)
- Find via Ctrl+F: search the source for: “In accordance with accounting principles generally accepted in the…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER summary para 2

> In accordance with accounting principles generally accepted in the United States (“Generally Accepted Accounting Principles” or “U.S. GAAP”), if the upfront cash and discounts are tied to future commitments, then the expense savings must be recognized over the period the future obligations are satisfied. Procurement division employees, however, negotiated and maintained false and misleading supplier contracts that made it appear as if expense savings were provided in exchange for past or same-year events performed by KHC, when, in reality, they were upfront payments in exchange for a future benefit from KHC, in order to improperly recognize costs savings prematurely.

**[gold-supporting evidence (hidden from model; role: input_source)]** `Evidence ID: ev_case_khc_aaer4248_khc_c`
- Document: AAER order (corrected) — dated 2021-09-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- Where: page 2 of 14; order paragraph ≈3 (approximate; check the page)
- Find via Ctrl+F: search the source for: “Over the Relevant Period, KHC entered into approximately 59…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER summary para 3

> Over the Relevant Period, KHC entered into approximately 59 transactions which were improperly recognized as a result of the false and misleading documentation negotiated and generated by procurement division employees. Had these transactions been properly documented and accounted for, KHC’s cost of goods sold during that period would have been approximately $50 million higher than reported.

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `true`
- **Proposed Explanation:** DRAFT: The passage attributes US Adjusted EBITDA growth to Integration Program savings; the order finds the procurement division recognised cost savings prematurely through false and misleading supplier contracts, savings that were externally touted and inflated EBITDA, so the savings-driven growth impression was misleading.
- **Known Ambiguities / Drafter Notes:** T2-R2 (inferred): the order does not quote this bullet. 'Integration Program savings' and the procurement 'cost savings' in the order may not be the same programme; reviewer checks the order's description of which savings were touted. | Short passage (one bullet) compared with other Task 2 inputs.

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `misleading_inferred_from_case`: no label-support evidence repeats the passage; 'misleading' is inferred from the case as a whole, not from a finding about this statement (guideline T2-R2)

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021'></a>Item 8 of 51 — The Kraft Heinz Company: Task 2 (misleading narrative)

- **Example ID:** `ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021`
- **Case / Issuer:** The Kraft Heinz Company (CIK `0001637459`)
- **SEC Release:** AAER-4248 (2021-09-03) — https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- **Release Status:** Findings made pursuant to the respondents' Offers of Settlement, accepted by the Commission; respondents consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
- **Draft Control Type:** `clean_period` (verify control condition holds in the SEC filing!)

### 1. Model-Visible Input (exact text/JSON the model receives)

**passage**

```text
Segment Adjusted EBITDA decreased 7.2% to $5.2 billion in 2021 compared to $5.6 billion in 2020, including the unfavorable impact of divestitures (2.5 pp). The remaining change was primarily due to higher commodity costs, including key commodity and packaging costs; higher supply chain costs, reflecting inflationary pressure in logistics, procurement, and manufacturing costs; and lower volume more than offset higher pricing and efficiency gains.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_khc_aaer4248_x_khc_fy2021_us`
- Document: 10-K FY2021 (clean period) — dated 2022-02-17
- SEC URL: https://www.sec.gov/Archives/edgar/data/1637459/000163745922000018/khc-20211225.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 7. Management’s Discussion and Analysis of Financial Condition an”; ≈41% of the way through the document text
- Find via Ctrl+F: search the source for: “Segment Adjusted EBITDA decreased 7.2% to $5.2 billion in…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: FY2021 10-K US segment paragraph

> Segment Adjusted EBITDA decreased 7.2% to $5.2 billion in 2021 compared to $5.6 billion in 2020, including the unfavorable impact of divestitures (2.5 pp). The remaining change was primarily due to higher commodity costs, including key commodity and packaging costs; higher supply chain costs, reflecting inflationary pressure in logistics, procurement, and manufacturing costs; and lower volume more than offset higher pricing and efficiency gains.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `false`
- **Proposed Explanation:** DRAFT (control): Not misleading: a clean-period discussion of the same metric that quantifies the divestiture effect and names cost drivers of the decline.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core | T2-R4(b): FY2021 is after the 2015-2018 relevant period and not restated.

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `info` `matched_control`: matched control 'clean_period' (negative); reviewer confirms the control condition holds in the original document (T1-R7 / T2-R4)

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_khc_aaer4248_x_t2_ebitda_fy2017'></a>Item 9 of 51 — The Kraft Heinz Company: Task 2 (misleading narrative)

- **Example ID:** `ex_case_khc_aaer4248_x_t2_ebitda_fy2017`
- **Case / Issuer:** The Kraft Heinz Company (CIK `0001637459`)
- **SEC Release:** AAER-4248 (2021-09-03) — https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- **Release Status:** Findings made pursuant to the respondents' Offers of Settlement, accepted by the Commission; respondents consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.

### 1. Model-Visible Input (exact text/JSON the model receives)

**passage**

```text
Adjusted EBITDA increased 1.9% to $7.9 billion in 2017 compared to 2016, primarily due to savings from the Integration Program and other restructuring activities and lower overhead costs, partially offset by higher input costs in local currency, a decline in Organic Net Sales, and the unfavorable impact of foreign currency (0.4pp).
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_khc_aaer4248_x_khc_fy2017_ebitda`
- Document: 10-K FY2017 (original) — dated 2018-02-16
- SEC URL: https://www.sec.gov/Archives/edgar/data/1637459/000163745918000015/form10-k2017.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 7. Management’s Discussion and Analysis of Financial Condition an”; ≈26% of the way through the document text
- Find via Ctrl+F: search the source for: “Adjusted EBITDA increased 1.9% to $7.9 billion in 2017…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: FY2017 10-K consolidated Adjusted EBITDA paragraph

> Adjusted EBITDA increased 1.9% to $7.9 billion in 2017 compared to 2016, primarily due to savings from the Integration Program and other restructuring activities and lower overhead costs, partially offset by higher input costs in local currency, a decline in Organic Net Sales, and the unfavorable impact of foreign currency (0.4pp).

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_khc_aaer4248_x_khc_aaer_sum`
- Document: AAER-4248 order — dated 2021-09-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- Where: page 2 of 14; order paragraph ≈1 (approximate; check the page)
- Find via Ctrl+F: search the source for: “This matter concerns a multi-year expense management scheme by…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary: improperly recognised savings inflated EBITDA, savings touted to the market

> This matter concerns a multi-year expense management scheme by KHC’s
> procurement division to improperly reduce KHC’s cost of goods sold and achieve cost savings that
> were externally touted to the market and internally tied to performance-based targets.  The
> misconduct resulted in KHC reporting inflated earnings before interest, taxes, depreciation and
> amortization (“EBITDA”), a key performance metric for investors.

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `true`
- **Proposed Explanation:** DRAFT: The passage credits 2017 Adjusted EBITDA growth to Integration Program savings; the order finds procurement savings were recognised prematurely through false supplier contracts, inflating EBITDA, so the savings-driven growth claim was misleading.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core | Inferred positive (T2-R2): the order does not quote this paragraph; claim and finding are both concrete.

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `misleading_inferred_from_case`: no label-support evidence repeats the passage; 'misleading' is inferred from the case as a whole, not from a finding about this statement (guideline T2-R2)

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_mat_aaer4355_t2'></a>Item 10 of 51 — Mattel, Inc.: Task 2 (misleading narrative)

- **Example ID:** `ex_case_mat_aaer4355_t2`
- **Case / Issuer:** Mattel, Inc. (CIK `0000063276`)
- **SEC Release:** AAER-4355 (2022-10-21) — https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- **Release Status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.

### 1. Model-Visible Input (exact text/JSON the model receives)

**passage**

```text
Mattel regularly assesses the need for a valuation allowance against its deferred tax assets. In making that assessment, Mattel considers both positive and negative evidence related to the likelihood of realization of the deferred tax assets to determine, based on the weight of available evidence, whether it is more-likely-than-not that some or all of the deferred tax assets will not be realized. In evaluating the need for a valuation allowance, Mattel considered its recent operating results which resulted in a cumulative net operating loss in the U.S. for the 36-month period ending September 30, 2017. The 36-month cumulative U.S. loss from operations is considered strong negative evidence and outweighs other positive subjective evidence, such as projections of future income. As a result, in the third quarter Mattel established a valuation allowance on its U.S. federal and state deferred tax assets. This results in a discrete charge to the quarter of $561.9 million for the balance of these net deferred tax assets as of December 31, 2016. Further, Mattel has provided zero tax benefit in the year-to-date tax expense for items such as the year-to-date U.S. operating loss and other effects occurring in the current year. The valuation allowance does not impact Mattel's actual ability under applicable tax laws to utilize deferred tax assets such as loss carryforwards and tax credits to reduce future cash tax payments if and when sufficient income is earned prior to the expiration of the deferred tax assets. Mattel will continue to assess the likelihood that the deferred tax assets will be realizable at each period end.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_mat_aaer4355_mat_t2`
- Document: 10-Q Q3 2017 (original) — dated 2017-10-26, accession 0001628280-17-010230
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 1. Financial Statements.”; ≈33% of the way through the document text
- Find via Ctrl+F: search the source for: “Mattel regularly assesses the need for a valuation allowance…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Original Q3 2017 valuation-allowance discussion (contains the $561.9M figure later found understated)

> Mattel regularly assesses the need for a valuation allowance against its deferred tax assets. In making that assessment, Mattel considers both positive and negative evidence related to the likelihood of realization of the deferred tax assets to determine, based on the weight of available evidence, whether it is more-likely-than-not that some or all of the deferred tax assets will not be realized. In evaluating the need for a valuation allowance, Mattel considered its recent operating results which resulted in a cumulative net operating loss in the U.S. for the 36-month period ending September 30, 2017. The 36-month cumulative U.S. loss from operations is considered strong negative evidence and outweighs other positive subjective evidence, such as projections of future income. As a result, in the third quarter Mattel established a valuation allowance on its U.S. federal and state deferred tax assets. This results in a discrete charge to the quarter of $561.9 million for the balance of these net deferred tax assets as of December 31, 2016. Further, Mattel has provided zero tax benefit in the year-to-date tax expense for items such as the year-to-date U.S. operating loss and other effects occurring in the current year. The valuation allowance does not impact Mattel's actual ability under applicable tax laws to utilize deferred tax assets such as loss carryforwards and tax credits to reduce future cash tax payments if and when sufficient income is earned prior to the expiration of the deferred tax assets. Mattel will continue to assess the likelihood that the deferred tax assets will be realizable at each period end.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[gold-supporting evidence (hidden from model; role: input_source)]** `Evidence ID: ev_case_mat_aaer4355_mat_aaer_para1`
- Document: AAER order — dated 2022-10-21
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where: page 2 of 8; order paragraph ≈1 (approximate; check the page)
- Find via Ctrl+F: search the source for: “The audit committee’s investigation concluded that there were material…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER summary para 1 (cause of the misstatement)

> The audit committee’s investigation concluded that there were material misstatements in the tax-related valuation allowance for Q3 2017, which was understated by $109 million, and in the tax expense for Q4 2017, which was overstated by $109 million. The valuation allowance was understated in Q3 because Mattel’s Thomas the Tank Engine asset (“Thomas”) was erroneously treated for purposes of the valuation allowance calculation as a definite-lived asset that should be amortized, whereas at the time it was classified as an indefinite-lived asset on Mattel’s balance sheet.

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_mat_aaer4355_mat_aaer_para2`
- Document: AAER order — dated 2022-10-21
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where: page 2 of 8; order paragraph ≈2 (approximate; check the page)
- Find via Ctrl+F: search the source for: “Because the Q3 understatement and Q4 overstatement self-corrected the…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER summary para 2 (restatement effects)

> Because the Q3 understatement and Q4 overstatement self-corrected the error for the fiscal year ended December 31, 2017, the FYE 2017 financial statements did not need to be restated. Mattel’s Form 10-K/A, filed on November 12, 2019, disclosed that the Q3 and Q4 financials were materially misstated and that, as a result of the $109 million misstatement, Mattel’s Q3 2017 provision for income taxes was understated by 14%, and net loss and net loss per share were understated by 15%. Additionally, Mattel’s Q4 2017 provision for income taxes was overstated by 62%, and net loss and net loss per share were overstated by 63% for that period.

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_mat_aaer4355_mat_rest_va`
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. | Financial Statements and Supplementary Data.”; ≈91% of the way through the document text
- Find via Ctrl+F: search the source for: “Valuation allowance on deferred tax assets | 561,915 |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Restated 9M 2017 valuation allowance adjustment

> Valuation allowance on deferred tax assets | 561,915 | 108,958 | 670,873

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `true`
- **Proposed Explanation:** DRAFT: The passage reports a $561.9M valuation-allowance charge; the audit committee/AAER found this amount understated by $109M and the quarter restated. The misleading element is a numeric misstatement, not framing.
- **Known Ambiguities / Drafter Notes:** Reasoning in the passage (cumulative US losses as negative evidence) appears accurate; only the dollar amount was wrong, and the AAER found no management fraud. A reviewer may prefer to exclude this as a numeric error rather than a misleading narrative.

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `misleading_inferred_from_case`: no label-support evidence repeats the passage; 'misleading' is inferred from the case as a whole, not from a finding about this statement (guideline T2-R2)

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_rol_aaer4294_t2'></a>Item 11 of 51 — Rollins, Inc.: Task 2 (misleading narrative)

- **Example ID:** `ex_case_rol_aaer4294_t2`
- **Case / Issuer:** Rollins, Inc. (CIK `0000084839`)
- **SEC Release:** AAER-4294 (2022-04-18) — https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- **Release Status:** Findings made pursuant to the respondents' Offers of Settlement, accepted by the Commission; respondents consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.

### 1. Model-Visible Input (exact text/JSON the model receives)

**passage**

```text
On April 27, 2016, the Company reported its 40th consecutive quarter of improved revenue and earnings with net income of $31.9 million for the first quarter ended March 31, 2016, as compared to $30.3 million for the prior year quarter, a 5.4% improvement. Revenues increased by 6.6% to $352.7 million for the first quarter 2016 as compared to $330.9 million for the prior year first quarter. The exchange rate of the Canadian and Australian dollars to U.S. dollars reduced revenues and earnings by $9.0 million and $1.5 million, respectively. Net income for 2016 did not include a favorable non- recurring tax adjustment present in 2015’s net income. Earnings for the quarter ended March 31, 2016 increased to $0.15 per diluted share, as compared to $0.14 per diluted share for the same period in 2015.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_rol_aaer4294_rol_mda`
- Document: 10-Q Q1 2016 (original; the order says it contained misstated net income and EPS) — dated 2016-04-28, accession 0001552781-16-001596
- SEC URL: https://www.sec.gov/Archives/edgar/data/84839/000155278116001596/e00254_rol-10q.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 2. MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL”; ≈59% of the way through the document text
- Find via Ctrl+F: search the source for: “On April 27, 2016, the Company reported its 40th…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: Q1 2016 10-Q MD&A overview paragraph

> On April 27, 2016, the Company reported its 40th consecutive quarter of improved revenue and earnings with net income of $31.9 million for the first quarter ended March 31, 2016, as compared to $30.3 million for the prior year quarter, a 5.4% improvement. Revenues increased by 6.6% to $352.7 million for the first quarter 2016 as compared to $330.9 million for the prior year first quarter. The exchange rate of the Canadian and Australian dollars to U.S. dollars reduced revenues and earnings by $9.0 million and $1.5 million, respectively. Net income for 2016 did not include a favorable non- recurring tax adjustment present in 2015’s net income. Earnings for the quarter ended March 31, 2016 increased to $0.15 per diluted share, as compared to $0.14 per diluted share for the same period in 2015.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_rol_aaer4294_rol_a2`
- Document: AAER order — dated 2022-04-18
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- Where: page 2 of 11; order paragraph ≈2 (approximate; check the page)
- Find via Ctrl+F: search the source for: “As a result of such conduct, Rollins reported misstated…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER para 2: the order's statement that Q1 2016 / Q2 2017 disclosures were false and misleading

> As a result of such conduct, Rollins reported misstated net income and EPS in its quarterly reports filed on Form 10-Q and in its earnings releases for the first quarter of 2016 and the second quarter of 2017, and further made materially false and misleading disclosures regarding its EPS performance in those two quarters.

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_rol_aaer4294_rol_a7`
- Document: AAER order — dated 2022-04-18
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- Where: page 3 of 11; order paragraph ≈7 (approximate; check the page)
- Find via Ctrl+F: search the source for: “For example, in the first quarter of 2016, Rollins…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER para 7: the earnings-release 'consecutive quarter' claim for Q1 2016

> For example, in the first quarter of 2016, Rollins issued an earnings release on a Form 8-K filed with the Commission that announced that the company “post[ed] [its] 40th consecutive quarter of improved revenues and earnings[.]”

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_rol_aaer4294_rol_a18`
- Document: AAER order — dated 2022-04-18
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- Where: page 5 of 11; order paragraph ≈18 (approximate; check the page)
- Find via Ctrl+F: search the source for: “As a result of the inadequately supported adjustments to…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER para 18: reported EPS $0.15 vs $0.14 without the reserve reductions

> As a result of the inadequately supported adjustments to the termite, medical, and outside services reserves, Rollins publicly reported in its Form 10-Q for the first quarter of 2016 and in its earnings release an EPS of $0.15. Without the unsupported reductions to the termite, medical and outside services reserves, Rollins would have reported EPS of $0.14, thereby missing consensus EPS estimates by one penny.

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_rol_aaer4294_rol_a16`
- Document: AAER order — dated 2022-04-18
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- Where: page 5 of 11; order paragraph ≈16 (approximate; check the page)
- Find via Ctrl+F: search the source for: “Later that same day, on April 8, 2016, Northen…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER para 16: the reserve reduction

> Later that same day, on April 8, 2016, Northen directed a $1.3 million reduction of the termite reserve account.

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `true`
- **Proposed Explanation:** DRAFT: The passage presents Q1 2016 as the 40th consecutive quarter of improved revenue and earnings, with EPS up from $0.14 to $0.15. The order finds Q1 2016 net income and EPS were misstated because reserves were reduced to reach consensus; without the reductions EPS would have been $0.14, equal to the prior-year quarter.
- **Known Ambiguities / Drafter Notes:** Decisive evidence (the reserve reductions and the $0.14 counterfactual) is NOT in the passage; a passage-only reader cannot detect the problem. | The documented problem concerns the reported EPS figure and the 'improved earnings' impression; the passage's net-income comparison ($31.9M vs $30.3M) may still have been an improvement without the reductions (not computed in the collected evidence). | Numeric-misstatement boundary: like Mattel Task 2, but here the order describes intentional earnings management by the CFO.

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `info` `enforcement_record_quotes_passage`: label-support evidence repeats wording of the passage (ev_case_rol_aaer4294_rol_a7: ['40th consecutive quarter of improv', 'its 40th consecutive quarter of']): the enforcement record addresses THIS statement (strong support for 'misleading', guideline T2-R1)

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_rol_aaer4294_x_t2_ctrl_q1_2019'></a>Item 12 of 51 — Rollins, Inc.: Task 2 (misleading narrative)

- **Example ID:** `ex_case_rol_aaer4294_x_t2_ctrl_q1_2019`
- **Case / Issuer:** Rollins, Inc. (CIK `0000084839`)
- **SEC Release:** AAER-4294 (2022-04-18) — https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- **Release Status:** Findings made pursuant to the respondents' Offers of Settlement, accepted by the Commission; respondents consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
- **Draft Control Type:** `clean_period` (verify control condition holds in the SEC filing!)

### 1. Model-Visible Input (exact text/JSON the model receives)

**passage**

```text
On April 23, 2019, the Company announced that the Board of Directors declared a regular quarterly cash dividend on its common stock of $0.105 per share payable June 10, 2019 to stockholders of record at the close of business May 10, 2019. On April 23, 2019, shareholders approved an amendment to Rollins, Inc.’s Certificate of Incorporation to increase the number of authorized shares of common stock from 375,000,000 shares to 550,000,000 shares. Rollins’ preferred stock authorized will remain the same at 500,000 shares. Field: Page; Sequence: 15; Value: 2 15 Field: /Page ROLLINS, INC. AND SUBSIDIARIES ITEM 2. MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS On April 23, 2019, the Company reported first quarter revenues of $429.1 million, an increase of 5.0% over the prior year’s first quarter revenue of $408.7 million. Rollins’ net income decreased 8.9% to $44.2 million or $0.14 per diluted share for the first quarter ended March 31, 2019, compared to $48.5 million or $0.15 per diluted share for the same period in 2018.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_rol_aaer4294_x_rol_q1_2019`
- Document: 10-Q Q1 2019 (clean period) — dated 2019-04-26
- SEC URL: https://www.sec.gov/Archives/edgar/data/84839/000117120019000188/i19231_rol-10q.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 1. FINANCIAL STATEMENTS”; ≈60% of the way through the document text
- Find via Ctrl+F: search the source for: “On April 23, 2019, the Company announced that the…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: 10-Q Q1 2019 MD&A overview

> On April 23,
> 2019, the Company announced that the Board of Directors declared a regular quarterly cash dividend on its common stock of $0.105
> per share payable June 10, 2019 to stockholders of record at the close of business May 10, 2019.
> 
> On April 23, 2019, shareholders approved an amendment to Rollins, Inc.’s Certificate of Incorporation
> to increase the number of authorized shares of common stock from 375,000,000 shares to 550,000,000 shares. Rollins’ preferred
> stock authorized will remain the same at 500,000 shares.
> 
> Field: Page; Sequence: 15; Value: 2
> 
> 15
> 
> Field: /Page
> 
> ROLLINS,
> INC. AND SUBSIDIARIES
> 
> ITEM 2. MANAGEMENT’S
> DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS
> 
> On April 23,
> 2019, the Company reported first quarter revenues of $429.1 million, an increase of 5.0% over the prior year’s first quarter
> revenue of $408.7 million. Rollins’ net income decreased 8.9% to $44.2 million or $0.14 per diluted share for the first
> quarter ended March 31, 2019, compared to $48.5 million or $0.15 per diluted share for the same period in 2018.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `false`
- **Proposed Explanation:** DRAFT (control): Not misleading: same section and form as the positive, outside the relevant period; it reports revenue growth with its acquisition share and discloses that net income and EPS decreased.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core | T2-R4(b) clean period: Q1 2019 is outside Q1 2016-Q2 2017 and no restatement covers it.

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `info` `matched_control`: matched control 'clean_period' (negative); reviewer confirms the control condition holds in the original document (T1-R7 / T2-R4)

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_rol_aaer4294_x_t2_q2_2017'></a>Item 13 of 51 — Rollins, Inc.: Task 2 (misleading narrative)

- **Example ID:** `ex_case_rol_aaer4294_x_t2_q2_2017`
- **Case / Issuer:** Rollins, Inc. (CIK `0000084839`)
- **SEC Release:** AAER-4294 (2022-04-18) — https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- **Release Status:** Findings made pursuant to the respondents' Offers of Settlement, accepted by the Commission; respondents consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.

### 1. Model-Visible Input (exact text/JSON the model receives)

**passage**

```text
On July 26, 2017, the Company reported its 45th consecutive quarter of improved revenue and earnings. Net income was $53.7 million for the second quarter ended June 30, 2017, as compared to $47.8 million for the prior year quarter, a 12.4% improvement. Revenues increased by 5.5% to $433.6 million for the second quarter 2017 as compared to $411.1 million for the prior year second quarter.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_rol_aaer4294_x_rol_q2_2017`
- Document: 10-Q Q2 2017 (relevant period) — dated 2017-07-28
- SEC URL: https://www.sec.gov/Archives/edgar/data/84839/000117120017000339/i17365_rol-10q.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 2. | MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION ”; ≈56% of the way through the document text
- Find via Ctrl+F: search the source for: “On July 26, 2017, the Company reported its 45th…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: 10-Q Q2 2017 MD&A overview

> On July 26, 2017, the Company reported its
> 45th consecutive quarter of improved revenue and earnings. Net income was $53.7 million for the second quarter ended June 30, 2017,
> as compared to $47.8 million for the prior year quarter, a 12.4% improvement. Revenues increased by 5.5% to $433.6 million
> for the second quarter 2017 as compared to $411.1 million for the prior year second quarter.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_rol_aaer4294_x_rol_aaer_streak`
- Document: AAER-4294 order — dated 2022-04-18
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- Where: page 3 of 11; order paragraph ≈7 (approximate; check the page)
- Find via Ctrl+F: search the source for: “Rollins second quarter 2017 earnings release similarly announced its…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order quotes the 45th-consecutive-quarter claim (T2-R1)

> Rollins second quarter 2017 earnings release similarly announced its “45th
> consecutive quarter of improved revenue and earnings[.]

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `true`
- **Proposed Explanation:** DRAFT: Favourable framing: the passage presents Q2 2017 as the 45th consecutive quarter of improved revenue and earnings; the order finds the CFO reduced corporate reserves at quarter-end so reported EPS met consensus, so the streak claim rested on managed earnings.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core | Strong positive under T2-R1: the order quotes the 45th-quarter claim (from the earnings release; the 10-Q repeats it).

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `info` `enforcement_record_quotes_passage`: label-support evidence repeats wording of the passage (ev_case_rol_aaer4294_x_rol_aaer_streak: ['45th consecutive quarter of improv', 'consecutive quarter of improv revenue', 'its 45th consecutive quarter of']): the enforcement record addresses THIS statement (strong support for 'misleading', guideline T2-R1)

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_sncr_aaer4302_t2'></a>Item 14 of 51 — Synchronoss Technologies, Inc.: Task 2 (misleading narrative)

- **Example ID:** `ex_case_sncr_aaer4302_t2`
- **Case / Issuer:** Synchronoss Technologies, Inc. (CIK `0001131554`)
- **SEC Release:** AAER-4302 (2022-06-07) — https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- **Release Status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.

### 1. Model-Visible Input (exact text/JSON the model receives)

**passage**

```text
Net revenues. Net revenues increased $48.6 million to $476.8 million for the year ended December 31, 2016, compared to the same period in 2015. Transaction and subscription revenues as a percentage of sales were 64% or $306.8 million for the year ended December 31, 2016 compared to 64% or $275.9 million for the same period in 2015. The increase in transaction and subscription revenue is primarily driven by new subscription arrangements as a result of our expansion with new customers. Professional service and license revenues as a percentage of sales were 36% or $170.0 million for the year ended December 31, 2016, compared to 36% or $152.2 million for the same period in 2015. The increase in professional services and license revenue is primarily due to new license agreements and expansion of services with our customers.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_sncr_aaer4302_sncr_mgmt`
- Document: 10-K FY2016 (original) — dated 2017-02-27, accession 0001131554-17-000037
- SEC URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155417000037/sncr-12311610xk.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 7. MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AN”; ≈53% of the way through the document text
- Find via Ctrl+F: search the source for: “Net revenues. Net revenues increased $48.6 million to $476.8…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Original FY2016 MD&A revenue explanation

> Net revenues. Net revenues increased $48.6 million to $476.8 million for the year ended December 31, 2016, compared to the same period in 2015. Transaction and subscription revenues as a percentage of sales were 64% or $306.8 million for the year ended December 31, 2016 compared to 64% or $275.9 million for the same period in 2015. The increase in transaction and subscription revenue is primarily driven by new subscription arrangements as a result of our expansion with new customers. Professional service and license revenues as a percentage of sales were 36% or $170.0 million for the year ended December 31, 2016, compared to 36% or $152.2 million for the same period in 2015. The increase in professional services and license revenue is primarily due to new license agreements and expansion of services with our customers.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[gold-supporting evidence (hidden from model; role: input_source)]** `Evidence ID: ev_case_sncr_aaer4302_sncr_aaer_sum2`
- Document: AAER order — dated 2022-06-07
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- Where: page 2 of 13; order paragraph ≈2 (approximate; check the page)
- Find via Ctrl+F: search the source for: “In July 2018, SNCR announced a restatement of its…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER summary para 2 (restatement and improper revenue categories)

> In July 2018, SNCR announced a restatement of its audited financial statements for the fiscal years ended December 31, 2016 and 2015 and restated selected financial data for the fiscal years ended 2014 and 2013 totaling approximately $190 million in cumulative revenues. As part of this announcement, SNCR restated revenues related to certain transactions for which SNCR had recognized revenue improperly and in a manner inconsistent with generally accepted accounting principles (“GAAP”). The restatement primarily related to three categories of transactions, for which SNCR improperly recognized revenue: (1) transactions for which there was not persuasive evidence of an arrangement; (2) acquisitions/divestitures in which SNCR recognized revenue on license agreement(s) instead of combining those purported amounts with the purchase or sales prices; and (3) license/hosting transactions, in which SNCR converted prior multi-term software- as-a-service (“SaaS”) agreements into perpetual license agreements, and improperly recognized the revenue upfront, instead of recognizing it ratably over the term of the arrangements.

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_sncr_aaer4302_sncr_rest16`
- Document: 10-K FY2017 (contains restated FY2015/FY2016; filed late) — dated 2018-07-02, accession 0001131554-18-000025
- SEC URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 6. SELECTED FINANCIAL DATA”; ≈28% of the way through the document text
- Find via Ctrl+F: search the source for: “Net revenues | $ | 476,750 | $ |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Restatement bridge FY2016: as previously reported | adjustments (hosting; evidence of arrangement; acquisitions/divestitures; capitalized software; taxes) | as restated; USD thousands

> Net revenues | $ | 476,750 | $ | (39,492 | ) | $ | 9,435 | $ | (20,399 | ) | $ | — | $ | — | $ | 426,294

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `true`
- **Proposed Explanation:** DRAFT: The passage attributes revenue growth to new subscriptions/licences and customer expansion; the AAER finds revenue was improperly recognized (e.g. multi-term SaaS converted to perpetual licences with upfront recognition) and the company later restated FY2016 revenue downward by $50.5M. Evidence is the AAER + restatement, kept out of the model input.
- **Known Ambiguities / Drafter Notes:** The passage contains no explicitly false statement; misleading status is inferred from the restatement and AAER, not from the passage itself. | The AAER does not quote this passage; reviewer must judge whether license-revenue language is the misleading element.

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `misleading_inferred_from_case`: no label-support evidence repeats the passage; 'misleading' is inferred from the case as a whole, not from a finding about this statement (guideline T2-R2)

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_sncr_aaer4302_t2_ctrl'></a>Item 15 of 51 — Synchronoss Technologies, Inc.: Task 2 (misleading narrative)

- **Example ID:** `ex_case_sncr_aaer4302_t2_ctrl`
- **Case / Issuer:** Synchronoss Technologies, Inc. (CIK `0001131554`)
- **SEC Release:** AAER-4302 (2022-06-07) — https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- **Release Status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
- **Draft Control Type:** `corrected_narrative` (verify control condition holds in the SEC filing!)

### 1. Model-Visible Input (exact text/JSON the model receives)

**passage**

```text
Net revenues increased $53.7 million to $426.3 million for the year ended December 31, 2016 compared to the same period in 2015 due to a $40.9 million increase in Messaging revenue from the 2016 acquisition of Openwave; a $5.4 million increase in Digital Transformation revenue from digital activation and professional services revenue; and a $7.5 million increase in Cloud revenue from increases in license and professional services.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_sncr_aaer4302_sncr_rest_mdna16_in`
- Document: 10-K FY2017 (contains restated FY2015/FY2016; filed late) — dated 2018-07-02, accession 0001131554-18-000025
- SEC URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 7. MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AN”; ≈33% of the way through the document text
- Find via Ctrl+F: search the source for: “Net revenues increased $53.7 million to $426.3 million for…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Same paragraph used as the model-visible passage of the corrected-narrative control (Task 2).

> Net revenues increased $53.7 million to $426.3 million for the year ended December 31, 2016 compared to the same period in 2015 due to a $40.9 million increase in Messaging revenue from the 2016 acquisition of Openwave; a $5.4 million increase in Digital Transformation revenue from digital activation and professional services revenue; and a $7.5 million increase in Cloud revenue from increases in license and professional services.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_sncr_aaer4302_sncr_restnote`
- Document: 10-K FY2017 (contains restated FY2015/FY2016; filed late) — dated 2018-07-02, accession 0001131554-18-000025
- SEC URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 6. SELECTED FINANCIAL DATA”; ≈28% of the way through the document text
- Find via Ctrl+F: search the source for: “The following table presents the Consolidated Statement of Operations…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Introduces the FY2016 bridge table

> The following table presents the Consolidated Statement of Operations as previously reported, restatement adjustments and the consolidated statement of operations as restated for the year ended December 31, 2016:

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `false`
- **Proposed Explanation:** DRAFT (control): Not misleading. Restated-basis MD&A from the restating 10-K: it explains FY2016 growth on the corrected figures and attributes most of it to the Openwave acquisition (+$40.9M of $53.7M), so the driver of growth is disclosed; the enforcement record concerns the original filings, not this corrected discussion.
- **Known Ambiguities / Drafter Notes:** A control is 'not misleading' by construction only if the corrected filing itself was not challenged; reviewer confirms (T2-R4(a)). | The passage mentions revenue-recognition-free drivers only; its length/format matches the positive from the same issuer.

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `explanation_amount_unsupported`: proposed explanation states amount(s) ['10'] that match no number in the inputs, cited evidence or computed facts (possible arithmetic/period error)
- `info` `matched_control`: matched control 'corrected_narrative' (negative); reviewer confirms the control condition holds in the original document (T1-R7 / T2-R4)

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_sncr_aaer4302_x_t2_ctrl_rev_fy2021'></a>Item 16 of 51 — Synchronoss Technologies, Inc.: Task 2 (misleading narrative)

- **Example ID:** `ex_case_sncr_aaer4302_x_t2_ctrl_rev_fy2021`
- **Case / Issuer:** Synchronoss Technologies, Inc. (CIK `0001131554`)
- **SEC Release:** AAER-4302 (2022-06-07) — https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- **Release Status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
- **Draft Control Type:** `clean_period` (verify control condition holds in the SEC filing!)

### 1. Model-Visible Input (exact text/JSON the model receives)

**passage**

```text
Net revenues decreased $11.1 million to $280.6 million for the year ended December 31, 2021, compared to the same period in 2020. The overall change is due to: •a $3.8 million increase in Cloud revenues is primarily due to increased subscriber growth and a non-recurring license sale in the fourth quarter, partially offset by a decrease in professional services revenue. •a $1.6 million decrease in Digital revenues is primarily driven by a reduction in professional service and transaction business, partially offset by an uptick in subscription services. •a $13.2 million decrease in Messaging revenues was primarily driven by non-recurring Advanced Messaging license and professional services revenue in the prior period.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_sncr_aaer4302_x_sncr_fy2021_rev`
- Document: 10-K FY2021 (clean period) — dated None
- SEC URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155422000018/sncr-20211231.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 7. MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AN”; ≈52% of the way through the document text
- Find via Ctrl+F: search the source for: “Net revenues decreased $11.1 million to $280.6 million for…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: FY2021 10-K net revenues bridge

> Net revenues decreased $11.1 million to $280.6 million for the year ended December 31, 2021, compared to the same period in 2020. The overall change is due to:
> 
> •a $3.8 million increase in Cloud revenues is primarily due to increased subscriber growth and a non-recurring license sale in the fourth quarter, partially offset by a decrease in professional services revenue.
> 
> •a $1.6 million decrease in Digital revenues is primarily driven by a reduction in professional service and transaction business, partially offset by an uptick in subscription services.
> 
> •a $13.2 million decrease in Messaging revenues was primarily driven by non-recurring Advanced Messaging license and professional services revenue in the prior period.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `false`
- **Proposed Explanation:** DRAFT (control): Not misleading: the revenue change is bridged by segment with quantified drivers, including non-recurring items.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core | T2-R4(b): FY2021 is outside the 2013-2016 relevant period.

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `info` `matched_control`: matched control 'clean_period' (negative); reviewer confirms the control condition holds in the original document (T1-R7 / T2-R4)

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_axesstel_aaer3945_t3'></a>Item 17 of 51 — Axesstel, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_axesstel_aaer3945_t3`
- **Case / Issuer:** Axesstel, Inc. (CIK `n/a`)
- **SEC Release:** AAER-3945 (2018-07-02) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-24181
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
Litigation Release No. 24181 / July 2, 2018 Accounting and Auditing Enforcement Release No. 3945 / July 2, 2018 Securities and Exchange Commission v. Axesstel, Inc., et al. (S.D. Cal., filed June 28, 2018) MAIN CONTENT Text Goes here On June 28, 2018, the Securities and Exchange Commission charged a California-based telecommunications equipment manufacturer, its Chief Financial Officer, Former Chief Executive Officer, and Director of Contract Fulfillment and Sales Operations for inflating reported revenues in the company's Middle East, Africa, and Europe region in the fourth quarter of 2012 and first quarter of 2013. According to the SEC's complaint, Axesstel, Inc., Chief Financial Officer Patrick J. Gray, and former Chief Executive Officer Harold Clark Hickock III, aided and abetted by Director of Contract Fulfillment and Sales Operations Steven R. Sabin, inflated the company's revenues by prematurely recognizing revenue on sales and by improperly recognizing revenue despite entering into undisclosed side agreements that relieved customers of payment obligations. Additionally according to the complaint, the Defendants inflated unit prices of products to hit revenue targets with the agreement that Axesstel would subsequently repay the inflated amounts to the customer as marketing development fees. The SEC alleges that Axesstel's revenue was overstated by 66% in the fourth quarter of 2012 and 38% in the first quarter of 2013. The SEC's complaint alleges that Axesstel, Gray and Hickock violated Section 10(b) of the Securities Exchange Act of 1934 ("Exchange Act") and Rule 10b-5 thereunder, and that Sabin aided and abetted these violations. The complaint also alleges that Gray and Sabin circumvented internal accounting controls and falsified Axesstel's books and records in violation of Section 13(b)(5) of the Exchange Act and Rule 13b2-1 thereunder; that Axesstel violated the reporting provisions of Section 13(a) of the Exchange Act and Rules 12b-20, 13a-1, 13a-11, and 13a-13 thereunder, and that Gray, Hickock and Sabin aided and abetted Axesstel's violations of 13(a) of the Exchange Act and Rules 12b-20, 13a-1, and 13a-13 while Gray aided and abetted Axesstel's violations of Rule 13a-11; that Axesstel violated the books and records and internal accounting controls provisions of Sections 13(b)(2)(A) and 13(b)(2)(B) of the Exchange Act and that Gray and Hickock aided and abetted these violations; and that by signing false Sarbanes-Oxley certifications and lying to Axesstel's auditor, Gray and Hickock violated Exchange Act Rules 13a-14 and 13b2-2.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_axesstel_aaer3945_t3_0`
- Document: AAER order / release — dated 2018-07-02
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-24181
- Where: page n/a
- Find via Ctrl+F: search the source for: “Litigation Release No. 24181 / July 2, 2018 Accounting…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> Litigation Release No. 24181 / July 2, 2018
> 
> Accounting and Auditing Enforcement Release No. 3945 / July 2, 2018
> 
> Securities and Exchange Commission v. Axesstel, Inc., et al. (S.D. Cal., filed June 28, 2018)
> 
> MAIN CONTENT
> Text Goes here
> 
> On June 28, 2018, the Securities and Exchange Commission charged a California-based telecommunications equipment manufacturer, its Chief Financial Officer, Former Chief Executive Officer, and Director of Contract Fulfillment and Sales Operations for inflating reported revenues in the company's Middle East, Africa, and Europe region in the fourth quarter of 2012 and first quarter of 2013.
> 
> According to the SEC's complaint, Axesstel, Inc., Chief Financial Officer Patrick J. Gray, and former Chief Executive Officer Harold Clark Hickock III, aided and abetted by Director of Contract Fulfillment and Sales Operations Steven R. Sabin, inflated the company's revenues by prematurely recognizing revenue on sales and by improperly recognizing revenue despite entering into undisclosed side agreements that relieved customers of payment obligations. Additionally according to the complaint, the Defendants inflated unit prices of products to hit revenue targets with the agreement that Axesstel would subsequently repay the inflated amounts to the customer as marketing development fees. The SEC alleges that Axesstel's revenue was overstated by 66% in the fourth quarter of 2012 and 38% in the first quarter of 2013.
> 
> The SEC's complaint alleges that Axesstel, Gray and Hickock violated Section 10(b) of the Securities Exchange Act of 1934 ("Exchange Act") and Rule 10b-5 thereunder, and that Sabin aided and abetted these violations. The complaint also alleges that Gray and Sabin circumvented internal accounting controls and falsified Axesstel's books and records in violation of Section 13(b)(5) of the Exchange Act and Rule 13b2-1 thereunder; that Axesstel violated the reporting provisions of Section 13(a) of the Exchange Act and Rules 12b-20, 13a-1, 13a-11, and 13a-13 thereunder, and that Gray, Hickock and Sabin aided and abetted Axesstel's violations of 13(a) of the Exchange Act and Rules 12b-20, 13a-1, and 13a-13 while Gray aided and abetted Axesstel's violations of Rule 13a-11; that Axesstel violated the books and records and internal accounting controls provisions of Sections 13(b)(2)(A) and 13(b)(2)(B) of the Exchange Act and that Gray and Hickock aided and abetted these violations; and that by signing false Sarbanes-Oxley certifications and lying to Axesstel's auditor, Gray and Hickock violated Exchange Act Rules 13a-14 and 13b2-2.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Reported revenues in one region were inflated in two consecutive quarters.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- No automated warnings flagged.

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_baxterin_aaer4283_t3'></a>Item 18 of 51 — BAXTER INTERNATIONAL INC: Task 3 (fraud pattern)

- **Example ID:** `ex_case_baxterin_aaer4283_t3`
- **Case / Issuer:** BAXTER INTERNATIONAL INC (CIK `0000010456`)
- **SEC Release:** AAER-4283 (2022-02-22) — https://www.sec.gov/files/litigation/admin/2022/33-11032.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. Baxter is a publicly-traded, U.S.-based healthcare product company that generates the majority of its revenue outside of the U.S. Baxter reports its consolidated financial results in U.S. dollars, although many of its subsidiaries have a different functional currency as they manufacture and sell products globally and transact in foreign currencies. The values of these foreign currencies relative to the U.S. dollar fluctuate frequently. 2. From at least 1995 through July 2019, the foreign exchange rate convention (“FX Convention”) Baxter used to record foreign currency transactions recognized by subsidiaries in their functional currencies and to uniformly translate the results of subsidiaries with foreign functional currencies into U.S. dollars was not in accordance with U.S. generally accepted accounting principles (“GAAP”). 3. Beginning in at least 2009 and continuing through July 2019, Baxter improperly leveraged its FX Convention by engaging in intra-company transactions for the purpose of generating foreign exchange accounting gains or avoiding foreign exchange accounting losses (the “FX Transactions”). These FX Transactions had the effect of materially misstating Baxter’s net income as reported in its public filings. 4. In October 2019, Baxter announced that it was conducting an internal investigation concerning the FX Transactions. In March 2020, Baxter restated its financial statements, which reduced its previously reported net income for 2017 through June 30, 2019 and retained earnings as of January 1, 2017 by $582 million, collectively. Of this amount, $517 million was related to foreign exchange gains and losses dating back to 2010, which was in part attributable to FX Transactions. 5. Based on this conduct, and as described in further detail below, Baxter violated Sections 17(a)(2) and 17(a)(3) of the Securities Act and Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 13a-1, 13a-11 and 13a-13 thereunder.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_baxterin_aaer4283_t3_0`
- Document: AAER order / release — dated 2022-02-22
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11032.pdf
- Where: page 2 of 8
- Find via Ctrl+F: search the source for: “1. Baxter is a publicly-traded, U.S.-based healthcare product company…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. Baxter is a publicly-traded, U.S.-based healthcare product company that generates
> the majority of its revenue outside of the U.S.  Baxter reports its consolidated financial results in
> U.S. dollars, although many of its subsidiaries have a different functional currency as they
> manufacture and sell products globally and transact in foreign currencies.  The values of these
> foreign currencies relative to the U.S. dollar fluctuate frequently.
> 2. From at least 1995 through July 2019, the foreign exchange rate convention (“FX
> Convention”) Baxter used to record foreign currency transactions recognized by subsidiaries in their
> functional currencies and to uniformly translate the results of subsidiaries with foreign functional
> currencies into U.S. dollars was not in accordance with U.S. generally accepted accounting
> principles (“GAAP”).
> 3. Beginning in at least 2009 and continuing through July 2019, Baxter improperly
> leveraged its FX Convention by engaging in intra-company transactions for the purpose of
> generating foreign exchange accounting gains or avoiding foreign exchange accounting losses (the
> “FX Transactions”).  These FX Transactions had the effect of materially misstating Baxter’s net
> income as reported in its public filings.
> 4. In October 2019, Baxter announced that it was conducting an internal investigation
> concerning the FX Transactions.  In March 2020, Baxter restated its financial statements, which
> reduced its previously reported net income for 2017 through June 30, 2019 and retained earnings as
> of January 1, 2017 by $582 million, collectively.  Of this amount, $517 million was related to
> foreign exchange gains and losses dating back to 2010, which was in part attributable to FX
> Transactions.
> 5. Based on this conduct, and as described in further detail below, Baxter violated
> Sections 17(a)(2) and 17(a)(3) of the Securities Act and Sections 13(a), 13(b)(2)(A), and
> 13(b)(2)(B) of the Exchange Act and Rules 13a-1, 13a-11 and 13a-13 thereunder.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `EARNINGS_SMOOTHING`
- **Proposed Explanation:** DRAFT: A non-GAAP foreign exchange convention was used to generate foreign exchange gains that helped meet earnings targets.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `proposed_category_without_cues`: no EARNINGS_SMOOTHING definition cue occurs in the input

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_borgwarn_aaer4164_t3'></a>Item 19 of 51 — BORGWARNER INC: Task 3 (fraud pattern)

- **Example ID:** `ex_case_borgwarn_aaer4164_t3`
- **Case / Issuer:** BORGWARNER INC (CIK `0000908255`)
- **SEC Release:** AAER-4164 (2020-08-26) — https://www.sec.gov/files/litigation/admin/2020/34-89677.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. From 2012 until the fourth quarter of 2016, BorgWarner failed to estimate its “incurred but not reported” or “IBNR” liability for future asbestos claims. As a result, BorgWarner’s financial statements were materially misstated. Although the Company recorded liabilities for filed asbestos-related claims and noted that future claims were probable, prior to 2016, BorgWarner concluded that it could not reasonably estimate its IBNR liability for future asbestos claims. BorgWarner came to this conclusion without conducting sufficient analysis, including any substantive quantitative inquiry, despite possessing nearly 40 years of historical raw claims data. Rather, the Company’s assessment was based on untested qualitative assumptions not relevant to calculating an estimate. As reported in its 2017 Form 10-K/A, filed in 2018, BorgWarner could have estimated its IBNR asbestos liability as early as 2012. 2. In the fourth quarter of 2016, BorgWarner recorded a pre-tax $703.6 million charge for the IBNR liability and identified the charge as being the result of a change in estimate. Thereafter, the Company concluded that the charge was the result of an error and filed a restatement in 2018 to reflect its IBNR liabilities in appropriate prior periods dating back to 2012. The restated numbers were material to the Company’s financial statements and impacted, among other items, the amounts accrued for asbestos-related liabilities and pre-tax earnings. BorgWarner reported that its failure to record the IBNR estimate was due to a material weakness in the Company’s internal controls over financial reporting. 3. As a result of the conduct described in this Order, BorgWarner violated Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 13a-1, 13a-11, and 13a-13 thereunder.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_borgwarn_aaer4164_t3_0`
- Document: AAER order / release — dated 2020-08-26
- SEC URL: https://www.sec.gov/files/litigation/admin/2020/34-89677.pdf
- Where: page 2 of 6
- Find via Ctrl+F: search the source for: “1. From 2012 until the fourth quarter of 2016,…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. From 2012 until the fourth quarter of 2016, BorgWarner failed to estimate its
> “incurred but not reported” or “IBNR” liability for future asbestos claims.  As a result,
> BorgWarner’s financial statements were materially misstated.  Although the Company recorded
> liabilities for filed asbestos-related claims and noted that future claims were probable, prior to
> 2016, BorgWarner concluded that it could not reasonably estimate its IBNR liability for future
> asbestos claims.  BorgWarner came to this conclusion without conducting sufficient analysis,
> including any substantive quantitative inquiry, despite possessing nearly 40 years of historical raw
> claims data.  Rather, the Company’s assessment was based on untested qualitative assumptions not
> relevant to calculating an estimate.  As reported in its 2017 Form 10-K/A, filed in 2018,
> BorgWarner could have estimated its IBNR asbestos liability as early as 2012.
> 2. In the fourth quarter of 2016, BorgWarner recorded a pre-tax $703.6 million charge
> for the IBNR liability and identified the charge as being the result of a change in estimate.
> Thereafter, the Company concluded that the charge was the result of an error and filed a
> restatement in 2018 to reflect its IBNR liabilities in appropriate prior periods dating back to 2012.
> The restated numbers were material to the Company’s financial statements and impacted, among
> other items, the amounts accrued for asbestos-related liabilities and pre-tax earnings.  BorgWarner
> reported that its failure to record the IBNR estimate was due to a material weakness in the
> Company’s internal controls over financial reporting.
> 3. As a result of the conduct described in this Order, BorgWarner violated Sections
> 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 13a-1, 13a-11, and 13a-13
> thereunder.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: No estimate of the liability for future (incurred but not reported) asbestos claims was recorded despite available historical claims data.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- No automated warnings flagged.

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_brixmorp_aaer4061_t3'></a>Item 20 of 51 — Brixmor Property Group Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_brixmorp_aaer4061_t3`
- **Case / Issuer:** Brixmor Property Group Inc. (CIK `0001581068`)
- **SEC Release:** AAER-4061 (2019-08-01) — https://www.sec.gov/files/litigation/admin/2019/34-86538.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. These proceedings arise from Brixmor’s violations of the antifraud and books and records provisions of the Exchange Act. Brixmor is a publicly-traded real estate investment trust (“REIT”) that is one of the nation’s largest owners and operators of open-air shopping centers. Between the third quarter of 2013 and the third quarter of 2015 (the “Relevant Period”), Brixmor, acting through its then senior executives, manipulated and falsely reported its “Same Property Net Operating Income Growth Rate,” or “SP NOI Growth Rate,” a non-GAAP measure relied on by investors and analysts to assess Brixmor’s financial performance. During the Relevant Period, Brixmor materially misstated its SP NOI Growth Rate in all but one of its quarterly filings (Forms 10-Q), each of its two annual filings (Forms 10-K), and its related Forms 8-K.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_brixmorp_aaer4061_t3_0`
- Document: AAER order / release — dated 2019-08-01
- SEC URL: https://www.sec.gov/files/litigation/admin/2019/34-86538.pdf
- Where: page 2 of 13
- Find via Ctrl+F: search the source for: “1. These proceedings arise from Brixmor’s violations of the…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. These proceedings arise from Brixmor’s violations of the antifraud and books and
> records provisions of the Exchange Act.  Brixmor is a publicly-traded real estate investment trust
> (“REIT”) that is one of the nation’s largest owners and operators of open-air shopping centers.
> Between the third quarter of 2013 and the third quarter of 2015 (the “Relevant Period”),
> Brixmor, acting through its then senior executives, manipulated and falsely reported its “Same
> Property Net Operating Income Growth Rate,” or “SP NOI Growth Rate,” a non-GAAP measure
> relied on by investors and analysts to assess Brixmor’s financial performance.  During the
> Relevant Period, Brixmor materially misstated its SP NOI Growth Rate in all but one of its
> quarterly filings (Forms 10-Q), each of its two annual filings (Forms 10-K), and its related Forms
> 8-K.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `EARNINGS_SMOOTHING`
- **Proposed Explanation:** DRAFT: A non-GAAP same-property NOI growth rate was manipulated so that reported growth matched targets each quarter.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: NARRATIVE_DISTORTION | task_fit suggestion: core | Drafter noted alternatives: NARRATIVE_DISTORTION

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `proposed_category_without_cues`: no EARNINGS_SMOOTHING definition cue occurs in the input

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_chsinc_aaer4330_t3'></a>Item 21 of 51 — CHS INC: Task 3 (fraud pattern)

- **Example ID:** `ex_case_chsinc_aaer4330_t3`
- **Case / Issuer:** CHS INC (CIK `0000823277`)
- **SEC Release:** AAER-4330 (2022-09-02) — https://www.sec.gov/files/litigation/admin/2022/34-95663.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This matter concerns violations of the reporting, books and records, and internal accounting controls provisions of the Exchange Act by CHS. As part of its business, the company enters into contracts with railroads to transport commodities throughout North America. From at least 2014 through 2018, a CHS employee manipulated the quantities and values of these rail freight contracts. He was able to do this because of CHS’s insufficient internal accounting controls. For example, CHS allowed the employee to both execute trades and determine their valuations. As a result of the employee’s misconduct, CHS filed materially false financial statements with the Commission on Forms 10-K, 10-Q, and 8-K. CHS later restated its net income for its fiscal years 2014 through 2018.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_chsinc_aaer4330_t3_0`
- Document: AAER order / release — dated 2022-09-02
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/34-95663.pdf
- Where: page 2 of 5
- Find via Ctrl+F: search the source for: “1. This matter concerns violations of the reporting, books…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. This matter concerns violations of the reporting, books and records, and internal
> accounting controls provisions of the Exchange Act by CHS. As part of its business, the company
> enters into contracts with railroads to transport commodities throughout North America. From at
> least 2014 through 2018, a CHS employee manipulated the quantities and values of these rail
> freight contracts. He was able to do this because of CHS’s insufficient internal accounting controls.
> For example, CHS allowed the employee to both execute trades and determine their valuations. As
> a result of the employee’s misconduct, CHS filed materially false financial statements with the
> Commission on Forms 10-K, 10-Q, and 8-K. CHS later restated its net income for its fiscal years
> 2014 through 2018.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: An employee manipulated the quantities and values of rail freight contracts that he both traded and valued.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `proposed_category_without_cues`: no ACCOUNTING_ESTIMATE definition cue occurs in the input

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_cmp_aaer4340_t3'></a>Item 22 of 51 — Compass Minerals International, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_cmp_aaer4340_t3`
- **Case / Issuer:** Compass Minerals International, Inc. (CIK `0001227654`)
- **SEC Release:** AAER-4340 (2022-09-23) — https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- **Release Status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
This case involves various disclosure violations by Compass Minerals. From 2017 to 2018, Compass made repeated misrepresentations about its plans to reduce costs and about the production levels at its Goderich salt mine. [...] In 2017, Compass told investors this upgrade was “progressing on plan” and that it would generate $30 million in annual savings for the company beginning in 2018—equivalent to about a 17% increase in the company’s operating income. These statements were materially misleading. [...] In early 2018, Compass told investors the upgrade had already saved the company $5 million in 2017. This was not true. While the upgrade had reduced certain expenses by about $1 million, overall in 2017, the upgrade had instead increased costs that year.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_cmp_aaer4340_cmp_a`
- Document: AAER order — dated 2022-09-23
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where: page 2 of 17; order paragraph ≈1 (approximate; check the page)
- Find via Ctrl+F: search the source for: “This case involves various disclosure violations by Compass Minerals.…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER summary para 1

> This case involves various disclosure violations by Compass Minerals. From 2017 to 2018, Compass made repeated misrepresentations about its plans to reduce costs and about the production levels at its Goderich salt mine.

**[model-visible source]** `Evidence ID: ev_case_cmp_aaer4340_cmp_b`
- Document: AAER order — dated 2022-09-23
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where: page 2 of 17; order paragraph ≈3 (approximate; check the page)
- Find via Ctrl+F: search the source for: “In 2017, Compass told investors this upgrade was “progressing…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER summary para 3

> In 2017, Compass told investors this upgrade was “progressing on plan” and that it would generate $30 million in annual savings for the company beginning in 2018—equivalent to about a 17% increase in the company’s operating income. These statements were materially misleading.

**[model-visible source]** `Evidence ID: ev_case_cmp_aaer4340_cmp_c`
- Document: AAER order — dated 2022-09-23
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where: page 2 of 17; order paragraph ≈4 (approximate; check the page)
- Find via Ctrl+F: search the source for: “In early 2018, Compass told investors the upgrade had…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER summary para 4

> In early 2018, Compass told investors the upgrade had already saved the company $5 million in 2017. This was not true. While the upgrade had reduced certain expenses by about $1 million, overall in 2017, the upgrade had instead increased costs that year.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_cmp_aaer4340_cmp_alt`
- Document: AAER order — dated 2022-09-23
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where: page 3 of 17; order paragraph ≈6 (approximate; check the page)
- Find via Ctrl+F: search the source for: “In addition to these violations involving Goderich, from the…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: Second mechanism: failure to assess financial consequences at an acquired subsidiary (loss-contingency/accrual style issue); basis for alternative categories

> In addition to these violations involving Goderich, from the fourth quarter of 2017 to the first quarter of 2022, Compass failed to adequately assess

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_cmp_aaer4340_cmp_interim`
- Document: AAER order — dated 2022-09-23
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where: page 11 of 17; order paragraph ≈44 (approximate; check the page)
- Find via Ctrl+F: search the source for: “In addition to the disclosure issues described above, Compass…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: Third mechanism: interim salt-inventory costing not GAAP-compliant (forecasted vs actual cost per ton); basis for alternative ACCOUNTING_ESTIMATE

> In addition to the disclosure issues described above, Compass materially misstated its interim financial results by using a salt interim inventory accounting methodology that did not comply with GAAP. In July 2021, the company determined that, from at least 2005 through the third quarter of 2021, it had improperly valued its salt inventory at interim periods using forecasted cost per ton rather than actual costs as required by GAAP.19 The error had a material impact on certain interim periods but did not affect Compass’s annual financial results.

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_cmp_aaer4340_cmp_restated`
- Document: AAER order — dated 2022-09-23
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where: page 11 of 17; order paragraph ≈45 (approximate; check the page)
- Find via Ctrl+F: search the source for: “Compass subsequently restated its quarterly segment results for the…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: Restatement mentioned by the order (interim segment results Q1 2019 - Q1 2021)

> Compass subsequently restated its quarterly segment results for the first quarter of 2019 through the first quarter of 2021.

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: The misconduct is misleading statements to investors about cost savings and production levels (and a deficient disclosure process), i.e. deceptive narrative framing rather than a specific accounting entry.
- **Known Ambiguities / Drafter Notes:** The same order makes THREE findings: (1) misleading Goderich cost-savings/production statements (used as the input), (2) failure to assess/accrue the financial consequences at an acquired Brazilian subsidiary (liability recognition; EXPENSE_DEFERRAL-like), (3) non-GAAP interim salt-inventory costing with a quarterly restatement (ACCOUNTING_ESTIMATE-like). The 'dominant mechanism' is a reviewer judgement. | Input excerpts are three verbatim AAER excerpts joined with [...]; they cover only mechanism (1). A description including mechanisms (2)-(3) could be labelled differently. | Drafter noted alternatives: ACCOUNTING_ESTIMATE, EXPENSE_DEFERRAL

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `multi_mechanism_order`: ev_case_cmp_aaer4340_cmp_alt describes an ADDITIONAL finding of the same order that is not in the input; the excerpt choice decides the label (guideline T3-R5)
- `warning` `multi_mechanism_order`: ev_case_cmp_aaer4340_cmp_interim describes an ADDITIONAL finding of the same order that is not in the input; the excerpt choice decides the label (guideline T3-R5)

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_diamondf_aaer3527_t3'></a>Item 23 of 51 — Diamond Foods Inc: Task 3 (fraud pattern)

- **Example ID:** `ex_case_diamondf_aaer3527_t3`
- **Case / Issuer:** Diamond Foods Inc (CIK `0001320947`)
- **SEC Release:** AAER-3527 (2014-01-09) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22902
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
The Securities and Exchange Commission ("Commission") today filed separate actions against Diamond Foods, Inc. ("Diamond"), a San Francisco-based snack food company, and its former chief executive officer (CEO) Michael Mendes, and its former chief financial officer (CFO) Steven Neil for their roles in an accounting scheme to falsify walnut costs in order to boost earnings and meet estimates by stock analysts. According to the Commission's complaints against former CFO Steven Neil and Diamond, which were filed in federal court in San Francisco, Neil directed the effort to fraudulently underreport money paid to walnut growers by delaying the recording of payments into later fiscal periods. In internal e-mails, Neil referred to these commodity costs as a "lever" to manage earnings in Diamond's financial statements. By manipulating walnut costs, Diamond correspondingly reported higher net income and inflated earnings to exceed analysts' estimates for fiscal quarters in 2010 and 2011. After Diamond restated its financial results in November 2012 to reflect the true costs of acquiring walnuts, the company's stock price slid to just $17 per share from a high of $90 per share in 2011. Diamond Foods agreed to pay $5 million to settle the SEC's charges. Former CEO Michael Mendes, who allegedly should have known that Diamond's reported walnut cost was incorrect at the time he certified the company's financial statements, also agreed to settle charges against him. The SEC's litigation continues against Neil. According to the Commission's complaints filed against Neil and Diamond, one of the company's significant lines of business involves buying walnuts from its growers and selling the walnuts to retailers. With sharp increases in walnut prices in 2010, Diamond encountered a situation where it needed to pay more to its growers in order to maintain longstanding relationships with them. Yet Diamond could not increase the amounts paid to growers for walnuts, which was its largest commodity cost, without also decreasing the net income that Diamond reports to the investing public. And Neil was facing pressure to meet or exceed the earnings estimates of Wall Street stock analysts.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_diamondf_aaer3527_t3_0`
- Document: AAER order / release — dated 2014-01-09
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22902
- Where: page n/a
- Find via Ctrl+F: search the source for: “The Securities and Exchange Commission ("Commission") today filed separate…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> The Securities and Exchange Commission ("Commission") today filed separate actions against Diamond Foods, Inc. ("Diamond"), a San Francisco-based snack food company, and its former chief executive officer (CEO) Michael Mendes, and its former chief financial officer (CFO) Steven Neil for their roles in an accounting scheme to falsify walnut costs in order to boost earnings and meet estimates by stock analysts.
> 
> According to the Commission's complaints against former CFO Steven Neil and Diamond, which were filed in federal court in San Francisco, Neil directed the effort to fraudulently underreport money paid to walnut growers by delaying the recording of payments into later fiscal periods. In internal e-mails, Neil referred to these commodity costs as a "lever" to manage earnings in Diamond's financial statements. By manipulating walnut costs, Diamond correspondingly reported higher net income and inflated earnings to exceed analysts' estimates for fiscal quarters in 2010 and 2011. After Diamond restated its financial results in November 2012 to reflect the true costs of acquiring walnuts, the company's stock price slid to just $17 per share from a high of $90 per share in 2011.
> 
> Diamond Foods agreed to pay $5 million to settle the SEC's charges. Former CEO Michael Mendes, who allegedly should have known that Diamond's reported walnut cost was incorrect at the time he certified the company's financial statements, also agreed to settle charges against him. The SEC's litigation continues against Neil.
> 
> According to the Commission's complaints filed against Neil and Diamond, one of the company's significant lines of business involves buying walnuts from its growers and selling the walnuts to retailers. With sharp increases in walnut prices in 2010, Diamond encountered a situation where it needed to pay more to its growers in order to maintain longstanding relationships with them. Yet Diamond could not increase the amounts paid to growers for walnuts, which was its largest commodity cost, without also decreasing the net income that Diamond reports to the investing public. And Neil was facing pressure to meet or exceed the earnings estimates of Wall Street stock analysts.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `EXPENSE_DEFERRAL`
- **Proposed Explanation:** DRAFT: Payments to walnut growers were recorded in later fiscal periods than incurred, understating cost of goods sold to meet analyst estimates.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: EARNINGS_SMOOTHING | task_fit suggestion: core | Drafter noted alternatives: EARNINGS_SMOOTHING

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['estimat']; EARNINGS_SMOOTHING: ["analysts' estimates", 'meet estimates', 'meet or exceed the earnings estimates']
- `warning` `proposed_category_without_cues`: no EXPENSE_DEFERRAL definition cue occurs in the input

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_elancoan_aaer4537_t3'></a>Item 24 of 51 — Elanco Animal Health Inc: Task 3 (fraud pattern)

- **Example ID:** `ex_case_elancoan_aaer4537_t3`
- **Case / Issuer:** Elanco Animal Health Inc (CIK `0001739104`)
- **SEC Release:** AAER-4537 (2024-11-12) — https://www.sec.gov/files/litigation/admin/2024/33-11326.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This matter concerns Elanco’s failure to disclose material information concerning its sales practices that rendered statements it made about its revenue growth misleading. Following a spin-off from Eli Lilly and Company (“Lilly”) in September 2018, Elanco emphasized internally the importance of meeting guidance on its revenue, core revenue growth, and earnings-per-share (“EPS”) provided to investors and analysts, to prove that Elanco could succeed as a standalone entity. Alongside cost-saving efforts and new product development, it repeatedly highlighted to investors the growing demand from end-users in animal health generally and for its products in particular. 2. From the first quarter of 2019 to the first quarter of 2020, Elanco relied on quarter- end incentives to its distributors so Elanco could make sales to meet its internal quarterly revenue and core revenue growth targets (the “Quarter-End Incentivized Sales” or “Incentivized Sales”). More specifically, Elanco would entice distributors to make end-of-quarter purchases in excess of then-existing customer demand by offering them incentives such as rebates and extended payment terms. These incentives allowed Elanco to improve its revenue each quarter, but caused distributors to purchase products ahead of end-user demand. Without these Incentivized Sales, Elanco would have missed its internal revenue and core growth targets in each quarter in 2019. 3. Internally, Elanco employees raised concerns about the use of Quarter-End Incentivized Sales, including that relying on such sales could negatively impact future inventory levels at distributors (i.e., “channel inventory”) and consequently future revenue. Despite these concerns, Elanco failed to disclose the use of its Quarter-End Incentivized Sales publicly, rendering positive statements it made about revenue materially misleading. Indeed, Elanco publicly attributed its revenue growth to strong consumer demand. Moreover, Elanco also failed to warn investors of the impact Incentivized Sales to distributors in excess of consumer demand could have on its future revenue and core revenue growth, and that its future performance may suffer if its distributors refused the enticements. 4. Ultimately, Elanco decided to stop offering Quarter-End Incentivized Sales to distributors and to reduce channel inventory in the first quarter of 2020, which impacted Elanco’s revenue and profits for the quarter. On May 7, 2020, Elanco announced an expected $160 million decline in revenue for the first and second quarters of 2020 that caused its share price to drop by over 13%. The statement cited the uncertainty of the COVID-19 pandemic and a “strategic change” in Elanco’s inventory management practices – including reductions in channel inventory – as the reason for the decline. Elanco publicly stated that it had not anticipated a strategic change to reduce channel inventory levels when it started the year. However, prior to the onset of the COVID-19 pandemic, Elanco had already planned to gradually reduce channel inventory levels 3 each quarter and issued lower annual revenue guidance at the start of 2020 that incorporated that change. In addition, internal documents and communications from prior to the COVID-19 pandemic reflect that Elanco was planning to make a larger change to its channel inventory levels in connection with a planned merger in the second half of the year. 5. As a result of such conduct, and as described in more detail below, Elanco violated Securities Act Sections 17(a)(2) and (3) and Exchange Act Section 13(a) and Rules 12b-20, 13a-1, 13a-11, 13a-13, and 13a-15(a) thereunder. RESPONDENT 6. Elanco Animal Health Inc. is an Indiana corporation headquartered in Greenfield, Indiana. Elanco manufactures and sells animal health products, such as flea and tick medications, livestock feed additives, and vaccines. Elanco’s common stock is registered under Section 12(b) of the Exchange Act and trades on the New York Stock
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_elancoan_aaer4537_t3_0`
- Document: AAER order / release — dated 2024-11-12
- SEC URL: https://www.sec.gov/files/litigation/admin/2024/33-11326.pdf
- Where: page 2 of 12
- Find via Ctrl+F: search the source for: “1. This matter concerns Elanco’s failure to disclose material…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. This matter concerns Elanco’s failure to disclose material information concerning its
> sales practices that rendered statements it made about its revenue growth misleading. Following a
> spin-off from Eli Lilly and Company (“Lilly”) in September 2018, Elanco emphasized internally
> the importance of meeting guidance on its revenue, core revenue growth, and earnings-per-share
> (“EPS”) provided to investors and analysts, to prove that Elanco could succeed as a standalone
> entity. Alongside cost-saving efforts and new product development, it repeatedly highlighted to
> investors the growing demand from end-users in animal health generally and for its products in
> particular.
> 
> 2. From the first quarter of 2019 to the first quarter of 2020, Elanco relied on quarter-
> end incentives to its distributors so Elanco could make sales to meet its internal quarterly revenue
> and core revenue growth targets (the “Quarter-End Incentivized Sales” or “Incentivized Sales”).
> More specifically, Elanco would entice distributors to make end-of-quarter purchases in excess of
> then-existing customer demand by offering them incentives such as rebates and extended payment
> terms. These incentives allowed Elanco to improve its revenue each quarter, but caused distributors
> to purchase products ahead of end-user demand. Without these Incentivized Sales, Elanco would
> have missed its internal revenue and core growth targets in each quarter in 2019.
> 
> 3. Internally, Elanco employees raised concerns about the use of Quarter-End
> Incentivized Sales, including that relying on such sales could negatively impact future inventory
> levels at distributors (i.e., “channel inventory”) and consequently future revenue. Despite these
> concerns, Elanco failed to disclose the use of its Quarter-End Incentivized Sales publicly,
> rendering positive statements it made about revenue materially misleading. Indeed, Elanco publicly
> attributed its revenue growth to strong consumer demand. Moreover, Elanco also failed to warn
> investors of the impact Incentivized Sales to distributors in excess of consumer demand could have
> on its future revenue and core revenue growth, and that its future performance may suffer if its
> distributors refused the enticements.
> 
> 4. Ultimately, Elanco decided to stop offering Quarter-End Incentivized Sales to
> distributors and to reduce channel inventory in the first quarter of 2020, which impacted Elanco’s
> revenue and profits for the quarter. On May 7, 2020, Elanco announced an expected $160 million
> decline in revenue for the first and second quarters of 2020 that caused its share price to drop by
> over 13%. The statement cited the uncertainty of the COVID-19 pandemic and a “strategic
> change” in Elanco’s inventory management practices – including reductions in channel inventory –
> as the reason for the decline. Elanco publicly stated that it had not anticipated a strategic change to
> reduce channel inventory levels when it started the year. However, prior to the onset of the
> COVID-19 pandemic, Elanco had already planned to gradually reduce channel inventory levels 
> 
>  3
> each quarter and issued lower annual revenue guidance at the start of 2020 that incorporated that
> change. In addition, internal documents and communications from prior to the COVID-19
> pandemic reflect that Elanco was planning to make a larger change to its channel inventory levels
> in connection with a planned merger in the second half of the year.
> 
> 5. As a result of such conduct, and as described in more detail below, Elanco violated
> Securities Act Sections 17(a)(2) and (3) and Exchange Act Section 13(a) and Rules 12b-20, 13a-1,
> 13a-11, 13a-13, and 13a-15(a) thereunder.
> 
> RESPONDENT
> 
> 6. Elanco Animal Health Inc. is an Indiana corporation headquartered in Greenfield,
> Indiana. Elanco manufactures and sells animal health products, such as flea and tick medications,
> livestock feed additives, and vaccines. Elanco’s common stock is registered under Section 12(b) of
> the Exchange Act and trades on the New York Stock

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: The company did not disclose that quarter-end distributor incentives, not end-user demand, drove part of its reported revenue growth.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: EARNINGS_SMOOTHING: ['eps']; EXPENSE_DEFERRAL: ['rebates']; NARRATIVE_DISTORTION: ['failed to disclose', 'materially misleading']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_fifththi_aaer3514_t3'></a>Item 25 of 51 — FIFTH THIRD BANCORP: Task 3 (fraud pattern)

- **Example ID:** `ex_case_fifththi_aaer3514_t3`
- **Case / Issuer:** FIFTH THIRD BANCORP (CIK `0000035527`)
- **SEC Release:** AAER-3514 (2013-12-04) — https://www.sec.gov/files/litigation/admin/2013/33-9490.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
This proceeding results from Fifth Third’s failure to record substantial losses during the financial crisis by not properly accounting for a portion of its commercial real estate loan portfolio. In the third quarter of 2008, Fifth Third decided to sell large pools of non-performing commercial loans. When Fifth Third decided to sell the loans, Generally Accepted Accounting Principles (“GAAP”) required the company to reclassify them from “held for investment” to “held for sale,” and to carry them at fair value.2 Because the fair values of these loans were significantly below Fifth Third’s carrying values, classifying them as held for sale would have resulted in a $169 million impairment, and increased Fifth Third’s pretax loss in the third quarter of 2008 by 132 percent. Fifth Third’s Chief Financial Officer Daniel Poston was familiar with the company’s loan sale efforts and understood the relevant accounting rules. Nevertheless, he failed to direct that Fifth Third classify the loans as required, and made statements in a Fifth Third management representation letter to Fifth Third’s auditors that, in light of the company’s loan sale activities, were not true. Fifth Third’s and Poston’s accounting violations operated to deceive investors during a time of significant upheaval and financial distress for the company. As the real estate market declined in 2007 and 2008, Fifth Third’s non-performing assets (“NPAs”) increased substantially. In the third quarter of 2008, it became clear that Fifth Third would no longer be able to rely on its collections and related “work-out” efforts to significantly reduce its NPAs. The only alternative the company meaningfully considered was selling some of its non-performing loans. In July 2008, Poston and the other members of Fifth Third’s Corporate Credit Committee authorized the head of Fifth Third’s commercial banking division (“the EVP”) to determine the likely sales prices for certain pools of non-performing loans. At the time, Fifth Third was carrying these loans at about 75 percent of unpaid balances (as a result of allowances for incurred credit losses and charge-offs taken against the unpaid principal balances). Loan brokers
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_fifththi_aaer3514_t3_0`
- Document: AAER order / release — dated 2013-12-04
- SEC URL: https://www.sec.gov/files/litigation/admin/2013/33-9490.pdf
- Where: page 2 of 12
- Find via Ctrl+F: search the source for: “This proceeding results from Fifth Third’s failure to record…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> This proceeding results from Fifth Third’s failure to record substantial losses during the
> financial crisis by not properly accounting for a portion of its commercial real estate loan portfolio.
> In the third quarter of 2008, Fifth Third decided to sell large pools of non-performing commercial
> loans.  When Fifth Third decided to sell the loans, Generally Accepted Accounting Principles
> (“GAAP”) required the company to reclassify them from “held for investment” to “held for sale,”
> and to carry them at fair value.2  Because the fair values of these loans were significantly below
> Fifth Third’s carrying values, classifying them as held for sale would have resulted in a $169
> million impairment, and increased Fifth Third’s pretax loss in the third quarter of 2008 by 132
> percent.  Fifth Third’s Chief Financial Officer Daniel Poston was familiar with the company’s loan
> sale efforts and understood the relevant accounting rules.  Nevertheless, he failed to direct that
> Fifth Third classify the loans as required, and made statements in a Fifth Third management
> representation letter to Fifth Third’s auditors that, in light of the company’s loan sale activities,
> were not true.  Fifth Third’s and Poston’s accounting violations operated to deceive investors
> during a time of significant upheaval and financial distress for the company.
> 
> As the real estate market declined in 2007 and 2008, Fifth Third’s non-performing assets
> (“NPAs”) increased substantially.  In the third quarter of 2008, it became clear that Fifth Third
> would no longer be able to rely on its collections and related “work-out” efforts to significantly
> reduce its NPAs.  The only alternative the company meaningfully considered was selling some of
> its non-performing loans.  In July 2008, Poston and the other members of Fifth Third’s Corporate
> Credit Committee authorized the head of Fifth Third’s commercial banking division (“the EVP”)
> to determine the likely sales prices for certain pools of non-performing loans.  At the time, Fifth
> Third was carrying these loans at about 75 percent of unpaid balances (as a result of allowances for
> incurred credit losses and charge-offs taken against the unpaid principal balances).  Loan brokers

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `EXPENSE_DEFERRAL`
- **Proposed Explanation:** DRAFT: Loans the bank had decided to sell were not reclassified to held for sale at fair value, so a known impairment was not recorded in the quarter.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: ACCOUNTING_ESTIMATE | task_fit suggestion: core | Drafter noted alternatives: ACCOUNTING_ESTIMATE

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `proposed_category_without_cues`: no EXPENSE_DEFERRAL definition cue occurs in the input
- `info` `definition_keyword_trap`: 'impairment' present: appears in BOTH ACCOUNTING_ESTIMATE ('impairment judgments') and EXPENSE_DEFERRAL ('delayed impairment recognition'); guideline T3-R3

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_firstnat_aaer3622_t3'></a>Item 26 of 51 — First National Community Bancorp Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_firstnat_aaer3622_t3`
- **Case / Issuer:** First National Community Bancorp Inc. (CIK `n/a`)
- **SEC Release:** AAER-3622 (2015-01-28) — https://www.sec.gov/files/litigation/admin/2015/33-9714.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. First National Community Bancorp (“FNCB” or “the Company”), the holding company of First National Community Bank located in Dunmore, Pennsylvania, materially understated the provision for other-than-temporary impairment (“OTTI” or “losses”) for its investment securities portfolio in FNCB’s financial statements filed with its Annual Report on Form 10-K for the year-ended December 31, 2009 (“2009 Annual Report”) and quarterly reports on Form 10-Q for the first and second quarters of 2010. 2. In 2009, FNCB’s investment securities portfolio included certain pooled trust preferred securities, and other securities. Pursuant to generally accepted accounting principles (“GAAP”), FNCB was required to report in its financial statements filed with the Commission the amount of OTTI on the securities in its investment portfolio. FNCB’s methodology for determining the amount of OTTI did not comply with GAAP and, as a result, FNCB understated OTTI for the relevant reporting periods. 3. During 2009, FNCB’s former Principal Financial Officer, William Lance, was responsible for establishing and maintaining accounting policies and procedures to ensure that FNCB calculated OTTI in accordance with GAAP. Lance, however, failed to establish and maintain the necessary policies and procedures and, as a result, he caused FNCB to record materially understated OTTI in its 2009 annual financial statement filed with the Commission. The material understatement of OTTI at year-end 2009 also resulted in FNCB reporting materially misstated OTTI in its quarterly reports for the first and second quarters of 2010. Lance, however, had resigned from FNCB prior to the preparation and filing of the quarterly reports Form 10-Q for the period ended March 31, 2010 and June 30, 2010. 4. On October 27, 2010, FNCB disclosed that the Company’s 2009 Annual Report and the financial statements filed for the quarters-ended March 31, 2010 and June 30, 2010, should no longer be relied upon. FNCB further disclosed that the previously filed financial statements contained errors relating to, among other things, the accounting for OTTI on certain investment securities. On December 2, 2011, over a year later, FNCB filed restated financial statements for the year-ended December 31, 2009 (“2009 Restatement”), which provided for additional pre-tax losses of $31.5 million, increasing the originally reported net loss before income taxes of $21.4 million to $52.9 million. FNCB also concluded that its disclosure controls and procedures and internal controls over financial reporting of OTTI losses during the relevant reporting period were materially deficient. [...] 5. In the 2009 Restatement, FNCB increased OTTI losses by $14.4 million for a reported total of $20.6 million - more than 230 percent over the originally reported $6.2 million OTTI amount. Approximately $13.6 million of the $14.4 million increase was attributed specifically to the flawed methodology used by FNCB for the original OTTI valuations. 6. In August 2010, approximately two months before FNCB publically announced its intention to restate its financial statements, FNCB sold 100,000 shares of unregistered stock to a private investor. The subscription agreement used in the sale incorporated by reference the materially misstated financial statements for year-end 2009 and the first quarter of 2010. 7. As a result, FNCB violated several provisions of the federal securities laws, including the reporting, internal controls, and books and records provisions. Lance was a cause of FNCB’s reporting, internal controls, and books and records violations with regard to the 2009 Annual Report. RESPONDENTS 8. First National Community Bancorp Inc. (“FNCB”), the holding company of First National Community Bank, is located in Dunmore, Pennsylvania. FNCB’s common
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_firstnat_aaer3622_t3_0`
- Document: AAER order / release — dated 2015-01-28
- SEC URL: https://www.sec.gov/files/litigation/admin/2015/33-9714.pdf
- Where: page 2 of 10
- Find via Ctrl+F: search the source for: “1. First National Community Bancorp (“FNCB” or “the Company”),…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. First National Community Bancorp (“FNCB” or “the Company”), the holding
> company of First National Community Bank located in Dunmore, Pennsylvania, materially
> understated the provision for other-than-temporary impairment (“OTTI” or “losses”) for its
> investment securities portfolio in FNCB’s financial statements filed with its Annual Report on
> Form 10-K for the year-ended December 31, 2009 (“2009 Annual Report”) and quarterly reports
> on Form 10-Q for the first and second quarters of 2010.
> 
> 2. In 2009, FNCB’s investment securities portfolio included certain pooled trust
> preferred securities, and other securities.  Pursuant to generally accepted accounting principles
> (“GAAP”), FNCB was required to report in its financial statements filed with the Commission the
> amount of OTTI on the securities in its investment portfolio.  FNCB’s methodology for
> determining the amount of OTTI did not comply with GAAP and, as a result, FNCB understated
> OTTI for the relevant reporting periods.
> 
> 3. During 2009, FNCB’s former Principal Financial Officer, William Lance, was
> responsible for establishing and maintaining accounting policies and procedures to ensure that
> FNCB calculated OTTI in accordance with GAAP.  Lance, however, failed to establish and
> maintain the necessary policies and procedures and, as a result, he caused FNCB to record
> materially understated OTTI in its 2009 annual financial statement filed with the Commission.
> The material understatement of OTTI at year-end 2009 also resulted in FNCB reporting materially
> misstated OTTI in its quarterly reports for the first and second quarters of 2010.  Lance, however,
> had resigned from FNCB prior to the preparation and filing of the quarterly reports Form 10-Q for
> the period ended March 31, 2010 and June 30, 2010.
> 
> 4. On October 27, 2010, FNCB disclosed that the Company’s 2009 Annual Report
> and the financial statements filed for the quarters-ended March 31, 2010 and June 30, 2010, should
> no longer be relied upon.  FNCB further disclosed that the previously filed financial statements
> contained errors relating to, among other things, the accounting for OTTI on certain investment
> securities.  On December 2, 2011, over a year later, FNCB filed restated financial statements for
> the year-ended December 31, 2009 (“2009 Restatement”), which provided for additional pre-tax
> losses of $31.5 million, increasing the originally reported net loss before income taxes of $21.4
> million to $52.9 million.  FNCB also concluded that its disclosure controls and procedures and
> internal controls over financial reporting of OTTI losses during the relevant reporting period were
> materially deficient.

**[model-visible source]** `Evidence ID: ev_case_firstnat_aaer3622_t3_1`
- Document: AAER order / release — dated 2015-01-28
- SEC URL: https://www.sec.gov/files/litigation/admin/2015/33-9714.pdf
- Where: page 3 of 10; order paragraph ≈4 (approximate; check the page)
- Find via Ctrl+F: search the source for: “5. In the 2009 Restatement, FNCB increased OTTI losses…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 5. In the 2009 Restatement, FNCB increased OTTI losses by $14.4 million for a
> reported total of $20.6 million - more than 230 percent over the originally reported $6.2 million
> OTTI amount.  Approximately $13.6 million of the $14.4 million increase was attributed
> specifically to the flawed methodology used by FNCB for the original OTTI valuations.
> 
> 6. In August 2010, approximately two months before FNCB publically announced
> its intention to restate its financial statements, FNCB sold 100,000 shares of unregistered stock to
> a private investor.  The subscription agreement used in the sale incorporated by reference the
> materially misstated financial statements for year-end 2009 and the first quarter of 2010.
> 
> 7. As a result, FNCB violated several provisions of the federal securities laws,
> including the reporting, internal controls, and books and records provisions.  Lance was a cause of
> FNCB’s reporting, internal controls, and books and records violations with regard to the 2009
> Annual Report.
> 
> RESPONDENTS
> 
> 8. First National Community Bancorp Inc. (“FNCB”), the holding company of First
> National Community Bank, is located in Dunmore, Pennsylvania.  FNCB’s common

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: Other-than-temporary impairment on investment securities was understated because the impairment methodology did not comply with GAAP.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `info` `definition_keyword_trap`: 'impairment' present: appears in BOTH ACCOUNTING_ESTIMATE ('impairment judgments') and EXPENSE_DEFERRAL ('delayed impairment recognition'); guideline T3-R3

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_gentexco_aaer4373_t3'></a>Item 27 of 51 — GENTEX CORP: Task 3 (fraud pattern)

- **Example ID:** `ex_case_gentexco_aaer4373_t3`
- **Case / Issuer:** GENTEX CORP (CIK `0000355811`)
- **SEC Release:** AAER-4373 (2023-02-07) — https://www.sec.gov/files/litigation/admin/2023/34-96819.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This matter involves deficiencies in Gentex’s accounting for its executive and employee bonus compensation programs from the third quarter of 2015 through the second quarter of 2018 (the “Relevant Period”). These deficiencies were caused by an ineffective system of internal accounting controls, which made it possible for the company’s then-Chief Accounting Officer, Nash, and others in the accounting group, to make certain adjustments to the bonus compensation accruals without the required accounting analysis or without adequate supporting documentation. 2. As set forth herein, in certain quarters, Nash departed from Gentex’s procedure for estimating the bonus compensation accruals. Additionally, because the bonuses were calculated and paid based on pre-tax profits of the company, the adjustments were made late in Gentex’s quarterly financial statement closing process. He also failed to sufficiently document the basis for his accounting judgments related to certain accrual estimates. 3. Further, during Gentex’s quarterly closing process for the third quarter of 2015, after Gentex’s Chief Financial Officer (“CFO”) had instructed Nash to reserve funds for a potential executive bonus program, Nash directed a $300,000 accrual for the program. Nash subsequently determined that the accrual would cause Gentex to miss the consensus earnings per share (“EPS”) estimates for the quarter, and the next day, he directed a reduction to the accrual by $200,000. As a result, Gentex publicly reported EPS in line with consensus EPS estimates. If Nash had not reduced the accrual, Gentex would have missed consensus EPS estimates by one penny. 4. Nash directed the initial accrual for the executive bonus program and the subsequent reduction to the accrual without performing an analysis of the relevant criteria under generally accepted accounting principles in the U.S. (“GAAP”). As a result of his conduct, Nash violated Section 13(b)(5) of the Exchange Act, which prohibits knowingly circumventing or knowingly failing to implement a system of internal accounting controls. Nash further violated Rule 13b2-1 under the Exchange Act, which prohibits any person from directly or indirectly falsifying, or causing the falsification of, any book, record, or account required by the Exchange Act. 5. In addition, Gentex failed to devise and maintain a sufficient system of internal accounting controls related to its closing process, including its accounting for bonus compensation, and failed to maintain internal control over financial reporting.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_gentexco_aaer4373_t3_0`
- Document: AAER order / release — dated 2023-02-07
- SEC URL: https://www.sec.gov/files/litigation/admin/2023/34-96819.pdf
- Where: page 2 of 9
- Find via Ctrl+F: search the source for: “1. This matter involves deficiencies in Gentex’s accounting for…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. This matter involves deficiencies in Gentex’s accounting for its executive and
> employee bonus compensation programs from the third quarter of 2015 through the second quarter
> of 2018 (the “Relevant Period”).  These deficiencies were caused by an ineffective system of
> internal accounting controls, which made it possible for the company’s then-Chief Accounting
> Officer, Nash, and others in the accounting group, to make certain adjustments to the bonus
> compensation accruals without the required accounting analysis or without adequate supporting
> documentation.
> 
> 2. As set forth herein, in certain quarters, Nash departed from Gentex’s procedure for
> estimating the bonus compensation accruals.  Additionally, because the bonuses were calculated
> and paid based on pre-tax profits of the company, the adjustments were made late in Gentex’s
> quarterly financial statement closing process.  He also failed to sufficiently document the basis for
> his accounting judgments related to certain accrual estimates.
> 
> 3. Further, during Gentex’s quarterly closing process for the third quarter of 2015,
> after Gentex’s Chief Financial Officer (“CFO”) had instructed Nash to reserve funds for a potential
> executive bonus program, Nash directed a $300,000 accrual for the program.  Nash subsequently
> determined that the accrual would cause Gentex to miss the consensus earnings per share (“EPS”)
> estimates for the quarter, and the next day, he directed a reduction to the accrual by $200,000.  As a
> result, Gentex publicly reported EPS in line with consensus EPS estimates.  If Nash had not
> reduced the accrual, Gentex would have missed consensus EPS estimates by one penny.
> 
> 4. Nash directed the initial accrual for the executive bonus program and the
> subsequent reduction to the accrual without performing an analysis of the relevant criteria under
> generally accepted accounting principles in the U.S. (“GAAP”).  As a result of his conduct, Nash
> violated Section 13(b)(5) of the Exchange Act, which prohibits knowingly circumventing or
> knowingly failing to implement a system of internal accounting controls. Nash further violated
> Rule 13b2-1 under the Exchange Act, which prohibits any person from directly or indirectly
> falsifying, or causing the falsification of, any book, record, or account required by the Exchange
> Act.
> 
> 5. In addition, Gentex failed to devise and maintain a sufficient system of internal
> accounting controls related to its closing process, including its accounting for bonus compensation,
> and failed to maintain internal control over financial reporting.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `EARNINGS_SMOOTHING`
- **Proposed Explanation:** DRAFT: Bonus compensation accruals were adjusted late in the quarterly close without required analysis or support, outside the normal estimation procedure.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: ACCOUNTING_ESTIMATE | task_fit suggestion: core | Drafter noted alternatives: ACCOUNTING_ESTIMATE

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['estimat', 'judgment', 'reserve']; EARNINGS_SMOOTHING: ['consensus', 'eps']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_gttcommu_aaer4459_t3'></a>Item 28 of 51 — GTT Communications, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_gttcommu_aaer4459_t3`
- **Case / Issuer:** GTT Communications, Inc. (CIK `n/a`)
- **SEC Release:** AAER-4459 (2023-09-25) — https://www.sec.gov/files/litigation/admin/2023/33-11241.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. GTT made materially misleading statements and omissions relating to Cost-of- Revenue (“COR”) in certain 2019 and 2020 Exchange Act annual, quarterly, and current reports. COR, referred to by GTT in public filings as Cost of Telecommunications Services, represents direct costs incurred by GTT in providing telecommunications services to its customers and is GTT’s largest operating expense. 2. GTT grew rapidly through a series of acquisitions in 2017 and 2018, but struggled to integrate the newly-acquired companies into GTT’s systems. As a result, two key operational systems – GTT’s Client Management Database (“CMD”) and its third-party bill processing system (the “BPS”) – started to show a persistent and growing discrepancy between actual invoices received through the BPS that related to COR and GTT’s expectation of what COR should be based on underlying supplier contracts in CMD. This discrepancy, which was widely known within GTT, was a clear sign that GTT’s COR accounting methodology was not working properly and that GTT had data integrity issues. 3. GTT’s accountants and operations staff investigated the cause of the discrepancy, but there was no effective way to compare the data in the two systems. Further, given the volume of transactions following the acquisitions, GTT did not have the resources to review its COR invoices manually for proper classification and validity. By at least mid-2018, GTT knew that it did not have sufficient information systems or resources to record and report COR accurately and fairly following the 2017 and 2018 acquisitions. Despite that knowledge, GTT failed to implement and maintain policies and procedures designed to provide reasonable assurance that the COR reflected in GTT’s financial statements was based on reasonable support. There also was a knowledge disconnect between GTT’s operations employees, who managed the company’s COR- related data, and the accounting employees, who used that data to record and report COR. Both groups were confused as to the other’s role: operations did not fully appreciate how accounting used the data they provided, and accounting did not fully understand what the data reflected and its limitations. Consequently, GTT’s conduct fell below the standard of care of a reasonable, similarly situated company. 4. As a result, GTT failed to disclose material facts concerning certain unsupported adjustments to COR, which caused the statements that GTT made concerning COR to be misleading in light of the circumstances. These adjustments concerned COR-In-Advance (i.e., pre- paid expense) and COR vendor disputes and were reported in GTT’s Forms 10-Q for the quarters ended September 30, 2019, and March 31, 2020, and in GTT’s Form 10-K for the fiscal year ended December 31, 2019, and in related earnings releases on Forms 8-K. GTT also made material
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_gttcommu_aaer4459_t3_0`
- Document: AAER order / release — dated 2023-09-25
- SEC URL: https://www.sec.gov/files/litigation/admin/2023/33-11241.pdf
- Where: page 2 of 12
- Find via Ctrl+F: search the source for: “1. GTT made materially misleading statements and omissions relating…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. GTT made materially misleading statements and omissions relating to Cost-of-
> Revenue (“COR”) in certain 2019 and 2020 Exchange Act annual, quarterly, and current reports.
> COR, referred to by GTT in public filings as Cost of Telecommunications Services, represents
> direct costs incurred by GTT in providing telecommunications services to its customers and is
> GTT’s largest operating expense.
> 2. GTT grew rapidly through a series of acquisitions in 2017 and 2018, but struggled
> to integrate the newly-acquired companies into GTT’s systems.  As a result, two key operational
> systems – GTT’s Client Management Database (“CMD”) and its third-party bill processing system
> (the “BPS”) – started to show a persistent and growing discrepancy between actual invoices
> received through the BPS that related to COR and GTT’s expectation of what COR should be
> based on underlying supplier contracts in CMD.  This discrepancy, which was widely known
> within GTT, was a clear sign that GTT’s COR accounting methodology was not working properly
> and that GTT had data integrity issues.
> 3. GTT’s accountants and operations staff investigated the cause of the discrepancy,
> but there was no effective way to compare the data in the two systems.  Further, given the volume
> of transactions following the acquisitions, GTT did not have the resources to review its COR
> invoices manually for proper classification and validity.  By at least mid-2018, GTT knew that it
> did not have sufficient information systems or resources to record and report COR accurately and
> fairly following the 2017 and 2018 acquisitions.  Despite that knowledge, GTT failed to implement
> and maintain policies and procedures designed to provide reasonable assurance that the COR
> reflected in GTT’s financial statements was based on reasonable support.  There also was a
> knowledge disconnect between GTT’s operations employees, who managed the company’s COR-
> related data, and the accounting employees, who used that data to record and report COR.  Both
> groups were confused as to the other’s role:  operations did not fully appreciate how accounting
> used the data they provided, and accounting did not fully understand what the data reflected and its
> limitations.  Consequently, GTT’s conduct fell below the standard of care of a reasonable,
> similarly situated company.
> 4. As a result, GTT failed to disclose material facts concerning certain unsupported
> adjustments to COR, which caused the statements that GTT made concerning COR to be
> misleading in light of the circumstances.  These adjustments concerned COR-In-Advance (i.e., pre-
> paid expense) and COR vendor disputes and were reported in GTT’s Forms 10-Q for the quarters
> ended September 30, 2019, and March 31, 2020, and in GTT’s Form 10-K for the fiscal year ended
> December 31, 2019, and in related earnings releases on Forms 8-K.  GTT also made material

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `EXPENSE_DEFERRAL`
- **Proposed Explanation:** DRAFT: Cost of revenue was understated through unsupported adjustments when actual invoices exceeded expected costs.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `proposed_category_without_cues`: no EXPENSE_DEFERRAL definition cue occurs in the input

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_hertzglo_aaer4012_t3'></a>Item 29 of 51 — HERTZ GLOBAL HOLDINGS, INC: Task 3 (fraud pattern)

- **Example ID:** `ex_case_hertzglo_aaer4012_t3`
- **Case / Issuer:** HERTZ GLOBAL HOLDINGS, INC (CIK `0001657853`)
- **SEC Release:** AAER-4012 (2018-12-31) — https://www.sec.gov/files/litigation/admin/2018/33-10601.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. Respondent Hertz Global Holdings, Inc. (“Hertz Holdings”) is the accounting successor to an entity also called Hertz Global Holdings, Inc. (“Hertz Global”), and Respondent The Hertz Corporation (“Hertz Corp.”) is its wholly owned subsidiary. 2. From at least February 2012 through March 2014, Hertz’s public filings materially misstated pretax income because of accounting errors made in a number of business units, and over multiple reporting periods, as reflected in the Restatement that Hertz filed on July 16, 2015. Part of the misstated income resulted from errors made in various accounts that are subject to management estimate. For example, Hertz’s car rental business routinely recovers sums of money from third parties for damages that occur during rental. Hertz estimated an allowance for uncollectible amounts as an offset to what it recorded as potential recoveries. For years, Hertz’s allowance related expenses were understated and income was inflated because Hertz relied on inappropriate estimation methodologies that resulted in inadequate allowances and write-offs. The inappropriate methodologies occurred within a pressured corporate environment where, in certain instances, there was an inappropriate emphasis on meeting internal budgets, business plans, and earnings estimates. 3. Pressure also existed at times when other inadequate disclosures were filed with the Commission. For example, Hertz, consistent with the regular course of its business, routinely estimated how long it would hold cars before disposing of them and replacing them. The planned holding periods were one of the variables in the formula Hertz used to depreciate its car rental assets, and also could have impacted other aspects of Hertz’s business, such as maintenance costs. During 2013, Hertz decided to extend the holding periods of a significant portion of its U.S. car rental fleet. That decision, and its impact on aspects of Hertz’s business, were not adequately disclosed to investors. 4. Also in 2013, after having already revised its earnings guidance downward, Hertz reaffirmed the revised guidance publicly in November 2013 despite certain internal analysis indicating that the revised guidance had been based in part on inaccurate information and that certain recent internal estimates fell below the low end of that guidance range. [...] 5. On July 16, 2015, Hertz restated its financial results for 2012, 2013, and prior periods, including selected data for 2011 (unaudited). Including revisions made in early 2014, the company reduced its previously reported GAAP pretax income by a total of $235 million (the “Restatement”). The Restatement identified 17 areas with material accounting errors across the company’s business units, identified additional information regarding historical depreciation and planned holding periods, identified eleven separate material weaknesses in Hertz’s internal controls over financial reporting, and acknowledged that “an inconsistent and sometimes inappropriate tone at the top” had existed and may have contributed to a number of errors, misstatements and omissions. 6. Based on the foregoing and the conduct described herein below, Hertz Holdings violated Sections 17(a)(2) and 17(a)(3) of the Securities Act and Sections 13(a), 13(b)(2)(A) and 13(b)(2)(B) of the Exchange Act and Rules 12b-20, 13a-1, 13a-11 and 13a-13 thereunder, and Hertz Corp. violated Section 15(d) of the Exchange Act and Rules 12b-20, 15d-1, 15d-11 and 15d- 13 thereunder.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_hertzglo_aaer4012_t3_0`
- Document: AAER order / release — dated 2018-12-31
- SEC URL: https://www.sec.gov/files/litigation/admin/2018/33-10601.pdf
- Where: page 2 of 12
- Find via Ctrl+F: search the source for: “1. Respondent Hertz Global Holdings, Inc. (“Hertz Holdings”) is…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. Respondent Hertz Global Holdings, Inc. (“Hertz Holdings”) is the accounting
> successor to an entity also called Hertz Global Holdings, Inc. (“Hertz Global”), and Respondent The
> Hertz Corporation (“Hertz Corp.”) is its wholly owned subsidiary.
> 
> 2. From at least February 2012 through March 2014, Hertz’s public filings materially
> misstated pretax income because of accounting errors made in a number of business units, and over
> multiple reporting periods, as reflected in the Restatement that Hertz filed on July 16, 2015.  Part of
> the misstated income resulted from errors made in various accounts that are subject to management
> estimate.  For example, Hertz’s car rental business routinely recovers sums of money from third
> parties for damages that occur during rental.  Hertz estimated an allowance for uncollectible
> amounts as an offset to what it recorded as potential recoveries.  For years, Hertz’s allowance
> related expenses were understated and income was inflated because Hertz relied on inappropriate
> estimation methodologies that resulted in inadequate allowances and write-offs.  The inappropriate
> methodologies occurred within a pressured corporate environment where, in certain instances, there
> was an inappropriate emphasis on meeting internal budgets, business plans, and earnings estimates.
> 
> 3. Pressure also existed at times when other inadequate disclosures were filed with the
> Commission.  For example, Hertz, consistent with the regular course of its business, routinely
> estimated how long it would hold cars before disposing of them and replacing them.  The planned
> holding periods were one of the variables in the formula Hertz used to depreciate its car rental
> assets, and also could have impacted other aspects of Hertz’s business, such as maintenance costs.
> During 2013, Hertz decided to extend the holding periods of a significant portion of its U.S. car
> rental fleet.  That decision, and its impact on aspects of Hertz’s business, were not adequately
> disclosed to investors.
> 
> 4. Also in 2013, after having already revised its earnings guidance downward, Hertz
> reaffirmed the revised guidance publicly in November 2013 despite certain internal analysis
> indicating that the revised guidance had been based in part on inaccurate information and that
> certain recent internal estimates fell below the low end of that guidance range.

**[model-visible source]** `Evidence ID: ev_case_hertzglo_aaer4012_t3_1`
- Document: AAER order / release — dated 2018-12-31
- SEC URL: https://www.sec.gov/files/litigation/admin/2018/33-10601.pdf
- Where: page 3 of 12; order paragraph ≈4 (approximate; check the page)
- Find via Ctrl+F: search the source for: “5. On July 16, 2015, Hertz restated its financial…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 5. On July 16, 2015, Hertz restated its financial results for 2012, 2013, and prior
> periods, including selected data for 2011 (unaudited).  Including revisions made in early 2014, the
> company reduced its previously reported GAAP pretax income by a total of $235 million (the
> “Restatement”).  The Restatement identified 17 areas with material accounting errors across the
> company’s business units, identified additional information regarding historical depreciation and
> planned holding periods, identified eleven separate material weaknesses in Hertz’s internal controls
> over financial reporting, and acknowledged that “an inconsistent and sometimes inappropriate tone
> at the top” had existed and may have contributed to a number of errors, misstatements and
> omissions.
> 
> 6. Based on the foregoing and the conduct described herein below, Hertz Holdings
> violated Sections 17(a)(2) and 17(a)(3) of the Securities Act and Sections 13(a), 13(b)(2)(A) and
> 13(b)(2)(B) of the Exchange Act and Rules 12b-20, 13a-1, 13a-11 and 13a-13 thereunder, and
> Hertz Corp. violated Section 15(d) of the Exchange Act and Rules 12b-20, 15d-1, 15d-11 and 15d-
> 13 thereunder.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: Errors in accounts subject to management estimate, such as the allowance for uncollectible damage recoveries, misstated pretax income.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['allowance', 'depreciation', 'estimat']; NARRATIVE_DISTORTION: ['omission']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_hillinte_aaer4185_t3'></a>Item 30 of 51 — Hill International, Inc. et al.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_hillinte_aaer4185_t3`
- **Case / Issuer:** Hill International, Inc. et al. (CIK `n/a`)
- **SEC Release:** AAER-4185 (2020-10-05) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-24939
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
Litigation Release No. 24939 / October 5, 2020 Accounting and Auditing Enforcement Release No. 4185 / October 5, 2020 Securities and Exchange Commission v. Hill International, Inc. et al., No. 1:20-cv-02143 (E.D. Pa. filed January 16, 2020) MAIN CONTENT Text Goes here On October 1, 2020, the U.S. District Court for the Eastern District of Pennsylvania entered a final consent judgment against Nicholas Tornello, a former senior accountant at Hill International, Inc. The SEC's complaint, filed on January 16, 2020, alleged that Tornello failed to correct approximately $5 million in accounting errors relating to foreign currency exchange losses incurred by Hill, and attempted to "bleed" those losses out over time. As alleged, this conduct reduced the negative impact of the losses, resulting in overstated net income on the company's financial statements. Without admitting or denying the SEC's allegations, Tornello consented to the entry of the final judgment, which enjoins him from violating the record-keeping and internal controls provisions of Section 13(b)(5) of the Securities and Exchange Act of 1934 and Rule 13b2-1 thereunder, and from aiding and abetting violations of the books and records and reporting provisions of 13(a) and13(b)(2)(A) of the Exchange Act and Rules 12b-20, 13a-1, 13a-11, and 13a-13 thereunder. The judgment also orders Tornello to pay a $25,000 civil penalty. In addition, the Commission instituted administrative proceedings, made findings, and, pursuant to Rule 102(e) of the Commission's Rules of Practice, suspended Tornello from appearing and practicing before the SEC as an accountant, which includes not participating in the financial reporting or audits of public companies, with a right to apply for reinstatement after one year. Without admitting or denying the Commission's findings, Tornello consented to the suspension. The company and Ronald Emma, Hill's former Chief Accounting Officer, previously settled the Commission's claims against them. The investigation and litigation were conducted by John V. Donnelly III, Jack Easton, Cecilia B. Connor, and Daniel Berman, and supervised by Jennifer C. Barry, Kingdon Kase, and Kelly L. Gibson of the Philadelphia Regional Office. End text Complaint <div class="grid_3 omega"> <ul class="bullet-1"> <li><a href="/litigation/complaints/20xx/compxxxxx.pdf">SEC Complaint</a></li> </ul> </div> Return to top SEC homepage About the SEC Budget & Performance Careers Commission Votes Contact Contracts Transparency Accessibility & Disability Super Intelligence FOIA Inspector General No FEAR Act Data Ombuds SEC Excess Personal Property Guidance Websites Investor.gov Related Sites USA.gov Site Information Plain Writing Privacy & Security Site Map Stay connected. Sign up for email updates. Your email address Sign Up X Facebook Instagram RSS YouTube
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_hillinte_aaer4185_t3_0`
- Document: AAER order / release — dated 2020-10-05
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-24939
- Where: page n/a
- Find via Ctrl+F: search the source for: “Litigation Release No. 24939 / October 5, 2020 Accounting…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> Litigation Release No. 24939 / October 5, 2020
> 
> Accounting and Auditing Enforcement Release No. 4185 / October 5, 2020
> 
> Securities and Exchange Commission v. Hill International, Inc. et al., No. 1:20-cv-02143 (E.D. Pa. filed January 16, 2020)
> 
> MAIN CONTENT
> Text Goes here
> 
> On October 1, 2020, the U.S. District Court for the Eastern District of Pennsylvania entered a final consent judgment against Nicholas Tornello, a former senior accountant at Hill International, Inc.
> 
> The SEC's complaint, filed on January 16, 2020, alleged that Tornello failed to correct approximately $5 million in accounting errors relating to foreign currency exchange losses incurred by Hill, and attempted to "bleed" those losses out over time. As alleged, this conduct reduced the negative impact of the losses, resulting in overstated net income on the company's financial statements.
> 
> Without admitting or denying the SEC's allegations, Tornello consented to the entry of the final judgment, which enjoins him from violating the record-keeping and internal controls provisions of Section 13(b)(5) of the Securities and Exchange Act of 1934 and Rule 13b2-1 thereunder, and from aiding and abetting violations of the books and records and reporting provisions of 13(a) and13(b)(2)(A) of the Exchange Act and Rules 12b-20, 13a-1, 13a-11, and 13a-13 thereunder. The judgment also orders Tornello to pay a $25,000 civil penalty.
> 
> In addition, the Commission instituted administrative proceedings, made findings, and, pursuant to Rule 102(e) of the Commission's Rules of Practice, suspended Tornello from appearing and practicing before the SEC as an accountant, which includes not participating in the financial reporting or audits of public companies, with a right to apply for reinstatement after one year. Without admitting or denying the Commission's findings, Tornello consented to the suspension.
> 
> The company and Ronald Emma, Hill's former Chief Accounting Officer, previously settled the Commission's claims against them.
> 
> The investigation and litigation were conducted by John V. Donnelly III, Jack Easton, Cecilia B. Connor, and Daniel Berman, and supervised by Jennifer C. Barry, Kingdon Kase, and Kelly L. Gibson of the Philadelphia Regional Office.
> 
> End text
> 
> Complaint
> <div class="grid_3 omega">
> <ul class="bullet-1">
> <li><a href="/litigation/complaints/20xx/compxxxxx.pdf">SEC Complaint</a></li>
> </ul>
> </div>
> 
> Return to top
> 
> SEC homepage
> 
> About the SEC
> 
> Budget & Performance
> 
> Careers
> 
> Commission Votes
> 
> Contact
> 
> Contracts
> 
> Transparency
> 
> Accessibility & Disability
> 
> Super Intelligence
> 
> FOIA
> 
> Inspector General
> 
> No FEAR Act Data
> 
> Ombuds
> 
> SEC Excess Personal Property Guidance
> 
> Websites
> 
> Investor.gov
> 
> Related Sites
> 
> USA.gov
> 
> Site Information
> 
> Plain Writing
> 
> Privacy & Security
> 
> Site Map
> 
> Stay connected. Sign up for email updates.
> 
> Your email address
> 
> Sign Up
> 
> X
> 
> Facebook
> 
> Instagram
> 
> RSS
> 
> YouTube

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `EARNINGS_SMOOTHING`
- **Proposed Explanation:** DRAFT: Foreign currency exchange losses were not corrected but bled out over time, overstating net income.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: EXPENSE_DEFERRAL | task_fit suggestion: core | Drafter noted alternatives: EXPENSE_DEFERRAL

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `proposed_category_without_cues`: no EARNINGS_SMOOTHING definition cue occurs in the input

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_ideanomi_aaer4512_t3'></a>Item 31 of 51 — IDEANOMICS, INC.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_ideanomi_aaer4512_t3`
- **Case / Issuer:** IDEANOMICS, INC. (CIK `0000837852`)
- **SEC Release:** AAER-4512 (2024-08-09) — https://www.sec.gov/files/litigation/admin/2024/33-11296.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. These proceedings involve multiple acts of accounting and disclosure fraud by Ideanomics, a publicly traded company, and its senior management. Beginning in at least 2017 and continuing through at least 2019, Ideanomics and its senior executives engaged in the following misconduct: • Ideanomics issued a false and misleading press release on November 13, 2017, in which it provided $300 million revenue guidance for fiscal year 2017.4 At the time this press release was issued, there were numerous facts known to Company management indicating that the Company would not be able to meet this guidance. • In December 2017 and March 2019, Ideanomics’s then-Chairman Bruno Wu was substantively involved in negotiating agreements between Ideanomics and Tiger Sports Media, Ltd. (“Tiger Sports”) and Beijing Financial Holdings, Ltd. (“Beijing Financial”), Hong Kong-based entities, relating to transactions that benefited Wu personally. Wu falsely told Company management that those entities were not related to him or his companies, and Company management failed to properly investigate Wu’s connection to those entities. In fact, Wu exercised control over Tiger Sports and Beijing Financial and used cash and other assets from those companies for his personal benefit. In addition,
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_ideanomi_aaer4512_t3_0`
- Document: AAER order / release — dated 2024-08-09
- SEC URL: https://www.sec.gov/files/litigation/admin/2024/33-11296.pdf
- Where: page 2 of 25
- Find via Ctrl+F: search the source for: “1. These proceedings involve multiple acts of accounting and…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. These proceedings involve multiple acts of accounting and disclosure fraud by
> Ideanomics, a publicly traded company, and its senior management.  Beginning in at least 2017
> and continuing through at least 2019, Ideanomics and its senior executives engaged in the
> following misconduct:
> 
> • Ideanomics issued a false and misleading press release on November 13, 2017, in which it
> provided $300 million revenue guidance for fiscal year 2017.4  At the time this press
> release was issued, there were numerous facts known to Company management indicating
> that the Company would not be able to meet this guidance.
> 
> • In December 2017 and March 2019, Ideanomics’s then-Chairman Bruno Wu was
> substantively involved in negotiating agreements between Ideanomics and Tiger Sports
> Media, Ltd. (“Tiger Sports”) and Beijing Financial Holdings, Ltd. (“Beijing Financial”),
> Hong Kong-based entities, relating to transactions that benefited Wu personally.  Wu
> falsely told Company management that those entities were not related to him or his
> companies, and Company management failed to properly investigate Wu’s connection to
> those entities.  In fact, Wu exercised control over Tiger Sports and Beijing Financial and
> used cash and other assets from those companies for his personal benefit.   In addition,

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: A press release gave revenue guidance management knew could not be met, and related-party involvement in agreements was not disclosed.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- No automated warnings flagged.

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_interfac_aaer4175_t3'></a>Item 32 of 51 — INTERFACE INC: Task 3 (fraud pattern)

- **Example ID:** `ex_case_interfac_aaer4175_t3`
- **Case / Issuer:** INTERFACE INC (CIK `0000715787`)
- **SEC Release:** AAER-4175 (2020-09-28) — https://www.sec.gov/files/litigation/admin/2020/33-10854.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. From the second quarter of 2015 through the second quarter of 2016, Interface, a global designer and manufacturer of modular carpet, reported earnings per share (“EPS”) that did [...] 2. The adjustments and misstatements were also material to Interface’s financial statements and caused Interface to make false disclosures in public filings, press releases, and earnings calls about its actual EPS results, its earnings growth, and its pattern of meeting or beating consensus analyst estimates. Had Lynch and Bauer ensured the financial statements complied with GAAP, Interface’s reported earnings would have been more volatile than reported, and in two quarters in which it reported meets of analyst consensus EPS, Interface would have in fact missed the consensus estimates. Consequently, Interface’s conduct was materially misleading to investors in violation of the federal securities laws. RESPONDENTS
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_interfac_aaer4175_t3_0`
- Document: AAER order / release — dated 2020-09-28
- SEC URL: https://www.sec.gov/files/litigation/admin/2020/33-10854.pdf
- Where: page 2 of 17
- Find via Ctrl+F: search the source for: “1. From the second quarter of 2015 through the…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. From the second quarter of 2015 through the second quarter of 2016, Interface, a
> global designer and manufacturer of modular carpet, reported earnings per share (“EPS”) that did

**[model-visible source]** `Evidence ID: ev_case_interfac_aaer4175_t3_1`
- Document: AAER order / release — dated 2020-09-28
- SEC URL: https://www.sec.gov/files/litigation/admin/2020/33-10854.pdf
- Where: page 3 of 17; order paragraph ≈1 (approximate; check the page)
- Find via Ctrl+F: search the source for: “2. The adjustments and misstatements were also material to…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 2. The adjustments and misstatements were also material to Interface’s financial
> statements and caused Interface to make false disclosures in public filings, press releases, and
> earnings calls about its actual EPS results, its earnings growth, and its pattern of meeting or beating
> consensus analyst estimates.  Had Lynch and Bauer ensured the financial statements complied with
> GAAP, Interface’s reported earnings would have been more volatile than reported, and in two
> quarters in which it reported meets of analyst consensus EPS, Interface would have in fact missed
> the consensus estimates.  Consequently, Interface’s conduct was materially misleading to investors
> in violation of the federal securities laws.
> RESPONDENTS

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `EARNINGS_SMOOTHING`
- **Proposed Explanation:** DRAFT: Unsupported manual adjustments were made when forecasts showed a likely miss of consensus EPS, boosting reported income.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: ACCOUNTING_ESTIMATE | task_fit suggestion: core | Drafter noted alternatives: ACCOUNTING_ESTIMATE

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['estimat']; EARNINGS_SMOOTHING: ['analyst estimates', 'consensus', 'eps']; NARRATIVE_DISTORTION: ['materially misleading', 'press release']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_khc_aaer4248_t3'></a>Item 33 of 51 — The Kraft Heinz Company: Task 3 (fraud pattern)

- **Example ID:** `ex_case_khc_aaer4248_t3`
- **Case / Issuer:** The Kraft Heinz Company (CIK `0001637459`)
- **SEC Release:** AAER-4248 (2021-09-03) — https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- **Release Status:** Findings made pursuant to the respondents' Offers of Settlement, accepted by the Commission; respondents consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
This matter concerns a multi-year expense management scheme by KHC’s procurement division to improperly reduce KHC’s cost of goods sold and achieve cost savings that were externally touted to the market and internally tied to performance-based targets. The misconduct resulted in KHC reporting inflated earnings before interest, taxes, depreciation and amortization (“EBITDA”), a key performance metric for investors. [...] In accordance with accounting principles generally accepted in the United States (“Generally Accepted Accounting Principles” or “U.S. GAAP”), if the upfront cash and discounts are tied to future commitments, then the expense savings must be recognized over the period the future obligations are satisfied. Procurement division employees, however, negotiated and maintained false and misleading supplier contracts that made it appear as if expense savings were provided in exchange for past or same-year events performed by KHC, when, in reality, they were upfront payments in exchange for a future benefit from KHC, in order to improperly recognize costs savings prematurely. [...] Over the Relevant Period, KHC entered into approximately 59 transactions which were improperly recognized as a result of the false and misleading documentation negotiated and generated by procurement division employees. Had these transactions been properly documented and accounted for, KHC’s cost of goods sold during that period would have been approximately $50 million higher than reported.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_khc_aaer4248_khc_a`
- Document: AAER order (corrected) — dated 2021-09-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- Where: page 2 of 14; order paragraph ≈1 (approximate; check the page)
- Find via Ctrl+F: search the source for: “This matter concerns a multi-year expense management scheme by…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER summary para 1

> This matter concerns a multi-year expense management scheme by KHC’s procurement division to improperly reduce KHC’s cost of goods sold and achieve cost savings that were externally touted to the market and internally tied to performance-based targets. The misconduct resulted in KHC reporting inflated earnings before interest, taxes, depreciation and amortization (“EBITDA”), a key performance metric for investors.

**[model-visible source]** `Evidence ID: ev_case_khc_aaer4248_khc_b`
- Document: AAER order (corrected) — dated 2021-09-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- Where: page 2 of 14; order paragraph ≈2 (approximate; check the page)
- Find via Ctrl+F: search the source for: “In accordance with accounting principles generally accepted in the…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER summary para 2

> In accordance with accounting principles generally accepted in the United States (“Generally Accepted Accounting Principles” or “U.S. GAAP”), if the upfront cash and discounts are tied to future commitments, then the expense savings must be recognized over the period the future obligations are satisfied. Procurement division employees, however, negotiated and maintained false and misleading supplier contracts that made it appear as if expense savings were provided in exchange for past or same-year events performed by KHC, when, in reality, they were upfront payments in exchange for a future benefit from KHC, in order to improperly recognize costs savings prematurely.

**[model-visible source]** `Evidence ID: ev_case_khc_aaer4248_khc_c`
- Document: AAER order (corrected) — dated 2021-09-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- Where: page 2 of 14; order paragraph ≈3 (approximate; check the page)
- Find via Ctrl+F: search the source for: “Over the Relevant Period, KHC entered into approximately 59…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER summary para 3

> Over the Relevant Period, KHC entered into approximately 59 transactions which were improperly recognized as a result of the false and misleading documentation negotiated and generated by procurement division employees. Had these transactions been properly documented and accounted for, KHC’s cost of goods sold during that period would have been approximately $50 million higher than reported.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_khc_aaer4248_khc_restate`
- Document: AAER order (corrected) — dated 2021-09-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- Where: page 2 of 14; order paragraph ≈4 (approximate; check the page)
- Find via Ctrl+F: search the source for: “These misleading transactions, along with numerous other misstated accounting…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER para 4: restatement scope and size

> These misleading transactions, along with numerous other misstated accounting entries, led KHC, in June 2019, to restate its financial statements on Form 10-K. The restatement included financial data reported for fiscal year (“FY”) 2015, as well as the financial statements contained in Forms 10-Q and 10-K for FYs 2016 and 2017 and the first three quarters of FY 2018 that were filed with the Commission. KHC corrected a total of $208 million in cost savings arising from 295 transactions, and also corrected its Adjusted EBITDA during the relevant period, as reflected in the restatement.

**[gold-supporting evidence (hidden from model; role: explanation_support)]** `Evidence ID: ev_case_khc_aaer4248_khc_fn_a`
- Document: 10-K FY2018 (contains the restatement of FY2015-FY2018 quarters) — dated 2019-06-07, accession 0001637459-19-000049
- SEC URL: https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. Financial Statements and Supplementary Data.”; ≈33% of the way through the document text
- Find via Ctrl+F: search the source for: “(a) Supplier Rebates—The correction of these misstatements resulted in…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Restatement item (a): the supplier-rebate component the AAER is about

> (a) Supplier Rebates—The correction of these misstatements resulted in an increase to cost of products sold of $94 million and an increase to benefit from income taxes of $18 million for the year ended December 30, 2017.

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `EXPENSE_DEFERRAL`
- **Proposed Explanation:** DRAFT: Supplier contracts were documented so that upfront payments tied to future commitments appeared to be same-year savings, causing cost savings (and thus cost of goods sold) to be recognized too early, i.e. expenses understated in the period; closest to the EXPENSE_DEFERRAL definition (understating expenses; delayed recognition).
- **Known Ambiguities / Drafter Notes:** The mechanism is premature recognition of cost SAVINGS (a reduction in cost of goods sold), not the usual deferral of an ordinary expense; the definition's 'understating expenses' is the closest wording. | False supplier documentation and unrealistic savings targets could support NARRATIVE_DISTORTION; no smoothing purpose is alleged, so EARNINGS_SMOOTHING is unlikely. | The order's findings against the company are settled and not binding on others; individual-respondent findings (internal controls, §13(b)(5)) are not the subject of this item. | Drafter noted alternatives: NARRATIVE_DISTORTION

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['premature']; ACCOUNTING_ESTIMATE: ['amortiz', 'depreciation']; EXPENSE_DEFERRAL: ['cost of goods sold', 'cost savings']; NARRATIVE_DISTORTION: ['key performance', 'touted']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_malvernb_aaer4441_t3'></a>Item 34 of 51 — Malvern Bancorp, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_malvernb_aaer4441_t3`
- **Case / Issuer:** Malvern Bancorp, Inc. (CIK `n/a`)
- **SEC Release:** AAER-4441 (2023-08-15) — https://www.sec.gov/files/litigation/admin/2023/33-11223.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. Between December 2017 and February 2021 (“Relevant Period”), Malvern repeatedly failed to timely recognize and appropriately account for issues related to several large commercial real estate loans resulting in material misstatements of Malvern’s financial statements for several quarters. Gangemi was Malvern’s Chief Financial Officer and principal accounting officer and reviewed and approved Malvern’s accounting that was improper. During the Relevant Period, Malvern failed to properly account for troubled debt restructurings, loan impairments and charge-offs, and impairment of other real estate owned. This led to Malvern’s restatement of its financial statements in its amended Form 10-Q for the quarter-ended December 31, 2019 and in its amended Form 10-K for the fiscal year-ended September 30, 2020. Throughout the Relevant Period, Malvern’s books and records with respect to these loans were inaccurate and its related internal accounting controls were ineffective. 2. Gangemi knew or should have known information indicating that Malvern’s accounting for the assets was incorrect. As Chief Financial Officer and principal accounting officer, Gangemi also failed to maintain accurate books and records and implement effective internal controls over financial reporting. 3. As a result of this conduct, Malvern violated Section 17(a)(2) and 17(a)(3) of the Securities Act, Section 13(a) of the Exchange Act and Rules 12b-20, 13a-1, 13a-11, and 13a-13 thereunder, and Section 13(b)(2)(A) and 13(b)(2)(B) of the Exchange Act. Gangemi caused Malvern’s violations. RESPONDENTS 4. Malvern Bancorp, Inc. (“Malvern”) was a corporation with its headquarters in Paoli,
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_malvernb_aaer4441_t3_0`
- Document: AAER order / release — dated 2023-08-15
- SEC URL: https://www.sec.gov/files/litigation/admin/2023/33-11223.pdf
- Where: page 2 of 13
- Find via Ctrl+F: search the source for: “1. Between December 2017 and February 2021 (“Relevant Period”),…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. Between December 2017 and February 2021 (“Relevant Period”), Malvern
> repeatedly failed to timely recognize and appropriately account for issues related to several large
> commercial real estate loans resulting in material misstatements of Malvern’s financial statements
> for several quarters. Gangemi was Malvern’s Chief Financial Officer and principal accounting
> officer and reviewed and approved Malvern’s accounting that was improper. During the Relevant
> Period, Malvern failed to properly account for troubled debt restructurings, loan impairments and
> charge-offs, and impairment of other real estate owned. This led to Malvern’s restatement of its
> financial statements in its amended Form 10-Q for the quarter-ended December 31, 2019 and in its
> amended Form 10-K for the fiscal year-ended September 30, 2020. Throughout the Relevant
> Period, Malvern’s books and records with respect to these loans were inaccurate and its related
> internal accounting controls were ineffective.
> 2. Gangemi knew or should have known information indicating that Malvern’s
> accounting for the assets was incorrect. As Chief Financial Officer and principal accounting
> officer, Gangemi also failed to maintain accurate books and records and implement effective
> internal controls over financial reporting.
> 3. As a result of this conduct, Malvern violated Section 17(a)(2) and 17(a)(3) of the
> Securities Act, Section 13(a) of the Exchange Act and Rules 12b-20, 13a-1, 13a-11, and 13a-13
> thereunder, and Section 13(b)(2)(A) and 13(b)(2)(B) of the Exchange Act. Gangemi caused
> Malvern’s violations.
> RESPONDENTS
> 4. Malvern Bancorp, Inc. (“Malvern”) was a corporation with its headquarters in Paoli,

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `EXPENSE_DEFERRAL`
- **Proposed Explanation:** DRAFT: Troubled debt restructurings, loan impairments, charge-offs and impairment of real estate owned were not recognized on time.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: ACCOUNTING_ESTIMATE | task_fit suggestion: core | Drafter noted alternatives: ACCOUNTING_ESTIMATE

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `proposed_category_without_cues`: no EXPENSE_DEFERRAL definition cue occurs in the input
- `info` `definition_keyword_trap`: 'impairment' present: appears in BOTH ACCOUNTING_ESTIMATE ('impairment judgments') and EXPENSE_DEFERRAL ('delayed impairment recognition'); guideline T3-R3

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_mat_aaer4355_t3'></a>Item 35 of 51 — Mattel, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_mat_aaer4355_t3`
- **Case / Issuer:** Mattel, Inc. (CIK `0000063276`)
- **SEC Release:** AAER-4355 (2022-10-21) — https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- **Release Status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
The audit committee’s investigation concluded that there were material misstatements in the tax-related valuation allowance for Q3 2017, which was understated by $109 million, and in the tax expense for Q4 2017, which was overstated by $109 million. The valuation allowance was understated in Q3 because Mattel’s Thomas the Tank Engine asset (“Thomas”) was erroneously treated for purposes of the valuation allowance calculation as a definite-lived asset that should be amortized, whereas at the time it was classified as an indefinite-lived asset on Mattel’s balance sheet.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_mat_aaer4355_mat_aaer_para1`
- Document: AAER order — dated 2022-10-21
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where: page 2 of 8; order paragraph ≈1 (approximate; check the page)
- Find via Ctrl+F: search the source for: “The audit committee’s investigation concluded that there were material…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER summary para 1 (cause of the misstatement)

> The audit committee’s investigation concluded that there were material misstatements in the tax-related valuation allowance for Q3 2017, which was understated by $109 million, and in the tax expense for Q4 2017, which was overstated by $109 million. The valuation allowance was understated in Q3 because Mattel’s Thomas the Tank Engine asset (“Thomas”) was erroneously treated for purposes of the valuation allowance calculation as a definite-lived asset that should be amortized, whereas at the time it was classified as an indefinite-lived asset on Mattel’s balance sheet.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_mat_aaer4355_mat_aaer_para2`
- Document: AAER order — dated 2022-10-21
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where: page 2 of 8; order paragraph ≈2 (approximate; check the page)
- Find via Ctrl+F: search the source for: “Because the Q3 understatement and Q4 overstatement self-corrected the…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER summary para 2 (restatement effects)

> Because the Q3 understatement and Q4 overstatement self-corrected the error for the fiscal year ended December 31, 2017, the FYE 2017 financial statements did not need to be restated. Mattel’s Form 10-K/A, filed on November 12, 2019, disclosed that the Q3 and Q4 financials were materially misstated and that, as a result of the $109 million misstatement, Mattel’s Q3 2017 provision for income taxes was understated by 14%, and net loss and net loss per share were understated by 15%. Additionally, Mattel’s Q4 2017 provision for income taxes was overstated by 62%, and net loss and net loss per share were overstated by 63% for that period.

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_mat_aaer4355_mat_aaer_nofraud`
- Document: AAER order — dated 2022-10-21
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where: page 2 of 8; order paragraph ≈1 (approximate; check the page)
- Find via Ctrl+F: search the source for: “The audit committee did not find that management had…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: Important qualifier

> The audit committee did not find that management had engaged in fraud.

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_mat_aaer4355_mat_aaer_ceo`
- Document: AAER order — dated 2022-10-21
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where: page 4 of 8; order paragraph ≈8 (approximate; check the page)
- Find via Ctrl+F: search the source for: “Mattel’s CFO did not inform Mattel’s CEO of the…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: Supports alternative NARRATIVE_DISTORTION (communication/disclosure failure)

> Mattel’s CFO did not inform Mattel’s CEO of the $109 million error.

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: The core misconduct is an error in the tax valuation allowance (a judgmental/estimate-based reserve) calculation, which understated Q3 2017 provision.
- **Known Ambiguities / Drafter Notes:** The error was a misclassification (indefinite- vs definite-lived asset), arguably a calculation error rather than an estimate manipulation. | Order also stresses failure to timely communicate/disclose a known error, supporting NARRATIVE_DISTORTION; no fraud was found. | Drafter noted alternatives: NARRATIVE_DISTORTION

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `no_fraud_finding`: evidence ev_case_mat_aaer4355_mat_aaer_nofraud states that no fraud was found; the case may be an error rather than fraudulent misreporting (guideline G4: boundary or exclude)

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_mdcpartn_aaer3849_t3'></a>Item 36 of 51 — MDC Partners Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_mdcpartn_aaer3849_t3`
- **Case / Issuer:** MDC Partners Inc. (CIK `n/a`)
- **SEC Release:** AAER-3849 (2017-01-18) — https://www.sec.gov/files/litigation/admin/2017/33-10283.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This matter arises from two sets of federal securities laws violations involving MDC Partners Inc., a publicly-traded marketing firm. First, for several years, MDCA failed to disclose significant amounts of compensation paid to its then Chairman and Chief Executive Officer, Miles S. Nadal, in the form of a wide range of perquisites and personal benefits. After MDCA conducted an in-depth internal investigation in response to inquiries from the Commission staff, Nadal resigned and agreed to return $10.582 million in cash bonus awards and to pay back $11.285 million worth of perquisites, personal expense reimbursements and other items of value that he improperly received from 2009 through 2014. 2. Second, MDCA violated the disclosure requirements concerning non-GAAP financial measures contained in Regulation G and Item 10(e) of Regulation S-K.2 Despite agreeing to comply with non-GAAP financial measure disclosure rules in December 2012 correspondence with the Commission’s Division of Corporation Finance, MDCA continued to violate those rules for six quarters by failing to afford equal or greater prominence to GAAP measures in earnings release presentations containing non-GAAP financial measures. Furthermore, for seven quarters between mid-2012 and early-2014, MDCA did not reconcile “organic revenue growth,” which as calculated by MDCA was a non-GAAP financial measure, to GAAP revenue. Respondent and Relevant Individual
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_mdcpartn_aaer3849_t3_0`
- Document: AAER order / release — dated 2017-01-18
- SEC URL: https://www.sec.gov/files/litigation/admin/2017/33-10283.pdf
- Where: page 2 of 9
- Find via Ctrl+F: search the source for: “1. This matter arises from two sets of federal…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. This matter arises from two sets of federal securities laws violations involving
> MDC Partners Inc., a publicly-traded marketing firm.  First, for several years, MDCA failed to
> disclose significant amounts of compensation paid to its then Chairman and Chief Executive
> Officer, Miles S. Nadal, in the form of a wide range of perquisites and personal benefits.  After
> MDCA conducted an in-depth internal investigation in response to inquiries from the Commission
> staff, Nadal resigned and agreed to return $10.582 million in cash bonus awards and to pay back
> $11.285 million worth of perquisites, personal expense reimbursements and other items of value
> that he improperly received from 2009 through 2014.
> 2. Second, MDCA violated the disclosure requirements concerning non-GAAP
> financial measures contained in Regulation G and Item 10(e) of Regulation S-K.2  Despite agreeing
> to comply with non-GAAP financial measure disclosure rules in December 2012 correspondence
> with the Commission’s Division of Corporation Finance, MDCA continued to violate those rules
> for six quarters by failing to afford equal or greater prominence to GAAP measures in earnings
> release presentations containing non-GAAP financial measures.  Furthermore, for seven quarters
> between mid-2012 and early-2014, MDCA did not reconcile “organic revenue growth,” which as
> calculated by MDCA was a non-GAAP financial measure, to GAAP revenue.
> Respondent and Relevant Individual

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: Executive perquisites were not disclosed and non-GAAP measures were presented without the required prominence of GAAP measures.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- No automated warnings flagged.

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_newellbr_aaer4469_t3'></a>Item 37 of 51 — NEWELL BRANDS INC.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_newellbr_aaer4469_t3`
- **Case / Issuer:** NEWELL BRANDS INC. (CIK `0000814453`)
- **SEC Release:** AAER-4469 (2023-09-29) — https://www.sec.gov/files/litigation/admin/2023/33-11251.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This matter involves Newell’s misleading statements regarding non-GAAP financial measures that it called “core sales growth” and “core sales,” which Newell described in its earnings releases as giving investors “a more complete understanding of underlying sales trends.” Newell explained that the core sales measure would allow investors to understand “sales on a consistent basis” by removing from its “net sales” measure the effects of acquisitions, divestitures, and foreign currency fluctuations. Newell disclosed its year-over-year core sales growth rate as part of the headline of its quarterly earnings releases. Newell also provided investors guidance about its expected core sales growth rate, and analysts followed Newell’s publicly announced core sales growth. 2. From Q3 2016 through Q2 2017 (the “Relevant Period”), Newell announced core sales growth rates that were misleading because Newell did not also disclose that its publicly disclosed core sales growth rate was higher as the result of actions taken by Newell that were unrelated to its actual underlying sales trends. Internal communications during this period recognized that Newell’s sales were disappointing and had fallen short of management’s goals. In response, Newell’s then-CEO, Polk, approved plans to pull forward sales from future quarters, asked employees to examine accruals established for customer promotions in order to determine if they could be reduced, and agreed with decisions to reclassify consideration payable to customers that resulted in the value of that consideration not being deducted as required by generally accepted accounting principles (GAAP). These actions, which Newell did not disclose, increased Newell’s publicly disclosed core sales growth rates during the Relevant Period, and, as a result, Newell’s and Polk’s descriptions of Newell’s growth to investors as “strong” and “solid” were misleading. RESPONDENTS
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_newellbr_aaer4469_t3_0`
- Document: AAER order / release — dated 2023-09-29
- SEC URL: https://www.sec.gov/files/litigation/admin/2023/33-11251.pdf
- Where: page 2 of 13
- Find via Ctrl+F: search the source for: “1. This matter involves Newell’s misleading statements regarding non-GAAP…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. This matter involves Newell’s misleading statements regarding non-GAAP
> financial measures that it called “core sales growth” and “core sales,” which Newell described in
> its earnings releases as giving investors “a more complete understanding of underlying sales
> trends.”  Newell explained that the core sales measure would allow investors to understand “sales
> on a consistent basis” by removing from its “net sales” measure the effects of acquisitions,
> divestitures, and foreign currency fluctuations.  Newell disclosed its year-over-year core sales
> growth rate as part of the headline of its quarterly earnings releases.  Newell also provided
> investors guidance about its expected core sales growth rate, and analysts followed Newell’s
> publicly announced core sales growth.
> 2. From Q3 2016 through Q2 2017 (the “Relevant Period”), Newell announced core
> sales growth rates that were misleading because Newell did not also disclose that its publicly
> disclosed core sales growth rate was higher as the result of actions taken by Newell that were
> unrelated to its actual underlying sales trends.  Internal communications during this period
> recognized that Newell’s sales were disappointing and had fallen short of management’s goals.  In
> response, Newell’s then-CEO, Polk, approved plans to pull forward sales from future quarters,
> asked employees to examine accruals established for customer promotions in order to determine if
> they could be reduced, and agreed with decisions to reclassify consideration payable to customers
> that resulted in the value of that consideration not being deducted as required by generally accepted
> accounting principles (GAAP).  These actions, which Newell did not disclose, increased Newell’s
> publicly disclosed core sales growth rates during the Relevant Period, and, as a result, Newell’s
> and Polk’s descriptions of Newell’s growth to investors as “strong” and “solid” were misleading.
> RESPONDENTS

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: The non-GAAP core sales growth measure was increased in ways that did not reflect actual sales trends.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: REVENUE_TIMING | task_fit suggestion: core | Drafter noted alternatives: REVENUE_TIMING

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['pull forward']; NARRATIVE_DISTORTION: ['misleading statements', 'non-gaap']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_ppgindus_aaer4094_t3'></a>Item 38 of 51 — PPG INDUSTRIES INC: Task 3 (fraud pattern)

- **Example ID:** `ex_case_ppgindus_aaer4094_t3`
- **Case / Issuer:** PPG INDUSTRIES INC (CIK `0000079879`)
- **SEC Release:** AAER-4094 (2019-09-26) — https://www.sec.gov/files/litigation/admin/2019/33-10701.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. PPG manufactures paint and other specialty industrial, automotive and architectural coating materials. From December 2016 through April 2018 (the “relevant period”), PPG maintained materially inaccurate books and records and insufficient internal accounting controls. The misstatements resulted from the conduct of a PPG senior accounting officer (“Officer A”) and employees within PPG’s finance division who manipulated accounting entries. The misstatements were designed to enable PPG to meet, or come closer to meeting, analysts’ consensus earnings estimates. 2. Officer A made improper accounting determinations and directed subordinate personnel to delay recording or not to record certain expense accruals, and to misclassify certain income as from continuing operations, in contravention of generally accepted accounting principles (“GAAP”). As a result, PPG’s income from continuing operations in its published financial results was inflated for the years ended December 31, 2016 and December 31, 2017, and for certain quarters within that period. PPG included its misleading financial results in press releases and its filings with the Commission. Because of similar accounting misconduct, PPG’s books and records contained intentional inaccuracies during the closing period for the first quarter of 2018; these inaccuracies were later corrected in PPG’s Form 10-Q for that quarter. 3. PPG restated its financial statements for the relevant period on June 28, 2018 (the “Restatement”). The Restatement disclosed 14 instances of accounting misconduct during the relevant period, reduced PPG’s previously reported GAAP pretax income from continuing operations by a cumulative $6 million for 2016 and 2017, and identified a material weakness in PPG’s internal control over financial reporting. 4. Based on the foregoing and the conduct described below, PPG violated Section 17(a) of the Securities Act and Sections 10(b), 13(a), 13(b)(2)(A) and 13(b)(2)(B) of the Exchange Act and Rules 10b-5, 12b-20, 13a-1, 13a-11, and 13a-13 thereunder.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_ppgindus_aaer4094_t3_0`
- Document: AAER order / release — dated 2019-09-26
- SEC URL: https://www.sec.gov/files/litigation/admin/2019/33-10701.pdf
- Where: page 2 of 9
- Find via Ctrl+F: search the source for: “1. PPG manufactures paint and other specialty industrial, automotive…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. PPG manufactures paint and other specialty industrial, automotive and architectural
> coating materials.  From December 2016 through April 2018 (the “relevant period”), PPG
> maintained materially inaccurate books and records and insufficient internal accounting controls.
> The misstatements resulted from the conduct of a PPG senior accounting officer (“Officer A”) and
> employees within PPG’s finance division who manipulated accounting entries.  The misstatements
> were designed to enable PPG to meet, or come closer to meeting, analysts’ consensus earnings
> estimates.
> 
>  2. Officer A made improper accounting determinations and directed subordinate
> personnel to delay recording or not to record certain expense accruals, and to misclassify certain
> income as from continuing operations, in contravention of generally accepted accounting
> principles (“GAAP”).  As a result, PPG’s income from continuing operations in its published
> financial results was inflated for the years ended December 31, 2016 and December 31, 2017, and
> for certain quarters within that period.  PPG included its misleading financial results in press
> releases and its filings with the Commission.  Because of similar accounting misconduct, PPG’s
> books and records contained intentional inaccuracies during the closing period for the first quarter
> of 2018; these inaccuracies were later corrected in PPG’s Form 10-Q for that quarter.
> 
>  3. PPG restated its financial statements for the relevant period on June 28, 2018 (the
> “Restatement”).  The Restatement disclosed 14  instances of accounting misconduct during the
> relevant period, reduced PPG’s previously reported GAAP pretax income from continuing
> operations by a cumulative $6 million for 2016 and 2017, and identified a material weakness in
> PPG’s internal control over financial reporting.
> 
>  4. Based on the foregoing and the conduct described below, PPG violated Section
> 17(a) of the Securities Act and Sections 10(b), 13(a), 13(b)(2)(A) and 13(b)(2)(B) of the Exchange
> Act and Rules 10b-5, 12b-20, 13a-1, 13a-11, and 13a-13 thereunder.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `EXPENSE_DEFERRAL`
- **Proposed Explanation:** DRAFT: Expense accruals were delayed or not recorded, and some income misclassified, to meet consensus earnings estimates.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: EARNINGS_SMOOTHING | task_fit suggestion: core | Drafter noted alternatives: EARNINGS_SMOOTHING

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['estimat']; EARNINGS_SMOOTHING: ['consensus']; NARRATIVE_DISTORTION: ['press release']
- `warning` `proposed_category_without_cues`: no EXPENSE_DEFERRAL definition cue occurs in the input

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_revoluti_aaer4170_t3'></a>Item 39 of 51 — Revolution Lighting Technologies, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_revoluti_aaer4170_t3`
- **Case / Issuer:** Revolution Lighting Technologies, Inc. (CIK `n/a`)
- **SEC Release:** AAER-4170 (2020-09-24) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-24915
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
Litigation Release No. 24915 / September 24, 2020 Accounting and Auditing Release No. 4170 / September 24, 2020 Securities and Exchange Commission v. Revolution Lighting Technologies, Inc., et al., No. 3:20-cv-01440-CSH (D. Conn. filed September 24, 2020) MAIN CONTENT Text Goes here The Securities and Exchange Commission today charged Connecticut-based Revolution Lighting Technologies, Inc., for an accounting fraud that falsely inflated its reported revenues over a four-year period. Four Revolution Lighting executives-CEO Robert LaPenta, former CFO James DePalma, and two former CFOs of the firm's largest division, Allen Garner and Daniel O'Neal- were also charged for their roles in causing Revolution Lighting to misreport its revenue. All have agreed to settlements to resolve the claims against them. According to the SEC's complaint, from late 2014 to mid-2018, Revolution Lighting improperly recognized revenue for sales much earlier than permitted by accounting rules or the firm's own written revenue-recognition policies. The complaint alleges that as Revolution Lighting approached the end of each fiscal quarter, LaPenta and DePalma pressured Garner, O'Neal and sales personnel to improperly record anticipated future sales as current "bill and hold" sales to make up for revenue shortfalls. The company then allegedly recognized revenue from the uncompleted sales. On multiple occasions, Garner allegedly concealed this practice by providing backdated documents related to "bill and hold" sales to the company's auditor. As alleged, DePalma kept careful track of Revolution Lighting's reporting of bill and hold transactions through a "bill and hold schedule" that Garner, and later O'Neal, prepared. The complaint alleges that the defendants failed to disclose that "bill and hold" sales represented a significant portion of Revolution Lighting's revenue or that the company was materially deviating from its stated revenue-recognition policies.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_revoluti_aaer4170_t3_0`
- Document: AAER order / release — dated 2020-09-24
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-24915
- Where: page n/a
- Find via Ctrl+F: search the source for: “Litigation Release No. 24915 / September 24, 2020 Accounting…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> Litigation Release No. 24915 / September 24, 2020
> 
> Accounting and Auditing Release No. 4170 / September 24, 2020
> 
> Securities and Exchange Commission v. Revolution Lighting Technologies, Inc., et al., No. 3:20-cv-01440-CSH (D. Conn. filed September 24, 2020)
> 
> MAIN CONTENT
> Text Goes here
> 
> The Securities and Exchange Commission today charged Connecticut-based Revolution Lighting Technologies, Inc., for an accounting fraud that falsely inflated its reported revenues over a four-year period. Four Revolution Lighting executives-CEO Robert LaPenta, former CFO James DePalma, and two former CFOs of the firm's largest division, Allen Garner and Daniel O'Neal- were also charged for their roles in causing Revolution Lighting to misreport its revenue. All have agreed to settlements to resolve the claims against them.
> 
> According to the SEC's complaint, from late 2014 to mid-2018, Revolution Lighting improperly recognized revenue for sales much earlier than permitted by accounting rules or the firm's own written revenue-recognition policies. The complaint alleges that as Revolution Lighting approached the end of each fiscal quarter, LaPenta and DePalma pressured Garner, O'Neal and sales personnel to improperly record anticipated future sales as current "bill and hold" sales to make up for revenue shortfalls. The company then allegedly recognized revenue from the uncompleted sales. On multiple occasions, Garner allegedly concealed this practice by providing backdated documents related to "bill and hold" sales to the company's auditor. As alleged, DePalma kept careful track of Revolution Lighting's reporting of bill and hold transactions through a "bill and hold schedule" that Garner, and later O'Neal, prepared. The complaint alleges that the defendants failed to disclose that "bill and hold" sales represented a significant portion of Revolution Lighting's revenue or that the company was materially deviating from its stated revenue-recognition policies.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Reported revenues were falsely inflated over a four-year period.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['bill and hold', 'recognized revenue']; NARRATIVE_DISTORTION: ['failed to disclose']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_roadrunn_aaer4375_t3'></a>Item 40 of 51 — Roadrunner Transportation Systems, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_roadrunn_aaer4375_t3`
- **Case / Issuer:** Roadrunner Transportation Systems, Inc. (CIK `0001440024`)
- **SEC Release:** AAER-4375 (2023-02-14) — https://www.sec.gov/files/litigation/admin/2023/33-11156.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. From at least July 2013 through January 2017, Roadrunner engaged in a multi-year accounting fraud scheme by manipulating its financial reports to hit prior earnings guidance and analyst projections. Among other things, Roadrunner hid incurred expenses by improperly deferring them and spreading them over multiple quarters to minimize their impact on Roadrunner’s net earnings, avoided writing down assets that were worthless and receivables that were uncollectable, and manipulated earnout liabilities related to Roadrunner’s acquisitions which, in practical effect, created an income “cushion” that could be accessed in future quarters to offset expenses. Roadrunner also concealed its fraud from Roadrunner’s independent auditor. As a result of this conduct, Roadrunner materially misstated its financial results in its earnings releases, earnings calls, and quarterly and annual reports from at least the second quarter of 2013 through the third quarter of 2016.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_roadrunn_aaer4375_t3_0`
- Document: AAER order / release — dated 2023-02-14
- SEC URL: https://www.sec.gov/files/litigation/admin/2023/33-11156.pdf
- Where: page 2 of 9
- Find via Ctrl+F: search the source for: “1. From at least July 2013 through January 2017,…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> 1. From at least July 2013 through January 2017, Roadrunner engaged in a multi-year
> accounting fraud scheme by manipulating its financial reports to hit prior earnings guidance and
> analyst projections. Among other things, Roadrunner hid incurred expenses by improperly
> deferring them and spreading them over multiple quarters to minimize their impact on
> Roadrunner’s net earnings, avoided writing down assets that were worthless and receivables that
> were uncollectable, and manipulated earnout liabilities related to Roadrunner’s acquisitions which,
> in practical effect, created an income “cushion” that could be accessed in future quarters to offset
> expenses. Roadrunner also concealed its fraud from Roadrunner’s independent auditor. As a result
> of this conduct, Roadrunner materially misstated its financial results in its earnings releases,
> earnings calls, and quarterly and annual reports from at least the second quarter of 2013 through
> the third quarter of 2016.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `EXPENSE_DEFERRAL`
- **Proposed Explanation:** DRAFT: Incurred expenses were deferred and spread across quarters, worthless assets were not written down and earnout liabilities were manipulated to hit earnings guidance.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: EARNINGS_SMOOTHING, ACCOUNTING_ESTIMATE | task_fit suggestion: core | Drafter noted alternatives: EARNINGS_SMOOTHING, ACCOUNTING_ESTIMATE

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- No automated warnings flagged.

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_rol_aaer4294_t3'></a>Item 41 of 51 — Rollins, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_rol_aaer4294_t3`
- **Case / Issuer:** Rollins, Inc. (CIK `0000084839`)
- **SEC Release:** AAER-4294 (2022-04-18) — https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- **Release Status:** Findings made pursuant to the respondents' Offers of Settlement, accepted by the Commission; respondents consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
This matter involves improper earnings management practices by Rollins, Inc. (“Rollins”). During the quarterly close process in two quarters—the first quarter of 2016 and the second quarter of 2017—Rollins’ then-Chief Financial Officer, Paul Edward Northen, directed reductions to certain corporate-level accounting reserves for the purpose of enabling the company to publicly report earnings per share (“EPS”) in line with research analysts’ consensus estimates. At the time that Northen directed reductions to the reserve accounts, he was aware that the company’s preliminary earnings results were close to, but short of, consensus EPS estimates. Northen directed the reduction in the accounting reserve accounts, which had the effect of increasing the company’s net income, toward the very end of the quarterly close process, without conducting an analysis of the appropriate accounting criteria under generally accepted accounting principles (“GAAP”) and without adequately memorializing the basis for his decision to reduce the accounting reserves at issue. Had these reserves not been reduced, Rollins would have missed consensus EPS estimates in the two quarters by one penny.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_rol_aaer4294_rol_a1`
- Document: AAER order — dated 2022-04-18
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- Where: page 2 of 11; order paragraph ≈1 (approximate; check the page)
- Find via Ctrl+F: search the source for: “This matter involves improper earnings management practices by Rollins,…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER summary para 1

> This matter involves improper earnings management practices by Rollins, Inc. (“Rollins”). During the quarterly close process in two quarters—the first quarter of 2016 and the second quarter of 2017—Rollins’ then-Chief Financial Officer, Paul Edward Northen, directed reductions to certain corporate-level accounting reserves for the purpose of enabling the company to publicly report earnings per share (“EPS”) in line with research analysts’ consensus estimates. At the time that Northen directed reductions to the reserve accounts, he was aware that the company’s preliminary earnings results were close to, but short of, consensus EPS estimates. Northen directed the reduction in the accounting reserve accounts, which had the effect of increasing the company’s net income, toward the very end of the quarterly close process, without conducting an analysis of the appropriate accounting criteria under generally accepted accounting principles (“GAAP”) and without adequately memorializing the basis for his decision to reduce the accounting reserves at issue. Had these reserves not been reduced, Rollins would have missed consensus EPS estimates in the two quarters by one penny.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_rol_aaer4294_rol_cookie`
- Document: AAER order — dated 2022-04-18
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- Where: page 4 of 11; order paragraph ≈13 (approximate; check the page)
- Find via Ctrl+F: search the source for: ““Cookie jar” reserve accounting is a practice by which…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: Order footnote 3 defines cookie-jar reserve accounting (relevant to the EARNINGS_SMOOTHING vs ACCOUNTING_ESTIMATE overlap)

> “Cookie jar” reserve accounting is a practice by which companies manipulate earnings by overaccuring reserve accounts in good quarters, and reducing the accruals in lean quarters to meet earnings targets. See United States v. Rand, 835 F.3d 451, 456 (4th Cir. 2016) (“It is not appropriate to increase or decrease funds in reserve accounts to understate or inflate its actual earnings.”)

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_rol_aaer4294_rol_a16`
- Document: AAER order — dated 2022-04-18
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- Where: page 5 of 11; order paragraph ≈16 (approximate; check the page)
- Find via Ctrl+F: search the source for: “Later that same day, on April 8, 2016, Northen…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER para 16: the reserve reduction

> Later that same day, on April 8, 2016, Northen directed a $1.3 million reduction of the termite reserve account.

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `EARNINGS_SMOOTHING`
- **Proposed Explanation:** DRAFT: The CFO directed reductions to corporate-level reserves at quarter-end so reported EPS would meet analyst consensus (a 'cookie-jar' reserve practice), matching the EARNINGS_SMOOTHING definition's mention of cookie-jar reserves and meeting performance targets.
- **Known Ambiguities / Drafter Notes:** Strong overlap with ACCOUNTING_ESTIMATE, whose definition lists 'improper reserve releases' and 'allowance manipulation'. Both definitions describe this conduct; the choice turns on whether the dominant mechanism is the reserve estimate or the target-driven earnings management. Reviewer judgement required. | The order describes reserve reductions in two separate quarters to hit EPS targets; it does not describe income being shifted between periods as in classic smoothing. | Drafter noted alternatives: ACCOUNTING_ESTIMATE

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['estimat', 'reserve', 'reserves']; EARNINGS_SMOOTHING: ['consensus', 'earnings management', 'eps']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_santande_aaer4002_t3'></a>Item 42 of 51 — Santander Consumer USA Holdings Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_santande_aaer4002_t3`
- **Case / Issuer:** Santander Consumer USA Holdings Inc. (CIK `n/a`)
- **SEC Release:** AAER-4002 (2018-12-17) — https://www.sec.gov/files/litigation/admin/2018/34-84829.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. SCUSA is a public consumer finance company that purchases and securitizes subprime automobile loans in the form of retail installment contracts (RICs). More than 75% of the RICs that SCUSA purchases are considered subprime, which means that they may carry higher credit risk and at times are more likely to default than loans issued to borrowers with higher credit scores. By volume, SCUSA issues more subprime securitizations than any other issuer. 2. For at least eight reporting periods, SCUSA failed to calculate and report its incurred credit loss allowance in conformity with Generally Accepted Accounting Principles (“GAAP”). Credit loss allowance reflects whether SCUSA has sufficiently reserved for credit losses on higher risk loans, including subprime loans. SCUSA’s method of assessing impairment for a large category of these loans that had previously been restructured, and its lack of segregation of those loans for evaluation, was not in conformity with GAAP. In addition, SCUSA used an incorrect discount rate and made errors in calculating the accretion of that discount, which also impacted its reporting of the impairment of these assets. 3. SCUSA made these errors for years—beginning before its initial public offering in January 2014 and continuing through most of 2016. As a result of these and other errors, SCUSA restated its financial statements twice during this period. The errors largely resulted from SCUSA’s flawed internal accounting controls, which took years for it to remediate. As a result of this conduct, SCUSA violated the reporting, books and records, and internal accounting controls provisions of the federal securities laws.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_santande_aaer4002_t3_0`
- Document: AAER order / release — dated 2018-12-17
- SEC URL: https://www.sec.gov/files/litigation/admin/2018/34-84829.pdf
- Where: page 2 of 6
- Find via Ctrl+F: search the source for: “1. SCUSA is a public consumer finance company that…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. SCUSA is a public consumer finance company that purchases and securitizes
> subprime automobile loans in the form of retail installment contracts (RICs).  More than 75% of
> the RICs that SCUSA purchases are considered subprime, which means that they may carry higher
> credit risk and at times are more likely to default than loans issued to borrowers with higher credit
> scores.  By volume, SCUSA issues more subprime securitizations than any other issuer.
> 
> 2. For at least eight reporting periods, SCUSA failed to calculate and report its
> incurred credit loss allowance in conformity with Generally Accepted Accounting Principles
> (“GAAP”).  Credit loss allowance reflects whether SCUSA has sufficiently reserved for credit
> losses on higher risk loans, including subprime loans.  SCUSA’s method of assessing impairment
> for a large category of these loans that had previously been restructured, and its lack of segregation
> of those loans for evaluation, was not in conformity with GAAP.  In addition, SCUSA used an
> incorrect discount rate and made errors in calculating the accretion of that discount, which also
> impacted its reporting of the impairment of these assets.
> 
> 3. SCUSA made these errors for years—beginning before its initial public offering in
> January 2014 and continuing through most of 2016.  As a result of these and other errors, SCUSA
> restated its financial statements twice during this period.  The errors largely resulted from
> SCUSA’s flawed internal accounting controls, which took years for it to remediate.  As a result of
> this conduct, SCUSA violated the reporting, books and records, and internal accounting controls
> provisions of the federal securities laws.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: The incurred credit loss allowance on subprime auto loans was not calculated in conformity with GAAP for eight reporting periods.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `info` `definition_keyword_trap`: 'impairment' present: appears in BOTH ACCOUNTING_ESTIMATE ('impairment judgments') and EXPENSE_DEFERRAL ('delayed impairment recognition'); guideline T3-R3

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_sncr_aaer4302_t3'></a>Item 43 of 51 — Synchronoss Technologies, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_sncr_aaer4302_t3`
- **Case / Issuer:** Synchronoss Technologies, Inc. (CIK `0001131554`)
- **SEC Release:** AAER-4302 (2022-06-07) — https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- **Release Status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
In July 2018, SNCR announced a restatement of its audited financial statements for the fiscal years ended December 31, 2016 and 2015 and restated selected financial data for the fiscal years ended 2014 and 2013 totaling approximately $190 million in cumulative revenues. As part of this announcement, SNCR restated revenues related to certain transactions for which SNCR had recognized revenue improperly and in a manner inconsistent with generally accepted accounting principles (“GAAP”). The restatement primarily related to three categories of transactions, for which SNCR improperly recognized revenue: (1) transactions for which there was not persuasive evidence of an arrangement; (2) acquisitions/divestitures in which SNCR recognized revenue on license agreement(s) instead of combining those purported amounts with the purchase or sales prices; and (3) license/hosting transactions, in which SNCR converted prior multi-term software- as-a-service (“SaaS”) agreements into perpetual license agreements, and improperly recognized the revenue upfront, instead of recognizing it ratably over the term of the arrangements. [...] Certain instances of SNCR’s improper accounting were the result of misconduct by certain of SNCR’s senior executives and other employees.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_sncr_aaer4302_sncr_aaer_sum2`
- Document: AAER order — dated 2022-06-07
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- Where: page 2 of 13; order paragraph ≈2 (approximate; check the page)
- Find via Ctrl+F: search the source for: “In July 2018, SNCR announced a restatement of its…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER summary para 2 (restatement and improper revenue categories)

> In July 2018, SNCR announced a restatement of its audited financial statements for the fiscal years ended December 31, 2016 and 2015 and restated selected financial data for the fiscal years ended 2014 and 2013 totaling approximately $190 million in cumulative revenues. As part of this announcement, SNCR restated revenues related to certain transactions for which SNCR had recognized revenue improperly and in a manner inconsistent with generally accepted accounting principles (“GAAP”). The restatement primarily related to three categories of transactions, for which SNCR improperly recognized revenue: (1) transactions for which there was not persuasive evidence of an arrangement; (2) acquisitions/divestitures in which SNCR recognized revenue on license agreement(s) instead of combining those purported amounts with the purchase or sales prices; and (3) license/hosting transactions, in which SNCR converted prior multi-term software- as-a-service (“SaaS”) agreements into perpetual license agreements, and improperly recognized the revenue upfront, instead of recognizing it ratably over the term of the arrangements.

**[model-visible source]** `Evidence ID: ev_case_sncr_aaer4302_sncr_aaer_sum3`
- Document: AAER order — dated 2022-06-07
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- Where: page 2 of 13; order paragraph ≈3 (approximate; check the page)
- Find via Ctrl+F: search the source for: “Certain instances of SNCR’s improper accounting were the result…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER summary para 3 (misconduct by senior executives)

> Certain instances of SNCR’s improper accounting were the result of misconduct by certain of SNCR’s senior executives and other employees.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[gold-supporting evidence (hidden from model; role: label_support)]** `Evidence ID: ev_case_sncr_aaer4302_sncr_aaer_viol`
- Document: AAER order — dated 2022-06-07
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- Where: page 10 of 13; order paragraph ≈45 (approximate; check the page)
- Find via Ctrl+F: search the source for: “As a result of conduct related to certain of…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)
- Drafter note: AAER violations paragraph (antifraud finding tied to certain transactions)

> As a result of conduct related to certain of the transactions described above, SNCR violated Section 10(b) of the Exchange Act and Rules 10b-5(a) and 10b-5(c) thereunder, which prohibit fraudulent conduct in connection with the purchase or sale of securities.

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Improper revenue recognition (no persuasive evidence of an arrangement; licence revenue split from acquisitions; SaaS agreements converted to perpetual licences with upfront instead of ratable recognition) matches the REVENUE_TIMING definition (improper timing/recognition of revenue).
- **Known Ambiguities / Drafter Notes:** Misconduct by executives and 'misstated financial statements' also fits NARRATIVE_DISTORTION weakly. | Drafter noted alternatives: NARRATIVE_DISTORTION

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- No automated warnings flagged.

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_surgalig_aaer4318_t3'></a>Item 44 of 51 — Surgalign Holdings, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_surgalig_aaer4318_t3`
- **Case / Issuer:** Surgalign Holdings, Inc. (CIK `n/a`)
- **SEC Release:** AAER-4318 (2022-08-03) — https://www.sec.gov/files/litigation/admin/2022/33-11088.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. From 2015 through 2019, RTI shipped orders weeks or months before its customers had originally requested delivery, thereby pulling sales forward from future quarters, to address projected quarterly revenue shortfalls. In some instances, RTI did so after requesting and obtaining customer permission; in other instances, RTI shipped orders early without customer approval and then prematurely recognized revenue for the sales. In multiple quarters, RTI would not have met its revenue guidance without these undisclosed pull-forwards. RTI and its former senior management, including its CFO until September 2017, Robert Jordheim, did not disclose to investors that RTI’s apparent success at achieving its revenue guidance resulted from its reliance on pull-forwards, and they did not disclose the known uncertainty that this practice created for RTI’s future revenue streams. In 2020, RTI issued a restatement to correct, among other things, its [...] 2. Surgalign Holdings, Inc. (formerly known as RTI Surgical Holdings, Inc., and RTI Surgical, Inc. (“RTI”)) is a Delaware corporation with its principal place of business in Deerfield, Illinois, and currently has a class of securities registered pursuant to Section 12(b) of the Exchange Act. Surgalign’s common stock trades on the Nasdaq exchange under the symbol “SRGA.” Surgalign files periodic reports, including annual reports on Form 10-K and quarterly reports on Form 10-Q, with the Commission pursuant to Section 13(a) of the Exchange Act and related rules thereunder. During the relevant period, RTI had a class of securities registered pursuant to Section 12(b) of the Exchange Act, and its stock traded on the Nasdaq exchange under the symbol “RTIX.” 3. Jordheim
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_surgalig_aaer4318_t3_0`
- Document: AAER order / release — dated 2022-08-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11088.pdf
- Where: page 2 of 15
- Find via Ctrl+F: search the source for: “1. From 2015 through 2019, RTI shipped orders weeks…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> 1. From 2015 through 2019, RTI shipped orders weeks or months before its customers
> had originally requested delivery, thereby pulling sales forward from future quarters, to address
> projected quarterly revenue shortfalls.   In some instances, RTI did so after requesting and
> obtaining customer permission; in other instances, RTI shipped orders early without customer
> approval and then prematurely recognized revenue for the sales.  In multiple quarters, RTI would
> not have met its revenue guidance without these undisclosed pull-forwards.  RTI and its former
> senior management, including its CFO until September 2017, Robert Jordheim, did not disclose to
> investors that RTI’s apparent success at achieving its revenue guidance resulted from its reliance
> on pull-forwards, and they did not disclose the known uncertainty that this practice created for
> RTI’s future revenue streams.  In 2020, RTI issued a restatement to correct, among other things, its

**[model-visible source]** `Evidence ID: ev_case_surgalig_aaer4318_t3_1`
- Document: AAER order / release — dated 2022-08-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11088.pdf
- Where: page 3 of 15; order paragraph ≈1 (approximate; check the page)
- Find via Ctrl+F: search the source for: “2. Surgalign Holdings, Inc. (formerly known as RTI Surgical…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> 2. Surgalign Holdings, Inc. (formerly known as RTI Surgical Holdings, Inc., and
> RTI Surgical, Inc. (“RTI”)) is a Delaware corporation with its principal place of business in
> Deerfield, Illinois, and currently has a class of securities registered pursuant to Section 12(b) of the
> Exchange Act.  Surgalign’s common stock trades on the Nasdaq exchange under the symbol
> “SRGA.”  Surgalign files periodic reports, including annual reports on Form 10-K and quarterly
> reports on Form 10-Q, with the Commission pursuant to Section 13(a) of the Exchange Act and
> related rules thereunder.  During the relevant period, RTI had a class of securities registered
> pursuant to Section 12(b) of the Exchange Act, and its stock traded on the Nasdaq exchange under
> the symbol “RTIX.”
> 3. Jordheim

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Orders were shipped weeks or months early, sometimes without customer approval, and revenue was recognized prematurely; the pull-forwards were not disclosed.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: NARRATIVE_DISTORTION | task_fit suggestion: core | Drafter noted alternatives: NARRATIVE_DISTORTION

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- No automated warnings flagged.

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_swisherh_aaer3775_t3'></a>Item 45 of 51 — Swisher Hygiene Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_swisherh_aaer3775_t3`
- **Case / Issuer:** Swisher Hygiene Inc. (CIK `n/a`)
- **SEC Release:** AAER-3775 (2016-05-24) — https://www.sec.gov/files/litigation/admin/2016/33-10081.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. Swisher reported materially misstated financial results to the investing public and in filings with the Commission during the first three quarters of 2011. The filings with the Commission included Registration Statements, Forms 8-K and quarterly reports on Forms 10-Q. 2. The improper accounting involved, among other things, the accounting for business combinations in a manner that was not in conformity with Generally Accepted Accounting Principles (“GAAP”), as well as the improper use of reserve accounts to reduce losses. 3. In addition, beginning in the second quarter of 2011 and continuing through the remainder of that year, Swisher engaged in a scheme to manage reported financial results to predetermined Adjusted EBITDA targets.2 The scheme, orchestrated by one or more senior officers of Swisher, occurred during the financial statement closing process for each of the relevant periods and involved the manipulation and recording of accounting entries that were not in conformity with GAAP in order to achieve a predetermined target. Once the desired target was achieved, the financial statement closing process would cease with no further analysis of other significant accounts. Accounting entries that were utilized in furtherance of the scheme included those related to earnout accruals, compensation for employees of acquired entities, unfavorable contracts, insurance reserves and the allowance for doubtful accounts receivable. 4. As a result of the improper accounting, on February 19, 20 and 21, 2013, respectively, Swisher filed amended and restated quarterly reports on Forms 10-Q/A for the quarterly periods ended March 31, 2011, June 30, 2011 and September 30, 2011. [...] 5. Swisher also acknowledged in its Form 10-K for the fiscal year ended December 31, 2011, filed on February 26, 2013, and in its amended Forms 10-Q for 2011 that as of those reporting periods, Swisher’s internal control over financial reporting and disclosure controls and procedures were not effective as a result of material weaknesses in the company’s internal control over financial reporting. RESPONDENT
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_swisherh_aaer3775_t3_0`
- Document: AAER order / release — dated 2016-05-24
- SEC URL: https://www.sec.gov/files/litigation/admin/2016/33-10081.pdf
- Where: page 2 of 13
- Find via Ctrl+F: search the source for: “1. Swisher reported materially misstated financial results to the…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. Swisher reported materially misstated financial results to the investing public and
> in filings with the Commission during the first three quarters of 2011.  The filings with the
> Commission included Registration Statements, Forms 8-K and quarterly reports on Forms 10-Q.
> 
> 2. The improper accounting involved, among other things, the accounting for
> business combinations in a manner that was not in conformity with Generally Accepted
> Accounting Principles (“GAAP”), as well as the improper use of reserve accounts to reduce
> losses.
> 
> 3.  In addition, beginning in the second quarter of 2011 and continuing through the
> remainder of that year, Swisher engaged in a scheme to manage reported financial results to
> predetermined Adjusted EBITDA targets.2  The scheme, orchestrated by one or more senior
> officers of Swisher, occurred during the financial statement closing process for each of the
> relevant periods and involved the manipulation and recording of accounting entries that were not
> in conformity with GAAP in order to achieve a predetermined target.  Once the desired target
> was achieved, the financial statement closing process would cease with no further analysis of
> other significant accounts.  Accounting entries that were utilized in furtherance of the scheme
> included those related to earnout accruals, compensation for employees of acquired entities,
> unfavorable contracts, insurance reserves and the allowance for doubtful accounts receivable.
> 
> 4. As a result of the improper accounting, on February 19, 20 and 21, 2013,
> respectively, Swisher filed amended and restated quarterly reports on Forms 10-Q/A for the
> quarterly periods ended March 31, 2011, June 30, 2011 and September 30, 2011.

**[model-visible source]** `Evidence ID: ev_case_swisherh_aaer3775_t3_1`
- Document: AAER order / release — dated 2016-05-24
- SEC URL: https://www.sec.gov/files/litigation/admin/2016/33-10081.pdf
- Where: page 3 of 13; order paragraph ≈4 (approximate; check the page)
- Find via Ctrl+F: search the source for: “5. Swisher also acknowledged in its Form 10-K for…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 5. Swisher also acknowledged in its Form 10-K for the fiscal year ended December
> 31, 2011, filed on February 26, 2013, and in its amended Forms 10-Q for 2011 that as of those
> reporting periods, Swisher’s internal control over financial reporting and disclosure controls and
> procedures were not effective as a result of material weaknesses in the company’s internal
> control over financial reporting.
> 
> RESPONDENT

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `EARNINGS_SMOOTHING`
- **Proposed Explanation:** DRAFT: Accounting entries and reserves were manipulated during the close to manage results to predetermined Adjusted EBITDA targets.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: ACCOUNTING_ESTIMATE | task_fit suggestion: core | Drafter noted alternatives: ACCOUNTING_ESTIMATE

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `proposed_category_without_cues`: no EARNINGS_SMOOTHING definition cue occurs in the input

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_taronist_aaer4328_t3'></a>Item 46 of 51 — Taronis Technologies, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_taronist_aaer4328_t3`
- **Case / Issuer:** Taronis Technologies, Inc. (CIK `n/a`)
- **SEC Release:** AAER-4328 (2022-08-25) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-25484
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
Litigation Release No. 25484 / August 25, 2022 Accounting and Auditing Enforcement No. 4328 / August 25, 2022 Securities and Exchange Commission v. Taronis Technologies, Inc., et al., No. 8:22-cv-01939 (M.D. Fla. filed August 24, 2022) MAIN CONTENT Text Goes here The Securities and Exchange Commission today announced fraud charges against Taronis Technologies, Inc. (now known as BBHC, Inc., "Taronis Tech") and its former subsidiary, Taronis Fuels, Inc. ("Taronis Fuels"), Arizona-based distributors of industrial gas and water products, and their former chief executive and chief financial officers. According to the SEC's complaint, Taronis Tech (from at least January 2019 to March 2020) and Taronis Fuels (from at least February 2020 to November 2020), and their former CEO, Scott Mahoney, issued materially false and misleading press releases touting agreements and relationships with customers that did not exist or were exaggerated. In addition, Mahoney and Taronis Fuels' former CFO, Tyler Wilson, created fake and backdated orders, which resulted in Taronis Fuels improperly recognizing revenue for fake unit sales in the second and third quarters of 2020. From July to November 2020, Taronis Fuels raised approximately $30 million from investors in private placements, while making representations and warranties that its financial statements in SEC filings were prepared in accordance with Generally Accepted Accounting Principles (GAAP). In an April 2021 filing, Taronis Fuels disclosed that its previously issued financial statements for the year ended December 31, 2019 and for each of the interim quarterly periods in fiscal 2020 should not be relied upon, for reasons including errors in revenue recognized from sales and under-reporting of cost of goods sold.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_taronist_aaer4328_t3_0`
- Document: AAER order / release — dated 2022-08-25
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-25484
- Where: page n/a
- Find via Ctrl+F: search the source for: “Litigation Release No. 25484 / August 25, 2022 Accounting…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> Litigation Release No. 25484 / August 25, 2022
> 
> Accounting and Auditing Enforcement No. 4328 / August 25, 2022
> 
> Securities and Exchange Commission v. Taronis Technologies, Inc., et al., No. 8:22-cv-01939 (M.D. Fla. filed August 24, 2022)
> 
> MAIN CONTENT
> Text Goes here
> 
> The Securities and Exchange Commission today announced fraud charges against Taronis Technologies, Inc. (now known as BBHC, Inc., "Taronis Tech") and its former subsidiary, Taronis Fuels, Inc. ("Taronis Fuels"), Arizona-based distributors of industrial gas and water products, and their former chief executive and chief financial officers.
> 
> According to the SEC's complaint, Taronis Tech (from at least January 2019 to March 2020) and Taronis Fuels (from at least February 2020 to November 2020), and their former CEO, Scott Mahoney, issued materially false and misleading press releases touting agreements and relationships with customers that did not exist or were exaggerated. In addition, Mahoney and Taronis Fuels' former CFO, Tyler Wilson, created fake and backdated orders, which resulted in Taronis Fuels improperly recognizing revenue for fake unit sales in the second and third quarters of 2020. From July to November 2020, Taronis Fuels raised approximately $30 million from investors in private placements, while making representations and warranties that its financial statements in SEC filings were prepared in accordance with Generally Accepted Accounting Principles (GAAP). In an April 2021 filing, Taronis Fuels disclosed that its previously issued financial statements for the year ended December 31, 2019 and for each of the interim quarterly periods in fiscal 2020 should not be relied upon, for reasons including errors in revenue recognized from sales and under-reporting of cost of goods sold.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: Press releases materially misstated the companies' business and results.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['recognizing revenue', 'revenue recogni']; EXPENSE_DEFERRAL: ['cost of goods sold']; NARRATIVE_DISTORTION: ['press release']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_trinityc_aaer3706_t3'></a>Item 47 of 51 — Trinity Capital Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_trinityc_aaer3706_t3`
- **Case / Issuer:** Trinity Capital Inc. (CIK `0001786108`)
- **SEC Release:** AAER-3706 (2015-09-28) — https://www.sec.gov/files/litigation/admin/2015/33-9930.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
This proceeding results from Trinity Capital Corporation and its wholly-owned subsidiary, Los Alamos National Bank (collectively, “Trinity” or “the Bank”), failing to account properly for the Bank’s loan portfolio during 2010, 2011 and the first two quarters of 2012 (the “Relevant Periods”), and failing to account properly for its other real estate owned (“OREO”) in 2011. As the New Mexico economy declined during the financial crisis, the Bank experienced an increase in problem loans and a decrease in the collateral values supporting its loan portfolio and OREO. In response, certain former members of the Bank’s management caused the Bank to engage in false and misleading accounting and reporting that concealed the Bank’s loan delinquencies and declining collateral values and to hide the true nature of its loan portfolio. This conduct resulted in the Bank materially misstating its provision for loan losses and its allowance for loan and lease losses (“ALLL”) during the Relevant Periods, including in its quarterly and annual filings with the Commission during 2010, 2011, and the first two quarters of 2012, and understating its OREO losses in 2011. This conduct by certain former members of the Bank’s management was aided by the Bank’s deficient internal accounting controls over loan and OREO accounting, as well as the overriding of internal accounting controls by certain employees and former members of management. On December 12, 2014, Trinity filed its Form 10-K for the year ended December 31, 2013, which included the restatement of Trinity’s consolidated financial data for the year ended December 31, 2011 and the quarterly periods ended March 31, 2012 and June 30, 2012, and the restated, unaudited, selected consolidated financial data for the year ended December 31, 2010. According to its restatement, Trinity’s provision for loan losses was understated by $6.8 million (25%) in 2010, $22.3 million (73%) in 2011, and $4.5 million (68%) in the first quarter of 2012. Trinity overstated its provision for loan losses for the second quarter of 2012 by $2.3 million (31%).2 Additionally, in 2011, Trinity’s OREO losses were understated by $364,000 (10%).
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_trinityc_aaer3706_t3_0`
- Document: AAER order / release — dated 2015-09-28
- SEC URL: https://www.sec.gov/files/litigation/admin/2015/33-9930.pdf
- Where: page 2 of 12
- Find via Ctrl+F: search the source for: “This proceeding results from Trinity Capital Corporation and its…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> This proceeding results from Trinity Capital Corporation and its wholly-owned
> subsidiary, Los Alamos National Bank (collectively, “Trinity” or “the Bank”), failing to account
> properly for the Bank’s loan portfolio during 2010, 2011 and the first two quarters of 2012 (the
> “Relevant Periods”), and failing to account properly for its other real estate owned (“OREO”) in
> 2011.
>  As the New Mexico economy declined during the financial crisis, the Bank experienced
> an increase in problem loans and a decrease in the collateral values supporting its loan portfolio
> and OREO.  In response, certain former members of the Bank’s management caused the Bank to
> engage in false and misleading accounting and reporting that concealed the Bank’s loan
> delinquencies and declining collateral values and to hide the true nature of its loan portfolio.
> This conduct resulted in the Bank materially misstating its provision for loan losses and its
> allowance for loan and lease losses (“ALLL”) during the Relevant Periods, including in its
> quarterly and annual filings with the Commission during 2010, 2011, and the first two quarters
> of 2012, and understating its OREO losses in 2011.  This conduct by certain former members of
> the Bank’s management was aided by the Bank’s deficient internal accounting controls over loan
> and OREO accounting, as well as the overriding of internal accounting controls by certain
> employees and former members of management.
>  On December 12, 2014, Trinity filed its Form 10-K for the year ended December 31,
> 2013, which included the restatement of Trinity’s consolidated financial data for the year ended
> December 31, 2011 and the quarterly periods ended March 31, 2012 and June 30, 2012, and the
> restated, unaudited, selected consolidated financial data for the year ended December 31, 2010.
> According to its restatement, Trinity’s provision for loan losses was understated by $6.8 million
> (25%) in 2010, $22.3 million (73%) in 2011, and $4.5 million (68%) in the first quarter of 2012.
> Trinity overstated its provision for loan losses for the second quarter of 2012 by $2.3 million
> (31%).2  Additionally, in 2011, Trinity’s OREO losses were understated by $364,000 (10%).

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: Loan delinquencies and declining collateral values were concealed, misstating the provision and allowance for loan losses.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- No automated warnings flagged.

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_tupperwa_aaer4343_t3'></a>Item 48 of 51 — Tupperware Brands Corporation: Task 3 (fraud pattern)

- **Example ID:** `ex_case_tupperwa_aaer4343_t3`
- **Case / Issuer:** Tupperware Brands Corporation (CIK `n/a`)
- **SEC Release:** AAER-4343 (2022-09-29) — https://www.sec.gov/files/litigation/admin/2022/34-95943.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. These proceedings arise out of failures by Respondent to devise and maintain a sufficient system of internal accounting controls and to maintain accurate books and records from at least 2016 through 2020 (the “Relevant Period”). 2. Specifically, Tupperware’s failures relate to its House of Fuller Mexico reporting unit (“Fuller Mexico”), which Tupperware acquired as part of the Fuller Cosmetics beauty products business. Instead of fully integrating Fuller Mexico post-acquisition, and implementing appropriate policies and procedures, Tupperware retained certain legacy policies and practices, failing to recognize the risk that these policies and practices may not adequately address that unit’s direct sales model and, over time, lagging financial performance. As a result, Fuller Mexico’s management was able to override controls and inaccurately record financial results from at least 2016 through 2020 by: improperly increasing sales via the shipment of unordered products, without purchase orders (“Non-PO Sales”); and improperly reserving for various other expenses at Fuller Mexico. 3. During the Relevant Period, Fuller Mexico increasingly shipped Non-PO Sales to its independent sales representatives (known as “Fullerettes”). At certain points, Fuller Mexico sent more product via Non-PO Sales than the Fullerettes could reasonably sell, and a number of Fuller Mexico’s Non-PO Sales were made at the end of financial reporting periods. 4. As Non-PO Sales from Fuller Mexico increased over time, so did product returns. Tupperware failed to adequately reserve for the increased returns, as Fuller Mexico continued to apply a more lenient legacy practice for determining reserves arising from Fuller Mexico sales. Furthermore, Tupperware continued to rely on Fuller Mexico’s legacy information technology system and failed to respond to red flags indicating that Fuller Mexico was improperly using Non- PO Sales to attempt to meet its financial targets. Fuller Mexico’s management also overrode existing internal accounting controls by failing to book various required reserves in an attempt to show better results for the unit. 5. In August 2021, as a result of the activities at Fuller Mexico, Tupperware disclosed in its amended annual report on Form 10-K/A that, from 2016 through the first quarter of 2020, it had misstated its net sales, accounts receivable, inventories, and accrued liabilities in its annual and interim financial statements. Tupperware disclosed that approximately $5.2 million of reserves, including those related to Non-PO Sales, were erroneously recorded and should have been reflected in prior periods. Additionally, Tupperware also disclosed that approximately $2.4 million of other accruals were erroneously excluded from prior periods. 6. As a result of the conduct described herein, the Commission finds that Tupperware violated Sections 13(b)(2)(A) and 13(b)(2)(B) of the Exchange Act.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_tupperwa_aaer4343_t3_0`
- Document: AAER order / release — dated 2022-09-29
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/34-95943.pdf
- Where: page 2 of 7
- Find via Ctrl+F: search the source for: “1. These proceedings arise out of failures by Respondent…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. These proceedings arise out of failures by Respondent to devise and maintain a
> sufficient system of internal accounting controls and to maintain accurate books and records from at
> least 2016 through 2020 (the “Relevant Period”).
> 
> 2. Specifically, Tupperware’s failures relate to its House of Fuller Mexico reporting
> unit (“Fuller Mexico”), which Tupperware acquired as part of the Fuller Cosmetics beauty products
> business. Instead of fully integrating Fuller Mexico post-acquisition, and implementing appropriate
> policies and procedures, Tupperware retained certain legacy policies and practices, failing to
> recognize the risk that these policies and practices may not adequately address that unit’s direct
> sales model and, over time, lagging financial performance. As a result, Fuller Mexico’s
> management was able to override controls and inaccurately record financial results from at least
> 2016 through 2020 by: improperly increasing sales via the shipment of unordered products, without
> purchase orders (“Non-PO Sales”); and improperly reserving for various other expenses at Fuller
> Mexico.
> 
> 3. During the Relevant Period, Fuller Mexico increasingly shipped Non-PO Sales to
> its independent sales representatives (known as “Fullerettes”).  At certain points, Fuller Mexico
> sent more product via Non-PO Sales than the Fullerettes could reasonably sell, and a number of
> Fuller Mexico’s Non-PO Sales were made at the end of financial reporting periods.
> 
> 4. As Non-PO Sales from Fuller Mexico increased over time, so did product returns.
> Tupperware failed to adequately reserve for the increased returns, as Fuller Mexico continued to
> apply a more lenient legacy practice for determining reserves arising from Fuller Mexico sales.
> Furthermore, Tupperware continued to rely on Fuller Mexico’s legacy information technology
> system and failed to respond to red flags indicating that Fuller Mexico was improperly using Non-
> PO Sales to attempt to meet its financial targets. Fuller Mexico’s management also overrode
> existing internal accounting controls by failing to book various required reserves in an attempt to
> show better results for the unit.
> 
> 5. In August 2021, as a result of the activities at Fuller Mexico, Tupperware disclosed
> in its amended annual report on Form 10-K/A that, from 2016 through the first quarter of 2020, it had
> misstated its net sales, accounts receivable, inventories, and accrued liabilities in its annual and
> interim financial statements. Tupperware disclosed that approximately $5.2 million of reserves,
> including those related to Non-PO Sales, were erroneously recorded and should have been reflected
> in prior periods. Additionally, Tupperware also disclosed that approximately $2.4 million of other
> accruals were erroneously excluded from prior periods.
> 
> 6. As a result of the conduct described herein, the Commission finds that Tupperware
> violated Sections 13(b)(2)(A) and 13(b)(2)(B) of the Exchange Act.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: A subsidiary increased sales by shipping unordered products without purchase orders and improperly reserved for expenses.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: ACCOUNTING_ESTIMATE | task_fit suggestion: core | Drafter noted alternatives: ACCOUNTING_ESTIMATE

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['reserve', 'reserves']; EARNINGS_SMOOTHING: ['meet its financial targets']
- `warning` `proposed_category_without_cues`: no REVENUE_TIMING definition cue occurs in the input

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_vitesses_aaer3495_t3'></a>Item 49 of 51 — Vitesse Semiconductor Corporation, Louis R. Tomasetta, Eugene F. Hovanec, Yatin D. Mody: Task 3 (fraud pattern)

- **Example ID:** `ex_case_vitesses_aaer3495_t3`
- **Case / Issuer:** Vitesse Semiconductor Corporation, Louis R. Tomasetta, Eugene F. Hovanec, Yatin D. Mody (CIK `n/a`)
- **SEC Release:** AAER-3495 (2013-09-27) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22825
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
The Securities and Exchange Commission today settled civil fraud charges against Louis R. Tomasetta, the former Chief Executive Officer and a former Director of Vitesse Semiconductor Corporation (Vitesse), and Eugene F. Hovanec, a former Vice President of Finance, Chief Financial Officer, and Executive Vice President of Vitesse, arising from alleged schemes to improperly recognize revenue and backdate stop option grants. On December 10, 2010, the Commission charged Tomasetta and Hovanec, and two other former senior Vitesse employees, with perpetrating a scheme from September 2001 to April 2006 to improperly inflate Vitesse's revenues through channel stuffing and the failure to timely record credits. The Commission also charged Tomasetta and Hovanec with perpetrating a scheme from 1995 to 2006 to backdate stock option grants and to fail to record millions of dollars in compensation expenses associated with the backdated grants. Finally, the Commission alleged that Tomasetta and Hovanec attempted to cover-up their options backdating scheme by fabricating fraudulent meeting minutes of the Compensation Committee of Vitesse's Board. Without admitting or denying the allegations in the Commission's complaint, Tomasetta consented to the entry of a final judgment permanently enjoining him from violating and/or aiding and abetting violations of Section 17(a) of the Securities Act of 1933 and Section 10(b) of the Securities and Exchange Act of 1934 and Rule 10b-5, as well as the financial reporting, record-keeping, internal controls, false statements to auditors, proxy, and securities reporting provisions of the federal securities laws. Tomasetta also agreed to be barred from serving as an officer or director of any public company for ten years. Tomasetta will pay $2,126,450 in disgorgement, in satisfaction of the Commission's claim to recover the "in-the-money benefit" from his exercise of backdated stock option grants, and a $100,000 civil penalty. Under the terms of the settlement, Tomasetta's disgorgement shall be deemed satisfied by his prior payment of $1,200,000 and his transfer of 814,655 shares of Vitesse stock to the class action Settlement Fund in Louis Grasso v. Vitesse Semiconductor et.al., No CV 06-02639 R (CTx) (C.D. Cal.).
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_vitesses_aaer3495_t3_0`
- Document: AAER order / release — dated 2013-09-27
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22825
- Where: page n/a
- Find via Ctrl+F: search the source for: “The Securities and Exchange Commission today settled civil fraud…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> The Securities and Exchange Commission today settled civil fraud charges against Louis R. Tomasetta, the former Chief Executive Officer and a former Director of Vitesse Semiconductor Corporation (Vitesse), and Eugene F. Hovanec, a former Vice President of Finance, Chief Financial Officer, and Executive Vice President of Vitesse, arising from alleged schemes to improperly recognize revenue and backdate stop option grants.
> 
> On December 10, 2010, the Commission charged Tomasetta and Hovanec, and two other former senior Vitesse employees, with perpetrating a scheme from September 2001 to April 2006 to improperly inflate Vitesse's revenues through channel stuffing and the failure to timely record credits. The Commission also charged Tomasetta and Hovanec with perpetrating a scheme from 1995 to 2006 to backdate stock option grants and to fail to record millions of dollars in compensation expenses associated with the backdated grants. Finally, the Commission alleged that Tomasetta and Hovanec attempted to cover-up their options backdating scheme by fabricating fraudulent meeting minutes of the Compensation Committee of Vitesse's Board.
> 
> Without admitting or denying the allegations in the Commission's complaint, Tomasetta consented to the entry of a final judgment permanently enjoining him from violating and/or aiding and abetting violations of Section 17(a) of the Securities Act of 1933 and Section 10(b) of the Securities and Exchange Act of 1934 and Rule 10b-5, as well as the financial reporting, record-keeping, internal controls, false statements to auditors, proxy, and securities reporting provisions of the federal securities laws. Tomasetta also agreed to be barred from serving as an officer or director of any public company for ten years. Tomasetta will pay $2,126,450 in disgorgement, in satisfaction of the Commission's claim to recover the "in-the-money benefit" from his exercise of backdated stock option grants, and a $100,000 civil penalty. Under the terms of the settlement, Tomasetta's disgorgement shall be deemed satisfied by his prior payment of $1,200,000 and his transfer of 814,655 shares of Vitesse stock to the class action Settlement Fund in Louis Grasso v. Vitesse Semiconductor et.al., No CV 06-02639 R (CTx) (C.D. Cal.).

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Revenue was improperly recognized as part of a scheme to inflate results (stock option backdating was a second finding).
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['channel stuffing', 'recognize revenue']; ACCOUNTING_ESTIMATE: ['judgment']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_vmware_aaer4333_t3'></a>Item 50 of 51 — VMware, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_vmware_aaer4333_t3`
- **Case / Issuer:** VMware, Inc. (CIK `n/a`)
- **SEC Release:** AAER-4333 (2022-09-12) — https://www.sec.gov/files/litigation/admin/2022/33-11099.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This matter concerns VMware’s omission of material information in its disclosures concerning its order “backlog” and revenue management, in quarterly and annual Exchange Act reports, on earnings calls, and in earnings releases, during its 2019 and 2020 fiscal years (the “relevant period”).2 This information was necessary in order to make such statements, in light of the circumstances under which they were made, not misleading. Beginning with the adoption of a new accounting standard for its FY2019, VMware began discretionarily holding back some sales orders, which were otherwise ready to be booked and recorded as revenue in the current quarter, in an effort to delay revenue and control the timing of revenue recognition, which was important to the company. These discretionary holds, which VMware referred to internally as “managed pipeline” or “MPL,” delayed the delivery of license keys to customers and thus, according to VMware’s revenue recognition policy, delayed the recognition of license revenue to the next quarter or service revenue to future quarters as services were performed. As a result, VMware shifted tens of millions of dollars in revenue into future quarters. 2. VMware utilized discretionary holds if the company was on track to meet its financial guidance to securities analysts and investors. The holds then would be released shortly after the end of the quarter. This had the effect of increasing the amount of backlog that VMware reported in its Forms 10-Q and 10-K and delaying revenue recognition into future quarters. Beginning with its Form 10-Q filed for Q1 FY19, VMware began disclosing in its filings that “[t]he amount and composition of [VMware’s] backlog will fluctuate period to period, and backlog is managed based upon multiple considerations, including product and geography,” but the disclosure omitted material information regarding the discretionary nature of VMware’s backlog, the extent to which VMware controlled the amount of its backlog, and how backlog was used to manage the timing of the company’s recognition of total and license revenue. In actuality, VMware’s backlog practices during the relevant period were controlled for the purpose of determining in which quarters revenue would be recognized, and had the effect of obscuring the company’s financial results and avoiding revenue shortfalls versus company financial guidance and analysts’ estimates in at least three quarters during FY20, as well as full-year FY20.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_vmware_aaer4333_t3_0`
- Document: AAER order / release — dated 2022-09-12
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11099.pdf
- Where: page 2 of 10
- Find via Ctrl+F: search the source for: “1. This matter concerns VMware’s omission of material information…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. This matter concerns VMware’s omission of material information in its disclosures
> concerning its order “backlog” and revenue management, in quarterly and annual Exchange Act
> reports, on earnings calls, and in earnings releases, during its 2019 and 2020 fiscal years (the
> “relevant period”).2  This information was necessary in order to make such statements, in light of
> the circumstances under which they were made, not misleading.  Beginning with the adoption of a
> new accounting standard for its FY2019, VMware began discretionarily holding back some sales
> orders, which were otherwise ready to be booked and recorded as revenue in the current quarter, in
> an effort to delay revenue and control the timing of revenue recognition, which was important to
> the company.  These discretionary holds, which VMware referred to internally as “managed
> pipeline” or “MPL,” delayed the delivery of license keys to customers and thus, according to
> VMware’s revenue recognition policy, delayed the recognition of license revenue to the next
> quarter or service revenue to future quarters as services were performed.  As a result, VMware
> shifted tens of millions of dollars in revenue into future quarters.
> 
> 2. VMware utilized discretionary holds if the company was on track to meet its
> financial guidance to securities analysts and investors.  The holds then would be released shortly
> after the end of the quarter.  This had the effect of increasing the amount of backlog that VMware
> reported in its Forms 10-Q and 10-K and delaying revenue recognition into future
> quarters.  Beginning with its Form 10-Q filed for Q1 FY19, VMware began disclosing in its filings
> that “[t]he amount and composition of [VMware’s] backlog will fluctuate period to period, and
> backlog is managed based upon multiple considerations, including product and geography,” but the
> disclosure omitted material information regarding the discretionary nature of VMware’s backlog,
> the extent to which VMware controlled the amount of its backlog, and how backlog was used to
> manage the timing of the company’s recognition of total and license revenue.  In actuality,
> VMware’s backlog practices during the relevant period  were controlled for the purpose of
> determining in which quarters revenue would be recognized, and had the effect of obscuring the
> company’s financial results and avoiding revenue shortfalls versus company financial guidance
> and analysts’ estimates in at least three quarters during FY20, as well as full-year FY20.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: Backlog disclosures omitted that sales orders were being discretionarily held back to manage the timing of revenue recognition.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['revenue recogni']; ACCOUNTING_ESTIMATE: ['estimat']; EXPENSE_DEFERRAL: ['delayed the recogni', 'delaying revenue recogni']; NARRATIVE_DISTORTION: ['omission', 'omit']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_voltinfo_aaer3439_t3'></a>Item 51 of 51 — Volt Information Sciences, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_voltinfo_aaer3439_t3`
- **Case / Issuer:** Volt Information Sciences, Inc. (CIK `n/a`)
- **SEC Release:** AAER-3439 (2013-01-11) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22589
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
SEC Charges Volt Information Sciences, Inc. and Two Former Officers with Securities Fraud The Securities and Exchange Commission yesterday filed civil injunctive complaints in the U.S. District Court for the Southern District of New York in connection with improper accounting at Volt Information Sciences, Inc. ("Volt" or the "Company"), a company located in New York, New York. In its complaint against Jack J. Egan, Jr. Volt's former Chief Financial Officer, the Commission alleges that Egan participated in a scheme to materially overstate revenue. For Volt's fourth quarter and fiscal year ended October 28, 2007, Egan signed and filed financial statements reporting $7.55 million of revenue that had not been earned and was not recognizable under U.S. Generally Accepted Accounting Principles. The $7.55 million of improper revenue caused Volt's net income for its fourth quarter and fiscal year ended October 28, 2007, to be materially overstated. The complaint further alleges that the scheme relied on fabricated paperwork purporting to be a contract selling software to a customer. Egan knew that any sale of the software was impossible because Volt intended to lease the same software to the same customer the following year. Nevertheless, Egan authorized that the $7.55 million in improper revenue be included in the Company's consolidated income statement for 2007, which were included in Volt's: (1) 2007 Form 10-K filed with the Commission on January 11, 2008, as amended by Form 10-K/A filed with the Commission on February 25, 2008; and (2) earnings release on Form 8-K furnished to the Commission on December 20, 2007. Egan signed the fraudulent 2007 Form 10-K and subsequent SEC filings that included the same overstatement of revenue. In addition, the complaint alleges that Egan mislead Volt's external auditors and he signed one or more certifications required by Section 302 of the Sarbanes Oxley Act that were false and misleading. The Commission's complaint charges Egan with violations of Section 17(a) of the Securities Act of 1933 ("Securities Act"); Sections 10(b) and 13(b)(5) of the Securities Exchange Act of 1934 ("Exchange Act"); and Exchange Act Rules 10b-5, 13b2-1, 13b2-2, and 13a-14. The complaint further charges Egan with aiding and abetting violations by the Company. The Commission seeks that Egan be permanently enjoined, be ordered to pay a civil money penalty, and be prohibited from acting as an officer or director.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_voltinfo_aaer3439_t3_0`
- Document: AAER order / release — dated 2013-01-11
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22589
- Where: page n/a
- Find via Ctrl+F: search the source for: “SEC Charges Volt Information Sciences, Inc. and Two Former…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> SEC Charges Volt Information Sciences, Inc. and Two Former Officers with Securities Fraud
> 
> The Securities and Exchange Commission yesterday filed civil injunctive complaints in the U.S. District Court for the Southern District of New York in connection with improper accounting at Volt Information Sciences, Inc. ("Volt" or the "Company"), a company located in New York, New York.
> 
> In its complaint against Jack J. Egan, Jr. Volt's former Chief Financial Officer, the Commission alleges that Egan participated in a scheme to materially overstate revenue. For Volt's fourth quarter and fiscal year ended October 28, 2007, Egan signed and filed financial statements reporting $7.55 million of revenue that had not been earned and was not recognizable under U.S. Generally Accepted Accounting Principles. The $7.55 million of improper revenue caused Volt's net income for its fourth quarter and fiscal year ended October 28, 2007, to be materially overstated. The complaint further alleges that the scheme relied on fabricated paperwork purporting to be a contract selling software to a customer. Egan knew that any sale of the software was impossible because Volt intended to lease the same software to the same customer the following year. Nevertheless, Egan authorized that the $7.55 million in improper revenue be included in the Company's consolidated income statement for 2007, which were included in Volt's: (1) 2007 Form 10-K filed with the Commission on January 11, 2008, as amended by Form 10-K/A filed with the Commission on February 25, 2008; and (2) earnings release on Form 8-K furnished to the Commission on December 20, 2007. Egan signed the fraudulent 2007 Form 10-K and subsequent SEC filings that included the same overstatement of revenue. In addition, the complaint alleges that Egan mislead Volt's external auditors and he signed one or more certifications required by Section 302 of the Sarbanes Oxley Act that were false and misleading.
> 
> The Commission's complaint charges Egan with violations of Section 17(a) of the Securities Act of 1933 ("Securities Act"); Sections 10(b) and 13(b)(5) of the Securities Exchange Act of 1934 ("Exchange Act"); and Exchange Act Rules 10b-5, 13b2-1, 13b2-2, and 13a-14. The complaint further charges Egan with aiding and abetting violations by the Company. The Commission seeks that Egan be permanently enjoined, be ordered to pay a civil money penalty, and be prohibited from acting as an officer or director.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Revenue that had not been earned was recorded in the fiscal fourth quarter, overstating revenue and net income for that period.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `proposed_category_without_cues`: no REVENUE_TIMING definition cue occurs in the input

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

