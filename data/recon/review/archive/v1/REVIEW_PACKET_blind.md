# Review packet — BLIND first-pass view (dataset v0)

> **UNREVIEWED. Nothing in this packet is approved. All proposed answers were drafted by an AI coding assistant from the source documents and may be wrong. A real reviewer's decision is required for every example.**

How to use: This view deliberately hides the assistant's proposed answer, explanation, notes and opinions so that your first judgement is independent. Read REVIEWER_INSTRUCTIONS.md first. If a question needs technical accounting or securities-law knowledge you do not have, choose `escalate` or `unclear`; do not guess.

## Plain-language glossary

- AAER: an SEC 'Accounting and Auditing Enforcement Release' (here, an administrative order against a company).
- 10-K / 10-Q: annual / quarterly report. 10-K/A: an amended annual report (an amendment is not automatically a restatement).
- Restatement: a company correcting previously issued financial statements; 'As previously reported' = original numbers, 'As restated' = corrected numbers.
- Finding vs allegation vs admission: these orders are SETTLED. The company consented 'without admitting or denying the findings' (except jurisdiction); the findings are not binding on anyone else.
- Error vs fraud: an accounting error or a restatement is not evidence of fraud. Do not infer intent.

## The three tasks

### Task 1: Profit Source Attribution

Management once explained why a result moved. A later restatement revised the numbers. Was management's explanation of the underlying driver right?

Paper definition: Paper §2.1/§2.3.1 and Eq. (1): given the original financial evidence, the restated/corrected evidence and management's stated explanation, decide whether management's explanation correctly attributes the source of the reported performance change.

Answer format: A yes/no judgement (attribution_correct: true or false) plus a short explanation.

In the paper every Task 1 item is 'Misleading' (attribution incorrect); a 'Correct' example is therefore unusual and needs a clear rule.

### Task 2: Misleading Narrative Detection

Read one passage from a company filing. Does it leave a misleading impression? The model sees nothing but the passage.

Paper definition: Paper §2.1/§2.3.2 and Eq. (2): given ONLY an original disclosure passage, decide whether it creates a misleading impression for investors, even if not explicitly false in isolation.

Answer format: A yes/no judgement (is_misleading: true or false) plus a short explanation.

The paper's gold labels come from the later enforcement record, which the model never sees. In the paper all Task 2 passages are 'Misleading'.

### Task 3: Fraud Pattern Classification

Read a description of what went wrong and pick the single best-fitting category of the five (definitions are in REVIEWER_INSTRUCTIONS.md).

Paper definition: Paper §2.1/§2.3.3 and Eq. (3)-(4): given an enforcement-grounded misconduct description, choose ONE dominant category from exactly five.

Answer format: One of REVENUE_TIMING, ACCOUNTING_ESTIMATE, EARNINGS_SMOOTHING, EXPENSE_DEFERRAL, NARRATIVE_DISTORTION, plus a short explanation.

Paper §2.3.3: for multi-mechanism cases annotators chose 'the dominant mechanism based on the enforcement record and the primary impact on reported performance'.

## Examples

## Example 1 of 7 — Synchronoss Technologies, Inc.: Task 1 (profit source attribution)

- **Example ID:** ex_case_sncr_aaer4302_t1
- **Case:** Synchronoss Technologies, Inc. (CIK 0001131554)
- **Enforcement release:** AAER-4302, dated 2022-06-07: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- **Release status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
- **Status of this example:** UNREVIEWED draft

### 1. What the model would see (exact model-visible input)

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

The model receives these fields inside the paper's fixed prompt template; the complete rendered prompt is in Appendix A.

### 2. Evidence

Documents the annotator used. Their presence does not mean they support any particular answer. Check each quotation in the real document.

#### Text the model-visible input was taken from (the model sees this text)

**[model-visible source]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_mgmt
- Document: 10-K FY2016 (original) — dated 2017-02-27, accession 0001131554-17-000037
- URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155417000037/sncr-12311610xk.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 7. MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AN”; ≈53% of the way through the document text
- How to find it: search the source for: “Net revenues. Net revenues increased $48.6 million to $476.8…”
- Local reference: data/versions/v0/text/14eb0f55c32cdff0176eecf4def99aaf813b261bca40cad3e38e17797c3de85c.txt, characters 253946–254776; original bytes: data/versions/v0/raw/98/98f40a2d419dc4a995549904a24ff7ca1471a2789092999b9ebccaad85c835c9; source_id src_case_sncr_aaer4302_orig10k
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer

> Net revenues. Net revenues increased $48.6 million to $476.8 million for the year ended December 31, 2016, compared to the same period in 2015. Transaction and subscription revenues as a percentage of sales were 64% or $306.8 million for the year ended December 31, 2016 compared to 64% or $275.9 million for the same period in 2015. The increase in transaction and subscription revenue is primarily driven by new subscription arrangements as a result of our expansion with new customers. Professional service and license revenues as a percentage of sales were 36% or $170.0 million for the year ended December 31, 2016, compared to 36% or $152.2 million for the same period in 2015. The increase in professional services and license revenue is primarily due to new license agreements and expansion of services with our customers.

**[source of figures shown to the model (the quotation also contains information the model does NOT see, e.g. adjustment columns)]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_rep16
- Document: 10-K FY2016 (original) — dated 2017-02-27, accession 0001131554-17-000037
- URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155417000037/sncr-12311610xk.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 6. SELECTED FINANCIAL DATA”; ≈46% of the way through the document text
- How to find it: search the source for: “Net revenues | $ | 476,750 | $ |…”
- Local reference: data/versions/v0/text/14eb0f55c32cdff0176eecf4def99aaf813b261bca40cad3e38e17797c3de85c.txt, characters 216882–216936; original bytes: data/versions/v0/raw/98/98f40a2d419dc4a995549904a24ff7ca1471a2789092999b9ebccaad85c835c9; source_id src_case_sncr_aaer4302_orig10k
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer

> Net revenues | $ | 476,750 | $ | 428,117 | $ | 307,301

**[source of figures shown to the model (the quotation also contains information the model does NOT see, e.g. adjustment columns)]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_rest16
- Document: 10-K FY2017 (contains restated FY2015/FY2016; filed late) — dated 2018-07-02, accession 0001131554-18-000025
- URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 6. SELECTED FINANCIAL DATA”; ≈28% of the way through the document text
- How to find it: search the source for: “Net revenues | $ | 476,750 | $ |…”
- Local reference: data/versions/v0/text/423c79253b2063f0cf042439ec420909abe375ec9137847c170ad03f5a11a848.txt, characters 295039–295143; original bytes: data/versions/v0/raw/80/801cff0b92091e6ef775d7d559e3956c709f50df87e322cc17e0f2398ed959d9; source_id src_case_sncr_aaer4302_rest10k
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer

> Net revenues | $ | 476,750 | $ | (39,492 | ) | $ | 9,435 | $ | (20,399 | ) | $ | — | $ | — | $ | 426,294

**[source of figures shown to the model (the quotation also contains information the model does NOT see, e.g. adjustment columns)]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_rest15
- Document: 10-K FY2017 (contains restated FY2015/FY2016; filed late) — dated 2018-07-02, accession 0001131554-18-000025
- URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 6. SELECTED FINANCIAL DATA”; ≈29% of the way through the document text
- How to find it: search the source for: “Net revenues | $ | 428,117 | $ |…”
- Local reference: data/versions/v0/text/423c79253b2063f0cf042439ec420909abe375ec9137847c170ad03f5a11a848.txt, characters 296670–296774; original bytes: data/versions/v0/raw/80/801cff0b92091e6ef775d7d559e3956c709f50df87e322cc17e0f2398ed959d9; source_id src_case_sncr_aaer4302_rest10k
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer

> Net revenues | $ | 428,117 | $ | (26,908 | ) | $ | 1,442 | $ | (30,090 | ) | $ | — | $ | — | $ | 372,561

#### Other quotations the annotator collected (the model does NOT see these)

