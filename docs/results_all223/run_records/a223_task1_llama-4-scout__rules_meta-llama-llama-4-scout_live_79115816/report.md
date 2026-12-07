# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

# PROPOSED METHOD RUN (rules): same model-visible inputs as the baseline; compare only on identical examples

Run `a223_task1_llama-4-scout__rules`  mode=development  plan=7911581659417c0d
Output mode: prompt_only_json (paper-style) · method: {'name': 'rules', 'votes': 1, 'vote_temperature': 0.7, 'revise': True, 'rule_hint': True, 'template_hash': '76abb8d973ba926bc0f94c9e404314d2aedc2e1531fdf2dffa8a778a97e513d8', 'rules_hash': 'd1c69db55219db9f7ac0ca9f8ff1670235193fa3956a7ecba218ff0c64e53c59'} · parse mode: strict
Requested model: `meta-llama/llama-4-scout`  prompt-template hash: `964166d36c06`
Completed 20/20

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task1 (n=20)
- accuracy 0.800; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.800; by universe: declared=0.800, gold_present=0.800, gold_or_pred_present=0.800
- binary positive-class (false) F1 diagnostic: 0.800
- ROUGE (stemmer_false; n_cond=16/20, no-gold-expl=0): R1 cond 0.271 gated 0.217; RL cond 0.166 gated 0.133
- ROUGE (stemmer_true; n_cond=16/20, no-gold-expl=0): R1 cond 0.295 gated 0.236; RL cond 0.178 gated 0.142
- baseline constant_true: accuracy 0.600, macro-F1 0.375
- baseline constant_false: accuracy 0.400, macro-F1 0.286
- explanation faithfulness (lower is better): unsupported amounts 0.000, unsupported periods 0.000 (n=20 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_archerda_aaer4582_b3_t1_adm_01 | task1 | False | False | True | True | stop | 0.0002135 | 11.775 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_01 | task1 | False | False | True | True | stop | 0.0002838 | 11.627 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_02 | task1 | True | True | True | True | stop | 7.52e-05 | 1.664 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_01 | task1 | False | False | True | True | stop | 0.0001758 | 8.333 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_02 | task1 | False | False | True | True | stop | 7.84e-05 | 2.095 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_03 | task1 | True | True | True | True | stop | 0.0002341 | 8.17 |
| ex_case_fluorcor_rel3498292_b3_t1_flr_02 | task1 | True | True | True | True | stop | 9.04e-05 | 4.224 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2017_materials_revenue | task1 | True | False | True | False | stop | 7.54e-05 | 9.34 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2018_transportation_gross_profit | task1 | True | False | True | False | stop | 0.0002541 | 18.357 |
| ex_case_khc_aaer4248_t1 | task1 | True | False | True | False | stop | 0.0001936 | 10.378 |
| ex_case_mat_aaer4355_t1 | task1 | True | True | True | True | stop | 0.0002534 | 10.663 |
| ex_case_mat_aaer4355_t1_ctrl | task1 | True | True | True | True | stop | 0.000256 | 10.285 |
| ex_case_maxwellt_aaer3932_b3_t1_mxwl_01 | task1 | False | False | True | True | stop | 0.0001899 | 7.725 |
| ex_case_pareteum_aaer4247_b3_t1_pare_01 | task1 | False | False | True | True | stop | 0.0002217 | 17.376 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_03 | task1 | True | False | True | False | stop | 0.000123 | 4.972 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_04 | task1 | True | True | True | True | stop | 0.0001647 | 8.329 |
| ex_case_powersol_aaer4169_b3_t1_psi_02 | task1 | True | True | True | True | stop | 0.0002264 | 9.797 |
| ex_case_pyxusint_aaer3993_b3_t1_pyx_02 | task1 | True | True | True | True | stop | 8.37e-05 | 2.447 |
| ex_case_singular_aaer4557_b3_t1b_sing_2021_doubtful_accounts | task1 | False | False | True | True | stop | 0.0002223 | 7.812 |
| ex_case_sncr_aaer4302_t1 | task1 | False | False | True | True | stop | 0.0001972 | 9.286 |

## Usage
- original calls: {'n_calls': 20, 'n_from_cache': 0, 'prompt_tokens': 8829, 'completion_tokens': 9099, 'cost_usd_known_total': 0.0036126, 'n_cost_known': 20, 'n_cost_unknown': 0, 'mean_latency_s': 8.73275}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0

## Method diagnostics
- examples: 20; calls: 20 (mean 1.00 per example)
- verification triggered a revision on 0 example(s); revision accepted 0; label flipped by an accepted revision 0
- vote ties: 0; analysis steps not parseable as JSON (raw text passed on): 0
