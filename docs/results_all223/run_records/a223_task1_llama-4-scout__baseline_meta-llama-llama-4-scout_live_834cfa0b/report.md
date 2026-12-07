# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

Run `a223_task1_llama-4-scout__baseline`  mode=development  plan=834cfa0b6803568f
Output mode: prompt_only_json (paper-style) · method: baseline · parse mode: lenient
Requested model: `meta-llama/llama-4-scout`  prompt-template hash: `964166d36c06`
Completed 20/20

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task1 (n=20)
- accuracy 0.550; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.520; by universe: declared=0.520, gold_present=0.520, gold_or_pred_present=0.520
- binary positive-class (false) F1 diagnostic: 0.640
- ROUGE (stemmer_false; n_cond=11/20, no-gold-expl=0): R1 cond 0.298 gated 0.164; RL cond 0.178 gated 0.098
- ROUGE (stemmer_true; n_cond=11/20, no-gold-expl=0): R1 cond 0.326 gated 0.179; RL cond 0.193 gated 0.106
- baseline constant_true: accuracy 0.600, macro-F1 0.375
- baseline constant_false: accuracy 0.400, macro-F1 0.286
- explanation faithfulness (lower is better): unsupported amounts 0.200, unsupported periods 0.000 (n=20 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_archerda_aaer4582_b3_t1_adm_01 | task1 | False | False | True | True | stop | 9.46e-05 | 3.196 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_01 | task1 | False | False | True | True | stop | 7.28e-05 | 1.276 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_02 | task1 | True | False | True | False | stop | 5.56e-05 | 1.908 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_01 | task1 | False | False | True | True | stop | 6.47e-05 | 1.88 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_02 | task1 | False | False | True | True | stop | 7.2e-05 | 2.212 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_03 | task1 | True | True | True | True | stop | 7.41e-05 | 2.033 |
| ex_case_fluorcor_rel3498292_b3_t1_flr_02 | task1 | True | False | True | False | stop | 9e-05 | 4.216 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2017_materials_revenue | task1 | True | False | True | False | stop | 6.09e-05 | 1.522 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2018_transportation_gross_profit | task1 | True | False | True | False | stop | 8.96e-05 | 3.255 |
| ex_case_khc_aaer4248_t1 | task1 | True | False | True | False | stop | 5.88e-05 | 1.134 |
| ex_case_mat_aaer4355_t1 | task1 | True | False | True | False | stop | 7.96e-05 | 2.292 |
| ex_case_mat_aaer4355_t1_ctrl | task1 | True | False | True | False | stop | 6.69e-05 | 2.876 |
| ex_case_maxwellt_aaer3932_b3_t1_mxwl_01 | task1 | False | False | True | True | stop | 6.71e-05 | 2.245 |
| ex_case_pareteum_aaer4247_b3_t1_pare_01 | task1 | False | False | True | True | stop | 7.16e-05 | 3.669 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_03 | task1 | True | False | True | False | stop | 7.01e-05 | 1.424 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_04 | task1 | True | True | True | True | stop | 5.27e-05 | 1.51 |
| ex_case_powersol_aaer4169_b3_t1_psi_02 | task1 | True | False | True | False | stop | 8.14e-05 | 1.572 |
| ex_case_pyxusint_aaer3993_b3_t1_pyx_02 | task1 | True | True | True | True | stop | 6.29e-05 | 1.926 |
| ex_case_singular_aaer4557_b3_t1b_sing_2021_doubtful_accounts | task1 | False | False | True | True | stop | 9.65e-05 | 3.383 |
| ex_case_sncr_aaer4302_t1 | task1 | False | False | True | True | stop | 8.37e-05 | 2.131 |

## Usage
- original calls: {'n_calls': 20, 'n_from_cache': 0, 'prompt_tokens': 6829, 'completion_tokens': 2609, 'cost_usd_known_total': 0.0014656, 'n_cost_known': 20, 'n_cost_unknown': 0, 'mean_latency_s': 2.283}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0
