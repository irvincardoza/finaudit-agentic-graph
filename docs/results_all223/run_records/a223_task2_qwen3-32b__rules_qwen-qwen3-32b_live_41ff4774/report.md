# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

# PROPOSED METHOD RUN (rules): same model-visible inputs as the baseline; compare only on identical examples

Run `a223_task2_qwen3-32b__rules`  mode=development  plan=41ff4774e5af70cb
Output mode: prompt_only_json (paper-style) · method: {'name': 'rules', 'votes': 1, 'vote_temperature': 0.7, 'revise': True, 'rule_hint': True, 'template_hash': '76abb8d973ba926bc0f94c9e404314d2aedc2e1531fdf2dffa8a778a97e513d8', 'rules_hash': 'd1c69db55219db9f7ac0ca9f8ff1670235193fa3956a7ecba218ff0c64e53c59'} · parse mode: strict
Requested model: `qwen/qwen3-32b`  prompt-template hash: `964166d36c06`
Completed 68/68

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task2 (n=68)
- accuracy 0.515; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.424; by universe: declared=0.424, gold_present=0.424, gold_or_pred_present=0.424
- binary positive-class (true) F1 diagnostic: 0.195
- ROUGE (stemmer_false; n_cond=35/68, no-gold-expl=0): R1 cond 0.182 gated 0.094; RL cond 0.131 gated 0.067
- ROUGE (stemmer_true; n_cond=35/68, no-gold-expl=0): R1 cond 0.196 gated 0.101; RL cond 0.136 gated 0.070
- baseline constant_true: accuracy 0.515, macro-F1 0.340
- baseline constant_false: accuracy 0.485, macro-F1 0.327
- explanation faithfulness (lower is better): unsupported amounts 0.000, unsupported periods 0.000 (n=68 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_adtinc_aaer4009_b3_t2a_adt_fy2017_ctrl | task2 | False | True | True | False | stop | 8.94e-05 | 11.459 |
| ex_case_adtinc_aaer4009_b3_t2a_adt_fy2017_pos | task2 | True | False | True | False | stop | 8.388e-05 | 10.844 |
| ex_case_adtinc_aaer4009_b3_t2a_adt_q12018_ctrl | task2 | False | False | True | True | stop | 7.244e-05 | 8.474 |
| ex_case_adtinc_aaer4009_b3_t2a_adt_q12018_pos | task2 | True | False | True | False | stop | 6.984e-05 | 6.358 |
| ex_case_broogeen_aaer4480_b3_t2new_brooge_fy20_ctrl | task2 | False | False | True | True | stop | 5.168e-05 | 4.117 |
| ex_case_broogeen_aaer4480_b3_t2new_brooge_fy20_pos | task2 | True | True | True | True | stop | 6.44e-05 | 5.716 |
| ex_case_calumets_aaer4102_b3_t2new_calumet_fy17_ctrl | task2 | False | False | True | True | stop | 6.724e-05 | 5.114 |
| ex_case_calumets_aaer4102_b3_t2new_calumet_fy17_pos | task2 | True | False | True | False | stop | 6.284e-05 | 4.654 |
| ex_case_celsiush_aaer4559_b3_t2new_celsius_stock_comp_ctrl | task2 | False | False | True | True | stop | 6.6e-05 | 3.424 |
| ex_case_celsiush_aaer4559_b3_t2new_celsius_stock_comp_pos | task2 | True | False | True | False | stop | 7.884e-05 | 5.008 |
| ex_case_cloopeng_aaer4487_b3_t2new_cloopen_revenue_ctrl | task2 | False | False | True | True | stop | 8.284e-05 | 4.494 |
| ex_case_cloopeng_aaer4487_b3_t2new_cloopen_revenue_pos | task2 | True | False | True | False | stop | 5.452e-05 | 6.588 |
| ex_case_cmp_aaer4340_x_t2_cap_fy2017 | task2 | True | False | True | False | stop | 6.736e-05 | 5.924 |
| ex_case_cpiaeros_aaer4510_b3_t2a_cpiaero_fy2018_ctrl | task2 | False | False | True | True | stop | 7.06e-05 | 5.841 |
| ex_case_cpiaeros_aaer4510_b3_t2a_cpiaero_fy2018_pos | task2 | True | False | True | False | stop | 6.2e-05 | 5.059 |
| ex_case_dadanexu_aaer4600_b3_t2new_dada_q223_ctrl | task2 | False | False | True | True | stop | 5.708e-05 | 4.142 |
| ex_case_dadanexu_aaer4600_b3_t2new_dada_q223_pos | task2 | True | True | True | True | stop | 5.672e-05 | 3.713 |
| ex_case_dxctechn_aaer4391_b3_t2new_dxc_tsi_ctrl | task2 | False | False | True | True | stop | 6.532e-05 | 3.513 |
| ex_case_dxctechn_aaer4391_b3_t2new_dxc_tsi_pos | task2 | True | False | True | False | stop | 5.104e-05 | 4.651 |
| ex_case_greatlak_aaer3593_b3_t2a_gldd_q32012_ctrl | task2 | False | False | True | True | stop | 6.736e-05 | 8.19 |
| ex_case_greatlak_aaer3593_b3_t2a_gldd_q32012_pos | task2 | True | False | True | False | stop | 6.772e-05 | 4.855 |
| ex_case_homeloan_aaer3713_b3_t2a_hlss_fy2013_ctrl | task2 | False | False | True | True | stop | 7.308e-05 | 4.751 |
| ex_case_homeloan_aaer3713_b3_t2a_hlss_fy2013_pos | task2 | True | False | True | False | stop | 7.06e-05 | 3.661 |
| ex_case_kbrinc_aaer3946_b3_t2new_kbr_backlog_ctrl | task2 | False | False | True | True | stop | 5.38e-05 | 2.852 |
| ex_case_kbrinc_aaer3946_b3_t2new_kbr_backlog_pos | task2 | True | False | True | False | stop | 5.152e-05 | 1.835 |
| ex_case_kcapfina_aaer3995_b3_t2a_kcap_fy2013_ctrl | task2 | False | False | True | True | stop | 5.688e-05 | 21.724 |
| ex_case_kcapfina_aaer3995_b3_t2a_kcap_fy2013_pos | task2 | True | False | True | False | stop | 5.552e-05 | 6.63 |
| ex_case_khc_aaer4248_t2 | task2 | True | False | True | False | stop | 4.696e-05 | 4.052 |
| ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021 | task2 | False | False | True | True | stop | 5.064e-05 | 7.539 |
| ex_case_khc_aaer4248_x_t2_ebitda_fy2017 | task2 | True | False | True | False | stop | 4.74e-05 | 4.417 |
| ex_case_l3techno_aaer3844_b3_t2b_l3_2013_c12_ctrl | task2 | False | False | True | True | stop | 6.472e-05 | 5.421 |
| ex_case_l3techno_aaer3844_b3_t2b_l3_2013_c12_pos | task2 | True | False | True | False | stop | 5.968e-05 | 3.282 |
| ex_case_latchinc_aaer4604_b3_t2new_latch_revenue_ctrl | task2 | False | False | True | True | stop | 6.132e-05 | 5.696 |
| ex_case_latchinc_aaer4604_b3_t2new_latch_revenue_pos | task2 | True | False | True | False | stop | 6.108e-05 | 5.736 |
| ex_case_lordstow_aaer4490_b3_t2b_lordstown_2020_preorders_ctrl | task2 | False | True | True | False | stop | 6.22e-05 | 3.464 |
| ex_case_lordstow_aaer4490_b3_t2b_lordstown_2020_preorders_pos | task2 | True | True | True | True | stop | 5.904e-05 | 4.447 |
| ex_case_marvellt_aaer4076_b3_t2new_marvell_pull_ins_ctrl | task2 | False | False | True | True | stop | 7.204e-05 | 7.446 |
| ex_case_marvellt_aaer4076_b3_t2new_marvell_pull_ins_pos | task2 | True | False | True | False | stop | 6.22e-05 | 4.855 |
| ex_case_maxwellt_aaer3932_b3_t2b_maxwell_2012_q3_receivables_ctrl | task2 | False | False | True | True | stop | 5.44e-05 | 2.454 |
| ex_case_maxwellt_aaer3932_b3_t2b_maxwell_2012_q3_receivables_pos | task2 | True | False | True | False | stop | 6.828e-05 | 3.792 |
| ex_case_ocwenfin_aaer3733_b3_t2b_ocwen_2013_hlss_ctrl | task2 | False | False | True | True | stop | 4.844e-05 | 4.092 |
| ex_case_ocwenfin_aaer3733_b3_t2b_ocwen_2013_hlss_pos | task2 | True | False | True | False | stop | 4.704e-05 | 12.174 |
| ex_case_overseas_aaer3855_b3_t2a_osg_fy2011_ctrl | task2 | False | False | True | True | stop | 5.396e-05 | 7.532 |
| ex_case_overseas_aaer3855_b3_t2a_osg_fy2011_pos | task2 | True | False | True | False | stop | 6.24e-05 | 8.112 |
| ex_case_pareteum_aaer4247_b3_t2b_pareteum_2018_revenue_ctrl | task2 | False | False | True | True | stop | 6.12e-05 | 4.328 |
| ex_case_pareteum_aaer4247_b3_t2b_pareteum_2018_revenue_pos | task2 | True | False | True | False | stop | 5.484e-05 | 14.128 |
| ex_case_parknati_aaer3804_b3_t2b_park_2010_vision_reserve_ctrl | task2 | False | False | True | True | stop | 7.244e-05 | 3.045 |
| ex_case_parknati_aaer3804_b3_t2b_park_2010_vision_reserve_pos | task2 | True | False | True | False | stop | 7.692e-05 | 5.482 |
| ex_case_rol_aaer4294_t2 | task2 | True | False | True | False | stop | 5.544e-05 | 4.984 |
| ex_case_rol_aaer4294_x_t2_ctrl_q1_2019 | task2 | False | False | True | True | stop | 6.532e-05 | 5.271 |
| ex_case_rol_aaer4294_x_t2_q2_2017 | task2 | True | False | True | False | stop | 4.972e-05 | 4.073 |
| ex_case_saexplor_aaer4402_b3_t2b_saexploration_2018_receivable_ctrl | task2 | False | False | True | True | stop | 6.416e-05 | 4.289 |
| ex_case_saexplor_aaer4402_b3_t2b_saexploration_2018_receivable_pos | task2 | True | False | True | False | stop | 6.976e-05 | 4.072 |
| ex_case_sequenti_aaer4277_b3_t2b_sequential_2017_q3_goodwill_ctrl | task2 | False | False | True | True | stop | 6.224e-05 | 9.663 |
| ex_case_sequenti_aaer4277_b3_t2b_sequential_2017_q3_goodwill_pos | task2 | True | False | True | False | stop | 5.932e-05 | 5.435 |
| ex_case_sncr_aaer4302_t2 | task2 | True | False | True | False | stop | 6.008e-05 | 4.254 |
| ex_case_sncr_aaer4302_t2_ctrl | task2 | False | False | True | True | stop | 4.796e-05 | 4.81 |
| ex_case_sncr_aaer4302_x_t2_ctrl_rev_fy2021 | task2 | False | False | True | True | stop | 4.924e-05 | 3.684 |
| ex_case_stonemor_aaer4107_b3_t2b_stonemor_2016_h1_cash_ctrl | task2 | False | False | True | True | stop | 5.616e-05 | 5.842 |
| ex_case_stonemor_aaer4107_b3_t2b_stonemor_2016_h1_cash_pos | task2 | True | False | True | False | stop | 5.292e-05 | 5.255 |
| ex_case_underarm_aaer4220_b3_t2b_under_armour_2016_q3_growth_ctrl | task2 | False | False | True | True | stop | 5.312e-05 | 3.436 |
| ex_case_underarm_aaer4220_b3_t2b_under_armour_2016_q3_growth_pos | task2 | True | False | True | False | stop | 5.188e-05 | 3.139 |
| ex_case_unitedpa_aaer4542_b3_t2b_ups_2020_q3_freight_goodwill_ctrl | task2 | False | False | True | True | stop | 5.876e-05 | 4.836 |
| ex_case_unitedpa_aaer4542_b3_t2b_ups_2020_q3_freight_goodwill_pos | task2 | True | False | True | False | stop | 6.8e-05 | 6.519 |
| ex_case_vereitin_aaer4149_b3_t2new_vereit_affo_ctrl | task2 | False | False | True | True | stop | 6.164e-05 | 4.285 |
| ex_case_vereitin_aaer4149_b3_t2new_vereit_affo_pos | task2 | True | True | True | True | stop | 6.064e-05 | 2.999 |
| ex_case_weatherf_aaer3806_b3_t2b_weatherford_2011_tax_ctrl | task2 | False | False | True | True | stop | 6.92e-05 | 4.27 |
| ex_case_weatherf_aaer3806_b3_t2b_weatherford_2011_tax_pos | task2 | True | False | True | False | stop | 6.328e-05 | 4.217 |

## Usage
- original calls: {'n_calls': 68, 'n_from_cache': 0, 'prompt_tokens': 27782, 'completion_tokens': 7050, 'cost_usd_known_total': 0.00419656, 'n_cost_known': 68, 'n_cost_unknown': 0, 'mean_latency_s': 5.594382352941176}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0

## Method diagnostics
- examples: 68; calls: 68 (mean 1.00 per example)
- verification triggered a revision on 0 example(s); revision accepted 0; label flipped by an accepted revision 0
- vote ties: 0; analysis steps not parseable as JSON (raw text passed on): 0
