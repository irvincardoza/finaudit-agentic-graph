# Example audit (automated checks + audit recommendations)

> **Recommendations only.** Nothing here is a review decision or a gold label; a human decides via `afb review-import`. Rule IDs refer to `docs/ANNOTATION_GUIDELINE.md`.

Dataset `data\versions\v2_draft`, 14 examples; generated 2026-11-16T00:08:13+00:00.
Recommendation author: Claude Code (LLM) audit, 2026-11-15. RECOMMENDATIONS ONLY: not a review decision, not gold. A human reviewer decides via afb review-import.

## Summary

| example | task | proposed | verdict | task fit | label vs evidence | errors | warnings |
|---|---|---|---|---|---|---|---|
| ex_case_cmp_aaer4340_t3 | task3 | `NARRATIVE_DISTORTION` | **accept_with_rule** | core | yes_for_selected_excerpt | 0 | 2 |
| ex_case_khc_aaer4248_t1 | task1 | `False` | **new_draft_boundary** | boundary | partly_materiality | 0 | 1 |
| ex_case_khc_aaer4248_t2 | task2 | `True` | **new_draft** | core | yes_if_same_savings_programme | 0 | 1 |
| ex_case_khc_aaer4248_t3 | task3 | `EXPENSE_DEFERRAL` | **accept** | core | yes | 0 | 1 |
| ex_case_mat_aaer4355_t1 | task1 | `True` | **revise_input** | boundary | yes_under_T1-R3 | 0 | 2 |
| ex_case_mat_aaer4355_t1_ctrl | task1 | `True` | **new_control_candidate** | core | yes | 0 | 2 |
| ex_case_mat_aaer4355_t2 | task2 | `True` | **exclude** | boundary | weak | 0 | 1 |
| ex_case_mat_aaer4355_t3 | task3 | `ACCOUNTING_ESTIMATE` | **boundary** | boundary | partly | 0 | 1 |
| ex_case_rol_aaer4294_t2 | task2 | `True` | **accept** | core | yes | 0 | 0 |
| ex_case_rol_aaer4294_t3 | task3 | `EARNINGS_SMOOTHING` | **accept_with_rule** | core | yes | 0 | 1 |
| ex_case_sncr_aaer4302_t1 | task1 | `False` | **revise** | boundary | yes_under_T1-R1_reading_R2 | 0 | 2 |
| ex_case_sncr_aaer4302_t2 | task2 | `True` | **accept** | core | yes | 0 | 1 |
| ex_case_sncr_aaer4302_t2_ctrl | task2 | `False` | **new_control_candidate** | core | yes_if_corrected_filing_unchallenged | 0 | 1 |
| ex_case_sncr_aaer4302_t3 | task3 | `REVENUE_TIMING` | **accept** | core | yes | 0 | 0 |

Verdict counts: accept_with_rule=2, new_draft_boundary=1, new_draft=1, accept=4, revise_input=1, new_control_candidate=2, exclude=1, boundary=1, revise=1
Automated issue counts (errors+warnings): `category_cue_overlap`=2, `explanation_amount_unsupported`=1, `explanation_relies_on_hidden_bridge`=3, `growth_survives_restatement`=1, `misleading_inferred_from_case`=3, `mixed_period_granularity`=1, `multi_mechanism_order`=2, `no_fraud_finding`=1, `unmatched_items`=2

## ex_case_cmp_aaer4340_t3 (task3)

Proposed label `NARRATIVE_DISTORTION`; review status `unreviewed`; recommended label `NARRATIVE_DISTORTION`; rules T3-R4, T3-R5

**Audit findings**

- For the excerpt shown (misleading cost-savings and production statements) NARRATIVE_DISTORTION is right: no accounting entry is the mechanism.
- The order has two more findings (Brazil subsidiary losses not assessed/accrued; non-GAAP interim salt-inventory costing with a restatement of quarterly segment results). Under T3-R5 the input should be the summary section; the order lists the Goderich disclosures first, so the label is unchanged, but the input should be rebuilt from the summary and the other findings recorded.

**Automated checks**

- `warning` `multi_mechanism_order`: ev_case_cmp_aaer4340_cmp_alt describes an ADDITIONAL finding of the same order that is not in the input; the excerpt choice decides the label (guideline T3-R5)
- `warning` `multi_mechanism_order`: ev_case_cmp_aaer4340_cmp_interim describes an ADDITIONAL finding of the same order that is not in the input; the excerpt choice decides the label (guideline T3-R5)

## ex_case_khc_aaer4248_t1 (task1)

Proposed label `False`; review status `unreviewed`; recommended label `False`; rules T1-R1, T1-R2