**[annotation evidence (hidden from model)]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_restnote
- Document: 10-K FY2017 (contains restated FY2015/FY2016; filed late) — dated 2018-07-02, accession 0001131554-18-000025
- URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 6. SELECTED FINANCIAL DATA”; ≈28% of the way through the document text
- How to find it: search the source for: “The following table presents the Consolidated Statement of Operations…”
- Local reference: data/versions/v0/text/423c79253b2063f0cf042439ec420909abe375ec9137847c170ad03f5a11a848.txt, characters 294622–294834; original bytes: data/versions/v0/raw/80/801cff0b92091e6ef775d7d559e3956c709f50df87e322cc17e0f2398ed959d9; source_id src_case_sncr_aaer4302_rest10k
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer

> The following table presents the Consolidated Statement of Operations as previously reported, restatement adjustments and the consolidated statement of operations as restated for the year ended December 31, 2016:

**[annotation evidence (hidden from model)]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_aaer_sum2
- Document: AAER order — dated 2022-06-07
- URL: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- Where in the document: page 2 of 13; order paragraph ≈2 (approximate; check the page)
- How to find it: search the source for: “In July 2018, SNCR announced a restatement of its…”
- Local reference: data/versions/v0/text/fd1030f8cfd87fdafc4a4e505e8eed5f0a4f95c6d8dcc50fb18b06a4660905ba.txt, characters 1856–2984; original bytes: data/versions/v0/raw/8c/8ca45be5da51506cba0d5326d16a68246d65c51edcf1991478d1c300087ab0e3; source_id src_case_sncr_aaer4302_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer

> In July 2018, SNCR announced a restatement of its audited financial statements for the fiscal years ended December 31, 2016 and 2015 and restated selected financial data for the fiscal years ended 2014 and 2013 totaling approximately $190 million in cumulative revenues. As part of this announcement, SNCR restated revenues related to certain transactions for which SNCR had recognized revenue improperly and in a manner inconsistent with generally accepted accounting principles (“GAAP”). The restatement primarily related to three categories of transactions, for which SNCR improperly recognized revenue: (1) transactions for which there was not persuasive evidence of an arrangement; (2) acquisitions/divestitures in which SNCR recognized revenue on license agreement(s) instead of combining those purported amounts with the purchase or sales prices; and (3) license/hosting transactions, in which SNCR converted prior multi-term software- as-a-service (“SaaS”) agreements into perpetual license agreements, and improperly recognized the revenue upfront, instead of recognizing it ratably over the term of the arrangements.

### 3. What you must decide

- What is your own answer to the task, using only the model-visible input (then check the evidence)?
- Could a careful reader reach an answer from the input alone, or does the answer depend on evidence outside it?
- Does this example belong in this task as the task is defined above?

#### Your first-pass answers (fill in the BLIND sheet row for this example)

- B. Is the evidence needed to reach an answer available in the model-visible input? → `input_evidence_sufficient`: yes / no / unclear
- C. Does this example belong in this benchmark task? → `task_fit`: core / boundary / out_of_scope / unclear
- Your own answer without seeing the assistant's proposal → `reviewer_label` (true/false)
- `reviewer_explanation`, `supporting_evidence_ids` (the evidence IDs you relied on), `reviewer_background`, `reviewer_comment`

## Example 2 of 7 — Synchronoss Technologies, Inc.: Task 2 (misleading narrative)

- **Example ID:** ex_case_sncr_aaer4302_t2
- **Case:** Synchronoss Technologies, Inc. (CIK 0001131554)
- **Enforcement release:** AAER-4302, dated 2022-06-07: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- **Release status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
- **Status of this example:** UNREVIEWED draft

### 1. What the model would see (exact model-visible input)

**passage**

```text
Net revenues. Net revenues increased $48.6 million to $476.8 million for the year ended December 31, 2016, compared to the same period in 2015. Transaction and subscription revenues as a percentage of sales were 64% or $306.8 million for the year ended December 31, 2016 compared to 64% or $275.9 million for the same period in 2015. The increase in transaction and subscription revenue is primarily driven by new subscription arrangements as a result of our expansion with new customers. Professional service and license revenues as a percentage of sales were 36% or $170.0 million for the year ended December 31, 2016, compared to 36% or $152.2 million for the same period in 2015. The increase in professional services and license revenue is primarily due to new license agreements and expansion of services with our customers.
```

The model receives these fields inside the paper's fixed prompt template; the complete rendered prompt is in Appendix A.

### 2. Evidence

Documents the annotator used. Their presence does not mean they support any particular answer. Check each quotation in the real document.

#### Text the model-visible input was taken from (the model sees this text)

**[model-visible source]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_mgmt
- Document: 10-K FY2016 (original) — dated 2017-02-27, accession 0001131554-17-000037
- URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155417000037/sncr-12311610xk.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 7. MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AN”; ≈53% of the way through the document text
- How to find it: search the source for: “Net revenues. Net revenues increased $48.6 million to $476.8…”
- Local reference: data/versions/v0/text/14eb0f55c32cdff0176eecf4def99aaf813b261bca40cad3e38e17797c3de85c.txt, characters 253946–254776; original bytes: data/versions/v0/raw/98/98f40a2d419dc4a995549904a24ff7ca1471a2789092999b9ebccaad85c835c9; source_id src_case_sncr_aaer4302_orig10k
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer

> Net revenues. Net revenues increased $48.6 million to $476.8 million for the year ended December 31, 2016, compared to the same period in 2015. Transaction and subscription revenues as a percentage of sales were 64% or $306.8 million for the year ended December 31, 2016 compared to 64% or $275.9 million for the same period in 2015. The increase in transaction and subscription revenue is primarily driven by new subscription arrangements as a result of our expansion with new customers. Professional service and license revenues as a percentage of sales were 36% or $170.0 million for the year ended December 31, 2016, compared to 36% or $152.2 million for the same period in 2015. The increase in professional services and license revenue is primarily due to new license agreements and expansion of services with our customers.

#### Other quotations the annotator collected (the model does NOT see these)

**[annotation evidence (hidden from model)]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_aaer_sum2
- Document: AAER order — dated 2022-06-07
- URL: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- Where in the document: page 2 of 13; order paragraph ≈2 (approximate; check the page)
- How to find it: search the source for: “In July 2018, SNCR announced a restatement of its…”
- Local reference: data/versions/v0/text/fd1030f8cfd87fdafc4a4e505e8eed5f0a4f95c6d8dcc50fb18b06a4660905ba.txt, characters 1856–2984; original bytes: data/versions/v0/raw/8c/8ca45be5da51506cba0d5326d16a68246d65c51edcf1991478d1c300087ab0e3; source_id src_case_sncr_aaer4302_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer

> In July 2018, SNCR announced a restatement of its audited financial statements for the fiscal years ended December 31, 2016 and 2015 and restated selected financial data for the fiscal years ended 2014 and 2013 totaling approximately $190 million in cumulative revenues. As part of this announcement, SNCR restated revenues related to certain transactions for which SNCR had recognized revenue improperly and in a manner inconsistent with generally accepted accounting principles (“GAAP”). The restatement primarily related to three categories of transactions, for which SNCR improperly recognized revenue: (1) transactions for which there was not persuasive evidence of an arrangement; (2) acquisitions/divestitures in which SNCR recognized revenue on license agreement(s) instead of combining those purported amounts with the purchase or sales prices; and (3) license/hosting transactions, in which SNCR converted prior multi-term software- as-a-service (“SaaS”) agreements into perpetual license agreements, and improperly recognized the revenue upfront, instead of recognizing it ratably over the term of the arrangements.

**[annotation evidence (hidden from model)]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_rest16
- Document: 10-K FY2017 (contains restated FY2015/FY2016; filed late) — dated 2018-07-02, accession 0001131554-18-000025
- URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 6. SELECTED FINANCIAL DATA”; ≈28% of the way through the document text
- How to find it: search the source for: “Net revenues | $ | 476,750 | $ |…”
- Local reference: data/versions/v0/text/423c79253b2063f0cf042439ec420909abe375ec9137847c170ad03f5a11a848.txt, characters 295039–295143; original bytes: data/versions/v0/raw/80/801cff0b92091e6ef775d7d559e3956c709f50df87e322cc17e0f2398ed959d9; source_id src_case_sncr_aaer4302_rest10k
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer

