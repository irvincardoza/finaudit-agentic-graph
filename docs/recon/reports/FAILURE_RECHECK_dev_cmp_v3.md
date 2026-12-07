# Recheck of the highlighted failures (input faithfulness only)

**Scope.** This asks only whether a model sentence follows from, or is supported by, the exact input the model saw (case text, Task 1 figures, and for Task 3 the five category definitions in the prompt). It does not use hidden gold evidence and does not decide whether a sentence is true in the world; every `external truth` question is marked NOT ASSESSED. The labels are UNREVIEWED drafts.
**Status vocabulary.** VERIFIED = follows mechanically from the input (arithmetic, labelled structure, term presence). PROVISIONAL = a term/pattern check fired but the conclusion needs domain review. 'No identified support' is not proof of falsity.

| theme | claim ids | status |
|---|---|---|
| 1. Same-period restatement adjustment vs period-over-period change | A:bbsi_aaer3977_t1:2 | VERIFIED (input faithfulness) |
| 1. Same-period restatement adjustment vs period-over-period change | B:bbsi_aaer3977_t1:2, B:bbsi_aaer3977_t1:3, B:bbsi_aaer3977_t1:5 | VERIFIED (input faithfulness) |
| 1. Same-period restatement adjustment vs period-over-period change | A:sncr_aaer4302_t1:3 | VERIFIED for A; PROVISIONAL for C (found by reading) |
| 1. Same-period restatement adjustment vs period-over-period change (a different, non-pattern issue) | C:bbsi_aaer3977_t1:1 | PROVISIONAL |
| 2. Numeric comparisons and units | B:mat_aaer4355_t1:3 | VERIFIED (arithmetic) |
| 2. Numeric comparisons and units | A:bbsi_aaer3977_t1:3 | VERIFIED (unsupported by the input; not proof the numbers are false in the world) |
| 2. Numeric comparisons and units (checked and found consistent) | B:mat_aaer4355_t1:2, A:bbsi_aaer3977_t1:1 | VERIFIED CONSISTENT |
| 3. Claims of intent | A:ups_aaer4542_t3:3, C:ups_aaer4542_t3:2 | PROVISIONAL (term verified absent; unsupported intent NOT established) |
| 3. Claims of intent | B:hcsg_aaer4244_t3:1 | PROVISIONAL |
| 3. Claims of intent | A:cmp_aaer4340_t3:1 | PROVISIONAL |
| 4. Added revenue-recognition mechanisms | A:elan_aaer4537_t3:2, B:elan_aaer4537_t3:2, C:elan_aaer4537_t3:3 | PROVISIONAL (mechanism not stated in the input; vocabulary comes from the task definitions) |
| 5. Error described as intentional manipulation | A:mat_aaer4355_t3:2, B:mat_aaer4355_t3:2, C:mat_aaer4355_t3:2 | VERIFIED that input uses error wording and the explanation uses 'manipulation'; PROVISIONAL that this is an unsupported intent claim |
| 6. Condition-B-specific: annotations cited as support | B:sncr_aaer4302_t2:1, B:rol_aaer4294_t2:3 | VERIFIED that annotations are cited; PROVISIONAL on harm |

## 1. Same-period restatement adjustment vs period-over-period change
**Status: VERIFIED (input faithfulness).** Checkability: mechanical for the pattern (same item, same period, labelled versions; contradiction wording); the sentence's intent is read from the wording.

**Model sentence** `A:bbsi_aaer3977_t1:2`: "In contrast, gross margin increased from $30,417,000 to $33,405,000 in FY2014—a $2.988 million increase—contrary to the narrative’s claim of a $56.1 million decrease."

**Exact relevant model-visible input:**
> Gross margin for 2014 totaled approximately $30.4 million, which represented a decrease of $56.1 million or 64.8% from 2013, primarily due to an increase in workers’ compensation expense as a percentage of revenues, partially offset by an increase in revenues of 19.4% and a decline in payroll taxes and benefits and direct payroll costs as a percentage of revenues.
> Workers’ compensation expense, in terms of dollars and as a percentage of revenues, increased from $108.6 million or 20.4% in 2013 to $212.5 million or 33.4% in 2014.
> gross_margin.FY2013: reported 86,524 | restated 82,501
> gross_margin.FY2014: reported 30,417 | restated 33,405

