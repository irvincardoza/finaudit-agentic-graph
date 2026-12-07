# Batch 2A (Test Pool Task 3, Part 1) — Adjudication Packet (34 items)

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

1. [ex_case_apexglob_aaer4199_t3](#ex_case_apexglob_aaer4199_t3) — **Apex Global Brands Inc.** (Task 3 (fraud pattern))
2. [ex_case_adtinc_aaer4009_t3](#ex_case_adtinc_aaer4009_t3) — **ADT Inc.** (Task 3 (fraud pattern))
3. [ex_case_anchorba_aaer3475_t3](#ex_case_anchorba_aaer3475_t3) — **Anchor Bancorp Wisconsin, Inc.** (Task 3 (fraud pattern))
4. [ex_case_amyris_aaer4264_t3](#ex_case_amyris_aaer4264_t3) — **AMYRIS, INC.** (Task 3 (fraud pattern))
5. [ex_case_mercanti_aaer3493_t3](#ex_case_mercanti_aaer3493_t3) — **Mercantile Bancorp, Inc.** (Task 3 (fraud pattern))
6. [ex_case_chinaint_aaer3484_t3](#ex_case_chinaint_aaer3484_t3) — **China Intelligent Lighting** (Task 3 (fraud pattern))
7. [ex_case_capitalo_aaer3456_t3](#ex_case_capitalo_aaer3456_t3) — **CAPITAL ONE FINANCIAL CORP** (Task 3 (fraud pattern))
8. [ex_case_canadian_aaer3613_t3](#ex_case_canadian_aaer3613_t3) — **Canadian Solar Inc.** (Task 3 (fraud pattern))
9. [ex_case_overseas_aaer3855_t3](#ex_case_overseas_aaer3855_t3) — **Overseas Shipholding Group, Inc.** (Task 3 (fraud pattern))
10. [ex_case_chinamed_aaer3479_t3](#ex_case_chinamed_aaer3479_t3) — **China MediaExpress Holdings, Inc.** (Task 3 (fraud pattern))
11. [ex_case_computer_aaer3662_t3](#ex_case_computer_aaer3662_t3) — **Computer Sciences Corporation** (Task 3 (fraud pattern))
12. [ex_case_cantalou_aaer4417_t3](#ex_case_cantalou_aaer4417_t3) — **Cantaloupe, Inc. (f/k/a USA Technologies, Inc.)** (Task 3 (fraud pattern))
13. [ex_case_chinanat_aaer3463_t3](#ex_case_chinanat_aaer3463_t3) — **China Natural Gas, Inc.** (Task 3 (fraud pattern))
14. [ex_case_ener1_aaer3766_t3](#ex_case_ener1_aaer3766_t3) — **Ener1, Inc.** (Task 3 (fraud pattern))
15. [ex_case_comscore_aaer4091_t3](#ex_case_comscore_aaer4091_t3) — **COMSCORE, INC.** (Task 3 (fraud pattern))
16. [ex_case_codiagno_aaer4428_t3](#ex_case_codiagno_aaer4428_t3) — **Co-Diagnostics, Inc.** (Task 3 (fraud pattern))
17. [ex_case_futurefi_aaer4425_t3](#ex_case_futurefi_aaer4425_t3) — **Future FinTech Group Inc.** (Task 3 (fraud pattern))
18. [ex_case_cpiaeros_aaer4510_t3](#ex_case_cpiaeros_aaer4510_t3) — **CPI AEROSTRUCTURES INC** (Task 3 (fraud pattern))
19. [ex_case_firstban_aaer3660_t3](#ex_case_firstban_aaer3660_t3) — **First Bancorp, Anna Hollers** (Task 3 (fraud pattern))
20. [ex_case_hamptonr_aaer3600_t3](#ex_case_hamptonr_aaer3600_t3) — **Hampton Roads Bankshares, Inc.** (Task 3 (fraud pattern))
21. [ex_case_cronosgr_aaer4357_t3](#ex_case_cronosgr_aaer4357_t3) — **Cronos Group Inc.** (Task 3 (fraud pattern))
22. [ex_case_fuqiinte_aaer3483_t3](#ex_case_fuqiinte_aaer3483_t3) — **Fuqi International, Inc.** (Task 3 (fraud pattern))
23. [ex_case_homeloan_aaer3713_t3](#ex_case_homeloan_aaer3713_t3) — **Home Loan Servicing Solutions, Ltd.** (Task 3 (fraud pattern))
24. [ex_case_desarrol_aaer3862_t3](#ex_case_desarrol_aaer3862_t3) — **Desarrolladora Homex S.A.B. de C.V** (Task 3 (fraud pattern))
25. [ex_case_gtadvanc_aaer4045_t3](#ex_case_gtadvanc_aaer4045_t3) — **GT Advanced Technologies Inc.** (Task 3 (fraud pattern))
26. [ex_case_homestre_aaer3852_t3](#ex_case_homestre_aaer3852_t3) — **HomeStreet, Inc.** (Task 3 (fraud pattern))
27. [ex_case_dmkpharm_aaer4555_t3](#ex_case_dmkpharm_aaer4555_t3) — **DMK Pharmaceuticals Corporation (f/k/a Adamis Pharmaceuticals Corporation)** (Task 3 (fraud pattern))
28. [ex_case_hffoodsg_aaer4506_t3](#ex_case_hffoodsg_aaer4506_t3) — **HF Foods Group Inc.** (Task 3 (fraud pattern))
29. [ex_case_intlfcst_aaer3764_t3](#ex_case_intlfcst_aaer3764_t3) — **INTL FCStone Inc.** (Task 3 (fraud pattern))
30. [ex_case_evoquawa_aaer4390_t3](#ex_case_evoquawa_aaer4390_t3) — **Evoqua Water Technologies Corp.** (Task 3 (fraud pattern))
31. [ex_case_imagingd_aaer3486_t3](#ex_case_imagingd_aaer3486_t3) — **Imaging Diagnostic Systems, Inc., Linda Grable** (Task 3 (fraud pattern))
32. [ex_case_kcapfina_aaer3995_t3](#ex_case_kcapfina_aaer3995_t3) — **KCAP Financial, Inc.** (Task 3 (fraud pattern))
33. [ex_case_greatlak_aaer3593_t3](#ex_case_greatlak_aaer3593_t3) — **Great Lakes Dredge & Dock Corporation** (Task 3 (fraud pattern))
34. [ex_case_imperial_aaer3485_t3](#ex_case_imperial_aaer3485_t3) — **Imperial Petroleum, Inc.** (Task 3 (fraud pattern))

---
## <a id='ex_case_apexglob_aaer4199_t3'></a>Item 1 of 34 — Apex Global Brands Inc.: Task 3 (fraud pattern)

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
- Drafter note: order summary section (T3-R5)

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

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `EXPENSE_DEFERRAL`
- **Proposed Explanation:** DRAFT: Trademark impairments that existed by early 2017 were not recognized until 2018.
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
## <a id='ex_case_adtinc_aaer4009_t3'></a>Item 2 of 34 — ADT Inc.: Task 3 (fraud pattern)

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
- Drafter note: order summary section (T3-R5)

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

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: Earnings releases gave non-GAAP measures more prominence than the comparable GAAP measures.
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
## <a id='ex_case_anchorba_aaer3475_t3'></a>Item 3 of 34 — Anchor Bancorp Wisconsin, Inc.: Task 3 (fraud pattern)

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
- Drafter note: release text (no summary heading)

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

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: An estimate was manipulated to offset an auditor-required adjustment and post-quarter appraisal information was not reflected, so loss estimates were misstated to protect already-released earnings.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: EARNINGS_SMOOTHING | task_fit suggestion: core | Drafter noted alternatives: EARNINGS_SMOOTHING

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
## <a id='ex_case_amyris_aaer4264_t3'></a>Item 4 of 34 — AMYRIS, INC.: Task 3 (fraud pattern)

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
- Drafter note: order summary section (T3-R5)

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

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Royalty revenues were improperly recognized in two quarters because key information about royalty payments did not reach the accounting staff.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: ACCOUNTING_ESTIMATE | task_fit suggestion: core | Drafter noted alternatives: ACCOUNTING_ESTIMATE

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['revenue recogni']; ACCOUNTING_ESTIMATE: ['estimat']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_mercanti_aaer3493_t3'></a>Item 5 of 34 — Mercantile Bancorp, Inc.: Task 3 (fraud pattern)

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
- Drafter note: release text (no summary heading)

> On September 24, 2013, the Securities and Exchange Commission charged two former bank executives at Illinois-based Mercantile Bancorp with failing to recognize in financial statements a probable loss on one of the bank's largest troubled loans. Former CEO Ted Awerkamp of Amarillo, Texas, and former CFO Michael McGrath of Quincy, Ill., agreed to settle the SEC's charges by paying penalties of $100,000 each and being barred from acting as an officer or director of a publicly traded company.
> 
> The SEC alleges that prior to the end of the third quarter in 2010, Awerkamp knew that the borrower in a shared national credit loan for a large residential real estate development to be built in Colorado Springs was unwilling or unable to contribute the necessary funds to complete the project, which served as collateral for the loan. He also knew that the collateral had declined significantly in value. After the third quarter but still weeks before the bank's quarterly report was filed, Awerkamp and McGrath also learned that the borrower missed a loan payment and declared bankruptcy. Based on these and other events, U.S. accounting rules required Mercantile to recognize a $5.28 million loan loss in its third quarter financial statements, yet the bank failed to do so.
> 
> According to the SEC's complaint, the failure to report the loan loss caused Mercantile to falsely state that its main subsidiary bank had met certain capital ratio thresholds required by the Federal Deposit Insurance Corporation (FDIC). Mercantile also understated its net loss for the quarter and the nine months ending September 30. The bank reported those figures as $7.5 million and $11 million when they were actually at least $12.78 million and $16.28 million. Mercantile also falsely stated that its main subsidiary bank had a net income of $1.8 million for first nine months of 2010 when it actually had a net loss of at least $3.48 million during that period.
> 
> The SEC's complaint charges Mercantile with violations of Section 17(a)(3) of the Securities Act of 1933 and Sections 10(b), 13(a), 13(b)(2)(A) and 13(b)(2)(B) of the Securities Exchange Act of 1934 and Rules 10b-5, 12b-20, 13a-11 and 13a-13. Awerkamp is charged with violations of Section 17(a)(3) of the Securities Act and Sections 10(b) and 13(b)(5) of the Exchange Act and Rules 10b-5, 13a-14, 13b2-1 and 13b2-2. He also is charged with aiding and abetting violations of Sections 13(a) and 13(b)(2)(A) of the Exchange Act and Rules 12b-20, 13a-11 and 13a-13. McGrath is charged with violations of Section 17(a)(3) of the Securities Act and Sections 10(b) and 13(b)(5) of the Exchange Act and Rules 10b-5, 13a-14, 13b2-1 and 13b2-2. He also is charged with aiding and abetting violations of Sections 13(a), 13(b)(2)(A) and 13(b)(2)(B) of the Exchange Act and Rules 12b-20 and 13a-13.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `EXPENSE_DEFERRAL`
- **Proposed Explanation:** DRAFT: A probable loss on a large troubled loan was known before the filing but was not recognized in that period's financial statements.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: ACCOUNTING_ESTIMATE | task_fit suggestion: core | Drafter noted alternatives: ACCOUNTING_ESTIMATE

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
## <a id='ex_case_chinaint_aaer3484_t3'></a>Item 6 of 34 — China Intelligent Lighting: Task 3 (fraud pattern)

- **Example ID:** `ex_case_chinaint_aaer3484_t3`
- **Case / Issuer:** China Intelligent Lighting (CIK `n/a`)
- **SEC Release:** AAER-3484 (2013-07-22) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22755
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
The Securities and Exchange Commission today announced that the Commission filed fraud and other related charges against China Intelligent Lighting and Electronics, Inc. (CIL); NIVS IntelliMedia Technology Group, Inc. (NIV); and their respective CEOs, Xuemei Li and, her brother, Tianfu Li. CIL reports that it is a lighting company, and NIV reports that it is a consumer electronic company. Both are located in China. The Commission alleges that CIL, NIV, and their CEOs engaged in fraudulent schemes to raise and divert offering proceeds, and then attempted to hide the diversions by lying to auditors and making false and materially misleading filings with the Commission. CIL and NIV are U.S. issuers that raised approximately $7.7 million and $21.5 million, respectively, in public registered offerings in the U.S. capital markets in 2010. Thereafter, Xuemei Li, and Tianfu Li diverted those offering proceeds from CIL and NIV contrary to the stated uses of proceeds set forth in the offering documents. Specifically, on June 24, 2010, $7.7 million in offering proceeds was deposited into CIL's Hong Kong bank account. The next day, Xuemei Li transferred approximately $6.8 million, or almost 90%, to a company that has no disclosed relation to CIL, but continued to tell CIL's auditor that the funds remained in the account. Similarly, on April 26, 2010, $21.5 million in offering proceeds was deposited in NIV's Hong Kong bank account. Even though almost all of the money was transferred out of the Hong Kong bank account by May 5, 2010, NIV and Tianfu Li told the company's auditor that the funds continued to be held in the account. In addition to lying to auditors to mask the diversions, CIL, NIV, and their respective CEOs also falsified bank and accounting records to reflect inflated cash balances, and filed false and misleading quarterly reports on Forms 10-Q with the SEC that contained inflated cash balances. In addition, the defendants filed registration statements signed by the Lis that misled investors about how the offering proceeds would be used. In its complaint, the Commission alleges that the Defendants violated the antifraud provisions of the securities laws, Section 17(a) of the Securities Act of 1933 and Section 10(b) of the Exchange Act of 1934 (Exchange Act) and Rule 10b-5. The Commission further alleges that Xuemei Li and Tianfu Li lied to the auditors and aided and abetted the companies' violations of the reporting, recordkeeping, and internal controls provisions of the securities laws, including Sections 13(a), 13(b)(2)(A), 13(b)(2) (B), and 13(b)(5) of the Exchange Act and Exchange Act Rules 12b-20, 13a-1, 13a-13, 13a-14, 13b2-1, and 13b2-2. The Commission seeks permanent injunctive relief to prevent future violations of the federal securities laws, disgorgement of ill-gotten gains with prejudgment interest, civil penalties, officer and director bars, and any other appropriate relief.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_chinaint_aaer3484_t3_0`
- Document: AAER order / release — dated 2013-07-22
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22755
- Where: page n/a
- Find via Ctrl+F: search the source for: “The Securities and Exchange Commission today announced that the…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> The Securities and Exchange Commission today announced that the Commission filed fraud and other related charges against China Intelligent Lighting and Electronics, Inc. (CIL); NIVS IntelliMedia Technology Group, Inc. (NIV); and their respective CEOs, Xuemei Li and, her brother, Tianfu Li. CIL reports that it is a lighting company, and NIV reports that it is a consumer electronic company. Both are located in China.
> 
> The Commission alleges that CIL, NIV, and their CEOs engaged in fraudulent schemes to raise and divert offering proceeds, and then attempted to hide the diversions by lying to auditors and making false and materially misleading filings with the Commission. CIL and NIV are U.S. issuers that raised approximately $7.7 million and $21.5 million, respectively, in public registered offerings in the U.S. capital markets in 2010. Thereafter, Xuemei Li, and Tianfu Li diverted those offering proceeds from CIL and NIV contrary to the stated uses of proceeds set forth in the offering documents. Specifically, on June 24, 2010, $7.7 million in offering proceeds was deposited into CIL's Hong Kong bank account. The next day, Xuemei Li transferred approximately $6.8 million, or almost 90%, to a company that has no disclosed relation to CIL, but continued to tell CIL's auditor that the funds remained in the account. Similarly, on April 26, 2010, $21.5 million in offering proceeds was deposited in NIV's Hong Kong bank account. Even though almost all of the money was transferred out of the Hong Kong bank account by May 5, 2010, NIV and Tianfu Li told the company's auditor that the funds continued to be held in the account.
> 
> In addition to lying to auditors to mask the diversions, CIL, NIV, and their respective CEOs also falsified bank and accounting records to reflect inflated cash balances, and filed false and misleading quarterly reports on Forms 10-Q with the SEC that contained inflated cash balances. In addition, the defendants filed registration statements signed by the Lis that misled investors about how the offering proceeds would be used.
> 
> In its complaint, the Commission alleges that the Defendants violated the antifraud provisions of the securities laws, Section 17(a) of the Securities Act of 1933 and Section 10(b) of the Exchange Act of 1934 (Exchange Act) and Rule 10b-5. The Commission further alleges that Xuemei Li and Tianfu Li lied to the auditors and aided and abetted the companies' violations of the reporting, recordkeeping, and internal controls provisions of the securities laws, including Sections 13(a), 13(b)(2)(A), 13(b)(2) (B), and 13(b)(5) of the Exchange Act and Exchange Act Rules 12b-20, 13a-1, 13a-13, 13a-14, 13b2-1, and 13b2-2. The Commission seeks permanent injunctive relief to prevent future violations of the federal securities laws, disgorgement of ill-gotten gains with prejudgment interest, civil penalties, officer and director bars, and any other appropriate relief.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: Offering proceeds were diverted and the diversion was hidden from auditors through false and misleading filings.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: boundary

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['judgment']; NARRATIVE_DISTORTION: ['materially misleading']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_capitalo_aaer3456_t3'></a>Item 7 of 34 — CAPITAL ONE FINANCIAL CORP: Task 3 (fraud pattern)

- **Example ID:** `ex_case_capitalo_aaer3456_t3`
- **Case / Issuer:** CAPITAL ONE FINANCIAL CORP (CIK `0000927628`)
- **SEC Release:** AAER-3456 (2013-04-24) — https://www.sec.gov/files/litigation/admin/2013/34-69442.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. Capital One Financial Corporation (“Capital One”), a provider of consumer and commercial lending and diversified banking services, materially understated its provision for loan and lease losses (the “provision for loan losses” or “loan loss expense”) for the second and third quarters of 2007. The understatement was of the provision for loan losses for Capital One’s auto finance business, known as Capital One Auto Finance (“COAF”). As a result of the understatement, Capital One materially understated its provision for loan losses by as much as $72 million for its second quarterly filing and as much as $51 million in its third quarterly filing. Capital One also failed to maintain effective internal controls to ensure the appropriate and accurate recording and reporting of its loan loss expenses. Accordingly, Capital One violated the reporting, books and records and internal controls provisions of the Exchange Act, and Capital One’s Chief Risk Officer at the time, Peter A. Schnall (“Schnall”), and COAF’s Divisional Credit Officer at the time, David A. LaGassa (“LaGassa”) were each a cause of Capital One’s violations. 2. Starting no later than October 2006 and continuing through the third quarter of 2007, COAF, as well as nearly every other Capital One consumer lending business, experienced significantly higher charge-offs and delinquencies for its loans than it had forecasted. COAF, whose profitability was primarily derived from extending credit to subprime consumers, experienced these higher loss variances across all types of loans. By the second quarter of 2007, credit markets began to deteriorate, and COAF assessed from its internal loss forecasting tool that its escalating loss variances were attributable to an increase in a forecasting factor it called the “exogenous.” This factor measured the impact on credit losses from conditions external to the business, including macroeconomic conditions. A change in the exogenous factor generally had a significant impact on COAF’s loan loss expense, and it was closely monitored by the company through its loss forecasting tool. 3. Instead of incorporating the full exogenous levels generated by its loss forecasting tool into COAF’s loss forecast, Capital One failed to include any of COAF’s exogenous-driven losses for the second quarter provision for loan losses and only included one-third of such incurred losses in its third quarter provision for loan losses. The exogenous losses were an integral component of Capital One’s methodology for calculating its provision for loan losses. The decisions made concerning the treatment of elevated exogenous levels gave insufficient weight to the evidence available at the time. As a result, Capital One’s second and third quarter loan loss expense for COAF did not appropriately estimate probable incurred losses in accordance with accounting requirements. Accordingly, Capital One violated the periodic reporting provisions of the Exchange Act. 4. As a result of Capital One’s understatement, Capital One’s consolidated provision for loan and lease losses was understated by approximately 18% in the second quarter and 9% in the third quarter of 2007. COAF’s loan loss expense was understated by approximately 40% and 21%, respectively, for the second and third quarters of 2007. 3 5. Because Capital One failed to include certain incurred losses as of its balance sheet date and adequately document the rationale for its accounting treatment for such losses, it violated the books and records and internal control provisions of the federal securities laws. These failures also violated Capital One’s own policies and procedures, which, among other things, required Capital One’s accounting group to ensure that COAF’s loan loss expense was properly supported and documented and required Capital One’s credit risk management function to fully disclose the significant assumptions underlying its loan loss allowance determination to the management comm
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_capitalo_aaer3456_t3_0`
- Document: AAER order / release — dated 2013-04-24
- SEC URL: https://www.sec.gov/files/litigation/admin/2013/34-69442.pdf
- Where: page 2 of 19
- Find via Ctrl+F: search the source for: “1. Capital One Financial Corporation (“Capital One”), a provider…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. Capital One Financial Corporation (“Capital One”), a provider of consumer and
> commercial lending and diversified banking services, materially understated its provision for
> loan and lease losses (the “provision for loan losses” or “loan loss expense”) for the second and
> third quarters of 2007.  The understatement was of the provision for loan losses for Capital One’s
> auto finance business, known as Capital One Auto Finance (“COAF”).  As a result of the
> understatement, Capital One materially understated its provision for loan losses by as much as
> $72 million for its second quarterly filing and as much as $51 million in its third quarterly filing.
> Capital One also failed to maintain effective internal controls to ensure the appropriate and
> accurate recording and reporting of its loan loss expenses.  Accordingly, Capital One violated the
> reporting, books and records and internal controls provisions of the Exchange Act, and Capital
> One’s Chief Risk Officer at the time, Peter A. Schnall (“Schnall”), and COAF’s Divisional
> Credit Officer at the time, David A. LaGassa (“LaGassa”) were each a cause of Capital One’s
> violations.
> 
> 2. Starting no later than October 2006 and continuing through the third quarter of 2007,
> COAF, as well as nearly every other Capital One consumer lending business, experienced
> significantly higher charge-offs and delinquencies for its loans than it had forecasted.  COAF,
> whose profitability was primarily derived from extending credit to subprime consumers,
> experienced these higher loss variances across all types of loans.  By the second quarter of 2007,
> credit markets began to deteriorate, and COAF assessed from its internal loss forecasting tool
> that its escalating loss variances were attributable to an increase in a forecasting factor it called
> the “exogenous.”  This factor measured the impact on credit losses from conditions external to
> the business, including macroeconomic conditions.  A change in the exogenous factor generally
> had a significant impact on COAF’s loan loss expense, and it was closely monitored by the
> company through its loss forecasting tool.
> 
> 3. Instead of incorporating the full exogenous levels generated by its loss forecasting tool
> into COAF’s loss forecast, Capital One failed to include any of COAF’s exogenous-driven losses
> for the second quarter provision for loan losses and only included one-third of such incurred
> losses in its third quarter provision for loan losses.  The exogenous losses were an integral
> component of Capital One’s methodology for calculating its provision for loan losses.  The
> decisions made concerning the treatment of elevated exogenous levels gave insufficient weight
> to the evidence available at the time.  As a result, Capital One’s second and third quarter loan
> loss expense for COAF did not appropriately estimate probable incurred losses in accordance
> with accounting requirements.  Accordingly, Capital One violated the periodic reporting
> provisions of the Exchange Act.
> 
> 4. As a result of Capital One’s understatement, Capital One’s consolidated provision for
> loan and lease losses was understated by approximately 18% in the second quarter and 9% in the
> third quarter of 2007.  COAF’s loan loss expense was understated by approximately 40% and
> 21%, respectively, for the second and third quarters of 2007.
>  
> 3
> 
> 5. Because Capital One failed to include certain incurred losses as of its balance sheet date
> and adequately document the rationale for its accounting treatment for such losses, it violated the
> books and records and internal control provisions of the federal securities laws.  These failures
> also violated Capital One’s own policies and procedures, which, among other things, required
> Capital One’s accounting group to ensure that COAF’s loan loss expense was properly supported
> and documented and required Capital One’s credit risk management function to fully disclose the
> significant assumptions underlying its loan loss allowance determination to the management
> comm

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: The provision for loan losses in the auto finance business was understated in two quarters, so the loss estimate itself was unsupported.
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
## <a id='ex_case_canadian_aaer3613_t3'></a>Item 8 of 34 — Canadian Solar Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_canadian_aaer3613_t3`
- **Case / Issuer:** Canadian Solar Inc. (CIK `0001375877`)
- **SEC Release:** AAER-3613 (2014-12-15) — https://www.sec.gov/files/litigation/admin/2014/34-73839.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
SUMMARY This matter arises from Canadian Solar’s violations of the reporting, books and records, and internal controls provisions of the Exchange Act resulting from CSI’s recognition of revenue for certain transactions with United States (“U.S.”) customers during the second, third, and fourth quarters of 2009 even though certain criteria for revenue recognition had not been met . Yan Zhuang, CSI’s Vice President of Global Sales and Marketing during the relevant period , was a cause of CSI’s violations. In addition, by directing a customer to make certain revisions to purchase orders, Zhuang also violated Section 13(b)(5) of the Exchange Act.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_canadian_aaer3613_t3_0`
- Document: AAER order / release — dated 2014-12-15
- SEC URL: https://www.sec.gov/files/litigation/admin/2014/34-73839.pdf
- Where: page 2 of 10
- Find via Ctrl+F: search the source for: “SUMMARY This matter arises from Canadian Solar’s violations of…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> SUMMARY
> 
> This matter arises from Canadian Solar’s violations of the reporting, books and records, and
> internal controls provisions of the Exchange Act resulting from CSI’s recognition of revenue for
> certain transactions with United States  (“U.S.”) customers during the second, third, and fourth
> quarters of 2009  even though certain criteria for revenue recognition had not been met .  Yan
> Zhuang, CSI’s Vice President of Global Sales and Marketing during the relevant period , was a
> cause of CSI’s violations.  In addition, by directing a customer to make certain revisions to purchase
> orders, Zhuang also violated Section 13(b)(5) of the Exchange Act.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Revenue was recognized on certain sales before the revenue recognition criteria had been met.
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
## <a id='ex_case_overseas_aaer3855_t3'></a>Item 9 of 34 — Overseas Shipholding Group, Inc.: Task 3 (fraud pattern)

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
- Drafter note: order summary section (T3-R5)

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
- Drafter note: order summary section (T3-R5)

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

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `EXPENSE_DEFERRAL`
- **Proposed Explanation:** DRAFT: Federal income tax liabilities triggered by a foreign subsidiary's guarantee of parent debt were not recorded for years, understating tax expense.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: ACCOUNTING_ESTIMATE | task_fit suggestion: core | Drafter noted alternatives: ACCOUNTING_ESTIMATE

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: EXPENSE_DEFERRAL: ['defer', 'failed to record']; NARRATIVE_DISTORTION: ['failed to disclose']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_chinamed_aaer3479_t3'></a>Item 10 of 34 — China MediaExpress Holdings, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_chinamed_aaer3479_t3`
- **Case / Issuer:** China MediaExpress Holdings, Inc. (CIK `n/a`)
- **SEC Release:** AAER-3479 (2013-06-20) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22731
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
The Securities and Exchange Commission today charged a China-based company and the CEO with fraudulently misleading investors about its financial condition by touting cash balances that were millions of dollars higher than actual amounts. The case is the latest from the SEC's Cross-Border Working Group that focuses on companies with substantial foreign operations that are publicly traded in the U.S. The Working Group has enabled the SEC to file fraud cases against more than 65 foreign issuers or executives and deregister the securities of more than 50 companies. The SEC alleges that China MediaExpress, which purports to operate a television advertising network on inter-city and airport express buses in the People's Republic of China, began falsely reporting significant increases in its business operations, financial condition, and profits almost immediately upon becoming a publicly-traded company through a reverse merger. In addition to grossly overstating its cash balances, China MediaExpress also falsely stated in public filings and press releases that two multi-national corporations were its advertising clients when, in fact, they were not. The company's chairman and CEO Zheng Cheng signed the public filings and attested to their accuracy. After suspicions of fraud were raised by the company's external auditor and an internal investigation ensued, Zheng attempted to pay off a senior accountant assigned to the case. According to the SEC's complaint filed in Washington D.C., China MediaExpress became a publicly-traded company in October 2009 and began materially overstating its cash balances in press releases and SEC filings. For example, its 2009 annual report filed on March 31, 2010, reported $57 million in cash on hand when it actually had a cash balance of merely $141,000. Later that year on November 9, 2010, China MediaExpress issued a press release boasting a cash balance of $170 million at the end of the third quarter of its fiscal year. The actual cash balance was just $10 million. According to the SEC's complaint, after China Media materially misrepresented its financial condition, its stock price tripled to more than $20 per share. At the same time, China Media received $53 million from a hedge fund pursuant to a sale of the company's preferred and common stock to that fund. Zheng was financially incentivized to misrepresent China MediaExpress' financial condition, as he had agreements to receive stock if the company met certain net income targets. For instance, when China Media met net income targets for fiscal year 2009, Zheng personally received 600,000 shares of China MediaExpress stock that were worth approximately $6 million at the time.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_chinamed_aaer3479_t3_0`
- Document: AAER order / release — dated 2013-06-20
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22731
- Where: page n/a
- Find via Ctrl+F: search the source for: “The Securities and Exchange Commission today charged a China-based…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> The Securities and Exchange Commission today charged a China-based company and the CEO with fraudulently misleading investors about its financial condition by touting cash balances that were millions of dollars higher than actual amounts. The case is the latest from the SEC's Cross-Border Working Group that focuses on companies with substantial foreign operations that are publicly traded in the U.S. The Working Group has enabled the SEC to file fraud cases against more than 65 foreign issuers or executives and deregister the securities of more than 50 companies.
> 
> The SEC alleges that China MediaExpress, which purports to operate a television advertising network on inter-city and airport express buses in the People's Republic of China, began falsely reporting significant increases in its business operations, financial condition, and profits almost immediately upon becoming a publicly-traded company through a reverse merger. In addition to grossly overstating its cash balances, China MediaExpress also falsely stated in public filings and press releases that two multi-national corporations were its advertising clients when, in fact, they were not. The company's chairman and CEO Zheng Cheng signed the public filings and attested to their accuracy. After suspicions of fraud were raised by the company's external auditor and an internal investigation ensued, Zheng attempted to pay off a senior accountant assigned to the case.
> 
> According to the SEC's complaint filed in Washington D.C., China MediaExpress became a publicly-traded company in October 2009 and began materially overstating its cash balances in press releases and SEC filings. For example, its 2009 annual report filed on March 31, 2010, reported $57 million in cash on hand when it actually had a cash balance of merely $141,000. Later that year on November 9, 2010, China MediaExpress issued a press release boasting a cash balance of $170 million at the end of the third quarter of its fiscal year. The actual cash balance was just $10 million.
> 
> According to the SEC's complaint, after China Media materially misrepresented its financial condition, its stock price tripled to more than $20 per share. At the same time, China Media received $53 million from a hedge fund pursuant to a sale of the company's preferred and common stock to that fund. Zheng was financially incentivized to misrepresent China MediaExpress' financial condition, as he had agreements to receive stock if the company met certain net income targets. For instance, when China Media met net income targets for fiscal year 2009, Zheng personally received 600,000 shares of China MediaExpress stock that were worth approximately $6 million at the time.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: The company falsely reported growth in operations, profits and cash balances far above actual amounts.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: REVENUE_TIMING | task_fit suggestion: boundary | Drafter noted alternatives: REVENUE_TIMING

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
## <a id='ex_case_computer_aaer3662_t3'></a>Item 11 of 34 — Computer Sciences Corporation: Task 3 (fraud pattern)

- **Example ID:** `ex_case_computer_aaer3662_t3`
- **Case / Issuer:** Computer Sciences Corporation (CIK `n/a`)
- **SEC Release:** AAER-3662 (2015-06-05) — https://www.sec.gov/files/litigation/admin/2015/33-9804.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. From 2009 to 2011, CSC engaged in a wide-ranging accounting and disclosure fraud that materially overstated its earnings and concealed from investors significant problems with its largest contract. Former CEO Michael Laphen approved CSC’s use of improper accounting models for the company’s multi-billion dollar contract with the United Kingdom’s National Health Service (“NHS”). Laphen and former CFO Michael Mancuso also failed to make required disclosures and made misleading statements to investors about the NHS contract. And in one quarter, CSC’s former Finance Director for the NHS account prepared a fraudulent accounting model in which he included made-up assumptions to avoid a negative hit to CSC’s earnings. As this was occurring in the United States and the United Kingdom, senior CSC finance personnel in Australia fraudulently overstated the company’s earnings using “cookie jar” reserves and by failing to record expenses as required. Separately, CSC finance personnel in Denmark engaged in a variety of fraudulent accounting manipulations that also overstated the company’s earnings. Throughout this period, CSC’s most senior executives and various finance personnel repeatedly failed to comply with straightforward accounting standards and disclosure rules. 2. CSC’s2 contract with the NHS was a significant source of concern for the company. It was the company’s largest, and most high profile contract, and CSC experienced substantial difficulties performing as required, even after the contract was amended in 2009 to give CSC additional time to meet deadlines it had missed. CSC’s failure to meet its deadlines would have significantly reduced the profit the company could make from the project. Under the [...] 3. In September 2009, CSC finance personnel responsible for the NHS contract prepared an initial accounting model that reflected the NHS contract was no longer profitable. This was a significant change from prior models, which had forecast a 16% profit margin. In response, Robert Sutcliffe, the Finance Director on the NHS account, led a fraudulent “gap closing” exercise in which his team simply contrived assumptions about additional revenue CSC would earn on the contract. These assumptions had no basis in reality. The accounting model they prepared artificially restored the forecasted profit margin to its previous level, thereby avoiding the material reduction in operating income that GAAP required CSC to record. 4. With delays continuing, the NHS account team warned Laphen and Mancuso that CSC would need a “major contract reset” and would need to “re-cast” its accounting models in the future. In late 2009, Laphen and Mancuso were aware that CSC began using proposed contract amendments that CSC was negotiating with the NHS, and that Laphen and Mancuso hoped the UK government would agree to implement, as the basis for CSC’s accounting models rather than the enforceable contract with the NHS. They did so even though the assumptions in the company’s accounting models bore scant relation to the actual contract. Most significantly, notwithstanding CSC’s delays and the UK government’s criticism of CSC’s performance, these accounting models assumed the UK government would agree to pay substantially higher prices than required by the contract for less work so that CSC could maintain its expected profit margin. 5. As CSC’s delays continued and its profi
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_computer_aaer3662_t3_0`
- Document: AAER order / release — dated 2015-06-05
- SEC URL: https://www.sec.gov/files/litigation/admin/2015/33-9804.pdf
- Where: page 2 of 36
- Find via Ctrl+F: search the source for: “1. From 2009 to 2011, CSC engaged in a…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. From 2009 to 2011, CSC engaged in a wide-ranging accounting and disclosure
> fraud that materially overstated its earnings and concealed from investors significant problems
> with its largest contract.  Former CEO Michael Laphen approved CSC’s use of improper
> accounting models for the company’s multi-billion dollar contract with the United Kingdom’s
> National Health Service (“NHS”).  Laphen and former CFO Michael Mancuso also failed to
> make required disclosures and made misleading statements to investors about the NHS contract.
> And in one quarter, CSC’s former Finance Director for the NHS account prepared a fraudulent
> accounting model in which he included made-up assumptions to avoid a negative hit to CSC’s
> earnings.  As this was occurring in the United States and the United Kingdom, senior CSC
> finance personnel in Australia fraudulently overstated the company’s earnings using “cookie jar”
> reserves and by failing to record expenses as required.  Separately, CSC finance personnel in
> Denmark engaged in a variety of fraudulent accounting manipulations that also overstated the
> company’s earnings.  Throughout this period, CSC’s most senior executives and various finance
> personnel repeatedly failed to comply with straightforward accounting standards and disclosure
> rules.
> 2. CSC’s2 contract with the NHS was a significant source of concern for the
> company.  It was the company’s largest, and most high profile contract, and CSC experienced
> substantial difficulties performing as required, even after the contract was amended in 2009 to
> give CSC additional time to meet deadlines it had missed.  CSC’s failure to meet its deadlines
> would have significantly reduced the profit the company could make from the project.  Under the

**[model-visible source]** `Evidence ID: ev_case_computer_aaer3662_t3_1`
- Document: AAER order / release — dated 2015-06-05
- SEC URL: https://www.sec.gov/files/litigation/admin/2015/33-9804.pdf
- Where: page 3 of 36; order paragraph ≈2 (approximate; check the page)
- Find via Ctrl+F: search the source for: “3. In September 2009, CSC finance personnel responsible for…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 3. In September 2009, CSC finance personnel responsible for the NHS contract
> prepared an initial accounting model that reflected the NHS contract was no longer profitable.
> This was a significant change from prior models, which had forecast a 16% profit margin.  In
> response, Robert Sutcliffe, the Finance Director on the NHS account, led a fraudulent “gap
> closing” exercise in which his team simply contrived assumptions about additional revenue CSC
> would earn on the contract.  These assumptions had no basis in reality.  The accounting model
> they prepared artificially restored the forecasted profit margin to its previous level, thereby
> avoiding the material reduction in operating income that GAAP required CSC to record.
> 4. With delays continuing, the NHS account team warned Laphen and Mancuso that
> CSC would need a “major contract reset” and would need to “re-cast” its accounting models in
> the future.  In late 2009, Laphen and Mancuso were aware that CSC began using proposed
> contract amendments that CSC was negotiating with the NHS, and that Laphen and Mancuso
> hoped the UK government would agree to implement, as the basis for CSC’s accounting models
> rather than the enforceable contract with the NHS.  They did so even though the assumptions in
> the company’s accounting models bore scant relation to the actual contract.  Most significantly,
> notwithstanding CSC’s delays and the UK government’s criticism of CSC’s performance, these
> accounting models assumed the UK government would agree to pay substantially higher prices
> than required by the contract for less work so that CSC could maintain its expected profit
> margin.
> 5. As CSC’s delays continued and its profi

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: Improper accounting models with made-up assumptions were used for a large contract, overstating earnings; cookie-jar reserves and unrecorded expenses elsewhere were further findings (multi-mechanism).
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: EARNINGS_SMOOTHING, EXPENSE_DEFERRAL | task_fit suggestion: boundary | Drafter noted alternatives: EARNINGS_SMOOTHING, EXPENSE_DEFERRAL

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['assumption', 'reserves']; EARNINGS_SMOOTHING: ['cookie jar']; NARRATIVE_DISTORTION: ['misleading statements']
- `info` `definition_keyword_trap`: 'cookie[- ]jar' present: named in EARNINGS_SMOOTHING, but reserve manipulation is also ACCOUNTING_ESTIMATE (guideline T3-R2)

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_cantalou_aaer4417_t3'></a>Item 12 of 34 — Cantaloupe, Inc. (f/k/a USA Technologies, Inc.): Task 3 (fraud pattern)

- **Example ID:** `ex_case_cantalou_aaer4417_t3`
- **Case / Issuer:** Cantaloupe, Inc. (f/k/a USA Technologies, Inc.) (CIK `n/a`)
- **SEC Release:** AAER-4417 (2023-06-05) — https://www.sec.gov/files/litigation/admin/2023/33-11202.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This matter concerns improper revenue recognition by USA Technologies, Inc., a Malvern, Pennsylvania-based manufacturer and distributor of cashless payment devices beginning in the fourth quarter of fiscal year (“FY”) 2017 and continuing through the third quarter of FY 2018. As a result, USAT filed with the Commission materially misstated financial statements in its annual, quarterly, and current reports filed with the Commission during the period. 2. The misstatements primarily resulted from USAT’s efforts to maximize end-of- quarter revenue and meet internal sales targets – in contravention of its publicly-stated sales and revenue recognition policies and generally accepted accounting principles (“GAAP”) – in two ways. First, USAT entered into purported “bill and hold” sales transactions, a type of sale that, if certain criteria are met, may properly result in a company recognizing revenue for a transaction before shipping the product to the customer, without conforming those transactions to GAAP principles. Second, USAT inflated its quarterly sales revenue by deliberately shipping to its customers devices the customers had not ordered or had explicitly told USAT they did not want. 3. On September 11, 2018, the Company issued a Form 8-K filing announcing that it was currently unable to file its 10-K for Fiscal Year 2018. On October 9, 2019, the Company announced the results of an Audit Committee internal investigation. As a result of that investigation, the Company restated its FY 2017 Form 10-K and its Form 10-Q filings for the first three quarters of FY 2018. The company overstated revenue by $2.56 million, or 2.53%, for Fiscal Year 2017, and an additional $2.05 million cumulatively for first three quarters of FY 2018, resulting in a total overstatement of $4.61 million or 3.5%, for the entire period. 4. Accordingly, USAT violated Sections 17(a)(2) and 17(a)(3) of the Securities Act and Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 13a-1, 13a-11, 13a-13, and 12b-20 thereunder.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_cantalou_aaer4417_t3_0`
- Document: AAER order / release — dated 2023-06-05
- SEC URL: https://www.sec.gov/files/litigation/admin/2023/33-11202.pdf
- Where: page 2 of 9
- Find via Ctrl+F: search the source for: “1. This matter concerns improper revenue recognition by USA…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. This matter concerns improper revenue recognition by USA Technologies, Inc., a
> Malvern, Pennsylvania-based manufacturer and distributor of cashless payment devices beginning
> in the fourth quarter of fiscal year (“FY”) 2017 and continuing through the third quarter of FY
> 2018.  As a result, USAT filed with the Commission materially misstated financial statements in its
> annual, quarterly, and current reports filed with the Commission during the period.
> 
> 2. The misstatements primarily resulted from USAT’s efforts to maximize end-of-
> quarter revenue and meet internal sales targets – in contravention of its publicly-stated sales and
> revenue recognition policies and generally accepted accounting principles (“GAAP”) – in two
> ways.  First, USAT entered into purported “bill and hold” sales transactions, a type of sale that, if
> certain criteria are met, may properly result in a company recognizing revenue for a transaction
> before shipping the product to the customer, without conforming those transactions to GAAP
> principles.  Second, USAT inflated its quarterly sales revenue by deliberately shipping to its
> customers devices the customers had not ordered or had explicitly told USAT they did not want.
> 
> 3. On September 11, 2018, the Company issued a Form 8-K filing announcing that it
> was currently unable to file its 10-K for Fiscal Year 2018.  On October 9, 2019, the Company
> announced the results of an Audit Committee internal investigation.  As a result of that
> investigation, the Company restated its FY 2017 Form 10-K and its Form 10-Q filings for the first
> three quarters of FY 2018.  The company overstated revenue by $2.56 million, or 2.53%, for Fiscal
> Year 2017, and an additional $2.05 million cumulatively for first three quarters of FY 2018,
> resulting in a total overstatement of $4.61 million or 3.5%, for the entire period.
> 
> 4. Accordingly, USAT violated Sections 17(a)(2) and 17(a)(3) of the Securities Act
> and Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 13a-1, 13a-11,
> 13a-13, and 12b-20 thereunder.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Revenue was recognized on purported bill-and-hold sales and other transactions to meet internal sales targets.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['bill and hold', 'recognizing revenue', 'revenue recogni']; EARNINGS_SMOOTHING: ['meet internal sales targets']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_chinanat_aaer3463_t3'></a>Item 13 of 34 — China Natural Gas, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_chinanat_aaer3463_t3`
- **Case / Issuer:** China Natural Gas, Inc. (CIK `n/a`)
- **SEC Release:** AAER-3463 (2013-06-07) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22719
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
The Securities and Exchange Commission today announced that on June 5, 2013, the U.S. District Court for the Southern District of New York entered settled final judgments as to defendants China-based China Natural Gas Inc. and its chairman and former CEO Qinan Ji. The defendants have agreed to pay penalties to settle fraud charges the SEC brought against them last year for secretly loaning company funds to benefit Ji's son and nephew while failing to disclose the true nature of the loans. As alleged in the SEC's complaint filed on May 14, 2012, China Natural Gas failed to disclose in 2010 the related-party nature of two loans totaling $14.3 million, which were made to benefit a real estate company that was 90 percent owned by Ji's son and 10 percent owned by Ji's nephew. Ji approved both loans without obtaining prior authorization from the board or informing the CFO, and he repeatedly lied to the board, the auditors, investors, and the company's internal investigators to conceal the related-party nature of the loans. The SEC also alleged that in the fourth quarter of 2008, China Natural Gas paid $19.6 million to acquire a natural gas company, but did not timely and properly report the transaction in its SEC filings. To settle the SEC's charges, China Natural Gas agreed to pay a penalty of $815,000, and Ji agreed to pay a penalty of $100,000. Ji also agreed to reimburse China Natural Gas his trading profit of $77,479. China Natural Gas consented to the entry of a final judgment enjoining it from violating Section 17(a)(2) of the Securities Act of 1933, Sections 13(a), 13(b)(2)(A), 13(b)(2)(B) and 14(a) of the Securities Exchange Act of 1934 and Exchange Act Rules 12b-20, 13a-1, 13a-11, 13a-13 and 14a-9. Ji consented to the entry of a final judgment enjoining him from violating Section 17(a) of the Securities Act, Sections 10(b), 13(b)(5) and 14(a) of the Exchange Act and Exchange Act Rules 10b-5, 13a-14, 13b2-1, 13b2-2 and 14a-9, and Section 304 of the Sarbanes-Oxley Act of 2002, and from aiding and abetting violations of Sections 13(a), 13(b)(2)(A) and 13(b)(2)(B) of the Exchange Act and Exchange Act Rules 12b-20, 13a-1, 13a-11 and 13a-13, barring him from serving as an officer or director of a public company for 10 years. For more information, see Litigation Release No. 22368 (May 14, 2012); End text Complaint <p><img src="/images/arrowright_dkblue.gif" width=10 height=9 alt="" border="0"> <a href="/litigation/complaints/xxxx/compxxxxx.pdf">SEC Complaint</a></p> Return to top SEC homepage About the SEC Budget & Performance Careers Commission Votes Contact Contracts Transparency Accessibility & Disability Super Intelligence FOIA Inspector General No FEAR Act Data Ombuds SEC Excess Personal Property Guidance Websites Investor.gov Related Sites USA.gov Site Information Plain Writing Privacy & Security Site Map Stay connected. Sign up for email updates. Your email address Sign Up X Facebook Instagram RSS
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_chinanat_aaer3463_t3_0`
- Document: AAER order / release — dated 2013-06-07
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22719
- Where: page n/a
- Find via Ctrl+F: search the source for: “The Securities and Exchange Commission today announced that on…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> The Securities and Exchange Commission today announced that on June 5, 2013, the U.S. District Court for the Southern District of New York entered settled final judgments as to defendants China-based China Natural Gas Inc. and its chairman and former CEO Qinan Ji. The defendants have agreed to pay penalties to settle fraud charges the SEC brought against them last year for secretly loaning company funds to benefit Ji's son and nephew while failing to disclose the true nature of the loans.
> 
> As alleged in the SEC's complaint filed on May 14, 2012, China Natural Gas failed to disclose in 2010 the related-party nature of two loans totaling $14.3 million, which were made to benefit a real estate company that was 90 percent owned by Ji's son and 10 percent owned by Ji's nephew. Ji approved both loans without obtaining prior authorization from the board or informing the CFO, and he repeatedly lied to the board, the auditors, investors, and the company's internal investigators to conceal the related-party nature of the loans. The SEC also alleged that in the fourth quarter of 2008, China Natural Gas paid $19.6 million to acquire a natural gas company, but did not timely and properly report the transaction in its SEC filings.
> 
> To settle the SEC's charges, China Natural Gas agreed to pay a penalty of $815,000, and Ji agreed to pay a penalty of $100,000. Ji also agreed to reimburse China Natural Gas his trading profit of $77,479. China Natural Gas consented to the entry of a final judgment enjoining it from violating Section 17(a)(2) of the Securities Act of 1933, Sections 13(a), 13(b)(2)(A), 13(b)(2)(B) and 14(a) of the Securities Exchange Act of 1934 and Exchange Act Rules 12b-20, 13a-1, 13a-11, 13a-13 and 14a-9. Ji consented to the entry of a final judgment enjoining him from violating Section 17(a) of the Securities Act, Sections 10(b), 13(b)(5) and 14(a) of the Exchange Act and Exchange Act Rules 10b-5, 13a-14, 13b2-1, 13b2-2 and 14a-9, and Section 304 of the Sarbanes-Oxley Act of 2002, and from aiding and abetting violations of Sections 13(a), 13(b)(2)(A) and 13(b)(2)(B) of the Exchange Act and Exchange Act Rules 12b-20, 13a-1, 13a-11 and 13a-13, barring him from serving as an officer or director of a public company for 10 years.
> 
> For more information, see Litigation Release No. 22368 (May 14, 2012);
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

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: Loans that benefited the CEO's relatives were reported without disclosing their related-party nature; the misconduct is an omission in disclosure.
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
## <a id='ex_case_ener1_aaer3766_t3'></a>Item 14 of 34 — Ener1, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_ener1_aaer3766_t3`
- **Case / Issuer:** Ener1, Inc. (CIK `n/a`)
- **SEC Release:** AAER-3766 (2016-04-19) — https://www.sec.gov/files/litigation/admin/2016/33-10068.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
Ener1, Inc. was formerly a NASDAQ-listed U.S. company that designed, manufactured, and developed lithium ion batteries for transportation, grid energy, and consumer products. Ener1 committed violations of the federal securities laws resulting in materially overstated earnings and assets for year-end 2010 as well as the first quarter of 2011. It did so by: (1) not impairing at year- end 2010 its investments in the equity of an unconsolidated related-party entity of which it had 48% voting rights; (2) improperly recognizing revenue from sales of batteries to that entity during the fourth quarter of 2010; and (3) not properly assessing the collectability of its loan and accounts receivables from that entity to determine whether those assets were impaired at year-end 2010 and end of the first quarter of 2011. Ener1 materially misstated its financial statements because its management did not appropriately analyze the impairment issues and because senior management did not communicate certain facts relevant to an impairment analysis to Ener1’s accounting staff and external auditor. Ener1 lacked sufficient procedures and staff to determine the relevant U.S. Generally Accepted Accounting Principles (“GAAP”) as well as accounting internal controls to obtain necessary information to apply GAAP. In the course of the foregoing, Respondents committed various violations of the federal securities law as cited herein.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_ener1_aaer3766_t3_0`
- Document: AAER order / release — dated 2016-04-19
- SEC URL: https://www.sec.gov/files/litigation/admin/2016/33-10068.pdf
- Where: page 2 of 14
- Find via Ctrl+F: search the source for: “Ener1, Inc. was formerly a NASDAQ-listed U.S. company that…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> Ener1, Inc. was formerly a NASDAQ-listed U.S. company that designed, manufactured,
> and developed lithium ion batteries for transportation, grid energy, and consumer products.  Ener1
> committed violations of the federal securities laws resulting in materially overstated earnings and
> assets for year-end 2010 as well as the first quarter of 2011.  It did so by: (1) not impairing at year-
> end 2010 its investments in the equity of an unconsolidated related-party entity of which it had
> 48% voting rights; (2) improperly recognizing revenue from sales of batteries to that entity during
> the fourth quarter of 2010; and (3) not properly assessing the collectability of its loan and accounts
> receivables from that entity to determine whether those assets were impaired at year-end 2010 and
> end of the first quarter of 2011.  Ener1 materially misstated its financial statements because its
> management did not appropriately analyze the impairment issues and because senior management
> did not communicate certain facts relevant to an impairment analysis to Ener1’s accounting staff
> and external auditor.  Ener1 lacked sufficient procedures and staff to determine the relevant U.S.
> Generally Accepted Accounting Principles (“GAAP”) as well as accounting internal controls to
> obtain necessary information to apply GAAP.  In the course of the foregoing, Respondents
> committed various violations of the federal securities law as cited herein.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: An investment in a related-party entity was not impaired at year end, with improper revenue and receivable collectability findings as well (multi-mechanism).
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: EXPENSE_DEFERRAL, REVENUE_TIMING | task_fit suggestion: boundary | Drafter noted alternatives: EXPENSE_DEFERRAL, REVENUE_TIMING

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['recognizing revenue']; ACCOUNTING_ESTIMATE: ['impairment']
- `info` `definition_keyword_trap`: 'impairment' present: appears in BOTH ACCOUNTING_ESTIMATE ('impairment judgments') and EXPENSE_DEFERRAL ('delayed impairment recognition'); guideline T3-R3

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_comscore_aaer4091_t3'></a>Item 15 of 34 — COMSCORE, INC.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_comscore_aaer4091_t3`
- **Case / Issuer:** COMSCORE, INC. (CIK `0001158172`)
- **SEC Release:** AAER-4091 (2019-09-24) — https://www.sec.gov/files/litigation/admin/2019/33-10692.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This matter concerns a financial accounting and disclosure fraud committed by Comscore, a publicly-traded data services and measurement company, principally through the conduct of its former Chief Executive Officer, Serge Matta (“Matta”). From February 2014 through February 2016 (the “Relevant Period”), Comscore public filings materially overstated revenue by approximately $50 million as result of a fraudulent scheme and improper accounting involving the manipulation of non-monetary and monetary contracts. Comscore’s and Matta’s actions enabled the company to artificially exceed its analysts’ consensus revenue target in seven consecutive quarters. In addition, from April 2014 through February 2016, Comscore and Matta made false and misleading statements about two important performance metrics. 2. Comscore entered into non-monetary transactions (“NMTs”) for the purpose of improperly increasing revenue recognition. Comscore valued these NMTs, which involved the exchange of data between Comscore and a counterparty, by assessing the fair value of the data it surrendered in each transaction. In negotiating certain of these arrangements, however, Matta included certain data that the counterparty did not ask for, want, need, or use. In addition, in communications with internal accountants and the independent auditor regarding the NMTs, Matta and other Comscore employees made false or misleading statements about the true purpose of the agreements, the commercial substance of the transactions, and the fair value of the assets. As a result, Comscore’s revenue related to these transactions was overstated by over $34.5 million during the Relevant Period. 3. Comscore also entered into certain monetary transactions that improperly increased revenue recognition. In two instances, Matta knew that contracts he negotiated were related and linked but he misrepresented or failed to disclose the true facts to Comscore’s internal accountants and its independent auditor, which had the impact of overstating revenue by approximately $12 million in 2015. In two other instances, Matta agreed to deliver data to a counterparty by the end of a quarter and then entered into undisclosed side agreements to deliver additional data after the quarter closed. Placing future data delivery obligations into a side agreement allowed Comscore to take the position that all data at issue had been delivered before the current quarter closed, thereby permitting Comscore to recognize all of the revenue associated with the transaction in that quarter rather than defer some or all of the revenue to subsequent quarters. 4. In addition, Comscore made false or misleading disclosures regarding two important performance metrics. In 2014 and 2015, Comscore disclosed inflated customer totals that falsely conveyed a consistent increase in the number of net new customers added. In fact, the [...] 5. In February 2016, after receiving a tip, Comscore’s Audit Committee commenced an internal investigation. On March 23, 2018, Comscore, under new management, filed its Form 10-K for the year ended December 31, 2017, which included a restatement (the “Rest
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_comscore_aaer4091_t3_0`
- Document: AAER order / release — dated 2019-09-24
- SEC URL: https://www.sec.gov/files/litigation/admin/2019/33-10692.pdf
- Where: page 2 of 15
- Find via Ctrl+F: search the source for: “1. This matter concerns a financial accounting and disclosure…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. This matter concerns a financial accounting and disclosure fraud committed by
> Comscore, a publicly-traded data services and measurement company, principally through the
> conduct of its former Chief Executive Officer, Serge Matta (“Matta”).  From February 2014
> through February 2016 (the “Relevant Period”), Comscore public filings materially overstated
> revenue by approximately $50 million as result of a fraudulent scheme and improper accounting
> involving the manipulation of non-monetary and monetary contracts.  Comscore’s and Matta’s
> actions enabled the company to artificially exceed its analysts’ consensus revenue target in seven
> consecutive quarters.  In addition, from April 2014 through February 2016, Comscore and Matta
> made false and misleading statements about two important performance metrics.
> 
> 2. Comscore entered into non-monetary transactions (“NMTs”) for the purpose of
> improperly increasing revenue recognition.  Comscore valued these NMTs, which involved the
> exchange of data between Comscore and a counterparty, by assessing the fair value of the data it
> surrendered in each transaction.  In negotiating certain of these arrangements, however, Matta
> included certain data that the counterparty did not ask for, want, need, or use.  In addition, in
> communications with internal accountants and the independent auditor regarding the NMTs, Matta
> and other Comscore employees made false or misleading statements about the true purpose of the
> agreements, the commercial substance of the transactions, and the fair value of the assets.  As a
> result, Comscore’s revenue related to these transactions was overstated by over $34.5 million
> during the Relevant Period.
> 
> 3. Comscore also entered into certain monetary transactions that improperly
> increased revenue recognition.  In two instances, Matta knew that contracts he negotiated were
> related and linked but he misrepresented or failed to disclose the true facts to Comscore’s internal
> accountants and its independent auditor, which had the impact of overstating revenue by
> approximately $12 million in 2015.  In two other instances, Matta agreed to deliver data to a
> counterparty by the end of a quarter and then entered into undisclosed side agreements to deliver
> additional data after the quarter closed.  Placing future data delivery obligations into a side
> agreement allowed Comscore to take the position that all data at issue had been delivered before
> the current quarter closed, thereby permitting Comscore to recognize all of the revenue associated
> with the transaction in that quarter rather than defer some or all of the revenue to subsequent
> quarters.
> 
> 4. In addition, Comscore made false or misleading disclosures regarding two
> important performance metrics.  In 2014 and 2015, Comscore disclosed inflated customer totals
> that falsely conveyed a consistent increase in the number of net new customers added.  In fact, the

**[model-visible source]** `Evidence ID: ev_case_comscore_aaer4091_t3_1`
- Document: AAER order / release — dated 2019-09-24
- SEC URL: https://www.sec.gov/files/litigation/admin/2019/33-10692.pdf
- Where: page 3 of 15; order paragraph ≈4 (approximate; check the page)
- Find via Ctrl+F: search the source for: “5. In February 2016, after receiving a tip, Comscore’s…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 5. In February 2016, after receiving a tip, Comscore’s Audit Committee commenced
> an internal investigation.  On March 23, 2018, Comscore, under new management, filed its Form
> 10-K for the year ended December 31, 2017, which included a restatement (the “Rest

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Revenue was overstated through manipulation of non-monetary and monetary contracts to exceed consensus revenue targets.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: NARRATIVE_DISTORTION | task_fit suggestion: core | Drafter noted alternatives: NARRATIVE_DISTORTION

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['revenue recogni']; ACCOUNTING_ESTIMATE: ['fair value']; EARNINGS_SMOOTHING: ['consensus']; EXPENSE_DEFERRAL: ['defer']; NARRATIVE_DISTORTION: ['failed to disclose', 'misleading disclosures', 'misleading statements', 'misrepresent']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_codiagno_aaer4428_t3'></a>Item 16 of 34 — Co-Diagnostics, Inc.: Task 3 (fraud pattern)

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
- Drafter note: order summary section (T3-R5)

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

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: Press releases misleadingly suggested a research-use-only test could be used by consumers to detect COVID-19; related-party transactions were not disclosed.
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
## <a id='ex_case_futurefi_aaer4425_t3'></a>Item 17 of 34 — Future FinTech Group Inc.: Task 3 (fraud pattern)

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
- Drafter note: order summary section (T3-R5)

> These proceedings arise out of, and this Order covers, recurring material misstatements in the
> financial statements of Future FinTech Group Inc. (“FTFT”) during a three year period. The
> misstatements included material errors for the carrying amount of investments during the fiscal
> years of 2016, 2017, and 2018 (the “relevant period”). Additionally, as disclosed in FTFT’s filings
> with the Commission, FTFT has had recurring material weaknesses in its Internal Control over
> Financial Reporting and repeatedly failed to remediate them.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: The carrying amount of investments was materially misstated for three fiscal years.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: boundary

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
## <a id='ex_case_cpiaeros_aaer4510_t3'></a>Item 18 of 34 — CPI AEROSTRUCTURES INC: Task 3 (fraud pattern)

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
- Drafter note: order summary section (T3-R5)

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

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Restatements corrected revenue, inventory, loss reserves and deferred taxes; revenue is first-listed (multi-mechanism).
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: ACCOUNTING_ESTIMATE | task_fit suggestion: boundary | Drafter noted alternatives: ACCOUNTING_ESTIMATE

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['reserves']; EXPENSE_DEFERRAL: ['defer']
- `warning` `proposed_category_without_cues`: no REVENUE_TIMING definition cue occurs in the input

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_firstban_aaer3660_t3'></a>Item 19 of 34 — First Bancorp, Anna Hollers: Task 3 (fraud pattern)

- **Example ID:** `ex_case_firstban_aaer3660_t3`
- **Case / Issuer:** First Bancorp, Anna Hollers (CIK `n/a`)
- **SEC Release:** AAER-3660 (2015-06-01) — https://www.sec.gov/files/litigation/admin/2015/34-75086.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
Over a three year period, First Bancorp failed to disclose related party transactions involving family members of the company’s former Chief Operating Officer Anna Hollers, former Chief Loan Officer Teresa Nixon, and a member of its Board of Directors – specifically, Ms. Hollers’ husband, Ms. Nixon’s daughter and son-in-law, and the Board member’s brother. By failing to make these disclosures in its Forms 10-K for fiscal years 2009, 2010 and 2011, First Bancorp violated SEC disclosure rules requiring public companies to disclose such relationships if the amounts involved exceeded $120,000. First Bancorp also failed to have controls and procedures designed to ensure the company disclosed related party transactions as required. Hollers caused certain of First Bancorp’s violations. As COO, she oversaw the process for identifying related party transactions. First Bancorp used a Director and Officer Questionnaire (“D&O Questionnaire”) as part of its related party disclosure process that required directors and executive officers to report transactions with family members in which the amounts involved exceeded $120,000 during the prior fiscal year. Hollers was responsible for reviewing the D&O Questionnaires and informing the company’s Chief Financial Officer of issues that may require disclosure. Hollers was also a member of First Bancorp’s Disclosure Committee. Despite her disclosure responsibilities, Hollers did not adequately familiarize herself with the disclosure rules regarding related party transactions sufficient to ensure that First Bancorp met its disclosure obligations. Moreover, though First Bancorp had paid her husband’s law firm over $200,000 in fiscal year 2009 and over $400,000 in fiscal year 2010, Hollers failed to disclose these facts, either in her D&O Questionnaire or otherwise, in connection with the company’s preparation of its Forms 10-K for those periods. Nixon, who was also a member of First Bancorp’s Disclosure Committee, caused certain of First Bancorp’s reporting violations. Though she knew about company transactions involving her daughter and son-in-law, she failed to report these on her D&O Questionnaires or otherwise disclose them in connection with the company’s preparation of its periodic filings.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_firstban_aaer3660_t3_0`
- Document: AAER order / release — dated 2015-06-01
- SEC URL: https://www.sec.gov/files/litigation/admin/2015/34-75086.pdf
- Where: page 2 of 8
- Find via Ctrl+F: search the source for: “Over a three year period, First Bancorp failed to…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> Over a three year period, First Bancorp failed to disclose related party transactions involving
> family members of the company’s former Chief Operating Officer Anna Hollers, former Chief Loan
> Officer Teresa Nixon, and a member of its Board of Directors – specifically, Ms. Hollers’ husband,
> Ms. Nixon’s daughter and son-in-law, and the Board member’s brother.   By failing to make these
> disclosures in its Forms 10-K for fiscal years 2009, 2010 and 2011, First Bancorp violated SEC
> disclosure rules requiring public companies to disclose such relationships if the amounts involved
> exceeded $120,000.  First Bancorp also failed to have controls and procedures designed to ensure
> the company disclosed related party transactions as required.
> 
>  Hollers caused certain of First Bancorp’s violations.  As COO, she oversaw the process for
> identifying related party transactions.  First Bancorp used a Director and Officer Questionnaire
> (“D&O Questionnaire”) as part of its related party disclosure process that required directors and
> executive officers to report transactions with family members in which the amounts involved
> exceeded $120,000 during the prior fiscal year.  Hollers was responsible for reviewing the D&O
> Questionnaires and informing the company’s Chief Financial Officer of issues that may require
> disclosure.  Hollers was also a member of First Bancorp’s Disclosure Committee.  Despite her
> disclosure responsibilities, Hollers did not adequately familiarize herself with the disclosure rules
> regarding related party transactions sufficient to ensure that First Bancorp met its disclosure
> obligations.  Moreover, though First Bancorp had paid her husband’s law firm over $200,000 in
> fiscal year 2009 and over $400,000 in fiscal year 2010, Hollers failed to disclose these facts, either
> in her D&O Questionnaire or otherwise, in connection with the company’s preparation of its Forms
> 10-K for those periods.
> 
>  Nixon, who was also a member of First Bancorp’s Disclosure Committee, caused certain of
> First Bancorp’s reporting violations.  Though she knew about company transactions involving her
> daughter and son-in-law, she failed to report these on her D&O Questionnaires or otherwise
> disclose them in connection with the company’s preparation of its periodic filings.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: Related-party transactions involving officers' and a director's family members were not disclosed in annual reports.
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
## <a id='ex_case_hamptonr_aaer3600_t3'></a>Item 20 of 34 — Hampton Roads Bankshares, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_hamptonr_aaer3600_t3`
- **Case / Issuer:** Hampton Roads Bankshares, Inc. (CIK `n/a`)
- **SEC Release:** AAER-3600 (2014-12-05) — https://www.sec.gov/files/litigation/admin/2014/34-73750.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
This matter involves HRBS’s accounting treatment in connection with the recording of its deferred tax asset (“DTA”) in 2009 and 2010. During 2009 and the first quarter of 2010, HRBS recorded a large DTA without taking a significant valuation allowance against it. 2 HRBS concluded that based on anticipated future earnings, the Company was “more likely than not” to realize its DTA within the applicable carry-forward period. This conclusion was unreasonable because the financial projections underlying HRBS’s projections of future earnings were not supportable based on the Company’s financial condition, including in particular the ongoing deterioration of its loan portfolio. HRBS’s financial condition was deteriorating by early 2010, and the Company was discussing remedial measures to address its problems. HRBS was facing possible adverse regulatory consequences. In August 2010, HRBS amended its 2009 Form 10-K and first quarter 2010 Form 10-Q to include restated financial statements, reflecting a valuation allowance against the DTA, reducing the reported DTA for 2009 from over $56 million to less than $400,000, and to $0 thereafter. In its restated Form 10-K for 2009, HRBS reported that it was “undercapitalized” as of December 31, 2009, as opposed to “adequately capitalized,” as originally reported. Similarly, in its restated Form 10-Q for the first quarter of 2010, HRBS reported that it was “significantly undercapitalized,” rather than “undercapitalized” as originally reported. Accordingly, HRBS violated the reporting, books and records and internal controls provisions of the Exchange Act.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_hamptonr_aaer3600_t3_0`
- Document: AAER order / release — dated 2014-12-05
- SEC URL: https://www.sec.gov/files/litigation/admin/2014/34-73750.pdf
- Where: page 2 of 10
- Find via Ctrl+F: search the source for: “This matter involves HRBS’s accounting treatment in connection with…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> This matter involves HRBS’s accounting treatment in connection with the recording of its
> deferred tax asset (“DTA”) in 2009 and 2010.  During 2009 and the first quarter of 2010, HRBS
> recorded a large DTA without taking a significant valuation allowance against it. 2  HRBS
> concluded that based on anticipated future earnings, the Company was “more likely than not” to
> realize its DTA within the applicable carry-forward period.  This conclusion was unreasonable
> because the financial projections underlying HRBS’s projections of future earnings were not
> supportable based on the Company’s financial condition, including in particular the ongoing
> deterioration of its loan portfolio.
> 
> HRBS’s financial condition was deteriorating by early 2010, and the Company was
> discussing remedial measures to address its problems.  HRBS was facing possible adverse
> regulatory consequences.  In August 2010, HRBS amended its 2009 Form 10-K and first quarter
> 2010 Form 10-Q to include restated financial statements, reflecting a valuation allowance against
> the DTA, reducing the reported DTA for 2009 from over $56 million to less than $400,000, and to
> $0 thereafter.  In its restated Form 10-K for 2009, HRBS reported that it was “undercapitalized” as
> of December 31, 2009, as opposed to “adequately capitalized,” as originally reported.  Similarly, in
> its restated Form 10-Q for the first quarter of 2010, HRBS reported that it was “significantly
> undercapitalized,” rather than “undercapitalized” as originally reported.
> 
> Accordingly, HRBS violated the reporting, books and records and internal controls
> provisions of the Exchange Act.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: A large deferred tax asset was recorded without an adequate valuation allowance, based on unsupportable projections of future earnings.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['allowance', 'valuation allowance']; EXPENSE_DEFERRAL: ['capitaliz', 'defer']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_cronosgr_aaer4357_t3'></a>Item 21 of 34 — Cronos Group Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_cronosgr_aaer4357_t3`
- **Case / Issuer:** Cronos Group Inc. (CIK `0001656472`)
- **SEC Release:** AAER-4357 (2022-10-24) — https://www.sec.gov/files/litigation/admin/2022/33-11123.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This matter concerns accounting violations by Cronos, a Canadian cannabis company, which occurred in its first years operating as a U.S. publicly-traded issuer. In 2019, shortly after becoming subject to SEC reporting requirements, Cronos embarked on a significant business expansion, seeking to enter the nascent cannabis vaporizer market. Cronos, however, lacked the requisite familiarity with applicable accounting requirements as well as the appropriate internal accounting controls to prepare financial reports that complied with U.S. reporting requirements. 2. Between 2019 and 2021, Cronos furnished to and/or filed with the Commission, financial statements in three separate quarters that contained material accounting errors. In two of the three quarters—the first quarter of 2019 and the third quarter of 2019—Cronos improperly recognized revenue in connection with certain transactions with the same counter-party where the sale of cannabis raw materials (or cannabis flower) by Cronos occurred simultaneously with the purchase by Cronos of processed cannabis product. Separately, in the third quarter of 2019, a since- terminated senior executive of Cronos entered into an undisclosed oral agreement with a different counter-party to sell cannabis raw material to the counter-party but then repurchase the cannabis product, either as a derivative product or in some other form, in the following quarter. This oral repurchase agreement made it inappropriate for Cronos to recognize revenue in connection with the sale transaction. Finally, in the second quarter of 2021, Cronos failed to timely record impairment charges in connection with goodwill and intangible assets associated with its U.S. reporting unit. As a result of the foregoing accounting errors, Cronos furnished to and/or filed with the Commission, periodic reports that contained materially inaccurate financial statements. 3. After discovering the accounting errors, Cronos filed restated financial statements for the relevant quarters. In connection with the first and third quarters of 2019, Cronos disclosed that it had materially overstated its revenue by $5.8 million. In connection with the second quarter of 2021, Cronos disclosed that it should have recorded approximately $234.9 million in impairment charges in relation to its U.S. reporting unit. Concerning all three quarters, Cronos disclosed that it had identified material weaknesses in its internal control over financial reporting. RESPONDENT 4. Cronos Group Inc. is incorporated in the Province of British Columbia and is principally headquartered in Toronto, Ontario. Cronos engages in the cultivation, manufacturing, and marketing of cannabis and cannabis-derived products. Cronos’ securities, which are registered with the Commission pursuant to Section 12(b) of the Exchange Act, are dually-listed on the Toronto Stock Exchange and on the NASDAQ (ticker: CRON). From March 2018 through December 31, 2019, Cronos qualified as a foreign private issuer and had reporting, books and [...] 5. At the start of 2019, Cronos’ business w
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_cronosgr_aaer4357_t3_0`
- Document: AAER order / release — dated 2022-10-24
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11123.pdf
- Where: page 2 of 12
- Find via Ctrl+F: search the source for: “1. This matter concerns accounting violations by Cronos, a…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. This matter concerns accounting violations by Cronos, a Canadian cannabis
> company, which occurred in its first years operating as a U.S. publicly-traded issuer.  In 2019,
> shortly after becoming subject to SEC reporting requirements, Cronos embarked on a significant
> business expansion, seeking to enter the nascent cannabis vaporizer market.  Cronos, however,
> lacked the requisite familiarity with applicable accounting requirements as well as the appropriate
> internal accounting controls to prepare financial reports that complied with U.S. reporting
> requirements.
> 2. Between 2019 and 2021, Cronos furnished to and/or filed with the Commission,
> financial statements in three separate quarters that contained material accounting errors.  In two of
> the three quarters—the first quarter of 2019 and the third quarter of 2019—Cronos improperly
> recognized revenue in connection with certain transactions with the same counter-party where the
> sale of cannabis raw materials (or cannabis flower) by Cronos occurred simultaneously with the
> purchase by Cronos of processed cannabis product.  Separately, in the third quarter of 2019, a since-
> terminated senior executive of Cronos entered into an undisclosed oral agreement with a different
> counter-party to sell cannabis raw material to the counter-party but then repurchase the cannabis
> product, either as a derivative product or in some other form, in the following quarter.  This oral
> repurchase agreement made it inappropriate for Cronos to recognize revenue in connection with the
> sale transaction.  Finally, in the second quarter of 2021, Cronos failed to timely record impairment
> charges in connection with goodwill and intangible assets associated with its U.S. reporting unit.
> As a result of the foregoing accounting errors, Cronos furnished to and/or filed with the
> Commission, periodic reports that contained materially inaccurate financial statements.
> 3. After discovering the accounting errors, Cronos filed restated financial statements for
> the relevant quarters.  In connection with the first and third quarters of 2019, Cronos disclosed that
> it had materially overstated its revenue by $5.8 million.  In connection with the second quarter of
> 2021, Cronos disclosed that it should have recorded approximately $234.9 million in impairment
> charges in relation to its U.S. reporting unit.  Concerning all three quarters, Cronos disclosed that it
> had identified material weaknesses in its internal control over financial reporting.
> RESPONDENT
> 4. Cronos Group Inc. is incorporated in the Province of British Columbia and is
> principally headquartered in Toronto, Ontario.  Cronos engages in the cultivation, manufacturing,
> and marketing of cannabis and cannabis-derived products.  Cronos’ securities, which are registered
> with the Commission pursuant to Section 12(b) of the Exchange Act, are dually-listed on the
> Toronto Stock Exchange and on the NASDAQ (ticker: CRON).  From March 2018 through
> December 31, 2019, Cronos qualified as a foreign private issuer and had reporting, books and

**[model-visible source]** `Evidence ID: ev_case_cronosgr_aaer4357_t3_1`
- Document: AAER order / release — dated 2022-10-24
- SEC URL: https://www.sec.gov/files/litigation/admin/2022/33-11123.pdf
- Where: page 3 of 12; order paragraph ≈4 (approximate; check the page)
- Find via Ctrl+F: search the source for: “5. At the start of 2019, Cronos’ business w…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 5. At the start of 2019, Cronos’ business w

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Revenue was improperly recognized in two quarters.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: core

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['recognize revenue', 'recognized revenue']; ACCOUNTING_ESTIMATE: ['impairment']
- `info` `definition_keyword_trap`: 'impairment' present: appears in BOTH ACCOUNTING_ESTIMATE ('impairment judgments') and EXPENSE_DEFERRAL ('delayed impairment recognition'); guideline T3-R3

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_fuqiinte_aaer3483_t3'></a>Item 22 of 34 — Fuqi International, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_fuqiinte_aaer3483_t3`
- **Case / Issuer:** Fuqi International, Inc. (CIK `n/a`)
- **SEC Release:** AAER-3483 (2013-07-01) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22739
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
The Securities and Exchange Commission today announced the filing of fraud and related charges against Fuqi International, Inc. (Fuqi), a China-based jewelry company, and its Chairman of the Board of Directors and former CEO and President, Yu Kwai Chong (Chong). Fuqi and Chong have agreed to settle the SEC's claims against them. The Commission alleges that Fuqi and Chong failed to disclose cash transfers of approximately $134 million to three purportedly unknown entities. Chong directed and authorized the transfers, which occurred between September 11, 2009 and November 24, 2010. Fuqi's full board of directors was not aware of and did not approve the cash transfers, and the transactions were made without any written agreement or repayment terms. Although Fuqi has been unable to obtain independent third-party verification of a majority of the underlying cash transfers to or from the company's bank accounts, internal company records indicate that the transferred funds were returned to Fuqi throughout the same period. The funds, however, were not returned to the same bank accounts or in the same amounts as the initial transfers of cash from Fuqi. Fuqi lacked adequate internal accounting controls and incorrectly recorded the cash transfers in its books and records as increases or decreases in "other payables" or "prepaids" accounts. In addition, Chong falsely certified that Fuqi's quarterly report on Form 10-Q, for the quarter ended September 30, 2009, contained no material misstatements or omissions even though Fuqi, at Chong's direction, had transferred $27.6 million to unknown third parties during that quarter. Fuqi also did not disclose the cash transfers in its November 10, 2009 current report on Form 8-K, which rendered Fuqi's statements relating to cash in the Form 8-K misleading. In the settled complaint, the Commission alleges that Fuqi and Chong violated the antifraud provisions of the securities laws, Section 10(b) of the Exchange Act of 1934 (Exchange Act) and Rule 10b-5. The Commission further alleges violations of reporting, recordkeeping and internal controls provisions of the federal securities laws, Sections 13(a), 13(b)(2)(A) & (B), and 13(b)(5) of the Exchange Act and Rules 13a-1, 13a-11, 13a-13, 13a-14, 13b2-1 and 13b2-2. Without admitting or denying the allegations, Fuqi and Chong have consented to the entry of a final judgment that: (i) permanently enjoins them from future violations of the federal securities laws; (ii) orders Fuqi and Chong to pay civil penalties of $1 million and $150,000, respectively; and (iii) bars Chong from serving as an officer and director for five years. The proposed settlement is subject to approval by the court.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_fuqiinte_aaer3483_t3_0`
- Document: AAER order / release — dated 2013-07-01
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22739
- Where: page n/a
- Find via Ctrl+F: search the source for: “The Securities and Exchange Commission today announced the filing…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> The Securities and Exchange Commission today announced the filing of fraud and related charges against Fuqi International, Inc. (Fuqi), a China-based jewelry company, and its Chairman of the Board of Directors and former CEO and President, Yu Kwai Chong (Chong). Fuqi and Chong have agreed to settle the SEC's claims against them.
> 
> The Commission alleges that Fuqi and Chong failed to disclose cash transfers of approximately $134 million to three purportedly unknown entities. Chong directed and authorized the transfers, which occurred between September 11, 2009 and November 24, 2010. Fuqi's full board of directors was not aware of and did not approve the cash transfers, and the transactions were made without any written agreement or repayment terms. Although Fuqi has been unable to obtain independent third-party verification of a majority of the underlying cash transfers to or from the company's bank accounts, internal company records indicate that the transferred funds were returned to Fuqi throughout the same period. The funds, however, were not returned to the same bank accounts or in the same amounts as the initial transfers of cash from Fuqi. Fuqi lacked adequate internal accounting controls and incorrectly recorded the cash transfers in its books and records as increases or decreases in "other payables" or "prepaids" accounts. In addition, Chong falsely certified that Fuqi's quarterly report on Form 10-Q, for the quarter ended September 30, 2009, contained no material misstatements or omissions even though Fuqi, at Chong's direction, had transferred $27.6 million to unknown third parties during that quarter. Fuqi also did not disclose the cash transfers in its November 10, 2009 current report on Form 8-K, which rendered Fuqi's statements relating to cash in the Form 8-K misleading.
> 
> In the settled complaint, the Commission alleges that Fuqi and Chong violated the antifraud provisions of the securities laws, Section 10(b) of the Exchange Act of 1934 (Exchange Act) and Rule 10b-5. The Commission further alleges violations of reporting, recordkeeping and internal controls provisions of the federal securities laws, Sections 13(a), 13(b)(2)(A) & (B), and 13(b)(5) of the Exchange Act and Rules 13a-1, 13a-11, 13a-13, 13a-14, 13b2-1 and 13b2-2. Without admitting or denying the allegations, Fuqi and Chong have consented to the entry of a final judgment that: (i) permanently enjoins them from future violations of the federal securities laws; (ii) orders Fuqi and Chong to pay civil penalties of $1 million and $150,000, respectively; and (iii) bars Chong from serving as an officer and director for five years. The proposed settlement is subject to approval by the court.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: Large cash transfers to unknown entities were not disclosed in the company's filings.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: boundary

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['judgment']; EXPENSE_DEFERRAL: ['prepaid']; NARRATIVE_DISTORTION: ['failed to disclose', 'omission']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_homeloan_aaer3713_t3'></a>Item 23 of 34 — Home Loan Servicing Solutions, Ltd.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_homeloan_aaer3713_t3`
- **Case / Issuer:** Home Loan Servicing Solutions, Ltd. (CIK `n/a`)
- **SEC Release:** AAER-3713 (2015-10-05) — https://www.sec.gov/files/litigation/admin/2015/34-76074.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This matter involves two sets of misstatements made by HLSS from 2012 to 2014, one concerning related party transactions and the other concerning valuation of company assets. First, HLSS inaccurately disclosed that it had policies governing conflicts of interest inherent in related party transactions, which included the recusal of its Chairman of the Board (the “Chairman”) from negotiating and approving transactions with related parties such as Ocwen Financial Corp. (“Ocwen”), for which the Chairman also served as Executive Chairman. Second, HLSS’s erroneous valuations of its primary asset, contributed to HLSS misstating its financial results for the years 2012 and 2013 and the first quarter of 2014. These misstatements resulted from an internal accounting controls failure that allowed the company to adopt a valuation methodology that did not conform to U.S. Generally Accepted Accounting Principles (“GAAP”). 2. In its Forms 10-K and 10-KA for the year 2013, HLSS disclosed in the 1A “Risk Factors” section that it had “adopted policies, procedures and practices to avoid potential conflicts with respect to [its] dealings with [Ocwen and other related entities], including [the Chairman] recusing himself from negotiations regarding, and approvals of, transactions with these entities.” In the “Business and Related Transactions” section of two 14A proxy statements filed in 2013 and 2014 and incorporated in the Part III Item 10 Section headed “Directors, Executive Officers and Corporate Governance” of its Forms 10-K for the years 2012 and 2013, HLSS likewise disclosed, “Due to the nature of [the Chairman’s] obligations to each of the [related entities], he recuses himself from decisions pertaining to related transactions.” The purpose of these disclosures was to assure investors that HLSS was safeguarding against potential conflicts due to the Chairman’s role as Chairman of Ocwen and other related entities as well as HLSS. Because of HLSS’s unique relationship with Ocwen, from which HLSS purchased all of its assets of significance and to which it provided services, the potential for conflicts was a major concern for investors. 3. Contrary to its public disclosures, HLSS had no written policies or procedures concerning recusals for related party transactions. And, although the Chairman had a practice of recusing himself from certain negotiations and approvals of related party transactions, that practice was inconsistent and ad hoc. As a result, HLSS failed to devise and maintain its disclosed internal accounting controls to prevent potential conflicts of interest in its related party transactions. Due to these control failures, the Chairman approved many transactions between HLSS and Ocwen in both his HLSS- and Ocwen-related capacities. Also, due to other internal accounting control [...] 4. Separately, HLSS misstated its net income for the years 2012 and 2013 and the first quarter of 2014 by adopting an accounting methodology that did not conform to GAAP relating to the valuation of HLSS’s most significant asset – rights to mortgage servicing rights (“Rights to MSRs”) purchased from Ocwen. HLSS publicly disclosed that it valued these Rights to MSRs at fair value; however, it assigned them a value that was equivalent to their carrying value, and not to its best estimate of fair value, so long as the price reflected in the carrying value was within 5 percent of the price reflected in a fair value estimate provided by a third party. The Chairman warned HLSS senior management that this valuation methodology would inevitably result in differences between the carrying value and the third party fair value estimate that, while within 5 percent, were material to HLSS’s financial statements. Despite this warning, HLSS’s management and its Audit Committee failed to adequately review whether this valuation methodology complied with GAAP.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_homeloan_aaer3713_t3_0`
- Document: AAER order / release — dated 2015-10-05
- SEC URL: https://www.sec.gov/files/litigation/admin/2015/34-76074.pdf
- Where: page 2 of 12
- Find via Ctrl+F: search the source for: “1. This matter involves two sets of misstatements made…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. This matter involves two sets of misstatements made by HLSS from 2012 to 2014,
> one concerning related party transactions and the other concerning valuation of company assets.
> First, HLSS inaccurately disclosed that it had policies governing conflicts of interest inherent in
> related party transactions, which included the recusal of its Chairman of the Board (the “Chairman”)
> from negotiating and approving transactions with related parties such as Ocwen Financial Corp.
> (“Ocwen”), for which the Chairman also served as Executive Chairman.  Second, HLSS’s
> erroneous valuations of its primary asset, contributed to HLSS misstating its financial results for
> the years 2012 and 2013 and the first quarter of 2014.  These misstatements resulted from an
> internal accounting controls failure that allowed the company to adopt a valuation methodology
> that did not conform to U.S. Generally Accepted Accounting Principles (“GAAP”).
> 
> 2. In its Forms 10-K and 10-KA for the year 2013, HLSS disclosed in the 1A “Risk
> Factors” section that it had “adopted policies, procedures and practices to avoid potential conflicts
> with respect to [its] dealings with [Ocwen and other related entities], including [the Chairman]
> recusing himself from negotiations regarding, and approvals of, transactions with these entities.”  In
> the “Business and Related Transactions” section of two 14A proxy statements filed in 2013 and
> 2014 and incorporated in the Part III Item 10 Section headed “Directors, Executive Officers and
> Corporate Governance” of its Forms 10-K for the years 2012 and 2013, HLSS likewise disclosed,
> “Due to the nature of [the Chairman’s] obligations to each of the [related entities], he recuses
> himself from decisions pertaining to related transactions.”  The purpose of these disclosures was to
> assure investors that HLSS was safeguarding against potential conflicts due to the Chairman’s role
> as Chairman of Ocwen and other related entities as well as HLSS.  Because of HLSS’s unique
> relationship with Ocwen, from which HLSS purchased all of its assets of significance and to which
> it provided services, the potential for conflicts was a major concern for investors.
> 
> 3. Contrary to its public disclosures, HLSS had no written policies or procedures
> concerning recusals for related party transactions.  And, although the Chairman had a practice of
> recusing himself from certain negotiations and approvals of related party transactions, that practice
> was inconsistent and ad hoc.  As a result, HLSS failed to devise and maintain its disclosed internal
> accounting controls to prevent potential conflicts of interest in its related party transactions.  Due to
> these control failures, the Chairman approved many transactions between HLSS and Ocwen in both
> his HLSS- and Ocwen-related capacities.  Also, due to other internal accounting control

**[model-visible source]** `Evidence ID: ev_case_homeloan_aaer3713_t3_1`
- Document: AAER order / release — dated 2015-10-05
- SEC URL: https://www.sec.gov/files/litigation/admin/2015/34-76074.pdf
- Where: page 3 of 12; order paragraph ≈3 (approximate; check the page)
- Find via Ctrl+F: search the source for: “4. Separately, HLSS misstated its net income for the…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 4. Separately, HLSS misstated its net income for the years 2012 and 2013 and the first
> quarter of 2014 by adopting an accounting methodology that did not conform to GAAP relating to
> the valuation of HLSS’s most significant asset – rights to mortgage servicing rights (“Rights to
> MSRs”) purchased from Ocwen.  HLSS publicly disclosed that it valued these Rights to MSRs at
> fair value; however, it assigned them a value that was equivalent to their carrying value, and not to
> its best estimate of fair value, so long as the price reflected in the carrying value was within 5
> percent of the price reflected in a fair value estimate provided by a third party.  The Chairman
> warned HLSS senior management that this valuation methodology would inevitably result in
> differences between the carrying value and the third party fair value estimate that, while within 5
> percent, were material to HLSS’s financial statements.  Despite this warning, HLSS’s management
> and its Audit Committee failed to adequately review whether this valuation methodology complied
> with GAAP.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: The primary asset was valued with a non-GAAP-compliant methodology; inaccurate related-party policy disclosures were a second finding.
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
## <a id='ex_case_desarrol_aaer3862_t3'></a>Item 24 of 34 — Desarrolladora Homex S.A.B. de C.V: Task 3 (fraud pattern)

- **Example ID:** `ex_case_desarrol_aaer3862_t3`
- **Case / Issuer:** Desarrolladora Homex S.A.B. de C.V (CIK `n/a`)
- **SEC Release:** AAER-3862 (2017-03-03) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-23765
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
The Securities and Exchange Commission today announced that Mexico-based homebuilding company Desarrolladora Homex S.A.B. de C.V. has agreed to settle charges that it reported fake sales of more than 100,000 homes to boost revenues in its financial statements during a three-year period. The SEC used satellite imagery to help uncover the accounting scheme and illustrate its allegation that Homex had not even broken ground on many of the homes for which it reported revenues. The SEC alleges that Homex, one of the largest homebuilders in Mexico at the time, inflated the number of homes sold during the three-year period by approximately 317 percent and overstated its revenue by 355 percent (approximately $3.3 billion). The SEC's complaint highlights, for example, that Homex reported revenues from a project site in the Mexican state of Guanajuato where every planned home was purportedly built and sold by December 31, 2011. Satellite images of the project site on March 12, 2012, show it was still largely undeveloped and the vast majority of supposedly sold homes remained unbuilt. According to the SEC's complaint, Homex filed for the Mexican equivalent of bankruptcy protection in April 2014 and emerged in October 2015 under new equity ownership. The company's then-CEO and then-CFO have been placed on unpaid leave since May 2016. Homex has since undertaken significant remedial efforts and cooperated with the SEC's investigation. The SEC separately issued a trading suspension in the securities of Homex. Without admitting or denying the allegations in the SEC's complaint filed in U.S. District Court for the Southern District of California, Homex consented to the entry of a final judgment permanently enjoining the company from violating Section 17(a) of the Securities Act of 1933 and Sections 10(b), 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Securities Exchange Act of 1934, and Rules 10b-5, 12b-20, 13a-1, and 13a-16 thereunder, and agreed to be prohibited from offering securities in the U.S. markets for at least five years. The settlement is subject to court approval. The SEC's investigation, which continues, is being conducted by Alfred C. Tierney, Benjamin D. Brutlag, Andrew M. Shirley, Juan M. Migone and Richard Hong. The case is being supervised by J. Lee Buck II. The SEC appreciates the assistance of the Mexican Comisi³n Nacional Bancaria y de Valores. End text Complaint SEC Complaint Resources SEC Complaint Return to top SEC homepage About the SEC Budget & Performance Careers Commission Votes Contact Contracts Transparency Accessibility & Disability Super Intelligence FOIA Inspector General No FEAR Act Data Ombuds SEC Excess Personal Property Guidance Websites Investor.gov Related Sites USA.gov Site Information Plain Writing Privacy & Security Site Map Stay connected. Sign up for email updates. Your email address Sign Up X Facebook Instagram RSS YouTube
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_desarrol_aaer3862_t3_0`
- Document: AAER order / release — dated 2017-03-03
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-23765
- Where: page n/a
- Find via Ctrl+F: search the source for: “The Securities and Exchange Commission today announced that Mexico-based…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> The Securities and Exchange Commission today announced that Mexico-based homebuilding company Desarrolladora Homex S.A.B. de C.V. has agreed to settle charges that it reported fake sales of more than 100,000 homes to boost revenues in its financial statements during a three-year period.
> 
> The SEC used satellite imagery to help uncover the accounting scheme and illustrate its allegation that Homex had not even broken ground on many of the homes for which it reported revenues.
> 
> The SEC alleges that Homex, one of the largest homebuilders in Mexico at the time, inflated the number of homes sold during the three-year period by approximately 317 percent and overstated its revenue by 355 percent (approximately $3.3 billion). The SEC's complaint highlights, for example, that Homex reported revenues from a project site in the Mexican state of Guanajuato where every planned home was purportedly built and sold by December 31, 2011. Satellite images of the project site on March 12, 2012, show it was still largely undeveloped and the vast majority of supposedly sold homes remained unbuilt.
> 
> According to the SEC's complaint, Homex filed for the Mexican equivalent of bankruptcy protection in April 2014 and emerged in October 2015 under new equity ownership. The company's then-CEO and then-CFO have been placed on unpaid leave since May 2016. Homex has since undertaken significant remedial efforts and cooperated with the SEC's investigation.
> 
> The SEC separately issued a trading suspension in the securities of Homex.
> 
> Without admitting or denying the allegations in the SEC's complaint filed in U.S. District Court for the Southern District of California, Homex consented to the entry of a final judgment permanently enjoining the company from violating Section 17(a) of the Securities Act of 1933 and Sections 10(b), 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Securities Exchange Act of 1934, and Rules 10b-5, 12b-20, 13a-1, and 13a-16 thereunder, and agreed to be prohibited from offering securities in the U.S. markets for at least five years. The settlement is subject to court approval.
> 
> The SEC's investigation, which continues, is being conducted by Alfred C. Tierney, Benjamin D. Brutlag, Andrew M. Shirley, Juan M. Migone and Richard Hong. The case is being supervised by J. Lee Buck II. The SEC appreciates the assistance of the Mexican Comisi³n Nacional Bancaria y de Valores.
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

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Revenue was reported for fake sales of homes, many of which had not been started.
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
## <a id='ex_case_gtadvanc_aaer4045_t3'></a>Item 25 of 34 — GT Advanced Technologies Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_gtadvanc_aaer4045_t3`
- **Case / Issuer:** GT Advanced Technologies Inc. (CIK `n/a`)
- **SEC Release:** AAER-4045 (2019-05-03) — https://www.sec.gov/files/litigation/admin/2019/33-10636.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This matter involves accounting misconduct and material misrepresentations by GT Advanced Technologies Inc. (“GT”) in connection the company’s second quarter Forms 10-Q for 2014 concerning a supply contract and debt agreement that GT entered into with Apple, Inc. (“Apple”) in October 2013. The supply agreement required GT to manufacture large scale “sapphire glass” for use by Apple as cover screens for its next generation iPhone in a facility leased from Apple. The debt agreement required Apple to advance to GT $578 million in four installments with each installment payment being contingent on GT meeting certain quality and quantity milestones. Further, GT was to repay the debt to Apple by delivering sapphire glass. The relationship with Apple was extremely high profile for the company, material to GT’s revenue and reported liabilities and how its stock was valued, and closely followed by analysts. 2. By April 25, 2014, GT’s CEO, Thomas Gutierrez (“Gutierrez”), and other officials were aware that GT failed to meet the required quantity, quality, and delivery standards, including a “fourth milestone” in the debt agreement. GT knew that Apple had withheld its fourth installment payment of $139 million due to that failure. In connection with quarterly filing for the first quarter 2014, GT failed to disclose its performance failures under the contracts, resulting in Apple not making the fourth milestone payment. The company’s failure to meet the fourth milestone gave Apple the right to call back $306 million in GT’s debt from the prior installments and, by the second quarter 2014, would have required GT to recognize the debt as current and not long-term debt. The “current” debt reclassification would have had an immediate, material impact on GT’s liquidity and status as a going concern. Had GT properly classified the Apple debt as current, its current liabilities would have increased from $393.5 million to $700.2 million. The accelerated repayment obligation of $306.7 million would have affected GT’s liquidity and status as a going concern because GT’s second quarter working capital was only $155.6 million. For the second quarter, the misclassification of the Apple debt caused GT to overstate working capital by $306.7 million, or by 200%, and to understate current liabilities by $306.7 million or 43%. 3. In order to avoid recognizing the debt as current, GT, without reasonable basis, formed a position that Apple was in breach of a lease agreement covering a facility used to produce sapphire and, as a result of Apple’s purported breach, GT was released from its performance and milestone obligations to Apple under the debt agreement. In the view of GT, under these [...] 4. During an August 5, 2014 earnings call in connection with GT’s quarterly financial reporting for its second quarter, Gutierrez represented on the call that GT expected to hit performance targets and receive the fourth installment payment from Apple by October 2014. The statement was misleading and created a false impression regarding the relationship between the parties and GT’s performance under the contract. Gutierrez failed to disclose to investors or Apple that GT had taken the internal position that Apple breached the lease and considered itself excused from performing under the debt agreement. This position severely jeopardized, if not eliminated, any reasonable expectation by GT that Apple would pay the fourth installment payment. In addition, prior to the earnings call, neither Gutierrez nor the company disclosed that GT had missed the fourth milestone in April, and continued in a state of failed performance in the months that had elapsed. Apple also had not agreed to pay GT the fourth installment payment. 5. In connection with GT’s disclosure of sources of cash, liquidity, backlog, and EPS projections, GT included unsupported sales projections for sales of sapphire glass furnaces. The projections assumed future sales despite several indications to GT that these sales were unrealistic, including that Apple refused to authorize the sales and that GT’s prospective customers were unable to commit to purchase orders. 6. Within eight weeks of the second quarter filing and earnings calls, GT filed for bankruptcy under Chapter 11 of the Bankruptcy Code, resulting in significant investor harm.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_gtadvanc_aaer4045_t3_0`
- Document: AAER order / release — dated 2019-05-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2019/33-10636.pdf
- Where: page 2 of 12
- Find via Ctrl+F: search the source for: “1. This matter involves accounting misconduct and material misrepresentations…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. This matter involves accounting misconduct and material misrepresentations by GT
> Advanced Technologies Inc. (“GT”) in connection the company’s second quarter Forms 10-Q for
> 2014 concerning a supply contract and debt agreement that GT entered into with Apple, Inc.
> (“Apple”) in October 2013.  The supply agreement required GT to manufacture large scale
> “sapphire glass” for use by Apple as cover screens for its next generation iPhone in a facility leased
> from Apple.  The debt agreement required Apple to advance to GT $578 million in four
> installments with each installment payment being contingent on GT meeting certain quality and
> quantity milestones.  Further, GT was to repay the debt to Apple by delivering sapphire glass.  The
> relationship with Apple was extremely high profile for the company, material to GT’s revenue and
> reported liabilities and how its stock was valued, and closely followed by analysts.
> 2. By April 25, 2014, GT’s CEO, Thomas Gutierrez (“Gutierrez”), and other officials
> were aware that GT failed to meet the required quantity, quality, and delivery standards, including
> a “fourth milestone” in the debt agreement.  GT knew that Apple had withheld its fourth
> installment payment of $139 million due to that failure.  In connection with quarterly filing for the
> first quarter 2014, GT failed to disclose its performance failures under the contracts, resulting in
> Apple not making the fourth milestone payment.  The company’s failure to meet the fourth
> milestone gave Apple the right to call back $306 million in GT’s debt from the prior installments
> and, by the second quarter 2014, would have required GT to recognize the debt as current and not
> long-term debt.  The “current” debt reclassification would have had an immediate, material impact
> on GT’s liquidity and status as a going concern.  Had GT properly classified the Apple debt as
> current, its current liabilities would have increased from $393.5 million to $700.2 million.  The
> accelerated repayment obligation of $306.7 million would have affected GT’s liquidity and status
> as a going concern because GT’s second quarter working capital was only $155.6 million.  For the
> second quarter, the misclassification of the Apple debt caused GT to overstate working capital by
> $306.7 million, or by 200%, and to understate current liabilities by $306.7 million or 43%.
> 3. In order to avoid recognizing the debt as current, GT, without reasonable basis,
> formed a position that Apple was in breach of a lease agreement covering a facility used to produce
> sapphire and, as a result of Apple’s purported breach, GT was released from its performance and
> milestone obligations to Apple under the debt agreement.  In the view of GT, under these

**[model-visible source]** `Evidence ID: ev_case_gtadvanc_aaer4045_t3_1`
- Document: AAER order / release — dated 2019-05-03
- SEC URL: https://www.sec.gov/files/litigation/admin/2019/33-10636.pdf
- Where: page 3 of 12; order paragraph ≈3 (approximate; check the page)
- Find via Ctrl+F: search the source for: “4. During an August 5, 2014 earnings call in…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 4. During an August 5, 2014 earnings call in connection with GT’s quarterly financial
> reporting for its second quarter, Gutierrez represented on the call that GT expected to hit
> performance targets and receive the fourth installment payment from Apple by October 2014.  The
> statement was misleading and created a false impression regarding the relationship between the
> parties and GT’s performance under the contract.  Gutierrez failed to disclose to investors or Apple
> that GT had taken the internal position that Apple breached the lease and considered itself excused
> from performing under the debt agreement.  This position severely jeopardized, if not eliminated,
> any reasonable expectation by GT that Apple would pay the fourth installment payment.  In
> addition, prior to the earnings call, neither Gutierrez nor the company disclosed that GT had
> missed the fourth milestone in April, and continued in a state of failed performance in the months
> that had elapsed.  Apple also had not agreed to pay GT the fourth installment payment.
> 5. In connection with GT’s disclosure of sources of cash, liquidity, backlog, and EPS
> projections, GT included unsupported sales projections for sales of sapphire glass furnaces.  The
> projections assumed future sales despite several indications to GT that these sales were unrealistic,
> including that Apple refused to authorize the sales and that GT’s prospective customers were
> unable to commit to purchase orders.
> 6. Within eight weeks of the second quarter filing and earnings calls, GT filed for
> bankruptcy under Chapter 11 of the Bankruptcy Code, resulting in significant investor harm.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: Quarterly reports misrepresented the status of a high-profile supply contract and related debt agreement.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: boundary

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: EARNINGS_SMOOTHING: ['eps']; NARRATIVE_DISTORTION: ['failed to disclose', 'misrepresent']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_homestre_aaer3852_t3'></a>Item 26 of 34 — HomeStreet, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_homestre_aaer3852_t3`
- **Case / Issuer:** HomeStreet, Inc. (CIK `n/a`)
- **SEC Release:** AAER-3852 (2017-01-19) — https://www.sec.gov/files/litigation/admin/2017/34-79844.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This matter concerns books and records and internal accounting control violations arising from HomeStreet’s accounting related to certain commercial loans and related swaps designated as accounting hedges (the “Hedges”) under GAAP (ASC 815). HomeStreet’s Chief Investment Officer and Treasurer, Darrell van Amen, caused the Company’s violations by overseeing a practice of changing the inputs to an accounting test designed to measure the effectiveness of the Hedges and, in some instances, instructing employees to follow that practice. Changing the inputs meant HomeStreet, a diversified financial services company, could demonstrate that certain Hedges were highly effective and thus allowed for the use of fair value hedge accounting. The application of hedge accounting, in turn, meant HomeStreet could offset changes in the fair value of the interest rate swaps with the changes in the fair value of the loans attributable to the hedged risk. Given this accounting treatment, fair value hedge accounting can reduce income statement volatility for companies who use it. For nearly three years, from the third quarter of 2011 to the second quarter of 2014, Treasury employees provided the adjusted inputs and test results to HomeStreet’s accounting department for purposes of preparing the financial statements, resulting in inaccurate accounting entries. The manner in which the Treasury department implemented the hedge effectiveness testing, approved by van Amen, was also inconsistent with the Company’s internal policies and procedures and involved the creation of inaccurate books and records. 2. In addition to the conduct described above, in violation of the Securities Whistleblower Protection provisions of the Exchange Act, HomeStreet took actions to impede employees who were involved in or knowledgeable about the Company’s hedge accounting from communicating directly with the Commission staff about possible securities law violations and included language in employee severance agreements that removed the financial incentives intended to encourage individuals to communicate directly with Commission staff about possible securities law violations.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_homestre_aaer3852_t3_0`
- Document: AAER order / release — dated 2017-01-19
- SEC URL: https://www.sec.gov/files/litigation/admin/2017/34-79844.pdf
- Where: page 2 of 13
- Find via Ctrl+F: search the source for: “1. This matter concerns books and records and internal…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. This matter concerns books and records and internal accounting control violations
> arising from HomeStreet’s accounting related to certain commercial loans and related swaps
> designated as accounting hedges (the “Hedges”) under GAAP (ASC 815).  HomeStreet’s Chief
> Investment Officer and Treasurer, Darrell van Amen, caused the Company’s violations by
> overseeing a practice of changing the inputs to an accounting test designed to measure the
> effectiveness of the Hedges and, in some instances, instructing employees to follow that practice.
> Changing the inputs meant HomeStreet, a diversified financial services company, could
> demonstrate that certain Hedges were highly effective and thus allowed for the use of fair value
> hedge accounting.  The application of hedge accounting, in turn, meant HomeStreet could offset
> changes in the fair value of the interest rate swaps with the changes in the fair value of the loans
> attributable to the hedged risk.  Given this accounting treatment, fair value hedge accounting can
> reduce income statement volatility for companies who use it.  For nearly three years, from the third
> quarter of 2011 to the second quarter of 2014, Treasury employees provided the adjusted inputs
> and test results to HomeStreet’s accounting department for purposes of preparing the financial
> statements, resulting in inaccurate accounting entries.  The manner in which the Treasury
> department implemented the hedge effectiveness testing, approved by van Amen, was also
> inconsistent with the Company’s internal policies and procedures and involved the creation of
> inaccurate books and records.
> 
>  2. In addition to the conduct described above, in violation of the Securities
> Whistleblower Protection provisions of the Exchange Act, HomeStreet took actions to impede
> employees who were involved in or knowledgeable about the Company’s hedge accounting from
> communicating directly with the Commission staff about possible securities law violations and
> included language in employee severance agreements that removed the financial incentives
> intended to encourage individuals to communicate directly with Commission staff about possible
> securities law violations.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: Inputs to the hedge effectiveness test were changed so that hedges qualified for fair value hedge accounting.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: EARNINGS_SMOOTHING | task_fit suggestion: core | Drafter noted alternatives: EARNINGS_SMOOTHING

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
## <a id='ex_case_dmkpharm_aaer4555_t3'></a>Item 27 of 34 — DMK Pharmaceuticals Corporation (f/k/a Adamis Pharmaceuticals Corporation): Task 3 (fraud pattern)

- **Example ID:** `ex_case_dmkpharm_aaer4555_t3`
- **Case / Issuer:** DMK Pharmaceuticals Corporation (f/k/a Adamis Pharmaceuticals Corporation) (CIK `n/a`)
- **SEC Release:** AAER-4555 (2025-01-14) — https://www.sec.gov/files/litigation/admin/2025/33-11353.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. These proceedings arise out of an accounting and disclosure fraud case concerning DMK Pharmaceuticals Corporation f/k/a Adamis Pharmaceuticals Corporation (“DMK Pharmaceuticals” or “Adamis”) and Robert O. Hopkins, its former Chief Financial Officer. 2. From 2016 through 2021, Adamis and Hopkins generated a material percentage of the company’s revenues through illegal prescriptions written by a veterinarian who was compensated under a sham consulting agreement, and falsely recorded payments to the veterinarian as legitimate consulting expenses. Adamis’s periodic reports filed with the Commission from 2016 through 2021 included improperly recognized revenue and had materially false and misleading statements concerning risk factors. Hopkins was responsible for the company’s financial reporting and periodic reports, and knew that the periodic reports were materially misleading because of the sham agreement and payments to the veterinarian. violation of, any provision of the securities laws or the rules and regulations issued thereunder.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_dmkpharm_aaer4555_t3_0`
- Document: AAER order / release — dated 2025-01-14
- SEC URL: https://www.sec.gov/files/litigation/admin/2025/33-11353.pdf
- Where: page 2 of 8
- Find via Ctrl+F: search the source for: “1. These proceedings arise out of an accounting and…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. These proceedings arise out of an accounting and disclosure fraud case concerning
> DMK Pharmaceuticals Corporation f/k/a Adamis Pharmaceuticals Corporation (“DMK
> Pharmaceuticals” or “Adamis”) and Robert O. Hopkins, its former Chief Financial Officer.
> 
> 2. From 2016 through 2021, Adamis and Hopkins generated a material percentage of
> the company’s revenues through illegal prescriptions written by a veterinarian who was
> compensated under a sham consulting agreement, and falsely recorded payments to the veterinarian
> as legitimate consulting expenses.  Adamis’s periodic reports filed with the Commission from 2016
> through 2021 included improperly recognized revenue and had materially false and misleading
> statements concerning risk factors.  Hopkins was responsible for the company’s financial reporting
> and periodic reports, and knew that the periodic reports were materially misleading because of the
> sham agreement and payments to the veterinarian.
> 
> violation of, any provision of the securities laws or the rules and regulations issued
> thereunder.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: A material share of revenue came from illegal prescriptions, and payments to the prescriber were recorded as consulting expenses.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: NARRATIVE_DISTORTION | task_fit suggestion: boundary | Drafter noted alternatives: NARRATIVE_DISTORTION

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['recognized revenue']; NARRATIVE_DISTORTION: ['materially misleading', 'misleading statements']

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

---
## <a id='ex_case_hffoodsg_aaer4506_t3'></a>Item 28 of 34 — HF Foods Group Inc.: Task 3 (fraud pattern)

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
- Drafter note: order summary section (T3-R5)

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

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: Misappropriation through related-party transactions was concealed by false and misleading disclosures.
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
## <a id='ex_case_intlfcst_aaer3764_t3'></a>Item 29 of 34 — INTL FCStone Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_intlfcst_aaer3764_t3`
- **Case / Issuer:** INTL FCStone Inc. (CIK `n/a`)
- **SEC Release:** AAER-3764 (2016-04-12) — https://www.sec.gov/files/litigation/admin/2016/34-77596.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. This matter arises from INTL FCStone’s violations of the reporting, books and records, and internal control provisions of the Exchange Act. Between fiscal year 2010 and June 30, 2013, INTL FCStone overstated its operating revenues by $10 million and its net income by $6 million as a result of accounting errors in recording and reporting over-the-counter (“OTC”) derivative trading gains at a subsidiary, INTL FCStone Markets, LLC (“IFM”). INTL FCStone’s internal accounting controls failed to timely prevent or detect the accounting errors. In January 2014, INTL FCStone restated its financial statements, determined that certain of its controls were not designed or operating effectively, and reported the existence of a material weakness in internal control over financial reporting (“ICFR”) as of September 30, 2013.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_intlfcst_aaer3764_t3_0`
- Document: AAER order / release — dated 2016-04-12
- SEC URL: https://www.sec.gov/files/litigation/admin/2016/34-77596.pdf
- Where: page 2 of 7
- Find via Ctrl+F: search the source for: “1. This matter arises from INTL FCStone’s violations of…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. This matter arises from INTL FCStone’s violations of the reporting, books and records,
> and internal control provisions of the Exchange Act.  Between fiscal year 2010 and June 30, 2013,
> INTL FCStone overstated its operating revenues by $10 million and its net income by $6 million as a
> result of accounting errors in recording and reporting over-the-counter (“OTC”) derivative trading gains
> at a subsidiary, INTL FCStone Markets, LLC (“IFM”).  INTL FCStone’s internal accounting controls
> failed to timely prevent or detect the accounting errors.  In January 2014, INTL FCStone restated its
> financial statements, determined that certain of its controls were not designed or operating effectively,
> and reported the existence of a material weakness in internal control over financial reporting (“ICFR”)
> as of September 30, 2013.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: Over-the-counter derivative trading gains were recorded in error, overstating operating revenues and net income.
- **Known Ambiguities / Drafter Notes:** task_fit suggestion: boundary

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
## <a id='ex_case_evoquawa_aaer4390_t3'></a>Item 30 of 34 — Evoqua Water Technologies Corp.: Task 3 (fraud pattern)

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
- Drafter note: release text (no summary heading)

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

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Improper accounting practices materially misstated reported revenue in 2017 and 2018.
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
## <a id='ex_case_imagingd_aaer3486_t3'></a>Item 31 of 34 — Imaging Diagnostic Systems, Inc., Linda Grable: Task 3 (fraud pattern)

- **Example ID:** `ex_case_imagingd_aaer3486_t3`
- **Case / Issuer:** Imaging Diagnostic Systems, Inc., Linda Grable (CIK `n/a`)
- **SEC Release:** AAER-3486 (2013-09-18) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22801
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
The Securities and Exchange Commission today charged Florida-based medical technology company Imaging Diagnostic Systems and two top executives for making material misstatements and omissions in public filings about the timing of its Food and Drug Administration (FDA) application and its failure to remit payroll taxes to the Internal Revenue Service (IRS). According to the SEC's complaint filed in U.S. District Court for the Southern District of Florida, Imaging Diagnostic Systems is engaged in the development and testing of a breast imaging system called CTLM® that purportedly uses a laser to detect breast cancer. The company has failed to obtain FDA approval to market and sell the CTLM® in the United States. From October 2008 to December 2009, Imaging Diagnostic Systems repeatedly disclosed in filings and letters to shareholders that it expected to file by specific deadlines a premarket approval application with the FDA to obtain permission to market and sell the CTLM®. The company failed to meet its projected deadlines. In fact, CEO Linda Grable and CFO Allan Schwartz knew there was no basis for the projections because Imaging Diagnostic Systems did not have enough cancer cases to finish its clinical trials and could not pay for the clinical sites. The SEC further alleges that beginning in early 2010, Imaging Diagnostic Systems stopped remitting payroll taxes to the IRS for its employees. The company's failure to pay payroll taxes constituted a known commitment, event, or uncertainty of the type that should have been disclosed in the Management's Discussion and Analysis sections of the company's periodic filings, which were signed by Grable and Schwartz. However, the company did not publicly disclose that it failed to remit payroll taxes until more than 16 months later, and even then still failed to disclose the risks associated with its failure to pay payroll taxes. The SEC's complaint also alleges that Grable and Schwartz failed to file beneficial ownership reports in 2009, 2010, and 2011 despite having received stock or options.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_imagingd_aaer3486_t3_0`
- Document: AAER order / release — dated 2013-09-18
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22801
- Where: page n/a
- Find via Ctrl+F: search the source for: “The Securities and Exchange Commission today charged Florida-based medical…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> The Securities and Exchange Commission today charged Florida-based medical technology company Imaging Diagnostic Systems and two top executives for making material misstatements and omissions in public filings about the timing of its Food and Drug Administration (FDA) application and its failure to remit payroll taxes to the Internal Revenue Service (IRS).
> 
> According to the SEC's complaint filed in U.S. District Court for the Southern District of Florida, Imaging Diagnostic Systems is engaged in the development and testing of a breast imaging system called CTLM® that purportedly uses a laser to detect breast cancer. The company has failed to obtain FDA approval to market and sell the CTLM® in the United States. From October 2008 to December 2009, Imaging Diagnostic Systems repeatedly disclosed in filings and letters to shareholders that it expected to file by specific deadlines a premarket approval application with the FDA to obtain permission to market and sell the CTLM®. The company failed to meet its projected deadlines. In fact, CEO Linda Grable and CFO Allan Schwartz knew there was no basis for the projections because Imaging Diagnostic Systems did not have enough cancer cases to finish its clinical trials and could not pay for the clinical sites.
> 
> The SEC further alleges that beginning in early 2010, Imaging Diagnostic Systems stopped remitting payroll taxes to the IRS for its employees. The company's failure to pay payroll taxes constituted a known commitment, event, or uncertainty of the type that should have been disclosed in the Management's Discussion and Analysis sections of the company's periodic filings, which were signed by Grable and Schwartz. However, the company did not publicly disclose that it failed to remit payroll taxes until more than 16 months later, and even then still failed to disclose the risks associated with its failure to pay payroll taxes.
> 
> The SEC's complaint also alleges that Grable and Schwartz failed to file beneficial ownership reports in 2009, 2010, and 2011 despite having received stock or options.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: Filings repeatedly misstated when an FDA application would be filed and did not disclose unremitted payroll taxes.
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
## <a id='ex_case_kcapfina_aaer3995_t3'></a>Item 32 of 34 — KCAP Financial, Inc.: Task 3 (fraud pattern)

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
- Drafter note: order summary section (T3-R5)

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
- Drafter note: order summary section (T3-R5)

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

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `ACCOUNTING_ESTIMATE`
- **Proposed Explanation:** DRAFT: Distributions that were largely a return of capital were recorded entirely as dividend income.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: REVENUE_TIMING | task_fit suggestion: boundary | Drafter noted alternatives: REVENUE_TIMING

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
## <a id='ex_case_greatlak_aaer3593_t3'></a>Item 33 of 34 — Great Lakes Dredge & Dock Corporation: Task 3 (fraud pattern)

- **Example ID:** `ex_case_greatlak_aaer3593_t3`
- **Case / Issuer:** Great Lakes Dredge & Dock Corporation (CIK `n/a`)
- **SEC Release:** AAER-3593 (2014-10-27) — https://www.sec.gov/files/litigation/admin/2014/34-73434.pdf
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
1. During the second and third quarters of 2012, Great Lakes overstated revenue in its demolition segment. Specifically, the demolition segment recorded revenue for pending change orders even though it did not have sufficient proof of customer acceptance of the pending change orders. The company’s inadequate internal controls over revenue recognition with respect to pending change orders on its demolition projects failed to prevent or detect these misstatements. 2. The revenue overstatements were discovered during the year-end 2012 audit process. A material weakness in the company’s system of internal control over financial reporting failed to prevent or detect misstatements of the company’s financial statements for the quarterly and year-to-date periods ended June 30, 2012, and September 30, 2012. Specifically, the company’s controls failed to capture and analyze timely and consistently pending change orders in its demolition segment, largely as a result of inadequate accounting policies and procedures, inadequate training of segment personnel, and insufficient monitoring by corporate accounting staff. 3. In addition, by recognizing certain pending change order revenue in its demolition segment without sufficient proof of customer acceptance, the company did not comply with its accounting policies set forth in its annual Commission filings. Moreover, by overstating revenue in its demolition segment, Great Lakes also materially overstated its net income for the second and third quarters of 2012. Accordingly, Great Lakes violated Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 12b-20 and 13a-13 thereunder, the reporting, books- and-records, and internal controls provisions of the federal securities laws.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_greatlak_aaer3593_t3_0`
- Document: AAER order / release — dated 2014-10-27
- SEC URL: https://www.sec.gov/files/litigation/admin/2014/34-73434.pdf
- Where: page 2 of 8
- Find via Ctrl+F: search the source for: “1. During the second and third quarters of 2012,…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: order summary section (T3-R5)

> 1. During the second and third quarters of 2012, Great Lakes overstated revenue in its
> demolition segment.  Specifically, the demolition segment recorded revenue for pending change
> orders even though it did not have sufficient proof of customer acceptance of the pending change
> orders.  The company’s inadequate internal controls over revenue recognition with respect to
> pending change orders on its demolition projects failed to prevent or detect these misstatements.
> 
> 2. The revenue overstatements were discovered during the year-end 2012 audit
> process.  A material weakness in the company’s system of internal control over financial reporting
> failed to prevent or detect misstatements of the company’s financial statements for the quarterly
> and year-to-date periods ended June 30, 2012, and September 30, 2012.  Specifically, the
> company’s controls failed to capture and analyze timely and consistently pending change orders in
> its demolition segment, largely as a result of inadequate accounting policies and procedures,
> inadequate training of segment personnel, and insufficient monitoring by corporate accounting
> staff.
> 
> 3. In addition, by recognizing certain pending change order revenue in its demolition
> segment without sufficient proof of customer acceptance, the company did not comply with its
> accounting policies set forth in its annual Commission filings.  Moreover, by overstating revenue
> in its demolition segment, Great Lakes also materially overstated its net income for the second and
> third quarters of 2012.  Accordingly, Great Lakes violated Sections 13(a), 13(b)(2)(A), and
> 13(b)(2)(B) of the Exchange Act and Rules 12b-20 and 13a-13 thereunder, the reporting, books-
> and-records, and internal controls provisions of the federal securities laws.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `REVENUE_TIMING`
- **Proposed Explanation:** DRAFT: Revenue was recorded for pending change orders without sufficient proof of customer acceptance.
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
## <a id='ex_case_imperial_aaer3485_t3'></a>Item 34 of 34 — Imperial Petroleum, Inc.: Task 3 (fraud pattern)

- **Example ID:** `ex_case_imperial_aaer3485_t3`
- **Case / Issuer:** Imperial Petroleum, Inc. (CIK `n/a`)
- **SEC Release:** AAER-3485 (2013-09-18) — https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22800
- **Release Status:** Settled or litigated SEC action; findings/allegations are the benchmark's ground truth source (G3).

### 1. Model-Visible Input (exact text/JSON the model receives)

**misconduct_description**

```text
On September 18, 2013, the Securities and Exchange Commission charged a company in Evansville, Ind., and several executives and suppliers for posing to investors as a legitimate biodiesel production business while concealing the extensive illegal activity that accounted for 99 percent of its revenues. According to the Commission's complaint, when Imperial Petroleum purchased Middletown, Ind.-based E-Biofuels LLC as a subsidiary in 2010, E-Biofuels' owners falsely represented that they were producing renewable fuel from raw agricultural products such as soybean oil and chicken fat. E-Biofuels received significant government incentives based on its biodiesel production representations. But E-Biofuels actually used middlemen to buy finished biodiesel and portrayed those purchases in fake invoices as the raw "feedstock" needed to produce biodiesel. E-Biofuels later sold the purchased biodiesel for as high as double the price it paid for it. When Imperial's CEO Jeffrey Wilson learned that E-Biofuels was not producing biodiesel from raw materials, he allowed the scheme to continue instead of taking corrective action. Imperial's annual revenue increased from $1 million to more than $100 million and its stock price soared as the company falsely told investors that E-Biofuels was in the business of environmentally friendly biodiesel production. Imperial's stock price plummeted to less than 10 cents per share after the scheme fell apart, resulting in a market loss of approximately $60 million. The Commission's complaint filed in federal court in Indianapolis charges Imperial Petroleum and Wilson as well as three former owners of E-Biofuels â" brothers Craig and Chad Ducey of Fisher, Ind. and Brian Carmichael, who now lives in Bend, Oregon. The complaint also charges three New Jersey-based companies â" Caravan Trading LLC, Cima Green LLC, and CIMA Energy Group â" and their operators Joseph Furando and Evelyn Pattison (a/k/a Katirina Tracy) for acting as the middlemen in the scheme. They allegedly provided false and misleading documents to deceive government regulators and attract investors to Imperial. In a separate action, the U.S. Attorney's Office for the Southern District of Indiana announced criminal charges.
```

### 2. Source Evidence (verify quotes & table headers in original SEC URL)

#### Model-Visible Source Quotes (the model sees this text/numbers)

**[model-visible source]** `Evidence ID: ev_case_imperial_aaer3485_t3_0`
- Document: AAER order / release — dated 2013-09-18
- SEC URL: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22800
- Where: page n/a
- Find via Ctrl+F: search the source for: “On September 18, 2013, the Securities and Exchange Commission…”
- Automated quote check: `verified_exact` (confirms substring exists; does NOT prove label!)
- Drafter note: release text (no summary heading)

> On September 18, 2013, the Securities and Exchange Commission charged a company in Evansville, Ind., and several executives and suppliers for posing to investors as a legitimate biodiesel production business while concealing the extensive illegal activity that accounted for 99 percent of its revenues.
> 
> According to the Commission's complaint, when Imperial Petroleum purchased Middletown, Ind.-based E-Biofuels LLC as a subsidiary in 2010, E-Biofuels' owners falsely represented that they were producing renewable fuel from raw agricultural products such as soybean oil and chicken fat. E-Biofuels received significant government incentives based on its biodiesel production representations. But E-Biofuels actually used middlemen to buy finished biodiesel and portrayed those purchases in fake invoices as the raw "feedstock" needed to produce biodiesel. E-Biofuels later sold the purchased biodiesel for as high as double the price it paid for it. When Imperial's CEO Jeffrey Wilson learned that E-Biofuels was not producing biodiesel from raw materials, he allowed the scheme to continue instead of taking corrective action. Imperial's annual revenue increased from $1 million to more than $100 million and its stock price soared as the company falsely told investors that E-Biofuels was in the business of environmentally friendly biodiesel production. Imperial's stock price plummeted to less than 10 cents per share after the scheme fell apart, resulting in a market loss of approximately $60 million.
> 
> The Commission's complaint filed in federal court in Indianapolis charges Imperial Petroleum and Wilson as well as three former owners of E-Biofuels â" brothers Craig and Chad Ducey of Fisher, Ind. and Brian Carmichael, who now lives in Bend, Oregon. The complaint also charges three New Jersey-based companies â" Caravan Trading LLC, Cima Green LLC, and CIMA Energy Group â" and their operators Joseph Furando and Evelyn Pattison (a/k/a Katirina Tracy) for acting as the middlemen in the scheme. They allegedly provided false and misleading documents to deceive government regulators and attract investors to Imperial.
> 
> In a separate action, the U.S. Attorney's Office for the Southern District of Indiana announced criminal charges.

#### Hidden Annotation / SEC Evidence (model does NOT see these)

_None._

### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)

- **Proposed Label:** `NARRATIVE_DISTORTION`
- **Proposed Explanation:** DRAFT: The company presented itself as a biodiesel producer while concealing that illegal activity generated nearly all of its revenues.
- **Known Ambiguities / Drafter Notes:** Possible alternative categories: REVENUE_TIMING | task_fit suggestion: boundary | Drafter noted alternatives: REVENUE_TIMING

### 4. Automated Audit Flags (deterministic checks — NOT a review)

- No automated warnings flagged.

### 5. What to Fill in `review_sheet_adjudication.csv`

- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?
- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?
- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?
- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.
- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.
- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.