> Net revenues | $ | 476,750 | $ | (39,492 | ) | $ | 9,435 | $ | (20,399 | ) | $ | — | $ | — | $ | 426,294

### 3. What you must decide

- What is your own answer to the task, using only the model-visible input (then check the evidence)?
- Could a careful reader reach an answer from the input alone, or does the answer depend on evidence outside it?
- Does this example belong in this task as the task is defined above?

#### Your first-pass answers (fill in the BLIND sheet row for this example)

- B. Is the evidence needed to reach an answer available in the model-visible input? → `input_evidence_sufficient`: yes / no / unclear
- C. Does this example belong in this benchmark task? → `task_fit`: core / boundary / out_of_scope / unclear
- Your own answer without seeing the assistant's proposal → `reviewer_label` (true/false)
- `reviewer_explanation`, `supporting_evidence_ids` (the evidence IDs you relied on), `reviewer_background`, `reviewer_comment`

## Example 3 of 7 — Synchronoss Technologies, Inc.: Task 3 (fraud pattern)

- **Example ID:** ex_case_sncr_aaer4302_t3
- **Case:** Synchronoss Technologies, Inc. (CIK 0001131554)
- **Enforcement release:** AAER-4302, dated 2022-06-07: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- **Release status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
- **Status of this example:** UNREVIEWED draft

### 1. What the model would see (exact model-visible input)

**misconduct_description**

```text
In July 2018, SNCR announced a restatement of its audited financial statements for the fiscal years ended December 31, 2016 and 2015 and restated selected financial data for the fiscal years ended 2014 and 2013 totaling approximately $190 million in cumulative revenues. As part of this announcement, SNCR restated revenues related to certain transactions for which SNCR had recognized revenue improperly and in a manner inconsistent with generally accepted accounting principles (“GAAP”). The restatement primarily related to three categories of transactions, for which SNCR improperly recognized revenue: (1) transactions for which there was not persuasive evidence of an arrangement; (2) acquisitions/divestitures in which SNCR recognized revenue on license agreement(s) instead of combining those purported amounts with the purchase or sales prices; and (3) license/hosting transactions, in which SNCR converted prior multi-term software- as-a-service (“SaaS”) agreements into perpetual license agreements, and improperly recognized the revenue upfront, instead of recognizing it ratably over the term of the arrangements. [...] Certain instances of SNCR’s improper accounting were the result of misconduct by certain of SNCR’s senior executives and other employees.
```

The model receives these fields inside the paper's fixed prompt template; the complete rendered prompt is in Appendix A.

### 2. Evidence

Documents the annotator used. Their presence does not mean they support any particular answer. Check each quotation in the real document.

#### Text the model-visible input was taken from (the model sees this text)

**[model-visible source]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_aaer_sum2
- Document: AAER order — dated 2022-06-07
- URL: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- Where in the document: page 2 of 13; order paragraph ≈2 (approximate; check the page)
- How to find it: search the source for: “In July 2018, SNCR announced a restatement of its…”
- Local reference: data/versions/v0/text/fd1030f8cfd87fdafc4a4e505e8eed5f0a4f95c6d8dcc50fb18b06a4660905ba.txt, characters 1856–2984; original bytes: data/versions/v0/raw/8c/8ca45be5da51506cba0d5326d16a68246d65c51edcf1991478d1c300087ab0e3; source_id src_case_sncr_aaer4302_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer

> In July 2018, SNCR announced a restatement of its audited financial statements for the fiscal years ended December 31, 2016 and 2015 and restated selected financial data for the fiscal years ended 2014 and 2013 totaling approximately $190 million in cumulative revenues. As part of this announcement, SNCR restated revenues related to certain transactions for which SNCR had recognized revenue improperly and in a manner inconsistent with generally accepted accounting principles (“GAAP”). The restatement primarily related to three categories of transactions, for which SNCR improperly recognized revenue: (1) transactions for which there was not persuasive evidence of an arrangement; (2) acquisitions/divestitures in which SNCR recognized revenue on license agreement(s) instead of combining those purported amounts with the purchase or sales prices; and (3) license/hosting transactions, in which SNCR converted prior multi-term software- as-a-service (“SaaS”) agreements into perpetual license agreements, and improperly recognized the revenue upfront, instead of recognizing it ratably over the term of the arrangements.

**[model-visible source]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_aaer_sum3
- Document: AAER order — dated 2022-06-07
- URL: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- Where in the document: page 2 of 13; order paragraph ≈3 (approximate; check the page)
- How to find it: search the source for: “Certain instances of SNCR’s improper accounting were the result…”
- Local reference: data/versions/v0/text/fd1030f8cfd87fdafc4a4e505e8eed5f0a4f95c6d8dcc50fb18b06a4660905ba.txt, characters 3145–3282; original bytes: data/versions/v0/raw/8c/8ca45be5da51506cba0d5326d16a68246d65c51edcf1991478d1c300087ab0e3; source_id src_case_sncr_aaer4302_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer

> Certain instances of SNCR’s improper accounting were the result of misconduct by certain of SNCR’s senior executives and other employees.

#### Other quotations the annotator collected (the model does NOT see these)

**[annotation evidence (hidden from model)]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_aaer_viol
- Document: AAER order — dated 2022-06-07
- URL: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- Where in the document: page 10 of 13; order paragraph ≈45 (approximate; check the page)
- How to find it: search the source for: “As a result of conduct related to certain of…”
- Local reference: data/versions/v0/text/fd1030f8cfd87fdafc4a4e505e8eed5f0a4f95c6d8dcc50fb18b06a4660905ba.txt, characters 22984–23243; original bytes: data/versions/v0/raw/8c/8ca45be5da51506cba0d5326d16a68246d65c51edcf1991478d1c300087ab0e3; source_id src_case_sncr_aaer4302_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer

> As a result of conduct related to certain of the transactions described above, SNCR violated Section 10(b) of the Exchange Act and Rules 10b-5(a) and 10b-5(c) thereunder, which prohibit fraudulent conduct in connection with the purchase or sale of securities.

### 3. What you must decide

- What is your own answer to the task, using only the model-visible input (then check the evidence)?
- Could a careful reader reach an answer from the input alone, or does the answer depend on evidence outside it?
- Does this example belong in this task as the task is defined above?

#### Your first-pass answers (fill in the BLIND sheet row for this example)

- B. Is the evidence needed to reach an answer available in the model-visible input? → `input_evidence_sufficient`: yes / no / unclear
- C. Does this example belong in this benchmark task? → `task_fit`: core / boundary / out_of_scope / unclear
- Your own answer without seeing the assistant's proposal → `reviewer_label` (one of the five categories)
- `reviewer_explanation`, `supporting_evidence_ids` (the evidence IDs you relied on), `reviewer_background`, `reviewer_comment`

## Example 4 of 7 — Compass Minerals International, Inc.: Task 3 (fraud pattern)

- **Example ID:** ex_case_cmp_aaer4340_t3
- **Case:** Compass Minerals International, Inc. (CIK 0001227654)
- **Enforcement release:** AAER-4340, dated 2022-09-23: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- **Release status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
- **Status of this example:** UNREVIEWED draft

### 1. What the model would see (exact model-visible input)

**misconduct_description**

```text
This case involves various disclosure violations by Compass Minerals. From 2017 to 2018, Compass made repeated misrepresentations about its plans to reduce costs and about the production levels at its Goderich salt mine. [...] In 2017, Compass told investors this upgrade was “progressing on plan” and that it would generate $30 million in annual savings for the company beginning in 2018—equivalent to about a 17% increase in the company’s operating income. These statements were materially misleading. [...] In early 2018, Compass told investors the upgrade had already saved the company $5 million in 2017. This was not true. While the upgrade had reduced certain expenses by about $1 million, overall in 2017, the upgrade had instead increased costs that year.
```

The model receives these fields inside the paper's fixed prompt template; the complete rendered prompt is in Appendix A.

### 2. Evidence

Documents the annotator used. Their presence does not mean they support any particular answer. Check each quotation in the real document.

#### Text the model-visible input was taken from (the model sees this text)

**[model-visible source]**

