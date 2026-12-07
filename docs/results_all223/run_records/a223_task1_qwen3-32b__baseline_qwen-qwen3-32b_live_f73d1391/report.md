# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

Run `a223_task1_qwen3-32b__baseline`  mode=development  plan=f73d139151b7c6f8
Output mode: prompt_only_json (paper-style) · method: baseline · parse mode: lenient
Requested model: `qwen/qwen3-32b`  prompt-template hash: `964166d36c06`
Completed 20/20

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task1 (n=20)
- accuracy 0.400; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.286; by universe: declared=0.286, gold_present=0.286, gold_or_pred_present=0.286
- binary positive-class (false) F1 diagnostic: 0.571
- ROUGE (stemmer_false; n_cond=8/20, no-gold-expl=0): R1 cond 0.296 gated 0.119; RL cond 0.167 gated 0.067
- ROUGE (stemmer_true; n_cond=8/20, no-gold-expl=0): R1 cond 0.325 gated 0.130; RL cond 0.183 gated 0.073
- baseline constant_true: accuracy 0.600, macro-F1 0.375
- baseline constant_false: accuracy 0.400, macro-F1 0.286
- explanation faithfulness (lower is better): unsupported amounts 0.100, unsupported periods 0.000 (n=20 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_archerda_aaer4582_b3_t1_adm_01 | task1 | False | False | True | True | stop | 6.948e-05 | 3.974 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_01 | task1 | False | False | True | True | stop | 9.016e-05 | 3.037 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_02 | task1 | True | False | True | False | stop | 5.936e-05 | 2.715 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_01 | task1 | False | False | True | True | stop | 7.536e-05 | 3.564 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_02 | task1 | False | False | True | True | stop | 6.304e-05 | 2.354 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_03 | task1 | True | False | True | False | stop | 6.74e-05 | 2.424 |
| ex_case_fluorcor_rel3498292_b3_t1_flr_02 | task1 | True | False | True | False | stop | 6.668e-05 | 3.888 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2017_materials_revenue | task1 | True | False | True | False | stop | 6.568e-05 | 4.608 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2018_transportation_gross_profit | task1 | True | False | True | False | stop | 8.12e-05 | 5.175 |
| ex_case_khc_aaer4248_t1 | task1 | True | False | True | False | stop | 5.892e-05 | 4.534 |
| ex_case_mat_aaer4355_t1 | task1 | True | False | True | False | stop | 7.888e-05 | 4.107 |
| ex_case_mat_aaer4355_t1_ctrl | task1 | True | False | True | False | stop | 6.248e-05 | 4.231 |
| ex_case_maxwellt_aaer3932_b3_t1_mxwl_01 | task1 | False | False | True | True | stop | 6.108e-05 | 1.705 |
| ex_case_pareteum_aaer4247_b3_t1_pare_01 | task1 | False | False | True | True | stop | 7.088e-05 | 2.6 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_03 | task1 | True | False | True | False | stop | 7.928e-05 | 2.655 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_04 | task1 | True | False | True | False | stop | 5.788e-05 | 4.229 |
| ex_case_powersol_aaer4169_b3_t1_psi_02 | task1 | True | False | True | False | stop | 8.98e-05 | 5.732 |
| ex_case_pyxusint_aaer3993_b3_t1_pyx_02 | task1 | True | False | True | False | stop | 7.34e-05 | 7.156 |
| ex_case_singular_aaer4557_b3_t1b_sing_2021_doubtful_accounts | task1 | False | False | True | True | stop | 7.856e-05 | 3.722 |
| ex_case_sncr_aaer4302_t1 | task1 | False | False | True | True | stop | 6.804e-05 | 2.567 |

## Usage
- original calls: {'n_calls': 20, 'n_from_cache': 0, 'prompt_tokens': 7692, 'completion_tokens': 2865, 'cost_usd_known_total': 0.00141756, 'n_cost_known': 20, 'n_cost_unknown': 0, 'mean_latency_s': 3.74885}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0
