# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

# EVIDENCE-AUGMENTED CONDITION (E: ag2_guided): uses contemporaneous original-filing context beyond task-visible inputs; NEVER pool into primary comparison

Run `a223_task2_claude-haiku-5.5__ag2_guided`  mode=development  plan=9fbcd70100db42af
Output mode: prompt_only_json (paper-style) · method: {'name': 'ag2_guided', 'votes': 1, 'vote_temperature': 0.7, 'revise': True, 'rule_hint': True, 'template_hash': '76abb8d973ba926bc0f94c9e404314d2aedc2e1531fdf2dffa8a778a97e513d8', 'ag2_version': 'auditgraph-v2.0', 'ag2_hash': '48a8d6846c45a9e76be12f0715a619248ef9e6eeb5beaaa0e18e6909ee90d54e', 'rules_hash': 'd1c69db55219db9f7ac0ca9f8ff1670235193fa3956a7ecba218ff0c64e53c59', 't4_hash': 'a74b182929eb4ff77b814987bd83ca0d49d25b7972dc5db9e14433429e731a24', 'max_revision_rounds': 1, 'evidence_augmented': True, 'reuse_extraction_run': 'runs/a223_task2_claude-haiku-5.5__ag2_anthropic-claude-haiku-5.5_live_ea7f83ff', 't12g_hash': 'daac4e097fc9263472ccb7c2a96010cf751cbf5e45320e032cada186a683d093'} · parse mode: strict
Requested model: `anthropic/claude-haiku-5.5`  prompt-template hash: `964166d36c06`
Completed 30/30

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task2 (n=30)
- accuracy 0.400; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.354; by universe: declared=0.354, gold_present=0.354, gold_or_pred_present=0.354
- binary positive-class (true) F1 diagnostic: 0.526
- ROUGE (stemmer_false; n_cond=12/30, no-gold-expl=0): R1 cond 0.154 gated 0.061; RL cond 0.107 gated 0.043
- ROUGE (stemmer_true; n_cond=12/30, no-gold-expl=0): R1 cond 0.167 gated 0.067; RL cond 0.112 gated 0.045
- baseline constant_true: accuracy 0.867, macro-F1 0.464
- baseline constant_false: accuracy 0.133, macro-F1 0.118
- explanation faithfulness (lower is better): unsupported amounts 0.167, unsupported periods 0.000 (n=30 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_broogeen_aaer4480_b3_t2new_brooge_fy20_pos | task2 | True | False | True | False | stop | 0.0005116 | 2.754 |
| ex_case_celsiush_aaer4559_b3_t2new_celsius_stock_comp_pos | task2 | True | True | True | True | stop | 0.0005047 | 3.044 |
| ex_case_cmp_aaer4340_x_t2_cap_fy2017 | task2 | True | False | True | False | stop | 0.0007002 | 2.069 |
| ex_case_cpiaeros_aaer4510_b3_t2a_cpiaero_fy2018_pos | task2 | True | True | True | True | stop | 0.0004729 | 2.193 |
| ex_case_greatlak_aaer3593_b3_t2a_gldd_q32012_pos | task2 | True | True | True | True | stop | 0.0007652 | 2.582 |
| ex_case_homeloan_aaer3713_b3_t2a_hlss_fy2013_pos | task2 | True | False | True | False | stop | 0.0006027 | 3.145 |
| ex_case_kbrinc_aaer3946_b3_t2new_kbr_backlog_pos | task2 | True | True | True | True | stop | 0.0007467 | 2.815 |
| ex_case_kcapfina_aaer3995_b3_t2a_kcap_fy2013_pos | task2 | True | False | True | False | stop | 0.0003409 | 2.766 |
| ex_case_khc_aaer4248_t2 | task2 | True | False | True | False | stop | 0.0006421 | 2.926 |
| ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021 | task2 | False | False | True | True | stop | 0.0006843 | 2.168 |
| ex_case_khc_aaer4248_x_t2_ebitda_fy2017 | task2 | True | True | True | True | stop | 0.0007026 | 2.572 |
| ex_case_l3techno_aaer3844_b3_t2b_l3_2013_c12_pos | task2 | True | False | True | False | stop | 0.00066 | 2.779 |
| ex_case_latchinc_aaer4604_b3_t2new_latch_revenue_pos | task2 | True | True | True | True | stop | 0.0006984 | 2.521 |
| ex_case_marvellt_aaer4076_b3_t2new_marvell_pull_ins_pos | task2 | True | True | True | True | stop | 0.000608 | 2.596 |
| ex_case_maxwellt_aaer3932_b3_t2b_maxwell_2012_q3_receivables_pos | task2 | True | False | True | False | stop | 0.0007293 | 2.801 |
| ex_case_ocwenfin_aaer3733_b3_t2b_ocwen_2013_hlss_pos | task2 | True | False | True | False | stop | 0.0007344 | 2.234 |
| ex_case_overseas_aaer3855_b3_t2a_osg_fy2011_pos | task2 | True | True | True | True | stop | 0.0006627 | 2.426 |
| ex_case_pareteum_aaer4247_b3_t2b_pareteum_2018_revenue_pos | task2 | True | True | True | True | stop | 0.0007256 | 3.544 |
| ex_case_parknati_aaer3804_b3_t2b_park_2010_vision_reserve_pos | task2 | True | False | True | False | stop | 0.0006548 | 2.16 |
| ex_case_rol_aaer4294_t2 | task2 | True | False | True | False | stop | 0.0005193 | 3.131 |
| ex_case_rol_aaer4294_x_t2_ctrl_q1_2019 | task2 | False | False | True | True | stop | 0.0004825 | 2.315 |
| ex_case_rol_aaer4294_x_t2_q2_2017 | task2 | True | False | True | False | stop | 0.0005488 | 2.69 |
| ex_case_saexplor_aaer4402_b3_t2b_saexploration_2018_receivable_pos | task2 | True | False | True | False | stop | 0.0006471 | 2.877 |
| ex_case_sequenti_aaer4277_b3_t2b_sequential_2017_q3_goodwill_pos | task2 | True | False | True | False | stop | 0.0006416 | 2.481 |
| ex_case_sncr_aaer4302_t2 | task2 | True | False | True | False | stop | 0.0006519 | 2.987 |
| ex_case_sncr_aaer4302_t2_ctrl | task2 | False | True | True | False | stop | 0.0008172 | 2.542 |
| ex_case_sncr_aaer4302_x_t2_ctrl_rev_fy2021 | task2 | False | True | True | False | stop | 0.0006961 | 3.662 |
| ex_case_stonemor_aaer4107_b3_t2b_stonemor_2016_h1_cash_pos | task2 | True | False | True | False | stop | 0.0006564 | 2.156 |
| ex_case_unitedpa_aaer4542_b3_t2b_ups_2020_q3_freight_goodwill_pos | task2 | True | False | True | False | stop | 0.00061 | 2.663 |
| ex_case_weatherf_aaer3806_b3_t2b_weatherford_2011_tax_pos | task2 | True | True | True | True | stop | 0.0007442 | 2.545 |

## Usage
- original calls: {'n_calls': 30, 'n_from_cache': 0, 'prompt_tokens': 130047, 'completion_tokens': 12315, 'cost_usd_known_total': 0.0191622, 'n_cost_known': 30, 'n_cost_unknown': 0, 'mean_latency_s': 2.671466666666667}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0

## Method diagnostics
- examples: 30; calls: 30 (mean 1.00 per example)
- verification triggered a revision on 0 example(s); revision accepted 0; label flipped by an accepted revision 0
- vote ties: 0; analysis steps not parseable as JSON (raw text passed on): 0
- TNS-AuditGraph examples: 30 (degenerate single-passage hierarchy: 0)
- hypothesis-laundering attempts: before revision=0, after revision=0