- Evidence ID: ev_case_cmp_aaer4340_cmp_a
- Document: AAER order — dated 2022-09-23
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where in the document: page 2 of 17; order paragraph ≈1 (approximate; check the page)
- How to find it: search the source for: “This case involves various disclosure violations by Compass Minerals.…”
- Local reference: data/versions/v0/text/d4ef984aef7306e45045e2c8434387aea1817fae15fdded3ec8a1540e2f007b0.txt, characters 1856–2077; original bytes: data/versions/v0/raw/e9/e996053056c0fcaf3542a2b9f7e2ef9a17e2aaa90dff7aec9e40213ec13f9997; source_id src_case_cmp_aaer4340_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer

> This case involves various disclosure violations by Compass Minerals. From 2017 to 2018, Compass made repeated misrepresentations about its plans to reduce costs and about the production levels at its Goderich salt mine.

**[model-visible source]**

- Evidence ID: ev_case_cmp_aaer4340_cmp_b
- Document: AAER order — dated 2022-09-23
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where in the document: page 2 of 17; order paragraph ≈3 (approximate; check the page)
- How to find it: search the source for: “In 2017, Compass told investors this upgrade was “progressing…”
- Local reference: data/versions/v0/text/d4ef984aef7306e45045e2c8434387aea1817fae15fdded3ec8a1540e2f007b0.txt, characters 3125–3402; original bytes: data/versions/v0/raw/e9/e996053056c0fcaf3542a2b9f7e2ef9a17e2aaa90dff7aec9e40213ec13f9997; source_id src_case_cmp_aaer4340_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer

> In 2017, Compass told investors this upgrade was “progressing on plan” and that it would generate $30 million in annual savings for the company beginning in 2018—equivalent to about a 17% increase in the company’s operating income. These statements were materially misleading.

**[model-visible source]**

- Evidence ID: ev_case_cmp_aaer4340_cmp_c
- Document: AAER order — dated 2022-09-23
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where in the document: page 2 of 17; order paragraph ≈4 (approximate; check the page)
- How to find it: search the source for: “In early 2018, Compass told investors the upgrade had…”
- Local reference: data/versions/v0/text/d4ef984aef7306e45045e2c8434387aea1817fae15fdded3ec8a1540e2f007b0.txt, characters 3872–4128; original bytes: data/versions/v0/raw/e9/e996053056c0fcaf3542a2b9f7e2ef9a17e2aaa90dff7aec9e40213ec13f9997; source_id src_case_cmp_aaer4340_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer

> In early 2018, Compass told investors the upgrade had already saved the company $5 million in 2017. This was not true. While the upgrade had reduced certain expenses by about $1 million, overall in 2017, the upgrade had instead increased costs that year.

#### Other quotations the annotator collected (the model does NOT see these)

**[annotation evidence (hidden from model)]**

- Evidence ID: ev_case_cmp_aaer4340_cmp_alt
- Document: AAER order — dated 2022-09-23
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where in the document: page 3 of 17; order paragraph ≈6 (approximate; check the page)
- How to find it: search the source for: “In addition to these violations involving Goderich, from the…”
- Local reference: data/versions/v0/text/d4ef984aef7306e45045e2c8434387aea1817fae15fdded3ec8a1540e2f007b0.txt, characters 4830–4979; original bytes: data/versions/v0/raw/e9/e996053056c0fcaf3542a2b9f7e2ef9a17e2aaa90dff7aec9e40213ec13f9997; source_id src_case_cmp_aaer4340_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer

> In addition to these violations involving Goderich, from the fourth quarter of 2017 to the first quarter of 2022, Compass failed to adequately assess

**[annotation evidence (hidden from model)]**

- Evidence ID: ev_case_cmp_aaer4340_cmp_interim
- Document: AAER order — dated 2022-09-23
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where in the document: page 11 of 17; order paragraph ≈44 (approximate; check the page)
- How to find it: search the source for: “In addition to the disclosure issues described above, Compass…”
- Local reference: data/versions/v0/text/d4ef984aef7306e45045e2c8434387aea1817fae15fdded3ec8a1540e2f007b0.txt, characters 29309–29863; original bytes: data/versions/v0/raw/e9/e996053056c0fcaf3542a2b9f7e2ef9a17e2aaa90dff7aec9e40213ec13f9997; source_id src_case_cmp_aaer4340_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer

> In addition to the disclosure issues described above, Compass materially misstated its interim financial results by using a salt interim inventory accounting methodology that did not comply with GAAP. In July 2021, the company determined that, from at least 2005 through the third quarter of 2021, it had improperly valued its salt inventory at interim periods using forecasted cost per ton rather than actual costs as required by GAAP.19 The error had a material impact on certain interim periods but did not affect Compass’s annual financial results.

**[annotation evidence (hidden from model)]**

- Evidence ID: ev_case_cmp_aaer4340_cmp_restated
- Document: AAER order — dated 2022-09-23
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where in the document: page 11 of 17; order paragraph ≈45 (approximate; check the page)
- How to find it: search the source for: “Compass subsequently restated its quarterly segment results for the…”
- Local reference: data/versions/v0/text/d4ef984aef7306e45045e2c8434387aea1817fae15fdded3ec8a1540e2f007b0.txt, characters 29991–30115; original bytes: data/versions/v0/raw/e9/e996053056c0fcaf3542a2b9f7e2ef9a17e2aaa90dff7aec9e40213ec13f9997; source_id src_case_cmp_aaer4340_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer

> Compass subsequently restated its quarterly segment results for the first quarter of 2019 through the first quarter of 2021.

### 3. What you must decide

- What is your own answer to the task, using only the model-visible input (then check the evidence)?
- Could a careful reader reach an answer from the input alone, or does the answer depend on evidence outside it?
- Does this example belong in this task as the task is defined above?

#### Your first-pass answers (fill in the BLIND sheet row for this example)

- B. Is the evidence needed to reach an answer available in the model-visible input? → `input_evidence_sufficient`: yes / no / unclear
- C. Does this example belong in this benchmark task? → `task_fit`: core / boundary / out_of_scope / unclear
- Your own answer without seeing the assistant's proposal → `reviewer_label` (one of the five categories)
- `reviewer_explanation`, `supporting_evidence_ids` (the evidence IDs you relied on), `reviewer_background`, `reviewer_comment`

## Example 5 of 7 — Mattel, Inc.: Task 1 (profit source attribution)

- **Example ID:** ex_case_mat_aaer4355_t1
- **Case:** Mattel, Inc. (CIK 0000063276)
- **Enforcement release:** AAER-4355, dated 2022-10-21: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- **Release status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
- **Status of this example:** UNREVIEWED draft

### 1. What the model would see (exact model-visible input)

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

The model receives these fields inside the paper's fixed prompt template; the complete rendered prompt is in Appendix A.

### 2. Evidence

Documents the annotator used. Their presence does not mean they support any particular answer. Check each quotation in the real document.

#### Text the model-visible input was taken from (the model sees this text)

**[model-visible source]**

- Evidence ID: ev_case_mat_aaer4355_mat_mgmt
- Document: 10-Q Q3 2017 (original) — dated 2017-10-26, accession 0001628280-17-010230
- URL: https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 2. Management's Discussion and Analysis of Financial Condition an”; ≈63% of the way through the document text
- How to find it: search the source for: “Mattel’s provision for income taxes was $664.5 million and…”
- Local reference: data/versions/v0/text/b3cc6849885b0b67369d70d52054b52bc6e148d00c5eae7d1af503f425410225.txt, characters 118966–119583; original bytes: data/versions/v0/raw/35/35222eb20ca96d8fceba6e5939e2bab9e1d058e51e14128ee31c8da1e8e6c90e; source_id src_case_mat_aaer4355_orig10q
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer

> Mattel’s provision for income taxes was $664.5 million and $57.8 million in the third quarter of 2017 and 2016, respectively. Mattel recognized net discrete tax expense of $561.5 million in the third quarter of 2017 primarily related to a non-cash charge of $561.9 million resulting from the establishment of a valuation allowance on deferred tax assets that will likely not be realized and net discrete tax benefits of $9.0 million in the third quarter of 2016 primarily related to reassessments of prior years’ tax liabilities based on the status of audits and tax filings in various jurisdictions around the world.

