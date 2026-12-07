# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

Run `a223_task1_claude-haiku-5.5__baseline`  mode=development  plan=95abc9bec22b074d
Output mode: prompt_only_json (paper-style) · method: baseline · parse mode: lenient
Requested model: `anthropic/claude-haiku-5.5`  prompt-template hash: `964166d36c06`
Completed 20/20

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task1 (n=20)
- accuracy 0.400; invalid 1 (0.050); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.296; by universe: declared=0.296, gold_present=0.296, gold_or_pred_present=0.296
- binary positive-class (false) F1 diagnostic: 0.593
- ROUGE (stemmer_false; n_cond=8/20, no-gold-expl=0): R1 cond 0.350 gated 0.140; RL cond 0.192 gated 0.077
- ROUGE (stemmer_true; n_cond=8/20, no-gold-expl=0): R1 cond 0.379 gated 0.151; RL cond 0.201 gated 0.080
- baseline constant_true: accuracy 0.600, macro-F1 0.375
- baseline constant_false: accuracy 0.400, macro-F1 0.286
- invalid reasons: {'not_json': 1}
- explanation faithfulness (lower is better): unsupported amounts 0.105, unsupported periods 0.000 (n=19 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_archerda_aaer4582_b3_t1_adm_01 | task1 | False | False | True | True | stop | 0.0002877 | 2.839 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_01 | task1 | False | False | True | True | stop | 0.0003143 | 2.81 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_02 | task1 | True | False | True | False | stop | 0.0001821 | 2.172 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_01 | task1 | False | False | True | True | stop | 0.0002048 | 2.052 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_02 | task1 | False | False | True | True | stop | 0.0001896 | 1.92 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_03 | task1 | True | False | True | False | stop | 0.0001972 | 2.1 |
| ex_case_fluorcor_rel3498292_b3_t1_flr_02 | task1 | True | False | True | False | stop | 0.0002296 | 2.228 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2017_materials_revenue | task1 | True | False | True | False | stop | 0.0002013 | 1.888 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2018_transportation_gross_profit | task1 | True | INVALID: not_json | False | False | stop | 0.0002702 | 2.643 |
| ex_case_khc_aaer4248_t1 | task1 | True | False | True | False | stop | 0.0002073 | 1.993 |
| ex_case_mat_aaer4355_t1 | task1 | True | False | True | False | stop | 0.0002518 | 2.605 |
| ex_case_mat_aaer4355_t1_ctrl | task1 | True | False | True | False | stop | 0.0002248 | 3.171 |
| ex_case_maxwellt_aaer3932_b3_t1_mxwl_01 | task1 | False | False | True | True | stop | 0.0001943 | 2.077 |
| ex_case_pareteum_aaer4247_b3_t1_pare_01 | task1 | False | False | True | True | stop | 0.0002424 | 2.383 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_03 | task1 | True | False | True | False | stop | 0.0002171 | 2.319 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_04 | task1 | True | False | True | False | stop | 0.0001926 | 2.236 |
| ex_case_powersol_aaer4169_b3_t1_psi_02 | task1 | True | False | True | False | stop | 0.0002819 | 2.702 |
| ex_case_pyxusint_aaer3993_b3_t1_pyx_02 | task1 | True | False | True | False | stop | 0.0002094 | 2.34 |
| ex_case_singular_aaer4557_b3_t1b_sing_2021_doubtful_accounts | task1 | False | False | True | True | stop | 0.0002466 | 2.446 |
| ex_case_sncr_aaer4302_t1 | task1 | False | False | True | True | stop | 0.0002395 | 2.284 |

## Usage
- original calls: {'n_calls': 20, 'n_from_cache': 0, 'prompt_tokens': 10575, 'completion_tokens': 7054, 'cost_usd_known_total': 0.0045845, 'n_cost_known': 20, 'n_cost_unknown': 0, 'mean_latency_s': 2.3604}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0
