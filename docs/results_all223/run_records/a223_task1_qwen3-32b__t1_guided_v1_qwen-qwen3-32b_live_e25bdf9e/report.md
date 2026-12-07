# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

Run `a223_task1_qwen3-32b__t1_guided_v1`  mode=development  plan=e25bdf9e192c57c0
Output mode: prompt_only_json (paper-style) · method: t1_guided_v1 · parse mode: lenient
Requested model: `qwen/qwen3-32b`  prompt-template hash: `964166d36c06`
Completed 20/20

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task1 (n=20)
- accuracy 0.550; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.520; by universe: declared=0.520, gold_present=0.520, gold_or_pred_present=0.520
- binary positive-class (false) F1 diagnostic: 0.640
- ROUGE (stemmer_false; n_cond=11/20, no-gold-expl=0): R1 cond 0.339 gated 0.187; RL cond 0.212 gated 0.116
- ROUGE (stemmer_true; n_cond=11/20, no-gold-expl=0): R1 cond 0.367 gated 0.202; RL cond 0.224 gated 0.123
- baseline constant_true: accuracy 0.600, macro-F1 0.375
- baseline constant_false: accuracy 0.400, macro-F1 0.286
- explanation faithfulness (lower is better): unsupported amounts 0.050, unsupported periods 0.000 (n=20 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_archerda_aaer4582_b3_t1_adm_01 | task1 | False | False | True | True | stop | 0.00011484 | 3.386 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_01 | task1 | False | False | True | True | stop | 0.00012124 | 3.42 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_02 | task1 | True | False | True | False | stop | 9.044e-05 | 3.657 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_01 | task1 | False | False | True | True | stop | 0.00010028 | 2.763 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_02 | task1 | False | False | True | True | stop | 9.944e-05 | 3.261 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_03 | task1 | True | False | True | False | stop | 9.932e-05 | 8.193 |
| ex_case_fluorcor_rel3498292_b3_t1_flr_02 | task1 | True | True | True | True | stop | 0.0001014 | 3.302 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2017_materials_revenue | task1 | True | False | True | False | stop | 8.752e-05 | 2.482 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2018_transportation_gross_profit | task1 | True | False | True | False | stop | 0.00011312 | 6.624 |
| ex_case_khc_aaer4248_t1 | task1 | True | False | True | False | stop | 0.00010624 | 6.28 |
| ex_case_mat_aaer4355_t1 | task1 | True | False | True | False | stop | 0.00011108 | 4.407 |
| ex_case_mat_aaer4355_t1_ctrl | task1 | True | False | True | False | stop | 0.00010224 | 6.817 |
| ex_case_maxwellt_aaer3932_b3_t1_mxwl_01 | task1 | False | False | True | True | stop | 9.832e-05 | 4.282 |
| ex_case_pareteum_aaer4247_b3_t1_pare_01 | task1 | False | False | True | True | stop | 0.00011652 | 7.948 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_03 | task1 | True | False | True | False | stop | 0.00010028 | 4.156 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_04 | task1 | True | True | True | True | stop | 7.804e-05 | 3.442 |
| ex_case_powersol_aaer4169_b3_t1_psi_02 | task1 | True | False | True | False | stop | 0.00013236 | 5.881 |
| ex_case_pyxusint_aaer3993_b3_t1_pyx_02 | task1 | True | True | True | True | stop | 8.796e-05 | 3.177 |
| ex_case_singular_aaer4557_b3_t1b_sing_2021_doubtful_accounts | task1 | False | False | True | True | stop | 0.00011356 | 4.594 |
| ex_case_sncr_aaer4302_t1 | task1 | False | False | True | True | stop | 0.00012068 | 7.962 |

## Usage
- original calls: {'n_calls': 20, 'n_from_cache': 0, 'prompt_tokens': 13852, 'completion_tokens': 3524, 'cost_usd_known_total': 0.00209488, 'n_cost_known': 20, 'n_cost_unknown': 0, 'mean_latency_s': 4.8017}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0