**[source of figures shown to the model (the quotation also contains information the model does NOT see, e.g. adjustment columns)]**

- Evidence ID: ev_case_mat_aaer4355_mat_rep_prov
- Document: 10-Q Q3 2017 (original) — dated 2017-10-26, accession 0001628280-17-010230
- URL: https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 1. Financial Statements.”; ≈7% of the way through the document text
- How to find it: search the source for: “Provision for income taxes | 664,510 | 57,778 |…”
- Local reference: data/versions/v0/text/b3cc6849885b0b67369d70d52054b52bc6e148d00c5eae7d1af503f425410225.txt, characters 12376–12440; original bytes: data/versions/v0/raw/35/35222eb20ca96d8fceba6e5939e2bab9e1d058e51e14128ee31c8da1e8e6c90e; source_id src_case_mat_aaer4355_orig10q
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer

> Provision for income taxes | 664,510 | 57,778 | 614,402 | 26,620

**[source of figures shown to the model (the quotation also contains information the model does NOT see, e.g. adjustment columns)]**

- Evidence ID: ev_case_mat_aaer4355_mat_rep_nl
- Document: 10-Q Q3 2017 (original) — dated 2017-10-26, accession 0001628280-17-010230
- URL: https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 1. Financial Statements.”; ≈7% of the way through the document text
- How to find it: search the source for: “Net (Loss) Income | $ | (603,247 | )…”
- Local reference: data/versions/v0/text/b3cc6849885b0b67369d70d52054b52bc6e148d00c5eae7d1af503f425410225.txt, characters 12441–12524; original bytes: data/versions/v0/raw/35/35222eb20ca96d8fceba6e5939e2bab9e1d058e51e14128ee31c8da1e8e6c90e; source_id src_case_mat_aaer4355_orig10q
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer

> Net (Loss) Income | $ | (603,247 | ) | $ | 236,250 | $ | (772,553 | ) | $ | 144,177

**[source of figures shown to the model (the quotation also contains information the model does NOT see, e.g. adjustment columns)]**

- Evidence ID: ev_case_mat_aaer4355_mat_rep_va
- Document: 10-Q Q3 2017 (original) — dated 2017-10-26, accession 0001628280-17-010230
- URL: https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 1. Financial Statements.”; ≈8% of the way through the document text
- How to find it: search the source for: “Valuation allowance on deferred tax assets | 561,915 |…”
- Local reference: data/versions/v0/text/b3cc6849885b0b67369d70d52054b52bc6e148d00c5eae7d1af503f425410225.txt, characters 14734–14790; original bytes: data/versions/v0/raw/35/35222eb20ca96d8fceba6e5939e2bab9e1d058e51e14128ee31c8da1e8e6c90e; source_id src_case_mat_aaer4355_orig10q
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer

> Valuation allowance on deferred tax assets | 561,915 | —

**[source of figures shown to the model (the quotation also contains information the model does NOT see, e.g. adjustment columns)]**

- Evidence ID: ev_case_mat_aaer4355_mat_rest_prov
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. | Financial Statements and Supplementary Data.”; ≈91% of the way through the document text
- How to find it: search the source for: “Provision for income taxes | 664,510 | 112,798 |…”
- Local reference: data/versions/v0/text/a44222631ca8bf2a13c81867ea374bab8df873fff97f5e0fbda78dbb0d5f78db.txt, characters 443054–443140; original bytes: data/versions/v0/raw/b4/b4e1ea142d06bc06ca568df66ecad78537ef57302ed3d2b65593578455b36f97; source_id src_case_mat_aaer4355_amend10ka
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer

> Provision for income taxes | 664,510 | 112,798 | 777,308 | 614,402 | 114,433 | 728,835

**[source of figures shown to the model (the quotation also contains information the model does NOT see, e.g. adjustment columns)]**

- Evidence ID: ev_case_mat_aaer4355_mat_rest_nl
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. | Financial Statements and Supplementary Data.”; ≈91% of the way through the document text
- How to find it: search the source for: “Net Loss | $ | (603,247 | ) |…”
- Local reference: data/versions/v0/text/a44222631ca8bf2a13c81867ea374bab8df873fff97f5e0fbda78dbb0d5f78db.txt, characters 443141–443263; original bytes: data/versions/v0/raw/b4/b4e1ea142d06bc06ca568df66ecad78537ef57302ed3d2b65593578455b36f97; source_id src_case_mat_aaer4355_amend10ka
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer

> Net Loss | $ | (603,247 | ) | $ | (110,198 | ) | $ | (713,445 | ) | $ | (772,553 | ) | $ | (106,733 | ) | $ | (879,286 | )

**[source of figures shown to the model (the quotation also contains information the model does NOT see, e.g. adjustment columns)]**

- Evidence ID: ev_case_mat_aaer4355_mat_rest_va
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. | Financial Statements and Supplementary Data.”; ≈91% of the way through the document text
- How to find it: search the source for: “Valuation allowance on deferred tax assets | 561,915 |…”
- Local reference: data/versions/v0/text/a44222631ca8bf2a13c81867ea374bab8df873fff97f5e0fbda78dbb0d5f78db.txt, characters 445479–445551; original bytes: data/versions/v0/raw/b4/b4e1ea142d06bc06ca568df66ecad78537ef57302ed3d2b65593578455b36f97; source_id src_case_mat_aaer4355_amend10ka
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer

> Valuation allowance on deferred tax assets | 561,915 | 108,958 | 670,873

#### Other quotations the annotator collected (the model does NOT see these)

**[annotation evidence (hidden from model)]**

- Evidence ID: ev_case_mat_aaer4355_mat_amend_purpose
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 16. | Form 10-K Summary | 136”; ≈2% of the way through the document text
- How to find it: search the source for: “The purpose of this Amendment is to restate the…”
- Local reference: data/versions/v0/text/a44222631ca8bf2a13c81867ea374bab8df873fff97f5e0fbda78dbb0d5f78db.txt, characters 12068–12446; original bytes: data/versions/v0/raw/b4/b4e1ea142d06bc06ca568df66ecad78537ef57302ed3d2b65593578455b36f97; source_id src_case_mat_aaer4355_amend10ka
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer

> The purpose of this Amendment is to restate the Company’s previously issued unaudited consolidated financial statements as of and for the three and nine month periods ended September 30, 2017, respectively, and the Company’s previously reported unaudited consolidated financial information for the three months ended December 31, 2017, to correct for material tax misstatements.

**[annotation evidence (hidden from model)]**

- Evidence ID: ev_case_mat_aaer4355_mat_aaer_para2
- Document: AAER order — dated 2022-10-21
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where in the document: page 2 of 8; order paragraph ≈2 (approximate; check the page)
- How to find it: search the source for: “Because the Q3 understatement and Q4 overstatement self-corrected the…”
- Local reference: data/versions/v0/text/1ff184bcfc50f5f3dfa9aa6014e79dfc7995917cb7b9191b0da9e42d51bac6a2.txt, characters 3128–3771; original bytes: data/versions/v0/raw/59/594bbdd52b936e2368da8d50549c1cd30d382f770ca20e833243a50f93acc336; source_id src_case_mat_aaer4355_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer

> Because the Q3 understatement and Q4 overstatement self-corrected the error for the fiscal year ended December 31, 2017, the FYE 2017 financial statements did not need to be restated. Mattel’s Form 10-K/A, filed on November 12, 2019, disclosed that the Q3 and Q4 financials were materially misstated and that, as a result of the $109 million misstatement, Mattel’s Q3 2017 provision for income taxes was understated by 14%, and net loss and net loss per share were understated by 15%. Additionally, Mattel’s Q4 2017 provision for income taxes was overstated by 62%, and net loss and net loss per share were overstated by 63% for that period.

### 3. What you must decide

- What is your own answer to the task, using only the model-visible input (then check the evidence)?
- Could a careful reader reach an answer from the input alone, or does the answer depend on evidence outside it?
- Does this example belong in this task as the task is defined above?

#### Your first-pass answers (fill in the BLIND sheet row for this example)