**Audit findings**

- New in v2_draft (the repo shortlist said no management cost explanation existed; `afb find-passages` found it in the original FY2017 10-K). Restated FY2017 operating income 6,693 vs 6,773 reported (-80, USD millions); growth survives. 'Savings' is a stated driver and the order finds savings recognised prematurely, but the net effect is small: reviewer decides materiality.

**Automated checks**

- `warning` `unmatched_items`: 1 item(s) appear on one side only; reported vs restated are not item-aligned

## ex_case_khc_aaer4248_t2 (task2)

Proposed label `True`; review status `unreviewed`; recommended label `True`; rules T2-R2

**Audit findings**

- New in v2_draft: MD&A bullet crediting US Adjusted EBITDA growth to Integration Program savings; the order says procurement cost savings were externally touted and inflated EBITDA. Reviewer confirms the touted savings are the Integration Program savings.

**Automated checks**

- `warning` `misleading_inferred_from_case`: no label-support evidence repeats the passage; 'misleading' is inferred from the case as a whole, not from a finding about this statement (guideline T2-R2)

## ex_case_khc_aaer4248_t3 (task3)

Proposed label `EXPENSE_DEFERRAL`; review status `unreviewed`; recommended label `EXPENSE_DEFERRAL`; rules T3-R6

**Audit findings**

- Supplier payments tied to future commitments were recognised as current cost savings, understating cost of goods sold (~$50M over the period per the order; restatement item (a) +$94M COGS in FY2017). EXPENSE_DEFERRAL under T3-R6. 'premature' is a REVENUE_TIMING cue but no revenue was involved.

**Automated checks**

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['premature']; ACCOUNTING_ESTIMATE: ['amortiz', 'depreciation']; EXPENSE_DEFERRAL: ['cost of goods sold', 'cost savings']; NARRATIVE_DISTORTION: ['key performance', 'touted']

## ex_case_mat_aaer4355_t1 (task1)

Proposed label `True`; review status `unreviewed`; recommended label `True`; rules T1-R3, T1-R5

**Audit findings**

- Arithmetic verified: Q3 2017 provision 664,510 + 112,798 = 777,308; Q3 net loss -603,247 - 110,198 = -713,445; valuation allowance 561,915 + 108,958 = 670,873 (USD thousands).
- Period mix: the valuation-allowance figures come from the NINE-MONTH cash-flow statement while the provision and net loss are THREE-MONTH (Q3) figures. The key name says 'nine_months', so it is not mislabelled, but the provision change (+112,798) and the allowance change (+108,958) are on different bases and do not reconcile (other immaterial corrections). Management's text says the allowance was established in Q3, so the nine-month amount equals the Q3 charge; state that in the key or drop the item.
- Label: the stated driver (valuation allowance) is the true driver; only its amount was understated by ~$109M. True under T1-R3, false under the alternative. A natural negative; keep and report separately.

**Automated checks**

- `warning` `mixed_period_granularity`: financial items mix period lengths ['nine_months', 'quarter']; deltas across them are not comparable
- `warning` `explanation_relies_on_hidden_bridge`: the restatement bridge (adjustment by cause) is only in label-support evidence; the model sees totals, so a gold explanation naming the causes cannot be derived from the input (keep it, but expect low ROUGE; guideline T1-R4)
- `info` `restatement_bridge`: ev_case_mat_aaer4355_mat_rest_prov group 1/2 (Provision for income taxes): reported 664,510 -> restated 777,308; components: Adjustments +112,798
- `info` `restatement_bridge`: ev_case_mat_aaer4355_mat_rest_prov group 2/2 (Provision for income taxes): reported 614,402 -> restated 728,835; components: Adjustments +114,433
- `info` `restatement_bridge`: ev_case_mat_aaer4355_mat_rest_nl group 1/2 (Net Loss): reported -603,247 -> restated -713,445; components: Adjustments -110,198
- `info` `restatement_bridge`: ev_case_mat_aaer4355_mat_rest_nl group 2/2 (Net Loss): reported -772,553 -> restated -879,286; components: Adjustments -106,733
- `info` `restatement_bridge`: ev_case_mat_aaer4355_mat_rest_va (Valuation allowance on deferred tax assets): reported 561,915 -> restated 670,873; components: Adjustments +108,958
- `info` `negative_without_control_type`: negative example without extra.control; record how it was constructed (T1-R3 / T1-R7 / T2-R4)

## ex_case_mat_aaer4355_t1_ctrl (task1)

Proposed label `True`; review status `unreviewed`; recommended label `True`; rules T1-R7

**Audit findings**

