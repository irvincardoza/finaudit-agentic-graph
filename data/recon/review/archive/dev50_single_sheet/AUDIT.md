# Example audit (automated checks + audit recommendations)

> **Recommendations only.** Nothing here is a review decision or a gold label; a human decides via `afb review-import`. Rule IDs refer to `docs/ANNOTATION_GUIDELINE.md`.

Dataset `data\versions\dev50`, 51 examples; generated 2026-11-21T22:59:48+00:00.
Recommendation author: none supplied

## Summary

| example | task | proposed | verdict | task fit | label vs evidence | errors | warnings |
|---|---|---|---|---|---|---|---|
| ex_case_axesstel_aaer3945_t3 | task3 | `REVENUE_TIMING` | **not audited** | - | - | 0 | 0 |
| ex_case_baxterin_aaer4283_t3 | task3 | `EARNINGS_SMOOTHING` | **not audited** | - | - | 0 | 1 |
| ex_case_borgwarn_aaer4164_t3 | task3 | `ACCOUNTING_ESTIMATE` | **not audited** | - | - | 0 | 0 |
| ex_case_brixmorp_aaer4061_t3 | task3 | `EARNINGS_SMOOTHING` | **not audited** | - | - | 0 | 1 |
| ex_case_chsinc_aaer4330_t3 | task3 | `ACCOUNTING_ESTIMATE` | **not audited** | - | - | 0 | 1 |
| ex_case_cmp_aaer4340_t3 | task3 | `NARRATIVE_DISTORTION` | **not audited** | - | - | 0 | 2 |
| ex_case_cmp_aaer4340_x_t2_cap_fy2017 | task2 | `True` | **not audited** | - | - | 0 | 0 |
| ex_case_cmp_aaer4340_x_t2_ctrl_cap_fy2020 | task2 | `False` | **not audited** | - | - | 0 | 1 |
| ex_case_diamondf_aaer3527_t3 | task3 | `EXPENSE_DEFERRAL` | **not audited** | - | - | 0 | 2 |
| ex_case_elancoan_aaer4537_t3 | task3 | `NARRATIVE_DISTORTION` | **not audited** | - | - | 0 | 1 |
| ex_case_fifththi_aaer3514_t3 | task3 | `EXPENSE_DEFERRAL` | **not audited** | - | - | 0 | 1 |
| ex_case_firstnat_aaer3622_t3 | task3 | `ACCOUNTING_ESTIMATE` | **not audited** | - | - | 0 | 0 |
| ex_case_gentexco_aaer4373_t3 | task3 | `EARNINGS_SMOOTHING` | **not audited** | - | - | 0 | 1 |
| ex_case_gttcommu_aaer4459_t3 | task3 | `EXPENSE_DEFERRAL` | **not audited** | - | - | 0 | 1 |
| ex_case_hertzglo_aaer4012_t3 | task3 | `ACCOUNTING_ESTIMATE` | **not audited** | - | - | 0 | 1 |
| ex_case_hillinte_aaer4185_t3 | task3 | `EARNINGS_SMOOTHING` | **not audited** | - | - | 0 | 1 |
| ex_case_ideanomi_aaer4512_t3 | task3 | `NARRATIVE_DISTORTION` | **not audited** | - | - | 0 | 0 |
| ex_case_interfac_aaer4175_t3 | task3 | `EARNINGS_SMOOTHING` | **not audited** | - | - | 0 | 1 |
| ex_case_khc_aaer4248_t1 | task1 | `False` | **not audited** | - | - | 0 | 1 |
| ex_case_khc_aaer4248_t2 | task2 | `True` | **not audited** | - | - | 0 | 1 |
| ex_case_khc_aaer4248_t3 | task3 | `EXPENSE_DEFERRAL` | **not audited** | - | - | 0 | 1 |
| ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021 | task2 | `False` | **not audited** | - | - | 0 | 0 |
| ex_case_khc_aaer4248_x_t2_ebitda_fy2017 | task2 | `True` | **not audited** | - | - | 0 | 1 |
| ex_case_malvernb_aaer4441_t3 | task3 | `EXPENSE_DEFERRAL` | **not audited** | - | - | 0 | 1 |
| ex_case_mat_aaer4355_t1 | task1 | `True` | **not audited** | - | - | 0 | 2 |
| ex_case_mat_aaer4355_t1_ctrl | task1 | `True` | **not audited** | - | - | 0 | 2 |
| ex_case_mat_aaer4355_t2 | task2 | `True` | **not audited** | - | - | 0 | 1 |
| ex_case_mat_aaer4355_t3 | task3 | `ACCOUNTING_ESTIMATE` | **not audited** | - | - | 0 | 1 |
| ex_case_mdcpartn_aaer3849_t3 | task3 | `NARRATIVE_DISTORTION` | **not audited** | - | - | 0 | 0 |
| ex_case_newellbr_aaer4469_t3 | task3 | `NARRATIVE_DISTORTION` | **not audited** | - | - | 0 | 1 |
| ex_case_ppgindus_aaer4094_t3 | task3 | `EXPENSE_DEFERRAL` | **not audited** | - | - | 0 | 2 |
| ex_case_revoluti_aaer4170_t3 | task3 | `REVENUE_TIMING` | **not audited** | - | - | 0 | 1 |
| ex_case_roadrunn_aaer4375_t3 | task3 | `EXPENSE_DEFERRAL` | **not audited** | - | - | 0 | 0 |
| ex_case_rol_aaer4294_t2 | task2 | `True` | **not audited** | - | - | 0 | 0 |
| ex_case_rol_aaer4294_t3 | task3 | `EARNINGS_SMOOTHING` | **not audited** | - | - | 0 | 1 |
| ex_case_rol_aaer4294_x_t2_ctrl_q1_2019 | task2 | `False` | **not audited** | - | - | 0 | 0 |
| ex_case_rol_aaer4294_x_t2_q2_2017 | task2 | `True` | **not audited** | - | - | 0 | 0 |
| ex_case_santande_aaer4002_t3 | task3 | `ACCOUNTING_ESTIMATE` | **not audited** | - | - | 0 | 0 |
| ex_case_sncr_aaer4302_t1 | task1 | `False` | **not audited** | - | - | 0 | 2 |
| ex_case_sncr_aaer4302_t2 | task2 | `True` | **not audited** | - | - | 0 | 1 |
| ex_case_sncr_aaer4302_t2_ctrl | task2 | `False` | **not audited** | - | - | 0 | 1 |
| ex_case_sncr_aaer4302_t3 | task3 | `REVENUE_TIMING` | **not audited** | - | - | 0 | 0 |
| ex_case_sncr_aaer4302_x_t2_ctrl_rev_fy2021 | task2 | `False` | **not audited** | - | - | 0 | 0 |
| ex_case_surgalig_aaer4318_t3 | task3 | `REVENUE_TIMING` | **not audited** | - | - | 0 | 0 |
| ex_case_swisherh_aaer3775_t3 | task3 | `EARNINGS_SMOOTHING` | **not audited** | - | - | 0 | 1 |
| ex_case_taronist_aaer4328_t3 | task3 | `NARRATIVE_DISTORTION` | **not audited** | - | - | 0 | 1 |
| ex_case_trinityc_aaer3706_t3 | task3 | `ACCOUNTING_ESTIMATE` | **not audited** | - | - | 0 | 0 |
| ex_case_tupperwa_aaer4343_t3 | task3 | `REVENUE_TIMING` | **not audited** | - | - | 0 | 2 |
| ex_case_vitesses_aaer3495_t3 | task3 | `REVENUE_TIMING` | **not audited** | - | - | 0 | 1 |
| ex_case_vmware_aaer4333_t3 | task3 | `NARRATIVE_DISTORTION` | **not audited** | - | - | 0 | 1 |
| ex_case_voltinfo_aaer3439_t3 | task3 | `REVENUE_TIMING` | **not audited** | - | - | 0 | 1 |

