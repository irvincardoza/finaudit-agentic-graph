# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

Run `a223_task1_llama-4-scout__t1_guided_v1`  mode=development  plan=c9bb41f6d9bb29f8
Output mode: prompt_only_json (paper-style) · method: t1_guided_v1 · parse mode: lenient
Requested model: `meta-llama/llama-4-scout`  prompt-template hash: `964166d36c06`
Completed 20/20

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task1 (n=20)
- accuracy 0.700; invalid 3 (0.150); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.754; by universe: declared=0.754, gold_present=0.754, gold_or_pred_present=0.754
- binary positive-class (false) F1 diagnostic: 0.842
- ROUGE (stemmer_false; n_cond=14/20, no-gold-expl=0): R1 cond 0.280 gated 0.196; RL cond 0.174 gated 0.122
- ROUGE (stemmer_true; n_cond=14/20, no-gold-expl=0): R1 cond 0.309 gated 0.216; RL cond 0.184 gated 0.129
- baseline constant_true: accuracy 0.600, macro-F1 0.375
- baseline constant_false: accuracy 0.400, macro-F1 0.286
- invalid reasons: {'missing_key:attribution_correct,explanation': 3}
- explanation faithfulness (lower is better): unsupported amounts 0.000, unsupported periods 0.000 (n=17 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_archerda_aaer4582_b3_t1_adm_01 | task1 | False | False | True | True | stop | 0.0002296 | 13.44 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_01 | task1 | False | False | True | True | stop | 0.0002909 | 14.266 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_02 | task1 | True | True | True | True | stop | 0.0002134 | 7.644 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_01 | task1 | False | False | True | True | stop | 0.0002063 | 7.877 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_02 | task1 | False | False | True | True | stop | 0.0001887 | 7.01 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_03 | task1 | True | INVALID: missing_key:attribution_correct,explanation | False | False | stop | 0.0002142 | 7.862 |
| ex_case_fluorcor_rel3498292_b3_t1_flr_02 | task1 | True | True | True | True | stop | 0.0002268 | 7.558 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2017_materials_revenue | task1 | True | True | True | True | stop | 0.0001944 | 7.117 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2018_transportation_gross_profit | task1 | True | False | True | False | stop | 0.0002435 | 8.386 |
| ex_case_khc_aaer4248_t1 | task1 | True | False | True | False | stop | 0.0002244 | 8.608 |
| ex_case_mat_aaer4355_t1 | task1 | True | False | True | False | stop | 0.0002866 | 12.607 |
| ex_case_mat_aaer4355_t1_ctrl | task1 | True | True | True | True | stop | 0.0002244 | 10.854 |
| ex_case_maxwellt_aaer3932_b3_t1_mxwl_01 | task1 | False | False | True | True | stop | 0.0002096 | 6.474 |
| ex_case_pareteum_aaer4247_b3_t1_pare_01 | task1 | False | False | True | True | stop | 0.0002276 | 7.481 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_03 | task1 | True | True | True | True | stop | 0.0002084 | 7.977 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_04 | task1 | True | True | True | True | stop | 0.0002189 | 8.454 |
| ex_case_powersol_aaer4169_b3_t1_psi_02 | task1 | True | INVALID: missing_key:attribution_correct,explanation | False | False | stop | 0.000238 | 9.61 |
| ex_case_pyxusint_aaer3993_b3_t1_pyx_02 | task1 | True | INVALID: missing_key:attribution_correct,explanation | False | False | stop | 0.0002213 | 7.667 |
| ex_case_singular_aaer4557_b3_t1b_sing_2021_doubtful_accounts | task1 | False | False | True | True | stop | 0.0002 | 7.816 |
| ex_case_sncr_aaer4302_t1 | task1 | False | False | True | True | stop | 0.0002598 | 9.154 |

## Usage
- original calls: {'n_calls': 20, 'n_from_cache': 0, 'prompt_tokens': 13009, 'completion_tokens': 10753, 'cost_usd_known_total': 0.0045268, 'n_cost_known': 20, 'n_cost_unknown': 0, 'mean_latency_s': 8.8931}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0
