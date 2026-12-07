# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

# EVIDENCE-AUGMENTED CONDITION (E: ag2): uses contemporaneous original-filing context beyond task-visible inputs; NEVER pool into primary comparison

Run `a223_task1_qwen3-32b__ag2`  mode=development  plan=006e108471a3e540
Output mode: prompt_only_json (paper-style) · method: {'name': 'ag2', 'votes': 1, 'vote_temperature': 0.7, 'revise': True, 'rule_hint': True, 'template_hash': '76abb8d973ba926bc0f94c9e404314d2aedc2e1531fdf2dffa8a778a97e513d8', 'ag2_version': 'auditgraph-v2.0', 'ag2_hash': '48a8d6846c45a9e76be12f0715a619248ef9e6eeb5beaaa0e18e6909ee90d54e', 'rules_hash': 'd1c69db55219db9f7ac0ca9f8ff1670235193fa3956a7ecba218ff0c64e53c59', 't4_hash': 'a74b182929eb4ff77b814987bd83ca0d49d25b7972dc5db9e14433429e731a24', 'max_revision_rounds': 1, 'evidence_augmented': True, 'reuse_extraction_run': None} · parse mode: strict
Requested model: `qwen/qwen3-32b`  prompt-template hash: `964166d36c06`
Completed 20/20

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task1 (n=20)
- accuracy 0.650; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.642; by universe: declared=0.642, gold_present=0.642, gold_or_pred_present=0.642
- binary positive-class (false) F1 diagnostic: 0.696
- ROUGE (stemmer_false; n_cond=13/20, no-gold-expl=0): R1 cond 0.326 gated 0.212; RL cond 0.208 gated 0.135
- ROUGE (stemmer_true; n_cond=13/20, no-gold-expl=0): R1 cond 0.349 gated 0.227; RL cond 0.218 gated 0.142
- baseline constant_true: accuracy 0.600, macro-F1 0.375
- baseline constant_false: accuracy 0.400, macro-F1 0.286
- explanation faithfulness (lower is better): unsupported amounts 0.000, unsupported periods 0.000 (n=20 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_archerda_aaer4582_b3_t1_adm_01 | task1 | False | False | True | True | stop | 0.00074844 | 15.672 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_01 | task1 | False | False | True | True | stop | 0.0008736 | 16.81 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_02 | task1 | True | False | True | False | stop | 0.000701 | 10.015 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_01 | task1 | False | False | True | True | stop | 0.00077316 | 49.343 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_02 | task1 | False | False | True | True | stop | 0.0003878 | 10.605 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_03 | task1 | True | True | True | True | stop | 0.00042108 | 10.353 |
| ex_case_fluorcor_rel3498292_b3_t1_flr_02 | task1 | True | True | True | True | stop | 0.0007122000000000001 | 23.23 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2017_materials_revenue | task1 | True | False | True | False | stop | 0.00054224 | 10.601 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2018_transportation_gross_profit | task1 | True | False | True | False | stop | 0.00049928 | 17.408 |
| ex_case_khc_aaer4248_t1 | task1 | True | False | True | False | stop | 0.00062556 | 15.342 |
| ex_case_mat_aaer4355_t1 | task1 | True | True | True | True | stop | 0.00062268 | 13.374 |
| ex_case_mat_aaer4355_t1_ctrl | task1 | True | False | True | False | stop | 0.00064536 | 13.857 |
| ex_case_maxwellt_aaer3932_b3_t1_mxwl_01 | task1 | False | False | True | True | stop | 0.00115412 | 23.944 |
| ex_case_pareteum_aaer4247_b3_t1_pare_01 | task1 | False | False | True | True | stop | 0.0008344 | 23.578 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_03 | task1 | True | False | True | False | stop | 0.00069264 | 13.718 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_04 | task1 | True | True | True | True | stop | 0.00063616 | 23.505 |
| ex_case_powersol_aaer4169_b3_t1_psi_02 | task1 | True | False | True | False | stop | 0.0006374 | 17.824 |
| ex_case_pyxusint_aaer3993_b3_t1_pyx_02 | task1 | True | True | True | True | stop | 0.00075304 | 18.272 |
| ex_case_singular_aaer4557_b3_t1b_sing_2021_doubtful_accounts | task1 | False | False | True | True | stop | 0.00046548 | 10.461 |
| ex_case_sncr_aaer4302_t1 | task1 | False | False | True | True | stop | 0.0007186 | 27.96 |

## Usage
- original calls: {'n_calls': 20, 'n_from_cache': 0, 'prompt_tokens': 128202, 'completion_tokens': 11386, 'cost_usd_known_total': 0.01344424, 'n_cost_known': 20, 'n_cost_unknown': 0, 'mean_latency_s': 18.2936}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0

## Method diagnostics
- examples: 20; calls: 43 (mean 2.15 per example)
- verification triggered a revision on 3 example(s); revision accepted 3; label flipped by an accepted revision 0
- vote ties: 0; analysis steps not parseable as JSON (raw text passed on): 0
- TNS-AuditGraph examples: 20 (degenerate single-passage hierarchy: 0)
- hypothesis-laundering attempts: before revision=0, after revision=0
