# Batch 1 (dev50) — BLIND First-Pass & Calibration Packet (20 items)

> **UNREVIEWED.** Items 1-5 are for LIVE calibration during the kickoff meeting; Items 6-20 are independent blind items for inter-annotator agreement (Cohen's kappa). All AI-proposed drafts are unreviewed and may be wrong. A human reviewer's independent decision is required for every example.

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

1. [ex_case_sncr_aaer4302_t1](#ex_case_sncr_aaer4302_t1) — **Synchronoss Technologies, Inc.** (Task 1 (profit source attribution)) [LIVE CALIBRATION]
2. [ex_case_rol_aaer4294_t2](#ex_case_rol_aaer4294_t2) — **Rollins, Inc.** (Task 2 (misleading narrative)) [LIVE CALIBRATION]
3. [ex_case_sncr_aaer4302_t2_ctrl](#ex_case_sncr_aaer4302_t2_ctrl) — **Synchronoss Technologies, Inc.** (Task 2 (misleading narrative)) [LIVE CALIBRATION]
4. [ex_case_rol_aaer4294_t3](#ex_case_rol_aaer4294_t3) — **Rollins, Inc.** (Task 3 (fraud pattern)) [LIVE CALIBRATION]
5. [ex_case_khc_aaer4248_t3](#ex_case_khc_aaer4248_t3) — **The Kraft Heinz Company** (Task 3 (fraud pattern)) [LIVE CALIBRATION]
6. [ex_case_khc_aaer4248_t1](#ex_case_khc_aaer4248_t1) — **The Kraft Heinz Company** (Task 1 (profit source attribution))
7. [ex_case_mat_aaer4355_t1](#ex_case_mat_aaer4355_t1) — **Mattel, Inc.** (Task 1 (profit source attribution))
8. [ex_case_mat_aaer4355_t1_ctrl](#ex_case_mat_aaer4355_t1_ctrl) — **Mattel, Inc.** (Task 1 (profit source attribution))
9. [ex_case_khc_aaer4248_t2](#ex_case_khc_aaer4248_t2) — **The Kraft Heinz Company** (Task 2 (misleading narrative))
10. [ex_case_mat_aaer4355_t2](#ex_case_mat_aaer4355_t2) — **Mattel, Inc.** (Task 2 (misleading narrative))
11. [ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021](#ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021) — **The Kraft Heinz Company** (Task 2 (misleading narrative))
12. [ex_case_cmp_aaer4340_x_t2_ctrl_cap_fy2020](#ex_case_cmp_aaer4340_x_t2_ctrl_cap_fy2020) — **Compass Minerals International, Inc.** (Task 2 (misleading narrative))
13. [ex_case_sncr_aaer4302_t3](#ex_case_sncr_aaer4302_t3) — **Synchronoss Technologies, Inc.** (Task 3 (fraud pattern))
14. [ex_case_tupperwa_aaer4343_t3](#ex_case_tupperwa_aaer4343_t3) — **Tupperware Brands Corporation** (Task 3 (fraud pattern))
15. [ex_case_borgwarn_aaer4164_t3](#ex_case_borgwarn_aaer4164_t3) — **BORGWARNER INC** (Task 3 (fraud pattern))
16. [ex_case_mat_aaer4355_t3](#ex_case_mat_aaer4355_t3) — **Mattel, Inc.** (Task 3 (fraud pattern))
17. [ex_case_interfac_aaer4175_t3](#ex_case_interfac_aaer4175_t3) — **INTERFACE INC** (Task 3 (fraud pattern))
18. [ex_case_fifththi_aaer3514_t3](#ex_case_fifththi_aaer3514_t3) — **FIFTH THIRD BANCORP** (Task 3 (fraud pattern))
19. [ex_case_cmp_aaer4340_t3](#ex_case_cmp_aaer4340_t3) — **Compass Minerals International, Inc.** (Task 3 (fraud pattern))
20. [ex_case_newellbr_aaer4469_t3](#ex_case_newellbr_aaer4469_t3) — **NEWELL BRANDS INC.** (Task 3 (fraud pattern))

---
## <a id='ex_case_sncr_aaer4302_t1'></a>Item 1 of 20 — Synchronoss Technologies, Inc.: Task 1 (profit source attribution) [LIVE CALIBRATION ITEM]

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

> Net revenues. Net revenues increased $48.6 million to $476.8 million for the year ended December 31, 2016, compared to the same period in 2015. Transaction and subscription revenues as a percentage of sales were 64% or $306.8 million for the year ended December 31, 2016 compared to 64% or $275.9 million for the same period in 2015. The increase in transaction and subscription revenue is primarily driven by new subscription arrangements as a result of our expansion with new customers. Professional service and license revenues as a percentage of sales were 36% or $170.0 million for the year ended December 31, 2016, compared to 36% or $152.2 million for the same period in 2015. The increase in professional services and license revenue is primarily due to new license agreements and expansion of services with our customers.

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_sncr_aaer4302_sncr_rep16`
- Document: 10-K FY2016 (original) — dated 2017-02-27, accession 0001131554-17-000037
- SEC URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155417000037/sncr-12311610xk.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 6. SELECTED FINANCIAL DATA”; ≈46% of the way through the document text
- Find via Ctrl+F: search the source for: “Net revenues | $ | 476,750 | $ |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> Net revenues | $ | 476,750 | $ | 428,117 | $ | 307,301

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_sncr_aaer4302_sncr_rest16`
- Document: 10-K FY2017 (contains restated FY2015/FY2016; filed late) — dated 2018-07-02, accession 0001131554-18-000025
- SEC URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 6. SELECTED FINANCIAL DATA”; ≈28% of the way through the document text
- Find via Ctrl+F: search the source for: “Net revenues | $ | 476,750 | $ |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> Net revenues | $ | 476,750 | $ | (39,492 | ) | $ | 9,435 | $ | (20,399 | ) | $ | — | $ | — | $ | 426,294

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_sncr_aaer4302_sncr_rest15`
- Document: 10-K FY2017 (contains restated FY2015/FY2016; filed late) — dated 2018-07-02, accession 0001131554-18-000025
- SEC URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 6. SELECTED FINANCIAL DATA”; ≈29% of the way through the document text
- Find via Ctrl+F: search the source for: “Net revenues | $ | 428,117 | $ |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> Net revenues | $ | 428,117 | $ | (26,908 | ) | $ | 1,442 | $ | (30,090 | ) | $ | — | $ | — | $ | 372,561

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_sncr_aaer4302_sncr_restnote`
- Document: 10-K FY2017 (contains restated FY2015/FY2016; filed late) — dated 2018-07-02, accession 0001131554-18-000025
- SEC URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 6. SELECTED FINANCIAL DATA”; ≈28% of the way through the document text
- Find via Ctrl+F: search the source for: “The following table presents the Consolidated Statement of Operations…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> The following table presents the Consolidated Statement of Operations as previously reported, restatement adjustments and the consolidated statement of operations as restated for the year ended December 31, 2016:

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_sncr_aaer4302_sncr_aaer_sum2`
- Document: AAER order — dated 2022-06-07
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- Where: page 2 of 13; order paragraph ≈2 (approximate; check the page)
- Find via Ctrl+F: search the source for: “In July 2018, SNCR announced a restatement of its…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> In July 2018, SNCR announced a restatement of its audited financial statements for the fiscal years ended December 31, 2016 and 2015 and restated selected financial data for the fiscal years ended 2014 and 2013 totaling approximately $190 million in cumulative revenues. As part of this announcement, SNCR restated revenues related to certain transactions for which SNCR had recognized revenue improperly and in a manner inconsistent with generally accepted accounting principles (“GAAP”). The restatement primarily related to three categories of transactions, for which SNCR improperly recognized revenue: (1) transactions for which there was not persuasive evidence of an arrangement; (2) acquisitions/divestitures in which SNCR recognized revenue on license agreement(s) instead of combining those purported amounts with the purchase or sales prices; and (3) license/hosting transactions, in which SNCR converted prior multi-term software- as-a-service (“SaaS”) agreements into perpetual license agreements, and improperly recognized the revenue upfront, instead of recognizing it ratably over the term of the arrangements.

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_sncr_aaer4302_sncr_rest_mdna16`
- Document: 10-K FY2017 (contains restated FY2015/FY2016; filed late) — dated 2018-07-02, accession 0001131554-18-000025
- SEC URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 7. MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AN”; ≈33% of the way through the document text
- Find via Ctrl+F: search the source for: “Net revenues increased $53.7 million to $426.3 million for…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> Net revenues increased $53.7 million to $426.3 million for the year ended December 31, 2016 compared to the same period in 2015 due to a $40.9 million increase in Messaging revenue from the 2016 acquisition of Openwave; a $5.4 million increase in Digital Transformation revenue from digital activation and professional services revenue; and a $7.5 million increase in Cloud revenue from increases in license and professional services.

### 3. Your Independent Blind Answers (fill in `review_sheet_blind_kappa_subset.csv`)

- **`input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can a careful analyst reach the answer from Section 1 (model-visible input) alone?
- **`task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item cleanly belong in this task?
- **`reviewer_label`**: Your independent answer (true / false).
- **`reviewer_explanation`**: 1–2 concise sentences naming the mechanism/driver.
- **`supporting_evidence_ids`**: Evidence ID(s) from Section 2 that justify your label.
- **`reviewer_comment`**: Guideline rule ID(s) applied (and any runner-up category).

---
## <a id='ex_case_rol_aaer4294_t2'></a>Item 2 of 20 — Rollins, Inc.: Task 2 (misleading narrative) [LIVE CALIBRATION ITEM]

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

> On April 27, 2016, the Company reported its 40th consecutive quarter of improved revenue and earnings with net income of $31.9 million for the first quarter ended March 31, 2016, as compared to $30.3 million for the prior year quarter, a 5.4% improvement. Revenues increased by 6.6% to $352.7 million for the first quarter 2016 as compared to $330.9 million for the prior year first quarter. The exchange rate of the Canadian and Australian dollars to U.S. dollars reduced revenues and earnings by $9.0 million and $1.5 million, respectively. Net income for 2016 did not include a favorable non- recurring tax adjustment present in 2015’s net income. Earnings for the quarter ended March 31, 2016 increased to $0.15 per diluted share, as compared to $0.14 per diluted share for the same period in 2015.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_rol_aaer4294_rol_a2`
- Document: AAER order — dated 2022-04-18
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- Where: page 2 of 11; order paragraph ≈2 (approximate; check the page)
- Find via Ctrl+F: search the source for: “As a result of such conduct, Rollins reported misstated…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> As a result of such conduct, Rollins reported misstated net income and EPS in its quarterly reports filed on Form 10-Q and in its earnings releases for the first quarter of 2016 and the second quarter of 2017, and further made materially false and misleading disclosures regarding its EPS performance in those two quarters.

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_rol_aaer4294_rol_a7`
- Document: AAER order — dated 2022-04-18
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- Where: page 3 of 11; order paragraph ≈7 (approximate; check the page)
- Find via Ctrl+F: search the source for: “For example, in the first quarter of 2016, Rollins…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> For example, in the first quarter of 2016, Rollins issued an earnings release on a Form 8-K filed with the Commission that announced that the company “post[ed] [its] 40th consecutive quarter of improved revenues and earnings[.]”

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_rol_aaer4294_rol_a18`
- Document: AAER order — dated 2022-04-18
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- Where: page 5 of 11; order paragraph ≈18 (approximate; check the page)
- Find via Ctrl+F: search the source for: “As a result of the inadequately supported adjustments to…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> As a result of the inadequately supported adjustments to the termite, medical, and outside services reserves, Rollins publicly reported in its Form 10-Q for the first quarter of 2016 and in its earnings release an EPS of $0.15. Without the unsupported reductions to the termite, medical and outside services reserves, Rollins would have reported EPS of $0.14, thereby missing consensus EPS estimates by one penny.

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_rol_aaer4294_rol_a16`
- Document: AAER order — dated 2022-04-18
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- Where: page 5 of 11; order paragraph ≈16 (approximate; check the page)
- Find via Ctrl+F: search the source for: “Later that same day, on April 8, 2016, Northen…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> Later that same day, on April 8, 2016, Northen directed a $1.3 million reduction of the termite reserve account.

### 3. Your Independent Blind Answers (fill in `review_sheet_blind_kappa_subset.csv`)

- **`input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can a careful analyst reach the answer from Section 1 (model-visible input) alone?
- **`task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item cleanly belong in this task?
- **`reviewer_label`**: Your independent answer (true / false).
- **`reviewer_explanation`**: 1–2 concise sentences naming the mechanism/driver.
- **`supporting_evidence_ids`**: Evidence ID(s) from Section 2 that justify your label.
- **`reviewer_comment`**: Guideline rule ID(s) applied (and any runner-up category).

---
## <a id='ex_case_sncr_aaer4302_t2_ctrl'></a>Item 3 of 20 — Synchronoss Technologies, Inc.: Task 2 (misleading narrative) [LIVE CALIBRATION ITEM]

- **Example ID:** `ex_case_sncr_aaer4302_t2_ctrl`
- **Case / Issuer:** Synchronoss Technologies, Inc. (CIK `0001131554`)
- **SEC Release:** AAER-4302 (2022-06-07) — https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- **Release Status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.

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

> Net revenues increased $53.7 million to $426.3 million for the year ended December 31, 2016 compared to the same period in 2015 due to a $40.9 million increase in Messaging revenue from the 2016 acquisition of Openwave; a $5.4 million increase in Digital Transformation revenue from digital activation and professional services revenue; and a $7.5 million increase in Cloud revenue from increases in license and professional services.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_sncr_aaer4302_sncr_restnote`
- Document: 10-K FY2017 (contains restated FY2015/FY2016; filed late) — dated 2018-07-02, accession 0001131554-18-000025
- SEC URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 6. SELECTED FINANCIAL DATA”; ≈28% of the way through the document text
- Find via Ctrl+F: search the source for: “The following table presents the Consolidated Statement of Operations…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> The following table presents the Consolidated Statement of Operations as previously reported, restatement adjustments and the consolidated statement of operations as restated for the year ended December 31, 2016:

### 3. Your Independent Blind Answers (fill in `review_sheet_blind_kappa_subset.csv`)

- **`input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can a careful analyst reach the answer from Section 1 (model-visible input) alone?
- **`task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item cleanly belong in this task?
- **`reviewer_label`**: Your independent answer (true / false).
- **`reviewer_explanation`**: 1–2 concise sentences naming the mechanism/driver.
- **`supporting_evidence_ids`**: Evidence ID(s) from Section 2 that justify your label.
- **`reviewer_comment`**: Guideline rule ID(s) applied (and any runner-up category).

---
## <a id='ex_case_rol_aaer4294_t3'></a>Item 4 of 20 — Rollins, Inc.: Task 3 (fraud pattern) [LIVE CALIBRATION ITEM]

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

> This matter involves improper earnings management practices by Rollins, Inc. (“Rollins”). During the quarterly close process in two quarters—the first quarter of 2016 and the second quarter of 2017—Rollins’ then-Chief Financial Officer, Paul Edward Northen, directed reductions to certain corporate-level accounting reserves for the purpose of enabling the company to publicly report earnings per share (“EPS”) in line with research analysts’ consensus estimates. At the time that Northen directed reductions to the reserve accounts, he was aware that the company’s preliminary earnings results were close to, but short of, consensus EPS estimates. Northen directed the reduction in the accounting reserve accounts, which had the effect of increasing the company’s net income, toward the very end of the quarterly close process, without conducting an analysis of the appropriate accounting criteria under generally accepted accounting principles (“GAAP”) and without adequately memorializing the basis for his decision to reduce the accounting reserves at issue. Had these reserves not been reduced, Rollins would have missed consensus EPS estimates in the two quarters by one penny.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_rol_aaer4294_rol_cookie`
- Document: AAER order — dated 2022-04-18
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- Where: page 4 of 11; order paragraph ≈13 (approximate; check the page)
- Find via Ctrl+F: search the source for: ““Cookie jar” reserve accounting is a practice by which…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> “Cookie jar” reserve accounting is a practice by which companies manipulate earnings by overaccuring reserve accounts in good quarters, and reducing the accruals in lean quarters to meet earnings targets. See United States v. Rand, 835 F.3d 451, 456 (4th Cir. 2016) (“It is not appropriate to increase or decrease funds in reserve accounts to understate or inflate its actual earnings.”)

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_rol_aaer4294_rol_a16`
- Document: AAER order — dated 2022-04-18
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- Where: page 5 of 11; order paragraph ≈16 (approximate; check the page)
- Find via Ctrl+F: search the source for: “Later that same day, on April 8, 2016, Northen…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> Later that same day, on April 8, 2016, Northen directed a $1.3 million reduction of the termite reserve account.

### 3. Your Independent Blind Answers (fill in `review_sheet_blind_kappa_subset.csv`)

- **`input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can a careful analyst reach the answer from Section 1 (model-visible input) alone?
- **`task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item cleanly belong in this task?
- **`reviewer_label`**: Your independent answer (one of the 5 exact Task 3 UPPER_SNAKE_CASE categories).
- **`reviewer_explanation`**: 1–2 concise sentences naming the mechanism/driver.
- **`supporting_evidence_ids`**: Evidence ID(s) from Section 2 that justify your label.
- **`reviewer_comment`**: Guideline rule ID(s) applied (and any runner-up category).

---
## <a id='ex_case_khc_aaer4248_t3'></a>Item 5 of 20 — The Kraft Heinz Company: Task 3 (fraud pattern) [LIVE CALIBRATION ITEM]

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

> This matter concerns a multi-year expense management scheme by KHC’s procurement division to improperly reduce KHC’s cost of goods sold and achieve cost savings that were externally touted to the market and internally tied to performance-based targets. The misconduct resulted in KHC reporting inflated earnings before interest, taxes, depreciation and amortization (“EBITDA”), a key performance metric for investors.

**[model-visible source]** `Evidence ID: ev_case_khc_aaer4248_khc_b`
- Document: AAER order (corrected) — dated 2021-09-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- Where: page 2 of 14; order paragraph ≈2 (approximate; check the page)
- Find via Ctrl+F: search the source for: “In accordance with accounting principles generally accepted in the…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> In accordance with accounting principles generally accepted in the United States (“Generally Accepted Accounting Principles” or “U.S. GAAP”), if the upfront cash and discounts are tied to future commitments, then the expense savings must be recognized over the period the future obligations are satisfied. Procurement division employees, however, negotiated and maintained false and misleading supplier contracts that made it appear as if expense savings were provided in exchange for past or same-year events performed by KHC, when, in reality, they were upfront payments in exchange for a future benefit from KHC, in order to improperly recognize costs savings prematurely.

**[model-visible source]** `Evidence ID: ev_case_khc_aaer4248_khc_c`
- Document: AAER order (corrected) — dated 2021-09-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- Where: page 2 of 14; order paragraph ≈3 (approximate; check the page)
- Find via Ctrl+F: search the source for: “Over the Relevant Period, KHC entered into approximately 59…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> Over the Relevant Period, KHC entered into approximately 59 transactions which were improperly recognized as a result of the false and misleading documentation negotiated and generated by procurement division employees. Had these transactions been properly documented and accounted for, KHC’s cost of goods sold during that period would have been approximately $50 million higher than reported.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_khc_aaer4248_khc_restate`
- Document: AAER order (corrected) — dated 2021-09-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- Where: page 2 of 14; order paragraph ≈4 (approximate; check the page)
- Find via Ctrl+F: search the source for: “These misleading transactions, along with numerous other misstated accounting…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> These misleading transactions, along with numerous other misstated accounting entries, led KHC, in June 2019, to restate its financial statements on Form 10-K. The restatement included financial data reported for fiscal year (“FY”) 2015, as well as the financial statements contained in Forms 10-Q and 10-K for FYs 2016 and 2017 and the first three quarters of FY 2018 that were filed with the Commission. KHC corrected a total of $208 million in cost savings arising from 295 transactions, and also corrected its Adjusted EBITDA during the relevant period, as reflected in the restatement.

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_khc_aaer4248_khc_fn_a`
- Document: 10-K FY2018 (contains the restatement of FY2015-FY2018 quarters) — dated 2019-06-07, accession 0001637459-19-000049
- SEC URL: https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. Financial Statements and Supplementary Data.”; ≈33% of the way through the document text
- Find via Ctrl+F: search the source for: “(a) Supplier Rebates—The correction of these misstatements resulted in…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> (a) Supplier Rebates—The correction of these misstatements resulted in an increase to cost of products sold of $94 million and an increase to benefit from income taxes of $18 million for the year ended December 30, 2017.

### 3. Your Independent Blind Answers (fill in `review_sheet_blind_kappa_subset.csv`)

- **`input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can a careful analyst reach the answer from Section 1 (model-visible input) alone?
- **`task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item cleanly belong in this task?
- **`reviewer_label`**: Your independent answer (one of the 5 exact Task 3 UPPER_SNAKE_CASE categories).
- **`reviewer_explanation`**: 1–2 concise sentences naming the mechanism/driver.
- **`supporting_evidence_ids`**: Evidence ID(s) from Section 2 that justify your label.
- **`reviewer_comment`**: Guideline rule ID(s) applied (and any runner-up category).

---
## <a id='ex_case_khc_aaer4248_t1'></a>Item 6 of 20 — The Kraft Heinz Company: Task 1 (profit source attribution)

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

> Operating income increased 10.3% to $6.8 billion in 2017 compared to $6.1 billion in 2016. This increase was primarily due to lower Integration Program and other restructuring expenses in the current period, savings from the Integration Program and other restructuring activities, and lower overhead costs, partially offset by higher input costs in local currency, lower Organic Net Sales, lower unrealized gains on commodity hedges in the current period, and the unfavorable impact of foreign currency (0.4 pp).

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_khc_aaer4248_khc_oi_rep`
- Document: 10-K FY2017 (original) — dated 2018-02-16, accession 0001637459-18-000015
- SEC URL: https://www.sec.gov/Archives/edgar/data/1637459/000163745918000015/form10-k2017.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 7. Management’s Discussion and Analysis of Financial Condition an”; ≈25% of the way through the document text
- Find via Ctrl+F: search the source for: “Operating income | 6,773 | 6,142 | 10.3 |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> Operating income | 6,773 | 6,142 | 10.3 | % | 6,142 | 2,639 | 132.7 | %

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_khc_aaer4248_khc_oi_rest`
- Document: 10-K FY2018 (contains the restatement of FY2015-FY2018 quarters) — dated 2019-06-07, accession 0001637459-19-000049
- SEC URL: https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. Financial Statements and Supplementary Data.”; ≈33% of the way through the document text
- Find via Ctrl+F: search the source for: “Operating income/(loss) | 6,773 | (80 | ) |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> Operating income/(loss) | 6,773 | (80 | ) | 6,693 | (636 | ) | 6,057

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_khc_aaer4248_khc_a`
- Document: AAER order (corrected) — dated 2021-09-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- Where: page 2 of 14; order paragraph ≈1 (approximate; check the page)
- Find via Ctrl+F: search the source for: “This matter concerns a multi-year expense management scheme by…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> This matter concerns a multi-year expense management scheme by KHC’s procurement division to improperly reduce KHC’s cost of goods sold and achieve cost savings that were externally touted to the market and internally tied to performance-based targets. The misconduct resulted in KHC reporting inflated earnings before interest, taxes, depreciation and amortization (“EBITDA”), a key performance metric for investors.

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_khc_aaer4248_khc_b`
- Document: AAER order (corrected) — dated 2021-09-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- Where: page 2 of 14; order paragraph ≈2 (approximate; check the page)
- Find via Ctrl+F: search the source for: “In accordance with accounting principles generally accepted in the…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> In accordance with accounting principles generally accepted in the United States (“Generally Accepted Accounting Principles” or “U.S. GAAP”), if the upfront cash and discounts are tied to future commitments, then the expense savings must be recognized over the period the future obligations are satisfied. Procurement division employees, however, negotiated and maintained false and misleading supplier contracts that made it appear as if expense savings were provided in exchange for past or same-year events performed by KHC, when, in reality, they were upfront payments in exchange for a future benefit from KHC, in order to improperly recognize costs savings prematurely.

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_khc_aaer4248_khc_fn_a`
- Document: 10-K FY2018 (contains the restatement of FY2015-FY2018 quarters) — dated 2019-06-07, accession 0001637459-19-000049
- SEC URL: https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. Financial Statements and Supplementary Data.”; ≈33% of the way through the document text
- Find via Ctrl+F: search the source for: “(a) Supplier Rebates—The correction of these misstatements resulted in…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> (a) Supplier Rebates—The correction of these misstatements resulted in an increase to cost of products sold of $94 million and an increase to benefit from income taxes of $18 million for the year ended December 30, 2017.

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_khc_aaer4248_khc_fn_c`
- Document: 10-K FY2018 (contains the restatement of FY2015-FY2018 quarters) — dated 2019-06-07, accession 0001637459-19-000049
- SEC URL: https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. Financial Statements and Supplementary Data.”; ≈33% of the way through the document text
- Find via Ctrl+F: search the source for: “(c) Customer Incentive Program Expense Misclassifications—As previously disclosed in…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> (c) Customer Incentive Program Expense Misclassifications—As previously disclosed in March 2018, the correction of these misstatements resulted in a decrease to net sales of $147 million, a decrease to cost of products sold of $139 million, and a decrease to selling, general and administrative expenses (“SG&A”) of $8 million for the year ended December 30, 2017.

### 3. Your Independent Blind Answers (fill in `review_sheet_blind_kappa_subset.csv`)

- **`input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can a careful analyst reach the answer from Section 1 (model-visible input) alone?
- **`task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item cleanly belong in this task?
- **`reviewer_label`**: Your independent answer (true / false).
- **`reviewer_explanation`**: 1–2 concise sentences naming the mechanism/driver.
- **`supporting_evidence_ids`**: Evidence ID(s) from Section 2 that justify your label.
- **`reviewer_comment`**: Guideline rule ID(s) applied (and any runner-up category).

---
## <a id='ex_case_mat_aaer4355_t1'></a>Item 7 of 20 — Mattel, Inc.: Task 1 (profit source attribution)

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

> Mattel’s provision for income taxes was $664.5 million and $57.8 million in the third quarter of 2017 and 2016, respectively. Mattel recognized net discrete tax expense of $561.5 million in the third quarter of 2017 primarily related to a non-cash charge of $561.9 million resulting from the establishment of a valuation allowance on deferred tax assets that will likely not be realized and net discrete tax benefits of $9.0 million in the third quarter of 2016 primarily related to reassessments of prior years’ tax liabilities based on the status of audits and tax filings in various jurisdictions around the world.

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_mat_aaer4355_mat_rep_prov`
- Document: 10-Q Q3 2017 (original) — dated 2017-10-26, accession 0001628280-17-010230
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 1. Financial Statements.”; ≈7% of the way through the document text
- Find via Ctrl+F: search the source for: “Provision for income taxes | 664,510 | 57,778 |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> Provision for income taxes | 664,510 | 57,778 | 614,402 | 26,620

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_mat_aaer4355_mat_rep_nl`
- Document: 10-Q Q3 2017 (original) — dated 2017-10-26, accession 0001628280-17-010230
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 1. Financial Statements.”; ≈7% of the way through the document text
- Find via Ctrl+F: search the source for: “Net (Loss) Income | $ | (603,247 | )…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> Net (Loss) Income | $ | (603,247 | ) | $ | 236,250 | $ | (772,553 | ) | $ | 144,177

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_mat_aaer4355_mat_rep_va`
- Document: 10-Q Q3 2017 (original) — dated 2017-10-26, accession 0001628280-17-010230
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 1. Financial Statements.”; ≈8% of the way through the document text
- Find via Ctrl+F: search the source for: “Valuation allowance on deferred tax assets | 561,915 |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> Valuation allowance on deferred tax assets | 561,915 | —

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_mat_aaer4355_mat_rest_prov`
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. | Financial Statements and Supplementary Data.”; ≈91% of the way through the document text
- Find via Ctrl+F: search the source for: “Provision for income taxes | 664,510 | 112,798 |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> Provision for income taxes | 664,510 | 112,798 | 777,308 | 614,402 | 114,433 | 728,835

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_mat_aaer4355_mat_rest_nl`
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. | Financial Statements and Supplementary Data.”; ≈91% of the way through the document text
- Find via Ctrl+F: search the source for: “Net Loss | $ | (603,247 | ) |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> Net Loss | $ | (603,247 | ) | $ | (110,198 | ) | $ | (713,445 | ) | $ | (772,553 | ) | $ | (106,733 | ) | $ | (879,286 | )

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_mat_aaer4355_mat_rest_va`
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. | Financial Statements and Supplementary Data.”; ≈91% of the way through the document text
- Find via Ctrl+F: search the source for: “Valuation allowance on deferred tax assets | 561,915 |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> Valuation allowance on deferred tax assets | 561,915 | 108,958 | 670,873

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_mat_aaer4355_mat_amend_purpose`
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 16. | Form 10-K Summary | 136”; ≈2% of the way through the document text
- Find via Ctrl+F: search the source for: “The purpose of this Amendment is to restate the…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> The purpose of this Amendment is to restate the Company’s previously issued unaudited consolidated financial statements as of and for the three and nine month periods ended September 30, 2017, respectively, and the Company’s previously reported unaudited consolidated financial information for the three months ended December 31, 2017, to correct for material tax misstatements.

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_mat_aaer4355_mat_aaer_para2`
- Document: AAER order — dated 2022-10-21
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where: page 2 of 8; order paragraph ≈2 (approximate; check the page)
- Find via Ctrl+F: search the source for: “Because the Q3 understatement and Q4 overstatement self-corrected the…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> Because the Q3 understatement and Q4 overstatement self-corrected the error for the fiscal year ended December 31, 2017, the FYE 2017 financial statements did not need to be restated. Mattel’s Form 10-K/A, filed on November 12, 2019, disclosed that the Q3 and Q4 financials were materially misstated and that, as a result of the $109 million misstatement, Mattel’s Q3 2017 provision for income taxes was understated by 14%, and net loss and net loss per share were understated by 15%. Additionally, Mattel’s Q4 2017 provision for income taxes was overstated by 62%, and net loss and net loss per share were overstated by 63% for that period.

### 3. Your Independent Blind Answers (fill in `review_sheet_blind_kappa_subset.csv`)

- **`input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can a careful analyst reach the answer from Section 1 (model-visible input) alone?
- **`task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item cleanly belong in this task?
- **`reviewer_label`**: Your independent answer (true / false).
- **`reviewer_explanation`**: 1–2 concise sentences naming the mechanism/driver.
- **`supporting_evidence_ids`**: Evidence ID(s) from Section 2 that justify your label.
- **`reviewer_comment`**: Guideline rule ID(s) applied (and any runner-up category).

---
## <a id='ex_case_mat_aaer4355_t1_ctrl'></a>Item 8 of 20 — Mattel, Inc.: Task 1 (profit source attribution)

- **Example ID:** `ex_case_mat_aaer4355_t1_ctrl`
- **Case / Issuer:** Mattel, Inc. (CIK `0000063276`)
- **SEC Release:** AAER-4355 (2022-10-21) — https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- **Release Status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.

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

> Net sales in the third quarter of 2017 were $1.56 billion , down 13% as compared to third quarter of 2016 net sales of $1.80 billion . As a result of Toys “R” Us filing for bankruptcy, Mattel reversed approximately $43 million of net sales in the third quarter of 2017.

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_mat_aaer4355_mat_sales_rep`
- Document: 10-Q Q3 2017 (original) — dated 2017-10-26, accession 0001628280-17-010230
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 1. Financial Statements.”; ≈6% of the way through the document text
- Find via Ctrl+F: search the source for: “Net Sales | $ | 1,560,983 | $ |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> Net Sales | $ | 1,560,983 | $ | 1,795,575 | $ | 3,271,078 | $ | 3,622,250

**[source of figures shown to model (quote also contains hidden context/adjustments)]** `Evidence ID: ev_case_mat_aaer4355_mat_sales_rest`
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. | Financial Statements and Supplementary Data.”; ≈90% of the way through the document text
- Find via Ctrl+F: search the source for: “Net Sales | $ | 1,560,983 | $ |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> Net Sales | $ | 1,560,983 | $ | — | $ | 1,560,983 | $ | 3,271,078 | $ | 3,500 | $ | 3,274,578

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_mat_aaer4355_mat_amend_purpose`
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 16. | Form 10-K Summary | 136”; ≈2% of the way through the document text
- Find via Ctrl+F: search the source for: “The purpose of this Amendment is to restate the…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> The purpose of this Amendment is to restate the Company’s previously issued unaudited consolidated financial statements as of and for the three and nine month periods ended September 30, 2017, respectively, and the Company’s previously reported unaudited consolidated financial information for the three months ended December 31, 2017, to correct for material tax misstatements.

### 3. Your Independent Blind Answers (fill in `review_sheet_blind_kappa_subset.csv`)

- **`input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can a careful analyst reach the answer from Section 1 (model-visible input) alone?
- **`task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item cleanly belong in this task?
- **`reviewer_label`**: Your independent answer (true / false).
- **`reviewer_explanation`**: 1–2 concise sentences naming the mechanism/driver.
- **`supporting_evidence_ids`**: Evidence ID(s) from Section 2 that justify your label.
- **`reviewer_comment`**: Guideline rule ID(s) applied (and any runner-up category).

---
## <a id='ex_case_khc_aaer4248_t2'></a>Item 9 of 20 — The Kraft Heinz Company: Task 2 (misleading narrative)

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

> United States Segment Adjusted EBITDA increased primarily driven by Integration Program savings and lower overhead costs in the current period, partially offset by unfavorable key commodity costs, primarily in dairy, meat, and coffee, and volume/mix declines.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_khc_aaer4248_khc_a`
- Document: AAER order (corrected) — dated 2021-09-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- Where: page 2 of 14; order paragraph ≈1 (approximate; check the page)
- Find via Ctrl+F: search the source for: “This matter concerns a multi-year expense management scheme by…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> This matter concerns a multi-year expense management scheme by KHC’s procurement division to improperly reduce KHC’s cost of goods sold and achieve cost savings that were externally touted to the market and internally tied to performance-based targets. The misconduct resulted in KHC reporting inflated earnings before interest, taxes, depreciation and amortization (“EBITDA”), a key performance metric for investors.

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_khc_aaer4248_khc_b`
- Document: AAER order (corrected) — dated 2021-09-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- Where: page 2 of 14; order paragraph ≈2 (approximate; check the page)
- Find via Ctrl+F: search the source for: “In accordance with accounting principles generally accepted in the…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> In accordance with accounting principles generally accepted in the United States (“Generally Accepted Accounting Principles” or “U.S. GAAP”), if the upfront cash and discounts are tied to future commitments, then the expense savings must be recognized over the period the future obligations are satisfied. Procurement division employees, however, negotiated and maintained false and misleading supplier contracts that made it appear as if expense savings were provided in exchange for past or same-year events performed by KHC, when, in reality, they were upfront payments in exchange for a future benefit from KHC, in order to improperly recognize costs savings prematurely.

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_khc_aaer4248_khc_c`
- Document: AAER order (corrected) — dated 2021-09-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- Where: page 2 of 14; order paragraph ≈3 (approximate; check the page)
- Find via Ctrl+F: search the source for: “Over the Relevant Period, KHC entered into approximately 59…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> Over the Relevant Period, KHC entered into approximately 59 transactions which were improperly recognized as a result of the false and misleading documentation negotiated and generated by procurement division employees. Had these transactions been properly documented and accounted for, KHC’s cost of goods sold during that period would have been approximately $50 million higher than reported.

### 3. Your Independent Blind Answers (fill in `review_sheet_blind_kappa_subset.csv`)

- **`input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can a careful analyst reach the answer from Section 1 (model-visible input) alone?
- **`task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item cleanly belong in this task?
- **`reviewer_label`**: Your independent answer (true / false).
- **`reviewer_explanation`**: 1–2 concise sentences naming the mechanism/driver.
- **`supporting_evidence_ids`**: Evidence ID(s) from Section 2 that justify your label.
- **`reviewer_comment`**: Guideline rule ID(s) applied (and any runner-up category).

---
## <a id='ex_case_mat_aaer4355_t2'></a>Item 10 of 20 — Mattel, Inc.: Task 2 (misleading narrative)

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

> Mattel regularly assesses the need for a valuation allowance against its deferred tax assets. In making that assessment, Mattel considers both positive and negative evidence related to the likelihood of realization of the deferred tax assets to determine, based on the weight of available evidence, whether it is more-likely-than-not that some or all of the deferred tax assets will not be realized. In evaluating the need for a valuation allowance, Mattel considered its recent operating results which resulted in a cumulative net operating loss in the U.S. for the 36-month period ending September 30, 2017. The 36-month cumulative U.S. loss from operations is considered strong negative evidence and outweighs other positive subjective evidence, such as projections of future income. As a result, in the third quarter Mattel established a valuation allowance on its U.S. federal and state deferred tax assets. This results in a discrete charge to the quarter of $561.9 million for the balance of these net deferred tax assets as of December 31, 2016. Further, Mattel has provided zero tax benefit in the year-to-date tax expense for items such as the year-to-date U.S. operating loss and other effects occurring in the current year. The valuation allowance does not impact Mattel's actual ability under applicable tax laws to utilize deferred tax assets such as loss carryforwards and tax credits to reduce future cash tax payments if and when sufficient income is earned prior to the expiration of the deferred tax assets. Mattel will continue to assess the likelihood that the deferred tax assets will be realizable at each period end.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_mat_aaer4355_mat_aaer_para1`
- Document: AAER order — dated 2022-10-21
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where: page 2 of 8; order paragraph ≈1 (approximate; check the page)
- Find via Ctrl+F: search the source for: “The audit committee’s investigation concluded that there were material…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> The audit committee’s investigation concluded that there were material misstatements in the tax-related valuation allowance for Q3 2017, which was understated by $109 million, and in the tax expense for Q4 2017, which was overstated by $109 million. The valuation allowance was understated in Q3 because Mattel’s Thomas the Tank Engine asset (“Thomas”) was erroneously treated for purposes of the valuation allowance calculation as a definite-lived asset that should be amortized, whereas at the time it was classified as an indefinite-lived asset on Mattel’s balance sheet.

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_mat_aaer4355_mat_aaer_para2`
- Document: AAER order — dated 2022-10-21
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where: page 2 of 8; order paragraph ≈2 (approximate; check the page)
- Find via Ctrl+F: search the source for: “Because the Q3 understatement and Q4 overstatement self-corrected the…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> Because the Q3 understatement and Q4 overstatement self-corrected the error for the fiscal year ended December 31, 2017, the FYE 2017 financial statements did not need to be restated. Mattel’s Form 10-K/A, filed on November 12, 2019, disclosed that the Q3 and Q4 financials were materially misstated and that, as a result of the $109 million misstatement, Mattel’s Q3 2017 provision for income taxes was understated by 14%, and net loss and net loss per share were understated by 15%. Additionally, Mattel’s Q4 2017 provision for income taxes was overstated by 62%, and net loss and net loss per share were overstated by 63% for that period.

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_mat_aaer4355_mat_rest_va`
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- SEC URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. | Financial Statements and Supplementary Data.”; ≈91% of the way through the document text
- Find via Ctrl+F: search the source for: “Valuation allowance on deferred tax assets | 561,915 |…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> Valuation allowance on deferred tax assets | 561,915 | 108,958 | 670,873

### 3. Your Independent Blind Answers (fill in `review_sheet_blind_kappa_subset.csv`)

- **`input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can a careful analyst reach the answer from Section 1 (model-visible input) alone?
- **`task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item cleanly belong in this task?
- **`reviewer_label`**: Your independent answer (true / false).
- **`reviewer_explanation`**: 1–2 concise sentences naming the mechanism/driver.
- **`supporting_evidence_ids`**: Evidence ID(s) from Section 2 that justify your label.
- **`reviewer_comment`**: Guideline rule ID(s) applied (and any runner-up category).

---
## <a id='ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021'></a>Item 11 of 20 — The Kraft Heinz Company: Task 2 (misleading narrative)

- **Example ID:** `ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021`
- **Case / Issuer:** The Kraft Heinz Company (CIK `0001637459`)
- **SEC Release:** AAER-4248 (2021-09-03) — https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- **Release Status:** Findings made pursuant to the respondents' Offers of Settlement, accepted by the Commission; respondents consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.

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

> Segment Adjusted EBITDA decreased 7.2% to $5.2 billion in 2021 compared to $5.6 billion in 2020, including the unfavorable impact of divestitures (2.5 pp). The remaining change was primarily due to higher commodity costs, including key commodity and packaging costs; higher supply chain costs, reflecting inflationary pressure in logistics, procurement, and manufacturing costs; and lower volume more than offset higher pricing and efficiency gains.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. Your Independent Blind Answers (fill in `review_sheet_blind_kappa_subset.csv`)

- **`input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can a careful analyst reach the answer from Section 1 (model-visible input) alone?
- **`task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item cleanly belong in this task?
- **`reviewer_label`**: Your independent answer (true / false).
- **`reviewer_explanation`**: 1–2 concise sentences naming the mechanism/driver.
- **`supporting_evidence_ids`**: Evidence ID(s) from Section 2 that justify your label.
- **`reviewer_comment`**: Guideline rule ID(s) applied (and any runner-up category).

---
## <a id='ex_case_cmp_aaer4340_x_t2_ctrl_cap_fy2020'></a>Item 12 of 20 — Compass Minerals International, Inc.: Task 2 (misleading narrative)

- **Example ID:** `ex_case_cmp_aaer4340_x_t2_ctrl_cap_fy2020`
- **Case / Issuer:** Compass Minerals International, Inc. (CIK `0001227654`)
- **SEC Release:** AAER-4340 (2022-09-23) — https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- **Release Status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.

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

### 3. Your Independent Blind Answers (fill in `review_sheet_blind_kappa_subset.csv`)

- **`input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can a careful analyst reach the answer from Section 1 (model-visible input) alone?
- **`task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item cleanly belong in this task?
- **`reviewer_label`**: Your independent answer (true / false).
- **`reviewer_explanation`**: 1–2 concise sentences naming the mechanism/driver.
- **`supporting_evidence_ids`**: Evidence ID(s) from Section 2 that justify your label.
- **`reviewer_comment`**: Guideline rule ID(s) applied (and any runner-up category).

---
## <a id='ex_case_sncr_aaer4302_t3'></a>Item 13 of 20 — Synchronoss Technologies, Inc.: Task 3 (fraud pattern)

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

> In July 2018, SNCR announced a restatement of its audited financial statements for the fiscal years ended December 31, 2016 and 2015 and restated selected financial data for the fiscal years ended 2014 and 2013 totaling approximately $190 million in cumulative revenues. As part of this announcement, SNCR restated revenues related to certain transactions for which SNCR had recognized revenue improperly and in a manner inconsistent with generally accepted accounting principles (“GAAP”). The restatement primarily related to three categories of transactions, for which SNCR improperly recognized revenue: (1) transactions for which there was not persuasive evidence of an arrangement; (2) acquisitions/divestitures in which SNCR recognized revenue on license agreement(s) instead of combining those purported amounts with the purchase or sales prices; and (3) license/hosting transactions, in which SNCR converted prior multi-term software- as-a-service (“SaaS”) agreements into perpetual license agreements, and improperly recognized the revenue upfront, instead of recognizing it ratably over the term of the arrangements.

**[model-visible source]** `Evidence ID: ev_case_sncr_aaer4302_sncr_aaer_sum3`
- Document: AAER order — dated 2022-06-07
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- Where: page 2 of 13; order paragraph ≈3 (approximate; check the page)
- Find via Ctrl+F: search the source for: “Certain instances of SNCR’s improper accounting were the result…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> Certain instances of SNCR’s improper accounting were the result of misconduct by certain of SNCR’s senior executives and other employees.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_sncr_aaer4302_sncr_aaer_viol`
- Document: AAER order — dated 2022-06-07
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- Where: page 10 of 13; order paragraph ≈45 (approximate; check the page)
- Find via Ctrl+F: search the source for: “As a result of conduct related to certain of…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> As a result of conduct related to certain of the transactions described above, SNCR violated Section 10(b) of the Exchange Act and Rules 10b-5(a) and 10b-5(c) thereunder, which prohibit fraudulent conduct in connection with the purchase or sale of securities.

### 3. Your Independent Blind Answers (fill in `review_sheet_blind_kappa_subset.csv`)

- **`input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can a careful analyst reach the answer from Section 1 (model-visible input) alone?
- **`task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item cleanly belong in this task?
- **`reviewer_label`**: Your independent answer (one of the 5 exact Task 3 UPPER_SNAKE_CASE categories).
- **`reviewer_explanation`**: 1–2 concise sentences naming the mechanism/driver.
- **`supporting_evidence_ids`**: Evidence ID(s) from Section 2 that justify your label.
- **`reviewer_comment`**: Guideline rule ID(s) applied (and any runner-up category).

---
## <a id='ex_case_tupperwa_aaer4343_t3'></a>Item 14 of 20 — Tupperware Brands Corporation: Task 3 (fraud pattern)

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

### 3. Your Independent Blind Answers (fill in `review_sheet_blind_kappa_subset.csv`)

- **`input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can a careful analyst reach the answer from Section 1 (model-visible input) alone?
- **`task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item cleanly belong in this task?
- **`reviewer_label`**: Your independent answer (one of the 5 exact Task 3 UPPER_SNAKE_CASE categories).
- **`reviewer_explanation`**: 1–2 concise sentences naming the mechanism/driver.
- **`supporting_evidence_ids`**: Evidence ID(s) from Section 2 that justify your label.
- **`reviewer_comment`**: Guideline rule ID(s) applied (and any runner-up category).

---
## <a id='ex_case_borgwarn_aaer4164_t3'></a>Item 15 of 20 — BORGWARNER INC: Task 3 (fraud pattern)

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

### 3. Your Independent Blind Answers (fill in `review_sheet_blind_kappa_subset.csv`)

- **`input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can a careful analyst reach the answer from Section 1 (model-visible input) alone?
- **`task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item cleanly belong in this task?
- **`reviewer_label`**: Your independent answer (one of the 5 exact Task 3 UPPER_SNAKE_CASE categories).
- **`reviewer_explanation`**: 1–2 concise sentences naming the mechanism/driver.
- **`supporting_evidence_ids`**: Evidence ID(s) from Section 2 that justify your label.
- **`reviewer_comment`**: Guideline rule ID(s) applied (and any runner-up category).

---
## <a id='ex_case_mat_aaer4355_t3'></a>Item 16 of 20 — Mattel, Inc.: Task 3 (fraud pattern)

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

> The audit committee’s investigation concluded that there were material misstatements in the tax-related valuation allowance for Q3 2017, which was understated by $109 million, and in the tax expense for Q4 2017, which was overstated by $109 million. The valuation allowance was understated in Q3 because Mattel’s Thomas the Tank Engine asset (“Thomas”) was erroneously treated for purposes of the valuation allowance calculation as a definite-lived asset that should be amortized, whereas at the time it was classified as an indefinite-lived asset on Mattel’s balance sheet.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_mat_aaer4355_mat_aaer_para2`
- Document: AAER order — dated 2022-10-21
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where: page 2 of 8; order paragraph ≈2 (approximate; check the page)
- Find via Ctrl+F: search the source for: “Because the Q3 understatement and Q4 overstatement self-corrected the…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> Because the Q3 understatement and Q4 overstatement self-corrected the error for the fiscal year ended December 31, 2017, the FYE 2017 financial statements did not need to be restated. Mattel’s Form 10-K/A, filed on November 12, 2019, disclosed that the Q3 and Q4 financials were materially misstated and that, as a result of the $109 million misstatement, Mattel’s Q3 2017 provision for income taxes was understated by 14%, and net loss and net loss per share were understated by 15%. Additionally, Mattel’s Q4 2017 provision for income taxes was overstated by 62%, and net loss and net loss per share were overstated by 63% for that period.

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_mat_aaer4355_mat_aaer_nofraud`
- Document: AAER order — dated 2022-10-21
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where: page 2 of 8; order paragraph ≈1 (approximate; check the page)
- Find via Ctrl+F: search the source for: “The audit committee did not find that management had…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> The audit committee did not find that management had engaged in fraud.

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_mat_aaer4355_mat_aaer_ceo`
- Document: AAER order — dated 2022-10-21
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where: page 4 of 8; order paragraph ≈8 (approximate; check the page)
- Find via Ctrl+F: search the source for: “Mattel’s CFO did not inform Mattel’s CEO of the…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> Mattel’s CFO did not inform Mattel’s CEO of the $109 million error.

### 3. Your Independent Blind Answers (fill in `review_sheet_blind_kappa_subset.csv`)

- **`input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can a careful analyst reach the answer from Section 1 (model-visible input) alone?
- **`task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item cleanly belong in this task?
- **`reviewer_label`**: Your independent answer (one of the 5 exact Task 3 UPPER_SNAKE_CASE categories).
- **`reviewer_explanation`**: 1–2 concise sentences naming the mechanism/driver.
- **`supporting_evidence_ids`**: Evidence ID(s) from Section 2 that justify your label.
- **`reviewer_comment`**: Guideline rule ID(s) applied (and any runner-up category).

---
## <a id='ex_case_interfac_aaer4175_t3'></a>Item 17 of 20 — INTERFACE INC: Task 3 (fraud pattern)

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

> 1. From the second quarter of 2015 through the second quarter of 2016, Interface, a
> global designer and manufacturer of modular carpet, reported earnings per share (“EPS”) that did

**[model-visible source]** `Evidence ID: ev_case_interfac_aaer4175_t3_1`
- Document: AAER order / release — dated 2020-09-28
- SEC URL: https://www.sec.gov/files/litigation/admin/2020/33-10854.pdf
- Where: page 3 of 17; order paragraph ≈1 (approximate; check the page)
- Find via Ctrl+F: search the source for: “2. The adjustments and misstatements were also material to…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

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

### 3. Your Independent Blind Answers (fill in `review_sheet_blind_kappa_subset.csv`)

- **`input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can a careful analyst reach the answer from Section 1 (model-visible input) alone?
- **`task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item cleanly belong in this task?
- **`reviewer_label`**: Your independent answer (one of the 5 exact Task 3 UPPER_SNAKE_CASE categories).
- **`reviewer_explanation`**: 1–2 concise sentences naming the mechanism/driver.
- **`supporting_evidence_ids`**: Evidence ID(s) from Section 2 that justify your label.
- **`reviewer_comment`**: Guideline rule ID(s) applied (and any runner-up category).

---
## <a id='ex_case_fifththi_aaer3514_t3'></a>Item 18 of 20 — FIFTH THIRD BANCORP: Task 3 (fraud pattern)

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

### 3. Your Independent Blind Answers (fill in `review_sheet_blind_kappa_subset.csv`)

- **`input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can a careful analyst reach the answer from Section 1 (model-visible input) alone?
- **`task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item cleanly belong in this task?
- **`reviewer_label`**: Your independent answer (one of the 5 exact Task 3 UPPER_SNAKE_CASE categories).
- **`reviewer_explanation`**: 1–2 concise sentences naming the mechanism/driver.
- **`supporting_evidence_ids`**: Evidence ID(s) from Section 2 that justify your label.
- **`reviewer_comment`**: Guideline rule ID(s) applied (and any runner-up category).

---
## <a id='ex_case_cmp_aaer4340_t3'></a>Item 19 of 20 — Compass Minerals International, Inc.: Task 3 (fraud pattern)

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

> This case involves various disclosure violations by Compass Minerals. From 2017 to 2018, Compass made repeated misrepresentations about its plans to reduce costs and about the production levels at its Goderich salt mine.

**[model-visible source]** `Evidence ID: ev_case_cmp_aaer4340_cmp_b`
- Document: AAER order — dated 2022-09-23
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where: page 2 of 17; order paragraph ≈3 (approximate; check the page)
- Find via Ctrl+F: search the source for: “In 2017, Compass told investors this upgrade was “progressing…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> In 2017, Compass told investors this upgrade was “progressing on plan” and that it would generate $30 million in annual savings for the company beginning in 2018—equivalent to about a 17% increase in the company’s operating income. These statements were materially misleading.

**[model-visible source]** `Evidence ID: ev_case_cmp_aaer4340_cmp_c`
- Document: AAER order — dated 2022-09-23
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where: page 2 of 17; order paragraph ≈4 (approximate; check the page)
- Find via Ctrl+F: search the source for: “In early 2018, Compass told investors the upgrade had…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> In early 2018, Compass told investors the upgrade had already saved the company $5 million in 2017. This was not true. While the upgrade had reduced certain expenses by about $1 million, overall in 2017, the upgrade had instead increased costs that year.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_cmp_aaer4340_cmp_alt`
- Document: AAER order — dated 2022-09-23
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where: page 3 of 17; order paragraph ≈6 (approximate; check the page)
- Find via Ctrl+F: search the source for: “In addition to these violations involving Goderich, from the…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> In addition to these violations involving Goderich, from the fourth quarter of 2017 to the first quarter of 2022, Compass failed to adequately assess

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_cmp_aaer4340_cmp_interim`
- Document: AAER order — dated 2022-09-23
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where: page 11 of 17; order paragraph ≈44 (approximate; check the page)
- Find via Ctrl+F: search the source for: “In addition to the disclosure issues described above, Compass…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> In addition to the disclosure issues described above, Compass materially misstated its interim financial results by using a salt interim inventory accounting methodology that did not comply with GAAP. In July 2021, the company determined that, from at least 2005 through the third quarter of 2021, it had improperly valued its salt inventory at interim periods using forecasted cost per ton rather than actual costs as required by GAAP.19 The error had a material impact on certain interim periods but did not affect Compass’s annual financial results.

**[annotation evidence (hidden from model)]** `Evidence ID: ev_case_cmp_aaer4340_cmp_restated`
- Document: AAER order — dated 2022-09-23
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where: page 11 of 17; order paragraph ≈45 (approximate; check the page)
- Find via Ctrl+F: search the source for: “Compass subsequently restated its quarterly segment results for the…”
- Automated quote check: `verified_normalized` (confirms substring exists; does NOT prove label!)

> Compass subsequently restated its quarterly segment results for the first quarter of 2019 through the first quarter of 2021.

### 3. Your Independent Blind Answers (fill in `review_sheet_blind_kappa_subset.csv`)

- **`input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can a careful analyst reach the answer from Section 1 (model-visible input) alone?
- **`task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item cleanly belong in this task?
- **`reviewer_label`**: Your independent answer (one of the 5 exact Task 3 UPPER_SNAKE_CASE categories).
- **`reviewer_explanation`**: 1–2 concise sentences naming the mechanism/driver.
- **`supporting_evidence_ids`**: Evidence ID(s) from Section 2 that justify your label.
- **`reviewer_comment`**: Guideline rule ID(s) applied (and any runner-up category).

---
## <a id='ex_case_newellbr_aaer4469_t3'></a>Item 20 of 20 — NEWELL BRANDS INC.: Task 3 (fraud pattern)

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

### 3. Your Independent Blind Answers (fill in `review_sheet_blind_kappa_subset.csv`)

- **`input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can a careful analyst reach the answer from Section 1 (model-visible input) alone?
- **`task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item cleanly belong in this task?
- **`reviewer_label`**: Your independent answer (one of the 5 exact Task 3 UPPER_SNAKE_CASE categories).
- **`reviewer_explanation`**: 1–2 concise sentences naming the mechanism/driver.
- **`supporting_evidence_ids`**: Evidence ID(s) from Section 2 that justify your label.
- **`reviewer_comment`**: Guideline rule ID(s) applied (and any runner-up category).

