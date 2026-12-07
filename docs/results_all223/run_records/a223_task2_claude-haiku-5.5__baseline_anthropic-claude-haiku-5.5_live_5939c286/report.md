# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

Run `a223_task2_claude-haiku-5.5__baseline`  mode=development  plan=5939c286747ca4a8
Output mode: prompt_only_json (paper-style) · method: baseline · parse mode: lenient
Requested model: `anthropic/claude-haiku-5.5`  prompt-template hash: `964166d36c06`
Completed 68/68

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task2 (n=68)
- accuracy 0.485; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.371; by universe: declared=0.371, gold_present=0.371, gold_or_pred_present=0.371
- binary positive-class (true) F1 diagnostic: 0.103
- ROUGE (stemmer_false; n_cond=33/68, no-gold-expl=0): R1 cond 0.181 gated 0.088; RL cond 0.120 gated 0.058
- ROUGE (stemmer_true; n_cond=33/68, no-gold-expl=0): R1 cond 0.201 gated 0.098; RL cond 0.127 gated 0.061
- baseline constant_true: accuracy 0.515, macro-F1 0.340
- baseline constant_false: accuracy 0.485, macro-F1 0.327
- explanation faithfulness (lower is better): unsupported amounts 0.206, unsupported periods 0.000 (n=68 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_adtinc_aaer4009_b3_t2a_adt_fy2017_ctrl | task2 | False | True | True | False | stop | 0.0002955 | 2.96 |
| ex_case_adtinc_aaer4009_b3_t2a_adt_fy2017_pos | task2 | True | False | True | False | stop | 0.0002351 | 2.249 |
| ex_case_adtinc_aaer4009_b3_t2a_adt_q12018_ctrl | task2 | False | False | True | True | stop | 0.0002316 | 2.15 |
| ex_case_adtinc_aaer4009_b3_t2a_adt_q12018_pos | task2 | True | False | True | False | stop | 0.0002191 | 2.277 |
| ex_case_broogeen_aaer4480_b3_t2new_brooge_fy20_ctrl | task2 | False | False | True | True | stop | 0.0001585 | 2.017 |
| ex_case_broogeen_aaer4480_b3_t2new_brooge_fy20_pos | task2 | True | True | True | True | stop | 0.0002886 | 3.195 |
| ex_case_calumets_aaer4102_b3_t2new_calumet_fy17_ctrl | task2 | False | False | True | True | stop | 0.0002087 | 2.08 |
| ex_case_calumets_aaer4102_b3_t2new_calumet_fy17_pos | task2 | True | False | True | False | stop | 0.0002051 | 2.269 |
| ex_case_celsiush_aaer4559_b3_t2new_celsius_stock_comp_ctrl | task2 | False | False | True | True | stop | 0.0002003 | 1.95 |
| ex_case_celsiush_aaer4559_b3_t2new_celsius_stock_comp_pos | task2 | True | False | True | False | stop | 0.0002285 | 2.109 |
| ex_case_cloopeng_aaer4487_b3_t2new_cloopen_revenue_ctrl | task2 | False | False | True | True | stop | 0.0002419 | 2.116 |
| ex_case_cloopeng_aaer4487_b3_t2new_cloopen_revenue_pos | task2 | True | False | True | False | stop | 0.0002101 | 2.584 |
| ex_case_cmp_aaer4340_x_t2_cap_fy2017 | task2 | True | False | True | False | stop | 0.0002006 | 2.194 |
| ex_case_cpiaeros_aaer4510_b3_t2a_cpiaero_fy2018_ctrl | task2 | False | False | True | True | stop | 0.0001885 | 1.978 |
| ex_case_cpiaeros_aaer4510_b3_t2a_cpiaero_fy2018_pos | task2 | True | False | True | False | stop | 0.0001902 | 2.306 |
| ex_case_dadanexu_aaer4600_b3_t2new_dada_q223_ctrl | task2 | False | False | True | True | stop | 0.0002008 | 2.534 |
| ex_case_dadanexu_aaer4600_b3_t2new_dada_q223_pos | task2 | True | True | True | True | stop | 0.0001911 | 2.023 |
| ex_case_dxctechn_aaer4391_b3_t2new_dxc_tsi_ctrl | task2 | False | False | True | True | stop | 0.000224 | 2.692 |
| ex_case_dxctechn_aaer4391_b3_t2new_dxc_tsi_pos | task2 | True | False | True | False | stop | 0.0002002 | 2.517 |
| ex_case_greatlak_aaer3593_b3_t2a_gldd_q32012_ctrl | task2 | False | False | True | True | stop | 0.0002083 | 1.964 |
| ex_case_greatlak_aaer3593_b3_t2a_gldd_q32012_pos | task2 | True | False | True | False | stop | 0.0002118 | 2.037 |
| ex_case_homeloan_aaer3713_b3_t2a_hlss_fy2013_ctrl | task2 | False | True | True | False | stop | 0.0002818 | 2.969 |
| ex_case_homeloan_aaer3713_b3_t2a_hlss_fy2013_pos | task2 | True | False | True | False | stop | 0.0002082 | 2.06 |
| ex_case_kbrinc_aaer3946_b3_t2new_kbr_backlog_ctrl | task2 | False | False | True | True | stop | 0.0002012 | 2.059 |
| ex_case_kbrinc_aaer3946_b3_t2new_kbr_backlog_pos | task2 | True | False | True | False | stop | 0.000198 | 1.964 |
| ex_case_kcapfina_aaer3995_b3_t2a_kcap_fy2013_ctrl | task2 | False | False | True | True | stop | 0.000179 | 2.392 |
| ex_case_kcapfina_aaer3995_b3_t2a_kcap_fy2013_pos | task2 | True | False | True | False | stop | 0.0001659 | 2.11 |
| ex_case_khc_aaer4248_t2 | task2 | True | False | True | False | stop | 0.000156 | 1.897 |
| ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021 | task2 | False | False | True | True | stop | 0.0002007 | 2.039 |
| ex_case_khc_aaer4248_x_t2_ebitda_fy2017 | task2 | True | False | True | False | stop | 0.0001833 | 2.342 |
| ex_case_l3techno_aaer3844_b3_t2b_l3_2013_c12_ctrl | task2 | False | False | True | True | stop | 0.0002111 | 2.099 |
| ex_case_l3techno_aaer3844_b3_t2b_l3_2013_c12_pos | task2 | True | False | True | False | stop | 0.0001682 | 1.87 |
| ex_case_latchinc_aaer4604_b3_t2new_latch_revenue_ctrl | task2 | False | False | True | True | stop | 0.0001778 | 2.295 |
| ex_case_latchinc_aaer4604_b3_t2new_latch_revenue_pos | task2 | True | False | True | False | stop | 0.0001724 | 1.865 |
| ex_case_lordstow_aaer4490_b3_t2b_lordstown_2020_preorders_ctrl | task2 | False | False | True | True | stop | 0.0001738 | 1.966 |
| ex_case_lordstow_aaer4490_b3_t2b_lordstown_2020_preorders_pos | task2 | True | False | True | False | stop | 0.0001774 | 2.145 |
| ex_case_marvellt_aaer4076_b3_t2new_marvell_pull_ins_ctrl | task2 | False | False | True | True | stop | 0.0001782 | 1.616 |
| ex_case_marvellt_aaer4076_b3_t2new_marvell_pull_ins_pos | task2 | True | False | True | False | stop | 0.0001521 | 1.626 |
| ex_case_maxwellt_aaer3932_b3_t2b_maxwell_2012_q3_receivables_ctrl | task2 | False | False | True | True | stop | 0.000184 | 1.806 |
| ex_case_maxwellt_aaer3932_b3_t2b_maxwell_2012_q3_receivables_pos | task2 | True | False | True | False | stop | 0.0002258 | 3.388 |
| ex_case_ocwenfin_aaer3733_b3_t2b_ocwen_2013_hlss_ctrl | task2 | False | False | True | True | stop | 0.0001767 | 1.98 |
| ex_case_ocwenfin_aaer3733_b3_t2b_ocwen_2013_hlss_pos | task2 | True | False | True | False | stop | 0.0001488 | 1.659 |
| ex_case_overseas_aaer3855_b3_t2a_osg_fy2011_ctrl | task2 | False | False | True | True | stop | 0.0001787 | 1.943 |
| ex_case_overseas_aaer3855_b3_t2a_osg_fy2011_pos | task2 | True | False | True | False | stop | 0.000189 | 2.024 |
| ex_case_pareteum_aaer4247_b3_t2b_pareteum_2018_revenue_ctrl | task2 | False | False | True | True | stop | 0.0001943 | 2.198 |
| ex_case_pareteum_aaer4247_b3_t2b_pareteum_2018_revenue_pos | task2 | True | False | True | False | stop | 0.0002028 | 3.067 |
| ex_case_parknati_aaer3804_b3_t2b_park_2010_vision_reserve_ctrl | task2 | False | False | True | True | stop | 0.0002005 | 2.276 |
| ex_case_parknati_aaer3804_b3_t2b_park_2010_vision_reserve_pos | task2 | True | False | True | False | stop | 0.0002395 | 2.379 |
| ex_case_rol_aaer4294_t2 | task2 | True | False | True | False | stop | 0.0002162 | 2.113 |
| ex_case_rol_aaer4294_x_t2_ctrl_q1_2019 | task2 | False | False | True | True | stop | 0.0002011 | 2.763 |
| ex_case_rol_aaer4294_x_t2_q2_2017 | task2 | True | False | True | False | stop | 0.0001625 | 1.928 |
| ex_case_saexplor_aaer4402_b3_t2b_saexploration_2018_receivable_ctrl | task2 | False | False | True | True | stop | 0.0001844 | 2.15 |
| ex_case_saexplor_aaer4402_b3_t2b_saexploration_2018_receivable_pos | task2 | True | False | True | False | stop | 0.0002413 | 2.563 |
| ex_case_sequenti_aaer4277_b3_t2b_sequential_2017_q3_goodwill_ctrl | task2 | False | False | True | True | stop | 0.0001946 | 2.283 |
| ex_case_sequenti_aaer4277_b3_t2b_sequential_2017_q3_goodwill_pos | task2 | True | False | True | False | stop | 0.0001713 | 2.555 |
| ex_case_sncr_aaer4302_t2 | task2 | True | False | True | False | stop | 0.0001904 | 2.263 |
| ex_case_sncr_aaer4302_t2_ctrl | task2 | False | False | True | True | stop | 0.0002795 | 3.047 |
| ex_case_sncr_aaer4302_x_t2_ctrl_rev_fy2021 | task2 | False | False | True | True | stop | 0.0002113 | 2.725 |
| ex_case_stonemor_aaer4107_b3_t2b_stonemor_2016_h1_cash_ctrl | task2 | False | False | True | True | stop | 0.0002069 | 3.19 |
| ex_case_stonemor_aaer4107_b3_t2b_stonemor_2016_h1_cash_pos | task2 | True | False | True | False | stop | 0.0001883 | 2.022 |
| ex_case_underarm_aaer4220_b3_t2b_under_armour_2016_q3_growth_ctrl | task2 | False | False | True | True | stop | 0.0001994 | 2.45 |
| ex_case_underarm_aaer4220_b3_t2b_under_armour_2016_q3_growth_pos | task2 | True | False | True | False | stop | 0.0001705 | 2.246 |
| ex_case_unitedpa_aaer4542_b3_t2b_ups_2020_q3_freight_goodwill_ctrl | task2 | False | False | True | True | stop | 0.0001661 | 1.938 |
| ex_case_unitedpa_aaer4542_b3_t2b_ups_2020_q3_freight_goodwill_pos | task2 | True | False | True | False | stop | 0.0001998 | 2.117 |
| ex_case_vereitin_aaer4149_b3_t2new_vereit_affo_ctrl | task2 | False | False | True | True | stop | 0.0001958 | 1.976 |
| ex_case_vereitin_aaer4149_b3_t2new_vereit_affo_pos | task2 | True | False | True | False | stop | 0.0001771 | 2.096 |
| ex_case_weatherf_aaer3806_b3_t2b_weatherford_2011_tax_ctrl | task2 | False | False | True | True | stop | 0.0001997 | 2.115 |
| ex_case_weatherf_aaer3806_b3_t2b_weatherford_2011_tax_pos | task2 | True | False | True | False | stop | 0.0001927 | 2.27 |

## Usage
- original calls: {'n_calls': 68, 'n_from_cache': 0, 'prompt_tokens': 30171, 'completion_tokens': 21191, 'cost_usd_known_total': 0.0136126, 'n_cost_known': 68, 'n_cost_unknown': 0, 'mean_latency_s': 2.250661764705882}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0
