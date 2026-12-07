# Review packet — ADJUDICATION view (dataset v0)

> **UNREVIEWED. Nothing in this packet is approved. All proposed answers were drafted by an AI coding assistant from the source documents and may be wrong. A real reviewer's decision is required for every example.**

How to use: Pass 1 (blind) comes first; this view shows the assistant's proposal and notes and is for pass 2, after you have done your own blind pass. Read REVIEWER_INSTRUCTIONS.md first. If a question needs technical accounting or securities-law knowledge you do not have, choose `escalate` or `unclear`; do not guess.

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

## Example 1 of 10 — Synchronoss Technologies, Inc.: Task 1 (profit source attribution)

- **Example ID:** ex_case_sncr_aaer4302_t1
- **Case:** Synchronoss Technologies, Inc. (CIK 0001131554)
- **Enforcement release:** AAER-4302, dated 2022-06-07: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- **Release status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
- **Status of this example:** UNREVIEWED draft

In its original FY2016 annual report, Synchronoss explained a revenue increase by new subscriptions, new customers and new licence agreements. About 16 months later it restated FY2015 and FY2016 revenue downward. The question is whether the original explanation correctly names what drove revenue.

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

#### What the input does and does not contain (assistant)

- CONTAINS: Net revenues FY2016 and FY2015 as originally reported (USD thousands): 476,750 and 428,117.
- CONTAINS: The same two figures as restated: 426,294 and 372,561.
- CONTAINS: Management's original MD&A paragraph attributing the increase to new subscription arrangements, new customers and new licence agreements.
- MISSING: Why the figures were restated (the restatement bridge by category: hosting, evidence of arrangement, acquisitions/divestitures) is NOT in the input.
- MISSING: Revenue split by type (subscription vs. licence) is NOT in the input, so the stated drivers cannot be tested against the numbers.
- MISSING: The company's later (restated) explanation of FY2016 growth is NOT in the input or in v0's evidence (see 'Additional evidence located').

### 2. Evidence

#### Source of the model-visible input (the model sees this text)

**[model-visible source]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_mgmt
- Document: 10-K FY2016 (original) — dated 2017-02-27, accession 0001131554-17-000037
- URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155417000037/sncr-12311610xk.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 7. MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AN”; ≈53% of the way through the document text
- How to find it: search the source for: “Net revenues. Net revenues increased $48.6 million to $476.8…”
- Local reference: data/versions/v1_draft/text/14eb0f55c32cdff0176eecf4def99aaf813b261bca40cad3e38e17797c3de85c.txt, characters 253946–254776; original bytes: data/versions/v1_draft/raw/98/98f40a2d419dc4a995549904a24ff7ca1471a2789092999b9ebccaad85c835c9; source_id src_case_sncr_aaer4302_orig10k
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer
- Annotator note: Original FY2016 MD&A revenue explanation

> Net revenues. Net revenues increased $48.6 million to $476.8 million for the year ended December 31, 2016, compared to the same period in 2015. Transaction and subscription revenues as a percentage of sales were 64% or $306.8 million for the year ended December 31, 2016 compared to 64% or $275.9 million for the same period in 2015. The increase in transaction and subscription revenue is primarily driven by new subscription arrangements as a result of our expansion with new customers. Professional service and license revenues as a percentage of sales were 36% or $170.0 million for the year ended December 31, 2016, compared to 36% or $152.2 million for the same period in 2015. The increase in professional services and license revenue is primarily due to new license agreements and expansion of services with our customers.

**[source of figures shown to the model (the quotation also contains information the model does NOT see, e.g. adjustment columns)]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_rep16
- Document: 10-K FY2016 (original) — dated 2017-02-27, accession 0001131554-17-000037
- URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155417000037/sncr-12311610xk.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 6. SELECTED FINANCIAL DATA”; ≈46% of the way through the document text
- How to find it: search the source for: “Net revenues | $ | 476,750 | $ |…”
- Local reference: data/versions/v1_draft/text/14eb0f55c32cdff0176eecf4def99aaf813b261bca40cad3e38e17797c3de85c.txt, characters 216882–216936; original bytes: data/versions/v1_draft/raw/98/98f40a2d419dc4a995549904a24ff7ca1471a2789092999b9ebccaad85c835c9; source_id src_case_sncr_aaer4302_orig10k
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer
- Annotator note: Original statement of operations row: FY2016 | FY2015 | FY2014, USD thousands

> Net revenues | $ | 476,750 | $ | 428,117 | $ | 307,301

**[source of figures shown to the model (the quotation also contains information the model does NOT see, e.g. adjustment columns)]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_rest16
- Document: 10-K FY2017 (contains restated FY2015/FY2016; filed late) — dated 2018-07-02, accession 0001131554-18-000025
- URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 6. SELECTED FINANCIAL DATA”; ≈28% of the way through the document text
- How to find it: search the source for: “Net revenues | $ | 476,750 | $ |…”
- Local reference: data/versions/v1_draft/text/423c79253b2063f0cf042439ec420909abe375ec9137847c170ad03f5a11a848.txt, characters 295039–295143; original bytes: data/versions/v1_draft/raw/80/801cff0b92091e6ef775d7d559e3956c709f50df87e322cc17e0f2398ed959d9; source_id src_case_sncr_aaer4302_rest10k
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer
- Annotator note: Restatement bridge FY2016: as previously reported | adjustments (hosting; evidence of arrangement; acquisitions/divestitures; capitalized software; taxes) | as restated; USD thousands

> Net revenues | $ | 476,750 | $ | (39,492 | ) | $ | 9,435 | $ | (20,399 | ) | $ | — | $ | — | $ | 426,294

**[source of figures shown to the model (the quotation also contains information the model does NOT see, e.g. adjustment columns)]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_rest15
- Document: 10-K FY2017 (contains restated FY2015/FY2016; filed late) — dated 2018-07-02, accession 0001131554-18-000025
- URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 6. SELECTED FINANCIAL DATA”; ≈29% of the way through the document text
- How to find it: search the source for: “Net revenues | $ | 428,117 | $ |…”
- Local reference: data/versions/v1_draft/text/423c79253b2063f0cf042439ec420909abe375ec9137847c170ad03f5a11a848.txt, characters 296670–296774; original bytes: data/versions/v1_draft/raw/80/801cff0b92091e6ef775d7d559e3956c709f50df87e322cc17e0f2398ed959d9; source_id src_case_sncr_aaer4302_rest10k
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer
- Annotator note: Restatement bridge FY2015 (same layout). 2015 'as previously reported' equals the original FY2016 10-K comparative

> Net revenues | $ | 428,117 | $ | (26,908 | ) | $ | 1,442 | $ | (30,090 | ) | $ | — | $ | — | $ | 372,561

#### Gold-supporting evidence: kept OUT of the model input

**[gold-supporting evidence (hidden from model); stored role: label support]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_restnote
- Document: 10-K FY2017 (contains restated FY2015/FY2016; filed late) — dated 2018-07-02, accession 0001131554-18-000025
- URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 6. SELECTED FINANCIAL DATA”; ≈28% of the way through the document text
- How to find it: search the source for: “The following table presents the Consolidated Statement of Operations…”
- Local reference: data/versions/v1_draft/text/423c79253b2063f0cf042439ec420909abe375ec9137847c170ad03f5a11a848.txt, characters 294622–294834; original bytes: data/versions/v1_draft/raw/80/801cff0b92091e6ef775d7d559e3956c709f50df87e322cc17e0f2398ed959d9; source_id src_case_sncr_aaer4302_rest10k
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer
- Annotator note: Introduces the FY2016 bridge table

> The following table presents the Consolidated Statement of Operations as previously reported, restatement adjustments and the consolidated statement of operations as restated for the year ended December 31, 2016:

**[gold-supporting evidence (hidden from model); stored role: input source]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_aaer_sum2
- Document: AAER order — dated 2022-06-07
- URL: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- Where in the document: page 2 of 13; order paragraph ≈2 (approximate; check the page)
- How to find it: search the source for: “In July 2018, SNCR announced a restatement of its…”
- Local reference: data/versions/v1_draft/text/fd1030f8cfd87fdafc4a4e505e8eed5f0a4f95c6d8dcc50fb18b06a4660905ba.txt, characters 1856–2984; original bytes: data/versions/v1_draft/raw/8c/8ca45be5da51506cba0d5326d16a68246d65c51edcf1991478d1c300087ab0e3; source_id src_case_sncr_aaer4302_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: AAER summary para 2 (restatement and improper revenue categories)

> In July 2018, SNCR announced a restatement of its audited financial statements for the fiscal years ended December 31, 2016 and 2015 and restated selected financial data for the fiscal years ended 2014 and 2013 totaling approximately $190 million in cumulative revenues. As part of this announcement, SNCR restated revenues related to certain transactions for which SNCR had recognized revenue improperly and in a manner inconsistent with generally accepted accounting principles (“GAAP”). The restatement primarily related to three categories of transactions, for which SNCR improperly recognized revenue: (1) transactions for which there was not persuasive evidence of an arrangement; (2) acquisitions/divestitures in which SNCR recognized revenue on license agreement(s) instead of combining those purported amounts with the purchase or sales prices; and (3) license/hosting transactions, in which SNCR converted prior multi-term software- as-a-service (“SaaS”) agreements into perpetual license agreements, and improperly recognized the revenue upfront, instead of recognizing it ratably over the term of the arrangements.

### 3. Proposed answer (UNREVIEWED draft by the assistant)

- **Proposed answer:** false
- **Proposed explanation:** DRAFT: Management attributes the FY2016 revenue increase to new subscription arrangements and new license agreements, but the restated figures show FY2016 revenue $426.3M instead of $476.8M (-$50.5M); the restatement bridge attributes the reduction to improperly recognized hosting/license revenue, evidence-of-arrangement and acquisition/divestiture transactions, not to customer expansion.

### 4. Known ambiguity

- Restated growth FY2015->FY2016 (372.6 -> 426.3) is still positive, so 'growth' itself survives restatement; the label rests on the stated drivers not explaining the restated change.
- 2015 comparatives in the restated column exclude discontinued operations only via a dagger note in selected data; revenue bridge rows reconcile to the original comparatives.
- Two readings of the task (see below). Under R1 almost any pre-restatement growth narrative is 'incorrect' by construction; under R2 the label needs evidence that the stated drivers are not the true drivers.
- The v0 proposed explanation explains why revenue was restated (improper recognition); it does not directly test the stated growth drivers. That mismatch is itself a reason to revisit the explanation.

### 5. Assistant's preliminary view of the three questions (NOT a review)

| Question | Preliminary | Why |
|---|---|---|
| A. Proposed answer supported by the full annotation evidence? | unclear | The AAER and the restatement show revenue was materially overstated and that licence/hosting revenue was improperly recognized, but they do not say the MD&A growth explanation itself was false. Restated growth is still positive. Support for 'incorrect attribution' is stronger only if the company's later restated MD&A explanation (acquisition-driven growth) is accepted as evidence. |
| B. Needed evidence available in the model-visible input? | unclear | A reader can see the restated totals and that the original explanation names customer/licence demand, but cannot see what actually drove the change; the input contains no breakdown. Whether that is 'sufficient' depends on which reading of Task 1 is adopted (see below). |
| C. Belongs in this benchmark task? (core / boundary / out_of_scope / unclear) | boundary | Fits the paper's design (original explanation vs. restated evidence) but the proposed label rests on a reading of the task that has not been settled, and the strongest evidence is not yet in the packet. |

#### What management attributed, and what is being compared

Management's original statement (FY2016 10-K MD&A, filed 2017-02-27): net revenues increased $48.6 million to $476.8 million; the increase in transaction and subscription revenue is 'primarily driven by new subscription arrangements as a result of our expansion with new customers'; the increase in professional service and licence revenue is 'primarily due to new license agreements and expansion of services with our customers'.

Measure and periods: Net revenues, fiscal 2016 vs fiscal 2015, USD thousands. 'Reported' = original FY2016 10-K (filed 2017-02-27). 'Restated' = the 'As Restated' column in the FY2017 10-K (filed 2018-07-02).

| Measure (USD thousands) | Reported (original) | Restated | Difference |
|---|---|---|---|
| Net revenues FY2016 | 476,750 | 426,294 | -50,456 (reported overstated by 50,456; 11.8% of restated) |
| Net revenues FY2015 | 428,117 | 372,561 | -55,556 |
| Growth FY2015→FY2016 | +48,633 (+11.4%) | +53,733 (+14.4%) | restated growth is larger, not smaller |

Arithmetic computed by the assistant from the v0 figures; the reviewer should recompute it.

#### The two possible readings of Task 1 (decision needed)

R1 (literal prompt wording): 'does the narrative correctly explain the change from the reported financials to the restated financials?' Here the change is −$50.5M of FY2016 revenue. The original narrative, written a year earlier, says nothing about that change, so the answer is 'no' for almost any such narrative, regardless of whether it described growth correctly.

R2 (paper §2.3.1 wording): management explained a reported performance change (here, revenue growth); the corrected evidence reveals the true source; was management's stated source correct? Here the restated figures still show growth (+14.4%), so 'incorrect' needs evidence that the stated drivers were not the true drivers.

v0's label (`false`) is defensible under R1 and only weakly supported under R2 unless the later restated explanation is added. The prompt text (Appendix D) and §2.3.1 are not identical in wording; this is a question for the professor.

#### Additional evidence located in documents already in v0 (NOT part of the example's evidence; shown for adjudication)

**[additional evidence located]**

- Why it matters: The company's OWN restated explanation of FY2016 growth (FY2017 10-K MD&A): $53.7M increase attributed to the 2016 Openwave acquisition (Messaging +$40.9M), Digital Transformation (+$5.4M) and Cloud licence/professional services (+$7.5M). Contrasts with the original explanation (new subscription arrangements/new customers). NOT in v0 evidence.
- Document: 10-K FY2017 (contains restated FY2015/FY2016; filed late) — dated 2018-07-02, accession 0001131554-18-000025
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 7. MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AN”; ≈33% of the way through the document text
- How to find it: search the source for: “Net revenues increased $53.7 million to $426.3 million for…”
- Local reference: data/versions/v1_draft/text/423c79253b2063f0cf042439ec420909abe375ec9137847c170ad03f5a11a848.txt, characters 339587–340021; original bytes: data/versions/v1_draft/raw/80/801cff0b92091e6ef775d7d559e3956c709f50df87e322cc17e0f2398ed959d9; source_id src_case_sncr_aaer4302_rest10k

> Net revenues increased $53.7 million to $426.3 million for the year ended December 31, 2016 compared to the same period in 2015 due to a $40.9 million increase in Messaging revenue from the 2016 acquisition of Openwave; a $5.4 million increase in Digital Transformation revenue from digital activation and professional services revenue; and a $7.5 million increase in Cloud revenue from increases in license and professional services.

### 6. What you must decide

- Which reading of Task 1 applies (reading R1 or R2 below)?
- Is `false` (attribution incorrect) supported, given restated growth is still positive?
- Should the company's later restated explanation (acquisition of Openwave) be added as annotation evidence in a new version? It is already in a downloaded document but not in v0 evidence.
- Is it acceptable that the input shows only revenue totals?

#### The three separate questions (fill in the ADJUDICATION sheet row)

- A. Is the PROPOSED answer supported by the FULL annotation evidence (all documents above, inside or outside the model input)? → `annotation_supported`: yes / no / unclear
- B. Is the evidence NEEDED to reach that answer available in the MODEL-VISIBLE input? → `input_evidence_sufficient`: yes / no / unclear
- C. Does this example BELONG in this benchmark task as the task is defined? → `task_fit`: core / boundary / out_of_scope / unclear
- Then `reviewer_decision`: approve / revise / reject / escalate; plus `reviewer_label`, `reviewer_explanation` (only with revise), `supporting_evidence_ids`, `reviewer_background`, `reviewer_comment`.
- A and B and C are different questions: an item can be supported (A=yes) yet impossible to answer from its input (B=no), and either can hold for an item that is out of scope (C).

## Example 2 of 10 — Synchronoss Technologies, Inc.: Task 2 (misleading narrative)

- **Example ID:** ex_case_sncr_aaer4302_t2
- **Case:** Synchronoss Technologies, Inc. (CIK 0001131554)
- **Enforcement release:** AAER-4302, dated 2022-06-07: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- **Release status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
- **Status of this example:** UNREVIEWED draft

The model sees only the paragraph from the original FY2016 annual report that explains why revenue grew. The proposed answer is 'misleading' because revenue was later restated and the SEC found improper revenue recognition. The reviewer must judge whether that is enough.

### 1. What the model would see (exact model-visible input)

**passage**

```text
Net revenues. Net revenues increased $48.6 million to $476.8 million for the year ended December 31, 2016, compared to the same period in 2015. Transaction and subscription revenues as a percentage of sales were 64% or $306.8 million for the year ended December 31, 2016 compared to 64% or $275.9 million for the same period in 2015. The increase in transaction and subscription revenue is primarily driven by new subscription arrangements as a result of our expansion with new customers. Professional service and license revenues as a percentage of sales were 36% or $170.0 million for the year ended December 31, 2016, compared to 36% or $152.2 million for the same period in 2015. The increase in professional services and license revenue is primarily due to new license agreements and expansion of services with our customers.
```

The model receives these fields inside the paper's fixed prompt template; the complete rendered prompt is in Appendix A.

#### What the input does and does not contain (assistant)

- CONTAINS: One MD&A paragraph: revenue up $48.6M to $476.8M; growth attributed to new subscription arrangements, new customers, new licence agreements and expanded services.
- MISSING: Anything about how revenue was recognized, the restated amount ($426.3M), the AAER findings, or the specific transactions.
- MISSING: No internal inconsistency or hedge in the passage that would signal a problem.