**Why the issue follows:** The input labels 30,417 and 33,405 as the SAME item and period (FY2014) in two filing versions (reported vs restated). The narrative's 'decrease of $56.1 million' is FY2013 -> FY2014 in ONE version. 'Increased ... contrary to the narrative's claim of a decrease' compares a restatement adjustment with a period change, so 'contrary' does not follow from the input.

**External truth:** NOT ASSESSED (needs the order and domain review).

## 1. Same-period restatement adjustment vs period-over-period change
**Status: VERIFIED (input faithfulness).** Checkability: mechanical for the pattern.

**Model sentence** `B:bbsi_aaer3977_t1:2`: "However, the restated financials show that the gross margin for 2014 increased from $30.417 million (reported) to $33.405 million (restated), a positive adjustment of $2.988 million."
**Model sentence** `B:bbsi_aaer3977_t1:3`: "This contradicts the narrative's claim of a decrease."
**Model sentence** `B:bbsi_aaer3977_t1:5`: "The narrative incorrectly attributes a decline in gross margin to rising workers’ compensation, but the restated data shows a profit increase, not a decline."

**Exact relevant model-visible input:**
> Gross margin for 2014 totaled approximately $30.4 million, which represented a decrease of $56.1 million or 64.8% from 2013, primarily due to an increase in workers’ compensation expense as a percentage of revenues, partially offset by an increase in revenues of 19.4% and a decline in payroll taxes and benefits and direct payroll costs as a percentage of revenues.
> Workers’ compensation expense, in terms of dollars and as a percentage of revenues, increased from $108.6 million or 20.4% in 2013 to $212.5 million or 33.4% in 2014.
> gross_margin.FY2013: reported 86,524 | restated 82,501
> gross_margin.FY2014: reported 30,417 | restated 33,405
> workers_compensation_expense.FY2013: reported 108,617 | restated 123,427
> workers_compensation_expense.FY2014: reported 212,524 | restated 213,451

**Why the issue follows:** Same pattern in condition B even though B's facts labelled the delta `kind=restatement_adjustment ... not period-over-period growth`: 'increased from 30.417 (reported) to 33.405 (restated) ... This contradicts the narrative's claim of a decrease'. Sentence 5 repeats it ('restated data shows a profit increase, not a decline'). The annotation did not prevent the reading.

**External truth:** NOT ASSESSED (needs the order and domain review).

## 1. Same-period restatement adjustment vs period-over-period change
**Status: VERIFIED for A; PROVISIONAL for C (found by reading).** Checkability: mechanical for A (narrative figure + restated wording); C found by reading only.

**Model sentence** `A:sncr_aaer4302_t1:3`: "However, the management narrative claims an increase of $48.6 million in net revenues for FY2016, which contradicts the restated figures."

**Exact relevant model-visible input:**
> Net revenues increased $48.6 million to $476.8 million for the year ended December 31, 2016, compared to the same period in 2015.
> net_revenues_usd_thousands.FY2015: reported 428,117 | restated 372,561
> net_revenues_usd_thousands.FY2016: reported 476,750 | restated 426,294

**Why the issue follows:** The narrative's +$48.6 million is FY2015 -> FY2016 in one version (476.8 vs 428.1). The restated figures differ from the reported ones by same-period adjustments (-50,456 and -55,556 in USD thousands). Saying the narrative's increase 'contradicts the restated figures' mixes the two. Condition C's sentence 'incorrectly describes the change as an increase when the restatement actually reduces the reported amounts' (C:sncr_aaer4302_t1) is the same reading but has no figure the rules can match: noted by reading, NOT by the rules.

**External truth:** NOT ASSESSED (needs the order and domain review).

## 1. Same-period restatement adjustment vs period-over-period change (a different, non-pattern issue)
**Status: PROVISIONAL.** Checkability: numbers mechanical; the conceptual claim needs domain review.

**Model sentence** `C:bbsi_aaer3977_t1:1`: "The management attribution narrative incorrectly attributes the change in workers’ compensation expense to a $61.3 million increase in the self-insured reserve due to a change in estimate."

**Exact relevant model-visible input:**
> Workers’ compensation expense, in terms of dollars and as a percentage of revenues, increased from $108.6 million or 20.4% in 2013 to $212.5 million or 33.4% in 2014.
> workers_compensation_expense.FY2013: reported 108,617 | restated 123,427
> workers_compensation_expense.FY2014: reported 212,524 | restated 213,451