Verdict counts: not_audited=51
Automated issue counts (errors+warnings): `category_cue_overlap`=14, `explanation_amount_unsupported`=2, `explanation_relies_on_hidden_bridge`=3, `growth_survives_restatement`=1, `misleading_inferred_from_case`=4, `mixed_period_granularity`=1, `multi_mechanism_order`=2, `no_fraud_finding`=1, `proposed_category_without_cues`=12, `unmatched_items`=2

## ex_case_axesstel_aaer3945_t3 (task3)

Proposed label `REVENUE_TIMING`; review status `unreviewed`

## ex_case_baxterin_aaer4283_t3 (task3)

Proposed label `EARNINGS_SMOOTHING`; review status `unreviewed`

**Automated checks**

- `warning` `proposed_category_without_cues`: no EARNINGS_SMOOTHING definition cue occurs in the input

## ex_case_borgwarn_aaer4164_t3 (task3)

Proposed label `ACCOUNTING_ESTIMATE`; review status `unreviewed`

## ex_case_brixmorp_aaer4061_t3 (task3)

Proposed label `EARNINGS_SMOOTHING`; review status `unreviewed`

**Automated checks**

- `warning` `proposed_category_without_cues`: no EARNINGS_SMOOTHING definition cue occurs in the input

## ex_case_chsinc_aaer4330_t3 (task3)

