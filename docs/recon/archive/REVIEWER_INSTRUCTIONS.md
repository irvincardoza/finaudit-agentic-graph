# Reviewer instructions (v1 review packet, dataset v0)

> **Update (audit v3):** for dataset `data/recon/v2_draft` use the decision rules in `docs/recon/annotation/GUIDELINE.md` (rule IDs
> such as T1-R2 or T3-R2) and the per-example audit in `data/recon/review/archive/v3/AUDIT.md`. Re-export the sheet with
> `afb review-export data/recon/v2_draft --out data/recon/review/archive/v3 --all`. The audit's verdicts are recommendations, not decisions.

Read this before opening `data/recon/review/archive/v1/REVIEW_PACKET_blind.html` (or `.md`).

## 1. What this is, and what it is not
* You are checking **7 draft examples** built from three real public SEC enforcement cases (Synchronoss, Compass Minerals, Mattel). The drafts, proposed answers and explanations were written by an AI coding assistant. **They are all unreviewed and may be wrong.** Nothing is approved. Nothing becomes a "gold" answer until a real reviewer decides.
* This project is an **independent reconstruction inspired by** the AuditFraudBench paper. It does not contain the authors' data.
* Your answers are **annotation metadata**. They are not new answer options for a model. Task 3 still has exactly five labels.
* **No reliability claim is made.** Agreement between reviewers (or between you and the assistant) has not been measured, and one reviewer's decisions do not establish that a label is correct.
* The packet does not describe any reviewer as an accounting expert. Please record your real background in `reviewer_background` (for example "finance MBA student", "CPA", "securities lawyer", "not stated"). If a question needs technical accounting or securities-law knowledge you do not have, use `unclear` or `escalate`. That is a good outcome, not a failure.

## 2. Workflow (two passes)
1. **Pass 1: blind.** Use `REVIEW_PACKET_blind.*` and `review_sheet_blind.csv`. You do not see the assistant's proposed answer, explanation, notes or opinions. Give your own answer to each task and judge questions B and C below. Do this before pass 2.
2. **Pass 2: adjudication.** Use `REVIEW_PACKET_adjudication.*` and `review_sheet_adjudication.csv`. Now you see the proposal, known ambiguities and the assistant's *preliminary* view. Answer questions A, B and C separately and choose a decision.
3. The blind sheet is kept for comparison; it is **never imported as an approval**. Only the adjudication sheet can be imported (`afb review-import`), and only rows where you wrote a `reviewer_decision`, your name, the date and your background are imported. The software never fills these in for you.
4. Do not edit the model-visible input text. If you think the input itself is wrong, say so in `reviewer_comment` and choose `revise` or `reject`.

## 3. The three tasks (what a model would be asked)
| Task | The model sees | It must answer | In the paper's wording |
|---|---|---|---|
| 1 Profit Source Attribution | original figures, restated figures, management's explanation | `attribution_correct` true/false + short explanation | Correct vs Misleading (paper §2.1) |
| 2 Misleading Narrative Detection | **only** one passage from the original filing | `is_misleading` true/false + short explanation | Misleading vs Not Misleading |
| 3 Fraud Pattern Classification | a description of the misconduct | one of five `fraud_category` values + short explanation | dominant mechanism of the misconduct |

Two readings of Task 1 exist and have **not** been settled (see the packet, Synchronoss Task 1): (R1) does the narrative explain the change *from reported to restated*, or (R2) did management correctly identify the *true driver* of the reported performance? Note which reading you used in `reviewer_comment`.

## 4. The five Task 3 categories (the paper's definitions, unchanged)
1. **REVENUE_TIMING**: "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met."
2. **ACCOUNTING_ESTIMATE**: "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings."
3. **EARNINGS_SMOOTHING**: "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results."
4. **EXPENSE_DEFERRAL**: "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses."
5. **NARRATIVE_DISTORTION**: "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Paper §2.3.3: for cases involving several forms of misconduct, the annotators chose "the dominant mechanism based on the enforcement record and the primary impact on reported performance". Do **not** invent a sixth label such as "other" or "none". If nothing fits, say so with `task_fit = out_of_scope` or `unclear` and explain.

## 5. How to inspect the supporting evidence
For every quotation the packet gives: an **Evidence ID**, the **document** (form, date, accession), the **URL**, **where in the document** (PDF page and approximate order paragraph; for HTML filings the nearest 'Item' heading found automatically and how far through the document), a **search phrase**, and the **local file** (the exact downloaded bytes and the extracted text with character offsets).
1. Open the URL (SEC.gov) or the local original file. Find the passage with the search phrase. Do not rely only on the packet's copy.
2. Confirm the quotation says what the packet claims and read a few sentences before and after it (context can change the meaning).
3. "Automated check: quotation found in the extracted text" only means the words are in the document. It does **not** mean the quotation supports any answer.
4. Evidence is split into (a) text the model sees and (b) evidence the model does **not** see. Keep these separate in your mind: question A concerns all evidence, question B only what the model sees.
5. Only list in `supporting_evidence_ids` the IDs you actually relied on.

## 6. Checking amounts and periods (do this for every number)
* **Units:** the tables are in USD thousands unless the text says millions. Check that "$664.5 million" and "664,510" are the same figure.
* **Period:** quarter (three months) vs nine months vs fiscal year; fiscal year labels; which column is which (the packet explains the column order next to each table row).
* **Version:** "As previously reported" / "original" vs "As restated" / "As revised". An amendment (10-K/A) is not automatically a restatement; read what it says it changes.
* **Same measure:** make sure the reported and restated numbers describe the same line item and basis (for example a discontinued-operations adjustment can change comparatives).
* **Recompute** every difference and percentage the packet shows. If your number differs, write it down.
* **Sign and direction:** loss vs income; "understated" vs "overstated"; expense vs benefit.
* If the restated column also contains unrelated corrections, say so and note whether the difference can still be attributed to the cause being discussed.