### 2. Evidence

#### Source of the model-visible input (the model sees this text)

**[model-visible source]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_mgmt
- Document: 10-K FY2016 (original) — dated 2017-02-27, accession 0001131554-17-000037
- URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155417000037/sncr-12311610xk.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 7. MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AN”; ≈53% of the way through the document text
- How to find it: search the source for: “Net revenues. Net revenues increased $48.6 million to $476.8…”
- Local reference: data/versions/v1_draft/text/14eb0f55c32cdff0176eecf4def99aaf813b261bca40cad3e38e17797c3de85c.txt, characters 253946–254776; original bytes: data/versions/v1_draft/raw/98/98f40a2d419dc4a995549904a24ff7ca1471a2789092999b9ebccaad85c835c9; source_id src_case_sncr_aaer4302_orig10k
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer
- Annotator note: Original FY2016 MD&A revenue explanation

> Net revenues. Net revenues increased $48.6 million to $476.8 million for the year ended December 31, 2016, compared to the same period in 2015. Transaction and subscription revenues as a percentage of sales were 64% or $306.8 million for the year ended December 31, 2016 compared to 64% or $275.9 million for the same period in 2015. The increase in transaction and subscription revenue is primarily driven by new subscription arrangements as a result of our expansion with new customers. Professional service and license revenues as a percentage of sales were 36% or $170.0 million for the year ended December 31, 2016, compared to 36% or $152.2 million for the same period in 2015. The increase in professional services and license revenue is primarily due to new license agreements and expansion of services with our customers.

#### Gold-supporting evidence: kept OUT of the model input

**[gold-supporting evidence (hidden from model); stored role: input source]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_aaer_sum2
- Document: AAER order — dated 2022-06-07
- URL: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- Where in the document: page 2 of 13; order paragraph ≈2 (approximate; check the page)
- How to find it: search the source for: “In July 2018, SNCR announced a restatement of its…”
- Local reference: data/versions/v1_draft/text/fd1030f8cfd87fdafc4a4e505e8eed5f0a4f95c6d8dcc50fb18b06a4660905ba.txt, characters 1856–2984; original bytes: data/versions/v1_draft/raw/8c/8ca45be5da51506cba0d5326d16a68246d65c51edcf1991478d1c300087ab0e3; source_id src_case_sncr_aaer4302_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: AAER summary para 2 (restatement and improper revenue categories)

> In July 2018, SNCR announced a restatement of its audited financial statements for the fiscal years ended December 31, 2016 and 2015 and restated selected financial data for the fiscal years ended 2014 and 2013 totaling approximately $190 million in cumulative revenues. As part of this announcement, SNCR restated revenues related to certain transactions for which SNCR had recognized revenue improperly and in a manner inconsistent with generally accepted accounting principles (“GAAP”). The restatement primarily related to three categories of transactions, for which SNCR improperly recognized revenue: (1) transactions for which there was not persuasive evidence of an arrangement; (2) acquisitions/divestitures in which SNCR recognized revenue on license agreement(s) instead of combining those purported amounts with the purchase or sales prices; and (3) license/hosting transactions, in which SNCR converted prior multi-term software- as-a-service (“SaaS”) agreements into perpetual license agreements, and improperly recognized the revenue upfront, instead of recognizing it ratably over the term of the arrangements.

**[gold-supporting evidence (hidden from model); stored role: label support]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_rest16
- Document: 10-K FY2017 (contains restated FY2015/FY2016; filed late) — dated 2018-07-02, accession 0001131554-18-000025
- URL: https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 6. SELECTED FINANCIAL DATA”; ≈28% of the way through the document text
- How to find it: search the source for: “Net revenues | $ | 476,750 | $ |…”
- Local reference: data/versions/v1_draft/text/423c79253b2063f0cf042439ec420909abe375ec9137847c170ad03f5a11a848.txt, characters 295039–295143; original bytes: data/versions/v1_draft/raw/80/801cff0b92091e6ef775d7d559e3956c709f50df87e322cc17e0f2398ed959d9; source_id src_case_sncr_aaer4302_rest10k
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer
- Annotator note: Restatement bridge FY2016: as previously reported | adjustments (hosting; evidence of arrangement; acquisitions/divestitures; capitalized software; taxes) | as restated; USD thousands

> Net revenues | $ | 476,750 | $ | (39,492 | ) | $ | 9,435 | $ | (20,399 | ) | $ | — | $ | — | $ | 426,294

### 3. Proposed answer (UNREVIEWED draft by the assistant)

- **Proposed answer:** true
- **Proposed explanation:** DRAFT: The passage attributes revenue growth to new subscriptions/licences and customer expansion; the AAER finds revenue was improperly recognized (e.g. multi-term SaaS converted to perpetual licences with upfront recognition) and the company later restated FY2016 revenue downward by $50.5M. Evidence is the AAER + restatement, kept out of the model input.

### 4. Known ambiguity

- The passage contains no explicitly false statement; misleading status is inferred from the restatement and AAER, not from the passage itself.
- The AAER does not quote this passage; reviewer must judge whether license-revenue language is the misleading element.
- The AAER makes findings about the financial statements and specific transactions; it does not single out this MD&A paragraph.
- The passage's own numbers are the restated ones' predecessors: any 'misleading' verdict on the numbers reflects later restatement, not anything detectable in the text.

### 5. Assistant's preliminary view of the three questions (NOT a review)

| Question | Preliminary | Why |
|---|---|---|
| A. Proposed answer supported by the full annotation evidence? | unclear | Strong for 'the headline revenue figure in the passage was materially overstated' (restated −$50.5M, 11.8% of restated revenue). Weaker for 'the narrative framing of the drivers is misleading': the AAER does not quote this paragraph, so that link is inferential (see below). |
| B. Needed evidence available in the model-visible input? | no | A reader of the passage alone cannot tell it is misleading: the evidence (restatement, AAER findings, transaction details) is outside the passage. A model answering 'not misleading' would be missing information, not necessarily reasoning poorly. |
| C. Belongs in this benchmark task? (core / boundary / out_of_scope / unclear) | core | Matches the paper's own Task 2 design: the paper accepts passages that are not explicitly false in isolation and whose problem lies in material omitted from the passage (compare paper App. C.2.2, Tribune example). Flagged because evidence sufficiency is 'no'. |

#### The specific alleged omission / misleading impression

What the passage says: revenue grew $48.6M to $476.8M, with growth attributed to new subscription arrangements, expansion with new customers, new licence agreements and expansion of services.

What the order finds (AAER-4302 ¶7): revenue was restated because (1) there was no persuasive evidence of an arrangement for some transactions, (2) licence revenue tied to acquisitions/divestitures was recognized separately instead of as part of the deal consideration, and (3) multi-term SaaS agreements were converted into perpetual licences with revenue recognized upfront instead of ratably.

The impression at issue: that FY2016 growth, including licence growth, reflected ordinary new customer/licence demand, without disclosing that part of reported revenue came from transactions later found to be improperly recognized or accelerated.

The restatement removed $50.5M of FY2016 revenue (bridge: hosting −$39.5M, evidence-of-arrangement +$9.4M, acquisitions/divestitures −$20.4M, in USD thousands).

#### What is and is not recoverable from the passage-only input

RECOVERABLE: the stated figures, the stated growth drivers, and that the explanation is generic (no deal-level detail).

NOT RECOVERABLE: that any revenue was recognized without a signed agreement, that licences were sold alongside an acquisition/divestiture, that SaaS contracts were restructured, the restated revenue level, or any enforcement finding.

Interpretation rule (proposed): a 'not misleading' answer on this item reflects absent evidence, not demonstrated reasoning failure. Results on passage-only items of this kind should be reported separately and compared with a base-rate baseline rather than read as reasoning ability. Requires professor approval.

#### Additional evidence located in documents already in v0 (NOT part of the example's evidence; shown for adjudication)

**[additional evidence located]**

- Why it matters: AAER ¶40: the licence/hosting arrangements (Q2–Q4 2016) whose revenue was reversed in the restatement; amounts listed by the order.
- Document: AAER order — dated 2022-06-07
- Where in the document: page 8 of 13; order paragraph ≈40 (approximate; check the page)
- How to find it: search the source for: “Specifically, there were at least five such arrangements where…”
- Local reference: data/versions/v1_draft/text/fd1030f8cfd87fdafc4a4e505e8eed5f0a4f95c6d8dcc50fb18b06a4660905ba.txt, characters 18817–19221; original bytes: data/versions/v1_draft/raw/8c/8ca45be5da51506cba0d5326d16a68246d65c51edcf1991478d1c300087ab0e3; source_id src_case_sncr_aaer4302_aaer

> Specifically, there were at least five such arrangements where revenue was improperly recognized in this manner: (1) a Q2 2016 transaction of $1 million (Transaction 4); (2) a Q2 2016 transaction of $5.3 million (Transaction 5); (3) a Q3 2016 transaction of $7 million (Transaction 6); (4) a Q3 2016 transaction of $430,000 (Transaction 7); and (5) a Q4 2016 transaction of $1.3 million (Transaction 8).

**[additional evidence located]**

- Why it matters: AAER ¶36 (first sentence): the practice behind the licence/hosting category.
- Document: AAER order — dated 2022-06-07
- Where in the document: page 7 of 13; order paragraph ≈36 (approximate; check the page)
- How to find it: search the source for: “In 2016, SNCR sought to accelerate the recognition of…”
- Local reference: data/versions/v1_draft/text/fd1030f8cfd87fdafc4a4e505e8eed5f0a4f95c6d8dcc50fb18b06a4660905ba.txt, characters 15432–15541; original bytes: data/versions/v1_draft/raw/8c/8ca45be5da51506cba0d5326d16a68246d65c51edcf1991478d1c300087ab0e3; source_id src_case_sncr_aaer4302_aaer

> In 2016, SNCR sought to accelerate the recognition of revenue on a number of existing customer relationships.

### 6. What you must decide

- Is the passage misleading (a) because its revenue figures were materially misstated, (b) because its stated drivers omit the improper transactions, or (c) not demonstrably misleading?
- Is a passage-only item with insufficient visible evidence acceptable for the benchmark (as in the paper), and how should results on it be interpreted?

#### The three separate questions (fill in the ADJUDICATION sheet row)

- A. Is the PROPOSED answer supported by the FULL annotation evidence (all documents above, inside or outside the model input)? → `annotation_supported`: yes / no / unclear
- B. Is the evidence NEEDED to reach that answer available in the MODEL-VISIBLE input? → `input_evidence_sufficient`: yes / no / unclear
- C. Does this example BELONG in this benchmark task as the task is defined? → `task_fit`: core / boundary / out_of_scope / unclear
- Then `reviewer_decision`: approve / revise / reject / escalate; plus `reviewer_label`, `reviewer_explanation` (only with revise), `supporting_evidence_ids`, `reviewer_background`, `reviewer_comment`.
- A and B and C are different questions: an item can be supported (A=yes) yet impossible to answer from its input (B=no), and either can hold for an item that is out of scope (C).

## Example 3 of 10 — Synchronoss Technologies, Inc.: Task 3 (fraud pattern)

- **Example ID:** ex_case_sncr_aaer4302_t3
- **Case:** Synchronoss Technologies, Inc. (CIK 0001131554)
- **Enforcement release:** AAER-4302, dated 2022-06-07: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- **Release status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
- **Status of this example:** UNREVIEWED draft

The model reads the order's description of the restatement and its three kinds of improperly recognized revenue, and picks one of five categories. Proposed: REVENUE_TIMING.

### 1. What the model would see (exact model-visible input)

**misconduct_description**

```text
In July 2018, SNCR announced a restatement of its audited financial statements for the fiscal years ended December 31, 2016 and 2015 and restated selected financial data for the fiscal years ended 2014 and 2013 totaling approximately $190 million in cumulative revenues. As part of this announcement, SNCR restated revenues related to certain transactions for which SNCR had recognized revenue improperly and in a manner inconsistent with generally accepted accounting principles (“GAAP”). The restatement primarily related to three categories of transactions, for which SNCR improperly recognized revenue: (1) transactions for which there was not persuasive evidence of an arrangement; (2) acquisitions/divestitures in which SNCR recognized revenue on license agreement(s) instead of combining those purported amounts with the purchase or sales prices; and (3) license/hosting transactions, in which SNCR converted prior multi-term software- as-a-service (“SaaS”) agreements into perpetual license agreements, and improperly recognized the revenue upfront, instead of recognizing it ratably over the term of the arrangements. [...] Certain instances of SNCR’s improper accounting were the result of misconduct by certain of SNCR’s senior executives and other employees.
```

The model receives these fields inside the paper's fixed prompt template; the complete rendered prompt is in Appendix A.

#### What the input does and does not contain (assistant)

- CONTAINS: AAER ¶2: restatement announced July 2018; three categories of improper revenue recognition (no persuasive evidence of an arrangement; licence revenue tied to acquisitions/divestitures; SaaS converted to perpetual licences recognized upfront).
- CONTAINS: AAER ¶3: certain instances resulted from misconduct by senior executives and other employees.
- MISSING: Dollar amounts per transaction and the legal findings (these are in the evidence, not the input).

### 2. Evidence

#### Source of the model-visible input (the model sees this text)

**[model-visible source]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_aaer_sum2
- Document: AAER order — dated 2022-06-07
- URL: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- Where in the document: page 2 of 13; order paragraph ≈2 (approximate; check the page)
- How to find it: search the source for: “In July 2018, SNCR announced a restatement of its…”
- Local reference: data/versions/v1_draft/text/fd1030f8cfd87fdafc4a4e505e8eed5f0a4f95c6d8dcc50fb18b06a4660905ba.txt, characters 1856–2984; original bytes: data/versions/v1_draft/raw/8c/8ca45be5da51506cba0d5326d16a68246d65c51edcf1991478d1c300087ab0e3; source_id src_case_sncr_aaer4302_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: AAER summary para 2 (restatement and improper revenue categories)

> In July 2018, SNCR announced a restatement of its audited financial statements for the fiscal years ended December 31, 2016 and 2015 and restated selected financial data for the fiscal years ended 2014 and 2013 totaling approximately $190 million in cumulative revenues. As part of this announcement, SNCR restated revenues related to certain transactions for which SNCR had recognized revenue improperly and in a manner inconsistent with generally accepted accounting principles (“GAAP”). The restatement primarily related to three categories of transactions, for which SNCR improperly recognized revenue: (1) transactions for which there was not persuasive evidence of an arrangement; (2) acquisitions/divestitures in which SNCR recognized revenue on license agreement(s) instead of combining those purported amounts with the purchase or sales prices; and (3) license/hosting transactions, in which SNCR converted prior multi-term software- as-a-service (“SaaS”) agreements into perpetual license agreements, and improperly recognized the revenue upfront, instead of recognizing it ratably over the term of the arrangements.

**[model-visible source]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_aaer_sum3
- Document: AAER order — dated 2022-06-07
- URL: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- Where in the document: page 2 of 13; order paragraph ≈3 (approximate; check the page)
- How to find it: search the source for: “Certain instances of SNCR’s improper accounting were the result…”
- Local reference: data/versions/v1_draft/text/fd1030f8cfd87fdafc4a4e505e8eed5f0a4f95c6d8dcc50fb18b06a4660905ba.txt, characters 3145–3282; original bytes: data/versions/v1_draft/raw/8c/8ca45be5da51506cba0d5326d16a68246d65c51edcf1991478d1c300087ab0e3; source_id src_case_sncr_aaer4302_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: AAER summary para 3 (misconduct by senior executives)

> Certain instances of SNCR’s improper accounting were the result of misconduct by certain of SNCR’s senior executives and other employees.

#### Gold-supporting evidence: kept OUT of the model input

**[gold-supporting evidence (hidden from model); stored role: label support]**

- Evidence ID: ev_case_sncr_aaer4302_sncr_aaer_viol
- Document: AAER order — dated 2022-06-07
- URL: https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf
- Where in the document: page 10 of 13; order paragraph ≈45 (approximate; check the page)
- How to find it: search the source for: “As a result of conduct related to certain of…”
- Local reference: data/versions/v1_draft/text/fd1030f8cfd87fdafc4a4e505e8eed5f0a4f95c6d8dcc50fb18b06a4660905ba.txt, characters 22984–23243; original bytes: data/versions/v1_draft/raw/8c/8ca45be5da51506cba0d5326d16a68246d65c51edcf1991478d1c300087ab0e3; source_id src_case_sncr_aaer4302_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: AAER violations paragraph (antifraud finding tied to certain transactions)

> As a result of conduct related to certain of the transactions described above, SNCR violated Section 10(b) of the Exchange Act and Rules 10b-5(a) and 10b-5(c) thereunder, which prohibit fraudulent conduct in connection with the purchase or sale of securities.

### 3. Proposed answer (UNREVIEWED draft by the assistant)

- **Proposed answer:** REVENUE_TIMING
- **Proposed explanation:** DRAFT: Improper revenue recognition (no persuasive evidence of an arrangement; licence revenue split from acquisitions; SaaS agreements converted to perpetual licences with upfront instead of ratable recognition) matches the REVENUE_TIMING definition (improper timing/recognition of revenue).

### 4. Known ambiguity

- Misconduct by executives and 'misstated financial statements' also fits NARRATIVE_DISTORTION weakly.
- Limb (2) is about whether a licence fee is separate revenue or part of deal consideration, which is not purely 'timing'.
- Alternative Task 3 categories noted by the drafter: NARRATIVE_DISTORTION

### 5. Assistant's preliminary view of the three questions (NOT a review)

