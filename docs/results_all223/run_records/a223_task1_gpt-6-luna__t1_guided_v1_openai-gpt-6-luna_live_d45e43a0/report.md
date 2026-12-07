# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

Run `a223_task1_gpt-6-luna__t1_guided_v1`  mode=development  plan=d45e43a0d7d4d8e1
Output mode: prompt_only_json (paper-style) · method: t1_guided_v1 · parse mode: lenient
Requested model: `openai/gpt-6-luna`  prompt-template hash: `964166d36c06`
Completed 20/20

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task1 (n=20)
- accuracy 0.900; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.899; by universe: declared=0.899, gold_present=0.899, gold_or_pred_present=0.899
- binary positive-class (false) F1 diagnostic: 0.889
- ROUGE (stemmer_false; n_cond=18/20, no-gold-expl=0): R1 cond 0.367 gated 0.330; RL cond 0.235 gated 0.212
- ROUGE (stemmer_true; n_cond=18/20, no-gold-expl=0): R1 cond 0.398 gated 0.358; RL cond 0.245 gated 0.220
- baseline constant_true: accuracy 0.600, macro-F1 0.375
- baseline constant_false: accuracy 0.400, macro-F1 0.286
- explanation faithfulness (lower is better): unsupported amounts 0.000, unsupported periods 0.000 (n=20 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_archerda_aaer4582_b3_t1_adm_01 | task1 | False | False | True | True | stop | 0.0001522 | 1.571 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_01 | task1 | False | False | True | True | stop | 0.0001846 | 1.601 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_02 | task1 | True | True | True | True | stop | 0.0001084 | 1.262 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_01 | task1 | False | False | True | True | stop | 0.0001257 | 1.217 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_02 | task1 | False | False | True | True | stop | 0.0001364 | 1.509 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_03 | task1 | True | True | True | True | stop | 0.0001208 | 1.045 |
| ex_case_fluorcor_rel3498292_b3_t1_flr_02 | task1 | True | True | True | True | stop | 0.000119 | 1.069 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2017_materials_revenue | task1 | True | True | True | True | stop | 0.0001181 | 1.734 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2018_transportation_gross_profit | task1 | True | False | True | False | stop | 0.000151 | 1.384 |
| ex_case_khc_aaer4248_t1 | task1 | True | True | True | True | stop | 0.0001279 | 1.629 |
| ex_case_mat_aaer4355_t1 | task1 | True | False | True | False | stop | 0.0001499 | 1.509 |
| ex_case_mat_aaer4355_t1_ctrl | task1 | True | True | True | True | stop | 0.0001176 | 1.194 |
| ex_case_maxwellt_aaer3932_b3_t1_mxwl_01 | task1 | False | False | True | True | stop | 0.000149 | 1.339 |
| ex_case_pareteum_aaer4247_b3_t1_pare_01 | task1 | False | False | True | True | stop | 0.0001426 | 1.422 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_03 | task1 | True | True | True | True | stop | 0.0001289 | 1.186 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_04 | task1 | True | True | True | True | stop | 9.63e-05 | 1.012 |
| ex_case_powersol_aaer4169_b3_t1_psi_02 | task1 | True | True | True | True | stop | 0.0001387 | 1.032 |
| ex_case_pyxusint_aaer3993_b3_t1_pyx_02 | task1 | True | True | True | True | stop | 0.0001224 | 1.181 |
| ex_case_singular_aaer4557_b3_t1b_sing_2021_doubtful_accounts | task1 | False | False | True | True | stop | 0.0001445 | 1.244 |
| ex_case_sncr_aaer4302_t1 | task1 | False | False | True | True | stop | 0.0001573 | 1.384 |

## Usage
- original calls: {'n_calls': 20, 'n_from_cache': 0, 'prompt_tokens': 12948, 'completion_tokens': 2793, 'cost_usd_known_total': 0.0026912999999999998, 'n_cost_known': 20, 'n_cost_unknown': 0, 'mean_latency_s': 1.3262}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0
