# Batch 2B (Test Pool Task 3, Part 2) — Adjudication Packet (34 items)

> **UNREVIEWED.** Issuer-disjoint from dev50 (0 overlapping issuers/CIKs). Importable directly into data/versions/batch_02. All AI-proposed drafts are unreviewed and may be wrong. A human reviewer's independent decision is required for every example.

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

1. [ex_case_medifast_aaer3487_t3](#ex_case_medifast_aaer3487_t3) — **MEDIFAST INC** (Task 3 (fraud pattern))
2. [ex_case_jdasoftw_aaer3585_t3](#ex_case_jdasoftw_aaer3585_t3) — **JDA Software Group, Inc.** (Task 3 (fraud pattern))
3. [ex_case_keyuanpe_aaer3447_t3](#ex_case_keyuanpe_aaer3447_t3) — **Keyuan Petrochemicals, Inc.** (Task 3 (fraud pattern))
4. [ex_case_ocwenfin_aaer3733_t3](#ex_case_ocwenfin_aaer3733_t3) — **Ocwen Financial Corp.** (Task 3 (fraud pattern))
5. [ex_case_l3techno_aaer3844_t3](#ex_case_l3techno_aaer3844_t3) — **L3 Technologies, Inc.** (Task 3 (fraud pattern))
6. [ex_case_lordstow_aaer4490_t3](#ex_case_lordstow_aaer4490_t3) — **Lordstown Motors Corp.** (Task 3 (fraud pattern))
7. [ex_case_orrstown_aaer3807_t3](#ex_case_orrstown_aaer3807_t3) — **ORRSTOWN FINANCIAL SERVICES INC** (Task 3 (fraud pattern))
8. [ex_case_manitexi_aaer4177_t3](#ex_case_manitexi_aaer4177_t3) — **Manitex International, Inc.** (Task 3 (fraud pattern))
9. [ex_case_stonemor_aaer4107_t3](#ex_case_stonemor_aaer4107_t3) — **Stonemor Partners L.P.** (Task 3 (fraud pattern))
10. [ex_case_parknati_aaer3804_t3](#ex_case_parknati_aaer3804_t3) — **Park National Corporation** (Task 3 (fraud pattern))
11. [ex_case_maxwellt_aaer3932_t3](#ex_case_maxwellt_aaer3932_t3) — **Maxwell Technologies, Inc.** (Task 3 (fraud pattern))
12. [ex_case_underarm_aaer4220_t3](#ex_case_underarm_aaer4220_t3) — **Under Armour, Inc.** (Task 3 (fraud pattern))
13. [ex_case_plugpowe_aaer4452_t3](#ex_case_plugpowe_aaer4452_t3) — **PLUG POWER INC** (Task 3 (fraud pattern))
14. [ex_case_motagrou_aaer3991_t3](#ex_case_motagrou_aaer3991_t3) — **Mota Group, Inc.** (Task 3 (fraud pattern))
15. [ex_case_universa_aaer3494_t3](#ex_case_universa_aaer3494_t3) — **Universal Travel Group** (Task 3 (fraud pattern))
16. [ex_case_primoris_aaer3978_t3](#ex_case_primoris_aaer3978_t3) — **Primoris Services Corp** (Task 3 (fraud pattern))
17. [ex_case_osiristh_aaer3905_t3](#ex_case_osiristh_aaer3905_t3) — **Osiris Therapeutics, Inc.** (Task 3 (fraud pattern))
18. [ex_case_wilmingt_aaer3582_t3](#ex_case_wilmingt_aaer3582_t3) — **Wilmington Trust Corporation** (Task 3 (fraud pattern))
19. [ex_case_pyxusint_aaer3993_t3](#ex_case_pyxusint_aaer3993_t3) — **PYXUS INTERNATIONAL, INC.** (Task 3 (fraud pattern))
20. [ex_case_pareteum_aaer4247_t3](#ex_case_pareteum_aaer4247_t3) — **PARETEUM Corp** (Task 3 (fraud pattern))
21. [ex_case_sequenti_aaer4277_t3](#ex_case_sequenti_aaer4277_t3) — **Sequential Brands Group, Inc.** (Task 3 (fraud pattern))
22. [ex_case_powersol_aaer4169_t3](#ex_case_powersol_aaer4169_t3) — **POWER SOLUTIONS INTERNATIONAL, INC.** (Task 3 (fraud pattern))
23. [ex_case_steinmar_aaer3704_t3](#ex_case_steinmar_aaer3704_t3) — **Stein Mart, Inc.** (Task 3 (fraud pattern))
24. [ex_case_quantumc_aaer4110_t3](#ex_case_quantumc_aaer4110_t3) — **Quantum Corporation** (Task 3 (fraud pattern))
25. [ex_case_thephoen_aaer3789_t3](#ex_case_thephoen_aaer3789_t3) — **The Phoenix Companies, Inc.** (Task 3 (fraud pattern))
26. [ex_case_rinointe_aaer3482_t3](#ex_case_rinointe_aaer3482_t3) — **RINO International Corporation, Dejun "David" Zou** (Task 3 (fraud pattern))
27. [ex_case_thestjoe_aaer3716_t3](#ex_case_thestjoe_aaer3716_t3) — **ST JOE Co** (Task 3 (fraud pattern))
28. [ex_case_sabasoft_aaer3583_t3](#ex_case_sabasoft_aaer3583_t3) — **Saba Software, Inc., Patrick Farrell** (Task 3 (fraud pattern))
29. [ex_case_unitedpa_aaer4542_t3](#ex_case_unitedpa_aaer4542_t3) — **UNITED PARCEL SERVICE INC** (Task 3 (fraud pattern))
30. [ex_case_saexplor_aaer4402_t3](#ex_case_saexplor_aaer4402_t3) — **SAExploration Holdings, Inc.** (Task 3 (fraud pattern))
31. [ex_case_weatherf_aaer3806_t3](#ex_case_weatherf_aaer3806_t3) — **Weatherford International Corp** (Task 3 (fraud pattern))
32. [ex_case_subaye_aaer3458_t3](#ex_case_subaye_aaer3458_t3) — **Subaye, Inc.** (Task 3 (fraud pattern))
33. [ex_case_supermic_aaer4161_t3](#ex_case_supermic_aaer4161_t3) — **Super Micro Computer, Inc.** (Task 3 (fraud pattern))
34. [ex_case_truenort_aaer3478_t3](#ex_case_truenort_aaer3478_t3) — **True North Finance Corp.** (Task 3 (fraud pattern))

---
## <a id='ex_case_medifast_aaer3487_t3'></a>Item 1 of 34 — MEDIFAST INC: Task 3 (fraud pattern)

- **Example ID:** `ex_case_medifast_aaer3487_t3`
- **Case / Issuer:** MEDIFAST INC (CIK `0000910329`)
- **SEC Release:** AAER-3487 (2013-09-18) — https://www.sec.gov/files/litigation/admin/2013/34-70448.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. In March 2010, Medifast restated its financial statements for 2006, 2007, and 2008 (“2010 Restatement”). The 2010 Restatement was required because Medifast had improperly accounted for its income tax provision for the affected years, which resulted in material understatements of its income tax expense and material overstatements of its net income after tax. Medifast’s inaccurate financial statements resulted in part from improper accounting that did not comply with generally accepted accounting principles (“GAAP”), and from a deficient system of internal controls that failed to ensure the appropriate recording and reporting of its income tax expense. 2. Soon after its 2010 Restatement, Medifast engaged a new auditing firm. During Medifast’s 2010 audit, this firm identified additional material errors related to Medifast’s revenue recognition and expense recognition accounting. In April 2011, Medifast restated its financial statements for 2008 and 2009 to correct material misstatements of its revenue and expenses for those years (“2011 Restatement”). These material misstatements also resulted from improper accounting that did not comply with GAAP, and from a deficient system of internal controls that failed to ensure the appropriate recording and reporting of Medifast’s revenue and expenses. 3. Medifast’s improper accounting practices and internal controls deficiencies resulted in Medifast filing periodic reports with the Commission for the years 2006 through 2009 which materially overstated its income and understated its expenses. As a result, Medifast violated Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 12b-20 and 13a-1 thereunder.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_medifast_aaer3487_t3_0`
- Document: AAER order / release — dated 2013-09-18
- SEC URL: https://www.sec.gov/files/litigation/admin/2013/34-70448.pdf
- Where: page 2 of 8
- Find via Ctrl+F: search the source for: “1. In March 2010, Medifast restated its financial statements…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. In March 2010, Medifast restated its financial statements for 2006, 2007, and 2008
> (“2010 Restatement”).  The 2010 Restatement was required because Medifast had improperly
> accounted for its income tax provision for the affected years, which resulted in material
> understatements of its income tax expense and material overstatements of its net income after tax.
> Medifast’s inaccurate financial statements resulted in part from improper accounting that did not
> comply with generally accepted accounting principles (“GAAP”), and from a deficient system of
> internal controls that failed to ensure the appropriate recording and reporting of its income tax
> expense.
> 
> 2. Soon after its 2010 Restatement, Medifast engaged a new auditing firm.  During
> Medifast’s 2010 audit, this firm identified additional material errors related to Medifast’s revenue
> recognition and expense recognition accounting.  In April 2011, Medifast restated its financial
> statements for 2008 and 2009 to correct material misstatements of its revenue and expenses for
> those years (“2011 Restatement”).  These material misstatements also resulted from improper
> accounting that did not comply with GAAP, and from a deficient system of internal controls that
> failed to ensure the appropriate recording and reporting of Medifast’s revenue and expenses.
> 
> 3. Medifast’s improper accounting practices and internal controls deficiencies resulted
> in Medifast filing periodic reports with the Commission for the years 2006 through 2009 which
> materially overstated its income and understated its expenses.  As a result, Medifast violated
> Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 12b-20 and 13a-1
> thereunder.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: The income tax provision was improperly accounted for, understating tax expense; later restatements also corrected revenue and expense recognition errors (multi-mechanism).
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: REVENUE_TIMING, EXPENSE_DEFERRAL | task_fit suggestion: boundary | Drafter noted alternatives: REVENUE_TIMING, EXPENSE_DEFERRAL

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
## <a id='ex_case_jdasoftw_aaer3585_t3'></a>Item 2 of 34 — JDA Software Group, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_jdasoftw_aaer3585_t3`
- **Case / Issuer:** JDA Software Group, Inc. (CIK `n/a`)
- **SEC Release:** AAER-3585 (2014-09-25) — https://www.sec.gov/files/litigation/admin/2014/34-73209.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
During the time period from fiscal year 2008 through the third quarter of fiscal year 2011, JDA Software Group, Inc. (“JDA”), a software solutions company, materially misstated its revenue, net income, and other financial metrics in certain of its annual and quarterly reports filed with the Commission and in certain of its earnings releases. In particular, JDA failed to properly record and report revenue from its software license sales in the correct accounting periods because it did not establish vendor specific objective evidence of fair value (“VSOE”) for Managed Services and certain types of consulting arrangements sold in conjunction with its software licenses. In addition, JDA failed to accurately record and report revenues from the sale of software licenses and certain services agreements that were linked to each other. JDA’s failures in these areas were caused by inadequate internal controls surrounding revenue recognition. JDA lacked adequate revenue recognition policies and procedures and failed to identify all service-related contracts needed for VSOE testing to determine the fair value of certain services. Ultimately, in August 2012, JDA restated its financial results for fiscal years 2008 through the third quarter of fiscal year 2011, and in its restatement acknowledged, among other things, material weaknesses in its internal controls over financial reporting. By engaging in the foregoing conduct, JDA violated the reporting, books and records, and internal controls provisions of the federal securities laws, namely Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 12b-20, 13a-1, 13a-11, and 13a-13 thereunder. RESPONDENT JDA Software Group, Inc. (“JDA”), a Delaware corporation headquartered in Scottsdale, Arizona, is a leading provider of business software solutions for a broad range of industry groups ranging from foods, manufacturing, retail, government and defense contracting. In December 2012, JDA was acquired by RedPrairie, a privately held software company for approximately $1.9 billion. Both JDA and RedPrairie are owned by New Mountain Capital, LLC, a private investment company. Prior to its acquisition by RedPrairie, JDA’s common stock was registered with the Commission pursuant to Section 12(b) of the Securities Act of 1933 (“Securities Act”) and traded on the NASDAQ Global Select Market. Since JDA had stock registered under Section 12 of the Securities Act, it was required to file reports with the Commission pursuant to Sections 13(a) of the Exchange Act. [...] 1. In 1997, the American Institute of Certified Public Accountants (“AICPA”) issued Statement of Position 97-2, Software – Revenue Recognition (“SOP 97-2”), the first industry- specific GAAP guidance on revenue recognition for software and software-related products. Following the issuance of SOP 97-2, the AICPA also released numerous standards and Technical Practice Aids (“TPAs”) clarifying specific aspects of software revenue recognition. In June 2009, existing GAAP pronouncements were codified into the Accounting Standards Codification, effective for interim and annual periods ending after September 15, 2009. SOP 97-2, its related amendments and related TPAs were codified at ASC 985-605 (hereinafter “ASC 985-605”). 2. JDA’s business involved selling computer software licenses and services related to those software licenses to various customers located throughout the world. The primary related services were: (i) Managed (Hosting/Cloud) Services; (ii) Consulting Services; (iii) Post Contract Customer Support (Maintenance); and (iv) Education/Training. Managed Services involved, among other things, JDA hosting the software for customers on JDA’s servers. Consulting Services involves assisting customers in all phases of systems implementation, inclu
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_jdasoftw_aaer3585_t3_0`
- Document: AAER order / release — dated 2014-09-25
- SEC URL: https://www.sec.gov/files/litigation/admin/2014/34-73209.pdf
- Where: page 2 of 9
- Find via Ctrl+F: search the source for: “During the time period from fiscal year 2008 through…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> During the time period from fiscal year 2008 through the third quarter of fiscal year 2011,
> JDA Software Group, Inc. (“JDA”), a software solutions company, materially misstated its revenue,
> net income, and other financial metrics in certain of its annual and quarterly reports filed with the
> Commission and in certain of its earnings releases.  In particular, JDA failed to properly record and
> report revenue from its software license sales in the correct accounting periods because it did not
> establish vendor specific objective evidence of fair value (“VSOE”) for Managed Services and
> certain types of consulting arrangements sold in conjunction with its software licenses.  In addition,
> JDA failed to accurately record and report revenues from the sale of software licenses and certain
> services agreements that were linked to each other.  JDA’s failures in these areas were caused by
> inadequate internal controls surrounding revenue recognition.  JDA lacked adequate revenue
> recognition policies and procedures and failed to identify all service-related contracts needed for
> VSOE testing to determine the fair value of certain services.
> 
>  Ultimately, in August 2012, JDA restated its financial results for fiscal years 2008 through
> the third quarter of fiscal year 2011, and in its restatement acknowledged, among other things,
> material weaknesses in its internal controls over financial reporting.  By engaging in the foregoing
> conduct, JDA violated the reporting, books and records, and internal controls provisions of the
> federal securities laws, namely Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act
> and Rules 12b-20, 13a-1, 13a-11, and 13a-13 thereunder.
> 
> RESPONDENT
> 
>  JDA Software Group, Inc. (“JDA”), a Delaware corporation headquartered in Scottsdale,
> Arizona, is a leading provider of business software solutions for a broad range of industry groups
> ranging from foods, manufacturing, retail, government and defense contracting.  In December 2012,
> JDA was acquired by RedPrairie, a privately held software company for approximately $1.9 billion.
> Both JDA and RedPrairie are owned by New Mountain Capital, LLC, a private investment
> company.  Prior to its acquisition by RedPrairie, JDA’s common stock was registered with the
> Commission pursuant to Section 12(b) of the Securities Act of 1933 (“Securities Act”) and traded
> on the NASDAQ Global Select Market.  Since JDA had stock registered under Section 12 of the
> Securities Act, it was required to file reports with the Commission pursuant to Sections 13(a) of the
> Exchange Act.

**[model-visible source]** `Evidence ID: ev_case_jdasoftw_aaer3585_t3_1`
- Document: AAER order / release — dated 2014-09-25
- SEC URL: https://www.sec.gov/files/litigation/admin/2014/34-73209.pdf
- Where: page 3 of 9
- Find via Ctrl+F: search the source for: “1. In 1997, the American Institute of Certified Public…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1.  In 1997, the American Institute of Certified Public Accountants (“AICPA”) issued
> Statement of Position 97-2, Software – Revenue Recognition (“SOP 97-2”), the first industry-
> specific GAAP guidance on revenue recognition for software and software-related products.
> Following the issuance of SOP 97-2, the AICPA also released numerous standards and Technical
> Practice Aids (“TPAs”) clarifying specific aspects of software revenue recognition.   In June 2009,
> existing GAAP pronouncements were codified into the Accounting Standards Codification,
> effective for interim and annual periods ending after September 15, 2009.  SOP 97-2, its related
> amendments and related TPAs were codified at ASC 985-605 (hereinafter “ASC 985-605”).
> 2. JDA’s business involved selling computer software licenses and services related to
> those software licenses to various customers located throughout the world.  The primary related
> services were: (i) Managed (Hosting/Cloud) Services; (ii) Consulting Services; (iii) Post Contract
> Customer Support (Maintenance); and (iv) Education/Training.  Managed Services involved,
> among other things, JDA hosting the software for customers on JDA’s servers.  Consulting
> Services involves assisting customers in all phases of systems implementation, inclu

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Software licence revenue was recorded in the wrong periods because fair-value evidence for bundled services was not established.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['revenue recogni']; ACCOUNTING_ESTIMATE: ['fair value']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_keyuanpe_aaer3447_t3'></a>Item 3 of 34 — Keyuan Petrochemicals, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_keyuanpe_aaer3447_t3`
- **Case / Issuer:** Keyuan Petrochemicals, Inc. (CIK `n/a`)
- **SEC Release:** AAER-3447 (2013-02-28) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22627
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
The Securities and Exchange Commission ("Commission") today charged Keyuan Petrochemicals, Inc., a China-based issuer formed through a reverse merger in April 2010, with violations of the anti-fraud, reporting, books and records, and internal control provisions of the federal securities laws. The SEC further charged Aichun Li, Keyuan's former Chief Financial Officer, with aiding and abetting Keyuan's reporting and books and records violations and for failing to implement internal accounting controls. Keyuan and Li have agreed to settle the SEC's claims against them. According to the SEC's complaint, between May 2010 and January 2011, in what was its first year as a U.S. public company, Keyuan systematically failed to disclose in its SEC filings numerous material related party transactions, as required by U.S. Generally Accepted Accounting Principles ("GAAP") and Commission rules and regulations. The related parties included the company's three founding and controlling shareholders, including its current Chief Executive Officer, entities controlled by or affiliated with these persons, and entities controlled by Keyuan's management or their family members. The related party transactions included sales of products, purchases of raw materials, loan guarantees, and short term financing. Keyuan also operated an off-balance sheet cash account that was kept off the company's books by the former Vice President of Accounting. The account was used to pay for various items, including cash bonuses for senior officers and reimbursements to the CEO for business expenses, including travel, entertainment, and rent for an apartment. The account was also used to fund giftsâ"both cash and non-cashâ"for Chinese government officials. By failing to properly record these transactions on the company's books and records, the company misstated its reported balances in its financial statements filed with the Commission. The SEC further alleges that Keyuan's then-CFO Aichun Li, a resident of North Carolina, played a role in the company's failure to disclose the related party transactions. Li was hired to ensure the company's compliance with U.S. accounting and financial reporting regulations, and she received information and encountered red flags that should have indicated that the company was not properly identifying or disclosing related party transactions. Despite such knowledge, Li signed Keyuan's registration statements and quarterly reports that failed to disclose material related party transactions.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_keyuanpe_aaer3447_t3_0`
- Document: AAER order / release — dated 2013-02-28
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22627
- Where: page n/a
- Find via Ctrl+F: search the source for: “The Securities and Exchange Commission ("Commission") today charged Keyuan…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> The Securities and Exchange Commission ("Commission") today charged Keyuan Petrochemicals, Inc., a China-based issuer formed through a reverse merger in April 2010, with violations of the anti-fraud, reporting, books and records, and internal control provisions of the federal securities laws. The SEC further charged Aichun Li, Keyuan's former Chief Financial Officer, with aiding and abetting Keyuan's reporting and books and records violations and for failing to implement internal accounting controls. Keyuan and Li have agreed to settle the SEC's claims against them.
> 
> According to the SEC's complaint, between May 2010 and January 2011, in what was its first year as a U.S. public company, Keyuan systematically failed to disclose in its SEC filings numerous material related party transactions, as required by U.S. Generally Accepted Accounting Principles ("GAAP") and Commission rules and regulations. The related parties included the company's three founding and controlling shareholders, including its current Chief Executive Officer, entities controlled by or affiliated with these persons, and entities controlled by Keyuan's management or their family members. The related party transactions included sales of products, purchases of raw materials, loan guarantees, and short term financing.
> 
> Keyuan also operated an off-balance sheet cash account that was kept off the company's books by the former Vice President of Accounting. The account was used to pay for various items, including cash bonuses for senior officers and reimbursements to the CEO for business expenses, including travel, entertainment, and rent for an apartment. The account was also used to fund giftsâ"both cash and non-cashâ"for Chinese government officials. By failing to properly record these transactions on the company's books and records, the company misstated its reported balances in its financial statements filed with the Commission.
> 
> The SEC further alleges that Keyuan's then-CFO Aichun Li, a resident of North Carolina, played a role in the company's failure to disclose the related party transactions. Li was hired to ensure the company's compliance with U.S. accounting and financial reporting regulations, and she received information and encountered red flags that should have indicated that the company was not properly identifying or disclosing related party transactions. Despite such knowledge, Li signed Keyuan's registration statements and quarterly reports that failed to disclose material related party transactions.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: Material related-party transactions with the controlling shareholders were left out of the company's filings; the misconduct is an omission in disclosure rather than a booked entry.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: boundary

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
## <a id='ex_case_ocwenfin_aaer3733_t3'></a>Item 4 of 34 — Ocwen Financial Corp.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_ocwenfin_aaer3733_t3`
- **Case / Issuer:** Ocwen Financial Corp. (CIK `n/a`)
- **SEC Release:** AAER-3733 (2016-01-20) — https://www.sec.gov/files/litigation/admin/2016/34-76938.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This matter involves Ocwen’s related party transactions and its valuation of certain related company liabilities from 2012 to 2014. First, Ocwen disclosed that it had policies, procedures and practices that, among other things, required that its then-Executive Chairman of the Board (the “Executive Chairman”), who also served as the Chairman of the Board of two related companies, Home Loan Servicing Solutions Ltd. (“HLSS”) and Altisource Portfolio Solutions S.A. (“Altisource”), be recused from approving transactions with HLSS and Altisource. In fact, there were no written policies or procedures regarding recusal and the practice that existed was flawed, inconsistent, and ad hoc. Second, Ocwen’s erroneous valuations of its financing liability on certain mortgage servicing rights sold to HLSS contributed to Ocwen materially misstating its financial results for the last three quarters in 2013 and the first quarter of 2014. These misstatements resulted from an internal accounting controls failure that caused the company to rely on a valuation methodology that did not conform to U.S. Generally Accepted Accounting Principles (“GAAP”). 2. In its Form 10-K for the year 2012, Ocwen disclosed in the 1A “Risk Factors” section that it had “adopted policies, procedures and practices to avoid potential conflicts involving significant transactions with related parties such as Altisource, including [the Executive Chairman’s] recusal from negotiations regarding, and credit committee and board approvals of such transactions.” In the same section of its Form 10-K for the year 2013, Ocwen similarly disclosed that it had “adopted policies, procedures and practices to avoid potential conflicts with respect to [its] dealings with Altisource [and] HLSS [among other related entities], including [its] Executive Chairman recusing himself from negotiations regarding, and approvals of, transactions with these entities.” The Executive Chairman’s recusal was to be one of several safeguards against potential conflicts due to his multiple roles at Ocwen and its related entities. 3. Ocwen had no written related party transactions policies or procedures. And, although the Executive Chairman had a practice of recusing himself from negotiations and certain approvals of related party transactions, that practice was inconsistent and ad hoc. Ocwen therefore failed to devise and maintain its disclosed internal controls sufficient to ensure that the Executive Chairman recused himself from all approvals involving potential conflicts of interest in Ocwen’s related party transactions. 4. Due to these control failures, the Executive Chairman repeatedly approved transactions between Ocwen and HLSS in both his Ocwen- and HLSS-related capacities. In addition, as to Altisource, the Executive Chairman voted, as a member of the Ocwen Board of Directors, to approve a $75 million bridge loan from Altisource to Ocwen. And, due to other internal accounting control deficiencies, Ocwen had either no documentation or insufficient documentation of approvals of five transactions between Ocwen and HLSS. 5. Separately, Ocwen materially misstated its net income for three quarters in 2013 and the first quarter of 2014 by relying on HLSS’s improper valuation of rights to mortgage servicing rights (“Rights to MSRs”) that were acquired from Ocwen and still accounted for by Ocwen as a financing liability. Although Ocwen reported that it accounted for the Rights to MSRs at amortized cost and that the carrying value of the Rights to MSRs “approximate[d] fair value,” the valuation for the Rights to MSRs assigned by HLSS was not a fair value estimate. 3 Ocwen’s Executive Chairman anticipated that the variance between the HLSS valuation and a fair value estimate provided by a third party would be significant; however, he did not share his views with anyone at Ocwen or with Ocwen’s external auditors. In addition, Ocwen’s management and its Audit Committee failed to adequately review whether HLSS’s valuation methodology, which Ocwen relied upon, complied with GAAP.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_ocwenfin_aaer3733_t3_0`
- Document: AAER order / release — dated 2016-01-20
- SEC URL: https://www.sec.gov/files/litigation/admin/2016/34-76938.pdf
- Where: page 2 of 12
- Find via Ctrl+F: search the source for: “1. This matter involves Ocwen’s related party transactions and…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. This matter involves Ocwen’s related party transactions and its valuation of
> certain related company liabilities from 2012 to 2014. First, Ocwen disclosed that it had policies,
> procedures and practices that, among other things, required that its then-Executive Chairman of
> the Board (the “Executive Chairman”), who also served as the Chairman of the Board of two
> related companies, Home Loan Servicing Solutions Ltd. (“HLSS”) and Altisource Portfolio
> Solutions S.A. (“Altisource”), be recused from approving transactions with HLSS and
> Altisource. In fact, there were no written policies or procedures regarding recusal and the
> practice that existed was flawed, inconsistent, and ad hoc. Second, Ocwen’s erroneous valuations
> of its financing liability on certain mortgage servicing rights sold to HLSS contributed to Ocwen
> materially misstating its financial results for the last three quarters in 2013 and the first quarter of
> 2014. These misstatements resulted from an internal accounting controls failure that caused the
> company to rely on a valuation methodology that did not conform to U.S. Generally Accepted
> Accounting Principles (“GAAP”).
> 2. In its Form 10-K for the year 2012, Ocwen disclosed in the 1A “Risk Factors”
> section that it had “adopted policies, procedures and practices to avoid potential conflicts
> involving significant transactions with related parties such as Altisource, including [the
> Executive Chairman’s] recusal from negotiations regarding, and credit committee and board
> approvals of such transactions.” In the same section of its Form 10-K for the year 2013, Ocwen
> similarly disclosed that it had “adopted policies, procedures and practices to avoid potential
> conflicts with respect to [its] dealings with Altisource [and] HLSS [among other related entities],
> including [its] Executive Chairman recusing himself from negotiations regarding, and approvals
> of, transactions with these entities.” The Executive Chairman’s recusal was to be one of several
> safeguards against potential conflicts due to his multiple roles at Ocwen and its related entities.
> 3. Ocwen had no written related party transactions policies or procedures. And,
> although the Executive Chairman had a practice of recusing himself from negotiations and
> certain approvals of related party transactions, that practice was inconsistent and ad hoc. Ocwen
> therefore failed to devise and maintain its disclosed internal controls sufficient to ensure that the
> Executive Chairman recused himself from all approvals involving potential conflicts of interest
> in Ocwen’s related party transactions.
> 4. Due to these control failures, the Executive Chairman repeatedly approved
> transactions between Ocwen and HLSS in both his Ocwen- and HLSS-related capacities. In
> addition, as to Altisource, the Executive Chairman voted, as a member of the Ocwen Board of
> Directors, to approve a $75 million bridge loan from Altisource to Ocwen. And, due to other
> internal accounting control deficiencies, Ocwen had either no documentation or insufficient
> documentation of approvals of five transactions between Ocwen and HLSS.
> 5. Separately, Ocwen materially misstated its net income for three quarters in 2013
> and the first quarter of 2014 by relying on HLSS’s improper valuation of rights to mortgage
> servicing rights (“Rights to MSRs”) that were acquired from Ocwen and still accounted for by
> Ocwen as a financing liability. Although Ocwen reported that it accounted for the Rights to
> MSRs at amortized cost and that the carrying value of the Rights to MSRs “approximate[d] fair
> value,” the valuation for the Rights to MSRs assigned by HLSS was not a fair value estimate. 
>  3
> 
> Ocwen’s Executive Chairman anticipated that the variance between the HLSS valuation and a
> fair value estimate provided by a third party would be significant; however, he did not share his
> views with anyone at Ocwen or with Ocwen’s external auditors. In addition, Ocwen’s
> management and its Audit Committee failed to adequately review whether HLSS’s valuation
> methodology, which Ocwen relied upon, complied with GAAP.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: A financing liability tied to mortgage servicing rights was valued erroneously; inaccurate related-party policy disclosures were a second finding.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: NARRATIVE_DISTORTION | task_fit suggestion: boundary | Drafter noted alternatives: NARRATIVE_DISTORTION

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
## <a id='ex_case_l3techno_aaer3844_t3'></a>Item 5 of 34 — L3 Technologies, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_l3techno_aaer3844_t3`
- **Case / Issuer:** L3 Technologies, Inc. (CIK `n/a`)
- **SEC Release:** AAER-3844 (2017-01-11) — https://www.sec.gov/files/litigation/admin/2017/34-79772.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. These proceedings arise out of L3’s failure to maintain books, records and accounts that accurately reflected the transaction and dispositions of its assets, and for failing to maintain a sufficient system of internal accounting controls. These failures relate to L3’s Army Sustainment Division (“ASD”) improperly recording $17.9 million in revenue at the time based on invoices associated with unresolved claims against the U.S. Army that were created in L3’s internal accounting system but not delivered to the customer. 2. Employees aware of creating these invoices immediately reported concerns regarding potential violations of L3’s accounting policies and internal accounting controls to L3’s internal ethics department, which undertook a prompt review. But the review was not conducted in a sufficient and effective manner due in part to a failure by ethics investigators to adequately understand the billing process involved and their misinterpretation of statements made by witnesses. 3. As a consequence, it was not until June 2014 that L3 discovered the invoices that ASD had created in connection with unresolved claims but that had not been delivered. Based on a subsequent internal investigation, L3 concluded it had material weaknesses in its Internal Control Over Financial Reporting (“ICFR”) for the fiscal year ended December 31, 2013 and the end of the fiscal quarter ended March 28, 2014, and the company revised its financial statements from 2011 through 2014. RESPONDENT 4. L3, a Delaware corporation based in New York, New York, is a prime contractor for various foreign and U.S. Government agencies, including the U.S. Department of Defense. L3’s securities are registered with the Commission pursuant to Section 12(b) of the Exchange Act, and its securities trade on the New York Stock Exchange under the symbol LLL. FACTS The C-12 Contract 5. L3 contracted to maintain, through its subsidiary Vertex and later ASD, a fleet of approximately 100 fixed-wing C-12 airplanes for the U.S. Army at bases in the United States and around the world pursuant to a contract referred to as the “C-12 Contract.” The C-12 Contract had an approximately five-year term, commencing on June 2, 2010, and ending on January 31, 2015. In 2013, executives at ASD, the L3 division that managed the contract, realized that it had low margins, and in mid-2013, they realized that the contract was projected to lose money for the fiscal [...] 6. In or around August 2013, executives at ASD developed a “Revenue Recovery Initiative,” which had the purpose of identifying work performed under the C-12 Contract but that had not been billed to the U.S. Army, and then developing a plan to bill the U.S. Army for that work. By November 2013, ASD determined that approximately $50 million in work had been performed on the C-12 Contract but not billed. 7. Because of the complicated nature of the services performed under the contract, and the need for the U.S. Army to verify the work performed, L3 and the U.S. Army did not reach an agreement on payment of the unbilled items by the end of 2013. Creation of Invoices 8. Facing pressure from certain supervisors, in December 2013, the VP of Finance at ASD requested that certain ASD employees generate approximately 69 invoices on performed but unbilled work related to the C-12 Contract, but refrain from delivering them to the U.S. Army. ASD recognized an additional $17.9 million in revenue at the time based on the undelivered invoices, enabling ASD to barely satisfy the target required in order to qualify for management incentive bonuses. 9. L3’s revenue reco
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_l3techno_aaer3844_t3_0`
- Document: AAER order / release — dated 2017-01-11
- SEC URL: https://www.sec.gov/files/litigation/admin/2017/34-79772.pdf
- Where: page 2 of 7
- Find via Ctrl+F: search the source for: “1. These proceedings arise out of L3’s failure to…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. These proceedings arise out of L3’s failure to maintain books, records and accounts
> that accurately reflected the transaction and dispositions of its assets, and for failing to maintain a
> sufficient system of internal accounting controls.  These failures relate to L3’s Army Sustainment
> Division (“ASD”) improperly recording $17.9 million in revenue at the time based on invoices
> associated with unresolved claims against the U.S. Army that were created in L3’s internal
> accounting system but not delivered to the customer.
> 2. Employees aware of creating these invoices immediately reported concerns
> regarding potential violations of L3’s accounting policies and internal accounting controls to L3’s
> internal ethics department, which undertook a prompt review.  But the review was not conducted in
> a sufficient and effective manner due in part to a failure by ethics investigators to adequately
> understand the billing process involved and their misinterpretation of statements made by
> witnesses.
> 3. As a consequence, it was not until June 2014 that L3 discovered the invoices that
> ASD had created in connection with unresolved claims but that had not been delivered.  Based on a
> subsequent internal investigation, L3 concluded it had material weaknesses in its Internal Control
> Over Financial Reporting (“ICFR”) for the fiscal year ended December 31, 2013 and the end of the
> fiscal quarter ended March 28, 2014, and the company revised its financial statements from 2011
> through 2014.
> RESPONDENT
> 4. L3, a Delaware corporation based in New York, New York, is a prime contractor
> for various foreign and U.S. Government agencies, including the U.S. Department of Defense.
> L3’s securities are registered with the Commission pursuant to Section 12(b) of the Exchange Act,
> and its securities trade on the New York Stock Exchange under the symbol LLL.
> FACTS
> The C-12 Contract
> 5. L3 contracted to maintain, through its subsidiary Vertex and later ASD, a fleet of
> approximately 100 fixed-wing C-12 airplanes for the U.S. Army at bases in the United States and
> around the world pursuant to a contract referred to as the “C-12 Contract.”  The C-12 Contract had
> an approximately five-year term, commencing on June 2, 2010, and ending on January 31, 2015.
> In 2013, executives at ASD, the L3 division that managed the contract, realized that it had low
> margins, and in mid-2013, they realized that the contract was projected to lose money for the fiscal

**[model-visible source]** `Evidence ID: ev_case_l3techno_aaer3844_t3_1`
- Document: AAER order / release — dated 2017-01-11
- SEC URL: https://www.sec.gov/files/litigation/admin/2017/34-79772.pdf
- Where: page 3 of 7; order paragraph ≈5 (approximate; check the page)
- Find via Ctrl+F: search the source for: “6. In or around August 2013, executives at ASD…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 6. In or around August 2013, executives at ASD developed a “Revenue Recovery
> Initiative,” which had the purpose of identifying work performed under the C-12 Contract but that
> had not been billed to the U.S. Army, and then developing a plan to bill the U.S. Army for that
> work.  By November 2013, ASD determined that approximately $50 million in work had been
> performed on the C-12 Contract but not billed.
> 7. Because of the complicated nature of the services performed under the contract, and
> the need for the U.S. Army to verify the work performed, L3 and the U.S. Army did not reach an
> agreement on payment of the unbilled items by the end of 2013.
> Creation of Invoices
> 8. Facing pressure from certain supervisors, in December 2013, the VP of Finance at
> ASD requested that certain ASD employees generate approximately 69 invoices on performed but
> unbilled work related to the C-12 Contract, but refrain from delivering them to the U.S. Army.
> ASD recognized an additional $17.9 million in revenue at the time based on the undelivered
> invoices, enabling ASD to barely satisfy the target required in order to qualify for management
> incentive bonuses.
> 9. L3’s revenue reco

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Revenue was recorded from invoices for unresolved claims that were created in the accounting system but never delivered to the customer.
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

---
## <a id='ex_case_lordstow_aaer4490_t3'></a>Item 6 of 34 — Lordstown Motors Corp.: Task 3 (fraud pattern)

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
- Drafter note: release text (no summary heading)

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

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: Filings and public statements misrepresented the company's plans and progress for its electric pickup truck.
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
## <a id='ex_case_orrstown_aaer3807_t3'></a>Item 7 of 34 — ORRSTOWN FINANCIAL SERVICES INC: Task 3 (fraud pattern)

- **Example ID:** `ex_case_orrstown_aaer3807_t3`
- **Case / Issuer:** ORRSTOWN FINANCIAL SERVICES INC (CIK `0000826154`)
- **SEC Release:** AAER-3807 (2016-09-27) — https://www.sec.gov/files/litigation/admin/2016/33-10222.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. Orrstown Financial Services, Inc., is a publicly traded bank holding company whose principal business activity consists of owning and supervising its wholly owned subsidiary, Orrstown Bank (collectively, “Orrstown” or the “Bank”). Orrstown provides banking and bank related services, which include, among other things, commercial lending. As of December 31, 2010, approximately 75% of the Bank’s $964 million loan portfolio consisted of commercial loans. 2. In 2010, as Orrstown’s primary lending markets were experiencing a significant decline in real estate values, Orrstown incorrectly accounted for its commercial loans by not disclosing as much as approximately $69.5 million in loans as “impaired” in accordance with U.S. generally accepted accounting principles (“GAAP”). 3. GAAP states that a loan is “impaired” when, based on current information and events, it is probable that a creditor will be unable to collect all amounts due according to the contractual terms of the loan agreement. For purposes of its periodic reporting requirements, a company is required by GAAP to evaluate whether or not a loan is impaired and disclose the total amount of impaired loans. Once a loan is determined to be impaired, GAAP requires a company to estimate the uncollectible portion of the loan and record that amount as impairment loss in its financial statements. 4. Here, Orrstown did not comply with GAAP’s impaired loan disclosure requirements due to certain Respondents’ negligence and Orrstown’s lack of sufficient internal accounting controls. This failure resulted in material misstatements in Orrstown’s impaired loan [...] 5. Additionally, Orrstown (i) did not calculate loan losses in accordance with GAAP in connection with the filing of its Form 10-Q for the period ended June 30, 2011, (ii) incorrectly implemented a newly issued GAAP accounting pronouncement in connection with the filing of its Form 10-Q for the period ended June 30, 2011 in a manner that was not consistent with the new standard, and (iii) incorrectly applied GAAP when calculating fair value for certain collateral in connection with its impairment analyses for its Form 10-Q for the periods ended June 30, 2010 and September 30, 2010. 6. As a result of the conduct described herein, Orrstown violated Sections 17(a)(2) and 17(a)(3) of the Securities Act, the reporting provisions of Section 13(a) of the Exchange Act and Rules 12b-20, 13a-1, and 13a-13 thereunder, the books and records provisions of Section 13(b)(2)(A) of the Exchange Act, and the internal accounting control provisions of Section 13(b)(2)(B) of the Exchange Act. 7. As a result of the conduct described herein, Respondents Thomas R. Quinn, Jr., Orrstown’s Chief Executive Officer, Bradley S. Everly, Orrstown’s former Chief Financial Officer, and Jeffrey W. Embly, Orrstown’s former Chief Credit Officer, violated Securities Act Sections 17(a)(2) and 17(a)(3) and Exchange Act Rule 13b2-1, and caused Respondent Orrstown to violate Exchange Act Sections 13(a), 13(b)(2)(A) and (B), and Rules 12b-20, 13a-1, and 13a- 13 thereunder. Respondents Quinn and Everly also violated Exchange Act Rule 13a-14. Respondent Douglas P. Barton, Orrstown’s Chief Accounting Officer, violated Exchange Act Rule 13b2-1 and caused Orrstown to violate Exchange Act Sections 13(a), 13(b)(2)(A) and (B), and Rules 12b-20 and 13a-13 thereunder. RESPONDENTS
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_orrstown_aaer3807_t3_0`
- Document: AAER order / release — dated 2016-09-27
- SEC URL: https://www.sec.gov/files/litigation/admin/2016/33-10222.pdf
- Where: page 2 of 17
- Find via Ctrl+F: search the source for: “1. Orrstown Financial Services, Inc., is a publicly traded…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. Orrstown Financial Services, Inc., is a publicly traded bank holding company
> whose principal business activity consists of owning and supervising its wholly owned
> subsidiary, Orrstown Bank (collectively, “Orrstown” or the “Bank”). Orrstown provides banking
> and bank related services, which include, among other things, commercial lending. As of
> December 31, 2010, approximately 75% of the Bank’s $964 million loan portfolio consisted of
> commercial loans.
> 2. In 2010, as Orrstown’s primary lending markets were experiencing a significant
> decline in real estate values, Orrstown incorrectly accounted for its commercial loans by not
> disclosing as much as approximately $69.5 million in loans as “impaired” in accordance with
> U.S. generally accepted accounting principles (“GAAP”).
> 3. GAAP states that a loan is “impaired” when, based on current information and
> events, it is probable that a creditor will be unable to collect all amounts due according to the
> contractual terms of the loan agreement. For purposes of its periodic reporting requirements, a
> company is required by GAAP to evaluate whether or not a loan is impaired and disclose the
> total amount of impaired loans. Once a loan is determined to be impaired, GAAP requires a
> company to estimate the uncollectible portion of the loan and record that amount as impairment
> loss in its financial statements.
> 4. Here, Orrstown did not comply with GAAP’s impaired loan disclosure
> requirements due to certain Respondents’ negligence and Orrstown’s lack of sufficient internal
> accounting controls. This failure resulted in material misstatements in Orrstown’s impaired loan

**[model-visible source]** `Evidence ID: ev_case_orrstown_aaer3807_t3_1`
- Document: AAER order / release — dated 2016-09-27
- SEC URL: https://www.sec.gov/files/litigation/admin/2016/33-10222.pdf
- Where: page 3 of 17; order paragraph ≈4 (approximate; check the page)
- Find via Ctrl+F: search the source for: “5. Additionally, Orrstown (i) did not calculate loan losses…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 5. Additionally, Orrstown (i) did not calculate loan losses in accordance with GAAP
> in connection with the filing of its Form 10-Q for the period ended June 30, 2011, (ii) incorrectly
> implemented a newly issued GAAP accounting pronouncement in connection with the filing of
> its Form 10-Q for the period ended June 30, 2011 in a manner that was not consistent with the
> new standard, and (iii) incorrectly applied GAAP when calculating fair value for certain
> collateral in connection with its impairment analyses for its Form 10-Q for the periods ended
> June 30, 2010 and September 30, 2010.
> 6. As a result of the conduct described herein, Orrstown violated Sections 17(a)(2)
> and 17(a)(3) of the Securities Act, the reporting provisions of Section 13(a) of the Exchange Act
> and Rules 12b-20, 13a-1, and 13a-13 thereunder, the books and records provisions of Section
> 13(b)(2)(A) of the Exchange Act, and the internal accounting control provisions of Section
> 13(b)(2)(B) of the Exchange Act.
> 7. As a result of the conduct described herein, Respondents Thomas R. Quinn, Jr.,
> Orrstown’s Chief Executive Officer, Bradley S. Everly, Orrstown’s former Chief Financial
> Officer, and Jeffrey W. Embly, Orrstown’s former Chief Credit Officer, violated Securities Act
> Sections 17(a)(2) and 17(a)(3) and Exchange Act Rule 13b2-1, and caused Respondent Orrstown
> to violate Exchange Act Sections 13(a), 13(b)(2)(A) and (B), and Rules 12b-20, 13a-1, and 13a-
> 13 thereunder. Respondents Quinn and Everly also violated Exchange Act Rule 13a-14.
> Respondent Douglas P. Barton, Orrstown’s Chief Accounting Officer, violated Exchange Act
> Rule 13b2-1 and caused Orrstown to violate Exchange Act Sections 13(a), 13(b)(2)(A) and (B),
> and Rules 12b-20 and 13a-13 thereunder.
> RESPONDENTS

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: Commercial loans that met the definition of impaired were not identified as impaired.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: NARRATIVE_DISTORTION | task_fit suggestion: boundary | Drafter noted alternatives: NARRATIVE_DISTORTION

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
## <a id='ex_case_manitexi_aaer4177_t3'></a>Item 8 of 34 — Manitex International, Inc.: Task 3 (fraud pattern)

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
- Drafter note: order summary section (T3-R5)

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
- Drafter note: order summary section (T3-R5)

> 4. As a result of the conduct described above, Manitex violated Section 17(a) of the
> Securities Act, Sections 10(b), 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules
> 10b-5, 12b-20, 13a-1, and 13a-13 thereunder.
> RESPONDENT
> 5. Manitex International,

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Related-party entities were used in fraudulent accounting practices during business downturns.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: NARRATIVE_DISTORTION | task_fit suggestion: boundary | Drafter noted alternatives: NARRATIVE_DISTORTION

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
## <a id='ex_case_stonemor_aaer4107_t3'></a>Item 9 of 34 — Stonemor Partners L.P.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_stonemor_aaer4107_t3`
- **Case / Issuer:** Stonemor Partners L.P. (CIK `n/a`)
- **SEC Release:** AAER-4107 (2019-12-12) — https://www.sec.gov/files/litigation/admin/2019/34-87732.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. These proceedings involve violations of the reporting, books and records, internal accounting controls and related provisions of the federal securities laws by StoneMor Partners L.P. (“StoneMor”), a publicly traded master limited partnership (“MLP”) and owner and operator of cemeteries and funeral homes throughout the United States, and its general partner, StoneMor GP LLC (the “General Partner”). 2. Beginning in the fourth quarter of 2015, and continuing through at least the second quarter of 2016, the General Partner internally identified material issues concerning StoneMor’s two primary sources of cash flow—customer sales and short-term borrowings—which jeopardized the General Partner’s ability to operate and grow StoneMor’s business. Despite these issues, the Management’s Discussion & Analysis (“MD&A”) sections of StoneMor’s 2015 annual report on Form 10-K, and its quarterly reports for first and second quarter of 2016 on Forms 10-Q, did not include a discussion of material unfavorable trends and uncertainties concerning these two areas, as contemplated by Item 303 of Regulation S-K. As a result, investors and others were unable to fully assess StoneMor’s liquidity. 3. Additionally, between March 2014 and November 2016, StoneMor filed annual and quarterly reports on Forms 10-K and Forms 10-Q, respectively, that contained financial statements that did not materially comply with U.S. generally accepted accounting principles (“GAAP”). When StoneMor publicly announced its decision to restate its inaccurate financial statements, it disclosed that the GAAP reporting errors were the result of material weaknesses in its internal control over financial reporting (ICFR). These material weaknesses persisted for several years and caused StoneMor to be delinquent in filing nine consecutive quarterly and annual reports beginning with its 2016 annual report on Form 10-K and continuing through its 2018 annual report on Form 10-K. These delinquent filings likewise deprived investors and others of timely and material information concerning StoneMor’s results of operations and financial condition.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_stonemor_aaer4107_t3_0`
- Document: AAER order / release — dated 2019-12-12
- SEC URL: https://www.sec.gov/files/litigation/admin/2019/34-87732.pdf
- Where: page 2 of 9
- Find via Ctrl+F: search the source for: “1. These proceedings involve violations of the reporting, books…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. These proceedings involve violations of the reporting, books and records, internal
> accounting controls and related provisions of the federal securities laws by StoneMor Partners L.P.
> (“StoneMor”), a publicly traded master limited partnership (“MLP”) and owner and operator of
> cemeteries and funeral homes throughout the United States, and its general partner, StoneMor GP
> LLC (the “General Partner”).
> 
> 2. Beginning in the fourth quarter of 2015, and continuing through at least the second
> quarter of 2016, the General Partner internally identified material issues concerning StoneMor’s
> two primary sources of cash flow—customer sales and short-term borrowings—which jeopardized
> the General Partner’s ability to operate and grow StoneMor’s business.  Despite these issues, the
> Management’s Discussion & Analysis (“MD&A”) sections of StoneMor’s 2015 annual report on
> Form 10-K, and its quarterly reports for first and second quarter of 2016 on Forms 10-Q, did not
> include a discussion of material unfavorable trends and uncertainties concerning these two areas, as
> contemplated by Item 303 of Regulation S-K.  As a result, investors and others were unable to
> fully assess StoneMor’s liquidity.
> 
> 3. Additionally, between March 2014 and November 2016, StoneMor filed annual and
> quarterly reports on Forms 10-K and Forms 10-Q, respectively, that contained financial statements
> that did not materially comply with U.S. generally accepted accounting principles (“GAAP”).
> When StoneMor publicly announced its decision to restate its inaccurate financial statements, it
> disclosed that the GAAP reporting errors were the result of material weaknesses in its internal
> control over financial reporting (ICFR).  These material weaknesses persisted for several years and
> caused StoneMor to be delinquent in filing nine consecutive quarterly and annual reports beginning
> with its 2016 annual report on Form 10-K and continuing through its 2018 annual report on Form
> 10-K.  These delinquent filings likewise deprived investors and others of timely and material
> information concerning StoneMor’s results of operations and financial condition.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: MD&A sections did not disclose known problems with the partnership's two primary sources of cash flow.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `proposed_category_without_cues`: no NARRATIVE_DISTORTION definition cue occurs in the input

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_parknati_aaer3804_t3'></a>Item 10 of 34 — Park National Corporation: Task 3 (fraud pattern)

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
- Drafter note: order summary section (T3-R5)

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

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: The allowance for loan losses was understated by counting guarantor cash flows the bank did not expect to collect and by using improper collateral valuations.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['allowance', 'impairment']; EXPENSE_DEFERRAL: ['capitaliz']
- `info` `definition_keyword_trap`: 'impairment' present: appears in BOTH ACCOUNTING_ESTIMATE ('impairment judgments') and EXPENSE_DEFERRAL ('delayed impairment recognition'); guideline T3-R3

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_maxwellt_aaer3932_t3'></a>Item 11 of 34 — Maxwell Technologies, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_maxwellt_aaer3932_t3`
- **Case / Issuer:** Maxwell Technologies, Inc. (CIK `n/a`)
- **SEC Release:** AAER-3932 (2018-03-27) — https://www.sec.gov/files/litigation/admin/2018/33-10472.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. From December 2011 through January 2013, Maxwell, a California-based company that develops, manufactures, and markets energy storage and power delivery products, engaged in an accounting fraud scheme that improperly recognized over $19 million in revenue from future quarters in violation of U.S. Generally Accepted Accounting Principles (“GAAP”). Maxwell, an SEC recidivist, issued materially false and misleading statements about its revenue, revenue growth, and gross margins, and inflated its reported financial results to better meet analysts’ expectations. Maxwell did not have sufficient internal accounting controls to identify and properly account for its revenue throughout the relevant period. 2. Maxwell’s primary source of revenue growth during the relevant period was expected to come from ultracapacitors, essentially small energy storage and power delivery products used in automotive, heavy transportation, renewable energy, backup power, wireless communications and industrial and consumer electronics applications. Maxwell’s ultracapacitor revenue growth was material to analysts and investors and was highlighted in all press releases and earnings calls. 3. Maxwell, through Andrews, a former Senior Vice President of Sales and Maxwell officer, prematurely recorded ultracapacitor revenue as a result of his conduct and the failures of the company’s finance and accounting department controls. Maxwell, through Andrews, used several improper tactics to prematurely record revenue, including: customer side deals with contingent payment terms and full right of return; channel stuffing; extending payment terms; falsifying purchase orders (“POs”) and third-party confirmations; and by instructing certain distributors to order product they neither wanted nor needed at quarter-end. The fraud created the misperception that Maxwell’s ultracapacitor growth was far more successful than reality. 4. Maxwell’s finance and accounting department, including then-controller DeWitt, repeatedly overrode and ignored automated controls and missed red flags that should have alerted them to material revenue recognition departures. Although Andrews and his sales department took steps to hide the side deals from Maxwell’s senior financial personnel, the [...] 5. On or about January 9, 2013, Maxwell initiated an internal investigation after its audit committee received a detailed internal whistleblower letter describing the revenue recognition fraud. As a result of that investigation, on March 7, 2013, Maxwell announced that its previously issued financial statements on Form 10-K for 2011 and all quarterly reports on Forms 10-Q in 2011 and 2012 could not be relied upon. Maxwell also disclosed material weaknesses in its internal control over financial reporting due to “errors” it discovered in the “timing of recognition of revenue from sales to certain distributors.” Maxwell’s stock price declined 11.09%, closing at $8.10 per share on March 8, 2013. Soon thereafter, on March 18, 2013, Maxwell’s external auditor resigned after concluding it could not rely on representations made by senior financial personnel. After the external auditor’s resignation, Maxwell’s stock price declined an additional 20.57%, closing at $5.91 per share on the news. 6. On August 1, 2013, Maxwell filed a restatement of the 2011 Form 10-K and Forms 10-Q for the first three quarters of 2012 that reduced revenue by 6.4% and 7.5% respectively. The restatement also turned net income gains into net losses for fiscal year-end 2011 and certain quarters in 2012. 7. As a result of the conduct described herein, Maxwell violated the antifraud provisions of Exchange Act Section 10(b) and Rules 10b-5(a) and 10b-5(c) thereunder, and Securities Act Section 17(a), the reporting provisions of Exchange Act Section 13(a) and Rules 12b-20, 13a-1, 13a-11, and 13a-13 thereunder, the books and records provisions of Exchange Act Section 13(b)(2)(A), and the internal accounting control provisions of Section 13(b)(2)(B). 8. As a result of the conduct described herein, Andrews violated the antifraud provisions of Securities Exchange Act Section 10(b) and Rules 10b-5(a) and 10b-5(c) thereunder, and Securities Act Section 17(a) and caused Maxwell to violate Securities Act Section 17(a) and Exchange Act Sections 10(b), 13(a), 13(b)(2)(A) and 13(b)(2)(B) and Rules 10b-5(a), 10b-5(c), 12b-20, 13a-1, 13a-11, and 13a-13 thereunder. Andrews also violated Exchange Act Section 13(b)(5) and Exchange Act Rules 13b2-1 and 13b2-2. 4 9. As a result of the conduct described herein, Schramm and DeWitt caused Maxwell to violate Exchange Act Sections 13(a), 13(b)(2)(A) and 13(b)(2)(B) and Rules 12b-20, 13a-1, 13a-11, and 13a-13 thereunder. RESPONDENTS 10. Maxwell Technologies, Inc.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_maxwellt_aaer3932_t3_0`
- Document: AAER order / release — dated 2018-03-27
- SEC URL: https://www.sec.gov/files/litigation/admin/2018/33-10472.pdf
- Where: page 2 of 24
- Find via Ctrl+F: search the source for: “1. From December 2011 through January 2013, Maxwell, a…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. From December 2011 through January 2013, Maxwell, a California-based company
> that develops, manufactures, and markets energy storage and power delivery products, engaged in
> an accounting fraud scheme that improperly recognized over $19 million in revenue from future
> quarters in violation of U.S. Generally Accepted Accounting Principles (“GAAP”).  Maxwell, an
> SEC recidivist, issued materially false and misleading statements about its revenue, revenue
> growth, and gross margins, and inflated its reported financial results to better meet analysts’
> expectations.  Maxwell did not have sufficient internal accounting controls to identify and properly
> account for its revenue throughout the relevant period.
> 
> 2. Maxwell’s primary source of revenue growth during the relevant period was
> expected to come from ultracapacitors, essentially small energy storage and power delivery
> products used in automotive, heavy transportation, renewable energy, backup power, wireless
> communications and industrial and consumer electronics applications.  Maxwell’s ultracapacitor
> revenue growth was material to analysts and investors and was highlighted in all press releases and
> earnings calls.
> 
> 3. Maxwell, through Andrews, a former Senior Vice President of Sales and Maxwell
> officer, prematurely recorded ultracapacitor revenue as a result of his conduct and the failures of
> the company’s finance and accounting department controls.  Maxwell, through Andrews, used
> several improper tactics to prematurely record revenue, including:  customer side deals with
> contingent payment terms and full right of return; channel stuffing; extending payment terms;
> falsifying purchase orders (“POs”) and third-party confirmations; and by instructing certain
> distributors to order product they neither wanted nor needed at quarter-end.  The fraud created the
> misperception that Maxwell’s ultracapacitor growth was far more successful than reality.
> 
> 4. Maxwell’s finance and accounting department, including then-controller DeWitt,
> repeatedly overrode and ignored automated controls and missed red flags that should have
> alerted them to material revenue recognition departures.  Although Andrews and his sales
> department took steps to hide the side deals from Maxwell’s senior financial personnel, the

**[model-visible source]** `Evidence ID: ev_case_maxwellt_aaer3932_t3_1`
- Document: AAER order / release — dated 2018-03-27
- SEC URL: https://www.sec.gov/files/litigation/admin/2018/33-10472.pdf
- Where: page 3 of 24; order paragraph ≈4 (approximate; check the page)
- Find via Ctrl+F: search the source for: “5. On or about January 9, 2013, Maxwell initiated…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 5. On or about January 9, 2013, Maxwell initiated an internal investigation after its
> audit committee received a detailed internal whistleblower letter describing the revenue
> recognition fraud.  As a result of that investigation, on March 7, 2013, Maxwell announced that its
> previously issued financial statements on Form 10-K for 2011 and all quarterly reports on Forms
> 10-Q in 2011 and 2012 could not be relied upon.  Maxwell also disclosed material weaknesses in
> its internal control over financial reporting due to “errors” it discovered in the “timing of
> recognition of revenue from sales to certain distributors.”  Maxwell’s stock price declined 11.09%,
> closing at $8.10 per share on March 8, 2013.  Soon thereafter, on March 18, 2013, Maxwell’s
> external auditor resigned after concluding it could not rely on representations made by senior
> financial personnel.  After the external auditor’s resignation, Maxwell’s stock price declined an
> additional 20.57%, closing at $5.91 per share on the news.
> 
> 6. On August 1, 2013, Maxwell filed a restatement of the 2011 Form 10-K and Forms
> 10-Q for the first three quarters of 2012 that reduced revenue by 6.4% and 7.5% respectively.  The
> restatement also turned net income gains into net losses for fiscal year-end 2011 and certain
> quarters in 2012.
> 
> 7. As a result of the conduct described herein, Maxwell violated the antifraud
> provisions of Exchange Act Section 10(b) and Rules 10b-5(a) and 10b-5(c) thereunder, and
> Securities Act Section 17(a), the reporting provisions of Exchange Act Section 13(a) and Rules
> 12b-20, 13a-1, 13a-11, and 13a-13 thereunder, the books and records provisions of Exchange Act
> Section 13(b)(2)(A), and the internal accounting control provisions of Section 13(b)(2)(B).
> 
> 8. As a result of the conduct described herein, Andrews violated the antifraud
> provisions of Securities Exchange Act Section 10(b) and Rules 10b-5(a) and 10b-5(c) thereunder,
> and Securities Act Section 17(a) and caused Maxwell to violate Securities Act Section 17(a) and
> Exchange Act Sections 10(b), 13(a), 13(b)(2)(A) and 13(b)(2)(B) and Rules 10b-5(a), 10b-5(c),
> 12b-20, 13a-1, 13a-11, and 13a-13 thereunder.  Andrews also violated Exchange Act Section
> 13(b)(5) and Exchange Act Rules 13b2-1 and 13b2-2.
>  
>  4
> 9. As a result of the conduct described herein, Schramm and DeWitt caused Maxwell
> to violate Exchange Act Sections 13(a), 13(b)(2)(A) and 13(b)(2)(B) and Rules 12b-20, 13a-1,
> 13a-11, and 13a-13 thereunder.
> 
> RESPONDENTS
> 
>  10. Maxwell Technologies, Inc.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Revenue from future quarters was recognized early to meet analysts' expectations.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['channel stuffing', 'premature', 'revenue recogni']; EARNINGS_SMOOTHING: ['meet analysts’ expectations']; NARRATIVE_DISTORTION: ['misleading statements', 'press release']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_underarm_aaer4220_t3'></a>Item 12 of 34 — Under Armour, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_underarm_aaer4220_t3`
- **Case / Issuer:** Under Armour, Inc. (CIK `0001336917`)
- **SEC Release:** AAER-4220 (2021-05-03) — https://www.sec.gov/files/litigation/admin/2021/33-10940.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This matter concerns Under Armour’s failure to disclose material information about its revenue management practices that rendered statements it made misleading. Since becoming a publicly traded company, Under Armour has emphasized its consistent revenue growth, and regularly reported revenue and revenue growth that exceeded analysts’ consensus estimates (“analysts’ revenue estimates”). For 26 consecutive quarters, beginning in the second quarter of 2010, Under Armour’s reported year-over-year revenue growth exceeded 20%, and Under Armour repeatedly highlighted this growth streak in earnings calls and earnings releases. 2. By the second half of 2015, Under Armour’s internal revenue and revenue growth forecasts for the third and fourth quarters of 2015 began to indicate shortfalls from analysts’ revenue estimates. Concerned about the possible negative impact on the company’s stock price that could result from missing these estimates, Under Armour sought to accelerate, or “pull forward,” existing orders that customers had requested be shipped in future quarters that could be completed in the current quarter to close the gap between its internal forecasts and analysts’ revenue estimates. To effectuate this, Under Armour typically asked customers to accept shipment of certain products in the current quarter that they had already ordered for delivery in the next quarter. 3. For six consecutive quarters from the third quarter of 2015 through the fourth quarter of 2016 (the “Relevant Period”), Under Armour used pull forwards to help it meet analysts’ revenue estimates. During the Relevant Period, Under Armour pulled forward approximately $408 million in orders. Under Armour’s failure to disclose to investors the impact of its pull forward practices was misleading.2 Without these pull forwards each quarter, Under Armour would have missed analysts’ revenue estimates throughout the Relevant Period, and would have missed its better than 20% revenue growth streak in the fourth quarter of 2015 and the third quarter of 2016. On January 31, 2017, the day Under Armour announced that it missed analysts’ revenue estimates for the fourth quarter and full-year 2016, the company’s stock price dropped by approximately 23%. Under Armour’s year-over-year growth rate for each quarter has remained in the single digits or negative since that time. 4. As a result of Under Armour’s failure to disclose the impact of its pull forward practice on revenue growth, Under Armour’s public statements were materially misleading. In particular, throughout the Relevant Period, Under Armour made positive statements regarding its revenue growth rate and the factors contributing to the revenue growth rate, without disclosing the significant impact on revenue from its use of pull forwards. Under Armour also failed to [...] 5. As a result of such conduct, and as described in more detail below, Under Armour violated Sections 17(a)(2) and 17(a)(3) of the Securities Act and Section 13(a) of the Exchange Act and Rules 13a-1, 13a-11, 13a-13, and 12b-20 thereunder.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_underarm_aaer4220_t3_0`
- Document: AAER order / release — dated 2021-05-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2021/33-10940.pdf
- Where: page 2 of 12
- Find via Ctrl+F: search the source for: “1. This matter concerns Under Armour’s failure to disclose…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. This matter concerns Under Armour’s failure to disclose material information
> about its revenue management practices that rendered statements it made misleading. Since
> becoming a publicly traded company, Under Armour has emphasized its consistent revenue
> growth, and regularly reported revenue and revenue growth that exceeded analysts’ consensus
> estimates (“analysts’ revenue estimates”). For 26 consecutive quarters, beginning in the second
> quarter of 2010, Under Armour’s reported year-over-year revenue growth exceeded 20%, and
> Under Armour repeatedly highlighted this growth streak in earnings calls and earnings releases.
> 2. By the second half of 2015, Under Armour’s internal revenue and revenue growth
> forecasts for the third and fourth quarters of 2015 began to indicate shortfalls from analysts’
> revenue estimates. Concerned about the possible negative impact on the company’s stock price
> that could result from missing these estimates, Under Armour sought to accelerate, or “pull
> forward,” existing orders that customers had requested be shipped in future quarters that could be
> completed in the current quarter to close the gap between its internal forecasts and analysts’
> revenue estimates. To effectuate this, Under Armour typically asked customers to accept
> shipment of certain products in the current quarter that they had already ordered for delivery in
> the next quarter.
> 3. For six consecutive quarters from the third quarter of 2015 through the fourth
> quarter of 2016 (the “Relevant Period”), Under Armour used pull forwards to help it meet
> analysts’ revenue estimates. During the Relevant Period, Under Armour pulled forward
> approximately $408 million in orders. Under Armour’s failure to disclose to investors the impact
> of its pull forward practices was misleading.2 Without these pull forwards each quarter, Under
> Armour would have missed analysts’ revenue estimates throughout the Relevant Period, and
> would have missed its better than 20% revenue growth streak in the fourth quarter of 2015 and
> the third quarter of 2016. On January 31, 2017, the day Under Armour announced that it missed
> analysts’ revenue estimates for the fourth quarter and full-year 2016, the company’s stock price
> dropped by approximately 23%. Under Armour’s year-over-year growth rate for each quarter has
> remained in the single digits or negative since that time.
> 4. As a result of Under Armour’s failure to disclose the impact of its pull forward
> practice on revenue growth, Under Armour’s public statements were materially misleading. In
> particular, throughout the Relevant Period, Under Armour made positive statements regarding its
> revenue growth rate and the factors contributing to the revenue growth rate, without disclosing
> the significant impact on revenue from its use of pull forwards. Under Armour also failed to

**[model-visible source]** `Evidence ID: ev_case_underarm_aaer4220_t3_1`
- Document: AAER order / release — dated 2021-05-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2021/33-10940.pdf
- Where: page 3 of 12; order paragraph ≈4 (approximate; check the page)
- Find via Ctrl+F: search the source for: “5. As a result of such conduct, and as…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 5. As a result of such conduct, and as described in more detail below, Under Armour
> violated Sections 17(a)(2) and 17(a)(3) of the Securities Act and Section 13(a) of the Exchange
> Act and Rules 13a-1, 13a-11, 13a-13, and 12b-20 thereunder.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: The company did not disclose that it pulled forward customer orders from future quarters to sustain its reported revenue growth streak.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: REVENUE_TIMING | task_fit suggestion: core | Drafter noted alternatives: REVENUE_TIMING

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['pull forward', 'pulled forward']; ACCOUNTING_ESTIMATE: ['estimat']; EARNINGS_SMOOTHING: ['consensus', 'meet analysts’ revenue estimates']; NARRATIVE_DISTORTION: ['materially misleading', 'public statements']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_plugpowe_aaer4452_t3'></a>Item 13 of 34 — PLUG POWER INC: Task 3 (fraud pattern)

- **Example ID:** `ex_case_plugpowe_aaer4452_t3`
- **Case / Issuer:** PLUG POWER INC (CIK `0001093691`)
- **SEC Release:** AAER-4452 (2023-08-30) — https://www.sec.gov/files/litigation/admin/2023/34-98243.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This matter involves financial reporting, accounting, and controls failures by Plug Power, a provider of green hydrogen and hydrogen-fuel-cell systems. These failures led to a multi- year restatement of Plug Power’s financial statements concerning, among other things, reported assets and liabilities for leases, classification of certain operating costs, and loss accruals for service contracts. 2. From 2018 through the third quarter of 2020, Plug Power failed to properly account for its right-of-use (“ROU”) assets and lease liabilities for certain sale-leaseback transactions, failed to properly classify and present certain costs related to research and development (“R&D”) activities as cost of revenue, and failed to properly estimate loss accruals for extended-maintenance contracts. Plug Power also failed to properly account for other items, including bonus expense in the third quarter of 2020, and certain conversions of the Company’s convertible preferred stock. On March 16, 2021, Plug Power announced that its prior annual reports on Form 10-K for 2018 and 2019, and prior quarterly reports on Form 10-Q for 2019 and 2020, should no longer be relied upon due to the Company’s accounting errors. Plug Power subsequently restated these financial statements in the Company’s 2020 Form 10-K filing on May 14, 2021. In the restatement, management identified a material weakness in internal control over financial reporting (“ICFR”), and ineffective disclosure controls and procedures (“DCP”), due to Plug Power’s failure to maintain a sufficient complement of trained, knowledgeable personnel to execute their responsibilities for certain financial statement accounts and disclosures. Despite these control deficiencies, the Company raised over $5 billion from investors during the relevant Filing Period.1 Plug Power’s remediation efforts are ongoing but the Company’s material weakness in ICFR and ineffective DCP have not been fully remediated. 3. As a result of this conduct, Plug Power violated Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act, and Rules 13a-1, 13a-13, and 13a-15(a) – (c) thereunder.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_plugpowe_aaer4452_t3_0`
- Document: AAER order / release — dated 2023-08-30
- SEC URL: https://www.sec.gov/files/litigation/admin/2023/34-98243.pdf
- Where: page 2 of 10
- Find via Ctrl+F: search the source for: “1. This matter involves financial reporting, accounting, and controls…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. This matter involves financial reporting, accounting, and controls failures by Plug
> Power, a provider of green hydrogen and hydrogen-fuel-cell systems.  These failures led to a multi-
> year restatement of Plug Power’s financial statements concerning, among other things, reported
> assets and liabilities for leases, classification of certain operating costs, and loss accruals for
> service contracts.
> 
> 2. From 2018 through the third quarter of 2020, Plug Power failed to properly account
> for its right-of-use (“ROU”) assets and lease liabilities for certain sale-leaseback transactions,
> failed to properly classify and present certain costs related to research and development (“R&D”)
> activities as cost of revenue, and failed to properly estimate loss accruals for extended-maintenance
> contracts.  Plug Power also failed to properly account for other items, including bonus expense in
> the third quarter of 2020, and certain conversions of the Company’s convertible preferred stock.
> On March 16, 2021, Plug Power announced that its prior annual reports on Form 10-K for 2018
> and 2019, and prior quarterly reports on Form 10-Q for 2019 and 2020, should no longer be relied
> upon due to the Company’s accounting errors.  Plug Power subsequently restated these financial
> statements in the Company’s 2020 Form 10-K filing on May 14, 2021.  In the restatement,
> management identified a material weakness in internal control over financial reporting (“ICFR”),
> and ineffective disclosure controls and procedures (“DCP”), due to Plug Power’s failure to
> maintain a sufficient complement of trained, knowledgeable personnel to execute their
> responsibilities for certain financial statement accounts and disclosures.  Despite these control
> deficiencies, the Company raised over $5 billion from investors during the relevant Filing Period.1
> Plug Power’s remediation efforts are ongoing but the Company’s material weakness in ICFR and
> ineffective DCP have not been fully remediated.
> 
> 3. As a result of this conduct, Plug Power violated Sections 13(a), 13(b)(2)(A), and
> 13(b)(2)(B) of the Exchange Act, and Rules 13a-1, 13a-13, and 13a-15(a) – (c) thereunder.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: Lease assets and liabilities, cost classification and loss accruals for service contracts were misstated (multi-mechanism; no single dominant category).
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: EXPENSE_DEFERRAL | task_fit suggestion: boundary | Drafter noted alternatives: EXPENSE_DEFERRAL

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
## <a id='ex_case_motagrou_aaer3991_t3'></a>Item 14 of 34 — Mota Group, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_motagrou_aaer3991_t3`
- **Case / Issuer:** Mota Group, Inc. (CIK `n/a`)
- **SEC Release:** AAER-3991 (2018-09-28) — https://www.sec.gov/files/litigation/admin/2018/33-10564.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This matter involves the negligent failure of Mota and its Chief Executive Officer, Michael Faro, to ensure the accuracy of the financial statements Mota filed with the Commission in connection with the proposed sale of its securities in a planned initial public offering (“IPO”). In October 2016, Mota entered into an agreement with a large distributor of electronics and other consumer products (the “Distributor”) under which Mota shipped approximately $790,000 of product to the Distributor in advance of the 2016 holiday season.2 In exchange, the Distributor was to pay Mota only for what the Distributor sold within 90 days, at which point the Distributor could return the unsold product (the “Holiday Order”). Because the Distributor had unlimited return rights and was only obligated to pay Mota to the extent the Distributor was able to resell the products, Mota was not able to recognize revenue under Generally Accepted Accounting Principles (“GAAP”) until the Distributor sold the products. However, Mota and its CEO provided the auditing firm with inaccurate information about the Holiday Order, which resulted in the recognition of $545,481 (or approximately 15 percent) more in revenue on its financial statements for the six months ended December 31, 2016 than it should have recognized under GAAP. Based in part on the inaccurate information Mota and Faro provided, the auditor consented to the inclusion of Mota’s financial statements in four registration statement amendments filed with the Commission between February and May 2017.3
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_motagrou_aaer3991_t3_0`
- Document: AAER order / release — dated 2018-09-28
- SEC URL: https://www.sec.gov/files/litigation/admin/2018/33-10564.pdf
- Where: page 2 of 9
- Find via Ctrl+F: search the source for: “1. This matter involves the negligent failure of Mota…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. This matter involves the negligent failure of Mota and its Chief Executive Officer,
> Michael Faro, to ensure the accuracy of the financial statements Mota filed with the Commission
> in connection with the proposed sale of its securities in a planned initial public offering (“IPO”).
> In October 2016, Mota entered into an agreement with a large distributor of electronics and other
> consumer products (the “Distributor”) under which Mota shipped approximately $790,000 of
> product to the Distributor in advance of the 2016 holiday season.2  In exchange, the Distributor
> was to pay Mota only for what the Distributor sold within 90 days, at which point the Distributor
> could return the unsold product (the “Holiday Order”).  Because the Distributor had unlimited
> return rights and was only obligated to pay Mota to the extent the Distributor was able to resell
> the products, Mota was not able to recognize revenue under Generally Accepted Accounting
> Principles (“GAAP”) until the Distributor sold the products.  However, Mota and its CEO
> provided the auditing firm with inaccurate information about the Holiday Order, which resulted
> in the recognition of $545,481 (or approximately 15 percent) more in revenue on its financial
> statements for the six months ended December 31, 2016 than it should have recognized under
> GAAP.  Based in part on the inaccurate information Mota and Faro provided, the auditor
> consented to the inclusion of Mota’s financial statements in four registration statement
> amendments filed with the Commission between February and May 2017.3

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Revenue was recognized on a shipment to a distributor with unlimited return rights that only had to pay for product it sold.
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
## <a id='ex_case_universa_aaer3494_t3'></a>Item 15 of 34 — Universal Travel Group: Task 3 (fraud pattern)

- **Example ID:** `ex_case_universa_aaer3494_t3`
- **Case / Issuer:** Universal Travel Group (CIK `n/a`)
- **SEC Release:** AAER-3494 (2013-09-27) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22823
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
The Securities and Exchange Commission today announced the filing of fraud and related charges against Universal Travel Group (UTG), a China-based travel services company, its former CEO and Chair, Jiangping Jiang (Jiang), and its former Director, Secretary and Interim CFO, Jing Xie (Xie). UTG, Jiang and Xie have agreed to settle the SEC's claims against them. The Commission alleges that UTG, Jiang and Xie failed to disclose cash transfers of approximately $41 million to thirty-four unknown entities in Hong Kong and China between September 2008 and March 2011. The transferred cash derived from private and public stock offerings in the U.S., and UTG claims it was returned to Chinese accounts of its subsidiaries as part of a currency exchange. The complaint alleges that the undisclosed transfers rendered false and misleading the risk factor and liquidity discussions in UTG's public disclosure. The Commission alleges further that the defendants failed to disclose further risks arising from UTG's receipt and usages of cash revenues, and from its inadequate controls over cash and its failure properly to document cash transactions. Further, prior to June 2011 the Commission alleges that the defendants falsely described UTG's business organization, failing to disclose that UTG had transferred certain subsidiaries to third parties pursuant to agreements designed to give UTG the economic benefits of ownership, and UTG materially overstated its revenues and profits in its quarterly reports in 2010. In 2010, UTG is also alleged to have failed to obtain an auditor's attestation to its assessment of internal controls. Jiang and Xie are alleged to have knowingly failed to establish proper internal controls at UTG, caused documents to be falsified, and falsely certified to UTG's internal controls for 2010. In the settled complaint, the Commission alleges that UTG, Jiang and Xie violated the antifraud provisions of the securities laws, Section 17(a) of the Securities Act of 1933 and Section 10(b) of the Securities Exchange Act of 1934 (Exchange Act) and Rule 10b-5 thereunder. The Commission further alleges violations of, or aiding and abetting violations of, the reporting, recordkeeping and internal controls provisions of the federal securities laws, Sections 13(a), 13(b)(2)(A) & (B), and 13(b)(5) of the Exchange Act and Rules 12b-20, 13a-1, 13a-13, 13a-14 and 13b2-1 thereunder. Without admitting or denying the allegations, UTG, Jiang and Xie have consented to the entry of final judgments that: (i) permanently enjoins them from future violations of the federal securities laws; (ii) orders UTG, Jiang and Xie to pay civil penalties of $750,000, $125,000 and $60,000, respectively; and (iii) bars Jiang and Xie from serving as an officer or director of a public company for five years. The proposed settlement is subject to approval by the court.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_universa_aaer3494_t3_0`
- Document: AAER order / release — dated 2013-09-27
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22823
- Where: page n/a
- Find via Ctrl+F: search the source for: “The Securities and Exchange Commission today announced the filing…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> The Securities and Exchange Commission today announced the filing of fraud and related charges against Universal Travel Group (UTG), a China-based travel services company, its former CEO and Chair, Jiangping Jiang (Jiang), and its former Director, Secretary and Interim CFO, Jing Xie (Xie). UTG, Jiang and Xie have agreed to settle the SEC's claims against them.
> 
> The Commission alleges that UTG, Jiang and Xie failed to disclose cash transfers of approximately $41 million to thirty-four unknown entities in Hong Kong and China between September 2008 and March 2011. The transferred cash derived from private and public stock offerings in the U.S., and UTG claims it was returned to Chinese accounts of its subsidiaries as part of a currency exchange. The complaint alleges that the undisclosed transfers rendered false and misleading the risk factor and liquidity discussions in UTG's public disclosure. The Commission alleges further that the defendants failed to disclose further risks arising from UTG's receipt and usages of cash revenues, and from its inadequate controls over cash and its failure properly to document cash transactions. Further, prior to June 2011 the Commission alleges that the defendants falsely described UTG's business organization, failing to disclose that UTG had transferred certain subsidiaries to third parties pursuant to agreements designed to give UTG the economic benefits of ownership, and UTG materially overstated its revenues and profits in its quarterly reports in 2010. In 2010, UTG is also alleged to have failed to obtain an auditor's attestation to its assessment of internal controls. Jiang and Xie are alleged to have knowingly failed to establish proper internal controls at UTG, caused documents to be falsified, and falsely certified to UTG's internal controls for 2010.
> 
> In the settled complaint, the Commission alleges that UTG, Jiang and Xie violated the antifraud provisions of the securities laws, Section 17(a) of the Securities Act of 1933 and Section 10(b) of the Securities Exchange Act of 1934 (Exchange Act) and Rule 10b-5 thereunder. The Commission further alleges violations of, or aiding and abetting violations of, the reporting, recordkeeping and internal controls provisions of the federal securities laws, Sections 13(a), 13(b)(2)(A) & (B), and 13(b)(5) of the Exchange Act and Rules 12b-20, 13a-1, 13a-13, 13a-14 and 13b2-1 thereunder. Without admitting or denying the allegations, UTG, Jiang and Xie have consented to the entry of final judgments that: (i) permanently enjoins them from future violations of the federal securities laws; (ii) orders UTG, Jiang and Xie to pay civil penalties of $750,000, $125,000 and $60,000, respectively; and (iii) bars Jiang and Xie from serving as an officer or director of a public company for five years. The proposed settlement is subject to approval by the court.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: Cash transfers to unknown entities were not disclosed, making the filings false and misleading.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: boundary

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['judgment']; NARRATIVE_DISTORTION: ['failed to disclose']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_primoris_aaer3978_t3'></a>Item 16 of 34 — Primoris Services Corp: Task 3 (fraud pattern)

- **Example ID:** `ex_case_primoris_aaer3978_t3`
- **Case / Issuer:** Primoris Services Corp (CIK `0001361538`)
- **SEC Release:** AAER-3978 (2018-09-21) — https://www.sec.gov/files/litigation/admin/2018/34-84251.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This proceeding concerns Primoris’s failure to (i) devise and maintain a sufficient system of internal accounting controls and (ii) adequately evaluate the effectiveness of its Internal Control over Financial Reporting (“ICFR”) as of year-end 2014. Due to these control failures, Primoris also failed to make and keep accurate books and records. 2. At the end of 2014, Primoris learned that it had control deficiencies that affected its accounting for contingent cost estimates and subsequently discovered three related contingency accounting errors. In particular, Primoris did not have effective controls in place for contingency accounting, including, for example, controls related to policies and procedures describing how contingencies should be estimated at the outset of a project, adjusted during a project, or how those estimates and adjustments should be documented. 3. This lack of effective controls led to contingency accounting errors on three long- term construction contracts in 2014 and caused Primoris to record revenue related to those projects in the wrong quarters. When it evaluated the effectiveness of its ICFR for the year, however, Primoris failed to properly assess the potential magnitude of the accounting misstatements that could have resulted from those control deficiencies because it only considered errors actually identified and did not consider either the total volume of activity, or the entire class of transactions, exposed to the control deficiencies. 4. Specifically, in 2014 Primoris derived the majority of its revenue and a material percentage of its pre-tax income from approximately 1,100 construction projects that used the percentage-of-completion method of accounting and in most instances involved contingent cost estimates. All projects with contingencies were exposed to the control deficiencies. Yet, in its assessment of ICFR, Primoris did not assess the total value or potential misstatement of all these contingencies and, thus, did not evaluate whether it was reasonably possible any contingency accounting errors would be material to the financial statements. Primoris knew or should have known, however, that the value of its contingency estimates was material to its financial statements, and that it should have assessed that fact in its evaluation of ICFR. 5. In determining that its ICFR was effective for 2014, Primoris concluded that certain compensating controls prevented, or would have detected, accounting errors that could have led to a material misstatement in its financial reporting. But, these compensating controls were either not tested in 2014 or not designed to identify errors in contingency accounting. Accordingly, Primoris should not have relied on these compensating controls in its evaluation of ICFR for 2014. [...] 6. By failing to properly evaluate its ICFR for 2014, Primoris failed to identify a material weakness in its ICFR for that year, concluding instead that the lack of controls was only a significant deficiency. 7. As a result of the foregoing, Primoris violated Exchange Act Sections 13(b)(2)(A) and (B) and Rule 13a-15(c) thereunder. RESPONDENT 8. Primoris, a Delaware corporation based in Dallas, Texas, is a holding company that provides a wide range of construction, fabrication, maintenance and engineering services to utilities, municipalities and other customers. Primoris’s securities are registered with the Commission pursuant to Section 12(b) of the Exchange Act, and its securities trade on the NASDAQ Select Global Market under the symbol “PRIM.” FACTS Statutory Requirements 9. Section 13(b)(2) of the Exchange Act requires public companies, among other things, to (i) make and keep accurate books and records and (ii) devise and maintain a system of internal accounting controls sufficient to provide reasonable assu
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_primoris_aaer3978_t3_0`
- Document: AAER order / release — dated 2018-09-21
- SEC URL: https://www.sec.gov/files/litigation/admin/2018/34-84251.pdf
- Where: page 2 of 8
- Find via Ctrl+F: search the source for: “1. This proceeding concerns Primoris’s failure to (i) devise…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. This proceeding concerns Primoris’s failure to (i) devise and maintain a sufficient
> system of internal accounting controls and (ii) adequately evaluate the effectiveness of its
> Internal Control over Financial Reporting (“ICFR”) as of year-end 2014.  Due to these control
> failures, Primoris also failed to make and keep accurate books and records.
> 2. At the end of 2014, Primoris learned that it had control deficiencies that affected
> its accounting for contingent cost estimates and subsequently discovered three related
> contingency accounting errors.  In particular, Primoris did not have effective controls in place for
> contingency accounting, including, for example, controls related to policies and procedures
> describing how contingencies should be estimated at the outset of a project, adjusted during a
> project, or how those estimates and adjustments should be documented.
> 3. This lack of effective controls led to contingency accounting errors on three long-
> term construction contracts in 2014 and caused Primoris to record revenue related to those
> projects in the wrong quarters.  When it evaluated the effectiveness of its ICFR for the year,
> however, Primoris failed to properly assess the potential magnitude of the accounting
> misstatements that could have resulted from those control deficiencies because it only considered
> errors actually identified and did not consider either the total volume of activity, or the entire
> class of transactions, exposed to the control deficiencies.
> 4. Specifically, in 2014 Primoris derived the majority of its revenue and a material
> percentage of its pre-tax income from approximately 1,100 construction projects that used the
> percentage-of-completion method of accounting and in most instances involved contingent cost
> estimates.  All projects with contingencies were exposed to the control deficiencies.  Yet, in its
> assessment of ICFR, Primoris did not assess the total value or potential misstatement of all these
> contingencies and, thus, did not evaluate whether it was reasonably possible any contingency
> accounting errors would be material to the financial statements.  Primoris knew or should have
> known, however, that the value of its contingency estimates was material to its financial
> statements, and that it should have assessed that fact in its evaluation of ICFR.
> 5. In determining that its ICFR was effective for 2014, Primoris concluded that
> certain compensating controls prevented, or would have detected, accounting errors that could
> have led to a material misstatement in its financial reporting.  But, these compensating controls
> were either not tested in 2014 or not designed to identify errors in contingency accounting.
> Accordingly, Primoris should not have relied on these compensating controls in its evaluation of
> ICFR for 2014.

**[model-visible source]** `Evidence ID: ev_case_primoris_aaer3978_t3_1`
- Document: AAER order / release — dated 2018-09-21
- SEC URL: https://www.sec.gov/files/litigation/admin/2018/34-84251.pdf
- Where: page 3 of 8; order paragraph ≈5 (approximate; check the page)
- Find via Ctrl+F: search the source for: “6. By failing to properly evaluate its ICFR for…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 6. By failing to properly evaluate its ICFR for 2014, Primoris failed to identify a
> material weakness in its ICFR for that year, concluding instead that the lack of controls was only
> a significant deficiency.
> 7. As a result of the foregoing, Primoris violated Exchange Act Sections 13(b)(2)(A)
> and (B) and Rule 13a-15(c) thereunder.
> RESPONDENT
> 8. Primoris, a Delaware corporation based in Dallas, Texas, is a holding company
> that provides a wide range of construction, fabrication, maintenance and engineering services to
> utilities, municipalities and other customers.  Primoris’s securities are registered with the
> Commission pursuant to Section 12(b) of the Exchange Act, and its securities trade on the
> NASDAQ Select Global Market under the symbol “PRIM.”
> FACTS
> Statutory Requirements
> 9. Section 13(b)(2) of the Exchange Act requires public companies, among other
> things, to (i) make and keep accurate books and records and (ii) devise and maintain a system of
> internal accounting controls sufficient to provide reasonable assu

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: Contingent cost estimates on projects lacked effective controls, leading to contingency accounting errors.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: boundary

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
## <a id='ex_case_osiristh_aaer3905_t3'></a>Item 17 of 34 — Osiris Therapeutics, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_osiristh_aaer3905_t3`
- **Case / Issuer:** Osiris Therapeutics, Inc. (CIK `n/a`)
- **SEC Release:** AAER-3905 (2017-11-03) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-23978
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
The Securities and Exchange Commission yesterday charged a Maryland-based biotech company and four former top executives with prioritizing revenue growth over lawful accounting and misleading investors in the process. The SEC alleges that Osiris Therapeutics routinely overstated company performance and issued fraudulent financial statements for a period of nearly two years. According to the SEC's complaint, the company improperly recognized revenue using artificially inflated prices, backdated documents to recognize revenue in earlier periods, and prematurely recognized revenue upon delivery of products to be held on consignment. Osiris Therapeutics and its executives also allegedly used pricing data that they knew was false and attempted to book revenue on a fictitious transaction, among other accounting improprieties. The SEC's complaint charges Osiris Therapeutics and four executives who led the company during the alleged period of accounting fraud from 2014 to 2015: chief executive officer Lode B. Debrabandere, chief financial officers Philip R. Jacoby Jr. and Gregory I. Law, and chief business officer Bobby Dwayne Montgomery. The complaint alleges that OsirisTherapeutics, Debrabandere, Jacoby, and Law violated the antifraud provisions of the securities laws in Section 17 (a) of the Securities Act of 1933 (Securities Act) and Section 10(b) of the Securities Exchange Act of 1934 (Exchange Act) and Rule 10b-5 thereunder. The complaint also alleges that Osiris Therapeutics violated Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 12b-20, 13a-1, 13a11, and 13a-13 thereunder, and that Debrabandere, Jacoby, and Law aided and abetted or acted as a control person for Osiris Therapeutics' violations of these provisions and the antifraud provisions. Additionally, the complaint alleges that Debrabandere, Jacoby, and Law directly violated Exchange Act Section 13(b)(5) and Rules 13a-14, 13b2-1, and 13b2-2 thereunder. Finally, the complaint alleges that Montgomery aided and abetted Osiris Therapeutics' violations of the antifraud provisions and directly violated Exchange Act Section 13(b)(5) and Rules 13b2-1 and 13b2-2. The SEC's complaint seeks disgorgement of ill-gotten gains plus interest and penalties along with officer-and-director bars. Osiris Therapeutics agreed to settle the charges without admitting or denying the allegations and must pay a $1.5 million penalty. The litigation continues against the four executives. The SEC appreciates the cooperation of the U.S. Attorney's Office for the Southern District of New York, which filed criminal charges against Jacoby. End text Complaint <p><img src="/images/arrowright_dkblue.gif" width=10 height=9 alt="" border="0"> <a href="/litigation/complaints/xxxx/compxxxxx.pdf">SEC Complaint</a></p> Return to top SEC homepage About the SEC Budget & Performance Careers Commission Votes Contact Contracts Transparency Accessibility & Disability Super Intelligence FOIA
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_osiristh_aaer3905_t3_0`
- Document: AAER order / release — dated 2017-11-03
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-23978
- Where: page n/a
- Find via Ctrl+F: search the source for: “The Securities and Exchange Commission yesterday charged a Maryland-based…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> The Securities and Exchange Commission yesterday charged a Maryland-based biotech company and four former top executives with prioritizing revenue growth over lawful accounting and misleading investors in the process.
> 
> The SEC alleges that Osiris Therapeutics routinely overstated company performance and issued fraudulent financial statements for a period of nearly two years. According to the SEC's complaint, the company improperly recognized revenue using artificially inflated prices, backdated documents to recognize revenue in earlier periods, and prematurely recognized revenue upon delivery of products to be held on consignment. Osiris Therapeutics and its executives also allegedly used pricing data that they knew was false and attempted to book revenue on a fictitious transaction, among other accounting improprieties.
> 
> The SEC's complaint charges Osiris Therapeutics and four executives who led the company during the alleged period of accounting fraud from 2014 to 2015: chief executive officer Lode B. Debrabandere, chief financial officers Philip R. Jacoby Jr. and Gregory I. Law, and chief business officer Bobby Dwayne Montgomery. The complaint alleges that OsirisTherapeutics, Debrabandere, Jacoby, and Law violated the antifraud provisions of the securities laws in Section 17 (a) of the Securities Act of 1933 (Securities Act) and Section 10(b) of the Securities Exchange Act of 1934 (Exchange Act) and Rule 10b-5 thereunder. The complaint also alleges that Osiris Therapeutics violated Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 12b-20, 13a-1, 13a11, and 13a-13 thereunder, and that Debrabandere, Jacoby, and Law aided and abetted or acted as a control person for Osiris Therapeutics' violations of these provisions and the antifraud provisions. Additionally, the complaint alleges that Debrabandere, Jacoby, and Law directly violated Exchange Act Section 13(b)(5) and Rules 13a-14, 13b2-1, and 13b2-2 thereunder. Finally, the complaint alleges that Montgomery aided and abetted Osiris Therapeutics' violations of the antifraud provisions and directly violated Exchange Act Section 13(b)(5) and Rules 13b2-1 and 13b2-2. The SEC's complaint seeks disgorgement of ill-gotten gains plus interest and penalties along with officer-and-director bars.
> 
> Osiris Therapeutics agreed to settle the charges without admitting or denying the allegations and must pay a $1.5 million penalty. The litigation continues against the four executives.
> 
> The SEC appreciates the cooperation of the U.S. Attorney's Office for the Southern District of New York, which filed criminal charges against Jacoby.
> 
> End text
> Complaint
> <p><img src="/images/arrowright_dkblue.gif" width=10 height=9 alt="" border="0">
> <a href="/litigation/complaints/xxxx/compxxxxx.pdf">SEC Complaint</a></p>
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

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Revenue was recognized using inflated prices, backdated documents and deliveries of consigned product, among other improprieties.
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
## <a id='ex_case_wilmingt_aaer3582_t3'></a>Item 18 of 34 — Wilmington Trust Corporation: Task 3 (fraud pattern)

- **Example ID:** `ex_case_wilmingt_aaer3582_t3`
- **Case / Issuer:** Wilmington Trust Corporation (CIK `n/a`)
- **SEC Release:** AAER-3582 (2014-09-11) — https://www.sec.gov/files/litigation/admin/2014/33-9646.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
These proceedings arise out of false and misleading disclosures by Wilmington Trust Corporation (“Wilmington Trust” or the “Bank”) concerning its accruing loans past due 90 days or more over multiple quarters during 2009 and 2010, its nonaccruing loans in the third quarter of 2009, and its reserves for loan losses in the third and fourth quarters of 2009. Wilmington Trust was the public holding company for Wilmington Trust Company, a retail and commercial bank headquartered in Wilmington, Delaware. By mid-2009, many of the construction projects underlying the Bank’s loans stalled or failed to sell or lease when completed. At the same time, an increasing number of the Bank’s loans to these projects “matured,” i.e., the loan’s term expired without being extended, modified or paid off, such that the principal balance of the loan was contractually due. The Bank had deficient underwriting and loan monitoring controls and failed, for these and other reasons, to take appropriate action on many of its matured loans for protracted periods of time. As a result, the Bank had a large volume of loans that were past due, for reasons of maturity, 90 days or more. Generally Accepted Accounting Principles (“GAAP”) requires that banks disclose loans that are past due 90 days or more and still accruing,2 and Regulation S-K (through SEC Industry Guide 3) further indicates that banks should disclose their “accruing loans which are contractually past due 90 days or more as to principal or interest payments.”3 However, rather than disclose as past due loans that were matured (but purportedly “current for interest”), the Bank negligently and routinely omitted such loans from its disclosures of past due loans, based on unwritten, informal criteria that were loosely applied and liberally adjusted.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_wilmingt_aaer3582_t3_0`
- Document: AAER order / release — dated 2014-09-11
- SEC URL: https://www.sec.gov/files/litigation/admin/2014/33-9646.pdf
- Where: page 2 of 12
- Find via Ctrl+F: search the source for: “These proceedings arise out of false and misleading disclosures…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> These proceedings arise out of false and misleading disclosures by Wilmington Trust
> Corporation (“Wilmington Trust” or the “Bank”) concerning its accruing loans past due 90 days or
> more over multiple quarters during 2009 and 2010, its nonaccruing loans in the third quarter of
> 2009, and its reserves for loan losses in the third and fourth quarters of 2009.  Wilmington Trust
> was the public holding company for Wilmington Trust Company, a retail and commercial bank
> headquartered in Wilmington, Delaware.  By mid-2009, many of the construction projects
> underlying the Bank’s loans stalled or failed to sell or lease when completed.  At the same time, an
> increasing number of the Bank’s loans to these projects “matured,” i.e., the loan’s term expired
> without being extended,  modified or paid off, such that the principal balance of the loan was
> contractually due.
> 
> The Bank had deficient underwriting and loan monitoring controls and failed, for these and
> other reasons, to take appropriate action on many of its matured loans for protracted periods of
> time.  As a result, the Bank had a large volume of loans that were past due, for reasons of maturity,
> 90 days or more.  Generally Accepted Accounting Principles (“GAAP”)  requires that banks
> disclose loans that are past due 90 days or more and still accruing,2 and Regulation S-K (through
> SEC Industry Guide 3) further indicates that banks should disclose their “accruing loans which are
> contractually past due 90 days or more as to principal or interest payments.”3  However, rather than
> disclose as past due loans that were matured (but purportedly “current for interest”), the Bank
> negligently and routinely omitted such loans from its disclosures of past due loans, based on
> unwritten, informal criteria that were loosely applied and liberally adjusted.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: Disclosures of loans past due 90 days or more and of non-accruing loans were false, and loan loss reserves were misstated.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: ACCOUNTING_ESTIMATE | task_fit suggestion: boundary | Drafter noted alternatives: ACCOUNTING_ESTIMATE

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['reserves']; NARRATIVE_DISTORTION: ['misleading disclosures', 'omit']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_pyxusint_aaer3993_t3'></a>Item 19 of 34 — PYXUS INTERNATIONAL, INC.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_pyxusint_aaer3993_t3`
- **Case / Issuer:** PYXUS INTERNATIONAL, INC. (CIK `0000939930`)
- **SEC Release:** AAER-3993 (2018-11-09) — https://www.sec.gov/files/litigation/admin/2018/34-84562.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This matter concerns violations of the reporting, books and records, and internal accounting control provisions of the Exchange Act by Alliance One, a tobacco processing company, from at least 2011 to 2015. Throughout the period, the processes and control activities designed to support the amounts of inventory, deferred crop costs, and the revenue transactions at Alliance One’s subsidiary in Kenya, Alliance One Tobacco (Kenya) Ltd. (“Alliance One Kenya”), were not sufficient at a local or regional level. Additionally, Alliance One Kenya’s management overrode existing controls and failed to report accounting errors to Alliance One. As a result, Alliance One filed with the Commission materially misstated financial statements in annual and quarterly reports from at least 2011 through the second quarter of 2015. 2. In May 2016, Alliance One filed restated financial statements to correct the accounting errors of Alliance One Kenya, determined that its internal control over financial reporting had not been designed or operating effectively, and reported the existence of material weaknesses in its internal control over financial reporting, which had been remediated. The correction of these errors decreased the reported amount of inventory by approximately $32 million, decreased accounts receivable by approximately $7 million, and decreased retained earnings by approximately $39 million. RESPONDENT 3. Alliance One, a Virginia corporation based in Morrisville, North Carolina, purchases, processes, and sells tobacco leaf. Alliance One’s stock is registered under Section 12(b) of the Exchange Act and is listed on the New York Stock Exchange (NYSE: AOI). Alliance One has a wholly-owned Kenyan subsidiary, Alliance One Kenya. The subsidiary’s operations were downsized and certain operations were largely terminated in 2015. Alliance One maintains regional operating and financial management in Africa (“Alliance One Africa”), which oversaw Alliance One Kenya’s operations. Alliance One Kenya’s financial statements were consolidated into Alliance One’s financial statements. Other than inter-company sales, Alliance One Kenya had one main customer during the relevant time frame (“the Customer”). FACTS 4. Alliance One publicly announced that it was restructuring Alliance One Kenya in June 2015 and terminated the majority of Alliance One Kenya’s management in September 2015. In October 2015, Alliance One Africa’s regional management identified discrepancies in Alliance One Kenya’s physical inventory and learned that Alliance One Kenya’s Customer disputed the [...] 5. On November 7, 2015, Alliance One disclosed that it was delaying filing a quarterly report due to accounting discrepancies it had discovered at Alliance One Kenya. Alliance One announced that the discrepancies consisted primarily of inventory variances and accounts receivable, and could date back to 2008 or earlier. In February 2016, Alliance One announced that its consolidated financial statements for most of its quarterly and annual periods dating back to its fiscal year ended March 31, 2012 could no longer be relied upon, and that accounting discrepancies could also affect earlier periods. 6. Alliance One’s misstated financial statements resulted from improper accounting practices at Alliance One Kenya from at least 2011 through September 2015, including recording fictitious sales, improper revenue recognition, overstating inventory, and understating costs. Alliance One misstated the trade and other receivables, tobacco, cash, advances, other assets, and fixed assets, accounts payable and accrued expenses line items in its financial statements. For the same per
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_pyxusint_aaer3993_t3_0`
- Document: AAER order / release — dated 2018-11-09
- SEC URL: https://www.sec.gov/files/litigation/admin/2018/34-84562.pdf
- Where: page 2 of 6
- Find via Ctrl+F: search the source for: “1. This matter concerns violations of the reporting, books…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. This matter concerns violations of the reporting, books and records, and internal
> accounting control provisions of the Exchange Act by Alliance One, a tobacco processing company,
> from at least 2011 to 2015.  Throughout the period, the processes and control activities designed to
> support the amounts of inventory, deferred crop costs, and the revenue transactions at Alliance
> One’s subsidiary in Kenya, Alliance One Tobacco (Kenya) Ltd. (“Alliance One Kenya”), were not
> sufficient at a local or regional level.  Additionally, Alliance One Kenya’s management overrode
> existing controls and failed to report accounting errors to Alliance One.  As a result, Alliance One
> filed with the Commission materially misstated financial statements in annual and quarterly reports
> from at least 2011 through the second quarter of 2015.
> 
> 2. In May 2016, Alliance One filed restated financial statements to correct the
> accounting errors of Alliance One Kenya, determined that its internal control over financial
> reporting had not been designed or operating effectively, and reported the existence of material
> weaknesses in its internal control over financial reporting, which had been remediated.  The
> correction of these errors decreased the reported amount of inventory by approximately $32 million,
> decreased accounts receivable by approximately $7 million, and decreased retained earnings by
> approximately $39 million.
> 
> RESPONDENT
> 
>  3. Alliance One, a Virginia corporation based in Morrisville, North Carolina,
> purchases, processes, and sells tobacco leaf.  Alliance One’s stock is registered under Section 12(b)
> of the Exchange Act and is listed on the New York Stock Exchange (NYSE: AOI).  Alliance One
> has a wholly-owned Kenyan subsidiary, Alliance One Kenya.  The subsidiary’s operations were
> downsized and certain operations were largely terminated in 2015.  Alliance One maintains
> regional operating and financial management in Africa (“Alliance One Africa”), which oversaw
> Alliance One Kenya’s operations.  Alliance One Kenya’s financial statements were consolidated
> into Alliance One’s financial statements.  Other than inter-company sales, Alliance One Kenya had
> one main customer during the relevant time frame (“the Customer”).
> 
> FACTS
> 
>  4. Alliance One publicly announced that it was restructuring Alliance One Kenya in
> June 2015 and terminated the majority of Alliance One Kenya’s management in September 2015.
> In October 2015, Alliance One Africa’s regional management identified discrepancies in Alliance
> One Kenya’s physical inventory and learned that Alliance One Kenya’s Customer disputed the

**[model-visible source]** `Evidence ID: ev_case_pyxusint_aaer3993_t3_1`
- Document: AAER order / release — dated 2018-11-09
- SEC URL: https://www.sec.gov/files/litigation/admin/2018/34-84562.pdf
- Where: page 3 of 6; order paragraph ≈4 (approximate; check the page)
- Find via Ctrl+F: search the source for: “5. On November 7, 2015, Alliance One disclosed that…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 5. On November 7, 2015, Alliance One disclosed that it was delaying filing a
> quarterly report due to accounting discrepancies it had discovered at Alliance One Kenya.
> Alliance One announced that the discrepancies consisted primarily of inventory variances and
> accounts receivable, and could date back to 2008 or earlier.  In February 2016, Alliance One
> announced that its consolidated financial statements for most of its quarterly and annual periods
> dating back to its fiscal year ended March 31, 2012 could no longer be relied upon, and that
> accounting discrepancies could also affect earlier periods.
> 
>  6. Alliance One’s misstated financial statements resulted from improper accounting
> practices at Alliance One Kenya from at least 2011 through September 2015, including recording
> fictitious sales, improper revenue recognition, overstating inventory, and understating costs.
> Alliance One misstated the trade and other receivables, tobacco, cash, advances, other assets, and
> fixed assets, accounts payable and accrued expenses line items in its financial statements.  For the
> same per

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: Inventory, deferred crop costs and revenue at a foreign subsidiary were misstated after local management overrode controls (multi-mechanism).
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: EXPENSE_DEFERRAL, REVENUE_TIMING | task_fit suggestion: boundary | Drafter noted alternatives: EXPENSE_DEFERRAL, REVENUE_TIMING

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['fictitious sales', 'revenue recogni']; EXPENSE_DEFERRAL: ['defer', 'understating costs']
- `warning` `proposed_category_without_cues`: no ACCOUNTING_ESTIMATE definition cue occurs in the input
- `info` `definition_keyword_trap`: 'fictitious sales?' present: REVENUE_TIMING definition keyword; if the falsified figure is not a GAAP revenue line (e.g. circulation counts) guideline T3-R1 says NARRATIVE_DISTORTION

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_pareteum_aaer4247_t3'></a>Item 20 of 34 — PARETEUM Corp: Task 3 (fraud pattern)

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
- Drafter note: order summary section (T3-R5)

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
- Drafter note: order summary section (T3-R5)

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

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Revenue was recognized on non-binding purchase orders and before product shipment.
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

---
## <a id='ex_case_sequenti_aaer4277_t3'></a>Item 21 of 34 — Sequential Brands Group, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_sequenti_aaer4277_t3`
- **Case / Issuer:** Sequential Brands Group, Inc. (CIK `0001648428`)
- **SEC Release:** AAER-4277 (2021-12-15) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-25289
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
Litigation Release No. 25289 / December 15, 2021 Accounting and Auditing Enforcement Release No. 4277 / December 15, 2021 Securities and Exchange Commission v. Sequential Brands Group, Inc., Case No. 20-CV-10471 (JPO) (SDNY filed Dec. 11, 2020) MAIN CONTENT Text Goes here The Securities and Exchange Commission today announced that Sequential Brands Group, Inc., agreed to the entry of a final judgment permanently enjoining Sequential from future violations of the antifraud provision of Section 17(a)(3) of the Securities Act of 1933 and certain reporting, books and records, and internal control provisions under the Securities Exchange Act of 1934. The U.S. District Court for the Southern District of New York entered the final judgment against Sequential on December 1, 2021. The SEC's complaint alleged that Sequential failed to properly assess its goodwill for potential impairment after several months of declining stock prices followed by a precipitous drop in early November 2016. According to the complaint, in December 2016, shortly after Sequential passed its annual goodwill testing, the company conducted internal calculations showing that, in light of the declining stock price, Sequential would fail the first step of its disclosed two-step impairment test. The complaint alleged that the company ignored this objective evidence of impairment. Instead, the complaint alleges, Sequential performed a qualitative analysis that omitted any mention of its internal calculations, as well as numerous other negative developments in the company's business, leading it to unreasonably conclude that goodwill was not impaired. As alleged, by avoiding an impairment to its goodwill in 2016, Sequential inflated its income from operations, created a false impression of its financial condition, and misstated its financial statements and reports for almost a year. Sequential allegedly continued to improperly account for goodwill in the next three quarters, before belatedly impairing all of its goodwill-totaling $304 million-in the fourth quarter of 2017. Without admitting or denying the allegations of the complaint, Sequential agreed to be permanently enjoined from violating the antifraud provision of Section 17(a)(3) of the Securities Act; the reporting provisions of Exchange Act Section 13(a) and Rules 12b-20, 13a-1, 13a-11, and 13a-13 thereunder; the books and records provision of Exchange Act Section 13(b)(2)(A); and the internal control provisions of Exchange Act Section 13(b)(2)(B). In light of Sequential's financial condition as set forth in filings before the bankruptcy court in the case Sequential Brands Group, Inc., et al., Chapter 11, Case No. 21-11194 (JTD) pending in the U.S. Bankruptcy Court District of Delaware, the final judgment does not impose a monetary penalty.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_sequenti_aaer4277_t3_0`
- Document: AAER order / release — dated 2021-12-15
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-25289
- Where: page n/a
- Find via Ctrl+F: search the source for: “Litigation Release No. 25289 / December 15, 2021 Accounting…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> Litigation Release No. 25289 / December 15, 2021
> 
> Accounting and Auditing Enforcement Release No. 4277 / December 15, 2021
> 
> Securities and Exchange Commission v. Sequential Brands Group, Inc., Case No. 20-CV-10471 (JPO) (SDNY filed Dec. 11, 2020)
> 
> MAIN CONTENT
> Text Goes here
> 
> The Securities and Exchange Commission today announced that Sequential Brands Group, Inc., agreed to the entry of a final judgment permanently enjoining Sequential from future violations of the antifraud provision of Section 17(a)(3) of the Securities Act of 1933 and certain reporting, books and records, and internal control provisions under the Securities Exchange Act of 1934. The U.S. District Court for the Southern District of New York entered the final judgment against Sequential on December 1, 2021.
> 
> The SEC's complaint alleged that Sequential failed to properly assess its goodwill for potential impairment after several months of declining stock prices followed by a precipitous drop in early November 2016. According to the complaint, in December 2016, shortly after Sequential passed its annual goodwill testing, the company conducted internal calculations showing that, in light of the declining stock price, Sequential would fail the first step of its disclosed two-step impairment test. The complaint alleged that the company ignored this objective evidence of impairment. Instead, the complaint alleges, Sequential performed a qualitative analysis that omitted any mention of its internal calculations, as well as numerous other negative developments in the company's business, leading it to unreasonably conclude that goodwill was not impaired. As alleged, by avoiding an impairment to its goodwill in 2016, Sequential inflated its income from operations, created a false impression of its financial condition, and misstated its financial statements and reports for almost a year. Sequential allegedly continued to improperly account for goodwill in the next three quarters, before belatedly impairing all of its goodwill-totaling $304 million-in the fourth quarter of 2017.
> 
> Without admitting or denying the allegations of the complaint, Sequential agreed to be permanently enjoined from violating the antifraud provision of Section 17(a)(3) of the Securities Act; the reporting provisions of Exchange Act Section 13(a) and Rules 12b-20, 13a-1, 13a-11, and 13a-13 thereunder; the books and records provision of Exchange Act Section 13(b)(2)(A); and the internal control provisions of Exchange Act Section 13(b)(2)(B).
> 
> In light of Sequential's financial condition as set forth in filings before the bankruptcy court in the case Sequential Brands Group, Inc., et al., Chapter 11, Case No. 21-11194 (JTD) pending in the U.S. Bankruptcy Court District of Delaware, the final judgment does not impose a monetary penalty.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: Goodwill was not properly assessed for impairment.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: EXPENSE_DEFERRAL | task_fit suggestion: boundary | Drafter noted alternatives: EXPENSE_DEFERRAL

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['impairment', 'judgment']; NARRATIVE_DISTORTION: ['omit']
- `info` `definition_keyword_trap`: 'impairment' present: appears in BOTH ACCOUNTING_ESTIMATE ('impairment judgments') and EXPENSE_DEFERRAL ('delayed impairment recognition'); guideline T3-R3

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_powersol_aaer4169_t3'></a>Item 22 of 34 — POWER SOLUTIONS INTERNATIONAL, INC.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_powersol_aaer4169_t3`
- **Case / Issuer:** POWER SOLUTIONS INTERNATIONAL, INC. (CIK `0001137091`)
- **SEC Release:** AAER-4169 (2020-09-24) — https://www.sec.gov/files/litigation/admin/2020/34-89984.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This case concerns accounting fraud by former executives of PSI, a publicly traded company that manufactures and sells engines. Gary Winemaster (“Winemaster”), PSI’s former Chief Executive Officer, Craig Davis (“Davis”), PSI’s former Vice President of Sales, and James Needham (“Needham”), PSI’s former General Manager for Industrial, Heavy Duty Products, fraudulently inflated PSI’s revenue in order to try to meet PSI’s prior revenue guidance and analysts’ revenue expectations. As a result of their fraud, PSI issued materially misstated financial statements in its public filings for every period from the fourth quarter of 2014 through the fourth quarter of 2015. Taken together, the fraud caused PSI to overstate its revenues by almost $25 million. 2. Winemaster, Davis and Needham caused PSI to fraudulently recognize revenue for purported sales of products that the customer had not yet agreed to accept; that had not yet been completed to customer specifications; and for which Winemaster, Davis and Needham had negotiated improper “bill and hold” arrangements. They also caused PSI to improperly recognize revenue for transactions for which they had created undisclosed side agreements that included contingencies such as product return rights and special financing and payment terms. They also caused PSI to improperly recognize revenue in amounts that exceeded the actual sale price. 3. Winemaster, Davis, and Needham orchestrated the transactions that resulted in the accounting misstatements. They engineered transactions designed to create the appearance of revenue in certain periods when, in fact, PSI was not entitled to report revenue from those transactions at that time. 4. Winemaster, Davis, and Needham also misled certain members of PSI’s accounting department, or hid information from them, to ensure that PSI recognized revenue from the transactions in question. They misled accounting department personnel in an effort to meet PSI’s revenue targets. They also engaged in fraudulent conduct to conceal the true nature of several transactions from PSI’s auditor (“Auditor A”). 5. Beginning in August 2016, PSI disclosed information concerning its misstated financial statements in various Forms 8-K filed over time. When PSI disclosed this information about its financials, PSI’s stock price fell significantly. [...] 6. On May 16, 2019, PSI issued restated financial statements when it filed its 2017 Form 10-K. The restated financial statements included significant reductions in revenue as a result of PSI’s fraud. The reductions in revenue as a result of the fraud totaled $846,000 for the fourth quarter of 2014, and more than $24 million for fiscal year 2015. In addition to the fraud-related adjustments, PSI also made other revenue-related adjustments to its previously issued financial statements. 7. The following chart summarizes the quantitative impact on PSI’s financial statements from its accounting fraud: RESPONDENT 8. Power Solutions International, Inc., a Delaware corporation headquartered in Wood Dale, Illinois, manufactures and sells power systems to industrial equipment manufacturers and transportation companies. PSI became a publicly traded company on April 29, 2011. PSI’s common stock was registered with the SEC pursuant to Section 12(b) of the Exchange Act and traded on the NASDAQ as “PSIX.” NASDAQ delisted PSI’s common stock on April 17, 2017 for its failure to timely file required periodic reports with the SEC.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_powersol_aaer4169_t3_0`
- Document: AAER order / release — dated 2020-09-24
- SEC URL: https://www.sec.gov/files/litigation/admin/2020/34-89984.pdf
- Where: page 2 of 33
- Find via Ctrl+F: search the source for: “1. This case concerns accounting fraud by former executives…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. This case concerns accounting fraud by former executives of PSI, a publicly traded
> company that manufactures and sells engines. Gary Winemaster (“Winemaster”), PSI’s former
> Chief Executive Officer, Craig Davis (“Davis”), PSI’s former Vice President of Sales, and James
> Needham (“Needham”), PSI’s former General Manager for Industrial, Heavy Duty Products,
> fraudulently inflated PSI’s revenue in order to try to meet PSI’s prior revenue guidance and
> analysts’ revenue expectations. As a result of their fraud, PSI issued materially misstated financial
> statements in its public filings for every period from the fourth quarter of 2014 through the fourth
> quarter of 2015. Taken together, the fraud caused PSI to overstate its revenues by almost $25
> million.
> 2. Winemaster, Davis and Needham caused PSI to fraudulently recognize revenue for
> purported sales of products that the customer had not yet agreed to accept; that had not yet been
> completed to customer specifications; and for which Winemaster, Davis and Needham had
> negotiated improper “bill and hold” arrangements. They also caused PSI to improperly recognize
> revenue for transactions for which they had created undisclosed side agreements that included
> contingencies such as product return rights and special financing and payment terms. They also
> caused PSI to improperly recognize revenue in amounts that exceeded the actual sale price.
> 3. Winemaster, Davis, and Needham orchestrated the transactions that resulted in the
> accounting misstatements. They engineered transactions designed to create the appearance of
> revenue in certain periods when, in fact, PSI was not entitled to report revenue from those
> transactions at that time.
> 4. Winemaster, Davis, and Needham also misled certain members of PSI’s accounting
> department, or hid information from them, to ensure that PSI recognized revenue from the
> transactions in question. They misled accounting department personnel in an effort to meet PSI’s
> revenue targets. They also engaged in fraudulent conduct to conceal the true nature of several
> transactions from PSI’s auditor (“Auditor A”).
> 5. Beginning in August 2016, PSI disclosed information concerning its misstated
> financial statements in various Forms 8-K filed over time. When PSI disclosed this information
> about its financials, PSI’s stock price fell significantly.

**[model-visible source]** `Evidence ID: ev_case_powersol_aaer4169_t3_1`
- Document: AAER order / release — dated 2020-09-24
- SEC URL: https://www.sec.gov/files/litigation/admin/2020/34-89984.pdf
- Where: page 3 of 33; order paragraph ≈5 (approximate; check the page)
- Find via Ctrl+F: search the source for: “6. On May 16, 2019, PSI issued restated financial…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 6. On May 16, 2019, PSI issued restated financial statements when it filed its 2017
> Form 10-K. The restated financial statements included significant reductions in revenue as a result
> of PSI’s fraud. The reductions in revenue as a result of the fraud totaled $846,000 for the fourth
> quarter of 2014, and more than $24 million for fiscal year 2015. In addition to the fraud-related
> adjustments, PSI also made other revenue-related adjustments to its previously issued financial
> statements.
> 7. The following chart summarizes the quantitative impact on PSI’s financial
> statements from its accounting fraud:
> 
> 
> RESPONDENT
> 8. Power Solutions International, Inc., a Delaware corporation headquartered in
> Wood Dale, Illinois, manufactures and sells power systems to industrial equipment manufacturers
> and transportation companies. PSI became a publicly traded company on April 29, 2011. PSI’s
> common stock was registered with the SEC pursuant to Section 12(b) of the Exchange Act and
> traded on the NASDAQ as “PSIX.” NASDAQ delisted PSI’s common stock on April 17, 2017 for
> its failure to timely file required periodic reports with the SEC.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Revenue was fraudulently recognized on purported sales to meet revenue guidance.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['bill and hold', 'recognize revenue', 'recognized revenue']; EARNINGS_SMOOTHING: ['meet psi’s revenue targets']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_steinmar_aaer3704_t3'></a>Item 23 of 34 — Stein Mart, Inc.: Task 3 (fraud pattern)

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
- Drafter note: order summary section (T3-R5)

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
- Drafter note: order summary section (T3-R5)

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

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: Inventory subject to permanent markdowns was valued as if the markdowns were temporary, misstating pre-tax income.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: EXPENSE_DEFERRAL | task_fit suggestion: core | Drafter noted alternatives: EXPENSE_DEFERRAL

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
## <a id='ex_case_quantumc_aaer4110_t3'></a>Item 24 of 34 — Quantum Corporation: Task 3 (fraud pattern)

- **Example ID:** `ex_case_quantumc_aaer4110_t3`
- **Case / Issuer:** Quantum Corporation (CIK `n/a`)
- **SEC Release:** AAER-4110 (2019-12-20) — https://www.sec.gov/files/litigation/admin/2019/34-87812.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. Quantum is a public data storage company that manufactures and sells hardware to channel partners such as distributors and resellers, as well as to end-user customers. Between the fourth quarter of its 2015 fiscal year (which ended March 31, 2015) and the second quarter of its 2018 fiscal year (which ended September 30, 2017) (“the restatement period”), Quantum recognized revenue from dozens of transactions with channel partners without meeting the necessary revenue recognition criteria under Generally Accepted Accounting Principles (“GAAP”). These errors caused Quantum to materially overstate its revenue for certain reporting periods and to understate its revenue in other periods. 2. Quantum’s revenue recognition errors resulted from internal accounting control failures, including insufficient controls to provide reasonable assurance that the relevant accounting personnel had sufficient expertise and knowledge regarding channel partner transactions to make appropriate revenue recognition determinations. In this environment, Quantum’s revenue recognition errors continued unchecked for almost three years. 3. In 2019, Quantum disclosed material misstatements in its consolidated financial statements for three annual periods and five quarterly periods and announced a restatement, as well as material weaknesses in its internal control over financial reporting.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_quantumc_aaer4110_t3_0`
- Document: AAER order / release — dated 2019-12-20
- SEC URL: https://www.sec.gov/files/litigation/admin/2019/34-87812.pdf
- Where: page 2 of 8
- Find via Ctrl+F: search the source for: “1. Quantum is a public data storage company that…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. Quantum is a public data storage company that manufactures and sells hardware to
> channel partners such as distributors and resellers, as well as to end-user customers.  Between the
> fourth quarter of its 2015 fiscal year (which ended March 31, 2015) and the second quarter of its
> 2018 fiscal year (which ended September 30, 2017) (“the restatement period”), Quantum
> recognized revenue from dozens of transactions with channel partners without meeting the
> necessary revenue recognition criteria under Generally Accepted Accounting Principles (“GAAP”).
> These errors caused Quantum to materially overstate its revenue for certain reporting periods and to
> understate its revenue in other periods.
> 2. Quantum’s revenue recognition errors resulted from internal accounting control
> failures, including insufficient controls to provide reasonable assurance that the relevant accounting
> personnel had sufficient expertise and knowledge regarding channel partner transactions to make
> appropriate revenue recognition determinations.  In this environment, Quantum’s revenue
> recognition errors continued unchecked for almost three years.
> 3. In 2019, Quantum disclosed material misstatements in its consolidated financial
> statements for three annual periods and five quarterly periods and announced a restatement, as well
> as material weaknesses in its internal control over financial reporting.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Revenue was recognized on channel-partner transactions before the revenue recognition criteria were met.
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
## <a id='ex_case_thephoen_aaer3789_t3'></a>Item 25 of 34 — The Phoenix Companies, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_thephoen_aaer3789_t3`
- **Case / Issuer:** The Phoenix Companies, Inc. (CIK `n/a`)
- **SEC Release:** AAER-3789 (2016-07-15) — https://www.sec.gov/files/litigation/admin/2016/34-78341.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. On November 8, 2012, Phoenix, a public company with shares traded on the New York Stock Exchange, announced that its previously issued audited financial statements included in Forms 10-K for the years ended December 31, 2011, 2010, and 2009 could no longer be relied upon and would be restated, along with the unaudited financial statements for quarterly periods included in Forms 10-Q going back to March 31, 2011. Phoenix also warned that “[m]anagement will likely conclude that there are one or more material weaknesses” in its disclosure controls and procedures and internal controls over financial reporting. 2. As Phoenix worked through the restatement process of reviewing its previous filings and trying to correct its financials, it discovered, in consultation with its auditors, dozens of additional errors, including basic errors in its calculations, assumptions, and application of accounting guidance to complex insurance products. Some of the errors were due to improper accounting determinations, while others reflected carelessness in the implementation of Phoenix’s accounting systems.2 3. On April 1, 2014, Phoenix filed its Form 10-K for the year ended December 31, 2012 (the “Restatement 10-K”), and in this filing Phoenix restated and amended its consolidated financial statements for the years ended December 31, 2011 and 2010. There were several categories of identified errors in the Restatement 10-K, including: 1) Accounting for Certain Universal Life Type Products; 2) Loss Recognition; 3) Fixed Indexed Annuities; and 4) Derivative Valuation. Additionally, Phoenix identified several material weaknesses in internal controls over financial reporting. [...] 4. Based on the foregoing, and by the respective acts and omissions described below, Respondent violated the reporting, internal accounting controls, and books-and-records provisions of the federal securities laws.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_thephoen_aaer3789_t3_0`
- Document: AAER order / release — dated 2016-07-15
- SEC URL: https://www.sec.gov/files/litigation/admin/2016/34-78341.pdf
- Where: page 2 of 9
- Find via Ctrl+F: search the source for: “1. On November 8, 2012, Phoenix, a public company…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. On November 8, 2012, Phoenix, a public company with shares traded on the New
> York Stock Exchange, announced that its previously issued audited financial statements included
> in Forms 10-K for the years ended December 31, 2011, 2010, and 2009 could no longer be relied
> upon and would be restated, along with the unaudited financial statements for quarterly periods
> included in Forms 10-Q going back to March 31, 2011.  Phoenix also warned that “[m]anagement
> will likely conclude that there are one or more material weaknesses” in its disclosure controls and
> procedures and internal controls over financial reporting.
> 2. As Phoenix worked through the restatement process of reviewing its previous
> filings and trying to correct its financials, it discovered, in consultation with its auditors, dozens of
> additional errors, including basic errors in its calculations, assumptions, and application of
> accounting guidance to complex insurance products.  Some of the errors were due to improper
> accounting determinations, while others reflected carelessness in the implementation of Phoenix’s
> accounting systems.2
> 3. On April 1, 2014, Phoenix filed its Form 10-K for the year ended December 31,
> 2012 (the “Restatement 10-K”), and in this filing Phoenix restated and amended its consolidated
> financial statements for the years ended December 31, 2011 and 2010.  There were several
> categories of identified errors in the Restatement 10-K, including: 1) Accounting for Certain
> Universal Life Type Products; 2) Loss Recognition; 3) Fixed Indexed Annuities; and 4) Derivative
> Valuation. Additionally, Phoenix identified several material weaknesses in internal controls over
> financial reporting.

**[model-visible source]** `Evidence ID: ev_case_thephoen_aaer3789_t3_1`
- Document: AAER order / release — dated 2016-07-15
- SEC URL: https://www.sec.gov/files/litigation/admin/2016/34-78341.pdf
- Where: page 3 of 9; order paragraph ≈3 (approximate; check the page)
- Find via Ctrl+F: search the source for: “4. Based on the foregoing, and by the respective…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 4. Based on the foregoing, and by the respective acts and omissions described below,
> Respondent violated the reporting, internal accounting controls, and books-and-records provisions
> of the federal securities laws.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: Basic errors in calculations, assumptions and application of accounting guidance to complex insurance products required a multi-year restatement.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: boundary

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['assumption']; NARRATIVE_DISTORTION: ['omission']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_rinointe_aaer3482_t3'></a>Item 26 of 34 — RINO International Corporation, Dejun "David" Zou: Task 3 (fraud pattern)

- **Example ID:** `ex_case_rinointe_aaer3482_t3`
- **Case / Issuer:** RINO International Corporation, Dejun "David" Zou (CIK `n/a`)
- **SEC Release:** AAER-3482 (2013-05-15) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22699
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
Litigation Release No. 22699 / May 15, 2013 Accounting and Auditing Enforcement Release No. 3482 / May 15, 2013 Securities and Exchange Commission v. RINO International Corporation, Dejun "David" Zou, and Jianping "Amy" Qiu, Civil Action No. 1:13-cv-00711 SEC Charges RINO, Its CEO, and Its Chairman of the Board with Scheme to Overstate Revenues and Divert Money for Personal Use The Securities and Exchange Commission today charged RINO International Corporation, its Chief Executive Officer, Dejun "David" Zou, and its Chairman of the Board, Jianping "Amy" Qiu with engaging in a scheme to overstate RINO's revenues and divert proceeds from a securities offering for their personal use in violation of the anti-fraud, reporting, books and records, and internal control provisions of the federal securities laws. RINO, Zou, and Qiu have agreed to settle the SEC's claims against them. RINO, a holding company for subsidiaries that manufacture, install, and service equipment for the Chinese steel industry, became a China-based U.S. issuer through a reverse merger in October 2007. According to the SEC's complaint, Zou, a Chinese national living in China, and Qiu, a Chinese national living in California, diverted some of the proceeds from an offering of securities by RINO in December 2009. Zou and Qiu are alleged to have used the proceeds to purchase a $3.5 million family home for personal use. RINO, Zou, and Qiu initially failed to disclose this diversion, and conflicting information was provided to RINO's outside auditor about the expenditure. Zou and Qiu also used offering proceeds to pay for automobiles as well as designer clothing and accessories without recording them as personal expenses or otherwise disclosing them in RINO's public filings. The Commission further alleges that RINO's SEC filings contained materially false and misleading statements and omissions concerning RINO's revenue and operations between 2008 and 2010. According to the complaint, RINO maintained two conflicting sets of financial records â" one set of books for filings in China and another set of books for filings in the U.S. The Chinese books reflected sales of approximately $31 million from the first quarter of 2008 through the first three quarters of 2010. But the U.S. books that formed the basis for RINO's SEC filings contained false contracts and portrayed sales revenues of approximately $491 million during that same time period â" more than 15 times greater than the revenues recorded in the Chinese books. The complaint alleges that Zou and Qiu knew or were reckless in not knowing that the U.S. books were supported by false contracts and, nonetheless, signed and certified RINO's public filings containing false and misleading statements and omissions about RINO's revenue and operations.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_rinointe_aaer3482_t3_0`
- Document: AAER order / release — dated 2013-05-15
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22699
- Where: page n/a
- Find via Ctrl+F: search the source for: “Litigation Release No. 22699 / May 15, 2013 Accounting…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> Litigation Release No. 22699 / May 15, 2013
> 
> Accounting and Auditing Enforcement Release No. 3482 / May 15, 2013
> 
> Securities and Exchange Commission v. RINO International Corporation, Dejun "David" Zou, and Jianping "Amy" Qiu, Civil Action No. 1:13-cv-00711
> 
> SEC Charges RINO, Its CEO, and Its Chairman of the Board with Scheme to Overstate Revenues and Divert Money for Personal Use
> 
> The Securities and Exchange Commission today charged RINO International Corporation, its Chief Executive Officer, Dejun "David" Zou, and its Chairman of the Board, Jianping "Amy" Qiu with engaging in a scheme to overstate RINO's revenues and divert proceeds from a securities offering for their personal use in violation of the anti-fraud, reporting, books and records, and internal control provisions of the federal securities laws. RINO, Zou, and Qiu have agreed to settle the SEC's claims against them.
> 
> RINO, a holding company for subsidiaries that manufacture, install, and service equipment for the Chinese steel industry, became a China-based U.S. issuer through a reverse merger in October 2007. According to the SEC's complaint, Zou, a Chinese national living in China, and Qiu, a Chinese national living in California, diverted some of the proceeds from an offering of securities by RINO in December 2009. Zou and Qiu are alleged to have used the proceeds to purchase a $3.5 million family home for personal use. RINO, Zou, and Qiu initially failed to disclose this diversion, and conflicting information was provided to RINO's outside auditor about the expenditure. Zou and Qiu also used offering proceeds to pay for automobiles as well as designer clothing and accessories without recording them as personal expenses or otherwise disclosing them in RINO's public filings.
> 
> The Commission further alleges that RINO's SEC filings contained materially false and misleading statements and omissions concerning RINO's revenue and operations between 2008 and 2010. According to the complaint, RINO maintained two conflicting sets of financial records â" one set of books for filings in China and another set of books for filings in the U.S. The Chinese books reflected sales of approximately $31 million from the first quarter of 2008 through the first three quarters of 2010. But the U.S. books that formed the basis for RINO's SEC filings contained false contracts and portrayed sales revenues of approximately $491 million during that same time period â" more than 15 times greater than the revenues recorded in the Chinese books. The complaint alleges that Zou and Qiu knew or were reckless in not knowing that the U.S. books were supported by false contracts and, nonetheless, signed and certified RINO's public filings containing false and misleading statements and omissions about RINO's revenue and operations.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Revenues were overstated through a scheme while offering proceeds were diverted for personal use.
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

---
## <a id='ex_case_thestjoe_aaer3716_t3'></a>Item 27 of 34 — ST JOE Co: Task 3 (fraud pattern)

- **Example ID:** `ex_case_thestjoe_aaer3716_t3`
- **Case / Issuer:** ST JOE Co (CIK `0000745308`)
- **SEC Release:** AAER-3716 (2015-10-27) — https://www.sec.gov/files/litigation/admin/2015/33-9967.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
The St. Joe Company, an NYSE-listed real estate developer, timberland owner, and resort operator, its former senior management, and others, committed or caused violations of the federal securities laws, resulting in materially overstated earnings and assets during 2009 and 2010.4 The underlying improper conduct comprised, first, failing in two respects to comply with Generally Accepted Accounting Principles (“GAAP”) in the impairment testing of the Company’s real estate development assets; second, after discovering the broader of the aforementioned GAAP lapses in October 2010, (i) failing to identify or correct any resulting errors in prior-period financial statements and (ii) improperly using assumptions based on conditions not existing as of the quarter ended
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_thestjoe_aaer3716_t3_0`
- Document: AAER order / release — dated 2015-10-27
- SEC URL: https://www.sec.gov/files/litigation/admin/2015/33-9967.pdf
- Where: page 2 of 15
- Find via Ctrl+F: search the source for: “The St. Joe Company, an NYSE-listed real estate developer,…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> The St. Joe Company, an NYSE-listed real estate developer, timberland owner, and resort
> operator, its former senior management, and others, committed or caused violations of the federal
> securities laws, resulting in materially overstated earnings and assets during 2009 and 2010.4  The
> underlying improper conduct comprised, first, failing in two respects to comply with Generally
> Accepted Accounting Principles (“GAAP”) in the impairment testing of the Company’s real estate
> development assets; second, after discovering the broader of the aforementioned GAAP lapses in
> October 2010, (i) failing to identify or correct any resulting errors in prior-period financial statements
> and (ii) improperly using assumptions based on conditions not existing as of the quarter ended

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: Impairment testing of real estate development assets did not comply with GAAP and used improper assumptions, overstating earnings and assets.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: EXPENSE_DEFERRAL | task_fit suggestion: core | Drafter noted alternatives: EXPENSE_DEFERRAL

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
## <a id='ex_case_sabasoft_aaer3583_t3'></a>Item 28 of 34 — Saba Software, Inc., Patrick Farrell: Task 3 (fraud pattern)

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
- Drafter note: order summary section (T3-R5)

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
- Drafter note: order summary section (T3-R5)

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

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Consultants' time records were falsified (recorded before work was performed) so that professional-services revenue was recognized early.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['revenue recogni']; NARRATIVE_DISTORTION: ['press release']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_unitedpa_aaer4542_t3'></a>Item 29 of 34 — UNITED PARCEL SERVICE INC: Task 3 (fraud pattern)

- **Example ID:** `ex_case_unitedpa_aaer4542_t3`
- **Case / Issuer:** UNITED PARCEL SERVICE INC (CIK `0001090727`)
- **SEC Release:** AAER-4542 (2024-11-22) — https://www.sec.gov/files/litigation/admin/2024/33-11328.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This matter concerns UPS’s failures to adhere to the basic accounting principle that the “fair value” of an asset is the price that would be received to sell that asset in an orderly transaction between market participants. These failures resulted in material misrepresentations to investors regarding its earnings and other reported items and activities. 2. In 2019, UPS’s corporate strategy group conducted a months-long analysis of one of the company’s worst performing business units, UPS Freight. Although UPS was carrying the business on its balance sheet at $1.4 billion, the 2019 analysis, which was available prior to the company’s annual goodwill impairment test, concluded Freight was likely to sell for only about $350 million to $650 million. This reflected that the nearly $500 million of goodwill associated with Freight was impaired. An impairment in that amount would have materially reduced UPS’s earnings, goodwill balances, and shareowners’ equity. 3. However when conducting the goodwill impairment testing required by Generally Accepted Accounting Principles in 2019, UPS ignored the company’s own assessment of Freight’s fair value. Instead it relied on valuation estimates prepared by an external consultant to support the carrying value UPS had assigned to Freight without giving the consultant the information it needed to fairly value the business. For example, UPS did not inform the consultant that its internal analysis had concluded a prospective buyer would expect Freight to generate significantly less profit after it was sold because it would no longer benefit from synergies and other cost savings it was getting as part of UPS. Using financial information and assumptions provided or approved by UPS, the consultant valued Freight at about $2 billion. It was clear that the consultant’s valuation was based on assumptions a prospective buyer would not make in valuing Freight, and therefore did not produce a fair value estimate determined in accordance with GAAP. Nevertheless, UPS relied on this valuation and did not record a goodwill impairment. 4. UPS decided to seek a sale of Freight in 2020. In October 2020, UPS executed a non-binding term sheet with a prospective buyer to sell Freight for $800 million subject to various adjustments that were likely to reduce the final price. Yet when conducting the goodwill impairment test for 2020, UPS did not consider this proposed transaction when valuing Freight. Instead UPS relied again on the consultant’s valuation of Freight without informing the consultant of the terms of the sale transaction the company was pursuing. As in 2019, the consultant again valued Freight at about $2 billion using financial information and assumptions provided or approved by UPS that market participants would not make, and thus did not reflect Freight’s fair value. 5. In 2019 and 2020, UPS made various disclosures regarding the amount of its earnings, goodwill balances, and shareowners’ equity that were materially misleading. UPS failed [...] 6. UPS finally concluded that Freight’s goodwill was impaired in the fourth quarter of 2020, when the company wrote off the goodwill after reaching an agreement to sell Freight for a net price of about $650 million. The write-off reduced UPS’s fiscal year 2020 income from continuing operations by about 6%, its fiscal year 2020 net income by about 20 percent, its goodwill balances by about 13 percent, and its shareowners’ equity by about 32 percent. 7. In addition, UPS made false and misleading disclosures during this period about its goodwill impairment testing. For example, in the third quarter of 2020, while UPS was in negotiations to sell Freight for hundreds of millions of dollars below its carrying value, the company falsely claimed in a Form 10-Q that there had been “no events or changes in circumstances” that would indicate Freight’s goodwill may be impaired. 8. As a result of this misconduct, UPS engaged in conduct that materially misled investors and failed to comply with its reporting, books and records, internal accounting controls, internal control over financial reporting, and disclosure controls and procedures obligations.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_unitedpa_aaer4542_t3_0`
- Document: AAER order / release — dated 2024-11-22
- SEC URL: https://www.sec.gov/files/litigation/admin/2024/33-11328.pdf
- Where: page 2 of 15
- Find via Ctrl+F: search the source for: “1. This matter concerns UPS’s failures to adhere to…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. This matter concerns UPS’s failures to adhere to the basic accounting principle that
> the “fair value” of an asset is the price that would be received to sell that asset in an orderly
> transaction between market participants.  These failures resulted in material misrepresentations to
> investors regarding its earnings and other reported items and activities.
> 2. In 2019, UPS’s corporate strategy group conducted a months-long analysis of one
> of the company’s worst performing business units, UPS Freight.  Although UPS was carrying the
> business on its balance sheet at $1.4 billion, the 2019 analysis, which was available prior to the
> company’s annual goodwill impairment test, concluded Freight was likely to sell for only about
> $350 million to $650 million.  This reflected that the nearly $500 million of goodwill associated
> with Freight was impaired.  An impairment in that amount would have materially reduced UPS’s
> earnings, goodwill balances, and shareowners’ equity.
> 3. However when conducting the goodwill impairment testing required by Generally
> Accepted Accounting Principles in 2019, UPS ignored the company’s own assessment of Freight’s
> fair value.  Instead it relied on valuation estimates prepared by an external consultant to support the
> carrying value UPS had assigned to Freight without giving the consultant the information it needed
> to fairly value the business.  For example, UPS did not inform the consultant that its internal
> analysis had concluded a prospective buyer would expect Freight to generate significantly less
> profit after it was sold because it would no longer benefit from synergies and other cost savings it
> was getting as part of UPS.  Using financial information and assumptions provided or approved by
> UPS, the consultant valued Freight at about $2 billion.  It was clear that the consultant’s valuation
> was based on assumptions a prospective buyer would not make in valuing Freight, and therefore
> did not produce a fair value estimate determined in accordance with GAAP.  Nevertheless, UPS
> relied on this valuation and did not record a goodwill impairment.
> 4. UPS decided to seek a sale of Freight in 2020.  In October 2020, UPS executed a
> non-binding term sheet with a prospective buyer to sell Freight for $800 million subject to various
> adjustments that were likely to reduce the final price.  Yet when conducting the goodwill
> impairment test for 2020, UPS did not consider this proposed transaction when valuing Freight.
> Instead UPS relied again on the consultant’s valuation of Freight without informing the consultant
> of the terms of the sale transaction the company was pursuing.  As in 2019, the consultant again
> valued Freight at about $2 billion using financial information and assumptions provided or
> approved by UPS that market participants would not make, and thus did not reflect Freight’s fair
> value.
> 5. In 2019 and 2020, UPS made various disclosures regarding the amount of its
> earnings, goodwill balances, and shareowners’ equity that were materially misleading.  UPS failed

**[model-visible source]** `Evidence ID: ev_case_unitedpa_aaer4542_t3_1`
- Document: AAER order / release — dated 2024-11-22
- SEC URL: https://www.sec.gov/files/litigation/admin/2024/33-11328.pdf
- Where: page 3 of 15; order paragraph ≈5 (approximate; check the page)
- Find via Ctrl+F: search the source for: “6. UPS finally concluded that Freight’s goodwill was impaired…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 6. UPS finally concluded that Freight’s goodwill was impaired in the fourth quarter of
> 2020, when the company wrote off the goodwill after reaching an agreement to sell Freight for a
> net price of about $650 million.  The write-off reduced UPS’s fiscal year 2020 income from
> continuing operations by about 6%, its fiscal year 2020 net income by about 20 percent, its
> goodwill balances by about 13 percent, and its shareowners’ equity by about 32 percent.
> 7. In addition, UPS made false and misleading disclosures during this period about its
> goodwill impairment testing.  For example, in the third quarter of 2020, while UPS was in
> negotiations to sell Freight for hundreds of millions of dollars below its carrying value, the
> company falsely claimed in a Form 10-Q that there had been “no events or changes in
> circumstances” that would indicate Freight’s goodwill may be impaired.
> 8. As a result of this misconduct, UPS engaged in conduct that materially misled
> investors and failed to comply with its reporting, books and records, internal accounting controls,
> internal control over financial reporting, and disclosure controls and procedures obligations.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: Goodwill of a business unit was not impaired because fair value was not measured as the price a market participant would pay, despite an internal analysis showing a much lower sale value.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: EXPENSE_DEFERRAL | task_fit suggestion: core | Drafter noted alternatives: EXPENSE_DEFERRAL

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['assumption', 'estimat', 'fair value', 'impairment']; EXPENSE_DEFERRAL: ['cost savings']; NARRATIVE_DISTORTION: ['materially misleading', 'misleading disclosures', 'misrepresent']
- `info` `definition_keyword_trap`: 'impairment' present: appears in BOTH ACCOUNTING_ESTIMATE ('impairment judgments') and EXPENSE_DEFERRAL ('delayed impairment recognition'); guideline T3-R3

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_saexplor_aaer4402_t3'></a>Item 30 of 34 — SAExploration Holdings, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_saexplor_aaer4402_t3`
- **Case / Issuer:** SAExploration Holdings, Inc. (CIK `n/a`)
- **SEC Release:** AAER-4402 (2023-04-25) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-25700
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
Litigation Release No. 25700 / April 25, 2023 Accounting and Auditing Enforcement No. 4402 / April 25, 2023 Securities and Exchange Commission v. SAExploration Holdings, Inc., et al., No. 1:20-CV-08423 (S.D.N.Y. filed Oct. 8, 2020) SEC Obtains Final Judgment from Former Executive for His Role in $100 Million Accounting Fraud On April 21, 2023, the U.S. District Court for the Southern District of New York entered final judgment against Jeffrey Hastings for his role in a multi-year accounting fraud engaged in while he was CEO of Houston-based seismic data company SAExploration Holdings, Inc. (SAE). The SEC's amended complaint alleges that Hastings and three other former SAE executives falsely inflated the revenue of SAE by approximately $100 million and concealed their theft of millions of dollars from the company. According to the SEC's amended complaint, Hastings, along with his co-defendants, caused SAE to enter into a series of seismic data acquisition contracts totaling approximately $140 million with a purportedly unrelated Alaska-based company that was in fact controlled by Hastings and co-defendant Brent Whiteley. The amended complaint alleges that SAE improperly recorded approximately $100 million in revenue in light of the Alaskan company's inability to pay and the SAE executives' control of the company. As also alleged, Hastings and his co-defendants misappropriated $12 million from SAE and routed approximately half of those funds back to SAE to create the false impression that the related Alaskan company was actually paying SAE for seismic data, and then kept the remainder of the misappropriated funds for themselves. Without denying the SEC's allegations, Hastings consented to the entry of a final judgment permanently enjoining him from violating Section 17(a) of the Securities Act of 1933 and Sections 10(b), 13(a), 13(b)(2)(A), 13(b)(2)(B), and 13(b)(5) of the Securities Exchange Act of 1934, Rules 10b-5, 12b-20, 13a-1, 13a-11, 13a-13, 13b2-1, 13b2-2, and 13a-14 thereunder, and Section 304(a) of the Sarbanes-Oxley Act of 2002 ("SOX"). The final judgment also orders Hastings to pay $1,116,987.27 in disgorgement plus $194,835.52 in prejudgment interest, for a total of $1,311,822.79, which shall be deemed satisfied by the Order of Restitution entered against Hastings in the criminal case of United States v. Hastings, No. 1:20-cr-534-GHW-1 (S.D.N.Y.). Hastings was also ordered to reimburse SAE $1,206,626 pursuant to Section 304(a) of the SOX. On December 17, 2020, the U.S. District Court for the Southern District of New York entered a final consent judgment against SAE. The SEC's ongoing litigation against other defendants is being conducted by Nick Margida, Peter Lallas and Yael Berger, and supervised by James Connor. Resources Final Judgment - Jeffrey A. Hastings Order - Lori Hastings Return to top SEC homepage About the SEC Budget & Performance Careers Commission Votes Contact Contracts Transparency
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_saexplor_aaer4402_t3_0`
- Document: AAER order / release — dated 2023-04-25
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-25700
- Where: page n/a
- Find via Ctrl+F: search the source for: “Litigation Release No. 25700 / April 25, 2023 Accounting…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> Litigation Release No. 25700 / April 25, 2023
> 
> Accounting and Auditing Enforcement No. 4402 / April 25, 2023
> 
> Securities and Exchange Commission v. SAExploration Holdings, Inc., et al., No. 1:20-CV-08423 (S.D.N.Y. filed Oct. 8, 2020)
> 
> SEC Obtains Final Judgment from Former Executive for His Role in $100 Million Accounting Fraud
> 
> On April 21, 2023, the U.S. District Court for the Southern District of New York entered final judgment against Jeffrey Hastings for his role in a multi-year accounting fraud engaged in while he was CEO of Houston-based seismic data company SAExploration Holdings, Inc. (SAE). The SEC's amended complaint alleges that Hastings and three other former SAE executives falsely inflated the revenue of SAE by approximately $100 million and concealed their theft of millions of dollars from the company.
> 
> According to the SEC's amended complaint, Hastings, along with his co-defendants, caused SAE to enter into a series of seismic data acquisition contracts totaling approximately $140 million with a purportedly unrelated Alaska-based company that was in fact controlled by Hastings and co-defendant Brent Whiteley. The amended complaint alleges that SAE improperly recorded approximately $100 million in revenue in light of the Alaskan company's inability to pay and the SAE executives' control of the company. As also alleged, Hastings and his co-defendants misappropriated $12 million from SAE and routed approximately half of those funds back to SAE to create the false impression that the related Alaskan company was actually paying SAE for seismic data, and then kept the remainder of the misappropriated funds for themselves.
> 
> Without denying the SEC's allegations, Hastings consented to the entry of a final judgment permanently enjoining him from violating Section 17(a) of the Securities Act of 1933 and Sections 10(b), 13(a), 13(b)(2)(A), 13(b)(2)(B), and 13(b)(5) of the Securities Exchange Act of 1934, Rules 10b-5, 12b-20, 13a-1, 13a-11, 13a-13, 13b2-1, 13b2-2, and 13a-14 thereunder, and Section 304(a) of the Sarbanes-Oxley Act of 2002 ("SOX"). The final judgment also orders Hastings to pay $1,116,987.27 in disgorgement plus $194,835.52 in prejudgment interest, for a total of $1,311,822.79, which shall be deemed satisfied by the Order of Restitution entered against Hastings in the criminal case of United States v. Hastings, No. 1:20-cr-534-GHW-1 (S.D.N.Y.). Hastings was also ordered to reimburse SAE $1,206,626 pursuant to Section 304(a) of the SOX.
> 
> On December 17, 2020, the U.S. District Court for the Southern District of New York entered a final consent judgment against SAE.
> 
> The SEC's ongoing litigation against other defendants is being conducted by Nick Margida, Peter Lallas and Yael Berger, and supervised by James Connor.
> 
> Resources
> 
> Final Judgment - Jeffrey A. Hastings
> 
> Order - Lori Hastings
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

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Executives falsely inflated revenue by approximately $100 million and concealed theft from the company.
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

---
## <a id='ex_case_weatherf_aaer3806_t3'></a>Item 31 of 34 — Weatherford International Corp: Task 3 (fraud pattern)

- **Example ID:** `ex_case_weatherf_aaer3806_t3`
- **Case / Issuer:** Weatherford International Corp (CIK `0001603923`)
- **SEC Release:** AAER-3806 (2016-09-27) — https://www.sec.gov/files/litigation/admin/2016/33-10221.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. Between 2007 and 2012, Weatherford, a large multinational provider of oil and natural gas equipment and services, issued false financial statements that inflated its earnings by over $900 million in violation of U.S. Generally Accepted Accounting Principles (“GAAP”). Weatherford issued materially false and misleading statements about its net income, earnings per share (“EPS”), effective tax rate (“ETR”), and other key financial information. Weatherford did not have sufficient internal accounting controls to identify and properly account for its accounting of income taxes throughout the relevant period. 2. As a result, Weatherford was forced to restate its financial statements on three separate occasions over eighteen months. The first restatement was made public on March 1, 2011 when Weatherford announced that it would restate its financial results for 2007-2010 and that a material weakness existed in its internal control over financial reporting (“ICFR”) for the accounting of income taxes. That restatement, filed on March 8, 2011, reduced previously reported net income by approximately $500 million (the “First Restatement”). $461 million of the First Restatement resulted from a four-year income tax accounting fraud orchestrated by James Hudgins, the Vice President of Tax and later an officer of Weatherford, and Darryl Kitay, the tax manager and later senior tax manager who reported to Hudgins. Hudgins and Kitay made numerous post-closing adjustments or “plugs” to fill gaps to meet ETRs that Weatherford previously disclosed to analysts and the public. This deceptive intercompany tax accounting improperly inflated Weatherford’s earnings and materially understated its ETR and tax expense. 3. The fraud created the misperception that the tax structure Weatherford designed to reduce its tax expense and ETR was far more successful than it actually was. From 2007 to 2010, Weatherford regularly touted its favorable ETR to analysts and investors as one of its key competitive advantages, which it attributed to a superior international tax avoidance structure that Hudgins constructed at the urging of senior management. The purportedly lower ETR rates Weatherford reported throughout this period proved illusory, as the First Restatement made [...] 4. Weatherford announced additional restatements in February 2012 and July 2012 (the “Second Restatement” and “Third Restatement,” respectively). After the First Restatement, Weatherford attempted to remediate its material weakness in internal control over income tax accounting. Throughout its remediation efforts in 2011, Weatherford filed its Forms 10-Q on a timely basis and falsely reassured investors that it was performing additional reconciliations and post-closing procedures to ensure that its financial statements were fairly presented in conformity with GAAP. However, Weatherford, through Hudgins and Kitay, failed to review, assess and quantify known income tax accounting issues that had a high risk of causing additional material misstatement as early as July 2011. When Weatherford filed its Second Restatement on March 15, 2012, Weatherford reported a $256 million drop in net income from 2007-2011 as a result of additional errors in its income tax accounting and its material weakness in internal control over income tax accounting remained. At least $84 million of that drop in net income resulted from an income tax accounting GAAP violation Respondents knew about, but failed to assess and quantify, before Weatherford filed its third quarter financial state
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_weatherf_aaer3806_t3_0`
- Document: AAER order / release — dated 2016-09-27
- SEC URL: https://www.sec.gov/files/litigation/admin/2016/33-10221.pdf
- Where: page 2 of 27
- Find via Ctrl+F: search the source for: “1. Between 2007 and 2012, Weatherford, a large multinational…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. Between 2007 and 2012, Weatherford, a large multinational provider of oil and
> natural gas equipment and services, issued false financial statements that inflated its earnings by
> over $900 million in violation of U.S. Generally Accepted Accounting Principles (“GAAP”).
> Weatherford issued materially false and misleading statements about its net income, earnings per
> share (“EPS”), effective tax rate (“ETR”), and other key financial information.  Weatherford did
> not have sufficient internal accounting controls to identify and properly account for its
> accounting of income taxes throughout the relevant period.
> 
> 2. As a result, Weatherford was forced to restate its financial statements on three
> separate occasions over eighteen months.  The first restatement was made public on March 1, 2011
> when Weatherford announced that it would restate its financial results for 2007-2010 and that a
> material weakness existed in its internal control over financial reporting (“ICFR”) for the
> accounting of income taxes.  That restatement, filed on March 8, 2011, reduced previously
> reported net income by approximately $500 million (the “First Restatement”).  $461 million of
> the First Restatement resulted from a four-year income tax accounting fraud orchestrated by
> James Hudgins, the Vice President of Tax and later an officer of Weatherford, and Darryl Kitay,
> the tax manager and later senior tax manager who reported to Hudgins.  Hudgins and Kitay made
> numerous post-closing adjustments or “plugs” to fill gaps to meet ETRs that Weatherford
> previously disclosed to analysts and the public.  This deceptive intercompany tax accounting
> improperly inflated Weatherford’s earnings and materially understated its ETR and tax expense.
> 
> 3. The fraud created the misperception that the tax structure Weatherford designed
> to reduce its tax expense and ETR was far more successful than it actually was.  From 2007 to
> 2010, Weatherford regularly touted its favorable ETR to analysts and investors as one of its key
> competitive advantages, which it attributed to a superior international tax avoidance structure
> that Hudgins constructed at the urging of senior management.  The purportedly lower ETR rates
> Weatherford reported throughout this period proved illusory, as the First Restatement made

**[model-visible source]** `Evidence ID: ev_case_weatherf_aaer3806_t3_1`
- Document: AAER order / release — dated 2016-09-27
- SEC URL: https://www.sec.gov/files/litigation/admin/2016/33-10221.pdf
- Where: page 3 of 27; order paragraph ≈3 (approximate; check the page)
- Find via Ctrl+F: search the source for: “4. Weatherford announced additional restatements in February 2012 and…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 4. Weatherford announced additional restatements in February 2012 and July 2012
> (the “Second Restatement” and “Third Restatement,” respectively).  After the First Restatement,
> Weatherford attempted to remediate its material weakness in internal control over income tax
> accounting.  Throughout its remediation efforts in 2011, Weatherford filed its Forms 10-Q on a
> timely basis and falsely reassured investors that it was performing additional reconciliations and
> post-closing procedures to ensure that its financial statements were fairly presented in conformity
> with GAAP.  However, Weatherford, through Hudgins and Kitay, failed to review, assess and
> quantify known income tax accounting issues that had a high risk of causing additional material
> misstatement as early as July 2011.  When Weatherford filed its Second Restatement on March 15,
> 2012, Weatherford reported a $256 million drop in net income from 2007-2011 as a result of
> additional errors in its income tax accounting and its material weakness in internal control over
> income tax accounting remained.  At least $84 million of that drop in net income resulted from an
> income tax accounting GAAP violation Respondents knew about, but failed to assess and quantify,
> before Weatherford filed its third quarter financial state

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: Income tax accounting errors inflated reported earnings, EPS and the effective tax rate over several years.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: EARNINGS_SMOOTHING | task_fit suggestion: boundary | Drafter noted alternatives: EARNINGS_SMOOTHING

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: EARNINGS_SMOOTHING: ['eps']; NARRATIVE_DISTORTION: ['misleading statements', 'touted']
- `warning` `proposed_category_without_cues`: no ACCOUNTING_ESTIMATE definition cue occurs in the input

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_subaye_aaer3458_t3'></a>Item 32 of 34 — Subaye, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_subaye_aaer3458_t3`
- **Case / Issuer:** Subaye, Inc. (CIK `n/a`)
- **SEC Release:** AAER-3458 (2013-05-08) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22698
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
Litigation Release No. 22698 / May 8, 2013 Accounting and Auditing Enforcement Release No. 3458 / May 8, 2013 Securities and Exchange Commission v. Subaye, Inc. and James T. Crane, Civil Action No. 13 CIV 3114 (S.D.N.Y.) SEC Charges China-based Company and Former Chief Financial Officer in Fraudulent Scheme involving Non-Existent Computing Business The Securities and Exchange Commission announced today that it filed an enforcement action on May 8, 2013, in federal court in New York City charging Subaye, Inc., a company based in China whose stock trades in the U.S., and James T. Crane, its former Chief Financial Officer and a U.S. citizen believed to be recently living in southern California, with engaging in a fraudulent scheme during 2010-2011. The Commission alleges that Subaye and Crane misrepresented the company's business and operations, deceived the company's auditors, and misled investors about the company's true status and revenues. According to the complaint, Subaye claimed to be operating a cloud computing business but investigations found no evidence of such a business. Subaye has offered to settle the case, while the action against Crane is unsettled. The Commission's complaint, filed in the U.S. District Court for the Southern District of New York, alleges that Subaye began promoting itself during 2010 as a provider of cloud computing services to Chinese businesses. According to the complaint, Subaye claimed to have over 1,400 sales and marketing employees in 2010, with reported revenues of $39 million that fiscal year and projected revenues of more than $71 million for 2011. However, by May 2011, according to the complaint, and Subaye was revealed to be a company with no verifiable revenues, few, if any, real customers, and no infrastructure to support its claimed cloud computing business. The complaint alleges that the business that Subaye had presented to investors and described in filings with the Commission was imaginary and non-existent.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_subaye_aaer3458_t3_0`
- Document: AAER order / release — dated 2013-05-08
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22698
- Where: page n/a
- Find via Ctrl+F: search the source for: “Litigation Release No. 22698 / May 8, 2013 Accounting…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> Litigation Release No. 22698 / May 8, 2013
> 
> Accounting and Auditing Enforcement Release No. 3458 / May 8, 2013
> 
> Securities and Exchange Commission v. Subaye, Inc. and James T. Crane, Civil Action No. 13 CIV 3114 (S.D.N.Y.)
> 
> SEC Charges China-based Company and Former Chief Financial Officer in Fraudulent Scheme involving Non-Existent Computing Business
> 
> The Securities and Exchange Commission announced today that it filed an enforcement action on May 8, 2013, in federal court in New York City charging Subaye, Inc., a company based in China whose stock trades in the U.S., and James T. Crane, its former Chief Financial Officer and a U.S. citizen believed to be recently living in southern California, with engaging in a fraudulent scheme during 2010-2011. The Commission alleges that Subaye and Crane misrepresented the company's business and operations, deceived the company's auditors, and misled investors about the company's true status and revenues. According to the complaint, Subaye claimed to be operating a cloud computing business but investigations found no evidence of such a business. Subaye has offered to settle the case, while the action against Crane is unsettled.
> 
> The Commission's complaint, filed in the U.S. District Court for the Southern District of New York, alleges that Subaye began promoting itself during 2010 as a provider of cloud computing services to Chinese businesses. According to the complaint, Subaye claimed to have over 1,400 sales and marketing employees in 2010, with reported revenues of $39 million that fiscal year and projected revenues of more than $71 million for 2011. However, by May 2011, according to the complaint, and Subaye was revealed to be a company with no verifiable revenues, few, if any, real customers, and no infrastructure to support its claimed cloud computing business. The complaint alleges that the business that Subaye had presented to investors and described in filings with the Commission was imaginary and non-existent.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: The company reported revenue from a cloud computing business for which no evidence of operations was found, i.e. fictitious revenue was booked.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: NARRATIVE_DISTORTION | task_fit suggestion: boundary | Drafter noted alternatives: NARRATIVE_DISTORTION

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `proposed_category_without_cues`: no REVENUE_TIMING definition cue occurs in the input

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_supermic_aaer4161_t3'></a>Item 33 of 34 — Super Micro Computer, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_supermic_aaer4161_t3`
- **Case / Issuer:** Super Micro Computer, Inc. (CIK `0001375365`)
- **SEC Release:** AAER-4161 (2020-08-25) — https://www.sec.gov/files/litigation/admin/2020/33-10822.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. Super Micro Computer, Inc., a producer of computer servers headquartered in California, engaged in improper accounting—prematurely recognizing revenue and understating expenses from at least fiscal year (“FY”) 2015 through FY 2017.2 As a result, Super Micro filed with the Commission materially misstated financial statements in its annual, quarterly and current reports during the period. 2. Super Micro’s executives pushed employees to maximize end-of-quarter revenue and minimize expenses, without devising and maintaining sufficient internal accounting controls to record revenue and expenses in conformity with U.S. Generally Accepted Accounting Principles (“GAAP”). Super Micro improperly accelerated revenue recognition and reporting by: (1) recognizing revenue before delivering the goods to customers; (2) sending goods to customers prior to the customer-specified delivery date; (3) improperly changing the shipment terms to a large Super Micro customer in order to recognize revenue upon shipment rather than when the goods were delivered to the customer; (4) recognizing revenue with respect to transactions that included customer acceptance terms before the customers had accepted the goods; (5) sending incomplete or mis-assembled goods to customers at the end of quarters; (6) recognizing revenue on sales to a large distributor upon shipment, when the revenue should have been recognized when Super Micro received payment from the distributor; (7) holding the bill of lading for certain [...] 3. Super Micro also improperly under-reported certain expenses by misusing its cooperative marketing program to pay a variety of unrelated expenses, such as warehousing costs for goods at quarter end, shipping costs, and product repair costs. Super Micro employees also submitted claims for funds to which Super Micro was not entitled in connection with a vendor’s cooperative marketing program. In addition, Super Micro over-valued inventory and under-stated expenses by failing to reduce inventory and record an associated expense in instances where Super Micro no longer held the inventory for sale. 4. Accordingly, Super Micro violated certain antifraud, reporting, books and records, and internal accounting controls provisions of the federal securities laws.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_supermic_aaer4161_t3_0`
- Document: AAER order / release — dated 2020-08-25
- SEC URL: https://www.sec.gov/files/litigation/admin/2020/33-10822.pdf
- Where: page 2 of 13
- Find via Ctrl+F: search the source for: “1. Super Micro Computer, Inc., a producer of computer…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. Super Micro Computer, Inc., a producer of computer servers headquartered in
> California, engaged in improper accounting—prematurely recognizing revenue and understating
> expenses from at least fiscal year (“FY”) 2015 through FY 2017.2  As a result, Super Micro filed
> with the Commission materially misstated financial statements in its annual, quarterly and current
> reports during the period.
> 
> 2. Super Micro’s executives pushed employees to maximize end-of-quarter revenue
> and minimize expenses, without devising and maintaining sufficient internal accounting controls to
> record revenue and expenses in conformity with U.S. Generally Accepted Accounting Principles
> (“GAAP”).  Super Micro improperly accelerated revenue recognition and reporting by:  (1)
> recognizing revenue before delivering the goods to customers; (2) sending goods to customers
> prior to the customer-specified delivery date; (3) improperly changing the shipment terms to a
> large Super Micro customer in order to recognize revenue upon shipment rather than when the
> goods were delivered to the customer; (4) recognizing revenue with respect to transactions that
> included customer acceptance terms before the customers had accepted the goods; (5) sending
> incomplete or mis-assembled goods to customers at the end of quarters; (6) recognizing revenue on
> sales to a large distributor upon shipment, when the revenue should have been recognized when
> Super Micro received payment from the distributor; (7) holding the bill of lading for certain

**[model-visible source]** `Evidence ID: ev_case_supermic_aaer4161_t3_1`
- Document: AAER order / release — dated 2020-08-25
- SEC URL: https://www.sec.gov/files/litigation/admin/2020/33-10822.pdf
- Where: page 3 of 13; order paragraph ≈2 (approximate; check the page)
- Find via Ctrl+F: search the source for: “3. Super Micro also improperly under-reported certain expenses by…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 3. Super Micro also improperly under-reported certain expenses by misusing its
> cooperative marketing program to pay a variety of unrelated expenses, such as warehousing costs
> for goods at quarter end, shipping costs, and product repair costs.  Super Micro employees also
> submitted claims for funds to which Super Micro was not entitled in connection with a vendor’s
> cooperative marketing program.  In addition, Super Micro over-valued inventory and under-stated
> expenses by failing to reduce inventory and record an associated expense in instances where Super
> Micro no longer held the inventory for sale.
> 
> 4. Accordingly, Super Micro violated certain antifraud, reporting, books and records,
> and internal accounting controls provisions of the federal securities laws.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Revenue was recognized before goods were delivered and expenses were understated to maximize end-of-quarter results.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: EXPENSE_DEFERRAL | task_fit suggestion: core | Drafter noted alternatives: EXPENSE_DEFERRAL

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['premature', 'recognize revenue', 'recognizing revenue', 'revenue recogni']; EXPENSE_DEFERRAL: ['understating expenses']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_truenort_aaer3478_t3'></a>Item 34 of 34 — True North Finance Corp.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_truenort_aaer3478_t3`
- **Case / Issuer:** True North Finance Corp. (CIK `n/a`)
- **SEC Release:** AAER-3478 (2013-09-11) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22796
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
The Securities and Exchange Commission announced that on September 11, 2013, a Minnesota federal court entered final judgments by consent against Owen Mark Williams (Williams) and True North Finance Corporation, f/k/a CS Financing Corporation (True North), in a civil injunctive action filed by the Commission on September 21, 2010. Among other things, the judgment against Williams requires him to pay a $40,000 civil penalty. The Commission's complaint alleged that True North and its Chief Financial Officer, Williams, overstated revenue in True North's filings with the Commission in 2008 and 2009. Williams caused True North to improperly recognize revenue on interest from borrowers where the borrowers were not paying True North and where the borrowers' impaired financial condition meant that collectability was not reasonably assured. The Complaint alleged that this recognition of revenue departed from generally accepted accounting principles and also departed from True North's revenue recognition policy, which stated that the company would not recognize revenue when the payment of interest was 90 days past due. The final judgments against Williams and True North also imposed permanent injunctions prohibiting these Defendants from violating of Section 17(a)(2) of the Securities Act of 1933 (Securities Act), Sections 13(b)(2)(A), 13(b)(5), and 15(d) of the Securities Exchange Act of 1934 (Exchange Act), and Rules 13b2-1, 13b2-2, 13b-20, and 15d-14 thereunder. For further information, please see Litigation Release Number 21657 (Sept. 21, 2010). End text Complaint <p><img src="/images/arrowright_dkblue.gif" width=10 height=9 alt="" border="0"> <a href="/litigation/complaints/xxxx/compxxxxx.pdf">SEC Complaint</a></p> Return to top SEC homepage About the SEC Budget & Performance Careers Commission Votes Contact Contracts Transparency Accessibility & Disability Super Intelligence FOIA Inspector General No FEAR Act Data Ombuds SEC Excess Personal Property Guidance Websites Investor.gov Related Sites USA.gov Site Information Plain Writing Privacy & Security Site Map Stay connected. Sign up for email updates. Your email address Sign Up X Facebook Instagram RSS YouTube
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_truenort_aaer3478_t3_0`
- Document: AAER order / release — dated 2013-09-11
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22796
- Where: page n/a
- Find via Ctrl+F: search the source for: “The Securities and Exchange Commission announced that on September…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> The Securities and Exchange Commission announced that on September 11, 2013, a Minnesota federal court entered final judgments by consent against Owen Mark Williams (Williams) and True North Finance Corporation, f/k/a CS Financing Corporation (True North), in a civil injunctive action filed by the Commission on September 21, 2010. Among other things, the judgment against Williams requires him to pay a $40,000 civil penalty.
> 
> The Commission's complaint alleged that True North and its Chief Financial Officer, Williams, overstated revenue in True North's filings with the Commission in 2008 and 2009. Williams caused True North to improperly recognize revenue on interest from borrowers where the borrowers were not paying True North and where the borrowers' impaired financial condition meant that collectability was not reasonably assured. The Complaint alleged that this recognition of revenue departed from generally accepted accounting principles and also departed from True North's revenue recognition policy, which stated that the company would not recognize revenue when the payment of interest was 90 days past due.
> 
> The final judgments against Williams and True North also imposed permanent injunctions prohibiting these Defendants from violating of Section 17(a)(2) of the Securities Act of 1933 (Securities Act), Sections 13(b)(2)(A), 13(b)(5), and 15(d) of the Securities Exchange Act of 1934 (Exchange Act), and Rules 13b2-1, 13b2-2, 13b-20, and 15d-14 thereunder.
> 
> For further information, please see Litigation Release Number 21657 (Sept. 21, 2010).
> 
> End text
> Complaint
> <p><img src="/images/arrowright_dkblue.gif" width=10 height=9 alt="" border="0">
> <a href="/litigation/complaints/xxxx/compxxxxx.pdf">SEC Complaint</a></p>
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

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Interest revenue was recognized on loans whose borrowers were not paying and whose collectability was not reasonably assured.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['recognize revenue', 'revenue recogni']; ACCOUNTING_ESTIMATE: ['judgment']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