- New in v2_draft: Q3 2017 net sales were not adjusted by the restatement (10-K/A table: 1,560,983 | — | 1,560,983), so management's net-sales explanation survives. Note the nine-month net sales WERE adjusted (+3,500K) and Q3 gross profit (+2,600K); the input and explanation concern Q3 net sales only.

**Automated checks**

- `warning` `unmatched_items`: 1 item(s) appear on one side only; reported vs restated are not item-aligned
- `warning` `explanation_relies_on_hidden_bridge`: the restatement bridge (adjustment by cause) is only in label-support evidence; the model sees totals, so a gold explanation naming the causes cannot be derived from the input (keep it, but expect low ROUGE; guideline T1-R4)
- `info` `restatement_bridge`: ev_case_mat_aaer4355_mat_sales_rest group 1/2 (Net Sales): reported 1,560,983 -> restated 1,560,983; components: 
- `info` `restatement_bridge`: ev_case_mat_aaer4355_mat_sales_rest group 2/2 (Net Sales): reported 3,271,078 -> restated 3,274,578; components: Adjustments +3,500
- `info` `matched_control`: matched control 'unrelated_restatement' (negative); reviewer confirms the control condition holds in the original document (T1-R7 / T2-R4)

## ex_case_mat_aaer4355_t2 (task2)

Proposed label `True`; review status `unreviewed`; recommended label `True`; rules G4, T2-R3

**Audit findings**

- The passage's reasoning (36-month cumulative US loss as strong negative evidence) is accurate; only the dollar amount was wrong. The order and the audit committee found no fraud. Numeric-only error, not a misleading narrative (T2-R3).

**Automated checks**

- `warning` `misleading_inferred_from_case`: no label-support evidence repeats the passage; 'misleading' is inferred from the case as a whole, not from a finding about this statement (guideline T2-R2)

## ex_case_mat_aaer4355_t3 (task3)

Proposed label `ACCOUNTING_ESTIMATE`; review status `unreviewed`; recommended label `ACCOUNTING_ESTIMATE`; rules G4, T3-R7

**Audit findings**

- A calculation error (indefinite-lived asset treated as definite-lived in the allowance computation), no manipulation and no fraud found. ACCOUNTING_ESTIMATE is the closest label if kept; the order's emphasis on the CFO not telling the CEO supports NARRATIVE_DISTORTION as runner-up. Recommend excluding from the fraud benchmark or reporting it as a boundary item.

**Automated checks**

- `warning` `no_fraud_finding`: evidence ev_case_mat_aaer4355_mat_aaer_nofraud states that no fraud was found; the case may be an error rather than fraudulent misreporting (guideline G4: boundary or exclude)

## ex_case_rol_aaer4294_t2 (task2)

Proposed label `True`; review status `unreviewed`; recommended label `True`; rules T2-R1

**Audit findings**

- Upgrade from boundary to core: the order quotes the '40th consecutive quarter of improved revenues and earnings' claim and states the EPS disclosures were materially false and misleading; without the unsupported reserve reductions EPS would have been $0.14, equal to the prior-year quarter, so 'improved earnings' per share was not true.

**Automated checks**

- `info` `enforcement_record_quotes_passage`: label-support evidence repeats wording of the passage (ev_case_rol_aaer4294_rol_a7: ['40th consecutive quarter of improv', 'its 40th consecutive quarter of']): the enforcement record addresses THIS statement (strong support for 'misleading', guideline T2-R1)

## ex_case_rol_aaer4294_t3 (task3)

Proposed label `EARNINGS_SMOOTHING`; review status `unreviewed`; recommended label `EARNINGS_SMOOTHING`; rules T3-R2

**Audit findings**

- Reserve reductions directed at quarter-end to meet consensus EPS: target-driven, so EARNINGS_SMOOTHING under T3-R2 (runner-up ACCOUNTING_ESTIMATE). The order defines cookie-jar accounting explicitly.

**Automated checks**

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['estimat', 'reserve', 'reserves']; EARNINGS_SMOOTHING: ['consensus', 'earnings management', 'eps']

## ex_case_sncr_aaer4302_t1 (task1)

Proposed label `False`; review status `unreviewed`; recommended label `False`; rules T1-R1, T1-R2, T1-R4, T1-R6

**Audit findings**