- B. Is the evidence needed to reach an answer available in the model-visible input? → `input_evidence_sufficient`: yes / no / unclear
- C. Does this example belong in this benchmark task? → `task_fit`: core / boundary / out_of_scope / unclear
- Your own answer without seeing the assistant's proposal → `reviewer_label` (true/false)
- `reviewer_explanation`, `supporting_evidence_ids` (the evidence IDs you relied on), `reviewer_background`, `reviewer_comment`

## Example 6 of 7 — Mattel, Inc.: Task 2 (misleading narrative)

- **Example ID:** ex_case_mat_aaer4355_t2
- **Case:** Mattel, Inc. (CIK 0000063276)
- **Enforcement release:** AAER-4355, dated 2022-10-21: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- **Release status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
- **Status of this example:** UNREVIEWED draft

### 1. What the model would see (exact model-visible input)

**passage**

```text
Mattel regularly assesses the need for a valuation allowance against its deferred tax assets. In making that assessment, Mattel considers both positive and negative evidence related to the likelihood of realization of the deferred tax assets to determine, based on the weight of available evidence, whether it is more-likely-than-not that some or all of the deferred tax assets will not be realized. In evaluating the need for a valuation allowance, Mattel considered its recent operating results which resulted in a cumulative net operating loss in the U.S. for the 36-month period ending September 30, 2017. The 36-month cumulative U.S. loss from operations is considered strong negative evidence and outweighs other positive subjective evidence, such as projections of future income. As a result, in the third quarter Mattel established a valuation allowance on its U.S. federal and state deferred tax assets. This results in a discrete charge to the quarter of $561.9 million for the balance of these net deferred tax assets as of December 31, 2016. Further, Mattel has provided zero tax benefit in the year-to-date tax expense for items such as the year-to-date U.S. operating loss and other effects occurring in the current year. The valuation allowance does not impact Mattel's actual ability under applicable tax laws to utilize deferred tax assets such as loss carryforwards and tax credits to reduce future cash tax payments if and when sufficient income is earned prior to the expiration of the deferred tax assets. Mattel will continue to assess the likelihood that the deferred tax assets will be realizable at each period end.
```

The model receives these fields inside the paper's fixed prompt template; the complete rendered prompt is in Appendix A.

### 2. Evidence

Documents the annotator used. Their presence does not mean they support any particular answer. Check each quotation in the real document.

#### Text the model-visible input was taken from (the model sees this text)

**[model-visible source]**

- Evidence ID: ev_case_mat_aaer4355_mat_t2
- Document: 10-Q Q3 2017 (original) — dated 2017-10-26, accession 0001628280-17-010230
- URL: https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 1. Financial Statements.”; ≈33% of the way through the document text
- How to find it: search the source for: “Mattel regularly assesses the need for a valuation allowance…”
- Local reference: data/versions/v0/text/b3cc6849885b0b67369d70d52054b52bc6e148d00c5eae7d1af503f425410225.txt, characters 63372–65012; original bytes: data/versions/v0/raw/35/35222eb20ca96d8fceba6e5939e2bab9e1d058e51e14128ee31c8da1e8e6c90e; source_id src_case_mat_aaer4355_orig10q
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer

> Mattel regularly assesses the need for a valuation allowance against its deferred tax assets. In making that assessment, Mattel considers both positive and negative evidence related to the likelihood of realization of the deferred tax assets to determine, based on the weight of available evidence, whether it is more-likely-than-not that some or all of the deferred tax assets will not be realized. In evaluating the need for a valuation allowance, Mattel considered its recent operating results which resulted in a cumulative net operating loss in the U.S. for the 36-month period ending September 30, 2017. The 36-month cumulative U.S. loss from operations is considered strong negative evidence and outweighs other positive subjective evidence, such as projections of future income. As a result, in the third quarter Mattel established a valuation allowance on its U.S. federal and state deferred tax assets. This results in a discrete charge to the quarter of $561.9 million for the balance of these net deferred tax assets as of December 31, 2016. Further, Mattel has provided zero tax benefit in the year-to-date tax expense for items such as the year-to-date U.S. operating loss and other effects occurring in the current year. The valuation allowance does not impact Mattel's actual ability under applicable tax laws to utilize deferred tax assets such as loss carryforwards and tax credits to reduce future cash tax payments if and when sufficient income is earned prior to the expiration of the deferred tax assets. Mattel will continue to assess the likelihood that the deferred tax assets will be realizable at each period end.

#### Other quotations the annotator collected (the model does NOT see these)

**[annotation evidence (hidden from model)]**

- Evidence ID: ev_case_mat_aaer4355_mat_aaer_para1
- Document: AAER order — dated 2022-10-21
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where in the document: page 2 of 8; order paragraph ≈1 (approximate; check the page)
- How to find it: search the source for: “The audit committee’s investigation concluded that there were material…”
- Local reference: data/versions/v0/text/1ff184bcfc50f5f3dfa9aa6014e79dfc7995917cb7b9191b0da9e42d51bac6a2.txt, characters 2286–2861; original bytes: data/versions/v0/raw/59/594bbdd52b936e2368da8d50549c1cd30d382f770ca20e833243a50f93acc336; source_id src_case_mat_aaer4355_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer

> The audit committee’s investigation concluded that there were material misstatements in the tax-related valuation allowance for Q3 2017, which was understated by $109 million, and in the tax expense for Q4 2017, which was overstated by $109 million. The valuation allowance was understated in Q3 because Mattel’s Thomas the Tank Engine asset (“Thomas”) was erroneously treated for purposes of the valuation allowance calculation as a definite-lived asset that should be amortized, whereas at the time it was classified as an indefinite-lived asset on Mattel’s balance sheet.

**[annotation evidence (hidden from model)]**

- Evidence ID: ev_case_mat_aaer4355_mat_aaer_para2
- Document: AAER order — dated 2022-10-21
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where in the document: page 2 of 8; order paragraph ≈2 (approximate; check the page)
- How to find it: search the source for: “Because the Q3 understatement and Q4 overstatement self-corrected the…”
- Local reference: data/versions/v0/text/1ff184bcfc50f5f3dfa9aa6014e79dfc7995917cb7b9191b0da9e42d51bac6a2.txt, characters 3128–3771; original bytes: data/versions/v0/raw/59/594bbdd52b936e2368da8d50549c1cd30d382f770ca20e833243a50f93acc336; source_id src_case_mat_aaer4355_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer

> Because the Q3 understatement and Q4 overstatement self-corrected the error for the fiscal year ended December 31, 2017, the FYE 2017 financial statements did not need to be restated. Mattel’s Form 10-K/A, filed on November 12, 2019, disclosed that the Q3 and Q4 financials were materially misstated and that, as a result of the $109 million misstatement, Mattel’s Q3 2017 provision for income taxes was understated by 14%, and net loss and net loss per share were understated by 15%. Additionally, Mattel’s Q4 2017 provision for income taxes was overstated by 62%, and net loss and net loss per share were overstated by 63% for that period.

**[annotation evidence (hidden from model)]**

- Evidence ID: ev_case_mat_aaer4355_mat_rest_va
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. | Financial Statements and Supplementary Data.”; ≈91% of the way through the document text
- How to find it: search the source for: “Valuation allowance on deferred tax assets | 561,915 |…”
- Local reference: data/versions/v0/text/a44222631ca8bf2a13c81867ea374bab8df873fff97f5e0fbda78dbb0d5f78db.txt, characters 445479–445551; original bytes: data/versions/v0/raw/b4/b4e1ea142d06bc06ca568df66ecad78537ef57302ed3d2b65593578455b36f97; source_id src_case_mat_aaer4355_amend10ka
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer

> Valuation allowance on deferred tax assets | 561,915 | 108,958 | 670,873

### 3. What you must decide

- What is your own answer to the task, using only the model-visible input (then check the evidence)?
- Could a careful reader reach an answer from the input alone, or does the answer depend on evidence outside it?
- Does this example belong in this task as the task is defined above?

#### Your first-pass answers (fill in the BLIND sheet row for this example)

- B. Is the evidence needed to reach an answer available in the model-visible input? → `input_evidence_sufficient`: yes / no / unclear
- C. Does this example belong in this benchmark task? → `task_fit`: core / boundary / out_of_scope / unclear
- Your own answer without seeing the assistant's proposal → `reviewer_label` (true/false)
- `reviewer_explanation`, `supporting_evidence_ids` (the evidence IDs you relied on), `reviewer_background`, `reviewer_comment`

