# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

Run `a223_task2_gpt-6-luna__baseline`  mode=development  plan=c72a052a8324cc63
Output mode: prompt_only_json (paper-style) · method: baseline · parse mode: lenient
Requested model: `openai/gpt-6-luna`  prompt-template hash: `964166d36c06`
Completed 68/68

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task2 (n=68)
- accuracy 0.471; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.320; by universe: declared=0.320, gold_present=0.320, gold_or_pred_present=0.320
- binary positive-class (true) F1 diagnostic: 0.000
- ROUGE (stemmer_false; n_cond=32/68, no-gold-expl=0): R1 cond 0.185 gated 0.087; RL cond 0.128 gated 0.060
- ROUGE (stemmer_true; n_cond=32/68, no-gold-expl=0): R1 cond 0.202 gated 0.095; RL cond 0.134 gated 0.063
- baseline constant_true: accuracy 0.515, macro-F1 0.340
- baseline constant_false: accuracy 0.485, macro-F1 0.327
- explanation faithfulness (lower is better): unsupported amounts 0.015, unsupported periods 0.000 (n=68 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_adtinc_aaer4009_b3_t2a_adt_fy2017_ctrl | task2 | False | False | True | True | stop | 7.85e-05 | 1.13 |
| ex_case_adtinc_aaer4009_b3_t2a_adt_fy2017_pos | task2 | True | False | True | False | stop | 7.54e-05 | 0.749 |
| ex_case_adtinc_aaer4009_b3_t2a_adt_q12018_ctrl | task2 | False | False | True | True | stop | 7.46e-05 | 1.026 |
| ex_case_adtinc_aaer4009_b3_t2a_adt_q12018_pos | task2 | True | False | True | False | stop | 7.09e-05 | 0.903 |
| ex_case_broogeen_aaer4480_b3_t2new_brooge_fy20_ctrl | task2 | False | False | True | True | stop | 4.97e-05 | 0.777 |
| ex_case_broogeen_aaer4480_b3_t2new_brooge_fy20_pos | task2 | True | False | True | False | stop | 6.36e-05 | 0.998 |
| ex_case_calumets_aaer4102_b3_t2new_calumet_fy17_ctrl | task2 | False | False | True | True | stop | 7.06e-05 | 0.9 |
| ex_case_calumets_aaer4102_b3_t2new_calumet_fy17_pos | task2 | True | False | True | False | stop | 5.9e-05 | 0.791 |
| ex_case_celsiush_aaer4559_b3_t2new_celsius_stock_comp_ctrl | task2 | False | False | True | True | stop | 6.7e-05 | 1.452 |
| ex_case_celsiush_aaer4559_b3_t2new_celsius_stock_comp_pos | task2 | True | False | True | False | stop | 8.16e-05 | 0.787 |
| ex_case_cloopeng_aaer4487_b3_t2new_cloopen_revenue_ctrl | task2 | False | True | True | False | stop | 0.00012 | 1.315 |
| ex_case_cloopeng_aaer4487_b3_t2new_cloopen_revenue_pos | task2 | True | False | True | False | stop | 5.38e-05 | 0.781 |
| ex_case_cmp_aaer4340_x_t2_cap_fy2017 | task2 | True | False | True | False | stop | 6.82e-05 | 0.842 |
| ex_case_cpiaeros_aaer4510_b3_t2a_cpiaero_fy2018_ctrl | task2 | False | False | True | True | stop | 6.51e-05 | 1.235 |
| ex_case_cpiaeros_aaer4510_b3_t2a_cpiaero_fy2018_pos | task2 | True | False | True | False | stop | 5.79e-05 | 1.1 |
| ex_case_dadanexu_aaer4600_b3_t2new_dada_q223_ctrl | task2 | False | False | True | True | stop | 6.1e-05 | 0.844 |
| ex_case_dadanexu_aaer4600_b3_t2new_dada_q223_pos | task2 | True | False | True | False | stop | 5.06e-05 | 0.851 |
| ex_case_dxctechn_aaer4391_b3_t2new_dxc_tsi_ctrl | task2 | False | False | True | True | stop | 6.86e-05 | 0.859 |
| ex_case_dxctechn_aaer4391_b3_t2new_dxc_tsi_pos | task2 | True | False | True | False | stop | 5.56e-05 | 0.803 |
| ex_case_greatlak_aaer3593_b3_t2a_gldd_q32012_ctrl | task2 | False | False | True | True | stop | 6.23e-05 | 1.042 |
| ex_case_greatlak_aaer3593_b3_t2a_gldd_q32012_pos | task2 | True | False | True | False | stop | 6.04e-05 | 0.938 |
| ex_case_homeloan_aaer3713_b3_t2a_hlss_fy2013_ctrl | task2 | False | False | True | True | stop | 7.66e-05 | 0.965 |
| ex_case_homeloan_aaer3713_b3_t2a_hlss_fy2013_pos | task2 | True | False | True | False | stop | 7.81e-05 | 1.082 |
| ex_case_kbrinc_aaer3946_b3_t2new_kbr_backlog_ctrl | task2 | False | False | True | True | stop | 6.46e-05 | 0.984 |
| ex_case_kbrinc_aaer3946_b3_t2new_kbr_backlog_pos | task2 | True | False | True | False | stop | 5.36e-05 | 0.844 |
| ex_case_kcapfina_aaer3995_b3_t2a_kcap_fy2013_ctrl | task2 | False | False | True | True | stop | 5.37e-05 | 0.838 |
| ex_case_kcapfina_aaer3995_b3_t2a_kcap_fy2013_pos | task2 | True | False | True | False | stop | 5.4e-05 | 0.776 |
| ex_case_khc_aaer4248_t2 | task2 | True | False | True | False | stop | 4.18e-05 | 0.777 |
| ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021 | task2 | False | False | True | True | stop | 5.07e-05 | 0.889 |
| ex_case_khc_aaer4248_x_t2_ebitda_fy2017 | task2 | True | False | True | False | stop | 4.24e-05 | 0.797 |
| ex_case_l3techno_aaer3844_b3_t2b_l3_2013_c12_ctrl | task2 | False | False | True | True | stop | 7.14e-05 | 0.91 |
| ex_case_l3techno_aaer3844_b3_t2b_l3_2013_c12_pos | task2 | True | False | True | False | stop | 5.84e-05 | 0.909 |
| ex_case_latchinc_aaer4604_b3_t2new_latch_revenue_ctrl | task2 | False | False | True | True | stop | 6.02e-05 | 1.045 |
| ex_case_latchinc_aaer4604_b3_t2new_latch_revenue_pos | task2 | True | False | True | False | stop | 6.58e-05 | 1.048 |
| ex_case_lordstow_aaer4490_b3_t2b_lordstown_2020_preorders_ctrl | task2 | False | False | True | True | stop | 7e-05 | 0.823 |
| ex_case_lordstow_aaer4490_b3_t2b_lordstown_2020_preorders_pos | task2 | True | False | True | False | stop | 4.94e-05 | 0.741 |
| ex_case_marvellt_aaer4076_b3_t2new_marvell_pull_ins_ctrl | task2 | False | False | True | True | stop | 7.46e-05 | 0.916 |
| ex_case_marvellt_aaer4076_b3_t2new_marvell_pull_ins_pos | task2 | True | False | True | False | stop | 5.73e-05 | 0.86 |
| ex_case_maxwellt_aaer3932_b3_t2b_maxwell_2012_q3_receivables_ctrl | task2 | False | False | True | True | stop | 5.15e-05 | 0.836 |
| ex_case_maxwellt_aaer3932_b3_t2b_maxwell_2012_q3_receivables_pos | task2 | True | False | True | False | stop | 5.89e-05 | 1.047 |
| ex_case_ocwenfin_aaer3733_b3_t2b_ocwen_2013_hlss_ctrl | task2 | False | False | True | True | stop | 5.94e-05 | 1.197 |
| ex_case_ocwenfin_aaer3733_b3_t2b_ocwen_2013_hlss_pos | task2 | True | False | True | False | stop | 4.99e-05 | 0.895 |
| ex_case_overseas_aaer3855_b3_t2a_osg_fy2011_ctrl | task2 | False | False | True | True | stop | 5.77e-05 | 0.892 |
| ex_case_overseas_aaer3855_b3_t2a_osg_fy2011_pos | task2 | True | False | True | False | stop | 5.37e-05 | 0.736 |
| ex_case_pareteum_aaer4247_b3_t2b_pareteum_2018_revenue_ctrl | task2 | False | False | True | True | stop | 6.34e-05 | 0.81 |
| ex_case_pareteum_aaer4247_b3_t2b_pareteum_2018_revenue_pos | task2 | True | False | True | False | stop | 6.16e-05 | 0.887 |
| ex_case_parknati_aaer3804_b3_t2b_park_2010_vision_reserve_ctrl | task2 | False | False | True | True | stop | 8.05e-05 | 1.002 |
| ex_case_parknati_aaer3804_b3_t2b_park_2010_vision_reserve_pos | task2 | True | False | True | False | stop | 7.1e-05 | 0.746 |
| ex_case_rol_aaer4294_t2 | task2 | True | False | True | False | stop | 5.81e-05 | 0.862 |
| ex_case_rol_aaer4294_x_t2_ctrl_q1_2019 | task2 | False | False | True | True | stop | 6.7e-05 | 0.968 |
| ex_case_rol_aaer4294_x_t2_q2_2017 | task2 | True | False | True | False | stop | 5.92e-05 | 2.35 |
| ex_case_saexplor_aaer4402_b3_t2b_saexploration_2018_receivable_ctrl | task2 | False | False | True | True | stop | 7.06e-05 | 1.049 |
| ex_case_saexplor_aaer4402_b3_t2b_saexploration_2018_receivable_pos | task2 | True | False | True | False | stop | 9.19e-05 | 1.253 |
| ex_case_sequenti_aaer4277_b3_t2b_sequential_2017_q3_goodwill_ctrl | task2 | False | False | True | True | stop | 6.38e-05 | 0.834 |
| ex_case_sequenti_aaer4277_b3_t2b_sequential_2017_q3_goodwill_pos | task2 | True | False | True | False | stop | 6.79e-05 | 1.208 |
| ex_case_sncr_aaer4302_t2 | task2 | True | False | True | False | stop | 6.66e-05 | 1.211 |
| ex_case_sncr_aaer4302_t2_ctrl | task2 | False | False | True | True | stop | 5.27e-05 | 1.11 |
| ex_case_sncr_aaer4302_x_t2_ctrl_rev_fy2021 | task2 | False | False | True | True | stop | 6.05e-05 | 1.083 |
| ex_case_stonemor_aaer4107_b3_t2b_stonemor_2016_h1_cash_ctrl | task2 | False | False | True | True | stop | 6.48e-05 | 0.963 |
| ex_case_stonemor_aaer4107_b3_t2b_stonemor_2016_h1_cash_pos | task2 | True | False | True | False | stop | 6.18e-05 | 0.955 |
| ex_case_underarm_aaer4220_b3_t2b_under_armour_2016_q3_growth_ctrl | task2 | False | False | True | True | stop | 5.12e-05 | 0.854 |
| ex_case_underarm_aaer4220_b3_t2b_under_armour_2016_q3_growth_pos | task2 | True | False | True | False | stop | 4.56e-05 | 0.863 |
| ex_case_unitedpa_aaer4542_b3_t2b_ups_2020_q3_freight_goodwill_ctrl | task2 | False | False | True | True | stop | 6.02e-05 | 1.008 |
| ex_case_unitedpa_aaer4542_b3_t2b_ups_2020_q3_freight_goodwill_pos | task2 | True | False | True | False | stop | 6.67e-05 | 0.841 |
| ex_case_vereitin_aaer4149_b3_t2new_vereit_affo_ctrl | task2 | False | False | True | True | stop | 6.77e-05 | 0.948 |
| ex_case_vereitin_aaer4149_b3_t2new_vereit_affo_pos | task2 | True | False | True | False | stop | 5.25e-05 | 0.907 |
| ex_case_weatherf_aaer3806_b3_t2b_weatherford_2011_tax_ctrl | task2 | False | False | True | True | stop | 6.74e-05 | 0.815 |
| ex_case_weatherf_aaer3806_b3_t2b_weatherford_2011_tax_pos | task2 | True | False | True | False | stop | 5.62e-05 | 0.737 |

## Usage
- original calls: {'n_calls': 68, 'n_from_cache': 0, 'prompt_tokens': 19275, 'completion_tokens': 4739, 'cost_usd_known_total': 0.004297, 'n_cost_known': 68, 'n_cost_unknown': 0, 'mean_latency_s': 0.9587352941176471}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0
