# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

Run `a223_task2_gpt-6-luna__t2_guided_v1`  mode=development  plan=b6c52ce094be8be4
Output mode: prompt_only_json (paper-style) · method: t2_guided_v1 · parse mode: lenient
Requested model: `openai/gpt-6-luna`  prompt-template hash: `964166d36c06`
Completed 68/68

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task2 (n=68)
- accuracy 0.647; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.631; by universe: declared=0.631, gold_present=0.631, gold_or_pred_present=0.631
- binary positive-class (true) F1 diagnostic: 0.556
- ROUGE (stemmer_false; n_cond=44/68, no-gold-expl=0): R1 cond 0.195 gated 0.126; RL cond 0.145 gated 0.094
- ROUGE (stemmer_true; n_cond=44/68, no-gold-expl=0): R1 cond 0.217 gated 0.140; RL cond 0.150 gated 0.097
- baseline constant_true: accuracy 0.515, macro-F1 0.340
- baseline constant_false: accuracy 0.485, macro-F1 0.327
- explanation faithfulness (lower is better): unsupported amounts 0.044, unsupported periods 0.000 (n=68 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_adtinc_aaer4009_b3_t2a_adt_fy2017_ctrl | task2 | False | True | True | False | stop | 0.0001276 | 1.259 |
| ex_case_adtinc_aaer4009_b3_t2a_adt_fy2017_pos | task2 | True | True | True | True | stop | 0.000125 | 1.297 |
| ex_case_adtinc_aaer4009_b3_t2a_adt_q12018_ctrl | task2 | False | True | True | False | stop | 0.0001107 | 1.084 |
| ex_case_adtinc_aaer4009_b3_t2a_adt_q12018_pos | task2 | True | True | True | True | stop | 0.0001125 | 1.243 |
| ex_case_broogeen_aaer4480_b3_t2new_brooge_fy20_ctrl | task2 | False | False | True | True | stop | 8.73e-05 | 1.199 |
| ex_case_broogeen_aaer4480_b3_t2new_brooge_fy20_pos | task2 | True | False | True | False | stop | 0.0001217 | 1.488 |
| ex_case_calumets_aaer4102_b3_t2new_calumet_fy17_ctrl | task2 | False | False | True | True | stop | 0.0001127 | 1.008 |
| ex_case_calumets_aaer4102_b3_t2new_calumet_fy17_pos | task2 | True | True | True | True | stop | 0.0001101 | 1.191 |
| ex_case_celsiush_aaer4559_b3_t2new_celsius_stock_comp_ctrl | task2 | False | False | True | True | stop | 9.66e-05 | 0.87 |
| ex_case_celsiush_aaer4559_b3_t2new_celsius_stock_comp_pos | task2 | True | False | True | False | stop | 0.0001272 | 1.197 |
| ex_case_cloopeng_aaer4487_b3_t2new_cloopen_revenue_ctrl | task2 | False | False | True | True | stop | 0.0001251 | 1.265 |
| ex_case_cloopeng_aaer4487_b3_t2new_cloopen_revenue_pos | task2 | True | True | True | True | stop | 0.0001004 | 1.348 |
| ex_case_cmp_aaer4340_x_t2_cap_fy2017 | task2 | True | False | True | False | stop | 0.0001023 | 1.132 |
| ex_case_cpiaeros_aaer4510_b3_t2a_cpiaero_fy2018_ctrl | task2 | False | False | True | True | stop | 9.32e-05 | 1.058 |
| ex_case_cpiaeros_aaer4510_b3_t2a_cpiaero_fy2018_pos | task2 | True | True | True | True | stop | 9.3e-05 | 0.992 |
| ex_case_dadanexu_aaer4600_b3_t2new_dada_q223_ctrl | task2 | False | False | True | True | stop | 9.51e-05 | 1.08 |
| ex_case_dadanexu_aaer4600_b3_t2new_dada_q223_pos | task2 | True | True | True | True | stop | 9.47e-05 | 1.001 |
| ex_case_dxctechn_aaer4391_b3_t2new_dxc_tsi_ctrl | task2 | False | True | True | False | stop | 0.0001177 | 1.198 |
| ex_case_dxctechn_aaer4391_b3_t2new_dxc_tsi_pos | task2 | True | True | True | True | stop | 0.0001012 | 1.155 |
| ex_case_greatlak_aaer3593_b3_t2a_gldd_q32012_ctrl | task2 | False | False | True | True | stop | 0.0001139 | 1.139 |
| ex_case_greatlak_aaer3593_b3_t2a_gldd_q32012_pos | task2 | True | True | True | True | stop | 0.0001005 | 1.055 |
| ex_case_homeloan_aaer3713_b3_t2a_hlss_fy2013_ctrl | task2 | False | False | True | True | stop | 0.0001102 | 0.964 |
| ex_case_homeloan_aaer3713_b3_t2a_hlss_fy2013_pos | task2 | True | False | True | False | stop | 0.0001082 | 0.967 |
| ex_case_kbrinc_aaer3946_b3_t2new_kbr_backlog_ctrl | task2 | False | False | True | True | stop | 9.02e-05 | 0.848 |
| ex_case_kbrinc_aaer3946_b3_t2new_kbr_backlog_pos | task2 | True | False | True | False | stop | 9.32e-05 | 0.926 |
| ex_case_kcapfina_aaer3995_b3_t2a_kcap_fy2013_ctrl | task2 | False | False | True | True | stop | 9.83e-05 | 1.041 |
| ex_case_kcapfina_aaer3995_b3_t2a_kcap_fy2013_pos | task2 | True | False | True | False | stop | 9.11e-05 | 1.406 |
| ex_case_khc_aaer4248_t2 | task2 | True | True | True | True | stop | 8.14e-05 | 1.187 |
| ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021 | task2 | False | False | True | True | stop | 7.73e-05 | 0.937 |
| ex_case_khc_aaer4248_x_t2_ebitda_fy2017 | task2 | True | True | True | True | stop | 8.85e-05 | 1.031 |
| ex_case_l3techno_aaer3844_b3_t2b_l3_2013_c12_ctrl | task2 | False | False | True | True | stop | 0.000103 | 1.044 |
| ex_case_l3techno_aaer3844_b3_t2b_l3_2013_c12_pos | task2 | True | False | True | False | stop | 9.8e-05 | 1.122 |
| ex_case_latchinc_aaer4604_b3_t2new_latch_revenue_ctrl | task2 | False | False | True | True | stop | 0.0001013 | 1.74 |
| ex_case_latchinc_aaer4604_b3_t2new_latch_revenue_pos | task2 | True | False | True | False | stop | 9.54e-05 | 1.049 |
| ex_case_lordstow_aaer4490_b3_t2b_lordstown_2020_preorders_ctrl | task2 | False | False | True | True | stop | 0.0001026 | 1.032 |
| ex_case_lordstow_aaer4490_b3_t2b_lordstown_2020_preorders_pos | task2 | True | False | True | False | stop | 9.05e-05 | 1.048 |
| ex_case_marvellt_aaer4076_b3_t2new_marvell_pull_ins_ctrl | task2 | False | False | True | True | stop | 0.0001017 | 0.94 |
| ex_case_marvellt_aaer4076_b3_t2new_marvell_pull_ins_pos | task2 | True | True | True | True | stop | 0.0001094 | 1.331 |
| ex_case_maxwellt_aaer3932_b3_t2b_maxwell_2012_q3_receivables_ctrl | task2 | False | False | True | True | stop | 8.26e-05 | 0.866 |
| ex_case_maxwellt_aaer3932_b3_t2b_maxwell_2012_q3_receivables_pos | task2 | True | False | True | False | stop | 0.0001055 | 1.082 |
| ex_case_ocwenfin_aaer3733_b3_t2b_ocwen_2013_hlss_ctrl | task2 | False | False | True | True | stop | 9.7e-05 | 1.099 |
| ex_case_ocwenfin_aaer3733_b3_t2b_ocwen_2013_hlss_pos | task2 | True | False | True | False | stop | 9.05e-05 | 0.96 |
| ex_case_overseas_aaer3855_b3_t2a_osg_fy2011_ctrl | task2 | False | False | True | True | stop | 9.08e-05 | 1.16 |
| ex_case_overseas_aaer3855_b3_t2a_osg_fy2011_pos | task2 | True | False | True | False | stop | 9.48e-05 | 1.039 |
| ex_case_pareteum_aaer4247_b3_t2b_pareteum_2018_revenue_ctrl | task2 | False | False | True | True | stop | 9.3e-05 | 1.123 |
| ex_case_pareteum_aaer4247_b3_t2b_pareteum_2018_revenue_pos | task2 | True | True | True | True | stop | 9.17e-05 | 1.049 |
| ex_case_parknati_aaer3804_b3_t2b_park_2010_vision_reserve_ctrl | task2 | False | False | True | True | stop | 0.0001141 | 1.261 |
| ex_case_parknati_aaer3804_b3_t2b_park_2010_vision_reserve_pos | task2 | True | False | True | False | stop | 0.0001036 | 0.958 |
| ex_case_rol_aaer4294_t2 | task2 | True | False | True | False | stop | 0.0001007 | 0.921 |
| ex_case_rol_aaer4294_x_t2_ctrl_q1_2019 | task2 | False | False | True | True | stop | 0.0001021 | 2.702 |
| ex_case_rol_aaer4294_x_t2_q2_2017 | task2 | True | True | True | True | stop | 7.88e-05 | 0.867 |
| ex_case_saexplor_aaer4402_b3_t2b_saexploration_2018_receivable_ctrl | task2 | False | False | True | True | stop | 0.0001102 | 1.204 |
| ex_case_saexplor_aaer4402_b3_t2b_saexploration_2018_receivable_pos | task2 | True | False | True | False | stop | 0.000115 | 1.053 |
| ex_case_sequenti_aaer4277_b3_t2b_sequential_2017_q3_goodwill_ctrl | task2 | False | False | True | True | stop | 9.59e-05 | 1.088 |
| ex_case_sequenti_aaer4277_b3_t2b_sequential_2017_q3_goodwill_pos | task2 | True | False | True | False | stop | 9.3e-05 | 0.971 |
| ex_case_sncr_aaer4302_t2 | task2 | True | True | True | True | stop | 9.02e-05 | 1.064 |
| ex_case_sncr_aaer4302_t2_ctrl | task2 | False | True | True | False | stop | 8.28e-05 | 1.017 |
| ex_case_sncr_aaer4302_x_t2_ctrl_rev_fy2021 | task2 | False | False | True | True | stop | 8.76e-05 | 1.197 |
| ex_case_stonemor_aaer4107_b3_t2b_stonemor_2016_h1_cash_ctrl | task2 | False | False | True | True | stop | 8.49e-05 | 0.988 |
| ex_case_stonemor_aaer4107_b3_t2b_stonemor_2016_h1_cash_pos | task2 | True | False | True | False | stop | 9.19e-05 | 1.006 |
| ex_case_underarm_aaer4220_b3_t2b_under_armour_2016_q3_growth_ctrl | task2 | False | False | True | True | stop | 8.98e-05 | 1.059 |
| ex_case_underarm_aaer4220_b3_t2b_under_armour_2016_q3_growth_pos | task2 | True | False | True | False | stop | 7.62e-05 | 0.925 |
| ex_case_unitedpa_aaer4542_b3_t2b_ups_2020_q3_freight_goodwill_ctrl | task2 | False | False | True | True | stop | 9.83e-05 | 1.032 |
| ex_case_unitedpa_aaer4542_b3_t2b_ups_2020_q3_freight_goodwill_pos | task2 | True | False | True | False | stop | 0.0001108 | 1.24 |
| ex_case_vereitin_aaer4149_b3_t2new_vereit_affo_ctrl | task2 | False | False | True | True | stop | 9.18e-05 | 0.908 |
| ex_case_vereitin_aaer4149_b3_t2new_vereit_affo_pos | task2 | True | True | True | True | stop | 0.0001056 | 1.337 |
| ex_case_weatherf_aaer3806_b3_t2b_weatherford_2011_tax_ctrl | task2 | False | False | True | True | stop | 0.0001005 | 0.923 |
| ex_case_weatherf_aaer3806_b3_t2b_weatherford_2011_tax_pos | task2 | True | False | True | False | stop | 0.0001008 | 1.191 |

## Usage
- original calls: {'n_calls': 68, 'n_from_cache': 0, 'prompt_tokens': 36683, 'completion_tokens': 6222, 'cost_usd_known_total': 0.0067793, 'n_cost_known': 68, 'n_cost_unknown': 0, 'mean_latency_s': 1.120029411764706}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0