Proposed label `ACCOUNTING_ESTIMATE`; review status `unreviewed`

**Automated checks**

- `warning` `proposed_category_without_cues`: no ACCOUNTING_ESTIMATE definition cue occurs in the input

## ex_case_cmp_aaer4340_t3 (task3)

Proposed label `NARRATIVE_DISTORTION`; review status `unreviewed`

**Automated checks**

- `warning` `multi_mechanism_order`: ev_case_cmp_aaer4340_cmp_alt describes an ADDITIONAL finding of the same order that is not in the input; the excerpt choice decides the label (guideline T3-R5)
- `warning` `multi_mechanism_order`: ev_case_cmp_aaer4340_cmp_interim describes an ADDITIONAL finding of the same order that is not in the input; the excerpt choice decides the label (guideline T3-R5)

## ex_case_cmp_aaer4340_x_t2_cap_fy2017 (task2)

Proposed label `True`; review status `unreviewed`

**Automated checks**

- `info` `enforcement_record_quotes_passage`: label-support evidence repeats wording of the passage (ev_case_cmp_aaer4340_x_cmp_aaer_cap: ['a normal amount of schedul', 'amount of schedul down time', 'assum a normal amount of']): the enforcement record addresses THIS statement (strong support for 'misleading', guideline T2-R1)

## ex_case_cmp_aaer4340_x_t2_ctrl_cap_fy2020 (task2)

Proposed label `False`; review status `unreviewed`

**Automated checks**

- `warning` `explanation_amount_unsupported`: proposed explanation states amount(s) ['10'] that match no number in the inputs, cited evidence or computed facts (possible arithmetic/period error)
- `info` `matched_control`: matched control 'corrected_narrative' (negative); reviewer confirms the control condition holds in the original document (T1-R7 / T2-R4)

## ex_case_diamondf_aaer3527_t3 (task3)

Proposed label `EXPENSE_DEFERRAL`; review status `unreviewed`

**Automated checks**

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['estimat']; EARNINGS_SMOOTHING: ["analysts' estimates", 'meet estimates', 'meet or exceed the earnings estimates']
- `warning` `proposed_category_without_cues`: no EXPENSE_DEFERRAL definition cue occurs in the input

## ex_case_elancoan_aaer4537_t3 (task3)

Proposed label `NARRATIVE_DISTORTION`; review status `unreviewed`

**Automated checks**

- `warning` `category_cue_overlap`: input contains definition cues for several categories: EARNINGS_SMOOTHING: ['eps']; EXPENSE_DEFERRAL: ['rebates']; NARRATIVE_DISTORTION: ['failed to disclose', 'materially misleading']

## ex_case_fifththi_aaer3514_t3 (task3)

Proposed label `EXPENSE_DEFERRAL`; review status `unreviewed`

**Automated checks**

- `warning` `proposed_category_without_cues`: no EXPENSE_DEFERRAL definition cue occurs in the input
- `info` `definition_keyword_trap`: 'impairment' present: appears in BOTH ACCOUNTING_ESTIMATE ('impairment judgments') and EXPENSE_DEFERRAL ('delayed impairment recognition'); guideline T3-R3

## ex_case_firstnat_aaer3622_t3 (task3)

Proposed label `ACCOUNTING_ESTIMATE`; review status `unreviewed`

**Automated checks**

- `info` `definition_keyword_trap`: 'impairment' present: appears in BOTH ACCOUNTING_ESTIMATE ('impairment judgments') and EXPENSE_DEFERRAL ('delayed impairment recognition'); guideline T3-R3

## ex_case_gentexco_aaer4373_t3 (task3)

Proposed label `EARNINGS_SMOOTHING`; review status `unreviewed`

**Automated checks**

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['estimat', 'judgment', 'reserve']; EARNINGS_SMOOTHING: ['consensus', 'eps']

