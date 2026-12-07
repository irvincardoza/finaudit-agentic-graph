# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

# PROPOSED METHOD RUN (rules): same model-visible inputs as the baseline; compare only on identical examples

Run `a223_task2_deepseek-v4-flash__rules`  mode=development  plan=d86bd4de2f092bed
Output mode: prompt_only_json (paper-style) · method: {'name': 'rules', 'votes': 1, 'vote_temperature': 0.7, 'revise': True, 'rule_hint': True, 'template_hash': '76abb8d973ba926bc0f94c9e404314d2aedc2e1531fdf2dffa8a778a97e513d8', 'rules_hash': 'd1c69db55219db9f7ac0ca9f8ff1670235193fa3956a7ecba218ff0c64e53c59'} · parse mode: strict
Requested model: `deepseek/deepseek-v4-flash`  prompt-template hash: `964166d36c06`
Completed 68/68

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task2 (n=68)
- accuracy 0.529; invalid 1 (0.015); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.478; by universe: declared=0.478, gold_present=0.478, gold_or_pred_present=0.478
- binary positive-class (true) F1 diagnostic: 0.304
- ROUGE (stemmer_false; n_cond=36/68, no-gold-expl=0): R1 cond 0.201 gated 0.106; RL cond 0.132 gated 0.070
- ROUGE (stemmer_true; n_cond=36/68, no-gold-expl=0): R1 cond 0.219 gated 0.116; RL cond 0.141 gated 0.074
- baseline constant_true: accuracy 0.515, macro-F1 0.340
- baseline constant_false: accuracy 0.485, macro-F1 0.327
- invalid reasons: {'not_json': 1}
- explanation faithfulness (lower is better): unsupported amounts 0.000, unsupported periods 0.000 (n=67 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_adtinc_aaer4009_b3_t2a_adt_fy2017_ctrl | task2 | False | True | True | False | stop | 6.0948e-05 | 1.483 |
| ex_case_adtinc_aaer4009_b3_t2a_adt_fy2017_pos | task2 | True | False | True | False | stop | 5.3298e-05 | 2.924 |
| ex_case_adtinc_aaer4009_b3_t2a_adt_q12018_ctrl | task2 | False | False | True | True | stop | 4.4388e-05 | 1.505 |
| ex_case_adtinc_aaer4009_b3_t2a_adt_q12018_pos | task2 | True | False | True | False | stop | 4.2858e-05 | 2.096 |
| ex_case_broogeen_aaer4480_b3_t2new_brooge_fy20_ctrl | task2 | False | True | True | False | stop | 4.599e-05 | 1.043 |
| ex_case_broogeen_aaer4480_b3_t2new_brooge_fy20_pos | task2 | True | INVALID: not_json | False | False | stop | 6.327e-05 | 1.572 |
| ex_case_calumets_aaer4102_b3_t2new_calumet_fy17_ctrl | task2 | False | False | True | True | stop | 3.1068e-05 | 1.24 |
| ex_case_calumets_aaer4102_b3_t2new_calumet_fy17_pos | task2 | True | True | True | True | stop | 6.03e-05 | 1.531 |
| ex_case_celsiush_aaer4559_b3_t2new_celsius_stock_comp_ctrl | task2 | False | False | True | True | stop | 4.3938e-05 | 1.711 |
| ex_case_celsiush_aaer4559_b3_t2new_celsius_stock_comp_pos | task2 | True | False | True | False | stop | 4.9878e-05 | 1.103 |
| ex_case_cloopeng_aaer4487_b3_t2new_cloopen_revenue_ctrl | task2 | False | False | True | True | stop | 5.2848e-05 | 1.618 |
| ex_case_cloopeng_aaer4487_b3_t2new_cloopen_revenue_pos | task2 | True | False | True | False | stop | 5.112e-05 | 1.16 |
| ex_case_cmp_aaer4340_x_t2_cap_fy2017 | task2 | True | False | True | False | stop | 3.9348e-05 | 1.045 |
| ex_case_cpiaeros_aaer4510_b3_t2a_cpiaero_fy2018_ctrl | task2 | False | False | True | True | stop | 5.337e-05 | 0.961 |
| ex_case_cpiaeros_aaer4510_b3_t2a_cpiaero_fy2018_pos | task2 | True | False | True | False | stop | 4.347e-05 | 0.887 |
| ex_case_dadanexu_aaer4600_b3_t2new_dada_q223_ctrl | task2 | False | False | True | True | stop | 5.184e-05 | 0.799 |
| ex_case_dadanexu_aaer4600_b3_t2new_dada_q223_pos | task2 | True | True | True | True | stop | 4.644e-05 | 1.773 |
| ex_case_dxctechn_aaer4391_b3_t2new_dxc_tsi_ctrl | task2 | False | False | True | True | stop | 4.2318e-05 | 1.581 |
| ex_case_dxctechn_aaer4391_b3_t2new_dxc_tsi_pos | task2 | True | False | True | False | stop | 4.815e-05 | 0.973 |
| ex_case_greatlak_aaer3593_b3_t2a_gldd_q32012_ctrl | task2 | False | False | True | True | stop | 4.1688e-05 | 1.787 |
| ex_case_greatlak_aaer3593_b3_t2a_gldd_q32012_pos | task2 | True | False | True | False | stop | 3.5928e-05 | 1.074 |
| ex_case_homeloan_aaer3713_b3_t2a_hlss_fy2013_ctrl | task2 | False | True | True | False | stop | 4.3308e-05 | 1.173 |
| ex_case_homeloan_aaer3713_b3_t2a_hlss_fy2013_pos | task2 | True | True | True | True | stop | 5.1588e-05 | 1.636 |
| ex_case_kbrinc_aaer3946_b3_t2new_kbr_backlog_ctrl | task2 | False | False | True | True | stop | 5.931e-05 | 1.101 |
| ex_case_kbrinc_aaer3946_b3_t2new_kbr_backlog_pos | task2 | True | False | True | False | stop | 5.256e-05 | 1.458 |
| ex_case_kcapfina_aaer3995_b3_t2a_kcap_fy2013_ctrl | task2 | False | False | True | True | stop | 4.599e-05 | 1.251 |
| ex_case_kcapfina_aaer3995_b3_t2a_kcap_fy2013_pos | task2 | True | False | True | False | stop | 4.527e-05 | 2.686 |
| ex_case_khc_aaer4248_t2 | task2 | True | True | True | True | stop | 3.888e-05 | 1.079 |
| ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021 | task2 | False | False | True | True | stop | 4.41e-05 | 1.747 |
| ex_case_khc_aaer4248_x_t2_ebitda_fy2017 | task2 | True | False | True | False | stop | 4.176e-05 | 1.039 |
| ex_case_l3techno_aaer3844_b3_t2b_l3_2013_c12_ctrl | task2 | False | False | True | True | stop | 4.7988e-05 | 1.562 |
| ex_case_l3techno_aaer3844_b3_t2b_l3_2013_c12_pos | task2 | True | False | True | False | stop | 5.481e-05 | 1.379 |
| ex_case_latchinc_aaer4604_b3_t2new_latch_revenue_ctrl | task2 | False | False | True | True | stop | 4.959e-05 | 0.947 |
| ex_case_latchinc_aaer4604_b3_t2new_latch_revenue_pos | task2 | True | False | True | False | stop | 5.175e-05 | 1.767 |
| ex_case_lordstow_aaer4490_b3_t2b_lordstown_2020_preorders_ctrl | task2 | False | True | True | False | stop | 4.4658e-05 | 1.205 |
| ex_case_lordstow_aaer4490_b3_t2b_lordstown_2020_preorders_pos | task2 | True | True | True | True | stop | 5.04e-05 | 1.645 |
| ex_case_marvellt_aaer4076_b3_t2new_marvell_pull_ins_ctrl | task2 | False | False | True | True | stop | 4.4118e-05 | 1.486 |
| ex_case_marvellt_aaer4076_b3_t2new_marvell_pull_ins_pos | task2 | True | False | True | False | stop | 5.319e-05 | 1.636 |
| ex_case_maxwellt_aaer3932_b3_t2b_maxwell_2012_q3_receivables_ctrl | task2 | False | False | True | True | stop | 4.5e-05 | 0.912 |
| ex_case_maxwellt_aaer3932_b3_t2b_maxwell_2012_q3_receivables_pos | task2 | True | False | True | False | stop | 3.2778e-05 | 1.82 |
| ex_case_ocwenfin_aaer3733_b3_t2b_ocwen_2013_hlss_ctrl | task2 | False | False | True | True | stop | 4.068e-05 | 1.025 |
| ex_case_ocwenfin_aaer3733_b3_t2b_ocwen_2013_hlss_pos | task2 | True | False | True | False | stop | 4.032e-05 | 0.831 |
| ex_case_overseas_aaer3855_b3_t2a_osg_fy2011_ctrl | task2 | False | False | True | True | stop | 4.545e-05 | 1.094 |
| ex_case_overseas_aaer3855_b3_t2a_osg_fy2011_pos | task2 | True | False | True | False | stop | 4.95e-05 | 0.976 |
| ex_case_pareteum_aaer4247_b3_t2b_pareteum_2018_revenue_ctrl | task2 | False | False | True | True | stop | 4.0338e-05 | 2.246 |
| ex_case_pareteum_aaer4247_b3_t2b_pareteum_2018_revenue_pos | task2 | True | False | True | False | stop | 4.842e-05 | 1.732 |
| ex_case_parknati_aaer3804_b3_t2b_park_2010_vision_reserve_ctrl | task2 | False | False | True | True | stop | 4.8168e-05 | 3.196 |
| ex_case_parknati_aaer3804_b3_t2b_park_2010_vision_reserve_pos | task2 | True | False | True | False | stop | 4.7628e-05 | 2.264 |
| ex_case_rol_aaer4294_t2 | task2 | True | False | True | False | stop | 5.328e-05 | 1.025 |
| ex_case_rol_aaer4294_x_t2_ctrl_q1_2019 | task2 | False | False | True | True | stop | 4.3938e-05 | 2.213 |
| ex_case_rol_aaer4294_x_t2_q2_2017 | task2 | True | False | True | False | stop | 4.158e-05 | 1.212 |
| ex_case_saexplor_aaer4402_b3_t2b_saexploration_2018_receivable_ctrl | task2 | False | False | True | True | stop | 3.7548e-05 | 1.373 |
| ex_case_saexplor_aaer4402_b3_t2b_saexploration_2018_receivable_pos | task2 | True | True | True | True | stop | 5.7078e-05 | 3.297 |
| ex_case_sequenti_aaer4277_b3_t2b_sequential_2017_q3_goodwill_ctrl | task2 | False | False | True | True | stop | 4.5738e-05 | 2.542 |
| ex_case_sequenti_aaer4277_b3_t2b_sequential_2017_q3_goodwill_pos | task2 | True | False | True | False | stop | 5.508e-05 | 1.658 |
| ex_case_sncr_aaer4302_t2 | task2 | True | False | True | False | stop | 4.86e-05 | 2.001 |
| ex_case_sncr_aaer4302_t2_ctrl | task2 | False | False | True | True | stop | 4.095e-05 | 1.102 |
| ex_case_sncr_aaer4302_x_t2_ctrl_rev_fy2021 | task2 | False | False | True | True | stop | 4.689e-05 | 1.34 |
| ex_case_stonemor_aaer4107_b3_t2b_stonemor_2016_h1_cash_ctrl | task2 | False | False | True | True | stop | 4.626e-05 | 1.175 |
| ex_case_stonemor_aaer4107_b3_t2b_stonemor_2016_h1_cash_pos | task2 | True | False | True | False | stop | 4.698e-05 | 0.937 |
| ex_case_underarm_aaer4220_b3_t2b_under_armour_2016_q3_growth_ctrl | task2 | False | False | True | True | stop | 4.509e-05 | 0.853 |
| ex_case_underarm_aaer4220_b3_t2b_under_armour_2016_q3_growth_pos | task2 | True | False | True | False | stop | 4.347e-05 | 1.604 |
| ex_case_unitedpa_aaer4542_b3_t2b_ups_2020_q3_freight_goodwill_ctrl | task2 | False | False | True | True | stop | 2.9808e-05 | 1.305 |
| ex_case_unitedpa_aaer4542_b3_t2b_ups_2020_q3_freight_goodwill_pos | task2 | True | False | True | False | stop | 3.8808e-05 | 1.754 |
| ex_case_vereitin_aaer4149_b3_t2new_vereit_affo_ctrl | task2 | False | False | True | True | stop | 3.4218e-05 | 2.888 |
| ex_case_vereitin_aaer4149_b3_t2new_vereit_affo_pos | task2 | True | True | True | True | stop | 5.544e-05 | 2.457 |
| ex_case_weatherf_aaer3806_b3_t2b_weatherford_2011_tax_ctrl | task2 | False | False | True | True | stop | 3.5118e-05 | 0.996 |
| ex_case_weatherf_aaer3806_b3_t2b_weatherford_2011_tax_pos | task2 | True | False | True | False | stop | 4.788e-05 | 1.634 |

## Usage
- original calls: {'n_calls': 68, 'n_from_cache': 0, 'prompt_tokens': 25505, 'completion_tokens': 7738, 'cost_usd_known_total': 0.003153762, 'n_cost_known': 68, 'n_cost_unknown': 0, 'mean_latency_s': 1.53125}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0

## Method diagnostics
- examples: 68; calls: 68 (mean 1.00 per example)
- verification triggered a revision on 0 example(s); revision accepted 0; label flipped by an accepted revision 0
- vote ties: 0; analysis steps not parseable as JSON (raw text passed on): 0