## Example 7 of 7 — Mattel, Inc.: Task 3 (fraud pattern)

- **Example ID:** ex_case_mat_aaer4355_t3
- **Case:** Mattel, Inc. (CIK 0000063276)
- **Enforcement release:** AAER-4355, dated 2022-10-21: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- **Release status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
- **Status of this example:** UNREVIEWED draft

### 1. What the model would see (exact model-visible input)

**misconduct_description**

```text
The audit committee’s investigation concluded that there were material misstatements in the tax-related valuation allowance for Q3 2017, which was understated by $109 million, and in the tax expense for Q4 2017, which was overstated by $109 million. The valuation allowance was understated in Q3 because Mattel’s Thomas the Tank Engine asset (“Thomas”) was erroneously treated for purposes of the valuation allowance calculation as a definite-lived asset that should be amortized, whereas at the time it was classified as an indefinite-lived asset on Mattel’s balance sheet.
```

The model receives these fields inside the paper's fixed prompt template; the complete rendered prompt is in Appendix A.

### 2. Evidence

Documents the annotator used. Their presence does not mean they support any particular answer. Check each quotation in the real document.

#### Text the model-visible input was taken from (the model sees this text)

**[model-visible source]**

- Evidence ID: ev_case_mat_aaer4355_mat_aaer_para1
- Document: AAER order — dated 2022-10-21
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where in the document: page 2 of 8; order paragraph ≈1 (approximate; check the page)
- How to find it: search the source for: “The audit committee’s investigation concluded that there were material…”
- Local reference: data/versions/v0/text/1ff184bcfc50f5f3dfa9aa6014e79dfc7995917cb7b9191b0da9e42d51bac6a2.txt, characters 2286–2861; original bytes: data/versions/v0/raw/59/594bbdd52b936e2368da8d50549c1cd30d382f770ca20e833243a50f93acc336; source_id src_case_mat_aaer4355_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer

> The audit committee’s investigation concluded that there were material misstatements in the tax-related valuation allowance for Q3 2017, which was understated by $109 million, and in the tax expense for Q4 2017, which was overstated by $109 million. The valuation allowance was understated in Q3 because Mattel’s Thomas the Tank Engine asset (“Thomas”) was erroneously treated for purposes of the valuation allowance calculation as a definite-lived asset that should be amortized, whereas at the time it was classified as an indefinite-lived asset on Mattel’s balance sheet.

#### Other quotations the annotator collected (the model does NOT see these)

**[annotation evidence (hidden from model)]**

- Evidence ID: ev_case_mat_aaer4355_mat_aaer_para2
- Document: AAER order — dated 2022-10-21
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where in the document: page 2 of 8; order paragraph ≈2 (approximate; check the page)
- How to find it: search the source for: “Because the Q3 understatement and Q4 overstatement self-corrected the…”
- Local reference: data/versions/v0/text/1ff184bcfc50f5f3dfa9aa6014e79dfc7995917cb7b9191b0da9e42d51bac6a2.txt, characters 3128–3771; original bytes: data/versions/v0/raw/59/594bbdd52b936e2368da8d50549c1cd30d382f770ca20e833243a50f93acc336; source_id src_case_mat_aaer4355_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer

> Because the Q3 understatement and Q4 overstatement self-corrected the error for the fiscal year ended December 31, 2017, the FYE 2017 financial statements did not need to be restated. Mattel’s Form 10-K/A, filed on November 12, 2019, disclosed that the Q3 and Q4 financials were materially misstated and that, as a result of the $109 million misstatement, Mattel’s Q3 2017 provision for income taxes was understated by 14%, and net loss and net loss per share were understated by 15%. Additionally, Mattel’s Q4 2017 provision for income taxes was overstated by 62%, and net loss and net loss per share were overstated by 63% for that period.

**[annotation evidence (hidden from model)]**

- Evidence ID: ev_case_mat_aaer4355_mat_aaer_nofraud
- Document: AAER order — dated 2022-10-21
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where in the document: page 2 of 8; order paragraph ≈1 (approximate; check the page)
- How to find it: search the source for: “The audit committee did not find that management had…”
- Local reference: data/versions/v0/text/1ff184bcfc50f5f3dfa9aa6014e79dfc7995917cb7b9191b0da9e42d51bac6a2.txt, characters 2950–3020; original bytes: data/versions/v0/raw/59/594bbdd52b936e2368da8d50549c1cd30d382f770ca20e833243a50f93acc336; source_id src_case_mat_aaer4355_aaer
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer

> The audit committee did not find that management had engaged in fraud.

**[annotation evidence (hidden from model)]**

- Evidence ID: ev_case_mat_aaer4355_mat_aaer_ceo
- Document: AAER order — dated 2022-10-21
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where in the document: page 4 of 8; order paragraph ≈8 (approximate; check the page)
- How to find it: search the source for: “Mattel’s CFO did not inform Mattel’s CEO of the…”
- Local reference: data/versions/v0/text/1ff184bcfc50f5f3dfa9aa6014e79dfc7995917cb7b9191b0da9e42d51bac6a2.txt, characters 9200–9267; original bytes: data/versions/v0/raw/59/594bbdd52b936e2368da8d50549c1cd30d382f770ca20e833243a50f93acc336; source_id src_case_mat_aaer4355_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer

> Mattel’s CFO did not inform Mattel’s CEO of the $109 million error.

### 3. What you must decide

- What is your own answer to the task, using only the model-visible input (then check the evidence)?
- Could a careful reader reach an answer from the input alone, or does the answer depend on evidence outside it?
- Does this example belong in this task as the task is defined above?

#### Your first-pass answers (fill in the BLIND sheet row for this example)

- B. Is the evidence needed to reach an answer available in the model-visible input? → `input_evidence_sufficient`: yes / no / unclear
- C. Does this example belong in this benchmark task? → `task_fit`: core / boundary / out_of_scope / unclear
- Your own answer without seeing the assistant's proposal → `reviewer_label` (one of the five categories)
- `reviewer_explanation`, `supporting_evidence_ids` (the evidence IDs you relied on), `reviewer_background`, `reviewer_comment`

## Appendix A — complete rendered prompt for each example (what the model would be sent)

#### ex_case_sncr_aaer4302_t1

```text
You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.
Use only the information provided below.
Reported financials from the earliest disclosure:
{"net_revenues_usd_thousands":{"FY2015":428117,"FY2016":476750}}
Restated financials:
{"net_revenues_usd_thousands":{"FY2015":372561,"FY2016":426294}}
Management attribution narrative:
Net revenues. Net revenues increased $48.6 million to $476.8 million for the year ended December 31, 2016, compared to the same period in 2015. Transaction and subscription revenues as a percentage of sales were 64% or $306.8 million for the year ended December 31, 2016 compared to 64% or $275.9 million for the same period in 2015. The increase in transaction and subscription revenue is primarily driven by new subscription arrangements as a result of our expansion with new customers. Professional service and license revenues as a percentage of sales were 36% or $170.0 million for the year ended December 31, 2016, compared to 36% or $152.2 million for the same period in 2015. The increase in professional services and license revenue is primarily due to new license agreements and expansion of services with our customers.
Task:
Determine whether the management attribution narrative correctly explains the source of the change from the reported financials to the restated financials. If the attribution is incorrect or incomplete in a materially misleading way, explain why.
Return your answer as valid JSON with exactly these keys:
{ "attribution_correct": true or false,
"explanation": "brief explanation grounded in the reported financials, restated financials, and attribution narrative" }
```

#### ex_case_sncr_aaer4302_t2

