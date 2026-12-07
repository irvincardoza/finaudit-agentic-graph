# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

Run `a223_task1_claude-haiku-5.5__t1_guided_v1`  mode=development  plan=329c537dea1045ff
Output mode: prompt_only_json (paper-style) · method: t1_guided_v1 · parse mode: lenient
Requested model: `anthropic/claude-haiku-5.5`  prompt-template hash: `964166d36c06`
Completed 20/20

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task1 (n=20)
- accuracy 0.900; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.896; by universe: declared=0.896, gold_present=0.896, gold_or_pred_present=0.896
- binary positive-class (false) F1 diagnostic: 0.875
- ROUGE (stemmer_false; n_cond=18/20, no-gold-expl=0): R1 cond 0.314 gated 0.282; RL cond 0.201 gated 0.181
- ROUGE (stemmer_true; n_cond=18/20, no-gold-expl=0): R1 cond 0.334 gated 0.301; RL cond 0.205 gated 0.184
- baseline constant_true: accuracy 0.600, macro-F1 0.375
- baseline constant_false: accuracy 0.400, macro-F1 0.286
- explanation faithfulness (lower is better): unsupported amounts 0.150, unsupported periods 0.000 (n=20 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_archerda_aaer4582_b3_t1_adm_01 | task1 | False | False | True | True | stop | 0.0003414 | 2.921 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_01 | task1 | False | True | True | False | stop | 0.0003835 | 2.88 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_02 | task1 | True | True | True | True | stop | 0.0002353 | 2.198 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_01 | task1 | False | False | True | True | stop | 0.0002715 | 1.991 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_02 | task1 | False | False | True | True | stop | 0.0002538 | 2.257 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_03 | task1 | True | True | True | True | stop | 0.0002574 | 1.835 |
| ex_case_fluorcor_rel3498292_b3_t1_flr_02 | task1 | True | True | True | True | stop | 0.0002663 | 2.304 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2017_materials_revenue | task1 | True | True | True | True | stop | 0.000206 | 1.745 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2018_transportation_gross_profit | task1 | True | False | True | False | stop | 0.0002954 | 2.38 |
| ex_case_khc_aaer4248_t1 | task1 | True | True | True | True | stop | 0.0002925 | 2.462 |
| ex_case_mat_aaer4355_t1 | task1 | True | True | True | True | stop | 0.0002855 | 2.449 |
| ex_case_mat_aaer4355_t1_ctrl | task1 | True | True | True | True | stop | 0.0002895 | 2.147 |
| ex_case_maxwellt_aaer3932_b3_t1_mxwl_01 | task1 | False | False | True | True | stop | 0.0002785 | 2.196 |
| ex_case_pareteum_aaer4247_b3_t1_pare_01 | task1 | False | False | True | True | stop | 0.0003106 | 2.792 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_03 | task1 | True | True | True | True | stop | 0.0002633 | 2.096 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_04 | task1 | True | True | True | True | stop | 0.0002308 | 2.394 |
| ex_case_powersol_aaer4169_b3_t1_psi_02 | task1 | True | True | True | True | stop | 0.0002686 | 2.284 |
| ex_case_pyxusint_aaer3993_b3_t1_pyx_02 | task1 | True | True | True | True | stop | 0.0002406 | 2.843 |
| ex_case_singular_aaer4557_b3_t1b_sing_2021_doubtful_accounts | task1 | False | False | True | True | stop | 0.0003123 | 2.643 |
| ex_case_sncr_aaer4302_t1 | task1 | False | False | True | True | stop | 0.0003007 | 2.608 |

## Usage
- original calls: {'n_calls': 20, 'n_from_cache': 0, 'prompt_tokens': 19315, 'completion_tokens': 7304, 'cost_usd_known_total': 0.0055835, 'n_cost_known': 20, 'n_cost_unknown': 0, 'mean_latency_s': 2.37125}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0