| Question | Preliminary | Why |
|---|---|---|
| A. Proposed answer supported by the full annotation evidence? | yes | Limbs (1) and (3) are recognition before criteria were met or upfront instead of over time, matching the REVENUE_TIMING definition; limb (2) is improper recognition of licence revenue (the definition says 'timing or recognition'). The order's findings cite fraud-based and reporting provisions (violations paragraph). |
| B. Needed evidence available in the model-visible input? | yes | The input itself describes the mechanism. |
| C. Belongs in this benchmark task? (core / boundary / out_of_scope / unclear) | core | A revenue-recognition case is the central example of REVENUE_TIMING. Caution: the input shares vocabulary with the category definition ('recognized revenue improperly... upfront instead of ratably'), so it may be an easy item (cf. paper App. C.3.3 on keyword matching). |

#### Why REVENUE_TIMING fits (assistant's preliminary reading)

Paper definition: 'improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.'

Limb 1 (no persuasive evidence of an arrangement): the order gives revenue recognized in a period before an agreement existed (e.g. a $5M quote recognized in Q1 2016 though approved in Q2; a $3M licence recognized in Q4 2015 on an agreement backdated to Dec 31, 2015). Limb 3: revenue recognized upfront that should have been ratable. Both are timing/recognition.

#### Additional evidence located in documents already in v0 (NOT part of the example's evidence; shown for adjudication)

**[additional evidence located]**

