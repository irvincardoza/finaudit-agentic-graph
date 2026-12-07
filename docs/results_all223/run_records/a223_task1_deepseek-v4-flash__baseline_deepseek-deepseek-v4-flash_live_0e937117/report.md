# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

Run `a223_task1_deepseek-v4-flash__baseline`  mode=development  plan=0e9371171dcad8d8
Output mode: prompt_only_json (paper-style) · method: baseline · parse mode: lenient
Requested model: `deepseek/deepseek-v4-flash`  prompt-template hash: `964166d36c06`
Completed 20/20

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task1 (n=20)
- accuracy 0.500; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.451; by universe: declared=0.451, gold_present=0.451, gold_or_pred_present=0.451
- binary positive-class (false) F1 diagnostic: 0.615
- ROUGE (stemmer_false; n_cond=10/20, no-gold-expl=0): R1 cond 0.294 gated 0.147; RL cond 0.183 gated 0.091
- ROUGE (stemmer_true; n_cond=10/20, no-gold-expl=0): R1 cond 0.323 gated 0.162; RL cond 0.194 gated 0.097
- baseline constant_true: accuracy 0.600, macro-F1 0.375
- baseline constant_false: accuracy 0.400, macro-F1 0.286
- explanation faithfulness (lower is better): unsupported amounts 0.050, unsupported periods 0.000 (n=20 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_archerda_aaer4582_b3_t1_adm_01 | task1 | False | False | True | True | stop | 6.84e-05 | 2.456 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_01 | task1 | False | False | True | True | stop | 7.101e-05 | 1.619 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_02 | task1 | True | False | True | False | stop | 4.968e-05 | 1.773 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_01 | task1 | False | False | True | True | stop | 5.076e-05 | 1.25 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_02 | task1 | False | False | True | True | stop | 5.148e-05 | 3.96 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_03 | task1 | True | False | True | False | stop | 5.463e-05 | 1.73 |
| ex_case_fluorcor_rel3498292_b3_t1_flr_02 | task1 | True | False | True | False | stop | 6.363e-05 | 9.056 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2017_materials_revenue | task1 | True | False | True | False | stop | 4.428e-05 | 1.761 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2018_transportation_gross_profit | task1 | True | False | True | False | stop | 6.651e-05 | 3.583 |
| ex_case_khc_aaer4248_t1 | task1 | True | False | True | False | stop | 4.788e-05 | 2.692 |
| ex_case_mat_aaer4355_t1 | task1 | True | False | True | False | stop | 6.354e-05 | 1.048 |
| ex_case_mat_aaer4355_t1_ctrl | task1 | True | False | True | False | stop | 5.688e-05 | 1.05 |
| ex_case_maxwellt_aaer3932_b3_t1_mxwl_01 | task1 | False | False | True | True | stop | 5.31e-05 | 2.63 |
| ex_case_pareteum_aaer4247_b3_t1_pare_01 | task1 | False | False | True | True | stop | 4.959e-05 | 1.192 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_03 | task1 | True | False | True | False | stop | 5.409e-05 | 0.883 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_04 | task1 | True | True | True | True | stop | 4.311e-05 | 2.095 |
| ex_case_powersol_aaer4169_b3_t1_psi_02 | task1 | True | False | True | False | stop | 6.489e-05 | 1.456 |
| ex_case_pyxusint_aaer3993_b3_t1_pyx_02 | task1 | True | True | True | True | stop | 4.878e-05 | 1.061 |
| ex_case_singular_aaer4557_b3_t1b_sing_2021_doubtful_accounts | task1 | False | False | True | True | stop | 6.336e-05 | 2.727 |
| ex_case_sncr_aaer4302_t1 | task1 | False | False | True | True | stop | 6.489e-05 | 2.104 |

## Usage
- original calls: {'n_calls': 20, 'n_from_cache': 0, 'prompt_tokens': 6927, 'completion_tokens': 2817, 'cost_usd_known_total': 0.00113049, 'n_cost_known': 20, 'n_cost_unknown': 0, 'mean_latency_s': 2.3063}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0
