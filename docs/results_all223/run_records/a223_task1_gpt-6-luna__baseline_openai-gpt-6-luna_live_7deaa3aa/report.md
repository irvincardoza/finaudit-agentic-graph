# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

Run `a223_task1_gpt-6-luna__baseline`  mode=development  plan=7deaa3aa53e15256
Output mode: prompt_only_json (paper-style) · method: baseline · parse mode: lenient
Requested model: `openai/gpt-6-luna`  prompt-template hash: `964166d36c06`
Completed 20/20

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task1 (n=20)
- accuracy 0.450; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.373; by universe: declared=0.373, gold_present=0.373, gold_or_pred_present=0.373
- binary positive-class (false) F1 diagnostic: 0.593
- ROUGE (stemmer_false; n_cond=9/20, no-gold-expl=0): R1 cond 0.334 gated 0.151; RL cond 0.189 gated 0.085
- ROUGE (stemmer_true; n_cond=9/20, no-gold-expl=0): R1 cond 0.360 gated 0.162; RL cond 0.197 gated 0.089
- baseline constant_true: accuracy 0.600, macro-F1 0.375
- baseline constant_false: accuracy 0.400, macro-F1 0.286
- explanation faithfulness (lower is better): unsupported amounts 0.000, unsupported periods 0.000 (n=20 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_archerda_aaer4582_b3_t1_adm_01 | task1 | False | False | True | True | stop | 8.45e-05 | 1.158 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_01 | task1 | False | False | True | True | stop | 0.0001179 | 1.274 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_02 | task1 | True | False | True | False | stop | 6.77e-05 | 1.076 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_01 | task1 | False | False | True | True | stop | 8.95e-05 | 1.169 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_02 | task1 | False | False | True | True | stop | 7.47e-05 | 1.158 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_03 | task1 | True | False | True | False | stop | 7.36e-05 | 0.86 |
| ex_case_fluorcor_rel3498292_b3_t1_flr_02 | task1 | True | True | True | True | stop | 7.53e-05 | 0.896 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2017_materials_revenue | task1 | True | False | True | False | stop | 6.49e-05 | 0.832 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2018_transportation_gross_profit | task1 | True | False | True | False | stop | 8.83e-05 | 1.15 |
| ex_case_khc_aaer4248_t1 | task1 | True | False | True | False | stop | 8.02e-05 | 1.155 |
| ex_case_mat_aaer4355_t1 | task1 | True | False | True | False | stop | 9.72e-05 | 1.287 |
| ex_case_mat_aaer4355_t1_ctrl | task1 | True | False | True | False | stop | 6.34e-05 | 1.032 |
| ex_case_maxwellt_aaer3932_b3_t1_mxwl_01 | task1 | False | False | True | True | stop | 7.08e-05 | 0.941 |
| ex_case_pareteum_aaer4247_b3_t1_pare_01 | task1 | False | False | True | True | stop | 7.54e-05 | 0.988 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_03 | task1 | True | False | True | False | stop | 7.72e-05 | 0.82 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_04 | task1 | True | False | True | False | stop | 6.36e-05 | 0.821 |
| ex_case_powersol_aaer4169_b3_t1_psi_02 | task1 | True | False | True | False | stop | 8.95e-05 | 1.023 |
| ex_case_pyxusint_aaer3993_b3_t1_pyx_02 | task1 | True | False | True | False | stop | 6.77e-05 | 0.793 |
| ex_case_singular_aaer4557_b3_t1b_sing_2021_doubtful_accounts | task1 | False | False | True | True | stop | 0.0001008 | 1.274 |
| ex_case_sncr_aaer4302_t1 | task1 | False | False | True | True | stop | 9.66e-05 | 1.301 |

## Usage
- original calls: {'n_calls': 20, 'n_from_cache': 0, 'prompt_tokens': 6808, 'completion_tokens': 1876, 'cost_usd_known_total': 0.0016188, 'n_cost_known': 20, 'n_cost_unknown': 0, 'mean_latency_s': 1.0504}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0