## ex_case_gttcommu_aaer4459_t3 (task3)

Proposed label `EXPENSE_DEFERRAL`; review status `unreviewed`

**Automated checks**

- `warning` `proposed_category_without_cues`: no EXPENSE_DEFERRAL definition cue occurs in the input

## ex_case_hertzglo_aaer4012_t3 (task3)

Proposed label `ACCOUNTING_ESTIMATE`; review status `unreviewed`

**Automated checks**

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['allowance', 'depreciation', 'estimat']; NARRATIVE_DISTORTION: ['omission']

## ex_case_hillinte_aaer4185_t3 (task3)

Proposed label `EARNINGS_SMOOTHING`; review status `unreviewed`

**Automated checks**

- `warning` `proposed_category_without_cues`: no EARNINGS_SMOOTHING definition cue occurs in the input

## ex_case_ideanomi_aaer4512_t3 (task3)

Proposed label `NARRATIVE_DISTORTION`; review status `unreviewed`

## ex_case_interfac_aaer4175_t3 (task3)

Proposed label `EARNINGS_SMOOTHING`; review status `unreviewed`

**Automated checks**

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['estimat']; EARNINGS_SMOOTHING: ['analyst estimates', 'consensus', 'eps']; NARRATIVE_DISTORTION: ['materially misleading', 'press release']

## ex_case_khc_aaer4248_t1 (task1)

Proposed label `False`; review status `unreviewed`

**Automated checks**

- `warning` `unmatched_items`: 1 item(s) appear on one side only; reported vs restated are not item-aligned

## ex_case_khc_aaer4248_t2 (task2)

Proposed label `True`; review status `unreviewed`

**Automated checks**

- `warning` `misleading_inferred_from_case`: no label-support evidence repeats the passage; 'misleading' is inferred from the case as a whole, not from a finding about this statement (guideline T2-R2)

## ex_case_khc_aaer4248_t3 (task3)

Proposed label `EXPENSE_DEFERRAL`; review status `unreviewed`

**Automated checks**

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['premature']; ACCOUNTING_ESTIMATE: ['amortiz', 'depreciation']; EXPENSE_DEFERRAL: ['cost of goods sold', 'cost savings']; NARRATIVE_DISTORTION: ['key performance', 'touted']

## ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021 (task2)

Proposed label `False`; review status `unreviewed`

**Automated checks**

- `info` `matched_control`: matched control 'clean_period' (negative); reviewer confirms the control condition holds in the original document (T1-R7 / T2-R4)

## ex_case_khc_aaer4248_x_t2_ebitda_fy2017 (task2)

Proposed label `True`; review status `unreviewed`

**Automated checks**

- `warning` `misleading_inferred_from_case`: no label-support evidence repeats the passage; 'misleading' is inferred from the case as a whole, not from a finding about this statement (guideline T2-R2)

## ex_case_malvernb_aaer4441_t3 (task3)

Proposed label `EXPENSE_DEFERRAL`; review status `unreviewed`

**Automated checks**

- `warning` `proposed_category_without_cues`: no EXPENSE_DEFERRAL definition cue occurs in the input
- `info` `definition_keyword_trap`: 'impairment' present: appears in BOTH ACCOUNTING_ESTIMATE ('impairment judgments') and EXPENSE_DEFERRAL ('delayed impairment recognition'); guideline T3-R3

## ex_case_mat_aaer4355_t1 (task1)

Proposed label `True`; review status `unreviewed`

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

Proposed label `True`; review status `unreviewed`

**Automated checks**

- `warning` `unmatched_items`: 1 item(s) appear on one side only; reported vs restated are not item-aligned
- `warning` `explanation_relies_on_hidden_bridge`: the restatement bridge (adjustment by cause) is only in label-support evidence; the model sees totals, so a gold explanation naming the causes cannot be derived from the input (keep it, but expect low ROUGE; guideline T1-R4)
- `info` `restatement_bridge`: ev_case_mat_aaer4355_mat_sales_rest group 1/2 (Net Sales): reported 1,560,983 -> restated 1,560,983; components: 
- `info` `restatement_bridge`: ev_case_mat_aaer4355_mat_sales_rest group 2/2 (Net Sales): reported 3,271,078 -> restated 3,274,578; components: Adjustments +3,500
- `info` `matched_control`: matched control 'unrelated_restatement' (negative); reviewer confirms the control condition holds in the original document (T1-R7 / T2-R4)