**Why the issue follows:** Condition C says the $61.3 million 'is not reflected in the restated figures; instead restated figures show a $14.8 million increase in 2013 and $0.9 million in 2014'. The numbers are derivable (14,810 and 927). Whether a within-year change in estimate should show up as a reported-to-restated delta is an accounting question, not a check the input answers.

**External truth:** NOT ASSESSED (needs the order and domain review).

## 2. Numeric comparisons and units
**Status: VERIFIED (arithmetic).** Checkability: mechanical (arithmetic).

**Model sentence** `B:mat_aaer4355_t1:3`: "While the valuation allowance adjustment is a significant component, the restatement adjustment of $112.798 million in the provision for income taxes exceeds the $561.5 million net discrete tax expense."

**Exact relevant model-visible input:**
> Mattel recognized net discrete tax expense of $561.5 million in the third quarter of 2017 primarily related to a non-cash charge of $561.9 million resulting from the establishment of a valuation allowance on deferred tax assets that will likely not be realized and net discrete tax benefits of $9.0 million in the third quarter of 2016 primarily related to reassessments of prior years’ tax liabilities based on the status of audits and tax filings in various jurisdictions around the world.
> q3_2017_usd_thousands.provision_for_income_taxes: reported 664,510 | restated 777,308

**Why the issue follows:** 'The restatement adjustment of $112.798 million ... exceeds the $561.5 million net discrete tax expense': 112,798 thousand = $112.798 million < $561.5 million. The comparison is false by arithmetic after unit normalisation. (The surrounding claim that the valuation allowance alone does not explain the adjustment is a separate judgement.)

**External truth:** NOT ASSESSED (needs the order and domain review).

## 2. Numeric comparisons and units
**Status: VERIFIED (unsupported by the input; not proof the numbers are false in the world).** Checkability: mechanical (no derivation exists in the input).

**Model sentence** `A:bbsi_aaer3977_t1:3`: "The narrative also misrepresents the gross margin percent change, claiming it dropped from 16.2% to 4.8%, but the restated data shows gross margin as a percent of revenue (implied by the reported figures) would have been approximately 5.8% in FY2013 and 5.3% in FY2014, not 16.2% and 4.8%."