- Arithmetic verified: FY2016 476,750 - 39,492 (hosting) + 9,435 (evidence of arrangement & other) - 20,399 (acquisitions/divestiture) = 426,294; FY2015 428,117 - 26,908 + 1,442 - 30,090 = 372,561 (USD thousands).
- Restated FY2015->FY2016 growth is +53,733, LARGER than the reported +48,633, so 'revenues increased' survives restatement. Under reading R1 the label is trivially false; under R2 it is false only because the licence-growth driver included improperly recognised licence/hosting revenue.
- Draft explanation error: it lists 'evidence-of-arrangement' among causes of the reduction, but that adjustment is +9,435 in FY2016 (it increased revenue).
- The bridge by cause is label-support evidence only; the model sees totals.
- NEW evidence found in the already-downloaded restating FY2017 10-K (added to v2_draft as ev_case_sncr_aaer4302_sncr_rest_mdna16): the restated-basis MD&A says FY2016 net revenues increased $53.7M 'due to a $40.9 million increase in Messaging revenue from the 2016 acquisition of Openwave', +$5.4M Digital Transformation and +$7.5M Cloud. The original MD&A attributed growth to new subscription arrangements from expansion with new customers and to new licence agreements. On the corrected basis about 76% of growth is acquired, so under reading R2 the stated drivers do not survive: label false is well supported (upgrade from weak to supported; still boundary only because of the R1/R2 choice).

**Proposed revised explanation**

> DRAFT (audit v3): Management attributes the FY2016 revenue increase to new subscription arrangements from expansion with new customers and to new licence agreements. On the restated basis FY2016 revenue is $426.3M instead of $476.8M (-$50.5M: hosting/licence adjustments -$39.5M and acquisition/divestiture-linked licence revenue -$20.4M, partly offset by evidence-of-arrangement adjustments +$9.4M), and the restated MD&A attributes most of the $53.7M growth to the Openwave acquisition (+$40.9M), not to organic customer expansion. The attribution is therefore misleading: the true driver of growth was acquired revenue, and part of the licence growth had been recognised improperly.

**Automated checks**

- `warning` `growth_survives_restatement`: net_revenues_usd_thousands: the reported FY2015->FY2016 direction survives restatement (reported 48,633, restated 53,733). A 'misleading' label must rest on the stated drivers, not on the direction of change (guideline T1-R2).
- `warning` `explanation_relies_on_hidden_bridge`: the restatement bridge (adjustment by cause) is only in label-support evidence; the model sees totals, so a gold explanation naming the causes cannot be derived from the input (keep it, but expect low ROUGE; guideline T1-R4)
- `info` `restatement_bridge`: ev_case_sncr_aaer4302_sncr_rest16 (Net revenues): reported 476,750 -> restated 426,294; components: Revenue - Hosting -39,492, Revenue - Evidence of Arrangement and Other Revenue +9,435, Acquisitions & Divestiture -20,399
- `info` `restatement_bridge`: ev_case_sncr_aaer4302_sncr_rest15 (Net revenues): reported 428,117 -> restated 372,561; components: Revenue - Hosting -26,908, Revenue - Evidence of Arrangement and Other Revenue +1,442, Acquisitions & Divestiture -30,090

## ex_case_sncr_aaer4302_t2 (task2)

Proposed label `True`; review status `unreviewed`; recommended label `True`; rules T2-R2

**Audit findings**

- Passage verified verbatim (FY2016 10-K MD&A). It attributes licence growth to 'new license agreements'; the AAER finds licence/hosting revenue was recognised improperly (SaaS converted to licences recognised upfront). Claim and finding can each be named in one sentence, so T2-R2 is met.
- The AAER does not quote the passage itself (no T2-R1 support).

**Automated checks**

- `warning` `misleading_inferred_from_case`: no label-support evidence repeats the passage; 'misleading' is inferred from the case as a whole, not from a finding about this statement (guideline T2-R2)

## ex_case_sncr_aaer4302_t2_ctrl (task2)

Proposed label `False`; review status `unreviewed`; recommended label `False`; rules T2-R4

**Audit findings**

- New in v2_draft: corrected-narrative control from the restating FY2017 10-K (same issuer, same fiscal year as the positive ex_case_sncr_aaer4302_t2). Reviewer confirms the restated MD&A was not itself challenged.

**Automated checks**

- `warning` `explanation_amount_unsupported`: proposed explanation states amount(s) ['10'] that match no number in the inputs, cited evidence or computed facts (possible arithmetic/period error)
- `info` `matched_control`: matched control 'corrected_narrative' (negative); reviewer confirms the control condition holds in the original document (T1-R7 / T2-R4)

## ex_case_sncr_aaer4302_t3 (task3)

Proposed label `REVENUE_TIMING`; review status `unreviewed`; recommended label `REVENUE_TIMING`; rules T3-R4

**Audit findings**

- All three restatement categories in the AAER are revenue recognition; executive misconduct does not make it NARRATIVE_DISTORTION (T3-R4).

