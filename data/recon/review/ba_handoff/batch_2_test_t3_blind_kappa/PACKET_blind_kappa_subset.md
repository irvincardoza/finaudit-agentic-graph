# Batch 2 (Test Pool Task 3) — BLIND Inter-Annotator Agreement Packet (18 items)

> **UNREVIEWED.** Stratified ~26% blind subset across the 68 issuer-disjoint Task 3 test items. Complete BEFORE opening Part 1 / Part 2 adjudication packets. All AI-proposed drafts are unreviewed and may be wrong. A human reviewer's independent decision is required for every example.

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

1. [ex_case_apexglob_aaer4199_t3](#ex_case_apexglob_aaer4199_t3) — **Apex Global Brands Inc.** (Task 3 (fraud pattern))
2. [ex_case_mercanti_aaer3493_t3](#ex_case_mercanti_aaer3493_t3) — **Mercantile Bancorp, Inc.** (Task 3 (fraud pattern))
3. [ex_case_overseas_aaer3855_t3](#ex_case_overseas_aaer3855_t3) — **Overseas Shipholding Group, Inc.** (Task 3 (fraud pattern))
4. [ex_case_adtinc_aaer4009_t3](#ex_case_adtinc_aaer4009_t3) — **ADT Inc.** (Task 3 (fraud pattern))
5. [ex_case_codiagno_aaer4428_t3](#ex_case_codiagno_aaer4428_t3) — **Co-Diagnostics, Inc.** (Task 3 (fraud pattern))
6. [ex_case_hffoodsg_aaer4506_t3](#ex_case_hffoodsg_aaer4506_t3) — **HF Foods Group Inc.** (Task 3 (fraud pattern))
7. [ex_case_lordstow_aaer4490_t3](#ex_case_lordstow_aaer4490_t3) — **Lordstown Motors Corp.** (Task 3 (fraud pattern))
8. [ex_case_anchorba_aaer3475_t3](#ex_case_anchorba_aaer3475_t3) — **Anchor Bancorp Wisconsin, Inc.** (Task 3 (fraud pattern))
9. [ex_case_futurefi_aaer4425_t3](#ex_case_futurefi_aaer4425_t3) — **Future FinTech Group Inc.** (Task 3 (fraud pattern))
10. [ex_case_kcapfina_aaer3995_t3](#ex_case_kcapfina_aaer3995_t3) — **KCAP Financial, Inc.** (Task 3 (fraud pattern))
11. [ex_case_parknati_aaer3804_t3](#ex_case_parknati_aaer3804_t3) — **Park National Corporation** (Task 3 (fraud pattern))
12. [ex_case_steinmar_aaer3704_t3](#ex_case_steinmar_aaer3704_t3) — **Stein Mart, Inc.** (Task 3 (fraud pattern))
13. [ex_case_amyris_aaer4264_t3](#ex_case_amyris_aaer4264_t3) — **AMYRIS, INC.** (Task 3 (fraud pattern))
14. [ex_case_cpiaeros_aaer4510_t3](#ex_case_cpiaeros_aaer4510_t3) — **CPI AEROSTRUCTURES INC** (Task 3 (fraud pattern))
15. [ex_case_evoquawa_aaer4390_t3](#ex_case_evoquawa_aaer4390_t3) — **Evoqua Water Technologies Corp.** (Task 3 (fraud pattern))
16. [ex_case_manitexi_aaer4177_t3](#ex_case_manitexi_aaer4177_t3) — **Manitex International, Inc.** (Task 3 (fraud pattern))
17. [ex_case_pareteum_aaer4247_t3](#ex_case_pareteum_aaer4247_t3) — **PARETEUM Corp** (Task 3 (fraud pattern))
18. [ex_case_sabasoft_aaer3583_t3](#ex_case_sabasoft_aaer3583_t3) — **Saba Software, Inc., Patrick Farrell** (Task 3 (fraud pattern))

---
## <a id='ex_case_apexglob_aaer4199_t3'></a>Item 1 of 18 — Apex Global Brands Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_apexglob_aaer4199_t3`
- **Case / Issuer:** Apex Global Brands Inc. (CIK `n/a`)
- **SEC Release:** AAER-4199 (2020-12-17) — https://www.sec.gov/files/litigation/admin/2020/33-10907.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This proceeding concerns material misstatements by Apex Global Brands Inc.2 (“Apex” or “the Company”) regarding its primary asset and only revenue source, trademarks held by the company. From at least January 2017 to April 2018 Apex materially overstated its financial statement by failing to timely recognize impairments of its trademarks. During the time of overstatement, Apex’s trademarks provided the company’s sole source of revenue of approximately $29 million to $35 million. By January 2017, three of Apex’s trademarks were impaired, but impairment charges were not recognized until February 3, 2018 when it impaired these three trademarks for a total of $34.5 million. 2. Apex’s misstatements were due to inappropriate quarterly and annual impairment assessment of the trademarks, while the Company was experiencing a series of significant setbacks in its business and industry environment, licensing business, and market valuation. Apex performed only limited qualitative impairment assessments that failed to appropriately take into account negative information indicating that the trademarks were more likely than not impaired. Such an indication would have required a quantitative assessment of value, which Apex did not perform. Apex was also aware as early as August 2016 that the values of certain of Apex’s trademarks were more likely than not materially lower than the carrying values on the Company’s books. 3. In Apex’s fiscal year 2017 annual report and three subsequent quarterly reports, the Company misreported to investors, including in an offering, significantly inflated values for its trademarks. This information was material. Investors would reasonably expect to know if a company’s major asset and revenue source was materially impaired. As a result, Apex violated the antifraud Sections 17(a)(2) and 17(a)(3) of the Securities Act. In addition, Apex violated the reporting, internal accounting controls and books and records provisions of the Exchange Act.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_apexglob_aaer4199_t3_0`
- Document: AAER order / release — dated 2020-12-17
- SEC URL: https://www.sec.gov/files/litigation/admin/2020/33-10907.pdf
- Where: page 2 of 8
- Find via Ctrl+F: search the source for: “1. This proceeding concerns material misstatements by Apex Global…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> 1. This proceeding concerns material misstatements by Apex Global Brands Inc.2
> (“Apex” or “the Company”) regarding its primary asset and only revenue source, trademarks
> held by the company.  From at least January 2017 to April 2018 Apex materially overstated its
> financial statement by failing to timely recognize impairments of its trademarks. During the time
> of overstatement, Apex’s trademarks provided the company’s sole source of revenue of
> approximately $29 million to $35 million. By January 2017, three of Apex’s trademarks were
> impaired, but impairment charges were not recognized until February 3, 2018 when it impaired
> these three trademarks for a total of $34.5 million.
> 
> 2. Apex’s misstatements were due to inappropriate quarterly and annual impairment
> assessment of the trademarks, while the Company was experiencing a series of significant
> setbacks in its business and industry environment, licensing business, and market valuation.
> Apex performed only limited qualitative impairment assessments that failed to appropriately take
> into account negative information indicating that the trademarks were more likely than not
> impaired.  Such an indication would have required a quantitative assessment of value, which
> Apex did not perform.  Apex was also aware as early as August 2016 that the values of certain of
> Apex’s trademarks were more likely than not materially lower than the carrying values on the
> Company’s books.
> 
> 3. In Apex’s fiscal year 2017 annual report and three subsequent quarterly reports, the
> Company misreported to investors, including in an offering, significantly inflated values for its
> trademarks.  This information was material.  Investors would reasonably expect to know if a
> company’s major asset and revenue source was materially impaired.  As a result, Apex violated the
> antifraud Sections 17(a)(2) and 17(a)(3) of the Securities Act.  In addition, Apex violated the
> reporting, internal accounting controls and books and records provisions of the Exchange Act.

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
## <a id='ex_case_mercanti_aaer3493_t3'></a>Item 2 of 18 — Mercantile Bancorp, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_mercanti_aaer3493_t3`
- **Case / Issuer:** Mercantile Bancorp, Inc. (CIK `n/a`)
- **SEC Release:** AAER-3493 (2013-09-26) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22817
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
On September 24, 2013, the Securities and Exchange Commission charged two former bank executives at Illinois-based Mercantile Bancorp with failing to recognize in financial statements a probable loss on one of the bank's largest troubled loans. Former CEO Ted Awerkamp of Amarillo, Texas, and former CFO Michael McGrath of Quincy, Ill., agreed to settle the SEC's charges by paying penalties of $100,000 each and being barred from acting as an officer or director of a publicly traded company. The SEC alleges that prior to the end of the third quarter in 2010, Awerkamp knew that the borrower in a shared national credit loan for a large residential real estate development to be built in Colorado Springs was unwilling or unable to contribute the necessary funds to complete the project, which served as collateral for the loan. He also knew that the collateral had declined significantly in value. After the third quarter but still weeks before the bank's quarterly report was filed, Awerkamp and McGrath also learned that the borrower missed a loan payment and declared bankruptcy. Based on these and other events, U.S. accounting rules required Mercantile to recognize a $5.28 million loan loss in its third quarter financial statements, yet the bank failed to do so. According to the SEC's complaint, the failure to report the loan loss caused Mercantile to falsely state that its main subsidiary bank had met certain capital ratio thresholds required by the Federal Deposit Insurance Corporation (FDIC). Mercantile also understated its net loss for the quarter and the nine months ending September 30. The bank reported those figures as $7.5 million and $11 million when they were actually at least $12.78 million and $16.28 million. Mercantile also falsely stated that its main subsidiary bank had a net income of $1.8 million for first nine months of 2010 when it actually had a net loss of at least $3.48 million during that period. The SEC's complaint charges Mercantile with violations of Section 17(a)(3) of the Securities Act of 1933 and Sections 10(b), 13(a), 13(b)(2)(A) and 13(b)(2)(B) of the Securities Exchange Act of 1934 and Rules 10b-5, 12b-20, 13a-11 and 13a-13. Awerkamp is charged with violations of Section 17(a)(3) of the Securities Act and Sections 10(b) and 13(b)(5) of the Exchange Act and Rules 10b-5, 13a-14, 13b2-1 and 13b2-2. He also is charged with aiding and abetting violations of Sections 13(a) and 13(b)(2)(A) of the Exchange Act and Rules 12b-20, 13a-11 and 13a-13. McGrath is charged with violations of Section 17(a)(3) of the Securities Act and Sections 10(b) and 13(b)(5) of the Exchange Act and Rules 10b-5, 13a-14, 13b2-1 and 13b2-2. He also is charged with aiding and abetting violations of Sections 13(a), 13(b)(2)(A) and 13(b)(2)(B) of the Exchange Act and Rules 12b-20 and 13a-13.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_mercanti_aaer3493_t3_0`
- Document: AAER order / release — dated 2013-09-26
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22817
- Where: page n/a
- Find via Ctrl+F: search the source for: “On September 24, 2013, the Securities and Exchange Commission…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> On September 24, 2013, the Securities and Exchange Commission charged two former bank executives at Illinois-based Mercantile Bancorp with failing to recognize in financial statements a probable loss on one of the bank's largest troubled loans. Former CEO Ted Awerkamp of Amarillo, Texas, and former CFO Michael McGrath of Quincy, Ill., agreed to settle the SEC's charges by paying penalties of $100,000 each and being barred from acting as an officer or director of a publicly traded company.
> 
> The SEC alleges that prior to the end of the third quarter in 2010, Awerkamp knew that the borrower in a shared national credit loan for a large residential real estate development to be built in Colorado Springs was unwilling or unable to contribute the necessary funds to complete the project, which served as collateral for the loan. He also knew that the collateral had declined significantly in value. After the third quarter but still weeks before the bank's quarterly report was filed, Awerkamp and McGrath also learned that the borrower missed a loan payment and declared bankruptcy. Based on these and other events, U.S. accounting rules required Mercantile to recognize a $5.28 million loan loss in its third quarter financial statements, yet the bank failed to do so.
> 
> According to the SEC's complaint, the failure to report the loan loss caused Mercantile to falsely state that its main subsidiary bank had met certain capital ratio thresholds required by the Federal Deposit Insurance Corporation (FDIC). Mercantile also understated its net loss for the quarter and the nine months ending September 30. The bank reported those figures as $7.5 million and $11 million when they were actually at least $12.78 million and $16.28 million. Mercantile also falsely stated that its main subsidiary bank had a net income of $1.8 million for first nine months of 2010 when it actually had a net loss of at least $3.48 million during that period.
> 
> The SEC's complaint charges Mercantile with violations of Section 17(a)(3) of the Securities Act of 1933 and Sections 10(b), 13(a), 13(b)(2)(A) and 13(b)(2)(B) of the Securities Exchange Act of 1934 and Rules 10b-5, 12b-20, 13a-11 and 13a-13. Awerkamp is charged with violations of Section 17(a)(3) of the Securities Act and Sections 10(b) and 13(b)(5) of the Exchange Act and Rules 10b-5, 13a-14, 13b2-1 and 13b2-2. He also is charged with aiding and abetting violations of Sections 13(a) and 13(b)(2)(A) of the Exchange Act and Rules 12b-20, 13a-11 and 13a-13. McGrath is charged with violations of Section 17(a)(3) of the Securities Act and Sections 10(b) and 13(b)(5) of the Exchange Act and Rules 10b-5, 13a-14, 13b2-1 and 13b2-2. He also is charged with aiding and abetting violations of Sections 13(a), 13(b)(2)(A) and 13(b)(2)(B) of the Exchange Act and Rules 12b-20 and 13a-13.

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
## <a id='ex_case_overseas_aaer3855_t3'></a>Item 3 of 18 — Overseas Shipholding Group, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_overseas_aaer3855_t3`
- **Case / Issuer:** Overseas Shipholding Group, Inc. (CIK `n/a`)
- **SEC Release:** AAER-3855 (2017-01-23) — https://www.sec.gov/files/litigation/admin/2017/33-10286.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This matter concerns the failure of OSG to record material federal income tax liabilities in its financial statements from 2000 through the second quarter of 2012. The tax liabilities, reportable under Internal Revenue Code Section 956, which provides that when a “controlled foreign corporation” guarantees the debt of its U.S. parent company, the amounts borrowed by the parent are, in effect, “deemed dividends” and taxable to the parent. During the relevant period, OSG’s credit agreements contained a provision making its controlled foreign subsidiary, Overseas International Group, Inc. (“OIN”), and another subsidiary “jointly and severally” liable for OSG’s debt, thereby triggering Section 956 current tax liability for those amounts that OSG borrowed, and deferred tax liabilities for amounts not borrowed but available under the credit agreements. From 2000 to the second quarter of 2012, OSG failed to record and report these federal income tax liabilities in various annual and quarterly reports and earnings releases filed with the Commission. Certain of these nondisclosures constituted violations of Section 17(a)(2) and (3) of the Securities Act. 2. During the relevant period, OSG failed to recognize its tax liability despite significant indicia that the structure of its credit agreements, in effect, made OIN a guarantor and could trigger tax consequences, including tax memos from outside counsel and communications with the banks during the negotiation phase of the credit agreements. Despite these indicators, OSG failed to disclose the issue to its outside auditors and ascertain whether the credit agreements impacted its financial reporting. Moreover, OSG had inadequate internal accounting controls over its accounting for income taxes and had deficient controls over the impact of the credit agreements on its financial reporting process. 3. As a result of its misconduct, OSG restated its financial results for all annual reporting periods in fiscal years 2000 through 2011, as well as the results for the quarterly reporting periods in the first half of 2012. For example in 2000, by failing to record the deferred tax liability related to the prospective drawdowns under the first credit agreement to contain the “jointly and severally” language, OSG understated the deferred federal tax income tax liabilities in its financial statements by $122.5 million, or approximately 10% of its total liabilities. The failure to record the related income tax expense resulted in OSG recognizing a profit that year when it would have otherwise recognized a loss. By 2011 the cumulative failure to record the current and deferred income tax liabilities arising from the Section 956 issue resulted in an understatement of OSG’s income tax liabilities by approximately $512 million, or 17% of its total liabilities. Had OSG recorded the related income tax provision in that period, its net loss [...] 4. Myles Robert Itkin (“Itkin”), the chief financial officer (“CFO”) for OSG and its foreign subsidiary during the relevant period, who participated in the negotiation of and was the signator to OSG’s credit facilities, oversaw OSG’s financial reporting function, and became aware of significant red flags indicating tax consequences from the credit agreements, caused OSG’s Securities Act Section 17(a)(2) and (3) violations from 2011 through the second quarter of 2012 and caused the company’s reporting, books and records and internal accounting controls failures going back to 2009. Itkin also negligently misled OSG’s auditor by representing that OSG had not received any written tax advice concerning income tax issues and
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_overseas_aaer3855_t3_0`
- Document: AAER order / release — dated 2017-01-23
- SEC URL: https://www.sec.gov/files/litigation/admin/2017/33-10286.pdf
- Where: page 2 of 19
- Find via Ctrl+F: search the source for: “1. This matter concerns the failure of OSG to…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> 1. This matter concerns the failure of OSG to record material federal income tax
> liabilities in its financial statements from 2000 through the second quarter of 2012.  The tax
> liabilities, reportable under Internal Revenue Code Section 956, which provides that when a
> “controlled foreign corporation” guarantees the debt of its U.S. parent company, the amounts
> borrowed by the parent are, in effect, “deemed dividends” and taxable to the parent.  During the
> relevant period, OSG’s credit agreements contained a provision making its controlled foreign
> subsidiary, Overseas International Group, Inc. (“OIN”), and another subsidiary “jointly and
> severally” liable for OSG’s debt, thereby triggering Section 956 current tax liability for those
> amounts that OSG borrowed, and deferred tax liabilities for amounts not borrowed but available
> under the credit agreements.  From 2000 to the second quarter of 2012, OSG failed to record and
> report these federal income tax liabilities in various annual and quarterly reports and earnings
> releases filed with the Commission.  Certain of these nondisclosures constituted violations of
> Section 17(a)(2) and (3) of the Securities Act.
> 
> 2. During the relevant period, OSG failed to recognize its tax liability despite
> significant indicia that the structure of its credit agreements, in effect, made OIN a guarantor and
> could trigger tax consequences, including tax memos from outside counsel and communications
> with the banks during the negotiation phase of the credit agreements.  Despite these indicators,
> OSG failed to disclose the issue to its outside auditors and ascertain whether the credit
> agreements impacted its financial reporting.  Moreover, OSG had inadequate internal accounting
> controls over its accounting for income taxes and had deficient controls over the impact of the
> credit agreements on its financial reporting process.
> 
> 3. As a result of its misconduct, OSG restated its financial results for all annual
> reporting periods in fiscal years 2000 through 2011, as well as the results for the quarterly
> reporting periods in the first half of 2012.  For example in 2000, by failing to record the deferred
> tax liability related to the prospective drawdowns under the first credit agreement to contain the
> “jointly and severally” language, OSG understated the deferred federal tax income tax liabilities
> in its financial statements by $122.5 million, or approximately 10% of its total liabilities. The
> failure to record the related income tax expense resulted in OSG recognizing a profit that year
> when it would have otherwise recognized a loss. By 2011 the cumulative failure to record the
> current and deferred income tax liabilities arising from the Section 956 issue resulted in an
> understatement of OSG’s income tax liabilities by approximately $512 million, or 17% of its
> total liabilities. Had OSG recorded the related income tax provision in that period, its net loss

**[model-visible source]** `Evidence ID: ev_case_overseas_aaer3855_t3_1`
- Document: AAER order / release — dated 2017-01-23
- SEC URL: https://www.sec.gov/files/litigation/admin/2017/33-10286.pdf
- Where: page 3 of 19; order paragraph ≈3 (approximate; check the page)
- Find via Ctrl+F: search the source for: “4. Myles Robert Itkin (“Itkin”), the chief financial officer…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> 4.  Myles Robert Itkin (“Itkin”), the chief financial officer (“CFO”) for OSG and its
> foreign subsidiary during the relevant period, who participated in the negotiation of  and was the
> signator to OSG’s credit facilities, oversaw OSG’s financial reporting function, and became
> aware of significant red flags indicating tax consequences from the credit agreements, caused
> OSG’s Securities Act Section 17(a)(2) and (3) violations from 2011 through the second quarter
> of 2012 and caused the company’s reporting, books and records and internal accounting controls
> failures going back to 2009.  Itkin also negligently misled OSG’s auditor by representing that
> OSG had not received any written tax advice concerning income tax issues and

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
## <a id='ex_case_adtinc_aaer4009_t3'></a>Item 4 of 18 — ADT Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_adtinc_aaer4009_t3`
- **Case / Issuer:** ADT Inc. (CIK `0001703056`)
- **SEC Release:** AAER-4009 (2018-12-26) — https://www.sec.gov/files/litigation/admin/2018/34-84956.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
These proceedings arise out of ADT’s violations of Section 13(a) of the Exchange Act and Rule 13a-11 thereunder relating to disclosure requirements concerning non-GAAP financial 2 measures contained in Item 10(e)(1)(i)(A) of Regulation S-K.1 Specifically, ADT did not afford equal or greater prominence to comparable GAAP financial measures in two of its earnings releases containing non-GAAP financial measures – ADT’s Q4 2017 and Fiscal Year 2017 Earnings Release dated and furnished to the Commission on March 15, 2018 (the “FY 2017 Earnings Release”) and ADT’s Q1 2018 Earning Release dated and furnished to the Commission on May 9, 2018 (the “Q1 2018 Earnings Release”).
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_adtinc_aaer4009_t3_0`
- Document: AAER order / release — dated 2018-12-26
- SEC URL: https://www.sec.gov/files/litigation/admin/2018/34-84956.pdf
- Where: page 1 of 4
- Find via Ctrl+F: search the source for: “These proceedings arise out of ADT’s violations of Section…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> These proceedings arise out of ADT’s violations of Section 13(a) of the Exchange Act and
> Rule 13a-11 thereunder relating to disclosure requirements concerning non-GAAP financial 
> 
>  2
> measures contained in Item 10(e)(1)(i)(A) of Regulation S-K.1  Specifically, ADT did not afford
> equal or greater prominence to comparable GAAP financial measures in two of its earnings
> releases containing non-GAAP financial measures – ADT’s Q4 2017 and Fiscal Year 2017
> Earnings Release dated and furnished to the Commission on March 15, 2018 (the “FY 2017
> Earnings Release”) and ADT’s Q1 2018 Earning Release dated and furnished to the Commission
> on May 9, 2018 (the “Q1 2018 Earnings Release”).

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
## <a id='ex_case_codiagno_aaer4428_t3'></a>Item 5 of 18 — Co-Diagnostics, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_codiagno_aaer4428_t3`
- **Case / Issuer:** Co-Diagnostics, Inc. (CIK `0001692415`)
- **SEC Release:** AAER-4428 (2023-07-05) — https://www.sec.gov/files/litigation/admin/2023/33-11209.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. These proceedings concern Co-Diagnostics’s issuance of misleading press releases on February 6 and 10, 2020 concerning a screening test it had developed to detect the novel coronavirus, later named COVID-19 by the World Health Organization. Specifically, the press releases misleadingly suggested that the test could be used by consumers to detect COVID-19, when in fact, at that time, the test was intended for Research Use Only (“RUO”), which meant it could not be sold for clinical diagnostic purposes. 2. Co-Diagnostics offered and sold securities to investors after it issued the February 6 and 10, 2020 press releases. 3. In addition, Co-Diagnostics failed to disclose related party transactions involving the family members of the company’s Chief Executive Officer (“CEO”) and then-Chief Financial Officer (“CFO”), Secretary, and General Counsel in its annual reports for the fiscal years ended December 31, 2018, 2019, and 2020 and in its definitive proxy statements filed in 2019, 2020, and 2021. Co-Diagnostics also failed to keep accurate books and records and failed to have disclosure controls and procedures designed to ensure the company disclosed related party transactions as required. 4. Based on this conduct, and as described in further detail below, Co-Diagnostics violated Sections 17(a)(2) and 17(a)(3) of the Securities Act and Sections 13(a), 13(b)(2)(A), and 14(a) of the Exchange Act, and Rules 12b-20, 13a-1, 13a-15(a) and 14a-3 thereunder. Negligence is sufficient to establish a violation of Sections 17(a)(2) and 17(a)(3) of the Securities Act. Aaron v. SEC, 446 U.S. 680, 696-97 (1980). RESPONDENT 5. Co-Diagnostics, a Utah company with its principal executive offices in Salt Lake City, Utah, develops, manufactures, and sells reagents used for diagnostic tests, as well as polymerase chain reaction (“PCR”) test kits used for diagnostic and research purposes. Co-Diagnostics’s common stock is registered under Section 12(b) of the Exchange Act and trades on the Nasdaq under the ticker “CODX.” OTHER RELEVANT INDIVIDUALS 6. Dwight H. Egan (“Egan”)
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_codiagno_aaer4428_t3_0`
- Document: AAER order / release — dated 2023-07-05
- SEC URL: https://www.sec.gov/files/litigation/admin/2023/33-11209.pdf
- Where: page 2 of 9
- Find via Ctrl+F: search the source for: “1. These proceedings concern Co-Diagnostics’s issuance of misleading press…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> 1. These proceedings concern Co-Diagnostics’s issuance of misleading press releases
> on February 6 and 10, 2020 concerning a screening test it had developed to detect the novel
> coronavirus, later named COVID-19 by the World Health Organization.  Specifically, the press
> releases misleadingly suggested that the test could be used by consumers to detect COVID-19,
> when in fact, at that time, the test was intended for Research Use Only (“RUO”), which meant it
> could not be sold for clinical diagnostic purposes.
> 2. Co-Diagnostics offered and sold securities to investors after it issued the February 6
> and 10, 2020 press releases.
> 3. In addition, Co-Diagnostics failed to disclose related party transactions involving
> the family members of the company’s Chief Executive Officer (“CEO”) and then-Chief Financial
> Officer (“CFO”), Secretary, and General Counsel in its annual reports for the fiscal years ended
> December 31, 2018, 2019, and 2020 and in its definitive proxy statements filed in 2019, 2020, and
> 2021.  Co-Diagnostics also failed to keep accurate books and records and failed to have disclosure
> controls and procedures designed to ensure the company disclosed related party transactions as
> required.
> 4. Based on this conduct, and as described in further detail below, Co-Diagnostics
> violated Sections 17(a)(2) and 17(a)(3) of the Securities Act and Sections 13(a), 13(b)(2)(A), and
> 14(a) of the Exchange Act, and Rules 12b-20, 13a-1, 13a-15(a) and 14a-3 thereunder.  Negligence
> is sufficient to establish a violation of Sections 17(a)(2) and 17(a)(3) of the Securities Act.  Aaron
> v. SEC, 446 U.S. 680, 696-97 (1980).
> RESPONDENT
> 5. Co-Diagnostics, a Utah company with its principal executive offices in Salt Lake
> City, Utah, develops, manufactures, and sells reagents used for diagnostic tests, as well as
> polymerase chain reaction (“PCR”) test kits used for diagnostic and research purposes.
> Co-Diagnostics’s common stock is registered under Section 12(b) of the Exchange Act and trades
> on the Nasdaq under the ticker “CODX.”
> OTHER RELEVANT INDIVIDUALS
> 6. Dwight H. Egan (“Egan”)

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
## <a id='ex_case_hffoodsg_aaer4506_t3'></a>Item 6 of 18 — HF Foods Group Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_hffoodsg_aaer4506_t3`
- **Case / Issuer:** HF Foods Group Inc. (CIK `0001680873`)
- **SEC Release:** AAER-4506 (2024-06-06) — https://www.sec.gov/files/litigation/admin/2024/33-11289.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. These proceedings concern violations of the antifraud and other provisions of the federal securities laws by Respondent HF Foods, a Nevada-based food service distributor to Asian restaurants in the United States, resulting from materially false and misleading disclosures and other fraudulent conduct implemented by its former Chairman and CEO Zhou Min Ni and former CFO Jian Ming “Jonathan” Ni. 2. From August 2018 through 2020, Zhou Min Ni, with the assistance of Jonathan Ni, misappropriated approximately $3.4 million from HF Foods, through related party transactions and otherwise, for the benefit of himself and his family, including to purchase and maintain a stable of luxury vehicles for the personal use of Zhou Min Ni and his family. Additionally, in anticipation of a 2018 reverse merger between a predecessor entity to HF Foods and a special purpose acquisition company (“SPAC”), Zhou Min Ni and Jonathan Ni schemed to remove $7.4 million of liabilities from the predecessor company’s books by creating a fictitious line of credit in the name of a purported supplier to conceal future repayments on the liabilities. After the reverse merger, pursuant to which HF Foods became a public company, HF Foods converted the line of credit into promissory notes to continue concealing the fraudulent conduct. 3. As a result of the above misconduct, from 2018 to 2020, HF Foods’s public filings contained both materially inaccurate financial statements and other false and misleading statements, including materially false statements regarding related party transactions and executive compensation. Zhou Min Ni, as Chairman and CEO of HF Foods, and Jonathan Ni, as CFO of HF Foods, reviewed and signed filings by HF Foods containing materially false and misleading statements. 4. In 2023, after an internal investigation conducted by a Special Investigation Committee of the Board of Directors (“SIC”), HF Foods announced a restatement of financial statements for fiscal years 2019 and 2020. The company further announced that it had determined, based on factual findings made by the SIC, among other things: certain advances to related parties, including payments for luxury cars, did not occur in the normal course of business, and certain payments should have been counted as compensation for the CEO; the purported supplier to which HF Foods extended a line of credit was not a supplier to HF Foods and there is no evidence that funds from the line of credit were provided to the purported supplier (contrary to what had been represented to the public); and payments to another related party were not commensurate with the services provided.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_hffoodsg_aaer4506_t3_0`
- Document: AAER order / release — dated 2024-06-06
- SEC URL: https://www.sec.gov/files/litigation/admin/2024/33-11289.pdf
- Where: page 2 of 11
- Find via Ctrl+F: search the source for: “1. These proceedings concern violations of the antifraud and…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> 1. These proceedings concern violations of the antifraud and other provisions of the
> federal securities laws by Respondent HF Foods, a Nevada-based food service distributor to Asian
> restaurants in the United States, resulting from materially false and misleading disclosures and
> other fraudulent conduct implemented by its former Chairman and CEO Zhou Min Ni and former
> CFO Jian Ming “Jonathan” Ni.
> 
> 2. From August 2018 through 2020, Zhou Min Ni, with the assistance of Jonathan Ni,
> misappropriated approximately $3.4 million from HF Foods, through related party transactions and
> otherwise, for the benefit of himself and his family, including to purchase and maintain a stable of
> luxury vehicles for the personal use of Zhou Min Ni and his family.  Additionally, in anticipation
> of a 2018 reverse merger between a predecessor entity to HF Foods and a special purpose
> acquisition company (“SPAC”), Zhou Min Ni and Jonathan Ni schemed to remove $7.4 million of
> liabilities from the predecessor company’s books by creating a fictitious line of credit in the name
> of a purported supplier to conceal future repayments on the liabilities.  After the reverse merger,
> pursuant to which HF Foods became a public company, HF Foods converted the line of credit into
> promissory notes to continue concealing the fraudulent conduct.
> 
> 3. As a result of the above misconduct, from 2018 to 2020, HF Foods’s public filings
> contained both materially inaccurate financial statements and other false and misleading
> statements, including materially false statements regarding related party transactions and executive
> compensation. Zhou Min Ni, as Chairman and CEO of HF Foods, and Jonathan Ni, as CFO of HF
> Foods, reviewed and signed filings by HF Foods containing materially false and misleading
> statements.
> 
> 4. In 2023, after an internal investigation conducted by a Special Investigation
> Committee of the Board of Directors (“SIC”), HF Foods announced a restatement of financial
> statements for fiscal years 2019 and 2020. The company further announced that it had determined,
> based on factual findings made by the SIC, among other things: certain advances to related parties,
> including payments for luxury cars, did not occur in the normal course of business, and certain
> payments should have been counted as compensation for the CEO; the purported supplier to which
> HF Foods extended a line of credit was not a supplier to HF Foods and there is no evidence that
> funds from the line of credit were provided to the purported supplier (contrary to what had been
> represented to the public); and payments to another related party were not commensurate with the
> services provided.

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
## <a id='ex_case_lordstow_aaer4490_t3'></a>Item 7 of 18 — Lordstown Motors Corp.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_lordstow_aaer4490_t3`
- **Case / Issuer:** Lordstown Motors Corp. (CIK `n/a`)
- **SEC Release:** AAER-4490 (2024-02-29) — https://www.sec.gov/files/litigation/admin/2024/33-11274.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
SUMMARY These proceedings arise from misrepresentations by Lordstown and its former Chairman and CEO, Steve Burns, about the company’s plans to develop the first full-size electric pickup truck called the Endurance during and after the process of taking the company public. Lordstown, founded by Burns in 2019, became publicly traded in October 2020 through a merger with a special purpose acquisition company (“SPAC”) called DiamondPeak Holdings Corporation (“DiamondPeak”). During and after the merger, which raised approximately $675 million from investors, Lordstown and Burns made materially false and misleading statements about Lordstown’s business in SEC filings and other public statements. These statements told investors that Lordstown would be first-to-market with a viable electric pickup truck targeted for the commercial fleet market, and Lordstown already had an established base of customer demand evidenced by tens of thousands of “pre-orders” from commercial fleet customers. Knowing that this first-mover advantage would be critical to the company’s success, Lordstown and Burns misrepresented the true nature of the pre-orders for the truck, whether Lordstown had access to the key parts it needed to make the truck, and when the company would be able to deliver the truck to customers. Lordstown also filed financial statements audited by a purportedly independent accounting firm when that firm was not in fact independent under the relevant audit standards. As a private company, in early 2020, Lordstown engaged Clark Schaefer Hackett & Co., (“CSH”) to audit its 2019 financial statements under Generally Accepted Auditing Standards (“GAAS”), and to provide non-audit services by assisting management in preparing the financial statements and performing bookkeeping services. Later in the year, CSH audited the same 2019 financials under Public Company Accounting Oversight Board (“PCAOB”) standards. CSH violated SEC rules and independence standards by auditing the financial statements while providing prohibited bookkeeping services to Lordstown during the same audit and professional engagement period. In connection with the above material misstatements and omissions, and failure to file financial statements audited by an independent auditor, Lordstown violated Sections 17(a)(2) and 17(a)(3) of the Securities Act, Sections 13(a) and 14(a) of the Exchange Act and Rules 12b-20, 13a-11, and 14a-3 thereunder.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_lordstow_aaer4490_t3_0`
- Document: AAER order / release — dated 2024-02-29
- SEC URL: https://www.sec.gov/files/litigation/admin/2024/33-11274.pdf
- Where: page 2 of 14
- Find via Ctrl+F: search the source for: “SUMMARY These proceedings arise from misrepresentations by Lordstown and…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> SUMMARY
> 
>  These proceedings arise from misrepresentations by Lordstown and its former Chairman
> and CEO, Steve Burns, about the company’s plans to develop the first full-size electric pickup
> truck called the Endurance during and after the process of taking the company public.
> Lordstown, founded by Burns in 2019, became publicly traded in October 2020 through a merger
> with a special purpose acquisition company (“SPAC”) called DiamondPeak Holdings
> Corporation (“DiamondPeak”). During and after the merger, which raised approximately $675
> million from investors, Lordstown and Burns made materially false and misleading statements
> about Lordstown’s business in SEC filings and other public statements. These statements told
> investors that Lordstown would be first-to-market with a viable electric pickup truck targeted for
> the commercial fleet market, and Lordstown already had an established base of customer demand
> evidenced by tens of thousands of “pre-orders” from commercial fleet customers. Knowing that
> this first-mover advantage would be critical to the company’s success, Lordstown and Burns
> misrepresented the true nature of the pre-orders for the truck, whether Lordstown had access to
> the key parts it needed to make the truck, and when the company would be able to deliver the
> truck to customers.
> 
> Lordstown also filed financial statements audited by a purportedly independent
> accounting firm when that firm was not in fact independent under the relevant audit standards.
> As a private company, in early 2020, Lordstown engaged Clark Schaefer Hackett & Co.,
> (“CSH”) to audit its 2019 financial statements under Generally Accepted Auditing Standards
> (“GAAS”), and to provide non-audit services by assisting management in preparing the financial
> statements and performing bookkeeping services. Later in the year, CSH audited the same 2019
> financials under Public Company Accounting Oversight Board (“PCAOB”) standards. CSH
> violated SEC rules and independence standards by auditing the financial statements while
> providing prohibited bookkeeping services to Lordstown during the same audit and professional
> engagement period.
> 
> In connection with the above material misstatements and omissions, and failure to file
> financial statements audited by an independent auditor, Lordstown violated Sections 17(a)(2) and
> 17(a)(3) of the Securities Act, Sections 13(a) and 14(a) of the Exchange Act and Rules 12b-20,
> 13a-11, and 14a-3 thereunder.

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
## <a id='ex_case_anchorba_aaer3475_t3'></a>Item 8 of 18 — Anchor Bancorp Wisconsin, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_anchorba_aaer3475_t3`
- **Case / Issuer:** Anchor Bancorp Wisconsin, Inc. (CIK `n/a`)
- **SEC Release:** AAER-3475 (2013-08-14) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22778
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
The Securities and Exchange Commission announced today that it filed a settled civil action in the United States District Court for the District of Columbia against Anchor Bancorp Wisconsin, Inc. (Anchor) and Dale C. Ringgenberg, Anchor's former Chief Financial Officer. The Commission's complaint alleged, among other things, that Anchor and Ringgenberg intentionally or recklessly made material misstatements in Anchor's quarterly Report on Form 10 Q for the period ended June 30, 2009. The Commission's complaint alleges that Ringgenberg took, or failed to take, actions to keep from having to correct earnings that Anchor had already released to its shareholders. Ringgenberg manipulated an estimate to offset an accounting adjustment required by Anchor's external auditors, and he refused or failed to properly account for real estate appraisals and related information that was available after the quarter closed but before Anchor filed its quarterly report. Without admitting or denying the allegations in the Commission's complaint, Anchor agreed to settle the action against it by consenting to the entry of a final judgment permanently enjoining it from violating Sections 10(b), 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Securities Exchange Act of 1934 (Exchange Act) and Rules 10b-5 and 13a-13 thereunder. Ringgenberg agreed to consent, without admitting or denying the allegations in the Commission's complaint, to the entry of a final judgment: (1) permanently enjoining him from violating Section 10(b) of the Exchange Act and Exchange Act Rules 10b-5, 13a 14, 13b2 1, and 13b2-2(a) and from aiding and abetting violations of Exchange Act Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) and Rule 13a-13 thereunder; (2) imposing a civil penalty of $75,000; and (3) barring him from serving as an officer or director of a public company for five years. The settlement is subject to the approval of the district court. The Commission acknowledges the assistance and cooperation of the Special Inspector General for the Troubled Asset Relief Program, the Office of the United States Attorney for the Western District of Wisconsin, and the Madison, Wisconsin Office of the Federal Bureau of Investigation. End text Complaint SEC Complaint Resources SEC Complaint Return to top SEC homepage About the SEC Budget & Performance Careers Commission Votes Contact Contracts Transparency Accessibility & Disability Super Intelligence FOIA Inspector General No FEAR Act Data Ombuds SEC Excess Personal Property Guidance Websites Investor.gov Related Sites USA.gov Site Information Plain Writing Privacy & Security Site Map Stay connected. Sign up for email updates. Your email address Sign Up X Facebook Instagram RSS YouTube
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_anchorba_aaer3475_t3_0`
- Document: AAER order / release — dated 2013-08-14
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22778
- Where: page n/a
- Find via Ctrl+F: search the source for: “The Securities and Exchange Commission announced today that it…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> The Securities and Exchange Commission announced today that it filed a settled civil action in the United States District Court for the District of Columbia against Anchor Bancorp Wisconsin, Inc. (Anchor) and Dale C. Ringgenberg, Anchor's former Chief Financial Officer. The Commission's complaint alleged, among other things, that Anchor and Ringgenberg intentionally or recklessly made material misstatements in Anchor's quarterly Report on Form 10 Q for the period ended June 30, 2009.
> 
> The Commission's complaint alleges that Ringgenberg took, or failed to take, actions to keep from having to correct earnings that Anchor had already released to its shareholders. Ringgenberg manipulated an estimate to offset an accounting adjustment required by Anchor's external auditors, and he refused or failed to properly account for real estate appraisals and related information that was available after the quarter closed but before Anchor filed its quarterly report.
> 
> Without admitting or denying the allegations in the Commission's complaint, Anchor agreed to settle the action against it by consenting to the entry of a final judgment permanently enjoining it from violating Sections 10(b), 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Securities Exchange Act of 1934 (Exchange Act) and Rules 10b-5 and 13a-13 thereunder. Ringgenberg agreed to consent, without admitting or denying the allegations in the Commission's complaint, to the entry of a final judgment: (1) permanently enjoining him from violating Section 10(b) of the Exchange Act and Exchange Act Rules 10b-5, 13a 14, 13b2 1, and 13b2-2(a) and from aiding and abetting violations of Exchange Act Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) and Rule 13a-13 thereunder; (2) imposing a civil penalty of $75,000; and (3) barring him from serving as an officer or director of a public company for five years. The settlement is subject to the approval of the district court.
> 
> The Commission acknowledges the assistance and cooperation of the Special Inspector General for the Troubled Asset Relief Program, the Office of the United States Attorney for the Western District of Wisconsin, and the Madison, Wisconsin Office of the Federal Bureau of Investigation.
> 
> End text
> Complaint
> 
> SEC Complaint
> 
> Resources
> 
> SEC Complaint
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

### 3. Your Independent Blind Answers (fill in `review_sheet_blind_kappa_subset.csv`)

- **`input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can a careful analyst reach the answer from Section 1 (model-visible input) alone?
- **`task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item cleanly belong in this task?
- **`reviewer_label`**: Your independent answer (one of the 5 exact Task 3 UPPER_SNAKE_CASE categories).
- **`reviewer_explanation`**: 1–2 concise sentences naming the mechanism/driver.
- **`supporting_evidence_ids`**: Evidence ID(s) from Section 2 that justify your label.
- **`reviewer_comment`**: Guideline rule ID(s) applied (and any runner-up category).

---
## <a id='ex_case_futurefi_aaer4425_t3'></a>Item 9 of 18 — Future FinTech Group Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_futurefi_aaer4425_t3`
- **Case / Issuer:** Future FinTech Group Inc. (CIK `0001066923`)
- **SEC Release:** AAER-4425 (2023-07-03) — https://www.sec.gov/files/litigation/admin/2023/33-11206.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
These proceedings arise out of, and this Order covers, recurring material misstatements in the financial statements of Future FinTech Group Inc. (“FTFT”) during a three year period. The misstatements included material errors for the carrying amount of investments during the fiscal years of 2016, 2017, and 2018 (the “relevant period”). Additionally, as disclosed in FTFT’s filings with the Commission, FTFT has had recurring material weaknesses in its Internal Control over Financial Reporting and repeatedly failed to remediate them.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_futurefi_aaer4425_t3_0`
- Document: AAER order / release — dated 2023-07-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2023/33-11206.pdf
- Where: page 2 of 10
- Find via Ctrl+F: search the source for: “These proceedings arise out of, and this Order covers,…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> These proceedings arise out of, and this Order covers, recurring material misstatements in the
> financial statements of Future FinTech Group Inc. (“FTFT”) during a three year period. The
> misstatements included material errors for the carrying amount of investments during the fiscal
> years of 2016, 2017, and 2018 (the “relevant period”). Additionally, as disclosed in FTFT’s filings
> with the Commission, FTFT has had recurring material weaknesses in its Internal Control over
> Financial Reporting and repeatedly failed to remediate them.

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
## <a id='ex_case_kcapfina_aaer3995_t3'></a>Item 10 of 18 — KCAP Financial, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_kcapfina_aaer3995_t3`
- **Case / Issuer:** KCAP Financial, Inc. (CIK `n/a`)
- **SEC Release:** AAER-3995 (2018-12-04) — https://www.sec.gov/files/litigation/admin/2018/34-84718.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. From at least 2010 through the third quarter of 2014 (the “relevant period”) KCAP, a New York based company that elected to be regulated as a business development company (“BDC”) under the Investment Company Act, received approximately $35.8 million from its wholly-owned Asset Manager Affiliates (“AMAs”) and improperly recorded and distributed the entire amount as taxable dividends when, in fact, approximately $22.3 million (62.3%) of the funds received were actually return of capital. 2. Generally Accepted Accounting Principles (“GAAP”) allow distributions by investment companies to be recorded as dividends only when they are paid from current or accumulated tax basis earnings and profits. KCAP recorded the entirety of the distributions as dividends despite the fact that it prepared quarterly tax accrual worksheets demonstrating that certain AMAs lacked current or accumulated tax basis earnings and profits from which to pay dividends in certain reporting periods. 3. In short, KCAP failed to: (i) analyze the distributions it received from the AMAs to determine whether the funds it received were paid from current or accumulated tax basis earnings and profits, or another source; and (ii) record the distributions in conformity with GAAP. 4. In order to maintain its status as a Regulated Investment Company (“RIC”) for U.S. federal income tax purposes, and to avoid paying an excise tax on undistributed income, KCAP distributed approximately 98% of its investment income to shareholders each year, including income received from the AMAs, through quarterly distribution payments. 5. By failing to record the distributions it received from the AMAs in conformity with GAAP, however, a significant portion of the quarterly distributions KCAP paid to its shareholders also were a return of capital and not dividends. The quarterly distribution payments were not, however, accompanied by a contemporaneous written statement disclosing the source of the funds distributed. Instead, KCAP issued tax Forms 1099 to its shareholders at year end, but those Forms 1099 inaccurately described the distributions as dividends because KCAP had recorded the distributions it received from the AMAs incorrectly. 6. Although this accounting error was not quantitatively large as a percentage of net asset value or net income, KCAP determined that the erroneous recording and recognition of the distributions it received from the AMAs was material because it impacted tax-basis distributable [...] 7. Accordingly, in March 2015, KCAP restated its financial statements for the years 2010 through 2013 and the first three quarters of 2014. In doing so, KCAP disclosed that the AMA distribution accounting error was material and that the company had identified a material weakness in the internal control over financial reporting regarding the way it recorded those distributions. 8. More specifically, KCAP disclosed in the restatement that its management had assessed the effectiveness of the company’s internal control over financial reporting and determined that it “did not maintain effective internal control over financial reporting as of December 31, 2014.” 9. Accordingly, as explained further below, KCAP violated the reporting, books and records, and internal accounting controls provisions of the Exchange Act and Investment Company Act as well as the payment and distribution provisions of the Investment Company Act. RESPONDENT 10. KCAP is an internally managed, non-diversified closed-end investment company that elected to be regulated as a BDC under the Investment Company Act. KCAP is incorporated in the State of Delaware and is headquartered in New York City. KCAP’s common stock is registered with
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_kcapfina_aaer3995_t3_0`
- Document: AAER order / release — dated 2018-12-04
- SEC URL: https://www.sec.gov/files/litigation/admin/2018/34-84718.pdf
- Where: page 2 of 8
- Find via Ctrl+F: search the source for: “1. From at least 2010 through the third quarter…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> 1. From at least 2010 through the third quarter of 2014 (the “relevant period”) KCAP,
> a New York based company that elected to be regulated as a business development company
> (“BDC”) under the Investment Company Act, received approximately $35.8 million from its
> wholly-owned Asset Manager Affiliates (“AMAs”) and improperly recorded and distributed the
> entire amount as taxable dividends when, in fact, approximately $22.3 million (62.3%) of the funds
> received were actually return of capital.
> 
> 2. Generally Accepted Accounting Principles (“GAAP”) allow distributions by
> investment companies to be recorded as dividends only when they are paid from current or
> accumulated tax basis earnings and profits.  KCAP recorded the entirety of the distributions as
> dividends despite the fact that it prepared quarterly tax accrual worksheets demonstrating that
> certain AMAs lacked current or accumulated tax basis earnings and profits from which to pay
> dividends in certain reporting periods.
> 
> 3. In short, KCAP failed to:  (i) analyze the distributions it received from the AMAs to
> determine whether the funds it received were paid from current or accumulated tax basis earnings
> and profits, or another source; and (ii) record the distributions in conformity with GAAP.
> 
> 4. In order to maintain its status as a Regulated Investment Company (“RIC”) for U.S.
> federal income tax purposes, and to avoid paying an excise tax on undistributed income, KCAP
> distributed approximately 98% of its investment income to shareholders each year, including
> income received from the AMAs, through quarterly distribution payments.
> 
> 5. By failing to record the distributions it received from the AMAs in conformity with
> GAAP, however, a significant portion of the quarterly distributions KCAP paid to its shareholders
> also were a return of capital and not dividends.  The quarterly distribution payments were not,
> however, accompanied by a contemporaneous written statement disclosing the source of the funds
> distributed.  Instead, KCAP issued tax Forms 1099 to its shareholders at year end, but those Forms
> 1099 inaccurately described the distributions as dividends because KCAP had recorded the
> distributions it received from the AMAs incorrectly.
> 
> 6. Although this accounting error was not quantitatively large as a percentage of net
> asset value or net income, KCAP determined that the erroneous recording and recognition of the
> distributions it received from the AMAs was material because it impacted tax-basis distributable

**[model-visible source]** `Evidence ID: ev_case_kcapfina_aaer3995_t3_1`
- Document: AAER order / release — dated 2018-12-04
- SEC URL: https://www.sec.gov/files/litigation/admin/2018/34-84718.pdf
- Where: page 3 of 8; order paragraph ≈6 (approximate; check the page)
- Find via Ctrl+F: search the source for: “7. Accordingly, in March 2015, KCAP restated its financial…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> 7. Accordingly, in March 2015, KCAP restated its financial statements for the years
> 2010 through 2013 and the first three quarters of 2014.  In doing so, KCAP disclosed that the
> AMA distribution accounting error was material and that the company had identified a material
> weakness in the internal control over financial reporting regarding the way it recorded those
> distributions.
> 
> 8. More specifically, KCAP disclosed in the restatement that its management had
> assessed the effectiveness of the company’s internal control over financial reporting and
> determined that it “did not maintain effective internal control over financial reporting as of
> December 31, 2014.”
> 
> 9. Accordingly, as explained further below, KCAP violated the reporting, books and
> records, and internal accounting controls provisions of the Exchange Act and Investment Company
> Act as well as the payment and distribution provisions of the Investment Company Act.
> 
> RESPONDENT
> 
> 10. KCAP is an internally managed, non-diversified closed-end investment company
> that elected to be regulated as a BDC under the Investment Company Act.  KCAP is incorporated in
> the State of Delaware and is headquartered in New York City.  KCAP’s common stock is registered
> with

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
## <a id='ex_case_parknati_aaer3804_t3'></a>Item 11 of 18 — Park National Corporation: Task 3 (fraud pattern)

- **Example ID:** `ex_case_parknati_aaer3804_t3`
- **Case / Issuer:** Park National Corporation (CIK `n/a`)
- **SEC Release:** AAER-3804 (2016-09-21) — https://www.sec.gov/files/litigation/admin/2016/34-78896.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
This matter involves PRK’s improper accounting for its Allowance for Loan Losses (“ALLL”) relating to certain impaired loans—the largest of which were construction real estate land and development loans—at its Vision Bank (“Vision”) subsidiary in 2010 and 2011. During 2010 and the first three quarters of 2011, PRK understated its reported ALLL by improperly incorporating into its impairment analyses of problem loans certain cash flows anticipated from guarantors. The anticipated cash flows were incorporated into the impairment calculations even though PRK was in active litigation with most of the guarantors and did not expect to collect amounts due based on the contractually scheduled terms. In addition, PRK’s ALLL was also understated as a result of PRK’s use of improper collateral valuations provided by an outside contractor. The outside contractor, who was not an appraiser, calculated values that were in most instances materially higher than those obtained from professional appraisers. PRK did not know what factors or methodology the contractor used to arrive at the valuations and there was no documentation to support the valuations. PRK’s use of the anticipated guarantor cash flows from litigation and the unsubstantiated collateral valuations was not in accordance with generally accepted accounting principles (“GAAP”). On February 28, 2012, PRK filed restatements to correct the reported ALLL for fiscal year 2010 and the first three quarters of 2011. The restatements reflected an increase of more than $22 million to PRK’s provision for loan losses and ALLL and a 25% decrease in income before taxes for fiscal year 2010, with additional adjustments to the relevant 2011quarters. Accordingly, PRK violated the reporting, books and records and internal accounting controls provisions of the Exchange Act. Respondent and Related Entity 1. Park National Corporation (NYSE Amex LLC symbol “PRK” or the “Company”) is a bank holding company. As of March 9, 2016, its market capitalization was $1.35 billion. During the relevant period, PRK primarily operated through two wholly-owned subsidiaries. The recording of ALLL at PRK’s Vision subsidiary formed the basis of the violations cited in this Order. 2. Vision Bank was a PRK subsidiary, and a Florida state-chartered bank with its main office in Panama City, Florida. Vision was a large construction real estate land and development (“L&D”) lender that experienced unprecedented growth in its troubled loan portfolio during the recent
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_parknati_aaer3804_t3_0`
- Document: AAER order / release — dated 2016-09-21
- SEC URL: https://www.sec.gov/files/litigation/admin/2016/34-78896.pdf
- Where: page 2 of 8
- Find via Ctrl+F: search the source for: “This matter involves PRK’s improper accounting for its Allowance…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> This matter involves PRK’s improper accounting for its Allowance for Loan Losses
> (“ALLL”) relating to certain impaired loans—the largest of which were construction real estate
> land and development loans—at its Vision Bank (“Vision”) subsidiary in 2010 and 2011. During
> 2010 and the first three quarters of 2011, PRK understated its reported ALLL by improperly
> incorporating into its impairment analyses of problem loans certain cash flows anticipated from
> guarantors.  The anticipated cash flows were incorporated into the impairment calculations even
> though PRK was in active litigation with most of the guarantors and did not expect to collect
> amounts due based on the contractually scheduled terms.  In addition, PRK’s ALLL was also
> understated as a result of PRK’s use of improper collateral valuations provided by an outside
> contractor.  The outside contractor, who was not an appraiser, calculated values that were in most
> instances materially higher than those obtained from professional appraisers.  PRK did not know
> what factors or methodology the contractor used to arrive at the valuations and there was no
> documentation to support the valuations.  PRK’s use of the anticipated guarantor cash flows from
> litigation and the unsubstantiated collateral valuations was not in accordance with generally
> accepted accounting principles (“GAAP”).  On February 28, 2012, PRK filed restatements to
> correct the reported ALLL for fiscal year 2010 and the first three quarters of 2011.  The
> restatements reflected an increase of more than $22 million to PRK’s provision for loan losses and
> ALLL and a 25% decrease in income before taxes for fiscal year 2010, with additional
> adjustments to the relevant 2011quarters.
> 
> Accordingly, PRK violated the reporting, books and records and internal accounting
> controls provisions of the Exchange Act.
> 
> Respondent and Related Entity
> 
> 1. Park National Corporation (NYSE Amex LLC symbol “PRK” or the “Company”) is a
> bank holding company.  As of March 9, 2016, its market capitalization was $1.35 billion.  During the
> relevant period, PRK primarily operated through two wholly-owned subsidiaries.  The recording of
> ALLL at PRK’s Vision subsidiary formed the basis of the violations cited in this Order.
> 
> 2. Vision Bank was a PRK subsidiary, and a Florida state-chartered bank with its main
> office in Panama City, Florida.  Vision was a large construction real estate land and development
> (“L&D”) lender that experienced unprecedented growth in its troubled loan portfolio during the recent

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
## <a id='ex_case_steinmar_aaer3704_t3'></a>Item 12 of 18 — Stein Mart, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_steinmar_aaer3704_t3`
- **Case / Issuer:** Stein Mart, Inc. (CIK `n/a`)
- **SEC Release:** AAER-3704 (2015-09-22) — https://www.sec.gov/files/litigation/admin/2015/34-75958.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
From at least 2010 to November 2012, Stein Mart, Inc. (“Stein Mart”) materially misstated its pre-tax income in certain quarterly periods as a result of improperly valuing inventory that was subject to price discounts, or markdowns. During the relevant period, Stein Mart used three types of markdowns: a temporary markdown, which was a temporary price reduction for certain promotional sales; a permanent markdown, which was a permanent price reduction; and a “Perm POS” markdown, which also was a permanent price reduction but the merchandise subject to Perm POS markdowns was marketed in a manner similar to merchandise subject to temporary markdowns. Stein Mart did not value the inventory associated with Perm POS markdowns in accordance with Generally Accepted Accounting Principles (“GAAP”). In particular – despite the fact that merchandise subject to Perm POS markdowns had a permanent price reduction – Stein Mart improperly valued the inventory associated with Perm POS markdowns by writing down the inventory values at the time the product was sold as opposed to immediately when the markdown was taken. Moreover, during the relevant period, Stein Mart had a number of other internal control deficiencies and accounting errors surrounding, among other things, software assets, credit card liabilities, and other inventory-related issues. Ultimately, in May 2013, Stein Mart restated its financial results for the first quarter of 2012, all reporting periods in fiscal year 2011, and its annual reporting period in fiscal year 2010 primarily because of its accounting error involving Perm POS markdowns. As a result, of this error, in the first quarter of 2012, Stein Mart materially overstated its pre-tax income by almost 30%. Moreover, in connection with the restatement, the company acknowledged material weaknesses in internal control over financial reporting. By engaging in the foregoing conduct, Stein Mart violated the reporting, books and records, and internal controls provisions of the federal securities laws, namely Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 12b-20, 13a-1, 13a-11, and 13a-13 thereunder. RESPONDENT Stein Mart, Inc. (“Stein Mart”), a Delaware corporation headquartered in Jacksonville, Florida, is a national apparel retailer with 270 stores operating in 30 states. Stein Mart’s [...] 31. FACTS A. Introduction 1. Stein Mart, as a retail company, carries inventory as one of its most significant assets. Under GAAP, companies value their inventory pursuant to FASB Accounting Standards Codification Topic 330 (“ASC 330”) which requires valuing inventory at the lower of cost or market. To arrive at the lower of cost or market, Stein Mart utilized the Retail Inventory Method (“RIM”), an averaging method commonly used within the retail industry that is consistent with GAAP. 2. Stein Mart, a national retailer, often offers its merchandise to customers at retail price reductions referred to as “markdowns.” As described in greater detail below, proper analysis of these markdowns is critical in properly determining the value of ending inventories. 3. Stein Mart has historically used three categories of markdowns for tracking merchandise: (i) temporary or point of sale (“POS”) markdowns, (ii) permanent markdowns, and (iii) “Perm POS” markdowns. 4. Temporary Markdowns are a temporary reduction in the selling price of an item to stimulate demand or reduce the inventory. Stein Mart used these types of markdowns for certain promotional sales, like a Fourth of July weekend sale. Once the sale period ended, the merchandise subject to a temporary markdo
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_steinmar_aaer3704_t3_0`
- Document: AAER order / release — dated 2015-09-22
- SEC URL: https://www.sec.gov/files/litigation/admin/2015/34-75958.pdf
- Where: page 2 of 10
- Find via Ctrl+F: search the source for: “From at least 2010 to November 2012, Stein Mart,…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> From at least 2010 to November 2012, Stein Mart, Inc. (“Stein Mart”) materially
> misstated its pre-tax income in certain quarterly periods as a result of improperly valuing
> inventory that was subject to price discounts, or markdowns.  During the relevant period, Stein
> Mart used three types of markdowns: a temporary markdown, which was a temporary price
> reduction for certain promotional sales; a permanent markdown, which was a permanent price
> reduction; and a “Perm POS” markdown, which also was a permanent price reduction but the
> merchandise subject to Perm POS markdowns was marketed in a manner similar to merchandise
> subject to temporary markdowns.
> Stein Mart did not value the inventory associated with Perm POS markdowns in
> accordance with Generally Accepted Accounting Principles (“GAAP”).  In particular – despite
> the fact that merchandise subject to Perm POS markdowns had a permanent price reduction –
> Stein Mart improperly valued the inventory associated with Perm POS markdowns by writing
> down the inventory values at the time the product was sold as opposed to immediately when the
> markdown was taken.  Moreover, during the relevant period, Stein Mart had a number of other
> internal control deficiencies and accounting errors surrounding, among other things, software
> assets, credit card liabilities, and other inventory-related issues.
> Ultimately, in May 2013, Stein Mart restated its financial results for the first quarter of
> 2012, all reporting periods in fiscal year 2011, and its annual reporting period in fiscal year 2010
> primarily because of its accounting error involving Perm POS markdowns.  As a result, of this
> error, in the first quarter of 2012, Stein Mart materially overstated its pre-tax income by almost
> 30%.  Moreover, in connection with the restatement, the company acknowledged material
> weaknesses in internal control over financial reporting.  By engaging in the foregoing conduct,
> Stein Mart violated the reporting, books and records, and internal controls provisions of the
> federal securities laws, namely Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act
> and Rules 12b-20, 13a-1, 13a-11, and 13a-13 thereunder.
> RESPONDENT
> Stein Mart, Inc. (“Stein Mart”), a Delaware corporation headquartered in Jacksonville,
> Florida, is a national apparel retailer with 270 stores operating in 30 states.  Stein Mart’s

**[model-visible source]** `Evidence ID: ev_case_steinmar_aaer3704_t3_1`
- Document: AAER order / release — dated 2015-09-22
- SEC URL: https://www.sec.gov/files/litigation/admin/2015/34-75958.pdf
- Where: page 3 of 10
- Find via Ctrl+F: search the source for: “31. FACTS A. Introduction 1. Stein Mart, as a…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> 31.
> FACTS
> A. Introduction
> 1. Stein Mart, as a retail company, carries inventory as one of its most significant assets.
> Under GAAP, companies value their inventory pursuant to FASB Accounting Standards
> Codification Topic 330 (“ASC 330”) which requires valuing inventory at the lower of
> cost or market.  To arrive at the lower of cost or market, Stein Mart utilized the Retail
> Inventory Method (“RIM”), an averaging method commonly used within the retail
> industry that is consistent with GAAP.
> 2. Stein Mart, a national retailer, often offers its merchandise to customers at retail price
> reductions referred to as “markdowns.”  As described in greater detail below, proper
> analysis of these markdowns is critical in properly determining the value of ending
> inventories.
> 3. Stein Mart has historically used three categories of markdowns for tracking merchandise:
> (i) temporary or point of sale (“POS”) markdowns, (ii) permanent markdowns, and (iii)
> “Perm POS” markdowns.
> 4. Temporary Markdowns are a temporary reduction in the selling price of an item to
> stimulate demand or reduce the inventory.  Stein Mart used these types of markdowns for
> certain promotional sales, like a Fourth of July weekend sale.  Once the sale period
> ended, the merchandise subject to a temporary markdo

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
## <a id='ex_case_amyris_aaer4264_t3'></a>Item 13 of 18 — AMYRIS, INC.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_amyris_aaer4264_t3`
- **Case / Issuer:** AMYRIS, INC. (CIK `0001365916`)
- **SEC Release:** AAER-4264 (2021-10-15) — https://www.sec.gov/files/litigation/admin/2021/34-93341.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. During the first two quarters of 2018, Amyris improperly recognized certain royalty revenues that rendered its financial statements materially inaccurate. These revenue recognition errors resulted from internal accounting control failures that led to important information not being communicated to the company’s internal accounting staff concerning certain significant royalty payments, which also resulted in Amyris’s failure to make and keep accurate books and records. 2. Amyris failed to devise internal accounting controls to provide reasonable assurance that relevant information was communicated to its accounting staff so that transactions, including the estimation of royalty revenue could be recorded in accordance with U.S. generally accepted accounting principles (“GAAP”). Amyris also lacked sufficient resources within its finance and accounting function to provide reasonable assurance that the company properly applied GAAP to its royalty revenue transactions. 3. As a consequence of Amyris’s control insufficiencies, it overstated its royalty revenues in the first two quarters of 2018, rendering the company’s financial statements materially inaccurate and leading to the Company’s restatement of its quarterly revenue results for the first three quarters of 2018. As a result of this conduct, Amyris violated Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 13a-11 and 13a-13 thereunder.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_amyris_aaer4264_t3_0`
- Document: AAER order / release — dated 2021-10-15
- SEC URL: https://www.sec.gov/files/litigation/admin/2021/34-93341.pdf
- Where: page 2 of 8
- Find via Ctrl+F: search the source for: “1. During the first two quarters of 2018, Amyris…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> 1. During the first two quarters of 2018, Amyris improperly recognized certain royalty
> revenues that rendered its financial statements materially inaccurate.  These revenue recognition
> errors resulted from internal accounting control failures that led to important information not being
> communicated to the company’s internal accounting staff concerning certain significant royalty
> payments, which also resulted in Amyris’s failure to make and keep accurate books and records.
> 2. Amyris failed to devise internal accounting controls to provide reasonable
> assurance that relevant information was communicated to its accounting staff so that transactions,
> including the estimation of royalty revenue could be recorded in accordance with U.S. generally
> accepted accounting principles (“GAAP”).  Amyris also lacked sufficient resources within its
> finance and accounting function to provide reasonable assurance that the company properly
> applied GAAP to its royalty revenue transactions.
> 3. As a consequence of Amyris’s control insufficiencies, it overstated its royalty
> revenues in the first two quarters of 2018, rendering the company’s financial statements materially
> inaccurate and leading to the Company’s restatement of its quarterly revenue results for the first
> three quarters of 2018.  As a result of this conduct, Amyris violated Sections 13(a), 13(b)(2)(A), and
> 13(b)(2)(B) of the Exchange Act and Rules 13a-11 and 13a-13 thereunder.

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
## <a id='ex_case_cpiaeros_aaer4510_t3'></a>Item 14 of 18 — CPI AEROSTRUCTURES INC: Task 3 (fraud pattern)

- **Example ID:** `ex_case_cpiaeros_aaer4510_t3`
- **Case / Issuer:** CPI AEROSTRUCTURES INC (CIK `0000889348`)
- **SEC Release:** AAER-4510 (2024-06-20) — https://www.sec.gov/files/litigation/admin/2024/34-100389.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This matter involves financial reporting, accounting, internal accounting controls, and disclosure controls and procedures failures by CPI Aero, an aerospace structural products manufacturer. These failures led to multiple restatements of CPI Aero’s financial statements for fiscal periods between January 1, 2018 and December 31, 2022 concerning, among other things, reported revenue, inventory, loss reserves, and deferred tax asset and liability balances contained in the Income Taxes footnote. In addition, CPI Aero reported multiple material weaknesses in its internal control over financial reporting (“ICFR”) and failed to maintain effective disclosure controls and procedures (“DCP”) for the six consecutive annual reporting periods from 2018 through 2023. 2. As a result of this conduct, CPI Aero violated Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act, and Rules 12b-20, 13a-1, 13a-11, 13a-13, and 13a-15(a) thereunder.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_cpiaeros_aaer4510_t3_0`
- Document: AAER order / release — dated 2024-06-20
- SEC URL: https://www.sec.gov/files/litigation/admin/2024/34-100389.pdf
- Where: page 2 of 11
- Find via Ctrl+F: search the source for: “1. This matter involves financial reporting, accounting, internal accounting…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> 1. This matter involves financial reporting, accounting, internal accounting controls,
> and disclosure controls and procedures failures by CPI Aero, an aerospace structural products
> manufacturer.  These failures led to multiple restatements of CPI Aero’s financial statements for
> fiscal periods between January 1, 2018 and December 31, 2022 concerning, among other things,
> reported revenue, inventory, loss reserves, and deferred tax asset and liability balances contained in
> the Income Taxes footnote.  In addition, CPI Aero reported multiple material weaknesses in its
> internal control over financial reporting (“ICFR”) and failed to maintain effective disclosure
> controls and procedures (“DCP”) for the six consecutive annual reporting periods from 2018
> through 2023.
> 
>  2. As a result of this conduct, CPI Aero violated Sections 13(a), 13(b)(2)(A), and
> 13(b)(2)(B) of the Exchange Act, and Rules 12b-20, 13a-1, 13a-11, 13a-13, and 13a-15(a)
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
## <a id='ex_case_evoquawa_aaer4390_t3'></a>Item 15 of 18 — Evoqua Water Technologies Corp.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_evoquawa_aaer4390_t3`
- **Case / Issuer:** Evoqua Water Technologies Corp. (CIK `n/a`)
- **SEC Release:** AAER-4390 (2023-03-13) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-25662
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
Litigation Release No. 25662 / March 13, 2023 Accounting and Auditing Enforcement No. 4390 / March 13, 2023 Securities and Exchange Commission v. Evoqua Water Technologies Corp. and Imran Parekh, No. 1:23-cv-00105 (D.R.I. filed Mar. 13, 2023) MAIN CONTENT Text Goes here The Securities and Exchange Commission charged Pittsburgh, Pennsylvania-based Evoqua Water Technologies Corp. and its former division-level finance director Imran Parekh for improper accounting practices that materially misstated Evoqua's revenue reported in the company's SEC filings during 2017 and 2018. Evoqua and Parekh have agreed to settle the charges by, among other things, agreeing to injunctions against future violations of the securities laws and Evoqua paying a civil penalty of $8.5 million. Monetary and other relief against Parekh will be left to later decision by the court. According to the SEC's complaint filed in federal court in Rhode Island, from at least the fourth quarter of 2016 through August 2018, Parekh, as the Finance Director of one of Evoqua's divisions based in Rhode Island, engaged in fraudulent accounting practices that resulted in Evoqua improperly reporting materially false revenue amounts in its financial statements filed with the Commission. The SEC's complaint alleged that Parekh inflated the revenue Evoqua reported quarterly and at year-end by counting revenue from sales much earlier than accounting principles permitted. The complaint alleged that Parekh improperly accounted for so-called "bill-and-hold" transactions (where a company bills a purchaser for a product but the seller does not deliver the product to the purchaser until some future date), for which Evoqua recognized revenue from the sale of filtration products earlier than permitted and without meeting the criteria found in accounting principles to be able to immediately recognize the revenue. The complaint further alleges that negligent conduct at Evoqua's corporate level in managing the financial reporting and accounting controls processes facilitated Parekh's improper accounting practices. As a result of the fraudulent scheme, the complaint alleges, Evoqua improperly reported nearly $12 million of additional expected revenue for its fiscal year 2017 in its registration statement and its initial public offering (IPO) Prospectus filed with the Commission in October and November 2017; that the misconduct continued through Evoqua's first year as a public company, resulting in inaccurate books and records and material misstatements of Evoqua's financial condition in subsequent filings with the Commission; and that by failing to disclose to investors (or in filings with the Commission) that Evoqua reported uncompleted sales as revenue by misapplying bill-and-hold accounting criteria, Evoqua misled investors and potential investors about the true financial picture of the company.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_evoquawa_aaer4390_t3_0`
- Document: AAER order / release — dated 2023-03-13
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-25662
- Where: page n/a
- Find via Ctrl+F: search the source for: “Litigation Release No. 25662 / March 13, 2023 Accounting…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> Litigation Release No. 25662 / March 13, 2023
> 
> Accounting and Auditing Enforcement No. 4390 / March 13, 2023
> 
> Securities and Exchange Commission v. Evoqua Water Technologies Corp. and Imran Parekh, No. 1:23-cv-00105 (D.R.I. filed Mar. 13, 2023)
> 
> MAIN CONTENT
> Text Goes here
> 
> The Securities and Exchange Commission charged Pittsburgh, Pennsylvania-based Evoqua Water Technologies Corp. and its former division-level finance director Imran Parekh for improper accounting practices that materially misstated Evoqua's revenue reported in the company's SEC filings during 2017 and 2018. Evoqua and Parekh have agreed to settle the charges by, among other things, agreeing to injunctions against future violations of the securities laws and Evoqua paying a civil penalty of $8.5 million. Monetary and other relief against Parekh will be left to later decision by the court.
> 
> According to the SEC's complaint filed in federal court in Rhode Island, from at least the fourth quarter of 2016 through August 2018, Parekh, as the Finance Director of one of Evoqua's divisions based in Rhode Island, engaged in fraudulent accounting practices that resulted in Evoqua improperly reporting materially false revenue amounts in its financial statements filed with the Commission. The SEC's complaint alleged that Parekh inflated the revenue Evoqua reported quarterly and at year-end by counting revenue from sales much earlier than accounting principles permitted. The complaint alleged that Parekh improperly accounted for so-called "bill-and-hold" transactions (where a company bills a purchaser for a product but the seller does not deliver the product to the purchaser until some future date), for which Evoqua recognized revenue from the sale of filtration products earlier than permitted and without meeting the criteria found in accounting principles to be able to immediately recognize the revenue.
> 
> The complaint further alleges that negligent conduct at Evoqua's corporate level in managing the financial reporting and accounting controls processes facilitated Parekh's improper accounting practices. As a result of the fraudulent scheme, the complaint alleges, Evoqua improperly reported nearly $12 million of additional expected revenue for its fiscal year 2017 in its registration statement and its initial public offering (IPO) Prospectus filed with the Commission in October and November 2017; that the misconduct continued through Evoqua's first year as a public company, resulting in inaccurate books and records and material misstatements of Evoqua's financial condition in subsequent filings with the Commission; and that by failing to disclose to investors (or in filings with the Commission) that Evoqua reported uncompleted sales as revenue by misapplying bill-and-hold accounting criteria, Evoqua misled investors and potential investors about the true financial picture of the company.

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
## <a id='ex_case_manitexi_aaer4177_t3'></a>Item 16 of 18 — Manitex International, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_manitexi_aaer4177_t3`
- **Case / Issuer:** Manitex International, Inc. (CIK `n/a`)
- **SEC Release:** AAER-4177 (2020-09-29) — https://www.sec.gov/files/litigation/admin/2020/33-10860.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This matter involves financial and accounting fraud by senior officers and employees at Manitex, a publicly-traded company that manufactures and distributes cranes, forklifts and other heavy equipment and machinery. During downturns in Manitex’s business, certain of Manitex’s officers and employees engaged in two distinct, fraudulent schemes involving the use of related party entities to engage in fraudulent accounting practices. The first fraud was perpetrated by Andrew Rooke (“Rooke”), Manitex’s former Chief Operating Officer (“COO”), and Stephen Harrison (“Harrison”), the former general manager of Manitex’s Crane & Machinery subsidiary. The second fraud, which resulted in a restatement, involved Rooke, Harrison and Michael Schneider (“Schneider”), Manitex’s former Controller and Chief Financial Officer (“CFO”). As a result of the two schemes, Manitex issued materially misstated financial statements in its public filings for every period from at least the fourth quarter of 2014 through the second quarter of 2017. 2. In the first scheme, Manitex improperly accounted for and misled its outside auditor about its contributions of purported inventory from one of its subsidiaries to Lift Ventures, LLC (“Lift Ventures”), a joint venture created on December 16, 2014. Beginning in approximately January 2014, Rooke and Harrison created false inventory lists and shipping documents which were provided to Manitex’s outside auditor to cover up a $1.39 million inventory shortfall at one of Manitex’s subsidiaries. Subsequently, at Rooke’s direction, Manitex purportedly contributed the $1.39 million in nonexistent inventory to Lift Ventures, a joint venture Rooke and Manitex created with three foreign partners, and it was recorded on Manitex’s books as a non-marketable equity investment. As a result, Manitex overstated its 2014 operating income by approximately 11% and pre-tax income by approximately 15%. Manitex continued to list its contribution to Lift Ventures at or close to its full value in its periodic filings with the Commission until September 2016. 3. In the second scheme, Manitex improperly recognized revenue on and misled its auditor about approximately $12 million in purported “bill and hold” sales of cranes to S.V.W. Crane Equipment Company (“SVW”). In March 2016, Manitex approached SVW to enter into an agreement to purchase Manitex cranes and rent them to third parties. SVW had no operations, revenue, or significant assets, and did not have the financial ability to obtain financing or otherwise pay for or store the cranes purchased from Manitex. At Rooke’s direction, Harrison took charge of the SVW relationship, secured the financing for SVW’s crane purchases, and, on behalf of Manitex, guaranteed the financing for the cranes. Harrison, in consultation with Rooke, then created a purported financing subsidiary for SVW called Rental Consulting Services Company (“RCSC”), to conceal the fact that Manitex was making the financing payments. In order to make the payments, Harrison created a series of fraudulent invoices on RCSC letterhead for fictitious services that RCSC purportedly provided to Manitex. Schneider approved the payments although [...] 4. As a result of the conduct described above, Manitex violated Section 17(a) of the Securities Act, Sections 10(b), 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 10b-5, 12b-20, 13a-1, and 13a-13 thereunder. RESPONDENT 5. Manitex International,
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_manitexi_aaer4177_t3_0`
- Document: AAER order / release — dated 2020-09-29
- SEC URL: https://www.sec.gov/files/litigation/admin/2020/33-10860.pdf
- Where: page 2 of 14
- Find via Ctrl+F: search the source for: “1. This matter involves financial and accounting fraud by…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> 1. This matter involves financial and accounting fraud by senior officers and
> employees at Manitex, a publicly-traded company that manufactures and distributes cranes,
> forklifts and other heavy equipment and machinery.  During downturns in Manitex’s business,
> certain of Manitex’s officers and employees engaged in two distinct, fraudulent schemes involving
> the use of related party entities to engage in fraudulent accounting practices.  The first fraud was
> perpetrated by Andrew Rooke (“Rooke”), Manitex’s former Chief Operating Officer (“COO”), and
> Stephen Harrison (“Harrison”), the former general manager of Manitex’s Crane & Machinery
> subsidiary.  The second fraud, which resulted in a restatement, involved Rooke, Harrison and
> Michael Schneider (“Schneider”), Manitex’s former Controller and Chief Financial Officer
> (“CFO”).  As a result of the two schemes, Manitex issued materially misstated financial statements
> in its public filings for every period from at least the fourth quarter of 2014 through the second
> quarter of 2017.
> 2. In the first scheme, Manitex improperly accounted for and misled its outside auditor
> about its contributions of purported inventory from one of its subsidiaries to Lift Ventures, LLC
> (“Lift Ventures”), a joint venture created on December 16, 2014.  Beginning in approximately
> January 2014, Rooke and Harrison created false inventory lists and shipping documents which
> were provided to Manitex’s outside auditor to cover up a $1.39 million inventory shortfall at one of
> Manitex’s subsidiaries.  Subsequently, at Rooke’s direction, Manitex purportedly contributed the
> $1.39 million in nonexistent inventory to Lift Ventures, a joint venture Rooke and Manitex created
> with three foreign partners, and it was recorded on Manitex’s books as a non-marketable equity
> investment.  As a result, Manitex overstated its 2014 operating income by approximately 11% and
> pre-tax income by approximately 15%.  Manitex continued to list its contribution to Lift Ventures
> at or close to its full value in its periodic filings with the Commission until September 2016.
> 3. In the second scheme, Manitex improperly recognized revenue on and misled its
> auditor about approximately $12 million in purported “bill and hold” sales of cranes to S.V.W.
> Crane Equipment Company (“SVW”).  In March 2016, Manitex approached SVW to enter into an
> agreement to purchase Manitex cranes and rent them to third parties.  SVW had no operations,
> revenue, or significant assets, and did not have the financial ability to obtain financing or otherwise
> pay for or store the cranes purchased from Manitex.  At Rooke’s direction, Harrison took charge of
> the SVW relationship, secured the financing for SVW’s crane purchases, and, on behalf of
> Manitex, guaranteed the financing for the cranes.  Harrison, in consultation with Rooke, then
> created a purported financing subsidiary for SVW called Rental Consulting Services Company
> (“RCSC”), to conceal the fact that Manitex was making the financing payments.  In order to make
> the payments, Harrison created a series of fraudulent invoices on RCSC letterhead for fictitious
> services that RCSC purportedly provided to Manitex.  Schneider approved the payments although

**[model-visible source]** `Evidence ID: ev_case_manitexi_aaer4177_t3_1`
- Document: AAER order / release — dated 2020-09-29
- SEC URL: https://www.sec.gov/files/litigation/admin/2020/33-10860.pdf
- Where: page 3 of 14; order paragraph ≈3 (approximate; check the page)
- Find via Ctrl+F: search the source for: “4. As a result of the conduct described above,…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> 4. As a result of the conduct described above, Manitex violated Section 17(a) of the
> Securities Act, Sections 10(b), 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules
> 10b-5, 12b-20, 13a-1, and 13a-13 thereunder.
> RESPONDENT
> 5. Manitex International,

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
## <a id='ex_case_pareteum_aaer4247_t3'></a>Item 17 of 18 — PARETEUM Corp: Task 3 (fraud pattern)

- **Example ID:** `ex_case_pareteum_aaer4247_t3`
- **Case / Issuer:** PARETEUM Corp (CIK `0001084384`)
- **SEC Release:** AAER-4247 (2021-09-02) — https://www.sec.gov/files/litigation/admin/2021/33-10975.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This case concerns accounting and disclosure fraud by Pareteum, a telecommunications company, spanning from 2018 through mid-2019 (the “relevant time period”). During this time, Pareteum’s public filings materially overstated revenue by approximately $12 million for fiscal year 2018 (60% of the ultimately restated revenue), and by approximately $30 million for the first and second quarters of 2019 (91% of the ultimately restated revenue). 2. These misstatements resulted from improper accounting practices, whereby certain now former executives directed that revenue be recognized based on non-binding purchase orders and prior to product shipment, which is not in accordance with generally accepted accounting principles (“GAAP”). Further, former senior accounting employees took steps to conceal these practices from Pareteum’s auditor. 3. On October 21, 2019, Pareteum issued a press release announcing that Pareteum’s financial results for 2018 and the first half of 2019 required restatement, and on December 14, 2020, Pareteum restated its financial results for 2018, reducing the full year revenue from $32.4 million to $20.3 million. On March 12, 2021, Pareteum reported its financial results for 2019, reporting a full year revenue of $62.05 million, including restated quarterly financial results for the first half of 2019 – reducing its stated revenue for the first quarter of 2019 from $23.04 million to $13.07 million, and for the second quarter of 2019 from $34.2 to $16.9 million. 4. As a result of the conduct described herein, Pareteum violated Section 17(a) of the Securities Act and Sections 10(b), 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 10b-5, 12b-20, 13a-1, 13a-11, and 13a-13 thereunder. 5. After determining that a restatement was needed, Pareteum’s Audit Committee began an independent investigation that resulted in the separation of multiple Pareteum executives – comprising almost all of the senior management team and certain senior executives in sales and finance positions. Pareteum took additional remedial measures, including modifying and improving internal accounting controls and procedures to prevent recurrence of the misconduct. Pareteum also provided cooperation to the Commission staff during the staff’s investigation, including providing presentations to the staff summarizing facts developed during the course of its own internal investigation and identifying key documents. [...] 6. Pareteum Corporation is incorporated in Delaware with a principal place of business in New York, NY. Pareteum is a telecommunications and cloud software company. Its common stock is registered with the Commission pursuant to Section 12(b) of the Exchange Act, and traded on the NASDAQ exchange under the symbol “TEUM.” NASDAQ delisted Pareteum’s common stock on February 2, 2021 for its failure to timely file required periodic reports with the Commission. Pareteum’s common stock currently trades on the OTC Pink market as “TEUM.” FACTS
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_pareteum_aaer4247_t3_0`
- Document: AAER order / release — dated 2021-09-02
- SEC URL: https://www.sec.gov/files/litigation/admin/2021/33-10975.pdf
- Where: page 2 of 10
- Find via Ctrl+F: search the source for: “1. This case concerns accounting and disclosure fraud by…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> 1. This case concerns accounting and disclosure fraud by Pareteum, a
> telecommunications company, spanning from 2018 through mid-2019 (the “relevant time period”).
> During this time, Pareteum’s public filings materially overstated revenue by approximately $12
> million for fiscal year 2018 (60% of the ultimately restated revenue), and by approximately $30
> million for the first and second quarters of 2019 (91% of the ultimately restated revenue).
> 
> 2. These misstatements resulted from improper accounting practices, whereby certain
> now former executives directed that revenue be recognized based on non-binding purchase orders
> and prior to product shipment, which is not in accordance with generally accepted accounting
> principles (“GAAP”).  Further, former senior accounting employees took steps to conceal these
> practices from Pareteum’s auditor.
> 
> 3. On October 21, 2019, Pareteum issued a press release announcing that Pareteum’s
> financial results for 2018 and the first half of 2019 required restatement, and on December 14, 2020,
> Pareteum restated its financial results for 2018, reducing the full year revenue from $32.4 million to
> $20.3 million.  On March 12, 2021, Pareteum reported its financial results for 2019, reporting a full
> year revenue of $62.05 million, including restated quarterly financial results for the first half of
> 2019 – reducing its stated revenue for the first quarter of 2019 from $23.04 million to $13.07
> million, and for the second quarter of 2019 from $34.2 to $16.9 million.
> 
> 4. As a result of the conduct described herein, Pareteum violated Section 17(a) of the
> Securities Act and Sections 10(b), 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and
> Rules 10b-5, 12b-20, 13a-1, 13a-11, and 13a-13 thereunder.
> 
> 5. After determining that a restatement was needed, Pareteum’s Audit Committee
> began an independent investigation that resulted in the separation of multiple Pareteum executives –
> comprising almost all of the senior management team and certain senior executives in sales and
> finance positions.  Pareteum took additional remedial measures, including modifying and improving
> internal accounting controls and procedures to prevent recurrence of the misconduct.  Pareteum also
> provided cooperation to the Commission staff during the staff’s investigation, including providing
> presentations to the staff summarizing facts developed during the course of its own internal
> investigation and identifying key documents.

**[model-visible source]** `Evidence ID: ev_case_pareteum_aaer4247_t3_1`
- Document: AAER order / release — dated 2021-09-02
- SEC URL: https://www.sec.gov/files/litigation/admin/2021/33-10975.pdf
- Where: page 3 of 10; order paragraph ≈5 (approximate; check the page)
- Find via Ctrl+F: search the source for: “6. Pareteum Corporation is incorporated in Delaware with a…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> 6. Pareteum Corporation is incorporated in Delaware with a principal place of
> business in New York, NY.  Pareteum is a telecommunications and cloud software company.  Its
> common stock is registered with the Commission pursuant to Section 12(b) of the Exchange Act,
> and traded on the NASDAQ exchange under the symbol “TEUM.”  NASDAQ delisted Pareteum’s
> common stock on February 2, 2021 for its failure to timely file required periodic reports with the
> Commission.  Pareteum’s common stock currently trades on the OTC Pink market as “TEUM.”
> 
> FACTS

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
## <a id='ex_case_sabasoft_aaer3583_t3'></a>Item 18 of 18 — Saba Software, Inc., Patrick Farrell: Task 3 (fraud pattern)

- **Example ID:** `ex_case_sabasoft_aaer3583_t3`
- **Case / Issuer:** Saba Software, Inc., Patrick Farrell (CIK `n/a`)
- **SEC Release:** AAER-3583 (2014-09-24) — https://www.sec.gov/files/litigation/admin/2014/33-9654.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This financial fraud involves falsification of time records and fraudulent revenue recognition for certain professional services at Saba Software, Inc. (“Saba” or “the Company”), a Silicon Valley-based enterprise software company that traded on the NASDAQ (ticker: SABA) until it was de-listed in April 2013 for delinquent SEC filings. The scheme to defraud was carried out, over the period from Saba’s fiscal year 2008 through the second quarter of fiscal 2012, by professional services managers in multiple geographies directing consultants in Saba’s Indian subsidiary (the India Consulting Group or “ICG”) to falsify time records by either recording time in advance of performance of work or failing to record time for hours worked in order to achieve their quarterly revenue and margin targets. 2. Although the fraud occurred throughout the global professional services organization, former Vice Presidents Patrick Farrell (“Farrell”) and Sajeev Menon (“Menon”) were the most senior individuals involved in the improper time-reporting practices during their respective periods of employment at Saba. They also understood the impact that these improper practices had on Saba’s reporting of professional services revenue. 3. As a result of the falsification of time records by Saba professional services managers, Saba reported false financial results in at least 40 filings with the Commission and dozens of press releases. Over the period from October 4, 2007 through January 6, 2012, Saba cumulatively overstated the Company’s reported pre-tax earnings by approximately $70 million and made material misstatements regarding its revenue recognition practices. As Saba announced on August 6, 2012 and November 5, 2012, management has determined that the Company is required to restate its financial statements for fiscal years 2008 through 2011, as well as the first two quarters of fiscal 2012. Although Saba has not yet filed its restatement, the Company expects that the restatement will change the time period during which the affected revenues are recognized, generally shifting the timing of such revenues to later periods. [...] 4. In addition to the misconduct described herein and the professional services organization’s circumvention of the internal controls that did exist, the time-reporting misconduct at Saba went uncorrected and undetected for so long because Saba failed to devise and maintain adequate internal accounting controls over its professional services business and ICG. Saba announced on January 18, 2013 that management had determined there were material weaknesses in its internal control over financial reporting with respect to its accounting and time-reporting practices over the period of the fraud. 5. To date, Saba has not filed any required periodic reports since January 6, 2012.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_sabasoft_aaer3583_t3_0`
- Document: AAER order / release — dated 2014-09-24
- SEC URL: https://www.sec.gov/files/litigation/admin/2014/33-9654.pdf
- Where: page 2 of 13
- Find via Ctrl+F: search the source for: “1. This financial fraud involves falsification of time records…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> 1. This financial fraud involves falsification of time records and fraudulent revenue
> recognition for certain professional services at Saba Software, Inc. (“Saba” or “the Company”), a
> Silicon Valley-based enterprise software company that traded on the NASDAQ (ticker: SABA)
> until it was de-listed in April 2013 for delinquent SEC filings.  The scheme to defraud was carried
> out, over the period from Saba’s fiscal year 2008 through the second quarter of fiscal 2012, by
> professional services managers in multiple geographies directing consultants in Saba’s Indian
> subsidiary (the India Consulting Group or “ICG”) to falsify time records by either recording time
> in advance of performance of work or failing to record time for hours worked in order to achieve
> their quarterly revenue and margin targets.
> 
>  2. Although the fraud occurred throughout the global professional services
> organization, former Vice Presidents Patrick Farrell (“Farrell”) and Sajeev Menon (“Menon”) were
> the most senior individuals involved in the improper time-reporting practices during their
> respective periods of employment at Saba.  They also understood the impact that these improper
> practices had on Saba’s reporting of professional services revenue.
> 
>  3. As a result of the falsification of time records by Saba professional services
> managers, Saba reported false financial results in at least 40 filings with the Commission and
> dozens of press releases.  Over the period from October 4, 2007 through January 6, 2012, Saba
> cumulatively overstated the Company’s reported pre-tax earnings by approximately $70 million
> and made material misstatements regarding its revenue recognition practices.  As Saba announced
> on August 6, 2012 and November 5, 2012, management has determined that the Company is
> required to restate its financial statements for fiscal years 2008 through 2011, as well as the first
> two quarters of fiscal 2012.  Although Saba has not yet filed its restatement, the Company expects
> that the restatement will change the time period during which the affected revenues are recognized,
> generally shifting the timing of such revenues to later periods.

**[model-visible source]** `Evidence ID: ev_case_sabasoft_aaer3583_t3_1`
- Document: AAER order / release — dated 2014-09-24
- SEC URL: https://www.sec.gov/files/litigation/admin/2014/33-9654.pdf
- Where: page 3 of 13; order paragraph ≈3 (approximate; check the page)
- Find via Ctrl+F: search the source for: “4. In addition to the misconduct described herein and…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)

> 4. In addition to the misconduct described herein and the professional services
> organization’s circumvention of the internal controls that did exist, the time-reporting misconduct
> at Saba went uncorrected and undetected for so long because Saba failed to devise and maintain
> adequate internal accounting controls over its professional services business and ICG.  Saba
> announced on January 18, 2013 that management had determined there were material weaknesses
> in its internal control over financial reporting with respect to its accounting and time-reporting
> practices over the period of the fraud.
> 
>  5. To date, Saba has not filed any required periodic reports since January 6, 2012.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. Your Independent Blind Answers (fill in `review_sheet_blind_kappa_subset.csv`)

- **`input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can a careful analyst reach the answer from Section 1 (model-visible input) alone?
- **`task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item cleanly belong in this task?
- **`reviewer_label`**: Your independent answer (one of the 5 exact Task 3 UPPER_SNAKE_CASE categories).
- **`reviewer_explanation`**: 1–2 concise sentences naming the mechanism/driver.
- **`supporting_evidence_ids`**: Evidence ID(s) from Section 2 that justify your label.
- **`reviewer_comment`**: Guideline rule ID(s) applied (and any runner-up category).