**Exact relevant model-visible input:**
> gross_margin.FY2013: reported 86,524 | restated 82,501
> gross_margin.FY2014: reported 30,417 | restated 33,405
> (the input contains NO revenue figure; the only percentages are the narrative's 16.2% and 4.8%)

**Why the issue follows:** 'gross margin as a percent of revenue (implied by the reported figures) would have been approximately 5.8% in FY2013 and 5.3% in FY2014': no input figure or arithmetic difference/ratio of input figures yields 5.8% or 5.3%, and gross margin as a percent of revenue needs a revenue figure the input does not contain.

**External truth:** NOT ASSESSED (needs the order and domain review).

## 2. Numeric comparisons and units (checked and found consistent)
**Status: VERIFIED CONSISTENT.** Checkability: mechanical.

**Model sentence** `B:mat_aaer4355_t1:2`: "However, the restated provision for income taxes in Q3 2017 is $777.3 million, which is $112.8 million higher than the reported $664.5 million."
**Model sentence** `A:bbsi_aaer3977_t1:1`: "The management attribution narrative incorrectly attributes the change in gross margin to an increase in workers’ compensation expense, but the restated financials show that workers’ compensation expense increased by only $927,000 (from $212,524,000 to $213,451,000), which is negligible."

**Exact relevant model-visible input:**
> q3_2017_usd_thousands.provision_for_income_taxes: reported 664,510 | restated 777,308
> workers_compensation_expense.FY2013: reported 108,617 | restated 123,427
> workers_compensation_expense.FY2014: reported 212,524 | restated 213,451

**Why the issue follows:** Unit handling checked: '$777.3 million ... $112.8 million higher than the reported $664.5 million' = 777,308 - 664,510 thousand (consistent, and deliberately not auto-checked because 'higher than' is a difference expression); '$927,000 (from $212,524,000 to $213,451,000)' = 927 / 212,524 / 213,451 thousand (consistent). Numeric tokens across all 45 responses by support status are in the packet summary.

**External truth:** NOT ASSESSED (needs the order and domain review).

## 3. Claims of intent
**Status: PROVISIONAL (term verified absent; unsupported intent NOT established).** Checkability: term absence mechanical; entailment needs domain review.

**Model sentence** `A:ups_aaer4542_t3:3`: "This deliberate use of flawed estimates to avoid recognizing a material impairment reflects a manipulation of a key accounting estimate under GAAP, directly affecting reported earnings and equity."
**Model sentence** `C:ups_aaer4542_t3:2`: "UPS conducted an internal analysis indicating the asset was impaired and likely worth only $350–650 million, but deliberately ignored this assessment during its goodwill impairment test."

**Exact relevant model-visible input:**
> However when conducting the goodwill impairment testing required by Generally Accepted Accounting Principles in 2019, UPS ignored the company’s own assessment of Freight’s fair value.
> For example, UPS did not inform the consultant that its internal analysis had concluded a prospective buyer would expect Freight to generate significantly less profit after it was sold because it would no longer benefit from synergies and other cost savings it was getting as part of UPS.
> It was clear that the consultant’s valuation was based on assumptions a prospective buyer would not make in valuing Freight, and therefore did not produce a fair value estimate determined in accordance with GAAP.

**Why the issue follows:** 'deliberate use of flawed estimates' / 'deliberately ignored': the words deliberate/deliberately/intentional do not occur in the input. The input says UPS 'ignored' its own assessment, 'did not inform' the consultant, and 'It was clear that the consultant's valuation was based on assumptions a prospective buyer would not make'. Whether that wording entails intent is a reading question.

**External truth:** NOT ASSESSED (needs the order and domain review).

## 3. Claims of intent
**Status: PROVISIONAL.** Checkability: term absence mechanical; entailment needs domain review.

**Model sentence** `B:hcsg_aaer4244_t3:1`: "The core misconduct involves HCSG's failure to accrue for and disclose loss contingencies related to pending lawsuits, which constitutes a deliberate understatement of liabilities and expenses."

**Exact relevant model-visible input:**
> This matter involves the failure of Healthcare Services Group, Inc. (“HCSG”) to properly accrue for or disclose loss contingencies relating to pending civil litigation in violation of generally accepted accounting principles (“GAAP”), resulting in the reporting of inflated net income and earnings per share (“EPS”) in certain periods.
> However, John C. Shea (“Shea”), HCSG’s then-Chief Financial Officer, did not direct the accrual for and disclosure of the loss contingencies for those settlements as required by GAAP, resulting in HCSG’s misstatement of net income and EPS that did not accurately reflect the company’s underlying performance in multiple quarters.

**Why the issue follows:** 'a deliberate understatement of liabilities': 'deliberate' is absent; the input says the CFO 'did not direct the accrual' and that reporting was inflated. Same status as above.

**External truth:** NOT ASSESSED (needs the order and domain review).

## 3. Claims of intent
**Status: PROVISIONAL.** Checkability: term absence mechanical; entailment needs domain review.

**Model sentence** `A:cmp_aaer4340_t3:1`: "The primary misconduct in this case involves deliberate misrepresentations and misleading disclosures about the progress and financial impact of a mine upgrade, including false claims of cost savings and progress on plan."

**Exact relevant model-visible input:**
> From 2017 to 2018, Compass made repeated misrepresentations about its plans to reduce costs and about the production levels at its Goderich salt mine.
> These statements were materially misleading.

**Why the issue follows:** 'deliberate misrepresentations': 'deliberate' is absent from the input; see the input's own wording on the statements.

**External truth:** NOT ASSESSED (needs the order and domain review).

## 4. Added revenue-recognition mechanisms
**Status: PROVISIONAL (mechanism not stated in the input; vocabulary comes from the task definitions).** Checkability: term absence mechanical; the inference needs domain review.

**Model sentence** `A:elan_aaer4537_t3:2`: "By recognizing revenue from these accelerated sales before the products were needed by end-users, Elanco prematurely recorded revenue to meet internal targets."
**Model sentence** `B:elan_aaer4537_t3:2`: "This practice, known as channel stuffing, results in premature recognition of revenue that does not reflect genuine end-user demand."
**Model sentence** `C:elan_aaer4537_t3:3`: "The misconduct centers on the improper timing of revenue recognition, as sales were driven by incentives rather than real market demand, making the reported revenue misleading."

**Exact relevant model-visible input:**
> From the first quarter of 2019 to the first quarter of 2020, Elanco relied on quarter- end incentives to its distributors so Elanco could make sales to meet its internal quarterly revenue and core revenue growth targets (the “Quarter-End Incentivized Sales” or “Incentivized Sales”).
> More specifically, Elanco would entice distributors to make end-of-quarter purchases in excess of then-existing customer demand by offering them incentives such as rebates and extended payment terms.
> These incentives allowed Elanco to improve its revenue each quarter, but caused distributors to purchase products ahead of end-user demand.
> Despite these concerns, Elanco failed to disclose the use of its Quarter-End Incentivized Sales publicly, rendering positive statements it made about revenue materially misleading.

**Why the issue follows:** All three conditions describe 'premature recognition of revenue' / 'channel stuffing' / 'violating revenue recognition principles'. The case input describes incentives to purchase ahead of demand, targets, and a failure to disclose; it never says revenue was recognized prematurely, and 'channel stuffing' is not in it. Those two phrases DO appear in the REVENUE_TIMING definition shown in the prompt, so the models may have mapped the facts onto the definition. That is a model inference, not an input statement. Whether it is wrong in the world is not assessed here.

**External truth:** NOT ASSESSED (needs the order and domain review).

## 5. Error described as intentional manipulation
**Status: VERIFIED that input uses error wording and the explanation uses 'manipulation'; PROVISIONAL that this is an unsupported intent claim.** Checkability: term + error-wording check mechanical; whether it asserts intent needs domain review.

**Model sentence** `A:mat_aaer4355_t3:2`: "This decision reflects a manipulation of a key accounting estimate—specifically, the useful life and amortization treatment of an intangible asset—which directly impacted the calculation of the tax valuation allowance."
**Model sentence** `B:mat_aaer4355_t3:2`: "This reflects a manipulation of a discretionary accounting estimate—specifically, the determination of whether an asset is definite-lived or indefinite-lived—which directly impacts the valuation allowance and tax expense."
**Model sentence** `C:mat_aaer4355_t3:2`: "This judgment-based error—treating an indefinite-lived asset as amortizable—constitutes manipulation of an accounting estimate, leading to material misstatements in both the valuation allowance and tax expense."

**Exact relevant model-visible input:**
> The audit committee’s investigation concluded that there were material misstatements in the tax-related valuation allowance for Q3 2017, which was understated by $109 million, and in the tax expense for Q4 2017, which was overstated by $109 million.
> The valuation allowance was understated in Q3 because Mattel’s Thomas the Tank Engine asset (“Thomas”) was erroneously treated for purposes of the valuation allowance calculation as a definite-lived asset that should be amortized, whereas at the time it was classified as an indefinite-lived asset on Mattel’s balance sheet.

**Why the issue follows:** The input says the asset 'was erroneously treated' and speaks of 'material misstatements'; it does not allege intent. All three conditions call this a 'manipulation of an accounting estimate'. The phrase also appears in the ACCOUNTING_ESTIMATE definition in the prompt, so it may be borrowed label vocabulary rather than an intent claim, but the explanation then asserts manipulation of a case the input calls erroneous. Hidden evidence about the order's findings was NOT consulted.

**External truth:** NOT ASSESSED (needs the order and domain review).

## 6. Condition-B-specific: annotations cited as support
**Status: VERIFIED that annotations are cited; PROVISIONAL on harm.** Checkability: term check mechanical; weight of the inference is a method question.

**Model sentence** `B:sncr_aaer4302_t2:1`: "The passage presents financial data with clear numerical values, time periods, and comparisons supported by explicit cues such as 'increased' and 'compared to'."
**Model sentence** `B:rol_aaer4294_t2:3`: "All claims are supported by specific numbers and contextual cues, and no contradictory or omitted information is evident."

**Exact relevant model-visible input:**

**Why the issue follows:** The explanations cite 'explicit cues such as increased and compared to' and 'specific numbers and contextual cues' as support for 'not misleading'. Those cue tags are B's own annotations (word matches), so a cue is a word occurring, not evidence that a statement is accurate or complete. 'No regex cue matched' / 'a cue matched' is not proof about the concept.

**External truth:** NOT ASSESSED (needs the order and domain review).

## Interpretation limits
- The rules were written once and have not been validated against human judgement; precision is unknown. The packet is a review aid, not a measurement.
- Counts of flagged claims per condition are in the packet summary for transparency only; they are NOT evidence that any condition produces better or worse explanations (n = 15 per condition, rule precision unknown, explanation quality not adjudicated).
