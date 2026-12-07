# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

Run `a223_task1_deepseek-v4-flash__t1_guided_v1`  mode=development  plan=756e2d5cf94d46f4
Output mode: prompt_only_json (paper-style) · method: t1_guided_v1 · parse mode: lenient
Requested model: `deepseek/deepseek-v4-flash`  prompt-template hash: `964166d36c06`
Completed 20/20

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task1 (n=20)
- accuracy 0.850; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.840; by universe: declared=0.840, gold_present=0.840, gold_or_pred_present=0.840
- binary positive-class (false) F1 diagnostic: 0.800
- ROUGE (stemmer_false; n_cond=17/20, no-gold-expl=0): R1 cond 0.352 gated 0.299; RL cond 0.211 gated 0.179
- ROUGE (stemmer_true; n_cond=17/20, no-gold-expl=0): R1 cond 0.380 gated 0.323; RL cond 0.217 gated 0.185
- baseline constant_true: accuracy 0.600, macro-F1 0.375
- baseline constant_false: accuracy 0.400, macro-F1 0.286
- explanation faithfulness (lower is better): unsupported amounts 0.000, unsupported periods 0.000 (n=20 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_archerda_aaer4582_b3_t1_adm_01 | task1 | False | True | True | False | stop | 7.8678e-05 | 2.344 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_01 | task1 | False | True | True | False | stop | 9.1548e-05 | 3.252 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_02 | task1 | True | True | True | True | stop | 7.479e-05 | 1.864 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_01 | task1 | False | False | True | True | stop | 9.099e-05 | 4.674 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_02 | task1 | False | False | True | True | stop | 8.811e-05 | 1.745 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_03 | task1 | True | True | True | True | stop | 6.0948e-05 | 0.977 |
| ex_case_fluorcor_rel3498292_b3_t1_flr_02 | task1 | True | True | True | True | stop | 7.4448e-05 | 2.481 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2017_materials_revenue | task1 | True | True | True | True | stop | 7.551e-05 | 1.315 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2018_transportation_gross_profit | task1 | True | False | True | False | stop | 8.4168e-05 | 1.882 |
| ex_case_khc_aaer4248_t1 | task1 | True | True | True | True | stop | 9.333e-05 | 4.038 |
| ex_case_mat_aaer4355_t1 | task1 | True | True | True | True | stop | 6.8238e-05 | 1.436 |
| ex_case_mat_aaer4355_t1_ctrl | task1 | True | True | True | True | stop | 7.533e-05 | 1.791 |
| ex_case_maxwellt_aaer3932_b3_t1_mxwl_01 | task1 | False | False | True | True | stop | 8.829e-05 | 1.98 |
| ex_case_pareteum_aaer4247_b3_t1_pare_01 | task1 | False | False | True | True | stop | 9.216e-05 | 2.297 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_03 | task1 | True | True | True | True | stop | 6.7248e-05 | 2.533 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_04 | task1 | True | True | True | True | stop | 7.38e-05 | 1.456 |
| ex_case_powersol_aaer4169_b3_t1_psi_02 | task1 | True | True | True | True | stop | 7.4808e-05 | 1.429 |
| ex_case_pyxusint_aaer3993_b3_t1_pyx_02 | task1 | True | True | True | True | stop | 8.109e-05 | 2.464 |
| ex_case_singular_aaer4557_b3_t1b_sing_2021_doubtful_accounts | task1 | False | False | True | True | stop | 7.2738e-05 | 4.578 |
| ex_case_sncr_aaer4302_t1 | task1 | False | False | True | True | stop | 8.5068e-05 | 4.099 |

## Usage
- original calls: {'n_calls': 20, 'n_from_cache': 0, 'prompt_tokens': 13147, 'completion_tokens': 3291, 'cost_usd_known_total': 0.00159129, 'n_cost_known': 20, 'n_cost_unknown': 0, 'mean_latency_s': 2.43175}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0