## ex_case_mat_aaer4355_t2 (task2)

Proposed label `True`; review status `unreviewed`

**Automated checks**

- `warning` `misleading_inferred_from_case`: no label-support evidence repeats the passage; 'misleading' is inferred from the case as a whole, not from a finding about this statement (guideline T2-R2)

## ex_case_mat_aaer4355_t3 (task3)

Proposed label `ACCOUNTING_ESTIMATE`; review status `unreviewed`

**Automated checks**

- `warning` `no_fraud_finding`: evidence ev_case_mat_aaer4355_mat_aaer_nofraud states that no fraud was found; the case may be an error rather than fraudulent misreporting (guideline G4: boundary or exclude)

## ex_case_mdcpartn_aaer3849_t3 (task3)

Proposed label `NARRATIVE_DISTORTION`; review status `unreviewed`

## ex_case_newellbr_aaer4469_t3 (task3)

Proposed label `NARRATIVE_DISTORTION`; review status `unreviewed`

**Automated checks**

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['pull forward']; NARRATIVE_DISTORTION: ['misleading statements', 'non-gaap']

## ex_case_ppgindus_aaer4094_t3 (task3)

Proposed label `EXPENSE_DEFERRAL`; review status `unreviewed`

**Automated checks**

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['estimat']; EARNINGS_SMOOTHING: ['consensus']; NARRATIVE_DISTORTION: ['press release']
- `warning` `proposed_category_without_cues`: no EXPENSE_DEFERRAL definition cue occurs in the input

## ex_case_revoluti_aaer4170_t3 (task3)

Proposed label `REVENUE_TIMING`; review status `unreviewed`

**Automated checks**

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['bill and hold', 'recognized revenue']; NARRATIVE_DISTORTION: ['failed to disclose']

## ex_case_roadrunn_aaer4375_t3 (task3)

Proposed label `EXPENSE_DEFERRAL`; review status `unreviewed`

## ex_case_rol_aaer4294_t2 (task2)

Proposed label `True`; review status `unreviewed`

**Automated checks**

- `info` `enforcement_record_quotes_passage`: label-support evidence repeats wording of the passage (ev_case_rol_aaer4294_rol_a7: ['40th consecutive quarter of improv', 'its 40th consecutive quarter of']): the enforcement record addresses THIS statement (strong support for 'misleading', guideline T2-R1)

## ex_case_rol_aaer4294_t3 (task3)

Proposed label `EARNINGS_SMOOTHING`; review status `unreviewed`

**Automated checks**

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['estimat', 'reserve', 'reserves']; EARNINGS_SMOOTHING: ['consensus', 'earnings management', 'eps']

## ex_case_rol_aaer4294_x_t2_ctrl_q1_2019 (task2)

Proposed label `False`; review status `unreviewed`

**Automated checks**

- `info` `matched_control`: matched control 'clean_period' (negative); reviewer confirms the control condition holds in the original document (T1-R7 / T2-R4)

## ex_case_rol_aaer4294_x_t2_q2_2017 (task2)

Proposed label `True`; review status `unreviewed`

**Automated checks**

- `info` `enforcement_record_quotes_passage`: label-support evidence repeats wording of the passage (ev_case_rol_aaer4294_x_rol_aaer_streak: ['45th consecutive quarter of improv', 'consecutive quarter of improv revenue', 'its 45th consecutive quarter of']): the enforcement record addresses THIS statement (strong support for 'misleading', guideline T2-R1)

## ex_case_santande_aaer4002_t3 (task3)

Proposed label `ACCOUNTING_ESTIMATE`; review status `unreviewed`

**Automated checks**

- `info` `definition_keyword_trap`: 'impairment' present: appears in BOTH ACCOUNTING_ESTIMATE ('impairment judgments') and EXPENSE_DEFERRAL ('delayed impairment recognition'); guideline T3-R3

## ex_case_sncr_aaer4302_t1 (task1)

Proposed label `False`; review status `unreviewed`

**Automated checks**

