# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

# EVIDENCE-AUGMENTED CONDITION (E: ag2): uses contemporaneous original-filing context beyond task-visible inputs; NEVER pool into primary comparison

Run `a223_task2_deepseek-v4-flash__ag2`  mode=development  plan=6a1485c877a93a84
Output mode: prompt_only_json (paper-style) · method: {'name': 'ag2', 'votes': 1, 'vote_temperature': 0.7, 'revise': True, 'rule_hint': True, 'template_hash': '76abb8d973ba926bc0f94c9e404314d2aedc2e1531fdf2dffa8a778a97e513d8', 'ag2_version': 'auditgraph-v2.0', 'ag2_hash': '48a8d6846c45a9e76be12f0715a619248ef9e6eeb5beaaa0e18e6909ee90d54e', 'rules_hash': 'd1c69db55219db9f7ac0ca9f8ff1670235193fa3956a7ecba218ff0c64e53c59', 't4_hash': 'a74b182929eb4ff77b814987bd83ca0d49d25b7972dc5db9e14433429e731a24', 'max_revision_rounds': 1, 'evidence_augmented': True, 'reuse_extraction_run': None} · parse mode: strict
Requested model: `deepseek/deepseek-v4-flash`  prompt-template hash: `964166d36c06`
Completed 30/30

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task2 (n=30)
- accuracy 0.333; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.330; by universe: declared=0.330, gold_present=0.330, gold_or_pred_present=0.330
- binary positive-class (true) F1 diagnostic: 0.375
- ROUGE (stemmer_false; n_cond=10/30, no-gold-expl=0): R1 cond 0.156 gated 0.052; RL cond 0.108 gated 0.036
- ROUGE (stemmer_true; n_cond=10/30, no-gold-expl=0): R1 cond 0.169 gated 0.056; RL cond 0.114 gated 0.038
- baseline constant_true: accuracy 0.867, macro-F1 0.464
- baseline constant_false: accuracy 0.133, macro-F1 0.118
- explanation faithfulness (lower is better): unsupported amounts 0.067, unsupported periods 0.000 (n=30 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_broogeen_aaer4480_b3_t2new_brooge_fy20_pos | task2 | True | True | True | True | stop | 0.00037531800000000003 | 7.812 |
| ex_case_celsiush_aaer4559_b3_t2new_celsius_stock_comp_pos | task2 | True | True | True | True | stop | 0.000369828 | 4.234 |
| ex_case_cmp_aaer4340_x_t2_cap_fy2017 | task2 | True | False | True | False | stop | 0.000570078 | 5.08 |
| ex_case_cpiaeros_aaer4510_b3_t2a_cpiaero_fy2018_pos | task2 | True | False | True | False | stop | 0.000612738 | 6.507 |
| ex_case_greatlak_aaer3593_b3_t2a_gldd_q32012_pos | task2 | True | False | True | False | stop | 0.001059948 | 7.964 |
| ex_case_homeloan_aaer3713_b3_t2a_hlss_fy2013_pos | task2 | True | False | True | False | stop | 0.000428778 | 5.926 |
| ex_case_kbrinc_aaer3946_b3_t2new_kbr_backlog_pos | task2 | True | False | True | False | stop | 0.000634428 | 8.812 |
| ex_case_kcapfina_aaer3995_b3_t2a_kcap_fy2013_pos | task2 | True | False | True | False | stop | 0.00018181799999999999 | 4.665 |
| ex_case_khc_aaer4248_t2 | task2 | True | False | True | False | stop | 0.00057042 | 3.824 |
| ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021 | task2 | False | False | True | True | stop | 0.00066969 | 7.494 |
| ex_case_khc_aaer4248_x_t2_ebitda_fy2017 | task2 | True | False | True | False | stop | 0.00057024 | 3.356 |
| ex_case_l3techno_aaer3844_b3_t2b_l3_2013_c12_pos | task2 | True | False | True | False | stop | 0.000474948 | 3.606 |
| ex_case_latchinc_aaer4604_b3_t2new_latch_revenue_pos | task2 | True | False | True | False | stop | 0.000640548 | 5.755 |
| ex_case_marvellt_aaer4076_b3_t2new_marvell_pull_ins_pos | task2 | True | True | True | True | stop | 0.000507168 | 8.075 |
| ex_case_maxwellt_aaer3932_b3_t2b_maxwell_2012_q3_receivables_pos | task2 | True | False | True | False | stop | 0.000624618 | 8.951 |
| ex_case_ocwenfin_aaer3733_b3_t2b_ocwen_2013_hlss_pos | task2 | True | False | True | False | stop | 0.00062622 | 3.43 |
| ex_case_overseas_aaer3855_b3_t2a_osg_fy2011_pos | task2 | True | False | True | False | stop | 0.000518598 | 5.963 |
| ex_case_pareteum_aaer4247_b3_t2b_pareteum_2018_revenue_pos | task2 | True | True | True | True | stop | 0.0008856179999999999 | 8.524 |
| ex_case_parknati_aaer3804_b3_t2b_park_2010_vision_reserve_pos | task2 | True | False | True | False | stop | 0.000582948 | 6.015 |
| ex_case_rol_aaer4294_t2 | task2 | True | False | True | False | stop | 0.000399168 | 4.311 |
| ex_case_rol_aaer4294_x_t2_ctrl_q1_2019 | task2 | False | False | True | True | stop | 0.00039970800000000003 | 3.038 |
| ex_case_rol_aaer4294_x_t2_q2_2017 | task2 | True | False | True | False | stop | 0.0004248 | 3.026 |
| ex_case_saexplor_aaer4402_b3_t2b_saexploration_2018_receivable_pos | task2 | True | False | True | False | stop | 0.000516078 | 3.66 |
| ex_case_sequenti_aaer4277_b3_t2b_sequential_2017_q3_goodwill_pos | task2 | True | False | True | False | stop | 0.0005246280000000001 | 4.093 |
| ex_case_sncr_aaer4302_t2 | task2 | True | True | True | True | stop | 0.000574938 | 8.246 |
| ex_case_sncr_aaer4302_t2_ctrl | task2 | False | False | True | True | stop | 0.00114777 | 7.978 |
| ex_case_sncr_aaer4302_x_t2_ctrl_rev_fy2021 | task2 | False | False | True | True | stop | 0.000914508 | 8.651 |
| ex_case_stonemor_aaer4107_b3_t2b_stonemor_2016_h1_cash_pos | task2 | True | True | True | True | stop | 0.000509778 | 2.998 |
| ex_case_unitedpa_aaer4542_b3_t2b_ups_2020_q3_freight_goodwill_pos | task2 | True | False | True | False | stop | 0.00047278800000000003 | 9.443 |
| ex_case_weatherf_aaer3806_b3_t2b_weatherford_2011_tax_pos | task2 | True | False | True | False | stop | 0.000619668 | 9.266 |

## Usage
- original calls: {'n_calls': 30, 'n_from_cache': 0, 'prompt_tokens': 167125, 'completion_tokens': 15605, 'cost_usd_known_total': 0.017407782, 'n_cost_known': 30, 'n_cost_unknown': 0, 'mean_latency_s': 6.023433333333333}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0

## Method diagnostics
- examples: 30; calls: 65 (mean 2.17 per example)
- verification triggered a revision on 5 example(s); revision accepted 4; label flipped by an accepted revision 0
- vote ties: 0; analysis steps not parseable as JSON (raw text passed on): 0
- TNS-AuditGraph examples: 30 (degenerate single-passage hierarchy: 0)
- hypothesis-laundering attempts: before revision=0, after revision=0
