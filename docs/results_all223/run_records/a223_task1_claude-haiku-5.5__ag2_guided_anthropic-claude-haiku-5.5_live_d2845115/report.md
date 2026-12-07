# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

# EVIDENCE-AUGMENTED CONDITION (E: ag2_guided): uses contemporaneous original-filing context beyond task-visible inputs; NEVER pool into primary comparison

Run `a223_task1_claude-haiku-5.5__ag2_guided`  mode=development  plan=d2845115273df9e1
Output mode: prompt_only_json (paper-style) · method: {'name': 'ag2_guided', 'votes': 1, 'vote_temperature': 0.7, 'revise': True, 'rule_hint': True, 'template_hash': '76abb8d973ba926bc0f94c9e404314d2aedc2e1531fdf2dffa8a778a97e513d8', 'ag2_version': 'auditgraph-v2.0', 'ag2_hash': '48a8d6846c45a9e76be12f0715a619248ef9e6eeb5beaaa0e18e6909ee90d54e', 'rules_hash': 'd1c69db55219db9f7ac0ca9f8ff1670235193fa3956a7ecba218ff0c64e53c59', 't4_hash': 'a74b182929eb4ff77b814987bd83ca0d49d25b7972dc5db9e14433429e731a24', 'max_revision_rounds': 1, 'evidence_augmented': True, 'reuse_extraction_run': 'runs/a223_task1_claude-haiku-5.5__ag2_anthropic-claude-haiku-5.5_live_71561fb1', 't12g_hash': 'daac4e097fc9263472ccb7c2a96010cf751cbf5e45320e032cada186a683d093'} · parse mode: strict
Requested model: `anthropic/claude-haiku-5.5`  prompt-template hash: `964166d36c06`
Completed 20/20

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task1 (n=20)
- accuracy 0.750; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.749; by universe: declared=0.749, gold_present=0.749, gold_or_pred_present=0.749
- binary positive-class (false) F1 diagnostic: 0.737
- ROUGE (stemmer_false; n_cond=15/20, no-gold-expl=0): R1 cond 0.289 gated 0.216; RL cond 0.178 gated 0.134
- ROUGE (stemmer_true; n_cond=15/20, no-gold-expl=0): R1 cond 0.305 gated 0.229; RL cond 0.184 gated 0.138
- baseline constant_true: accuracy 0.600, macro-F1 0.375
- baseline constant_false: accuracy 0.400, macro-F1 0.286
- explanation faithfulness (lower is better): unsupported amounts 0.150, unsupported periods 0.000 (n=20 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_archerda_aaer4582_b3_t1_adm_01 | task1 | False | True | True | False | stop | 0.0008814 | 3.537 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_01 | task1 | False | False | True | True | stop | 0.0009399 | 3.318 |
| ex_case_barrettb_aaer3977_b3_t1_bbsi_02 | task1 | True | True | True | True | stop | 0.0008179 | 2.389 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_01 | task1 | False | False | True | True | stop | 0.0005605 | 2.852 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_02 | task1 | False | False | True | True | stop | 0.0005524 | 3.106 |
| ex_case_cpiaeros_aaer4510_b3_t1_cpi_03 | task1 | True | False | True | False | stop | 0.0005508 | 3.053 |
| ex_case_fluorcor_rel3498292_b3_t1_flr_02 | task1 | True | True | True | True | stop | 0.00075 | 2.944 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2017_materials_revenue | task1 | True | False | True | False | stop | 0.0005993 | 2.644 |
| ex_case_granitec_aaer4325_b3_t1b_gva_2018_transportation_gross_profit | task1 | True | False | True | False | stop | 0.0006301 | 2.922 |
| ex_case_khc_aaer4248_t1 | task1 | True | True | True | True | stop | 0.0007632 | 2.942 |
| ex_case_mat_aaer4355_t1 | task1 | True | True | True | True | stop | 0.000703 | 2.601 |
| ex_case_mat_aaer4355_t1_ctrl | task1 | True | True | True | True | stop | 0.0007211 | 3.453 |
| ex_case_maxwellt_aaer3932_b3_t1_mxwl_01 | task1 | False | False | True | True | stop | 0.0008472 | 3.397 |
| ex_case_pareteum_aaer4247_b3_t1_pare_01 | task1 | False | False | True | True | stop | 0.0006813 | 3.488 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_03 | task1 | True | True | True | True | stop | 0.0008569 | 2.98 |
| ex_case_plugpowe_aaer4452_b3_t1_plug_04 | task1 | True | True | True | True | stop | 0.0006381 | 2.364 |
| ex_case_powersol_aaer4169_b3_t1_psi_02 | task1 | True | True | True | True | stop | 0.0007359 | 2.98 |
| ex_case_pyxusint_aaer3993_b3_t1_pyx_02 | task1 | True | False | True | False | stop | 0.0008351 | 3.178 |
| ex_case_singular_aaer4557_b3_t1b_sing_2021_doubtful_accounts | task1 | False | False | True | True | stop | 0.0006201 | 3.041 |
| ex_case_sncr_aaer4302_t1 | task1 | False | False | True | True | stop | 0.0007695 | 3.151 |

## Usage
- original calls: {'n_calls': 20, 'n_from_cache': 0, 'prompt_tokens': 93967, 'completion_tokens': 10114, 'cost_usd_known_total': 0.0144537, 'n_cost_known': 20, 'n_cost_unknown': 0, 'mean_latency_s': 3.017}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0

## Method diagnostics
- examples: 20; calls: 20 (mean 1.00 per example)
- verification triggered a revision on 0 example(s); revision accepted 0; label flipped by an accepted revision 0
- vote ties: 0; analysis steps not parseable as JSON (raw text passed on): 0
- TNS-AuditGraph examples: 20 (degenerate single-passage hierarchy: 0)
- hypothesis-laundering attempts: before revision=0, after revision=0
