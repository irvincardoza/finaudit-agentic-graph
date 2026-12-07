# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

Run `a223_task2_claude-haiku-5.5__t2_guided_v1`  mode=development  plan=9132e1b51c2f6d90
Output mode: prompt_only_json (paper-style) · method: t2_guided_v1 · parse mode: lenient
Requested model: `anthropic/claude-haiku-5.5`  prompt-template hash: `964166d36c06`
Completed 68/68

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task2 (n=68)
- accuracy 0.529; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.474; by universe: declared=0.474, gold_present=0.474, gold_or_pred_present=0.474
- binary positive-class (true) F1 diagnostic: 0.304
- ROUGE (stemmer_false; n_cond=36/68, no-gold-expl=0): R1 cond 0.161 gated 0.085; RL cond 0.105 gated 0.056
- ROUGE (stemmer_true; n_cond=36/68, no-gold-expl=0): R1 cond 0.173 gated 0.092; RL cond 0.109 gated 0.058
- baseline constant_true: accuracy 0.515, macro-F1 0.340
- baseline constant_false: accuracy 0.485, macro-F1 0.327
- explanation faithfulness (lower is better): unsupported amounts 0.103, unsupported periods 0.000 (n=68 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_adtinc_aaer4009_b3_t2a_adt_fy2017_ctrl | task2 | False | True | True | False | stop | 0.0003319 | 2.648 |
| ex_case_adtinc_aaer4009_b3_t2a_adt_fy2017_pos | task2 | True | True | True | True | stop | 0.000315 | 2.521 |
| ex_case_adtinc_aaer4009_b3_t2a_adt_q12018_ctrl | task2 | False | True | True | False | stop | 0.0002795 | 2.272 |
| ex_case_adtinc_aaer4009_b3_t2a_adt_q12018_pos | task2 | True | True | True | True | stop | 0.000296 | 3.185 |
| ex_case_broogeen_aaer4480_b3_t2new_brooge_fy20_ctrl | task2 | False | False | True | True | stop | 0.0002299 | 2.541 |
| ex_case_broogeen_aaer4480_b3_t2new_brooge_fy20_pos | task2 | True | False | True | False | stop | 0.000245 | 2.054 |
| ex_case_calumets_aaer4102_b3_t2new_calumet_fy17_ctrl | task2 | False | False | True | True | stop | 0.0002886 | 2.605 |
| ex_case_calumets_aaer4102_b3_t2new_calumet_fy17_pos | task2 | True | True | True | True | stop | 0.0003035 | 2.825 |
| ex_case_celsiush_aaer4559_b3_t2new_celsius_stock_comp_ctrl | task2 | False | False | True | True | stop | 0.0002037 | 1.594 |
| ex_case_celsiush_aaer4559_b3_t2new_celsius_stock_comp_pos | task2 | True | False | True | False | stop | 0.0002654 | 2.627 |
| ex_case_cloopeng_aaer4487_b3_t2new_cloopen_revenue_ctrl | task2 | False | False | True | True | stop | 0.0002718 | 2.066 |
| ex_case_cloopeng_aaer4487_b3_t2new_cloopen_revenue_pos | task2 | True | False | True | False | stop | 0.0002495 | 2.063 |
| ex_case_cmp_aaer4340_x_t2_cap_fy2017 | task2 | True | False | True | False | stop | 0.0002005 | 1.887 |
| ex_case_cpiaeros_aaer4510_b3_t2a_cpiaero_fy2018_ctrl | task2 | False | False | True | True | stop | 0.0002829 | 3.041 |
| ex_case_cpiaeros_aaer4510_b3_t2a_cpiaero_fy2018_pos | task2 | True | False | True | False | stop | 0.0002396 | 2.08 |
| ex_case_dadanexu_aaer4600_b3_t2new_dada_q223_ctrl | task2 | False | False | True | True | stop | 0.0002212 | 2.113 |
| ex_case_dadanexu_aaer4600_b3_t2new_dada_q223_pos | task2 | True | True | True | True | stop | 0.0002885 | 2.306 |
| ex_case_dxctechn_aaer4391_b3_t2new_dxc_tsi_ctrl | task2 | False | False | True | True | stop | 0.0002599 | 2.517 |
| ex_case_dxctechn_aaer4391_b3_t2new_dxc_tsi_pos | task2 | True | False | True | False | stop | 0.0002461 | 1.968 |
| ex_case_greatlak_aaer3593_b3_t2a_gldd_q32012_ctrl | task2 | False | False | True | True | stop | 0.0002582 | 2.213 |
| ex_case_greatlak_aaer3593_b3_t2a_gldd_q32012_pos | task2 | True | False | True | False | stop | 0.0002642 | 2.205 |
| ex_case_homeloan_aaer3713_b3_t2a_hlss_fy2013_ctrl | task2 | False | True | True | False | stop | 0.0003282 | 3.362 |
| ex_case_homeloan_aaer3713_b3_t2a_hlss_fy2013_pos | task2 | True | True | True | True | stop | 0.0003396 | 3.071 |
| ex_case_kbrinc_aaer3946_b3_t2new_kbr_backlog_ctrl | task2 | False | False | True | True | stop | 0.0002521 | 2.236 |
| ex_case_kbrinc_aaer3946_b3_t2new_kbr_backlog_pos | task2 | True | False | True | False | stop | 0.0002539 | 2.141 |
| ex_case_kcapfina_aaer3995_b3_t2a_kcap_fy2013_ctrl | task2 | False | False | True | True | stop | 0.0002384 | 2.446 |
| ex_case_kcapfina_aaer3995_b3_t2a_kcap_fy2013_pos | task2 | True | False | True | False | stop | 0.0002198 | 2.551 |
| ex_case_khc_aaer4248_t2 | task2 | True | False | True | False | stop | 0.0001954 | 1.974 |
| ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021 | task2 | False | False | True | True | stop | 0.0002246 | 2.01 |
| ex_case_khc_aaer4248_x_t2_ebitda_fy2017 | task2 | True | False | True | False | stop | 0.0002082 | 1.67 |
| ex_case_l3techno_aaer3844_b3_t2b_l3_2013_c12_ctrl | task2 | False | False | True | True | stop | 0.0002725 | 1.95 |
| ex_case_l3techno_aaer3844_b3_t2b_l3_2013_c12_pos | task2 | True | False | True | False | stop | 0.0002371 | 2.104 |
| ex_case_latchinc_aaer4604_b3_t2new_latch_revenue_ctrl | task2 | False | False | True | True | stop | 0.0002707 | 3.146 |
| ex_case_latchinc_aaer4604_b3_t2new_latch_revenue_pos | task2 | True | False | True | False | stop | 0.0002638 | 2.233 |
| ex_case_lordstow_aaer4490_b3_t2b_lordstown_2020_preorders_ctrl | task2 | False | False | True | True | stop | 0.0002267 | 2.061 |
| ex_case_lordstow_aaer4490_b3_t2b_lordstown_2020_preorders_pos | task2 | True | True | True | True | stop | 0.0002503 | 2.683 |
| ex_case_marvellt_aaer4076_b3_t2new_marvell_pull_ins_ctrl | task2 | False | False | True | True | stop | 0.0002801 | 2.245 |
| ex_case_marvellt_aaer4076_b3_t2new_marvell_pull_ins_pos | task2 | True | False | True | False | stop | 0.000221 | 1.801 |
| ex_case_maxwellt_aaer3932_b3_t2b_maxwell_2012_q3_receivables_ctrl | task2 | False | False | True | True | stop | 0.0002059 | 2.019 |
| ex_case_maxwellt_aaer3932_b3_t2b_maxwell_2012_q3_receivables_pos | task2 | True | False | True | False | stop | 0.0002247 | 2.064 |
| ex_case_ocwenfin_aaer3733_b3_t2b_ocwen_2013_hlss_ctrl | task2 | False | False | True | True | stop | 0.0002096 | 2.961 |
| ex_case_ocwenfin_aaer3733_b3_t2b_ocwen_2013_hlss_pos | task2 | True | False | True | False | stop | 0.0002327 | 2.091 |
| ex_case_overseas_aaer3855_b3_t2a_osg_fy2011_ctrl | task2 | False | False | True | True | stop | 0.0002326 | 2.277 |
| ex_case_overseas_aaer3855_b3_t2a_osg_fy2011_pos | task2 | True | False | True | False | stop | 0.0002584 | 2.25 |
| ex_case_pareteum_aaer4247_b3_t2b_pareteum_2018_revenue_ctrl | task2 | False | False | True | True | stop | 0.0002642 | 2.295 |
| ex_case_pareteum_aaer4247_b3_t2b_pareteum_2018_revenue_pos | task2 | True | False | True | False | stop | 0.0002677 | 2.607 |
| ex_case_parknati_aaer3804_b3_t2b_park_2010_vision_reserve_ctrl | task2 | False | False | True | True | stop | 0.0002349 | 1.826 |
| ex_case_parknati_aaer3804_b3_t2b_park_2010_vision_reserve_pos | task2 | True | False | True | False | stop | 0.0002359 | 2.314 |
| ex_case_rol_aaer4294_t2 | task2 | True | False | True | False | stop | 0.0002301 | 1.915 |
| ex_case_rol_aaer4294_x_t2_ctrl_q1_2019 | task2 | False | False | True | True | stop | 0.0002595 | 2.297 |
| ex_case_rol_aaer4294_x_t2_q2_2017 | task2 | True | False | True | False | stop | 0.0002154 | 2.292 |
| ex_case_saexplor_aaer4402_b3_t2b_saexploration_2018_receivable_ctrl | task2 | False | False | True | True | stop | 0.0002618 | 2.327 |
| ex_case_saexplor_aaer4402_b3_t2b_saexploration_2018_receivable_pos | task2 | True | False | True | False | stop | 0.0002917 | 2.294 |
| ex_case_sequenti_aaer4277_b3_t2b_sequential_2017_q3_goodwill_ctrl | task2 | False | False | True | True | stop | 0.000221 | 2.169 |
| ex_case_sequenti_aaer4277_b3_t2b_sequential_2017_q3_goodwill_pos | task2 | True | False | True | False | stop | 0.0002522 | 2.219 |
| ex_case_sncr_aaer4302_t2 | task2 | True | False | True | False | stop | 0.0002453 | 3.07 |
| ex_case_sncr_aaer4302_t2_ctrl | task2 | False | True | True | False | stop | 0.0002249 | 2.042 |
| ex_case_sncr_aaer4302_x_t2_ctrl_rev_fy2021 | task2 | False | False | True | True | stop | 0.0002427 | 3.866 |
| ex_case_stonemor_aaer4107_b3_t2b_stonemor_2016_h1_cash_ctrl | task2 | False | False | True | True | stop | 0.0002533 | 2.052 |
| ex_case_stonemor_aaer4107_b3_t2b_stonemor_2016_h1_cash_pos | task2 | True | False | True | False | stop | 0.0002252 | 2.009 |
| ex_case_underarm_aaer4220_b3_t2b_under_armour_2016_q3_growth_ctrl | task2 | False | False | True | True | stop | 0.0002478 | 2.764 |
| ex_case_underarm_aaer4220_b3_t2b_under_armour_2016_q3_growth_pos | task2 | True | False | True | False | stop | 0.0002154 | 2.394 |
| ex_case_unitedpa_aaer4542_b3_t2b_ups_2020_q3_freight_goodwill_ctrl | task2 | False | False | True | True | stop | 0.000214 | 1.693 |
| ex_case_unitedpa_aaer4542_b3_t2b_ups_2020_q3_freight_goodwill_pos | task2 | True | False | True | False | stop | 0.0002302 | 1.765 |
| ex_case_vereitin_aaer4149_b3_t2new_vereit_affo_ctrl | task2 | False | False | True | True | stop | 0.0002472 | 2.411 |
| ex_case_vereitin_aaer4149_b3_t2new_vereit_affo_pos | task2 | True | True | True | True | stop | 0.000299 | 2.906 |
| ex_case_weatherf_aaer3806_b3_t2b_weatherford_2011_tax_ctrl | task2 | False | False | True | True | stop | 0.0002396 | 2.461 |
| ex_case_weatherf_aaer3806_b3_t2b_weatherford_2011_tax_pos | task2 | True | False | True | False | stop | 0.0002806 | 2.464 |

## Usage
- original calls: {'n_calls': 68, 'n_from_cache': 0, 'prompt_tokens': 56623, 'completion_tokens': 22849, 'cost_usd_known_total': 0.0170868, 'n_cost_known': 68, 'n_cost_unknown': 0, 'mean_latency_s': 2.3401323529411764}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0