- `warning` `growth_survives_restatement`: net_revenues_usd_thousands: the reported FY2015->FY2016 direction survives restatement (reported 48,633, restated 53,733). A 'misleading' label must rest on the stated drivers, not on the direction of change (guideline T1-R2).
- `warning` `explanation_relies_on_hidden_bridge`: the restatement bridge (adjustment by cause) is only in label-support evidence; the model sees totals, so a gold explanation naming the causes cannot be derived from the input (keep it, but expect low ROUGE; guideline T1-R4)
- `info` `restatement_bridge`: ev_case_sncr_aaer4302_sncr_rest16 (Net revenues): reported 476,750 -> restated 426,294; components: Revenue - Hosting -39,492, Revenue - Evidence of Arrangement and Other Revenue +9,435, Acquisitions & Divestiture -20,399
- `info` `restatement_bridge`: ev_case_sncr_aaer4302_sncr_rest15 (Net revenues): reported 428,117 -> restated 372,561; components: Revenue - Hosting -26,908, Revenue - Evidence of Arrangement and Other Revenue +1,442, Acquisitions & Divestiture -30,090

## ex_case_sncr_aaer4302_t2 (task2)

Proposed label `True`; review status `unreviewed`

**Automated checks**

- `warning` `misleading_inferred_from_case`: no label-support evidence repeats the passage; 'misleading' is inferred from the case as a whole, not from a finding about this statement (guideline T2-R2)

## ex_case_sncr_aaer4302_t2_ctrl (task2)

Proposed label `False`; review status `unreviewed`

**Automated checks**

- `warning` `explanation_amount_unsupported`: proposed explanation states amount(s) ['10'] that match no number in the inputs, cited evidence or computed facts (possible arithmetic/period error)
- `info` `matched_control`: matched control 'corrected_narrative' (negative); reviewer confirms the control condition holds in the original document (T1-R7 / T2-R4)

## ex_case_sncr_aaer4302_t3 (task3)

Proposed label `REVENUE_TIMING`; review status `unreviewed`

## ex_case_sncr_aaer4302_x_t2_ctrl_rev_fy2021 (task2)

Proposed label `False`; review status `unreviewed`

**Automated checks**

- `info` `matched_control`: matched control 'clean_period' (negative); reviewer confirms the control condition holds in the original document (T1-R7 / T2-R4)

## ex_case_surgalig_aaer4318_t3 (task3)

Proposed label `REVENUE_TIMING`; review status `unreviewed`

## ex_case_swisherh_aaer3775_t3 (task3)

Proposed label `EARNINGS_SMOOTHING`; review status `unreviewed`

**Automated checks**

- `warning` `proposed_category_without_cues`: no EARNINGS_SMOOTHING definition cue occurs in the input

## ex_case_taronist_aaer4328_t3 (task3)

Proposed label `NARRATIVE_DISTORTION`; review status `unreviewed`

**Automated checks**

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['recognizing revenue', 'revenue recogni']; EXPENSE_DEFERRAL: ['cost of goods sold']; NARRATIVE_DISTORTION: ['press release']

## ex_case_trinityc_aaer3706_t3 (task3)

Proposed label `ACCOUNTING_ESTIMATE`; review status `unreviewed`

## ex_case_tupperwa_aaer4343_t3 (task3)

Proposed label `REVENUE_TIMING`; review status `unreviewed`

**Automated checks**

- `warning` `category_cue_overlap`: input contains definition cues for several categories: ACCOUNTING_ESTIMATE: ['reserve', 'reserves']; EARNINGS_SMOOTHING: ['meet its financial targets']
- `warning` `proposed_category_without_cues`: no REVENUE_TIMING definition cue occurs in the input

## ex_case_vitesses_aaer3495_t3 (task3)

Proposed label `REVENUE_TIMING`; review status `unreviewed`

**Automated checks**

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['channel stuffing', 'recognize revenue']; ACCOUNTING_ESTIMATE: ['judgment']

## ex_case_vmware_aaer4333_t3 (task3)

Proposed label `NARRATIVE_DISTORTION`; review status `unreviewed`

**Automated checks**

- `warning` `category_cue_overlap`: input contains definition cues for several categories: REVENUE_TIMING: ['revenue recogni']; ACCOUNTING_ESTIMATE: ['estimat']; EXPENSE_DEFERRAL: ['delayed the recogni', 'delaying revenue recogni']; NARRATIVE_DISTORTION: ['omission', 'omit']

## ex_case_voltinfo_aaer3439_t3 (task3)

Proposed label `REVENUE_TIMING`; review status `unreviewed`

**Automated checks**

- `warning` `proposed_category_without_cues`: no REVENUE_TIMING definition cue occurs in the input