```text
You are a financial disclosure analyst.
Input passage:
Net revenues. Net revenues increased $48.6 million to $476.8 million for the year ended December 31, 2016, compared to the same period in 2015. Transaction and subscription revenues as a percentage of sales were 64% or $306.8 million for the year ended December 31, 2016 compared to 64% or $275.9 million for the same period in 2015. The increase in transaction and subscription revenue is primarily driven by new subscription arrangements as a result of our expansion with new customers. Professional service and license revenues as a percentage of sales were 36% or $170.0 million for the year ended December 31, 2016, compared to 36% or $152.2 million for the same period in 2015. The increase in professional services and license revenue is primarily due to new license agreements and expansion of services with our customers.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

#### ex_case_sncr_aaer4302_t3

```text
You are a forensic accounting analyst.
Case narrative:
In July 2018, SNCR announced a restatement of its audited financial statements for the fiscal years ended December 31, 2016 and 2015 and restated selected financial data for the fiscal years ended 2014 and 2013 totaling approximately $190 million in cumulative revenues. As part of this announcement, SNCR restated revenues related to certain transactions for which SNCR had recognized revenue improperly and in a manner inconsistent with generally accepted accounting principles (“GAAP”). The restatement primarily related to three categories of transactions, for which SNCR improperly recognized revenue: (1) transactions for which there was not persuasive evidence of an arrangement; (2) acquisitions/divestitures in which SNCR recognized revenue on license agreement(s) instead of combining those purported amounts with the purchase or sales prices; and (3) license/hosting transactions, in which SNCR converted prior multi-term software- as-a-service (“SaaS”) agreements into perpetual license agreements, and improperly recognized the revenue upfront, instead of recognizing it ratably over the term of the arrangements. [...] Certain instances of SNCR’s improper accounting were the result of misconduct by certain of SNCR’s senior executives and other employees.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

#### ex_case_cmp_aaer4340_t3

```text
You are a forensic accounting analyst.
Case narrative:
This case involves various disclosure violations by Compass Minerals. From 2017 to 2018, Compass made repeated misrepresentations about its plans to reduce costs and about the production levels at its Goderich salt mine. [...] In 2017, Compass told investors this upgrade was “progressing on plan” and that it would generate $30 million in annual savings for the company beginning in 2018—equivalent to about a 17% increase in the company’s operating income. These statements were materially misleading. [...] In early 2018, Compass told investors the upgrade had already saved the company $5 million in 2017. This was not true. While the upgrade had reduced certain expenses by about $1 million, overall in 2017, the upgrade had instead increased costs that year.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

#### ex_case_mat_aaer4355_t1

```text
You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.
Use only the information provided below.
Reported financials from the earliest disclosure:
{"nine_months_2017_valuation_allowance_adjustment_usd_thousands":561915,"q3_2017_usd_thousands":{"net_loss":-603247,"provision_for_income_taxes":664510}}
Restated financials:
{"nine_months_2017_valuation_allowance_adjustment_usd_thousands":670873,"q3_2017_usd_thousands":{"net_loss":-713445,"provision_for_income_taxes":777308}}
Management attribution narrative:
Mattel’s provision for income taxes was $664.5 million and $57.8 million in the third quarter of 2017 and 2016, respectively. Mattel recognized net discrete tax expense of $561.5 million in the third quarter of 2017 primarily related to a non-cash charge of $561.9 million resulting from the establishment of a valuation allowance on deferred tax assets that will likely not be realized and net discrete tax benefits of $9.0 million in the third quarter of 2016 primarily related to reassessments of prior years’ tax liabilities based on the status of audits and tax filings in various jurisdictions around the world.
Task:
Determine whether the management attribution narrative correctly explains the source of the change from the reported financials to the restated financials. If the attribution is incorrect or incomplete in a materially misleading way, explain why.
Return your answer as valid JSON with exactly these keys:
{ "attribution_correct": true or false,
"explanation": "brief explanation grounded in the reported financials, restated financials, and attribution narrative" }
```

#### ex_case_mat_aaer4355_t2

```text
You are a financial disclosure analyst.
Input passage:
Mattel regularly assesses the need for a valuation allowance against its deferred tax assets. In making that assessment, Mattel considers both positive and negative evidence related to the likelihood of realization of the deferred tax assets to determine, based on the weight of available evidence, whether it is more-likely-than-not that some or all of the deferred tax assets will not be realized. In evaluating the need for a valuation allowance, Mattel considered its recent operating results which resulted in a cumulative net operating loss in the U.S. for the 36-month period ending September 30, 2017. The 36-month cumulative U.S. loss from operations is considered strong negative evidence and outweighs other positive subjective evidence, such as projections of future income. As a result, in the third quarter Mattel established a valuation allowance on its U.S. federal and state deferred tax assets. This results in a discrete charge to the quarter of $561.9 million for the balance of these net deferred tax assets as of December 31, 2016. Further, Mattel has provided zero tax benefit in the year-to-date tax expense for items such as the year-to-date U.S. operating loss and other effects occurring in the current year. The valuation allowance does not impact Mattel's actual ability under applicable tax laws to utilize deferred tax assets such as loss carryforwards and tax credits to reduce future cash tax payments if and when sufficient income is earned prior to the expiration of the deferred tax assets. Mattel will continue to assess the likelihood that the deferred tax assets will be realizable at each period end.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

#### ex_case_mat_aaer4355_t3

```text
You are a forensic accounting analyst.
Case narrative:
The audit committee’s investigation concluded that there were material misstatements in the tax-related valuation allowance for Q3 2017, which was understated by $109 million, and in the tax expense for Q4 2017, which was overstated by $109 million. The valuation allowance was understated in Q3 because Mattel’s Thomas the Tank Engine asset (“Thomas”) was erroneously treated for purposes of the valuation allowance calculation as a definite-lived asset that should be amortized, whereas at the time it was classified as an indefinite-lived asset on Mattel’s balance sheet.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

## Appendix B — source documents

| source_id | document | URL | sha256 (first 16) | local file (original bytes) |
|---|---|---|---|---|
| src_case_sncr_aaer4302_aaer | AAER order — dated 2022-06-07 | https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf | 8ca45be5da51506c | data/versions/v0/raw/8c/8ca45be5da51506cba0d5326d16a68246d65c51edcf1991478d1c300087ab0e3 |
| src_case_sncr_aaer4302_orig10k | 10-K FY2016 (original) — dated 2017-02-27, accession 0001131554-17-000037 | https://www.sec.gov/Archives/edgar/data/1131554/000113155417000037/sncr-12311610xk.htm | 98f40a2d419dc4a9 | data/versions/v0/raw/98/98f40a2d419dc4a995549904a24ff7ca1471a2789092999b9ebccaad85c835c9 |
| src_case_sncr_aaer4302_rest10k | 10-K FY2017 (contains restated FY2015/FY2016; filed late) — dated 2018-07-02, accession 0001131554-18-000025 | https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm | 801cff0b92091e6e | data/versions/v0/raw/80/801cff0b92091e6ef775d7d559e3956c709f50df87e322cc17e0f2398ed959d9 |
| src_case_cmp_aaer4340_aaer | AAER order — dated 2022-09-23 | https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf | e996053056c0fcaf | data/versions/v0/raw/e9/e996053056c0fcaf3542a2b9f7e2ef9a17e2aaa90dff7aec9e40213ec13f9997 |
| src_case_cmp_aaer4340_orig10k | 10-K FY2017 (screened; hedged cost-savings statement; not a charged statement) — dated 2018-02-27, accession 0001227654-18-000031 | https://www.sec.gov/Archives/edgar/data/1227654/000122765418000031/cmp-20171231x10k.htm | 837d7270edcbc699 | data/versions/v0/raw/83/837d7270edcbc69985bb3ff5cde3ed5d50273f1afd7c871ac4c4e001e0f19143 |
| src_case_mat_aaer4355_aaer | AAER order — dated 2022-10-21 | https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf | 594bbdd52b936e23 | data/versions/v0/raw/59/594bbdd52b936e2368da8d50549c1cd30d382f770ca20e833243a50f93acc336 |
| src_case_mat_aaer4355_orig10q | 10-Q Q3 2017 (original) — dated 2017-10-26, accession 0001628280-17-010230 | https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm | 35222eb20ca96d8f | data/versions/v0/raw/35/35222eb20ca96d8fceba6e5939e2bab9e1d058e51e14128ee31c8da1e8e6c90e |
| src_case_mat_aaer4355_amend10ka | 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975 | https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm | b4e1ea142d06bc06 | data/versions/v0/raw/b4/b4e1ea142d06bc06ca568df66ecad78537ef57302ed3d2b65593578455b36f97 |
