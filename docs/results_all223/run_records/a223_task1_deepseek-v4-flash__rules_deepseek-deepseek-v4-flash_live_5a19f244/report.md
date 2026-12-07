# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

# PROPOSED METHOD RUN (rules): same model-visible inputs as the baseline; compare only on identical examples

Run `a223_task1_deepseek-v4-flash__rules`  mode=development  plan=5a19f244f3acb389
Output mode: prompt_only_json (paper-style) · method: {'name': 'rules', 'votes': 1, 'vote_temperature': 0.7, 'revise': True, 'rule_hint': True, 'template_hash': '76abb8d973ba926bc0f94c9e404314d2aedc2e1531fdf2dffa8a778a97e513d8', 'rules_hash': 'd1c69db55219db9f7ac0ca9f8ff1670235193fa3956a7ecba218ff0c64e53c59'} · parse mode: strict
Requested model: `deepseek/deepseek-v4-flash`  prompt-template hash: `964166d36c06`
Completed 20/20

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task1 (n=20)
- accuracy 0.850; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.850; by universe: declared=0.850, gold_present=0.850, gold_or_pred_present=0.850
- binary positive-class (false) F1 diagnostic: 0.842
- ROUGE (stemmer_false; n_cond=17/20, no-gold-expl=0): R1 cond 0.322 gated 0.274; RL cond 0.200 gated 0.170
- ROUGE (stemmer_true; n_cond=17/20, no-gold-expl=0): R1 cond 0.351 gated 0.298; RL cond 0.208 gated 0.177
- baseline constant_true: accuracy 0.600, macro-F1 0.375
- baseline constant_false: accuracy 0.400, macro-F1 0.286
- explanation faithfulness (lower is better): unsupported amounts 0.100, unsupported periods 0.000 (n=20 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_archerda_aaer4582_b3_t1_adm_01 | task1 | False | False | True | True | stop | 5.4828e-05 | 3.245 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_01 | task1 | False | False | True | True | stop | 6.6078e-05 | 3.117 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_02 | task1 | True | True | True | True | stop | 5.598e-05 | 1.496 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_01 | task1 | False | False | True | True | stop | 4.9068e-05 | 1.337 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_02 | task1 | False | False | True | True | stop | 6.012e-05 | 1.619 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_03 | task1 | True | True | True | True | stop | 3.9258e-05 | 1.984 |
| ex_case_fluorcor_rel3498292_b3_t1_flr_02 | task1 | True | True | True | True | stop | 4.7718e-05 | 2.013 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2017_materials_revenue | task1 | True | True | True | True | stop | 3.8088e-05 | 0.789 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2018_transportation_gross_profit | task1 | True | False | True | False | stop | 5.0598e-05 | 1.222 |
| ex_case_khc_aaer4248_t1 | task1 | True | False | True | False | stop | 6.534e-05 | 2.729 |
| ex_case_mat_aaer4355_t1 | task1 | True | False | True | False | stop | 5.4468e-05 | 2.605 |
| ex_case_mat_aaer4355_t1_ctrl | task1 | True | True | True | True | stop | 6.624e-05 | 1.868 |
| ex_case_maxwellt_aaer3932_b3_t1_mxwl_01 | task1 | False | False | True | True | stop | 4.4568e-05 | 1.861 |
| ex_case_pareteum_aaer4247_b3_t1_pare_01 | task1 | False | False | True | True | stop | 4.4478e-05 | 4.899 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_03 | task1 | True | True | True | True | stop | 4.5558e-05 | 1.572 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_04 | task1 | True | True | True | True | stop | 5.481e-05 | 1.678 |
| ex_case_powersol_aaer4169_b3_t1_psi_02 | task1 | True | True | True | True | stop | 4.9878e-05 | 1.459 |
| ex_case_pyxusint_aaer3993_b3_t1_pyx_02 | task1 | True | True | True | True | stop | 4.0248e-05 | 3.05 |
| ex_case_singular_aaer4557_b3_t1b_sing_2021_doubtful_accounts | task1 | False | False | True | True | stop | 5.5188e-05 | 3.105 |
| ex_case_sncr_aaer4302_t1 | task1 | False | False | True | True | stop | 5.6718e-05 | 4.317 |

## Usage
- original calls: {'n_calls': 20, 'n_from_cache': 0, 'prompt_tokens': 8967, 'completion_tokens': 2826, 'cost_usd_known_total': 0.00103923, 'n_cost_known': 20, 'n_cost_unknown': 0, 'mean_latency_s': 2.2982500000000003}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0

## Method diagnostics
- examples: 20; calls: 20 (mean 1.00 per example)
- verification triggered a revision on 0 example(s); revision accepted 0; label flipped by an accepted revision 0
- vote ties: 0; analysis steps not parseable as JSON (raw text passed on): 0