## 7. Allegations vs findings vs admissions
* These SEC orders are **settled administrative orders**. The company consented to the order "without admitting or denying the findings herein" (except for jurisdiction). The "findings" are the Commission's statements in the order, made pursuant to the settlement and **not binding on any other person**.
* An **allegation** is a claim not yet decided; a **finding** is a conclusion in the order; an **admission** is the party saying it is true. None of the three orders contains an admission of the findings.
* Distinguish who said what: the SEC order, the company's own filing (for example a restatement note), the audit committee's investigation as *reported* in either, and the packet's drafter. Do not treat one source's statement as another's.

## 8. Error vs fraud (do not infer intent)
* An accounting error, a control weakness, a restatement or an SEC order is **not** by itself evidence of fraud or of intent to deceive.
* Some provisions the SEC cites do not require intent (the Mattel order states that the §17(a)(2)/(3) findings "may rest on a finding of negligence"). Others, such as §10(b), involve fraud. Record which provisions the order cites, but do not decide intent yourself.
* Preserve what the sources say about fraud exactly. For Mattel the order and the 10-K/A say the audit committee/investigation "did not find that management had engaged in fraud". Do not turn that into a statement about what management knew.
* Category definitions that include intent words ("manipulation", "designed to", "intended to distort") should only be used when the source supports that intent; otherwise flag `boundary` or `out_of_scope`.

## 9. Overlapping categories and multi-mechanism cases
* Decide the **dominant** mechanism **for the input the model sees** (Task 3). Then, separately, say if the full order contains other mechanisms.
* If two categories fit, choose the better one for `reviewer_label` and name the runner-up in `reviewer_comment` ("secondary: EXPENSE_DEFERRAL because…"). Do not choose two labels.
* If you could defend three or more categories, or none, mark `task_fit = boundary` or `out_of_scope` and explain. Do not force a category merely because five are available.
* Do not create extra near-duplicate items from one order to increase the sample; additional items from the same company or event must be separate mechanisms and are kept in the same group when data are split.

## 10. When to escalate rather than guess
Choose `escalate` (and say why) when: the answer depends on technical accounting or tax rules you cannot verify (for example software revenue recognition, valuation allowances); you cannot tell if an amount is comparable across versions; the source quotations seem inconsistent; the task wording leaves two readings and you cannot choose; a category question turns on intent that the sources do not state; or you are not confident. `escalate` never creates a gold label.

## 11. The review fields (all are metadata, not model outputs)
| Field | Allowed values | Meaning |
|---|---|---|
| `annotation_supported` | yes / no / unclear | **Question A.** Is the *proposed* answer supported by the **full** annotation evidence (all documents in the packet, including what the model does not see)? Adjudication sheet only. |
| `input_evidence_sufficient` | yes / no / unclear | **Question B.** Could a careful reader reach the answer from the **model-visible input alone**, without outside knowledge? |
| `task_fit` | core / boundary / out_of_scope / unclear | **Question C.** Does this example belong in this benchmark task as defined? `core` = squarely the intended kind of item; `boundary` = arguably in scope but unusual or dependent on a rule/interpretation; `out_of_scope` = tests something else; `unclear` = cannot tell. |
| `reviewer_label` | Task 1/2: true / false; Task 3: one of the five | In the **blind** sheet: your own answer. In the **adjudication** sheet: only with `revise`. |
| `reviewer_explanation` | free text | Your explanation (adjudication: only with `revise`). |
| `supporting_evidence_ids` | evidence IDs, comma-separated | The evidence you actually relied on. |
| `reviewer_decision` | approve / revise / reject / escalate | Adjudication sheet only. `approve` = accept the proposed answer as is (requires A, B and C filled in and cannot be used if A=no or C=out_of_scope). `revise` = accept the example with your changed label/explanation. `reject` = do not use. `escalate` = needs someone with more expertise. |
| `reviewer_background` | free text | Your real background; "not stated" is acceptable. Required. |
| `reviewer_comment` | free text | Reasoning, reading of Task 1 used, secondary category, amounts you recomputed. |
| `reviewer_name`, `reviewed_at` | text, ISO date | Required whenever you make a decision. |

**A, B and C are different questions.** An item can be well supported (A=yes) but impossible to answer from its input (B=no), and either can hold for an item that does not belong in the task (C).

## 12. Specific items to look at carefully
* **Mattel Task 1** is DISPUTED: the proposed answer depends on a rule (incorrect *amount* vs incorrect *driver*) that is only a proposal. Do not treat the rule as approved.
* **Mattel Task 2** may test a numerical error rather than misleading framing.
* **Mattel Task 3** may not fit any of the five categories cleanly.
* **Synchronoss Task 2**: decide what part of the problem could be seen from the passage alone and what could not; missing outside information is not the same as a reasoning failure.
* **Compass Task 3**: the order has several separate findings; judge the label against the input shown and note the others.

## 13. After you finish
Return the filled adjudication sheet (and the blind sheet). A maintainer runs `afb review-import`. Reviewed examples can then be considered for a pilot; **no model will be run on unreviewed examples** in a formal evaluation.
