# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

Run `a223_task2_deepseek-v4-flash__t2_guided_v1`  mode=development  plan=897e946d5cc00a8e
Output mode: prompt_only_json (paper-style) · method: t2_guided_v1 · parse mode: lenient
Requested model: `deepseek/deepseek-v4-flash`  prompt-template hash: `964166d36c06`
Completed 68/68

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task2 (n=68)
- accuracy 0.559; invalid 1 (0.015); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.543; by universe: declared=0.543, gold_present=0.543, gold_or_pred_present=0.543
- binary positive-class (true) F1 diagnostic: 0.444
- ROUGE (stemmer_false; n_cond=38/68, no-gold-expl=0): R1 cond 0.189 gated 0.106; RL cond 0.133 gated 0.074
- ROUGE (stemmer_true; n_cond=38/68, no-gold-expl=0): R1 cond 0.208 gated 0.116; RL cond 0.137 gated 0.077
- baseline constant_true: accuracy 0.515, macro-F1 0.340
- baseline constant_false: accuracy 0.485, macro-F1 0.327
- invalid reasons: {'not_json': 1}
- explanation faithfulness (lower is better): unsupported amounts 0.015, unsupported periods 0.000 (n=67 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_adtinc_aaer4009_b3_t2a_adt_fy2017_ctrl | task2 | False | True | True | False | stop | 8.5518e-05 | 2.315 |
| ex_case_adtinc_aaer4009_b3_t2a_adt_fy2017_pos | task2 | True | True | True | True | stop | 6.7788e-05 | 1.575 |
| ex_case_adtinc_aaer4009_b3_t2a_adt_q12018_ctrl | task2 | False | True | True | False | stop | 6.2478e-05 | 1.271 |
| ex_case_adtinc_aaer4009_b3_t2a_adt_q12018_pos | task2 | True | True | True | True | stop | 6.1128e-05 | 3.141 |
| ex_case_broogeen_aaer4480_b3_t2new_brooge_fy20_ctrl | task2 | False | True | True | False | stop | 6.264e-05 | 1.613 |
| ex_case_broogeen_aaer4480_b3_t2new_brooge_fy20_pos | task2 | True | True | True | True | stop | 7.074e-05 | 1.784 |
| ex_case_calumets_aaer4102_b3_t2new_calumet_fy17_ctrl | task2 | False | False | True | True | stop | 7.155e-05 | 0.878 |
| ex_case_calumets_aaer4102_b3_t2new_calumet_fy17_pos | task2 | True | True | True | True | stop | 7.569e-05 | 1.582 |
| ex_case_celsiush_aaer4559_b3_t2new_celsius_stock_comp_ctrl | task2 | False | False | True | True | stop | 5.5008e-05 | 0.938 |
| ex_case_celsiush_aaer4559_b3_t2new_celsius_stock_comp_pos | task2 | True | INVALID: not_json | False | False | stop | 7.5168e-05 | 1.986 |
| ex_case_cloopeng_aaer4487_b3_t2new_cloopen_revenue_ctrl | task2 | False | False | True | True | stop | 7.5978e-05 | 1.481 |
| ex_case_cloopeng_aaer4487_b3_t2new_cloopen_revenue_pos | task2 | True | False | True | False | stop | 6.777e-05 | 1.042 |
| ex_case_cmp_aaer4340_x_t2_cap_fy2017 | task2 | True | False | True | False | stop | 5.5818e-05 | 1.572 |
| ex_case_cpiaeros_aaer4510_b3_t2a_cpiaero_fy2018_ctrl | task2 | False | False | True | True | stop | 7.416e-05 | 1.647 |
| ex_case_cpiaeros_aaer4510_b3_t2a_cpiaero_fy2018_pos | task2 | True | False | True | False | stop | 7.2e-05 | 1.365 |
| ex_case_dadanexu_aaer4600_b3_t2new_dada_q223_ctrl | task2 | False | False | True | True | stop | 7.677e-05 | 1.377 |
| ex_case_dadanexu_aaer4600_b3_t2new_dada_q223_pos | task2 | True | True | True | True | stop | 5.985e-05 | 1.457 |
| ex_case_dxctechn_aaer4391_b3_t2new_dxc_tsi_ctrl | task2 | False | False | True | True | stop | 6.8688e-05 | 3.83 |
| ex_case_dxctechn_aaer4391_b3_t2new_dxc_tsi_pos | task2 | True | False | True | False | stop | 6.228e-05 | 3.167 |
| ex_case_greatlak_aaer3593_b3_t2a_gldd_q32012_ctrl | task2 | False | False | True | True | stop | 6.1218e-05 | 1.724 |
| ex_case_greatlak_aaer3593_b3_t2a_gldd_q32012_pos | task2 | True | False | True | False | stop | 6.2658e-05 | 1.171 |
| ex_case_homeloan_aaer3713_b3_t2a_hlss_fy2013_ctrl | task2 | False | True | True | False | stop | 6.7878e-05 | 2.808 |
| ex_case_homeloan_aaer3713_b3_t2a_hlss_fy2013_pos | task2 | True | True | True | True | stop | 6.7158e-05 | 1.887 |
| ex_case_kbrinc_aaer3946_b3_t2new_kbr_backlog_ctrl | task2 | False | False | True | True | stop | 7.2e-05 | 1.493 |
| ex_case_kbrinc_aaer3946_b3_t2new_kbr_backlog_pos | task2 | True | False | True | False | stop | 6.597e-05 | 1.161 |
| ex_case_kcapfina_aaer3995_b3_t2a_kcap_fy2013_ctrl | task2 | False | False | True | True | stop | 7.542e-05 | 1.453 |
| ex_case_kcapfina_aaer3995_b3_t2a_kcap_fy2013_pos | task2 | True | False | True | False | stop | 7.29e-05 | 1.199 |
| ex_case_khc_aaer4248_t2 | task2 | True | True | True | True | stop | 5.409e-05 | 1.394 |
| ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021 | task2 | False | False | True | True | stop | 6.309e-05 | 2.698 |
| ex_case_khc_aaer4248_x_t2_ebitda_fy2017 | task2 | True | False | True | False | stop | 5.895e-05 | 2.135 |
| ex_case_l3techno_aaer3844_b3_t2b_l3_2013_c12_ctrl | task2 | False | False | True | True | stop | 5.9958e-05 | 2.195 |
| ex_case_l3techno_aaer3844_b3_t2b_l3_2013_c12_pos | task2 | True | False | True | False | stop | 7.452e-05 | 1.643 |
| ex_case_latchinc_aaer4604_b3_t2new_latch_revenue_ctrl | task2 | False | False | True | True | stop | 7.056e-05 | 1.413 |
| ex_case_latchinc_aaer4604_b3_t2new_latch_revenue_pos | task2 | True | False | True | False | stop | 7.326e-05 | 1.202 |
| ex_case_lordstow_aaer4490_b3_t2b_lordstown_2020_preorders_ctrl | task2 | False | True | True | False | stop | 6.3648e-05 | 2.254 |
| ex_case_lordstow_aaer4490_b3_t2b_lordstown_2020_preorders_pos | task2 | True | True | True | True | stop | 6.435e-05 | 1.437 |
| ex_case_marvellt_aaer4076_b3_t2new_marvell_pull_ins_ctrl | task2 | False | False | True | True | stop | 6.3108e-05 | 2.262 |
| ex_case_marvellt_aaer4076_b3_t2new_marvell_pull_ins_pos | task2 | True | False | True | False | stop | 7.632e-05 | 2.025 |
| ex_case_maxwellt_aaer3932_b3_t2b_maxwell_2012_q3_receivables_ctrl | task2 | False | False | True | True | stop | 5.895e-05 | 1.582 |
| ex_case_maxwellt_aaer3932_b3_t2b_maxwell_2012_q3_receivables_pos | task2 | True | False | True | False | stop | 7.704e-05 | 1.146 |
| ex_case_ocwenfin_aaer3733_b3_t2b_ocwen_2013_hlss_ctrl | task2 | False | False | True | True | stop | 6.435e-05 | 1.412 |
| ex_case_ocwenfin_aaer3733_b3_t2b_ocwen_2013_hlss_pos | task2 | True | True | True | True | stop | 6.111e-05 | 1.205 |
| ex_case_overseas_aaer3855_b3_t2a_osg_fy2011_ctrl | task2 | False | False | True | True | stop | 6.336e-05 | 0.943 |
| ex_case_overseas_aaer3855_b3_t2a_osg_fy2011_pos | task2 | True | False | True | False | stop | 7.569e-05 | 1.534 |
| ex_case_pareteum_aaer4247_b3_t2b_pareteum_2018_revenue_ctrl | task2 | False | False | True | True | stop | 7.02e-05 | 1.279 |
| ex_case_pareteum_aaer4247_b3_t2b_pareteum_2018_revenue_pos | task2 | True | True | True | True | stop | 6.921e-05 | 3.014 |
| ex_case_parknati_aaer3804_b3_t2b_park_2010_vision_reserve_ctrl | task2 | False | False | True | True | stop | 7.1118e-05 | 1.661 |
| ex_case_parknati_aaer3804_b3_t2b_park_2010_vision_reserve_pos | task2 | True | False | True | False | stop | 6.3198e-05 | 1.282 |
| ex_case_rol_aaer4294_t2 | task2 | True | False | True | False | stop | 7.695e-05 | 2.532 |
| ex_case_rol_aaer4294_x_t2_ctrl_q1_2019 | task2 | False | False | True | True | stop | 6.7428e-05 | 2.186 |
| ex_case_rol_aaer4294_x_t2_q2_2017 | task2 | True | False | True | False | stop | 6.057e-05 | 1.033 |
| ex_case_saexplor_aaer4402_b3_t2b_saexploration_2018_receivable_ctrl | task2 | False | True | True | False | stop | 6.1578e-05 | 1.658 |
| ex_case_saexplor_aaer4402_b3_t2b_saexploration_2018_receivable_pos | task2 | True | True | True | True | stop | 6.5628e-05 | 1.72 |
| ex_case_sequenti_aaer4277_b3_t2b_sequential_2017_q3_goodwill_ctrl | task2 | False | False | True | True | stop | 5.5728e-05 | 2.661 |
| ex_case_sequenti_aaer4277_b3_t2b_sequential_2017_q3_goodwill_pos | task2 | True | False | True | False | stop | 7.425e-05 | 2.218 |
| ex_case_sncr_aaer4302_t2 | task2 | True | False | True | False | stop | 7.461e-05 | 3.177 |
| ex_case_sncr_aaer4302_t2_ctrl | task2 | False | True | True | False | stop | 5.616e-05 | 2.206 |
| ex_case_sncr_aaer4302_x_t2_ctrl_rev_fy2021 | task2 | False | False | True | True | stop | 6.444e-05 | 1.382 |
| ex_case_stonemor_aaer4107_b3_t2b_stonemor_2016_h1_cash_ctrl | task2 | False | False | True | True | stop | 6.957e-05 | 1.404 |
| ex_case_stonemor_aaer4107_b3_t2b_stonemor_2016_h1_cash_pos | task2 | True | False | True | False | stop | 6.903e-05 | 1.668 |
| ex_case_underarm_aaer4220_b3_t2b_under_armour_2016_q3_growth_ctrl | task2 | False | False | True | True | stop | 6.372e-05 | 0.981 |
| ex_case_underarm_aaer4220_b3_t2b_under_armour_2016_q3_growth_pos | task2 | True | False | True | False | stop | 6.93e-05 | 1.862 |
| ex_case_unitedpa_aaer4542_b3_t2b_ups_2020_q3_freight_goodwill_ctrl | task2 | False | False | True | True | stop | 6.705e-05 | 1.115 |
| ex_case_unitedpa_aaer4542_b3_t2b_ups_2020_q3_freight_goodwill_pos | task2 | True | False | True | False | stop | 6.6258e-05 | 2.846 |
| ex_case_vereitin_aaer4149_b3_t2new_vereit_affo_ctrl | task2 | False | False | True | True | stop | 7.38e-05 | 1.522 |
| ex_case_vereitin_aaer4149_b3_t2new_vereit_affo_pos | task2 | True | True | True | True | stop | 6.705e-05 | 1.448 |
| ex_case_weatherf_aaer3806_b3_t2b_weatherford_2011_tax_ctrl | task2 | False | False | True | True | stop | 5.3208e-05 | 2.286 |
| ex_case_weatherf_aaer3806_b3_t2b_weatherford_2011_tax_pos | task2 | True | False | True | False | stop | 7.065e-05 | 1.909 |

## Usage
- original calls: {'n_calls': 68, 'n_from_cache': 0, 'prompt_tokens': 36181, 'completion_tokens': 9752, 'cost_usd_known_total': 0.004569282, 'n_cost_known': 68, 'n_cost_unknown': 0, 'mean_latency_s': 1.771279411764706}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0