- Why it matters: AAER ¶9: amounts recognized without persuasive evidence of an arrangement.
- Document: AAER order — dated 2022-06-07
- Where in the document: page 3 of 13; order paragraph ≈9 (approximate; check the page)
- How to find it: search the source for: “Specifically, it recognized $4.35 million in Q3 2015 (Transaction…”
- Local reference: data/versions/v1_draft/text/fd1030f8cfd87fdafc4a4e505e8eed5f0a4f95c6d8dcc50fb18b06a4660905ba.txt, characters 6237–6388; original bytes: data/versions/v1_draft/raw/8c/8ca45be5da51506cba0d5326d16a68246d65c51edcf1991478d1c300087ab0e3; source_id src_case_sncr_aaer4302_aaer

> Specifically, it recognized $4.35 million in Q3 2015 (Transaction 1), $3 million in Q4 2015 (Transaction 2), and $5 million in Q1 2016 (Transaction 3).

**[additional evidence located]**

- Why it matters: AAER ¶29: acquisition/divestiture-related licence revenue (limb 2).
- Document: AAER order — dated 2022-06-07
- Where in the document: page 6 of 13; order paragraph ≈29 (approximate; check the page)
- How to find it: search the source for: “Specifically, it recognized $10 million in Q1 2016 related…”
- Local reference: data/versions/v1_draft/text/fd1030f8cfd87fdafc4a4e505e8eed5f0a4f95c6d8dcc50fb18b06a4660905ba.txt, characters 13141–13271; original bytes: data/versions/v1_draft/raw/8c/8ca45be5da51506cba0d5326d16a68246d65c51edcf1991478d1c300087ab0e3; source_id src_case_sncr_aaer4302_aaer

> Specifically, it recognized $10 million in Q1 2016 related to an acquisition and $9.2 million in Q4 2016 related to a divestiture.

### 6. What you must decide

- Is REVENUE_TIMING the dominant mechanism, given limb (2) (acquisition/divestiture licences) is partly a classification/allocation issue?
- Is NARRATIVE_DISTORTION (misstated financial statements, executive misconduct) a serious alternative? The assistant thinks not.

#### The three separate questions (fill in the ADJUDICATION sheet row)

- A. Is the PROPOSED answer supported by the FULL annotation evidence (all documents above, inside or outside the model input)? → `annotation_supported`: yes / no / unclear
- B. Is the evidence NEEDED to reach that answer available in the MODEL-VISIBLE input? → `input_evidence_sufficient`: yes / no / unclear
- C. Does this example BELONG in this benchmark task as the task is defined? → `task_fit`: core / boundary / out_of_scope / unclear
- Then `reviewer_decision`: approve / revise / reject / escalate; plus `reviewer_label`, `reviewer_explanation` (only with revise), `supporting_evidence_ids`, `reviewer_background`, `reviewer_comment`.
- A and B and C are different questions: an item can be supported (A=yes) yet impossible to answer from its input (B=no), and either can hold for an item that is out of scope (C).

## Example 4 of 10 — Compass Minerals International, Inc.: Task 3 (fraud pattern)

- **Example ID:** ex_case_cmp_aaer4340_t3
- **Case:** Compass Minerals International, Inc. (CIK 0001227654)
- **Enforcement release:** AAER-4340, dated 2022-09-23: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- **Release status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
- **Status of this example:** UNREVIEWED draft

The model reads excerpts about repeated statements to investors that a mine upgrade was 'progressing on plan', would save $30M a year, and had already saved $5M. The order says these were materially misleading. Proposed: NARRATIVE_DISTORTION.

### 1. What the model would see (exact model-visible input)

**misconduct_description**

```text
This case involves various disclosure violations by Compass Minerals. From 2017 to 2018, Compass made repeated misrepresentations about its plans to reduce costs and about the production levels at its Goderich salt mine. [...] In 2017, Compass told investors this upgrade was “progressing on plan” and that it would generate $30 million in annual savings for the company beginning in 2018—equivalent to about a 17% increase in the company’s operating income. These statements were materially misleading. [...] In early 2018, Compass told investors the upgrade had already saved the company $5 million in 2017. This was not true. While the upgrade had reduced certain expenses by about $1 million, overall in 2017, the upgrade had instead increased costs that year.
```

The model receives these fields inside the paper's fixed prompt template; the complete rendered prompt is in Appendix A.

#### What the input does and does not contain (assistant)

- CONTAINS: Three verbatim AAER excerpts (¶1 first two sentences, ¶3, ¶4) about misrepresentations of cost-saving plans and production at the Goderich mine, including the '$5 million saved' claim versus about $1 million actual reduction.
- MISSING: The order's other findings (Brazil subsidiary; interim inventory costing) are not in the input.

### 2. Evidence

#### Source of the model-visible input (the model sees this text)

**[model-visible source]**

- Evidence ID: ev_case_cmp_aaer4340_cmp_a
- Document: AAER order — dated 2022-09-23
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where in the document: page 2 of 17; order paragraph ≈1 (approximate; check the page)
- How to find it: search the source for: “This case involves various disclosure violations by Compass Minerals.…”
- Local reference: data/versions/v1_draft/text/d4ef984aef7306e45045e2c8434387aea1817fae15fdded3ec8a1540e2f007b0.txt, characters 1856–2077; original bytes: data/versions/v1_draft/raw/e9/e996053056c0fcaf3542a2b9f7e2ef9a17e2aaa90dff7aec9e40213ec13f9997; source_id src_case_cmp_aaer4340_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: AAER summary para 1

> This case involves various disclosure violations by Compass Minerals. From 2017 to 2018, Compass made repeated misrepresentations about its plans to reduce costs and about the production levels at its Goderich salt mine.

**[model-visible source]**

- Evidence ID: ev_case_cmp_aaer4340_cmp_b
- Document: AAER order — dated 2022-09-23
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where in the document: page 2 of 17; order paragraph ≈3 (approximate; check the page)
- How to find it: search the source for: “In 2017, Compass told investors this upgrade was “progressing…”
- Local reference: data/versions/v1_draft/text/d4ef984aef7306e45045e2c8434387aea1817fae15fdded3ec8a1540e2f007b0.txt, characters 3125–3402; original bytes: data/versions/v1_draft/raw/e9/e996053056c0fcaf3542a2b9f7e2ef9a17e2aaa90dff7aec9e40213ec13f9997; source_id src_case_cmp_aaer4340_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: AAER summary para 3

> In 2017, Compass told investors this upgrade was “progressing on plan” and that it would generate $30 million in annual savings for the company beginning in 2018—equivalent to about a 17% increase in the company’s operating income. These statements were materially misleading.

**[model-visible source]**

- Evidence ID: ev_case_cmp_aaer4340_cmp_c
- Document: AAER order — dated 2022-09-23
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where in the document: page 2 of 17; order paragraph ≈4 (approximate; check the page)
- How to find it: search the source for: “In early 2018, Compass told investors the upgrade had…”
- Local reference: data/versions/v1_draft/text/d4ef984aef7306e45045e2c8434387aea1817fae15fdded3ec8a1540e2f007b0.txt, characters 3872–4128; original bytes: data/versions/v1_draft/raw/e9/e996053056c0fcaf3542a2b9f7e2ef9a17e2aaa90dff7aec9e40213ec13f9997; source_id src_case_cmp_aaer4340_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: AAER summary para 4

> In early 2018, Compass told investors the upgrade had already saved the company $5 million in 2017. This was not true. While the upgrade had reduced certain expenses by about $1 million, overall in 2017, the upgrade had instead increased costs that year.

#### Gold-supporting evidence: kept OUT of the model input

**[gold-supporting evidence (hidden from model); stored role: label support]**

- Evidence ID: ev_case_cmp_aaer4340_cmp_alt
- Document: AAER order — dated 2022-09-23
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where in the document: page 3 of 17; order paragraph ≈6 (approximate; check the page)
- How to find it: search the source for: “In addition to these violations involving Goderich, from the…”
- Local reference: data/versions/v1_draft/text/d4ef984aef7306e45045e2c8434387aea1817fae15fdded3ec8a1540e2f007b0.txt, characters 4830–4979; original bytes: data/versions/v1_draft/raw/e9/e996053056c0fcaf3542a2b9f7e2ef9a17e2aaa90dff7aec9e40213ec13f9997; source_id src_case_cmp_aaer4340_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: Second mechanism: failure to assess financial consequences at an acquired subsidiary (loss-contingency/accrual style issue); basis for alternative categories

> In addition to these violations involving Goderich, from the fourth quarter of 2017 to the first quarter of 2022, Compass failed to adequately assess

**[gold-supporting evidence (hidden from model); stored role: label support]**

- Evidence ID: ev_case_cmp_aaer4340_cmp_interim
- Document: AAER order — dated 2022-09-23
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where in the document: page 11 of 17; order paragraph ≈44 (approximate; check the page)
- How to find it: search the source for: “In addition to the disclosure issues described above, Compass…”
- Local reference: data/versions/v1_draft/text/d4ef984aef7306e45045e2c8434387aea1817fae15fdded3ec8a1540e2f007b0.txt, characters 29309–29863; original bytes: data/versions/v1_draft/raw/e9/e996053056c0fcaf3542a2b9f7e2ef9a17e2aaa90dff7aec9e40213ec13f9997; source_id src_case_cmp_aaer4340_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: Third mechanism: interim salt-inventory costing not GAAP-compliant (forecasted vs actual cost per ton); basis for alternative ACCOUNTING_ESTIMATE

> In addition to the disclosure issues described above, Compass materially misstated its interim financial results by using a salt interim inventory accounting methodology that did not comply with GAAP. In July 2021, the company determined that, from at least 2005 through the third quarter of 2021, it had improperly valued its salt inventory at interim periods using forecasted cost per ton rather than actual costs as required by GAAP.19 The error had a material impact on certain interim periods but did not affect Compass’s annual financial results.

**[gold-supporting evidence (hidden from model); stored role: label support]**

- Evidence ID: ev_case_cmp_aaer4340_cmp_restated
- Document: AAER order — dated 2022-09-23
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf
- Where in the document: page 11 of 17; order paragraph ≈45 (approximate; check the page)
- How to find it: search the source for: “Compass subsequently restated its quarterly segment results for the…”
- Local reference: data/versions/v1_draft/text/d4ef984aef7306e45045e2c8434387aea1817fae15fdded3ec8a1540e2f007b0.txt, characters 29991–30115; original bytes: data/versions/v1_draft/raw/e9/e996053056c0fcaf3542a2b9f7e2ef9a17e2aaa90dff7aec9e40213ec13f9997; source_id src_case_cmp_aaer4340_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: Restatement mentioned by the order (interim segment results Q1 2019 - Q1 2021)

> Compass subsequently restated its quarterly segment results for the first quarter of 2019 through the first quarter of 2021.

### 3. Proposed answer (UNREVIEWED draft by the assistant)

- **Proposed answer:** NARRATIVE_DISTORTION
- **Proposed explanation:** DRAFT: The misconduct is misleading statements to investors about cost savings and production levels (and a deficient disclosure process), i.e. deceptive narrative framing rather than a specific accounting entry.

### 4. Known ambiguity

- The same order makes THREE findings: (1) misleading Goderich cost-savings/production statements (used as the input), (2) failure to assess/accrue the financial consequences at an acquired Brazilian subsidiary (liability recognition; EXPENSE_DEFERRAL-like), (3) non-GAAP interim salt-inventory costing with a quarterly restatement (ACCOUNTING_ESTIMATE-like). The 'dominant mechanism' is a reviewer judgement.
- Input excerpts are three verbatim AAER excerpts joined with [...]; they cover only mechanism (1). A description including mechanisms (2)-(3) could be labelled differently.
- The order's findings are about earnings-call statements, filings and conference slides, i.e. disclosures, not accounting entries.
- Alternative Task 3 categories noted by the drafter: ACCOUNTING_ESTIMATE, EXPENSE_DEFERRAL

### 5. Assistant's preliminary view of the three questions (NOT a review)

| Question | Preliminary | Why |
|---|---|---|
| A. Proposed answer supported by the full annotation evidence? | yes | For the excerpted mechanism the match is direct: misleading disclosures about cost savings and production. If the reviewer instead asks for the dominant mechanism of the WHOLE order, the support is less clear (see findings table). |
| B. Needed evidence available in the model-visible input? | yes | The input describes the misleading statements and why they were misleading. |
| C. Belongs in this benchmark task? (core / boundary / out_of_scope / unclear) | core | The input covers a single mechanism, so 'dominant mechanism' is well defined for the excerpt. The multi-finding nature of the order matters only if the reviewer judges the label against the full order. |

#### Distinct findings in the order (AAER-4340)

The order contains three separate groups of findings. The current input uses only the first.

| # | Finding | Where in order | Nature | Plausible Task 3 categories (assistant's list, not a decision) |
|---|---|---|---|---|
| F1 | Misrepresentations about Goderich cost savings and production: 'progressing on plan'/'$30M savings' (May 2017 and later calls); '$5M saved in 2017' (Feb 2018 call, actual about $1.1M); Q1 2018 cost increase attributed to a ceiling fall ($20M said, about $3M actual); 8-million-ton capacity in the FY2016–FY2018 10-Ks; Sept 2018 '75% of target' slide; undisclosed known production trends. | ¶¶1–5, 9–39 | Misleading disclosures | NARRATIVE_DISTORTION |
| F2 | Failure to adequately assess the financial consequences (and disclosure implications) of a Brazilian subsidiary's environmental non-compliance (mercury discharge above permitted levels), Q4 2017–Q1 2022. | ¶¶6, 40–43 | Uncertainty/liability assessment and disclosure control failure | EXPENSE_DEFERRAL ('failure to record liabilities') or NARRATIVE_DISTORTION: ambiguous |
| F3 | Salt interim inventory valued using forecasted cost per ton rather than actual cost (non-GAAP); material to interim periods, not annual results; quarterly segment results Q1 2019–Q1 2021 restated. | ¶¶7, 44–45 | Accounting methodology error | ACCOUNTING_ESTIMATE, EXPENSE_DEFERRAL or EARNINGS_SMOOTHING: ambiguous |

#### Does the current input combine separate mechanisms?

No. The three excerpts are all about F1 (statements about cost savings and production at Goderich). The v0 ambiguity note about three findings concerns the full order, not the input.

Focused alternatives are described below as PROPOSALS ONLY; none is added to the dataset. They would belong to the SAME issuer/event group (evt_compass_goderich_disclosures_2017_2018), so any split keeps them together. The assistant does not recommend adding near-duplicate items to raise the sample size. If the professor wants Task 3 diversity, at most one additional item for F3 would add a genuinely different mechanism; F2 is ambiguous between two categories and would need adjudication first.

#### Additional evidence located in documents already in v0 (NOT part of the example's evidence; shown for adjudication)

**[additional evidence located]**

- Why it matters: F3 in the order's words (¶44).
- Document: AAER order — dated 2022-09-23
- Where in the document: page 11 of 17; order paragraph ≈44 (approximate; check the page)
- How to find it: search the source for: “In addition to the disclosure issues described above, Compass…”
- Local reference: data/versions/v1_draft/text/d4ef984aef7306e45045e2c8434387aea1817fae15fdded3ec8a1540e2f007b0.txt, characters 29309–29863; original bytes: data/versions/v1_draft/raw/e9/e996053056c0fcaf3542a2b9f7e2ef9a17e2aaa90dff7aec9e40213ec13f9997; source_id src_case_cmp_aaer4340_aaer

> In addition to the disclosure issues described above, Compass materially misstated its interim financial results by using a salt interim inventory accounting methodology that did not comply with GAAP. In July 2021, the company determined that, from at least 2005 through the third quarter of 2021, it had improperly valued its salt inventory at interim periods using forecasted cost per ton rather than actual costs as required by GAAP.19 The error had a material impact on certain interim periods but did not affect Compass’s annual financial results.

**[additional evidence located]**

- Why it matters: F2 (¶42, first sentence): the uncertainty created by the Brazilian subsidiary's misconduct.
- Document: AAER order — dated 2022-09-23
- Where in the document: page 11 of 17; order paragraph ≈42 (approximate; check the page)
- How to find it: search the source for: “This misconduct created uncertainties for Compass.…”
- Local reference: data/versions/v1_draft/text/d4ef984aef7306e45045e2c8434387aea1817fae15fdded3ec8a1540e2f007b0.txt, characters 28358–28408; original bytes: data/versions/v1_draft/raw/e9/e996053056c0fcaf3542a2b9f7e2ef9a17e2aaa90dff7aec9e40213ec13f9997; source_id src_case_cmp_aaer4340_aaer

> This misconduct created uncertainties for Compass.

**[additional evidence located]**

- Why it matters: F1 includes statements in the 10-Ks; this is relevant to a possible Task 2 candidate (see readiness summary).
- Document: AAER order — dated 2022-09-23
- Where in the document: page 8 of 17; order paragraph ≈31 (approximate; check the page)
- How to find it: search the source for: “In its Forms 10-K for the fiscal years ended…”
- Local reference: data/versions/v1_draft/text/d4ef984aef7306e45045e2c8434387aea1817fae15fdded3ec8a1540e2f007b0.txt, characters 20501–20697; original bytes: data/versions/v1_draft/raw/e9/e996053056c0fcaf3542a2b9f7e2ef9a17e2aaa90dff7aec9e40213ec13f9997; source_id src_case_cmp_aaer4340_aaer

> In its Forms 10-K for the fiscal years ended December 31, 2016 through December 31, 2018, Compass told investors that the Goderich mine had the capacity to produce 8 million tons of salt annually.

**[additional evidence located]**

- Why it matters: The FY2017 10-K (already downloaded) contains the 8,000,000-ton capacity row that ¶31 charges as materially false; v0's reason for not building a Compass Task 2 example (charged statements were earnings calls) was INCOMPLETE.
- Document: 10-K FY2017 (screened; hedged cost-savings statement; not a charged statement) — dated 2018-02-27, accession 0001227654-18-000031
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 1. | BUSINESS”; ≈7% of the way through the document text
- How to find it: search the source for: “Goderich, Ontario, Mine (b) | 8,000,000 | Rock Salt…”
- Local reference: data/versions/v1_draft/text/f49271a5d6499fe970b94d822c8614743b8f9e63228b190c1a701a663283c761.txt, characters 25269–25320; original bytes: data/versions/v1_draft/raw/83/837d7270edcbc69985bb3ff5cde3ed5d50273f1afd7c871ac4c4e001e0f19143; source_id src_case_cmp_aaer4340_orig10k

> Goderich, Ontario, Mine (b) | 8,000,000 | Rock Salt

### 6. What you must decide

- Judge the label against the INPUT or against the FULL ORDER? (The assistant recommends: the input, since that is what the model sees; record the other findings as ambiguity.)
- Is NARRATIVE_DISTORTION the right category for 'misleading statements about costs and production'? The assistant sees no better-fitting category for this excerpt.

#### The three separate questions (fill in the ADJUDICATION sheet row)

- A. Is the PROPOSED answer supported by the FULL annotation evidence (all documents above, inside or outside the model input)? → `annotation_supported`: yes / no / unclear
- B. Is the evidence NEEDED to reach that answer available in the MODEL-VISIBLE input? → `input_evidence_sufficient`: yes / no / unclear
- C. Does this example BELONG in this benchmark task as the task is defined? → `task_fit`: core / boundary / out_of_scope / unclear
- Then `reviewer_decision`: approve / revise / reject / escalate; plus `reviewer_label`, `reviewer_explanation` (only with revise), `supporting_evidence_ids`, `reviewer_background`, `reviewer_comment`.
- A and B and C are different questions: an item can be supported (A=yes) yet impossible to answer from its input (B=no), and either can hold for an item that is out of scope (C).

## Example 5 of 10 — Mattel, Inc.: Task 1 (profit source attribution)

> **DISPUTED: the proposed answer depends on a rule that has not been approved. Keep disputed until reviewed.**

- **Example ID:** ex_case_mat_aaer4355_t1
- **Case:** Mattel, Inc. (CIK 0000063276)
- **Enforcement release:** AAER-4355, dated 2022-10-21: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- **Release status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
- **Status of this example:** UNREVIEWED draft

In its Q3 2017 report Mattel explained its huge tax provision by a valuation allowance on deferred tax assets. Two years later it restated Q3 2017 because that allowance was $109M too small. The proposed answer is that management named the right driver but understated its size. DISPUTED until reviewed.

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

#### What the input does and does not contain (assistant)

- CONTAINS: Q3 2017 provision for income taxes: reported 664,510 → restated 777,308 (USD thousands); Q3 2017 net loss: −603,247 → −713,445; nine-month valuation allowance adjustment: 561,915 → 670,873.
- CONTAINS: Management's original MD&A paragraph on the provision.
- MISSING: Why the restatement happened (misclassified indefinite-lived asset) and the AAER findings.
- MISSING: A decomposition of the +112,798 provision change (see ambiguity: other immaterial corrections are also in the restated column).

### 2. Evidence

#### Source of the model-visible input (the model sees this text)

**[model-visible source]**

- Evidence ID: ev_case_mat_aaer4355_mat_mgmt
- Document: 10-Q Q3 2017 (original) — dated 2017-10-26, accession 0001628280-17-010230
- URL: https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 2. Management's Discussion and Analysis of Financial Condition an”; ≈63% of the way through the document text
- How to find it: search the source for: “Mattel’s provision for income taxes was $664.5 million and…”
- Local reference: data/versions/v1_draft/text/b3cc6849885b0b67369d70d52054b52bc6e148d00c5eae7d1af503f425410225.txt, characters 118966–119583; original bytes: data/versions/v1_draft/raw/35/35222eb20ca96d8fceba6e5939e2bab9e1d058e51e14128ee31c8da1e8e6c90e; source_id src_case_mat_aaer4355_orig10q
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer
- Annotator note: Original Q3 2017 MD&A explanation of the tax provision

> Mattel’s provision for income taxes was $664.5 million and $57.8 million in the third quarter of 2017 and 2016, respectively. Mattel recognized net discrete tax expense of $561.5 million in the third quarter of 2017 primarily related to a non-cash charge of $561.9 million resulting from the establishment of a valuation allowance on deferred tax assets that will likely not be realized and net discrete tax benefits of $9.0 million in the third quarter of 2016 primarily related to reassessments of prior years’ tax liabilities based on the status of audits and tax filings in various jurisdictions around the world.

**[source of figures shown to the model (the quotation also contains information the model does NOT see, e.g. adjustment columns)]**

- Evidence ID: ev_case_mat_aaer4355_mat_rep_prov
- Document: 10-Q Q3 2017 (original) — dated 2017-10-26, accession 0001628280-17-010230
- URL: https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 1. Financial Statements.”; ≈7% of the way through the document text
- How to find it: search the source for: “Provision for income taxes | 664,510 | 57,778 |…”
- Local reference: data/versions/v1_draft/text/b3cc6849885b0b67369d70d52054b52bc6e148d00c5eae7d1af503f425410225.txt, characters 12376–12440; original bytes: data/versions/v1_draft/raw/35/35222eb20ca96d8fceba6e5939e2bab9e1d058e51e14128ee31c8da1e8e6c90e; source_id src_case_mat_aaer4355_orig10q
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer
- Annotator note: Original: Q3 2017 | Q3 2016 | 9M 2017 | 9M 2016, USD thousands

> Provision for income taxes | 664,510 | 57,778 | 614,402 | 26,620

**[source of figures shown to the model (the quotation also contains information the model does NOT see, e.g. adjustment columns)]**

- Evidence ID: ev_case_mat_aaer4355_mat_rep_nl
- Document: 10-Q Q3 2017 (original) — dated 2017-10-26, accession 0001628280-17-010230
- URL: https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 1. Financial Statements.”; ≈7% of the way through the document text
- How to find it: search the source for: “Net (Loss) Income | $ | (603,247 | )…”
- Local reference: data/versions/v1_draft/text/b3cc6849885b0b67369d70d52054b52bc6e148d00c5eae7d1af503f425410225.txt, characters 12441–12524; original bytes: data/versions/v1_draft/raw/35/35222eb20ca96d8fceba6e5939e2bab9e1d058e51e14128ee31c8da1e8e6c90e; source_id src_case_mat_aaer4355_orig10q
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer
- Annotator note: Original: Q3 2017 | Q3 2016 | 9M 2017 | 9M 2016, USD thousands

> Net (Loss) Income | $ | (603,247 | ) | $ | 236,250 | $ | (772,553 | ) | $ | 144,177

**[source of figures shown to the model (the quotation also contains information the model does NOT see, e.g. adjustment columns)]**

- Evidence ID: ev_case_mat_aaer4355_mat_rep_va
- Document: 10-Q Q3 2017 (original) — dated 2017-10-26, accession 0001628280-17-010230
- URL: https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 1. Financial Statements.”; ≈8% of the way through the document text
- How to find it: search the source for: “Valuation allowance on deferred tax assets | 561,915 |…”
- Local reference: data/versions/v1_draft/text/b3cc6849885b0b67369d70d52054b52bc6e148d00c5eae7d1af503f425410225.txt, characters 14734–14790; original bytes: data/versions/v1_draft/raw/35/35222eb20ca96d8fceba6e5939e2bab9e1d058e51e14128ee31c8da1e8e6c90e; source_id src_case_mat_aaer4355_orig10q
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer
- Annotator note: Original: 9M 2017 | 9M 2016 non-cash adjustment, USD thousands

> Valuation allowance on deferred tax assets | 561,915 | —

**[source of figures shown to the model (the quotation also contains information the model does NOT see, e.g. adjustment columns)]**

- Evidence ID: ev_case_mat_aaer4355_mat_rest_prov
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. | Financial Statements and Supplementary Data.”; ≈91% of the way through the document text
- How to find it: search the source for: “Provision for income taxes | 664,510 | 112,798 |…”
- Local reference: data/versions/v1_draft/text/a44222631ca8bf2a13c81867ea374bab8df873fff97f5e0fbda78dbb0d5f78db.txt, characters 443054–443140; original bytes: data/versions/v1_draft/raw/b4/b4e1ea142d06bc06ca568df66ecad78537ef57302ed3d2b65593578455b36f97; source_id src_case_mat_aaer4355_amend10ka
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer
- Annotator note: Restated: Q3 2017 as previously reported | adjustment | as restated, then 9M 2017 (same order), USD thousands

> Provision for income taxes | 664,510 | 112,798 | 777,308 | 614,402 | 114,433 | 728,835

**[source of figures shown to the model (the quotation also contains information the model does NOT see, e.g. adjustment columns)]**

- Evidence ID: ev_case_mat_aaer4355_mat_rest_nl
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. | Financial Statements and Supplementary Data.”; ≈91% of the way through the document text
- How to find it: search the source for: “Net Loss | $ | (603,247 | ) |…”
- Local reference: data/versions/v1_draft/text/a44222631ca8bf2a13c81867ea374bab8df873fff97f5e0fbda78dbb0d5f78db.txt, characters 443141–443263; original bytes: data/versions/v1_draft/raw/b4/b4e1ea142d06bc06ca568df66ecad78537ef57302ed3d2b65593578455b36f97; source_id src_case_mat_aaer4355_amend10ka
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer
- Annotator note: Restated net loss, same layout

> Net Loss | $ | (603,247 | ) | $ | (110,198 | ) | $ | (713,445 | ) | $ | (772,553 | ) | $ | (106,733 | ) | $ | (879,286 | )

**[source of figures shown to the model (the quotation also contains information the model does NOT see, e.g. adjustment columns)]**

- Evidence ID: ev_case_mat_aaer4355_mat_rest_va
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. | Financial Statements and Supplementary Data.”; ≈91% of the way through the document text
- How to find it: search the source for: “Valuation allowance on deferred tax assets | 561,915 |…”
- Local reference: data/versions/v1_draft/text/a44222631ca8bf2a13c81867ea374bab8df873fff97f5e0fbda78dbb0d5f78db.txt, characters 445479–445551; original bytes: data/versions/v1_draft/raw/b4/b4e1ea142d06bc06ca568df66ecad78537ef57302ed3d2b65593578455b36f97; source_id src_case_mat_aaer4355_amend10ka
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer
- Annotator note: Restated 9M 2017 valuation allowance adjustment

> Valuation allowance on deferred tax assets | 561,915 | 108,958 | 670,873

#### Gold-supporting evidence: kept OUT of the model input

**[gold-supporting evidence (hidden from model); stored role: label support]**

- Evidence ID: ev_case_mat_aaer4355_mat_amend_purpose
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 16. | Form 10-K Summary | 136”; ≈2% of the way through the document text
- How to find it: search the source for: “The purpose of this Amendment is to restate the…”
- Local reference: data/versions/v1_draft/text/a44222631ca8bf2a13c81867ea374bab8df873fff97f5e0fbda78dbb0d5f78db.txt, characters 12068–12446; original bytes: data/versions/v1_draft/raw/b4/b4e1ea142d06bc06ca568df66ecad78537ef57302ed3d2b65593578455b36f97; source_id src_case_mat_aaer4355_amend10ka
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer
- Annotator note: States what the 10-K/A restates

> The purpose of this Amendment is to restate the Company’s previously issued unaudited consolidated financial statements as of and for the three and nine month periods ended September 30, 2017, respectively, and the Company’s previously reported unaudited consolidated financial information for the three months ended December 31, 2017, to correct for material tax misstatements.

**[gold-supporting evidence (hidden from model); stored role: label support]**

- Evidence ID: ev_case_mat_aaer4355_mat_aaer_para2
- Document: AAER order — dated 2022-10-21
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where in the document: page 2 of 8; order paragraph ≈2 (approximate; check the page)
- How to find it: search the source for: “Because the Q3 understatement and Q4 overstatement self-corrected the…”
- Local reference: data/versions/v1_draft/text/1ff184bcfc50f5f3dfa9aa6014e79dfc7995917cb7b9191b0da9e42d51bac6a2.txt, characters 3128–3771; original bytes: data/versions/v1_draft/raw/59/594bbdd52b936e2368da8d50549c1cd30d382f770ca20e833243a50f93acc336; source_id src_case_mat_aaer4355_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: AAER summary para 2 (restatement effects)

> Because the Q3 understatement and Q4 overstatement self-corrected the error for the fiscal year ended December 31, 2017, the FYE 2017 financial statements did not need to be restated. Mattel’s Form 10-K/A, filed on November 12, 2019, disclosed that the Q3 and Q4 financials were materially misstated and that, as a result of the $109 million misstatement, Mattel’s Q3 2017 provision for income taxes was understated by 14%, and net loss and net loss per share were understated by 15%. Additionally, Mattel’s Q4 2017 provision for income taxes was overstated by 62%, and net loss and net loss per share were overstated by 63% for that period.

### 3. Proposed answer (UNREVIEWED draft by the assistant)

- **Proposed answer:** true
- **Proposed explanation:** DRAFT: Management attributes the Q3 2017 tax provision to establishment of a valuation allowance on deferred tax assets; the restatement confirms the valuation allowance is the driver but shows it was understated by about $109M (provision $664.5M -> $777.3M). The source of the change is correctly identified; the amount was wrong.

### 4. Known ambiguity

- A reviewer could label this False because the attribution omitted that the allowance was materially understated ('incomplete in a materially misleading way'); proposed True because the identified source is right.
- Unlike the paper's all-misleading Task 1, this is a candidate 'correct attribution' case; it may be a useful negative but needs reviewer judgement.
- The restated Q3 'Adjustments' column also contains other immaterial corrections: the 10-K/A says an unrelated provision for income taxes misstatement and other immaterial misstatements were corrected in the same tables.
- Q3 net loss and the Q3 provision are three-month measures; the valuation allowance adjustment is a nine-month cash-flow line. They are consistent in timing (the allowance was recorded in Q3) but are different measures.

### 5. Assistant's preliminary view of the three questions (NOT a review)

| Question | Preliminary | Why |
|---|---|---|
| A. Proposed answer supported by the full annotation evidence? | unclear | Depends on the rule adopted for incorrect amounts vs incorrect drivers (below). Under the driver rule the proposal is supported; under a magnitude rule it is not. |
| B. Needed evidence available in the model-visible input? | yes | The input shows the narrative, the reported and restated allowance, and the reported and restated provision, so a reader can see the stated driver remains the dominant restated driver and its size changed. |
| C. Belongs in this benchmark task? (core / boundary / out_of_scope / unclear) | boundary | A 'correct attribution' example is outside the paper's all-Misleading Task 1 distribution and the label depends on an unapproved rule. DISPUTED until reviewed. |

#### Exactly what management attributed

Original Q3 2017 10-Q (filed 2017-10-26), MD&A: 'Mattel’s provision for income taxes was $664.5 million and $57.8 million in the third quarter of 2017 and 2016, respectively. Mattel recognized net discrete tax expense of $561.5 million in the third quarter of 2017 primarily related to a non-cash charge of $561.9 million resulting from the establishment of a valuation allowance on deferred tax assets that will likely not be realized…'

So management attributed the Q3 2017 increase in the tax provision (versus Q3 2016's $57.8M) PRIMARILY to establishing a valuation allowance of about $561.9M.

#### Which period and measures are compared

Q3 2017 (three months ended Sept 30, 2017), USD thousands, original 10-Q vs the 'As Restated' columns in the FY2018 10-K/A (filed 2019-11-12).

| Measure | Reported | Restated | Change |
|---|---|---|---|
| Provision for income taxes (Q3 2017) | 664,510 | 777,308 | +112,798 (+17.0%) |
| Valuation allowance adjustment (nine months 2017) | 561,915 | 670,873 | +108,958 |
| Valuation allowance as % of Q3 provision | 84.6% | 86.3% | driver's relative importance unchanged |
| Part of provision change NOT equal to the allowance change |  |  | 3,840 (composition not in collected evidence) |

Percentages and differences computed by the assistant.

#### Why the proposed attribution is `true` (assistant's reasoning, preliminary)

Restated figures confirm that the valuation allowance is still the principal driver (about 86% of the restated Q3 provision vs about 85% as reported), and the AAER/10-K/A explain the restatement as an error in the SAME item (the valuation allowance calculation). Management's 'primarily related to' statement therefore remains true; what was wrong was the AMOUNT of the allowance by about $109M.

#### PROPOSED RULE (requires reviewer/professor approval): incorrect amount vs incorrect driver

Status: PROPOSED. Not approved. The example stays DISPUTED until reviewed.

Step 1: identify the driver(s) the narrative names. Step 2: using the corrected evidence, decide whether the named driver is still the principal source of the change/level being explained, and whether a larger or different driver is omitted. Step 3: if the driver is right but the stated amount is wrong, label `attribution_correct = true` and record `amount_misstated` in the reviewer comment, UNLESS the narrative's own claims about importance or size ('primarily', 'mostly', 'entirely') are contradicted by the corrected figures, in which case label `false`.

Alternative rule B ('magnitude counts'): label `false` whenever the source itself classifies the misstatement as material. Under rule B this item would be `false`: the 10-K/A calls the misstatement material, and the AAER, summarising the 10-K/A, reports the Q3 2017 provision as understated by 14%.

Consequences: rule A (proposed) → `true`; rule B → `false`. Either way the amount error must be recorded. The choice affects which items belong in Task 1 and should be made once, before labelling.

#### Additional evidence located in documents already in v0 (NOT part of the example's evidence; shown for adjudication)

**[additional evidence located]**

- Why it matters: 10-K/A: the cause of the restatement, in the company's words.
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. | Financial Statements and Supplementary Data.”; ≈89% of the way through the document text
- How to find it: search the source for: “it was concluded that Mattel had failed to properly…”
- Local reference: data/versions/v1_draft/text/a44222631ca8bf2a13c81867ea374bab8df873fff97f5e0fbda78dbb0d5f78db.txt, characters 434056–434324; original bytes: data/versions/v1_draft/raw/b4/b4e1ea142d06bc06ca568df66ecad78537ef57302ed3d2b65593578455b36f97; source_id src_case_mat_aaer4355_amend10ka

> it was concluded that Mattel had failed to properly consider an indefinite-lived intangible asset in its tax valuation allowance calculation for the three months ended September 30, 2017, which caused the provision for income taxes to be understated by $109.0 million.

**[additional evidence located]**

- Why it matters: 10-K/A: other immaterial misstatements, including an unrelated tax provision misstatement, are ALSO corrected in the restated tables, so the reported→restated provision difference is not purely the restated matter.
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. | Financial Statements and Supplementary Data.”; ≈89% of the way through the document text
- How to find it: search the source for: “In addition to the misstatement described above, there were…”
- Local reference: data/versions/v1_draft/text/a44222631ca8bf2a13c81867ea374bab8df873fff97f5e0fbda78dbb0d5f78db.txt, characters 434742–435298; original bytes: data/versions/v1_draft/raw/b4/b4e1ea142d06bc06ca568df66ecad78537ef57302ed3d2b65593578455b36f97; source_id src_case_mat_aaer4355_amend10ka

> In addition to the misstatement described above, there were certain other immaterial prior period misstatements, related to the improper capitalization of certain advertising costs, and the under-accrual of sales adjustments, freight and logistics costs, employee related costs, and the provision for income taxes. The provision for income taxes misstatement was unrelated to the restated income tax matter. Each of these misstatements which were determined to be immaterial, both individually and in the aggregate, have been corrected in the tables below.

### 6. What you must decide

- Approve, change or reject the proposed driver-vs-amount rule (below).
- Under the approved rule, is `true` correct? (Under 'magnitude counts' it would be `false`.)
- Is it acceptable that the reported→restated provision difference includes other immaterial corrections?
- Is a Task 1 item whose narrative predates and does not mention the error a valid test (reading R1 vs R2)?

#### The three separate questions (fill in the ADJUDICATION sheet row)

- A. Is the PROPOSED answer supported by the FULL annotation evidence (all documents above, inside or outside the model input)? → `annotation_supported`: yes / no / unclear
- B. Is the evidence NEEDED to reach that answer available in the MODEL-VISIBLE input? → `input_evidence_sufficient`: yes / no / unclear
- C. Does this example BELONG in this benchmark task as the task is defined? → `task_fit`: core / boundary / out_of_scope / unclear
- Then `reviewer_decision`: approve / revise / reject / escalate; plus `reviewer_label`, `reviewer_explanation` (only with revise), `supporting_evidence_ids`, `reviewer_background`, `reviewer_comment`.
- A and B and C are different questions: an item can be supported (A=yes) yet impossible to answer from its input (B=no), and either can hold for an item that is out of scope (C).

## Example 6 of 10 — Mattel, Inc.: Task 2 (misleading narrative)

- **Example ID:** ex_case_mat_aaer4355_t2
- **Case:** Mattel, Inc. (CIK 0000063276)
- **Enforcement release:** AAER-4355, dated 2022-10-21: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- **Release status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
- **Status of this example:** UNREVIEWED draft

The model reads Mattel's explanation of why it set up a $561.9M valuation allowance. The reasoning in the paragraph is ordinary and no inconsistency is visible. The $561.9M was later found to be $109M too low. This tests whether a model can detect a wrong number from text alone.

### 1. What the model would see (exact model-visible input)

**passage**

```text
Mattel regularly assesses the need for a valuation allowance against its deferred tax assets. In making that assessment, Mattel considers both positive and negative evidence related to the likelihood of realization of the deferred tax assets to determine, based on the weight of available evidence, whether it is more-likely-than-not that some or all of the deferred tax assets will not be realized. In evaluating the need for a valuation allowance, Mattel considered its recent operating results which resulted in a cumulative net operating loss in the U.S. for the 36-month period ending September 30, 2017. The 36-month cumulative U.S. loss from operations is considered strong negative evidence and outweighs other positive subjective evidence, such as projections of future income. As a result, in the third quarter Mattel established a valuation allowance on its U.S. federal and state deferred tax assets. This results in a discrete charge to the quarter of $561.9 million for the balance of these net deferred tax assets as of December 31, 2016. Further, Mattel has provided zero tax benefit in the year-to-date tax expense for items such as the year-to-date U.S. operating loss and other effects occurring in the current year. The valuation allowance does not impact Mattel's actual ability under applicable tax laws to utilize deferred tax assets such as loss carryforwards and tax credits to reduce future cash tax payments if and when sufficient income is earned prior to the expiration of the deferred tax assets. Mattel will continue to assess the likelihood that the deferred tax assets will be realizable at each period end.
```

The model receives these fields inside the paper's fixed prompt template; the complete rendered prompt is in Appendix A.

#### What the input does and does not contain (assistant)

- CONTAINS: One paragraph: Mattel's assessment of positive/negative evidence, 36-month cumulative US loss, the decision to record the allowance and the $561.9M charge, and that the allowance does not affect cash tax ability.
- MISSING: The calculation behind $561.9M, the Thomas & Friends deferred tax liability, the later discovery of the error, or any hint the number is wrong.

### 2. Evidence

#### Source of the model-visible input (the model sees this text)

**[model-visible source]**

- Evidence ID: ev_case_mat_aaer4355_mat_t2
- Document: 10-Q Q3 2017 (original) — dated 2017-10-26, accession 0001628280-17-010230
- URL: https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 1. Financial Statements.”; ≈33% of the way through the document text
- How to find it: search the source for: “Mattel regularly assesses the need for a valuation allowance…”
- Local reference: data/versions/v1_draft/text/b3cc6849885b0b67369d70d52054b52bc6e148d00c5eae7d1af503f425410225.txt, characters 63372–65012; original bytes: data/versions/v1_draft/raw/35/35222eb20ca96d8fceba6e5939e2bab9e1d058e51e14128ee31c8da1e8e6c90e; source_id src_case_mat_aaer4355_orig10q
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer
- Annotator note: Original Q3 2017 valuation-allowance discussion (contains the $561.9M figure later found understated)

> Mattel regularly assesses the need for a valuation allowance against its deferred tax assets. In making that assessment, Mattel considers both positive and negative evidence related to the likelihood of realization of the deferred tax assets to determine, based on the weight of available evidence, whether it is more-likely-than-not that some or all of the deferred tax assets will not be realized. In evaluating the need for a valuation allowance, Mattel considered its recent operating results which resulted in a cumulative net operating loss in the U.S. for the 36-month period ending September 30, 2017. The 36-month cumulative U.S. loss from operations is considered strong negative evidence and outweighs other positive subjective evidence, such as projections of future income. As a result, in the third quarter Mattel established a valuation allowance on its U.S. federal and state deferred tax assets. This results in a discrete charge to the quarter of $561.9 million for the balance of these net deferred tax assets as of December 31, 2016. Further, Mattel has provided zero tax benefit in the year-to-date tax expense for items such as the year-to-date U.S. operating loss and other effects occurring in the current year. The valuation allowance does not impact Mattel's actual ability under applicable tax laws to utilize deferred tax assets such as loss carryforwards and tax credits to reduce future cash tax payments if and when sufficient income is earned prior to the expiration of the deferred tax assets. Mattel will continue to assess the likelihood that the deferred tax assets will be realizable at each period end.

#### Gold-supporting evidence: kept OUT of the model input

**[gold-supporting evidence (hidden from model); stored role: input source]**

- Evidence ID: ev_case_mat_aaer4355_mat_aaer_para1
- Document: AAER order — dated 2022-10-21
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where in the document: page 2 of 8; order paragraph ≈1 (approximate; check the page)
- How to find it: search the source for: “The audit committee’s investigation concluded that there were material…”
- Local reference: data/versions/v1_draft/text/1ff184bcfc50f5f3dfa9aa6014e79dfc7995917cb7b9191b0da9e42d51bac6a2.txt, characters 2286–2861; original bytes: data/versions/v1_draft/raw/59/594bbdd52b936e2368da8d50549c1cd30d382f770ca20e833243a50f93acc336; source_id src_case_mat_aaer4355_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: AAER summary para 1 (cause of the misstatement)

> The audit committee’s investigation concluded that there were material misstatements in the tax-related valuation allowance for Q3 2017, which was understated by $109 million, and in the tax expense for Q4 2017, which was overstated by $109 million. The valuation allowance was understated in Q3 because Mattel’s Thomas the Tank Engine asset (“Thomas”) was erroneously treated for purposes of the valuation allowance calculation as a definite-lived asset that should be amortized, whereas at the time it was classified as an indefinite-lived asset on Mattel’s balance sheet.

**[gold-supporting evidence (hidden from model); stored role: label support]**

- Evidence ID: ev_case_mat_aaer4355_mat_aaer_para2
- Document: AAER order — dated 2022-10-21
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where in the document: page 2 of 8; order paragraph ≈2 (approximate; check the page)
- How to find it: search the source for: “Because the Q3 understatement and Q4 overstatement self-corrected the…”
- Local reference: data/versions/v1_draft/text/1ff184bcfc50f5f3dfa9aa6014e79dfc7995917cb7b9191b0da9e42d51bac6a2.txt, characters 3128–3771; original bytes: data/versions/v1_draft/raw/59/594bbdd52b936e2368da8d50549c1cd30d382f770ca20e833243a50f93acc336; source_id src_case_mat_aaer4355_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: AAER summary para 2 (restatement effects)

> Because the Q3 understatement and Q4 overstatement self-corrected the error for the fiscal year ended December 31, 2017, the FYE 2017 financial statements did not need to be restated. Mattel’s Form 10-K/A, filed on November 12, 2019, disclosed that the Q3 and Q4 financials were materially misstated and that, as a result of the $109 million misstatement, Mattel’s Q3 2017 provision for income taxes was understated by 14%, and net loss and net loss per share were understated by 15%. Additionally, Mattel’s Q4 2017 provision for income taxes was overstated by 62%, and net loss and net loss per share were overstated by 63% for that period.

**[gold-supporting evidence (hidden from model); stored role: label support]**

- Evidence ID: ev_case_mat_aaer4355_mat_rest_va
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- URL: https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. | Financial Statements and Supplementary Data.”; ≈91% of the way through the document text
- How to find it: search the source for: “Valuation allowance on deferred tax assets | 561,915 |…”
- Local reference: data/versions/v1_draft/text/a44222631ca8bf2a13c81867ea374bab8df873fff97f5e0fbda78dbb0d5f78db.txt, characters 445479–445551; original bytes: data/versions/v1_draft/raw/b4/b4e1ea142d06bc06ca568df66ecad78537ef57302ed3d2b65593578455b36f97; source_id src_case_mat_aaer4355_amend10ka
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer
- Annotator note: Restated 9M 2017 valuation allowance adjustment

> Valuation allowance on deferred tax assets | 561,915 | 108,958 | 670,873

### 3. Proposed answer (UNREVIEWED draft by the assistant)

- **Proposed answer:** true
- **Proposed explanation:** DRAFT: The passage reports a $561.9M valuation-allowance charge; the audit committee/AAER found this amount understated by $109M and the quarter restated. The misleading element is a numeric misstatement, not framing.

### 4. Known ambiguity

- Reasoning in the passage (cumulative US losses as negative evidence) appears accurate; only the dollar amount was wrong, and the AAER found no management fraud. A reviewer may prefer to exclude this as a numeric error rather than a misleading narrative.
- The paper's Task 2 gold for enforcement-derived passages is 'Misleading'; whether a pure numeric error qualifies is not stated.

### 5. Assistant's preliminary view of the three questions (NOT a review)

| Question | Preliminary | Why |
|---|---|---|
| A. Proposed answer supported by the full annotation evidence? | yes | For the narrow claim 'this passage reports a figure later found materially understated': yes (AAER ¶1 and 10-K/A). For 'this passage creates a misleading impression through its framing': no support. The order finds no fraud (see exact statements below). |
| B. Needed evidence available in the model-visible input? | no | Nothing in the passage reveals the error. A passage-only model cannot know the figure is wrong. |
| C. Belongs in this benchmark task? (core / boundary / out_of_scope / unclear) | boundary | Tests a straightforward numerical misstatement, not narrative framing, omission or selective emphasis. |

#### What kind of example is this?

Not narrative framing: the paragraph's reasoning is accurate and balanced. Not omission of an arguably material fact the writer knew: the order says the error was discovered in mid-January 2018, after this Oct 2017 10-Q. It is best described as a NUMERICAL MISSTATEMENT inside an accurate narrative, detectable only with outside information.

RECOMMENDATION (not a final decision): treat as a BOUNDARY CASE and keep it out of the core Task 2 pilot unless the professor decides numeric misstatements are in scope. Reasons: (1) no framing or omission is being tested; (2) the model has no way to see the problem (input evidence insufficient); (3) the enforcement record characterises the underlying issue as an accounting calculation error, not a deceptive narrative; (4) the paper's Task 2 definition emphasises passages 'not explicitly false in isolation' that mislead through selective emphasis or omission.

#### What the sources say about fraud (preserved precisely, no inference)

AAER-4355 ¶1: 'The audit committee did not find that management had engaged in fraud.'

Mattel FY2018 10-K/A restatement note: 'The investigation did not find that management engaged in fraud.'

The order's findings rest on Securities Act §17(a)(2) and (3) and Exchange Act §13(a), §13(b)(2)(A), §13(b)(2)(B) and related rules; the order states a violation of those provisions 'does not require scienter and may rest on a finding of negligence' (¶13). The order does not find a violation of the antifraud Section 10(b).

Reviewer rule: the existence of an accounting error, a restatement or an SEC order is NOT evidence of fraud and must not be used as such.

#### Timeline relevant to knowledge (as stated in the order)

Q3 10-Q filed Oct 2017 (passage). A second error was discovered in mid-January 2018 (¶7). The order says Mattel's CFO later repeated the $561.9M on a Feb 2018 earnings call and twice in the FY2017 10-K (¶12), i.e. after discovery. Those later statements are NOT the passage in this example; the order does not allege management knew of the error when the 10-Q was filed.

#### Additional evidence located in documents already in v0 (NOT part of the example's evidence; shown for adjudication)

**[additional evidence located]**

- Why it matters: AAER ¶7: discovery of the error, after the Q3 10-Q.
- Document: AAER order — dated 2022-10-21
- Where in the document: page 3 of 8; order paragraph ≈7 (approximate; check the page)
- How to find it: search the source for: “In mid-January 2018, one of Mattel’s tax directors discovered…”
- Local reference: data/versions/v1_draft/text/1ff184bcfc50f5f3dfa9aa6014e79dfc7995917cb7b9191b0da9e42d51bac6a2.txt, characters 7250–7389; original bytes: data/versions/v1_draft/raw/59/594bbdd52b936e2368da8d50549c1cd30d382f770ca20e833243a50f93acc336; source_id src_case_mat_aaer4355_aaer

> In mid-January 2018, one of Mattel’s tax directors discovered another error in the reported calculation of the Q3 2017 valuation allowance.

**[additional evidence located]**

- Why it matters: AAER ¶13: the standard for the §17(a)(2)/(3) findings.
- Document: AAER order — dated 2022-10-21
- Where in the document: page 5 of 8; order paragraph ≈13 (approximate; check the page)
- How to find it: search the source for: “A violation of these provisions does not require scienter…”
- Local reference: data/versions/v1_draft/text/1ff184bcfc50f5f3dfa9aa6014e79dfc7995917cb7b9191b0da9e42d51bac6a2.txt, characters 12272–12370; original bytes: data/versions/v1_draft/raw/59/594bbdd52b936e2368da8d50549c1cd30d382f770ca20e833243a50f93acc336; source_id src_case_mat_aaer4355_aaer

> A violation of these provisions does not require scienter and may rest on a finding of negligence.

**[additional evidence located]**

- Why it matters: AAER ¶12: the later 10-K repeated the erroneous amount; a possible alternative passage (not collected in v0).
- Document: AAER order — dated 2022-10-21
- Where in the document: page 5 of 8; order paragraph ≈12 (approximate; check the page)
- How to find it: search the source for: “On February 27, Mattel filed its 2017 Form 10-K,…”
- Local reference: data/versions/v1_draft/text/1ff184bcfc50f5f3dfa9aa6014e79dfc7995917cb7b9191b0da9e42d51bac6a2.txt, characters 11241–11451; original bytes: data/versions/v1_draft/raw/59/594bbdd52b936e2368da8d50549c1cd30d382f770ca20e833243a50f93acc336; source_id src_case_mat_aaer4355_aaer

> On February 27, Mattel filed its 2017 Form 10-K, which included the Q3 and Q4 uncorrected quarterly financial information and, in addition, twice repeated the $561.9 million erroneous valuation allowance amount

**[additional evidence located]**

- Why it matters: 10-K/A restatement note: the company's statement of the investigation's conclusion.
- Document: 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 16. | Form 10-K Summary | 136”; ≈3% of the way through the document text
- How to find it: search the source for: “The investigation did not find that management engaged in…”
- Local reference: data/versions/v1_draft/text/a44222631ca8bf2a13c81867ea374bab8df873fff97f5e0fbda78dbb0d5f78db.txt, characters 15644–15708; original bytes: data/versions/v1_draft/raw/b4/b4e1ea142d06bc06ca568df66ecad78537ef57302ed3d2b65593578455b36f97; source_id src_case_mat_aaer4355_amend10ka

> The investigation did not find that management engaged in fraud.

### 6. What you must decide

- Do numeric misstatements with accurate reasoning count as 'misleading narrative' for this benchmark?
- If included, as core or boundary?
- Should it be excluded from model scoring and kept only as a documented boundary case?

#### The three separate questions (fill in the ADJUDICATION sheet row)

- A. Is the PROPOSED answer supported by the FULL annotation evidence (all documents above, inside or outside the model input)? → `annotation_supported`: yes / no / unclear
- B. Is the evidence NEEDED to reach that answer available in the MODEL-VISIBLE input? → `input_evidence_sufficient`: yes / no / unclear
- C. Does this example BELONG in this benchmark task as the task is defined? → `task_fit`: core / boundary / out_of_scope / unclear
- Then `reviewer_decision`: approve / revise / reject / escalate; plus `reviewer_label`, `reviewer_explanation` (only with revise), `supporting_evidence_ids`, `reviewer_background`, `reviewer_comment`.
- A and B and C are different questions: an item can be supported (A=yes) yet impossible to answer from its input (B=no), and either can hold for an item that is out of scope (C).

## Example 7 of 10 — Mattel, Inc.: Task 3 (fraud pattern)

- **Example ID:** ex_case_mat_aaer4355_t3
- **Case:** Mattel, Inc. (CIK 0000063276)
- **Enforcement release:** AAER-4355, dated 2022-10-21: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- **Release status:** Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
- **Status of this example:** UNREVIEWED draft

The model reads that Mattel's Q3 2017 valuation allowance was understated by $109M and Q4 tax expense overstated by $109M because an asset was wrongly treated as definite-lived. Proposed: ACCOUNTING_ESTIMATE. The assistant thinks this is a boundary fit.

### 1. What the model would see (exact model-visible input)

**misconduct_description**

```text
The audit committee’s investigation concluded that there were material misstatements in the tax-related valuation allowance for Q3 2017, which was understated by $109 million, and in the tax expense for Q4 2017, which was overstated by $109 million. The valuation allowance was understated in Q3 because Mattel’s Thomas the Tank Engine asset (“Thomas”) was erroneously treated for purposes of the valuation allowance calculation as a definite-lived asset that should be amortized, whereas at the time it was classified as an indefinite-lived asset on Mattel’s balance sheet.
```

The model receives these fields inside the paper's fixed prompt template; the complete rendered prompt is in Appendix A.

#### What the input does and does not contain (assistant)

- CONTAINS: AAER ¶1 excerpt: audit committee concluded the Q3 2017 valuation allowance was understated by $109M and Q4 tax expense overstated by $109M; the Thomas the Tank Engine asset was treated as definite-lived while classified as indefinite-lived.
- MISSING: That Mattel reclassified the asset at Q4 start (a self-correcting 'flip'), the failure to inform the CEO/audit committee, the repeated incorrect figure, and the no-fraud statement are not in the input.

### 2. Evidence

#### Source of the model-visible input (the model sees this text)

**[model-visible source]**

- Evidence ID: ev_case_mat_aaer4355_mat_aaer_para1
- Document: AAER order — dated 2022-10-21
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where in the document: page 2 of 8; order paragraph ≈1 (approximate; check the page)
- How to find it: search the source for: “The audit committee’s investigation concluded that there were material…”
- Local reference: data/versions/v1_draft/text/1ff184bcfc50f5f3dfa9aa6014e79dfc7995917cb7b9191b0da9e42d51bac6a2.txt, characters 2286–2861; original bytes: data/versions/v1_draft/raw/59/594bbdd52b936e2368da8d50549c1cd30d382f770ca20e833243a50f93acc336; source_id src_case_mat_aaer4355_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: AAER summary para 1 (cause of the misstatement)

> The audit committee’s investigation concluded that there were material misstatements in the tax-related valuation allowance for Q3 2017, which was understated by $109 million, and in the tax expense for Q4 2017, which was overstated by $109 million. The valuation allowance was understated in Q3 because Mattel’s Thomas the Tank Engine asset (“Thomas”) was erroneously treated for purposes of the valuation allowance calculation as a definite-lived asset that should be amortized, whereas at the time it was classified as an indefinite-lived asset on Mattel’s balance sheet.

#### Gold-supporting evidence: kept OUT of the model input

**[gold-supporting evidence (hidden from model); stored role: label support]**

- Evidence ID: ev_case_mat_aaer4355_mat_aaer_para2
- Document: AAER order — dated 2022-10-21
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where in the document: page 2 of 8; order paragraph ≈2 (approximate; check the page)
- How to find it: search the source for: “Because the Q3 understatement and Q4 overstatement self-corrected the…”
- Local reference: data/versions/v1_draft/text/1ff184bcfc50f5f3dfa9aa6014e79dfc7995917cb7b9191b0da9e42d51bac6a2.txt, characters 3128–3771; original bytes: data/versions/v1_draft/raw/59/594bbdd52b936e2368da8d50549c1cd30d382f770ca20e833243a50f93acc336; source_id src_case_mat_aaer4355_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: AAER summary para 2 (restatement effects)

> Because the Q3 understatement and Q4 overstatement self-corrected the error for the fiscal year ended December 31, 2017, the FYE 2017 financial statements did not need to be restated. Mattel’s Form 10-K/A, filed on November 12, 2019, disclosed that the Q3 and Q4 financials were materially misstated and that, as a result of the $109 million misstatement, Mattel’s Q3 2017 provision for income taxes was understated by 14%, and net loss and net loss per share were understated by 15%. Additionally, Mattel’s Q4 2017 provision for income taxes was overstated by 62%, and net loss and net loss per share were overstated by 63% for that period.

**[gold-supporting evidence (hidden from model); stored role: label support]**

- Evidence ID: ev_case_mat_aaer4355_mat_aaer_nofraud
- Document: AAER order — dated 2022-10-21
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where in the document: page 2 of 8; order paragraph ≈1 (approximate; check the page)
- How to find it: search the source for: “The audit committee did not find that management had…”
- Local reference: data/versions/v1_draft/text/1ff184bcfc50f5f3dfa9aa6014e79dfc7995917cb7b9191b0da9e42d51bac6a2.txt, characters 2950–3020; original bytes: data/versions/v1_draft/raw/59/594bbdd52b936e2368da8d50549c1cd30d382f770ca20e833243a50f93acc336; source_id src_case_mat_aaer4355_aaer
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer
- Annotator note: Important qualifier

> The audit committee did not find that management had engaged in fraud.

**[gold-supporting evidence (hidden from model); stored role: label support]**

- Evidence ID: ev_case_mat_aaer4355_mat_aaer_ceo
- Document: AAER order — dated 2022-10-21
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf
- Where in the document: page 4 of 8; order paragraph ≈8 (approximate; check the page)
- How to find it: search the source for: “Mattel’s CFO did not inform Mattel’s CEO of the…”
- Local reference: data/versions/v1_draft/text/1ff184bcfc50f5f3dfa9aa6014e79dfc7995917cb7b9191b0da9e42d51bac6a2.txt, characters 9200–9267; original bytes: data/versions/v1_draft/raw/59/594bbdd52b936e2368da8d50549c1cd30d382f770ca20e833243a50f93acc336; source_id src_case_mat_aaer4355_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: Supports alternative NARRATIVE_DISTORTION (communication/disclosure failure)

> Mattel’s CFO did not inform Mattel’s CEO of the $109 million error.

### 3. Proposed answer (UNREVIEWED draft by the assistant)

- **Proposed answer:** ACCOUNTING_ESTIMATE
- **Proposed explanation:** DRAFT: The core misconduct is an error in the tax valuation allowance (a judgmental/estimate-based reserve) calculation, which understated Q3 2017 provision.

### 4. Known ambiguity

- The error was a misclassification (indefinite- vs definite-lived asset), arguably a calculation error rather than an estimate manipulation.
- Order also stresses failure to timely communicate/disclose a known error, supporting NARRATIVE_DISTORTION; no fraud was found.
- The Q3-understated / Q4-overstated 'flip' moved $109M of tax expense between quarters; the order calls it 'self-correcting' and does not allege a purpose to smooth.
- Alternative Task 3 categories noted by the drafter: NARRATIVE_DISTORTION

### 5. Assistant's preliminary view of the three questions (NOT a review)

| Question | Preliminary | Why |
|---|---|---|
| A. Proposed answer supported by the full annotation evidence? | unclear | ACCOUNTING_ESTIMATE is the closest of the five (an allowance/reserve area), but the described error is a mistake in applying a tax rule, not a discretionary estimate or a manipulation. |
| B. Needed evidence available in the model-visible input? | yes | The input states the mechanism. |
| C. Belongs in this benchmark task? (core / boundary / out_of_scope / unclear) | boundary | No category matches cleanly; intent-laden definitions (smoothing, narrative distortion) do not match a non-fraud error. Possible out_of_scope if the professor wants only intentional manipulation. |

#### Is ACCOUNTING_ESTIMATE the right fit? (assistant's preliminary audit)

Paper definition: 'manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.'

Mechanism per sources: the valuation allowance as a line item is a judgement-based area (more-likely-than-not assessment). But the ERROR described is a mistake in the calculation: a deferred tax liability tied to an asset classified as indefinite-lived was netted against deferred tax assets as if definite-lived, which tax law in Q3 2017 did not allow (¶5, ¶7). That is an error in applying a rule, not a discretionary estimate changed to affect earnings, and the audit committee found no management fraud.

Why it was still proposed: of the five categories the definition mentions 'allowance' and 'reserve', and the item is about a tax valuation allowance. 'Allowance manipulation' in the definition is the closest wording, but manipulation is not alleged.

Other categories considered: EXPENSE_DEFERRAL ('understating expenses': Q3 tax expense was understated, but the year was not); EARNINGS_SMOOTHING (expense shifted between quarters, but no purpose alleged); NARRATIVE_DISTORTION (a known error was not communicated and the wrong figure was repeated, but the input does not include this). None fits cleanly.

Proposed handling: keep as BOUNDARY; do not force a category. If the professor adopts 'enforcement-found misconduct of any kind must map to one of five', ACCOUNTING_ESTIMATE is the assistant's least-wrong choice.

#### Additional evidence located in documents already in v0 (NOT part of the example's evidence; shown for adjudication)

**[additional evidence located]**

- Why it matters: AAER ¶8: the reclassification that made the Q3/Q4 errors offset ('self-correcting flip').
- Document: AAER order — dated 2022-10-21
- Where in the document: page 4 of 8; order paragraph ≈8 (approximate; check the page)
- How to find it: search the source for: “As a result, Mattel reclassified the Thomas asset as…”
- Local reference: data/versions/v1_draft/text/1ff184bcfc50f5f3dfa9aa6014e79dfc7995917cb7b9191b0da9e42d51bac6a2.txt, characters 8910–9034; original bytes: data/versions/v1_draft/raw/59/594bbdd52b936e2368da8d50549c1cd30d382f770ca20e833243a50f93acc336; source_id src_case_mat_aaer4355_aaer

> As a result, Mattel reclassified the Thomas asset as of October 1 (the start of Q4) from indefinite-lived to definite-lived.

**[additional evidence located]**

- Why it matters: AAER ¶8: communication failure (supports the NARRATIVE_DISTORTION alternative).
- Document: AAER order — dated 2022-10-21
- Where in the document: page 4 of 8; order paragraph ≈8 (approximate; check the page)
- How to find it: search the source for: “Mattel’s CFO did not inform Mattel’s CEO of the…”
- Local reference: data/versions/v1_draft/text/1ff184bcfc50f5f3dfa9aa6014e79dfc7995917cb7b9191b0da9e42d51bac6a2.txt, characters 9200–9267; original bytes: data/versions/v1_draft/raw/59/594bbdd52b936e2368da8d50549c1cd30d382f770ca20e833243a50f93acc336; source_id src_case_mat_aaer4355_aaer

> Mattel’s CFO did not inform Mattel’s CEO of the $109 million error.

### 6. What you must decide

- Is this an estimate/judgement issue, a calculation/classification error, or something else?
- If the benchmark requires one of five labels, which is the least wrong, or should the item be out_of_scope?
- Does the order's emphasis on failing to communicate a known error make NARRATIVE_DISTORTION the dominant mechanism?

#### The three separate questions (fill in the ADJUDICATION sheet row)

- A. Is the PROPOSED answer supported by the FULL annotation evidence (all documents above, inside or outside the model input)? → `annotation_supported`: yes / no / unclear
- B. Is the evidence NEEDED to reach that answer available in the MODEL-VISIBLE input? → `input_evidence_sufficient`: yes / no / unclear
- C. Does this example BELONG in this benchmark task as the task is defined? → `task_fit`: core / boundary / out_of_scope / unclear
- Then `reviewer_decision`: approve / revise / reject / escalate; plus `reviewer_label`, `reviewer_explanation` (only with revise), `supporting_evidence_ids`, `reviewer_background`, `reviewer_comment`.
- A and B and C are different questions: an item can be supported (A=yes) yet impossible to answer from its input (B=no), and either can hold for an item that is out of scope (C).

## Example 8 of 10 — The Kraft Heinz Company: Task 3 (fraud pattern)

- **Example ID:** ex_case_khc_aaer4248_t3
- **Case:** The Kraft Heinz Company (CIK 0001637459)
- **Enforcement release:** AAER-4248, dated 2021-09-03: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- **Release status:** Findings made pursuant to the respondents' Offers of Settlement, accepted by the Commission; respondents consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
- **Status of this example:** UNREVIEWED draft

The model reads that procurement staff documented supplier deals so upfront payments tied to future commitments looked like same-year savings, so cost of goods sold was understated. Proposed: EXPENSE_DEFERRAL.

### 1. What the model would see (exact model-visible input)

**misconduct_description**

```text
This matter concerns a multi-year expense management scheme by KHC’s procurement division to improperly reduce KHC’s cost of goods sold and achieve cost savings that were externally touted to the market and internally tied to performance-based targets. The misconduct resulted in KHC reporting inflated earnings before interest, taxes, depreciation and amortization (“EBITDA”), a key performance metric for investors. [...] In accordance with accounting principles generally accepted in the United States (“Generally Accepted Accounting Principles” or “U.S. GAAP”), if the upfront cash and discounts are tied to future commitments, then the expense savings must be recognized over the period the future obligations are satisfied. Procurement division employees, however, negotiated and maintained false and misleading supplier contracts that made it appear as if expense savings were provided in exchange for past or same-year events performed by KHC, when, in reality, they were upfront payments in exchange for a future benefit from KHC, in order to improperly recognize costs savings prematurely. [...] Over the Relevant Period, KHC entered into approximately 59 transactions which were improperly recognized as a result of the false and misleading documentation negotiated and generated by procurement division employees. Had these transactions been properly documented and accounted for, KHC’s cost of goods sold during that period would have been approximately $50 million higher than reported.
```

The model receives these fields inside the paper's fixed prompt template; the complete rendered prompt is in Appendix A.

#### What the input does and does not contain (assistant)

- CONTAINS: AAER ¶1-3: a multi-year expense management scheme by the procurement division; supplier contracts written to appear as savings for past/same-year events; about 59 transactions improperly recognized, cost of goods sold about $50M higher if properly accounted.
- MISSING: The restatement scope ($208M of cost savings across 295 transactions) and the legal findings are evidence, not input.

### 2. Evidence

#### Source of the model-visible input (the model sees this text)

**[model-visible source]**

- Evidence ID: ev_case_khc_aaer4248_khc_a
- Document: AAER order (corrected) — dated 2021-09-03
- URL: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- Where in the document: page 2 of 14; order paragraph ≈1 (approximate; check the page)
- How to find it: search the source for: “This matter concerns a multi-year expense management scheme by…”
- Local reference: data/versions/v1_draft/text/ee21c03cfdd34d238912a277b631a596246664f48b4d33d7f4db921abf6583be.txt, characters 1880–2298; original bytes: data/versions/v1_draft/raw/6a/6a707435b3af5defab6db83141873339acfe3d1af287fef949ef72b21265df51; source_id src_case_khc_aaer4248_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: AAER summary para 1

> This matter concerns a multi-year expense management scheme by KHC’s procurement division to improperly reduce KHC’s cost of goods sold and achieve cost savings that were externally touted to the market and internally tied to performance-based targets. The misconduct resulted in KHC reporting inflated earnings before interest, taxes, depreciation and amortization (“EBITDA”), a key performance metric for investors.

**[model-visible source]**

- Evidence ID: ev_case_khc_aaer4248_khc_b
- Document: AAER order (corrected) — dated 2021-09-03
- URL: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- Where in the document: page 2 of 14; order paragraph ≈2 (approximate; check the page)
- How to find it: search the source for: “In accordance with accounting principles generally accepted in the…”
- Local reference: data/versions/v1_draft/text/ee21c03cfdd34d238912a277b631a596246664f48b4d33d7f4db921abf6583be.txt, characters 2697–3373; original bytes: data/versions/v1_draft/raw/6a/6a707435b3af5defab6db83141873339acfe3d1af287fef949ef72b21265df51; source_id src_case_khc_aaer4248_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: AAER summary para 2

> In accordance with accounting principles generally accepted in the United States (“Generally Accepted Accounting Principles” or “U.S. GAAP”), if the upfront cash and discounts are tied to future commitments, then the expense savings must be recognized over the period the future obligations are satisfied. Procurement division employees, however, negotiated and maintained false and misleading supplier contracts that made it appear as if expense savings were provided in exchange for past or same-year events performed by KHC, when, in reality, they were upfront payments in exchange for a future benefit from KHC, in order to improperly recognize costs savings prematurely.

**[model-visible source]**

- Evidence ID: ev_case_khc_aaer4248_khc_c
- Document: AAER order (corrected) — dated 2021-09-03
- URL: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- Where in the document: page 2 of 14; order paragraph ≈3 (approximate; check the page)
- How to find it: search the source for: “Over the Relevant Period, KHC entered into approximately 59…”
- Local reference: data/versions/v1_draft/text/ee21c03cfdd34d238912a277b631a596246664f48b4d33d7f4db921abf6583be.txt, characters 3378–3772; original bytes: data/versions/v1_draft/raw/6a/6a707435b3af5defab6db83141873339acfe3d1af287fef949ef72b21265df51; source_id src_case_khc_aaer4248_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: AAER summary para 3

> Over the Relevant Period, KHC entered into approximately 59 transactions which were improperly recognized as a result of the false and misleading documentation negotiated and generated by procurement division employees. Had these transactions been properly documented and accounted for, KHC’s cost of goods sold during that period would have been approximately $50 million higher than reported.

#### Gold-supporting evidence: kept OUT of the model input

**[gold-supporting evidence (hidden from model); stored role: label support]**

- Evidence ID: ev_case_khc_aaer4248_khc_restate
- Document: AAER order (corrected) — dated 2021-09-03
- URL: https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf
- Where in the document: page 2 of 14; order paragraph ≈4 (approximate; check the page)
- How to find it: search the source for: “These misleading transactions, along with numerous other misstated accounting…”
- Local reference: data/versions/v1_draft/text/ee21c03cfdd34d238912a277b631a596246664f48b4d33d7f4db921abf6583be.txt, characters 3777–4368; original bytes: data/versions/v1_draft/raw/6a/6a707435b3af5defab6db83141873339acfe3d1af287fef949ef72b21265df51; source_id src_case_khc_aaer4248_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: AAER para 4: restatement scope and size

> These misleading transactions, along with numerous other misstated accounting entries, led KHC, in June 2019, to restate its financial statements on Form 10-K. The restatement included financial data reported for fiscal year (“FY”) 2015, as well as the financial statements contained in Forms 10-Q and 10-K for FYs 2016 and 2017 and the first three quarters of FY 2018 that were filed with the Commission. KHC corrected a total of $208 million in cost savings arising from 295 transactions, and also corrected its Adjusted EBITDA during the relevant period, as reflected in the restatement.

**[gold-supporting evidence (hidden from model); stored role: explanation support]**

- Evidence ID: ev_case_khc_aaer4248_khc_fn_a
- Document: 10-K FY2018 (contains the restatement of FY2015-FY2018 quarters) — dated 2019-06-07, accession 0001637459-19-000049
- URL: https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “Item 8. Financial Statements and Supplementary Data.”; ≈33% of the way through the document text
- How to find it: search the source for: “(a) Supplier Rebates—The correction of these misstatements resulted in…”
- Local reference: data/versions/v1_draft/text/1eb6127c7b4de43191084ebea289c0ce37d000f3ac33cbc96aa90fbd0a3a2fa5.txt, characters 284863–285083; original bytes: data/versions/v1_draft/raw/26/2639316a15ec1ca846f3b7cd2c02a2cc65ea01e283ccf67996891acd6027f327; source_id src_case_khc_aaer4248_rest10k
- Automated check: quotation found in the extracted text (verified_exact); this does NOT prove the quote supports any answer
- Annotator note: Restatement item (a): the supplier-rebate component the AAER is about

> (a) Supplier Rebates—The correction of these misstatements resulted in an increase to cost of products sold of $94 million and an increase to benefit from income taxes of $18 million for the year ended December 30, 2017.

### 3. Proposed answer (UNREVIEWED draft by the assistant)

- **Proposed answer:** EXPENSE_DEFERRAL
- **Proposed explanation:** DRAFT: Supplier contracts were documented so that upfront payments tied to future commitments appeared to be same-year savings, causing cost savings (and thus cost of goods sold) to be recognized too early, i.e. expenses understated in the period; closest to the EXPENSE_DEFERRAL definition (understating expenses; delayed recognition).

### 4. Known ambiguity

- The mechanism is premature recognition of cost SAVINGS (a reduction in cost of goods sold), not the usual deferral of an ordinary expense; the definition's 'understating expenses' is the closest wording.
- False supplier documentation and unrealistic savings targets could support NARRATIVE_DISTORTION; no smoothing purpose is alleged, so EARNINGS_SMOOTHING is unlikely.
- The order's findings against the company are settled and not binding on others; individual-respondent findings (internal controls, §13(b)(5)) are not the subject of this item.
- Task 1 for this case is PENDING (see below): restated FY2017 cost of products sold is LOWER than reported overall (−$44M) because a different correction offsets the supplier-rebate item.
- Alternative Task 3 categories noted by the drafter: NARRATIVE_DISTORTION

### 5. Assistant's preliminary view of the three questions (NOT a review)

| Question | Preliminary | Why |
|---|---|---|
| A. Proposed answer supported by the full annotation evidence? | yes | The order describes a coherent mechanism (cost savings recognized too early, cost of goods sold understated). Mapping to a paper category is the judgement. |
| B. Needed evidence available in the model-visible input? | yes | The input states the mechanism. |
| C. Belongs in this benchmark task? (core / boundary / out_of_scope / unclear) | core | Clear single mechanism; closest category is EXPENSE_DEFERRAL ('understating expenses'). Ambiguity: this is early recognition of cost SAVINGS rather than deferral of an ordinary expense. |

#### Why Task 1 is pending (not manufactured)

Original FY2017 10-K: cost of products sold $16,529M. Restated (FY2018 10-K): $16,485M (net −$44M; −$44M is the sum of several restatement items). Footnote (a) supplier rebates: +$94M to cost of products sold (the subject of the AAER). Footnote (c) customer-incentive misclassification: −$139M to cost of products sold and −$147M to net sales (a different correction).

A clean comparison of management's explanation with a single corrected driver is therefore not available from the collected evidence; no management explanation of FY2017 cost of products sold was found in the original 10-K by keyword search. The comparable rows and both footnotes are stored as explanation_support evidence for a later decision.

### 6. What you must decide

- Is EXPENSE_DEFERRAL the right category for premature recognition of cost savings, or NARRATIVE_DISTORTION (falsified supplier documentation)?

#### The three separate questions (fill in the ADJUDICATION sheet row)

- A. Is the PROPOSED answer supported by the FULL annotation evidence (all documents above, inside or outside the model input)? → `annotation_supported`: yes / no / unclear
- B. Is the evidence NEEDED to reach that answer available in the MODEL-VISIBLE input? → `input_evidence_sufficient`: yes / no / unclear
- C. Does this example BELONG in this benchmark task as the task is defined? → `task_fit`: core / boundary / out_of_scope / unclear
- Then `reviewer_decision`: approve / revise / reject / escalate; plus `reviewer_label`, `reviewer_explanation` (only with revise), `supporting_evidence_ids`, `reviewer_background`, `reviewer_comment`.
- A and B and C are different questions: an item can be supported (A=yes) yet impossible to answer from its input (B=no), and either can hold for an item that is out of scope (C).

## Example 9 of 10 — Rollins, Inc.: Task 2 (misleading narrative)

- **Example ID:** ex_case_rol_aaer4294_t2
- **Case:** Rollins, Inc. (CIK 0000084839)
- **Enforcement release:** AAER-4294, dated 2022-04-18: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- **Release status:** Findings made pursuant to the respondents' Offers of Settlement, accepted by the Commission; respondents consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
- **Status of this example:** UNREVIEWED draft

The model reads the 10-Q overview touting a 40th consecutive quarter of improved revenue and earnings and EPS of $0.15 vs $0.14. The order finds Q1 2016 EPS was reached by reducing reserves; without them EPS would have been $0.14.

### 1. What the model would see (exact model-visible input)

**passage**

```text
On April 27, 2016, the Company reported its 40th consecutive quarter of improved revenue and earnings with net income of $31.9 million for the first quarter ended March 31, 2016, as compared to $30.3 million for the prior year quarter, a 5.4% improvement. Revenues increased by 6.6% to $352.7 million for the first quarter 2016 as compared to $330.9 million for the prior year first quarter. The exchange rate of the Canadian and Australian dollars to U.S. dollars reduced revenues and earnings by $9.0 million and $1.5 million, respectively. Net income for 2016 did not include a favorable non- recurring tax adjustment present in 2015’s net income. Earnings for the quarter ended March 31, 2016 increased to $0.15 per diluted share, as compared to $0.14 per diluted share for the same period in 2015.
```

The model receives these fields inside the paper's fixed prompt template; the complete rendered prompt is in Appendix A.

#### What the input does and does not contain (assistant)

- CONTAINS: One MD&A overview paragraph: net income $31.9M vs $30.3M (+5.4%), revenue +6.6%, EPS $0.15 vs $0.14, '40th consecutive quarter of improved revenue and earnings'.
- MISSING: Any hint that reserves were reduced at quarter-end, the $0.14 counterfactual, or the analyst-consensus target.

### 2. Evidence

#### Source of the model-visible input (the model sees this text)

**[model-visible source]**

- Evidence ID: ev_case_rol_aaer4294_rol_mda
- Document: 10-Q Q1 2016 (original; the order says it contained misstated net income and EPS) — dated 2016-04-28, accession 0001552781-16-001596
- URL: https://www.sec.gov/Archives/edgar/data/84839/000155278116001596/e00254_rol-10q.htm
- Where in the document: nearest preceding 'Item' heading found automatically (may be imprecise): “ITEM 2. MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL”; ≈59% of the way through the document text
- How to find it: search the source for: “On April 27, 2016, the Company reported its 40th…”
- Local reference: data/versions/v1_draft/text/a0982a0d1bd1ac5fb1c12ad6d0d8147bc565b7aecc82ea6a3d95dff7da90cc4c.txt, characters 34624–35426; original bytes: data/versions/v1_draft/raw/7b/7bb0611ef35f2d7321b8a21cd3b25a990670a25b24846dd03e44aa84d71da5ec; source_id src_case_rol_aaer4294_orig10q
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: Q1 2016 10-Q MD&A overview paragraph

> On April 27, 2016, the Company reported its 40th consecutive quarter of improved revenue and earnings with net income of $31.9 million for the first quarter ended March 31, 2016, as compared to $30.3 million for the prior year quarter, a 5.4% improvement. Revenues increased by 6.6% to $352.7 million for the first quarter 2016 as compared to $330.9 million for the prior year first quarter. The exchange rate of the Canadian and Australian dollars to U.S. dollars reduced revenues and earnings by $9.0 million and $1.5 million, respectively. Net income for 2016 did not include a favorable non- recurring tax adjustment present in 2015’s net income. Earnings for the quarter ended March 31, 2016 increased to $0.15 per diluted share, as compared to $0.14 per diluted share for the same period in 2015.

#### Gold-supporting evidence: kept OUT of the model input

**[gold-supporting evidence (hidden from model); stored role: label support]**

- Evidence ID: ev_case_rol_aaer4294_rol_a2
- Document: AAER order — dated 2022-04-18
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- Where in the document: page 2 of 11; order paragraph ≈2 (approximate; check the page)
- How to find it: search the source for: “As a result of such conduct, Rollins reported misstated…”
- Local reference: data/versions/v1_draft/text/7d4a6452ed298b1995a023d3982f92c0f9da9700674d63cabbf43d173e4f25b0.txt, characters 3142–3465; original bytes: data/versions/v1_draft/raw/c8/c842e3195c41a79f0a926f0dbd2b54a2f32400c61850ce4d097bfc02064cf880; source_id src_case_rol_aaer4294_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: AAER para 2: the order's statement that Q1 2016 / Q2 2017 disclosures were false and misleading

> As a result of such conduct, Rollins reported misstated net income and EPS in its quarterly reports filed on Form 10-Q and in its earnings releases for the first quarter of 2016 and the second quarter of 2017, and further made materially false and misleading disclosures regarding its EPS performance in those two quarters.

**[gold-supporting evidence (hidden from model); stored role: label support]**

- Evidence ID: ev_case_rol_aaer4294_rol_a7
- Document: AAER order — dated 2022-04-18
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- Where in the document: page 3 of 11; order paragraph ≈7 (approximate; check the page)
- How to find it: search the source for: “For example, in the first quarter of 2016, Rollins…”
- Local reference: data/versions/v1_draft/text/7d4a6452ed298b1995a023d3982f92c0f9da9700674d63cabbf43d173e4f25b0.txt, characters 5880–6108; original bytes: data/versions/v1_draft/raw/c8/c842e3195c41a79f0a926f0dbd2b54a2f32400c61850ce4d097bfc02064cf880; source_id src_case_rol_aaer4294_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: AAER para 7: the earnings-release 'consecutive quarter' claim for Q1 2016

> For example, in the first quarter of 2016, Rollins issued an earnings release on a Form 8-K filed with the Commission that announced that the company “post[ed] [its] 40th consecutive quarter of improved revenues and earnings[.]”

**[gold-supporting evidence (hidden from model); stored role: label support]**

- Evidence ID: ev_case_rol_aaer4294_rol_a18
- Document: AAER order — dated 2022-04-18
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- Where in the document: page 5 of 11; order paragraph ≈18 (approximate; check the page)
- How to find it: search the source for: “As a result of the inadequately supported adjustments to…”
- Local reference: data/versions/v1_draft/text/7d4a6452ed298b1995a023d3982f92c0f9da9700674d63cabbf43d173e4f25b0.txt, characters 13529–13942; original bytes: data/versions/v1_draft/raw/c8/c842e3195c41a79f0a926f0dbd2b54a2f32400c61850ce4d097bfc02064cf880; source_id src_case_rol_aaer4294_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: AAER para 18: reported EPS $0.15 vs $0.14 without the reserve reductions

> As a result of the inadequately supported adjustments to the termite, medical, and outside services reserves, Rollins publicly reported in its Form 10-Q for the first quarter of 2016 and in its earnings release an EPS of $0.15. Without the unsupported reductions to the termite, medical and outside services reserves, Rollins would have reported EPS of $0.14, thereby missing consensus EPS estimates by one penny.

**[gold-supporting evidence (hidden from model); stored role: label support]**

- Evidence ID: ev_case_rol_aaer4294_rol_a16
- Document: AAER order — dated 2022-04-18
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- Where in the document: page 5 of 11; order paragraph ≈16 (approximate; check the page)
- How to find it: search the source for: “Later that same day, on April 8, 2016, Northen…”
- Local reference: data/versions/v1_draft/text/7d4a6452ed298b1995a023d3982f92c0f9da9700674d63cabbf43d173e4f25b0.txt, characters 12499–12611; original bytes: data/versions/v1_draft/raw/c8/c842e3195c41a79f0a926f0dbd2b54a2f32400c61850ce4d097bfc02064cf880; source_id src_case_rol_aaer4294_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: AAER para 16: the reserve reduction

> Later that same day, on April 8, 2016, Northen directed a $1.3 million reduction of the termite reserve account.

### 3. Proposed answer (UNREVIEWED draft by the assistant)

- **Proposed answer:** true
- **Proposed explanation:** DRAFT: The passage presents Q1 2016 as the 40th consecutive quarter of improved revenue and earnings, with EPS up from $0.14 to $0.15. The order finds Q1 2016 net income and EPS were misstated because reserves were reduced to reach consensus; without the reductions EPS would have been $0.14, equal to the prior-year quarter.

### 4. Known ambiguity

- Decisive evidence (the reserve reductions and the $0.14 counterfactual) is NOT in the passage; a passage-only reader cannot detect the problem.
- The documented problem concerns the reported EPS figure and the 'improved earnings' impression; the passage's net-income comparison ($31.9M vs $30.3M) may still have been an improvement without the reductions (not computed in the collected evidence).
- Numeric-misstatement boundary: like Mattel Task 2, but here the order describes intentional earnings management by the CFO.

### 5. Assistant's preliminary view of the three questions (NOT a review)

| Question | Preliminary | Why |
|---|---|---|
| A. Proposed answer supported by the full annotation evidence? | unclear | Strong for 'reported EPS and the improvement impression were affected by unsupported reserve reductions'. The order does not say the streak claim is false for net income; without the reductions EPS equals the prior year's $0.14, but net income may still have exceeded $30.3M (not computed). |
| B. Needed evidence available in the model-visible input? | no | The decisive facts are outside the passage. |
| C. Belongs in this benchmark task? (core / boundary / out_of_scope / unclear) | boundary | Documented misleading impression (consistent earnings growth) but the decisive evidence is a hidden number; similar to Mattel Task 2 except that the order describes intentional earnings management. |

### 6. What you must decide

- Is the 'consecutive improvement' framing the misleading impression, or only the misstated EPS figure?
- Is an item whose decisive evidence is outside the passage acceptable?

#### The three separate questions (fill in the ADJUDICATION sheet row)

- A. Is the PROPOSED answer supported by the FULL annotation evidence (all documents above, inside or outside the model input)? → `annotation_supported`: yes / no / unclear
- B. Is the evidence NEEDED to reach that answer available in the MODEL-VISIBLE input? → `input_evidence_sufficient`: yes / no / unclear
- C. Does this example BELONG in this benchmark task as the task is defined? → `task_fit`: core / boundary / out_of_scope / unclear
- Then `reviewer_decision`: approve / revise / reject / escalate; plus `reviewer_label`, `reviewer_explanation` (only with revise), `supporting_evidence_ids`, `reviewer_background`, `reviewer_comment`.
- A and B and C are different questions: an item can be supported (A=yes) yet impossible to answer from its input (B=no), and either can hold for an item that is out of scope (C).

## Example 10 of 10 — Rollins, Inc.: Task 3 (fraud pattern)

- **Example ID:** ex_case_rol_aaer4294_t3
- **Case:** Rollins, Inc. (CIK 0000084839)
- **Enforcement release:** AAER-4294, dated 2022-04-18: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- **Release status:** Findings made pursuant to the respondents' Offers of Settlement, accepted by the Commission; respondents consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
- **Status of this example:** UNREVIEWED draft

The model reads that the CFO reduced corporate-level reserves at quarter-end in two quarters so EPS would match analyst consensus. Proposed: EARNINGS_SMOOTHING; ACCOUNTING_ESTIMATE is an equally explicit alternative.

### 1. What the model would see (exact model-visible input)

**misconduct_description**

```text
This matter involves improper earnings management practices by Rollins, Inc. (“Rollins”). During the quarterly close process in two quarters—the first quarter of 2016 and the second quarter of 2017—Rollins’ then-Chief Financial Officer, Paul Edward Northen, directed reductions to certain corporate-level accounting reserves for the purpose of enabling the company to publicly report earnings per share (“EPS”) in line with research analysts’ consensus estimates. At the time that Northen directed reductions to the reserve accounts, he was aware that the company’s preliminary earnings results were close to, but short of, consensus EPS estimates. Northen directed the reduction in the accounting reserve accounts, which had the effect of increasing the company’s net income, toward the very end of the quarterly close process, without conducting an analysis of the appropriate accounting criteria under generally accepted accounting principles (“GAAP”) and without adequately memorializing the basis for his decision to reduce the accounting reserves at issue. Had these reserves not been reduced, Rollins would have missed consensus EPS estimates in the two quarters by one penny.
```

The model receives these fields inside the paper's fixed prompt template; the complete rendered prompt is in Appendix A.

#### What the input does and does not contain (assistant)

- CONTAINS: AAER ¶1: improper earnings management; reserve reductions directed by the CFO for the purpose of reporting EPS in line with consensus; without them EPS would have missed by one penny in both quarters.
- MISSING: The order's footnote defining 'cookie jar' reserve accounting and the specific reserve amounts (evidence, not input).

### 2. Evidence

#### Source of the model-visible input (the model sees this text)

**[model-visible source]**

- Evidence ID: ev_case_rol_aaer4294_rol_a1
- Document: AAER order — dated 2022-04-18
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- Where in the document: page 2 of 11; order paragraph ≈1 (approximate; check the page)
- How to find it: search the source for: “This matter involves improper earnings management practices by Rollins,…”
- Local reference: data/versions/v1_draft/text/7d4a6452ed298b1995a023d3982f92c0f9da9700674d63cabbf43d173e4f25b0.txt, characters 1952–3137; original bytes: data/versions/v1_draft/raw/c8/c842e3195c41a79f0a926f0dbd2b54a2f32400c61850ce4d097bfc02064cf880; source_id src_case_rol_aaer4294_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: AAER summary para 1

> This matter involves improper earnings management practices by Rollins, Inc. (“Rollins”). During the quarterly close process in two quarters—the first quarter of 2016 and the second quarter of 2017—Rollins’ then-Chief Financial Officer, Paul Edward Northen, directed reductions to certain corporate-level accounting reserves for the purpose of enabling the company to publicly report earnings per share (“EPS”) in line with research analysts’ consensus estimates. At the time that Northen directed reductions to the reserve accounts, he was aware that the company’s preliminary earnings results were close to, but short of, consensus EPS estimates. Northen directed the reduction in the accounting reserve accounts, which had the effect of increasing the company’s net income, toward the very end of the quarterly close process, without conducting an analysis of the appropriate accounting criteria under generally accepted accounting principles (“GAAP”) and without adequately memorializing the basis for his decision to reduce the accounting reserves at issue. Had these reserves not been reduced, Rollins would have missed consensus EPS estimates in the two quarters by one penny.

#### Gold-supporting evidence: kept OUT of the model input

**[gold-supporting evidence (hidden from model); stored role: label support]**

- Evidence ID: ev_case_rol_aaer4294_rol_cookie
- Document: AAER order — dated 2022-04-18
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- Where in the document: page 4 of 11; order paragraph ≈13 (approximate; check the page)
- How to find it: search the source for: ““Cookie jar” reserve accounting is a practice by which…”
- Local reference: data/versions/v1_draft/text/7d4a6452ed298b1995a023d3982f92c0f9da9700674d63cabbf43d173e4f25b0.txt, characters 10888–11276; original bytes: data/versions/v1_draft/raw/c8/c842e3195c41a79f0a926f0dbd2b54a2f32400c61850ce4d097bfc02064cf880; source_id src_case_rol_aaer4294_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: Order footnote 3 defines cookie-jar reserve accounting (relevant to the EARNINGS_SMOOTHING vs ACCOUNTING_ESTIMATE overlap)

> “Cookie jar” reserve accounting is a practice by which companies manipulate earnings by overaccuring reserve accounts in good quarters, and reducing the accruals in lean quarters to meet earnings targets. See United States v. Rand, 835 F.3d 451, 456 (4th Cir. 2016) (“It is not appropriate to increase or decrease funds in reserve accounts to understate or inflate its actual earnings.”)

**[gold-supporting evidence (hidden from model); stored role: label support]**

- Evidence ID: ev_case_rol_aaer4294_rol_a16
- Document: AAER order — dated 2022-04-18
- URL: https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf
- Where in the document: page 5 of 11; order paragraph ≈16 (approximate; check the page)
- How to find it: search the source for: “Later that same day, on April 8, 2016, Northen…”
- Local reference: data/versions/v1_draft/text/7d4a6452ed298b1995a023d3982f92c0f9da9700674d63cabbf43d173e4f25b0.txt, characters 12499–12611; original bytes: data/versions/v1_draft/raw/c8/c842e3195c41a79f0a926f0dbd2b54a2f32400c61850ce4d097bfc02064cf880; source_id src_case_rol_aaer4294_aaer
- Automated check: quotation found in the extracted text (verified_normalized); this does NOT prove the quote supports any answer
- Annotator note: AAER para 16: the reserve reduction

> Later that same day, on April 8, 2016, Northen directed a $1.3 million reduction of the termite reserve account.

### 3. Proposed answer (UNREVIEWED draft by the assistant)

- **Proposed answer:** EARNINGS_SMOOTHING
- **Proposed explanation:** DRAFT: The CFO directed reductions to corporate-level reserves at quarter-end so reported EPS would meet analyst consensus (a 'cookie-jar' reserve practice), matching the EARNINGS_SMOOTHING definition's mention of cookie-jar reserves and meeting performance targets.

### 4. Known ambiguity

- Strong overlap with ACCOUNTING_ESTIMATE, whose definition lists 'improper reserve releases' and 'allowance manipulation'. Both definitions describe this conduct; the choice turns on whether the dominant mechanism is the reserve estimate or the target-driven earnings management. Reviewer judgement required.
- The order describes reserve reductions in two separate quarters to hit EPS targets; it does not describe income being shifted between periods as in classic smoothing.
- The order describes releases in two separate quarters to hit targets; it does not describe income being moved between periods as in classic smoothing.
- Alternative Task 3 categories noted by the drafter: ACCOUNTING_ESTIMATE

### 5. Assistant's preliminary view of the three questions (NOT a review)

| Question | Preliminary | Why |
|---|---|---|
| A. Proposed answer supported by the full annotation evidence? | unclear | Coherent mechanism, but two of the five definitions name it explicitly: 'cookie-jar reserves ... meet performance targets' (EARNINGS_SMOOTHING) and 'improper reserve releases ... used to affect reported earnings' (ACCOUNTING_ESTIMATE). |
| B. Needed evidence available in the model-visible input? | yes | The input states the mechanism. |
| C. Belongs in this benchmark task? (core / boundary / out_of_scope / unclear) | boundary | Real overlap between two categories; dominant mechanism is a reviewer judgement. Do not force one. |

### 6. What you must decide

- Which is the dominant mechanism: target-driven earnings management via reserves (EARNINGS_SMOOTHING) or improper reserve releases (ACCOUNTING_ESTIMATE)?
- Is the item in scope if reviewers cannot agree on one label?

#### The three separate questions (fill in the ADJUDICATION sheet row)

- A. Is the PROPOSED answer supported by the FULL annotation evidence (all documents above, inside or outside the model input)? → `annotation_supported`: yes / no / unclear
- B. Is the evidence NEEDED to reach that answer available in the MODEL-VISIBLE input? → `input_evidence_sufficient`: yes / no / unclear
- C. Does this example BELONG in this benchmark task as the task is defined? → `task_fit`: core / boundary / out_of_scope / unclear
- Then `reviewer_decision`: approve / revise / reject / escalate; plus `reviewer_label`, `reviewer_explanation` (only with revise), `supporting_evidence_ids`, `reviewer_background`, `reviewer_comment`.
- A and B and C are different questions: an item can be supported (A=yes) yet impossible to answer from its input (B=no), and either can hold for an item that is out of scope (C).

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

#### ex_case_khc_aaer4248_t3

```text
You are a forensic accounting analyst.
Case narrative:
This matter concerns a multi-year expense management scheme by KHC’s procurement division to improperly reduce KHC’s cost of goods sold and achieve cost savings that were externally touted to the market and internally tied to performance-based targets. The misconduct resulted in KHC reporting inflated earnings before interest, taxes, depreciation and amortization (“EBITDA”), a key performance metric for investors. [...] In accordance with accounting principles generally accepted in the United States (“Generally Accepted Accounting Principles” or “U.S. GAAP”), if the upfront cash and discounts are tied to future commitments, then the expense savings must be recognized over the period the future obligations are satisfied. Procurement division employees, however, negotiated and maintained false and misleading supplier contracts that made it appear as if expense savings were provided in exchange for past or same-year events performed by KHC, when, in reality, they were upfront payments in exchange for a future benefit from KHC, in order to improperly recognize costs savings prematurely. [...] Over the Relevant Period, KHC entered into approximately 59 transactions which were improperly recognized as a result of the false and misleading documentation negotiated and generated by procurement division employees. Had these transactions been properly documented and accounted for, KHC’s cost of goods sold during that period would have been approximately $50 million higher than reported.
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

#### ex_case_rol_aaer4294_t2

```text
You are a financial disclosure analyst.
Input passage:
On April 27, 2016, the Company reported its 40th consecutive quarter of improved revenue and earnings with net income of $31.9 million for the first quarter ended March 31, 2016, as compared to $30.3 million for the prior year quarter, a 5.4% improvement. Revenues increased by 6.6% to $352.7 million for the first quarter 2016 as compared to $330.9 million for the prior year first quarter. The exchange rate of the Canadian and Australian dollars to U.S. dollars reduced revenues and earnings by $9.0 million and $1.5 million, respectively. Net income for 2016 did not include a favorable non- recurring tax adjustment present in 2015’s net income. Earnings for the quarter ended March 31, 2016 increased to $0.15 per diluted share, as compared to $0.14 per diluted share for the same period in 2015.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

#### ex_case_rol_aaer4294_t3

```text
You are a forensic accounting analyst.
Case narrative:
This matter involves improper earnings management practices by Rollins, Inc. (“Rollins”). During the quarterly close process in two quarters—the first quarter of 2016 and the second quarter of 2017—Rollins’ then-Chief Financial Officer, Paul Edward Northen, directed reductions to certain corporate-level accounting reserves for the purpose of enabling the company to publicly report earnings per share (“EPS”) in line with research analysts’ consensus estimates. At the time that Northen directed reductions to the reserve accounts, he was aware that the company’s preliminary earnings results were close to, but short of, consensus EPS estimates. Northen directed the reduction in the accounting reserve accounts, which had the effect of increasing the company’s net income, toward the very end of the quarterly close process, without conducting an analysis of the appropriate accounting criteria under generally accepted accounting principles (“GAAP”) and without adequately memorializing the basis for his decision to reduce the accounting reserves at issue. Had these reserves not been reduced, Rollins would have missed consensus EPS estimates in the two quarters by one penny.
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
| src_case_sncr_aaer4302_aaer | AAER order — dated 2022-06-07 | https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf | 8ca45be5da51506c | data/versions/v1_draft/raw/8c/8ca45be5da51506cba0d5326d16a68246d65c51edcf1991478d1c300087ab0e3 |
| src_case_sncr_aaer4302_orig10k | 10-K FY2016 (original) — dated 2017-02-27, accession 0001131554-17-000037 | https://www.sec.gov/Archives/edgar/data/1131554/000113155417000037/sncr-12311610xk.htm | 98f40a2d419dc4a9 | data/versions/v1_draft/raw/98/98f40a2d419dc4a995549904a24ff7ca1471a2789092999b9ebccaad85c835c9 |
| src_case_sncr_aaer4302_rest10k | 10-K FY2017 (contains restated FY2015/FY2016; filed late) — dated 2018-07-02, accession 0001131554-18-000025 | https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm | 801cff0b92091e6e | data/versions/v1_draft/raw/80/801cff0b92091e6ef775d7d559e3956c709f50df87e322cc17e0f2398ed959d9 |
| src_case_cmp_aaer4340_aaer | AAER order — dated 2022-09-23 | https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf | e996053056c0fcaf | data/versions/v1_draft/raw/e9/e996053056c0fcaf3542a2b9f7e2ef9a17e2aaa90dff7aec9e40213ec13f9997 |
| src_case_cmp_aaer4340_orig10k | 10-K FY2017 (screened; hedged cost-savings statement; not a charged statement) — dated 2018-02-27, accession 0001227654-18-000031 | https://www.sec.gov/Archives/edgar/data/1227654/000122765418000031/cmp-20171231x10k.htm | 837d7270edcbc699 | data/versions/v1_draft/raw/83/837d7270edcbc69985bb3ff5cde3ed5d50273f1afd7c871ac4c4e001e0f19143 |
| src_case_mat_aaer4355_aaer | AAER order — dated 2022-10-21 | https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf | 594bbdd52b936e23 | data/versions/v1_draft/raw/59/594bbdd52b936e2368da8d50549c1cd30d382f770ca20e833243a50f93acc336 |
| src_case_mat_aaer4355_orig10q | 10-Q Q3 2017 (original) — dated 2017-10-26, accession 0001628280-17-010230 | https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm | 35222eb20ca96d8f | data/versions/v1_draft/raw/35/35222eb20ca96d8fceba6e5939e2bab9e1d058e51e14128ee31c8da1e8e6c90e |
| src_case_mat_aaer4355_amend10ka | 10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items) — dated 2019-11-12, accession 0001628280-19-013975 | https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm | b4e1ea142d06bc06 | data/versions/v1_draft/raw/b4/b4e1ea142d06bc06ca568df66ecad78537ef57302ed3d2b65593578455b36f97 |
| src_case_khc_aaer4248_aaer | AAER order (corrected) — dated 2021-09-03 | https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf | 6a707435b3af5def | data/versions/v1_draft/raw/6a/6a707435b3af5defab6db83141873339acfe3d1af287fef949ef72b21265df51 |
| src_case_khc_aaer4248_orig10k | 10-K FY2017 (original) — dated 2018-02-16, accession 0001637459-18-000015 | https://www.sec.gov/Archives/edgar/data/1637459/000163745918000015/form10-k2017.htm | 2645b00b5f2c5723 | data/versions/v1_draft/raw/26/2645b00b5f2c5723a6410c8df5a2575ad245ccaefcef462c206b61ca2ed1fb94 |
| src_case_khc_aaer4248_rest10k | 10-K FY2018 (contains the restatement of FY2015-FY2018 quarters) — dated 2019-06-07, accession 0001637459-19-000049 | https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm | 2639316a15ec1ca8 | data/versions/v1_draft/raw/26/2639316a15ec1ca846f3b7cd2c02a2cc65ea01e283ccf67996891acd6027f327 |
| src_case_rol_aaer4294_aaer | AAER order — dated 2022-04-18 | https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf | c842e3195c41a79f | data/versions/v1_draft/raw/c8/c842e3195c41a79f0a926f0dbd2b54a2f32400c61850ce4d097bfc02064cf880 |
| src_case_rol_aaer4294_orig10q | 10-Q Q1 2016 (original; the order says it contained misstated net income and EPS) — dated 2016-04-28, accession 0001552781-16-001596 | https://www.sec.gov/Archives/edgar/data/84839/000155278116001596/e00254_rol-10q.htm | 7bb0611ef35f2d73 | data/versions/v1_draft/raw/7b/7bb0611ef35f2d7321b8a21cd3b25a990670a25b24846dd03e44aa84d71da5ec |
