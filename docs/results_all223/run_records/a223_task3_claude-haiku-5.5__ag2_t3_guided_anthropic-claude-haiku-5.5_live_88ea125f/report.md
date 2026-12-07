# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

# PROPOSED METHOD RUN (ag2_t3_guided): same model-visible inputs as the baseline; compare only on identical examples

Run `a223_task3_claude-haiku-5.5__ag2_t3_guided`  mode=development  plan=88ea125fb21a76b4
Output mode: prompt_only_json (paper-style) · method: {'name': 'ag2_t3_guided', 'votes': 1, 'vote_temperature': 0.7, 'revise': True, 'rule_hint': True, 'template_hash': '76abb8d973ba926bc0f94c9e404314d2aedc2e1531fdf2dffa8a778a97e513d8', 'ag2_version': 'auditgraph-v2.0', 'ag2_hash': '48a8d6846c45a9e76be12f0715a619248ef9e6eeb5beaaa0e18e6909ee90d54e', 'rules_hash': 'd1c69db55219db9f7ac0ca9f8ff1670235193fa3956a7ecba218ff0c64e53c59', 't4_hash': 'a74b182929eb4ff77b814987bd83ca0d49d25b7972dc5db9e14433429e731a24', 'max_revision_rounds': 1, 'evidence_augmented': False, 'reuse_extraction_run': 'runs/a223_task3_claude-haiku-5.5__ag2_t3_anthropic-claude-haiku-5.5_live_ee9318e8', 't3g_hash': '56ad19cb2dcf88900685733f85f0f6dde73c9ea26dfef9b0295478a36c6641d3'} · parse mode: strict
Requested model: `anthropic/claude-haiku-5.5`  prompt-template hash: `964166d36c06`
Completed 129/129

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task3 (n=129)
- accuracy 0.775; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.773; by universe: declared=0.773, gold_present=0.773, gold_or_pred_present=0.773
- ROUGE (stemmer_false; n_cond=100/129, no-gold-expl=0): R1 cond 0.177 gated 0.138; RL cond 0.122 gated 0.095
- ROUGE (stemmer_true; n_cond=100/129, no-gold-expl=0): R1 cond 0.193 gated 0.149; RL cond 0.130 gated 0.101
- baseline majority_class: accuracy 0.271, macro-F1 0.085 (oracle on eval set)
- explanation faithfulness (lower is better): unsupported amounts 0.008, unsupported periods 0.000 (n=129 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_adtinc_aaer4009_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0003751 | 1.992 |
| ex_case_american_rel2021252_b3_t3_es_03 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0005085 | 2.805 |
| ex_case_amyris_aaer4264_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0004224 | 2.396 |
| ex_case_anchorba_aaer3475_t3 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0006184 | 3.0 |
| ex_case_apexglob_aaer4199_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0005658 | 2.892 |
| ex_case_archerda_aaer4582_b3_t3_nd_04 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0005215 | 2.919 |
| ex_case_axesstel_aaer3945_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.000611 | 2.751 |
| ex_case_bankrate_aaer3683_b3_t3_es_02 | task3 | EARNINGS_SMOOTHING | REVENUE_TIMING | True | False | stop | 0.0005546 | 2.639 |
| ex_case_barrettb_aaer3977_b3_t3_ed_03 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.0005342 | 3.282 |
| ex_case_borgwarn_aaer4164_t3 | task3 | ACCOUNTING_ESTIMATE | EXPENSE_DEFERRAL | True | False | stop | 0.000553 | 2.812 |
| ex_case_brixmorp_aaer4061_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0004179 | 2.569 |
| ex_case_canadian_aaer3613_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003883 | 2.311 |
| ex_case_cantalou_aaer4417_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0005845 | 2.892 |
| ex_case_capitalo_aaer3456_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0006647 | 2.568 |
| ex_case_celadong_rel201960_b3_t3_ed_07 | task3 | EXPENSE_DEFERRAL | REVENUE_TIMING | True | False | stop | 0.0005197 | 3.166 |
| ex_case_celsiush_aaer4559_b3_t3_ed_17 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0005738 | 2.88 |
| ex_case_chinaint_aaer3484_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0006426 | 2.995 |
| ex_case_chinamed_aaer3479_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0005885 | 2.807 |
| ex_case_chinanat_aaer3463_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.000639 | 2.911 |
| ex_case_chsinc_aaer4330_t3 | task3 | ACCOUNTING_ESTIMATE | EXPENSE_DEFERRAL | True | False | stop | 0.000467 | 2.616 |
| ex_case_cmp_aaer4340_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0004587 | 2.556 |
| ex_case_codiagno_aaer4428_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.000568 | 2.625 |
| ex_case_computer_aaer3662_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0006833 | 4.308 |
| ex_case_comscore_aaer4091_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0006082 | 3.737 |
| ex_case_conagraf_rel20206_b3_t3_es_10 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0005486 | 4.152 |
| ex_case_cpiaeros_aaer4510_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0004975 | 2.86 |
| ex_case_cronosgr_aaer4357_t3 | task3 | EXPENSE_DEFERRAL | REVENUE_TIMING | True | False | stop | 0.000636 | 3.083 |
| ex_case_desarrol_aaer3862_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0005599 | 2.154 |
| ex_case_diamondf_aaer3527_t3 | task3 | EXPENSE_DEFERRAL | EARNINGS_SMOOTHING | True | False | stop | 0.0005438 | 2.944 |
| ex_case_dieboldi_aaer3137_b3_t3_es_07 | task3 | EARNINGS_SMOOTHING | REVENUE_TIMING | True | False | stop | 0.0007535 | 3.534 |
| ex_case_dmkpharm_aaer4555_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0005271 | 2.848 |
| ex_case_elancoan_aaer4537_t3 | task3 | NARRATIVE_DISTORTION | REVENUE_TIMING | True | False | stop | 0.0006479 | 2.385 |
| ex_case_ener1_aaer3766_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0005116 | 2.742 |
| ex_case_evoquawa_aaer4390_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0005518 | 2.163 |
| ex_case_federaln_aaer2433_b3_t3_es_09 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0005563 | 2.764 |
| ex_case_fifththi_aaer3514_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0005433 | 2.574 |
| ex_case_firstban_aaer3660_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0005257 | 2.373 |
| ex_case_firstnat_aaer3622_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0007172 | 3.001 |
| ex_case_fluorcor_rel3498292_b3_t3_ed_11 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0005052 | 2.572 |
| ex_case_fultonfi_aaer4174_b3_t3_es_01 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0005492 | 2.701 |
| ex_case_fuqiinte_aaer3483_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.000598 | 2.302 |
| ex_case_futurefi_aaer4425_t3 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.0004111 | 2.728 |
| ex_case_generalc_aaer3840_b3_t3_ed_16 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0006986 | 3.488 |
| ex_case_generale_aaer4194_b3_t3_nd_02 | task3 | NARRATIVE_DISTORTION | ACCOUNTING_ESTIMATE | True | False | stop | 0.0005194 | 2.954 |
| ex_case_gentexco_aaer4373_t3 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0005848 | 3.488 |
| ex_case_granitec_rel2022150_b3_t3_ed_13 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.0005769 | 3.725 |
| ex_case_greatlak_aaer3593_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0004695 | 1.966 |
| ex_case_gttcommu_aaer4459_t3 | task3 | EXPENSE_DEFERRAL | NARRATIVE_DISTORTION | True | False | stop | 0.0006276 | 3.021 |
| ex_case_hamptonr_aaer3600_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0004727 | 2.332 |
| ex_case_healthca_aaer4244_b3_t3_ed_01 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0005546 | 2.607 |
| ex_case_hertzglo_aaer4012_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0006668 | 2.896 |
| ex_case_hffoodsg_aaer4506_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0005769 | 2.56 |
| ex_case_hillinte_aaer4185_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0006001 | 2.935 |
| ex_case_homeloan_aaer3713_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.000705 | 2.885 |
| ex_case_homestre_aaer3852_t3 | task3 | ACCOUNTING_ESTIMATE | EARNINGS_SMOOTHING | True | False | stop | 0.0005077 | 2.209 |
| ex_case_hpinc_aaer4183_b3_t3_nd_03 | task3 | NARRATIVE_DISTORTION | REVENUE_TIMING | True | False | stop | 0.0004772 | 2.438 |
| ex_case_huroncon_aaer3394_b3_t3_ed_15 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.000527 | 2.633 |
| ex_case_imagingd_aaer3486_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0005806 | 3.052 |
| ex_case_imperial_aaer3485_t3 | task3 | NARRATIVE_DISTORTION | REVENUE_TIMING | True | False | stop | 0.0005682 | 2.304 |
| ex_case_interfac_aaer4175_t3 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0004487 | 3.15 |
| ex_case_intlfcst_aaer3764_t3 | task3 | ACCOUNTING_ESTIMATE | REVENUE_TIMING | True | False | stop | 0.0004259 | 2.067 |
| ex_case_jdasoftw_aaer3585_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0006143 | 1.843 |
| ex_case_kcapfina_aaer3995_t3 | task3 | REVENUE_TIMING | NARRATIVE_DISTORTION | True | False | stop | 0.0006848 | 3.182 |
| ex_case_keyuanpe_aaer3447_t3 | task3 | NARRATIVE_DISTORTION | EXPENSE_DEFERRAL | True | False | stop | 0.0005793 | 2.653 |
| ex_case_khc_aaer4248_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0005196 | 3.109 |
| ex_case_koppersh_aaer4360_b3_t3_nd_01 | task3 | NARRATIVE_DISTORTION | EARNINGS_SMOOTHING | True | False | stop | 0.0005697 | 3.172 |
| ex_case_l3techno_aaer3844_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0006165 | 1.954 |
| ex_case_logitech_aaer3765_b3_t3_ed_04 | task3 | EXPENSE_DEFERRAL | EARNINGS_SMOOTHING | True | False | stop | 0.0005303 | 2.83 |
| ex_case_lordstow_aaer4490_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0005514 | 2.611 |
| ex_case_malvernb_aaer4441_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0005473 | 2.93 |
| ex_case_manitexi_aaer4177_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.000698 | 2.781 |
| ex_case_mat_aaer4355_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0003557 | 2.128 |
| ex_case_maxwellt_aaer3932_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0008159 | 3.301 |
| ex_case_mdcpartn_aaer3849_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0004942 | 2.297 |
| ex_case_medifast_aaer3487_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0005204 | 2.551 |
| ex_case_mercanti_aaer3493_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0006082 | 2.378 |
| ex_case_monsanto_aaer3741_b3_t3_ed_05 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0007403 | 3.848 |
| ex_case_motagrou_aaer3991_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0004784 | 2.369 |
| ex_case_mylannv_aaer4096_b3_t3_ed_10 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0006458 | 2.806 |
| ex_case_national_aaer4514_b3_t3_ed_02 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0004348 | 2.289 |
| ex_case_newellbr_aaer4469_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0005909 | 3.282 |
| ex_case_ocwenfin_aaer3733_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0006795 | 2.309 |
| ex_case_orrstown_aaer3807_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0006862 | 2.513 |
| ex_case_osiristh_aaer3905_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0006213 | 2.65 |
| ex_case_overseas_aaer3855_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0006539 | 2.551 |
| ex_case_pareteum_aaer4247_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0006011 | 2.44 |
| ex_case_parknati_aaer3804_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0005819 | 2.582 |
| ex_case_pennwest_aaer4133_b3_t3_ed_08 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0006235 | 2.62 |
| ex_case_plugpowe_aaer4452_t3 | task3 | ACCOUNTING_ESTIMATE | EXPENSE_DEFERRAL | True | False | stop | 0.0005955 | 2.977 |
| ex_case_powersol_aaer4169_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0006376 | 2.455 |
| ex_case_ppgindus_aaer4094_t3 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0005701 | 2.911 |
| ex_case_primoris_aaer3978_t3 | task3 | ACCOUNTING_ESTIMATE | REVENUE_TIMING | True | False | stop | 0.0006423 | 2.313 |
| ex_case_pyxusint_aaer3993_t3 | task3 | EXPENSE_DEFERRAL | REVENUE_TIMING | True | False | stop | 0.0006958 | 3.079 |
| ex_case_quantumc_aaer4110_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0004937 | 2.679 |
| ex_case_revoluti_aaer4170_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0005224 | 2.505 |
| ex_case_rinointe_aaer3482_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0005722 | 2.616 |
| ex_case_roadrunn_aaer4375_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.000523 | 2.821 |
| ex_case_rol_aaer4294_t3 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0004491 | 2.368 |
| ex_case_rpminter_rel23639_b3_t3_ed_12 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0004686 | 2.078 |
| ex_case_sabasoft_aaer3583_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0005764 | 2.617 |
| ex_case_saexplor_aaer4402_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0006216 | 2.377 |
| ex_case_santande_aaer4002_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0005394 | 2.448 |
| ex_case_sequenti_aaer4277_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0006139 | 2.959 |
| ex_case_sncr_aaer4302_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0004818 | 2.725 |
| ex_case_steinmar_aaer3704_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0006978 | 2.854 |
| ex_case_stonemor_aaer4107_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0005159 | 3.269 |
| ex_case_subaye_aaer3458_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0005436 | 2.39 |
| ex_case_sunbeamc_aaer1393_b3_t3_es_12 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0004828 | 2.486 |
| ex_case_supermic_aaer4161_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0005646 | 2.98 |
| ex_case_surgalig_aaer4318_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0004957 | 2.033 |
| ex_case_swisherh_aaer3775_t3 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0005924 | 2.786 |
| ex_case_thebanco_aaer4081_b3_t3_ed_06 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.000533 | 2.828 |
| ex_case_thephoen_aaer3789_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0005307 | 2.938 |
| ex_case_thestjoe_aaer3716_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0004978 | 3.037 |
| ex_case_thorindu_aaer3280_b3_t3_ed_14 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0005376 | 3.21 |
| ex_case_trinityc_aaer3706_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0005898 | 2.908 |
| ex_case_truenort_aaer3478_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0005252 | 2.598 |
| ex_case_tupperwa_aaer4343_t3 | task3 | EXPENSE_DEFERRAL | REVENUE_TIMING | True | False | stop | 0.0006194 | 2.793 |
| ex_case_underarm_aaer4220_t3 | task3 | NARRATIVE_DISTORTION | REVENUE_TIMING | True | False | stop | 0.0006158 | 3.082 |
| ex_case_unitedpa_aaer4542_t3 | task3 | ACCOUNTING_ESTIMATE | EXPENSE_DEFERRAL | True | False | stop | 0.0007066 | 3.037 |
| ex_case_universa_aaer3494_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0006479 | 2.692 |
| ex_case_viewinc_rel3311208_b3_t3_ed_09 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0005538 | 2.723 |
| ex_case_vitesses_aaer3495_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0005368 | 2.206 |
| ex_case_vmware_aaer4333_t3 | task3 | NARRATIVE_DISTORTION | REVENUE_TIMING | True | False | stop | 0.0005664 | 2.506 |
| ex_case_voltinfo_aaer3439_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0005756 | 2.299 |
| ex_case_weatherf_aaer3806_t3 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0006205 | 2.413 |
| ex_case_wilmingt_aaer3582_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0005092 | 2.606 |
| ex_case_worldcom_aaer1585_b3_t3_ed_18 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0005057 | 2.114 |
| ex_case_wrgracec_aaer1140_b3_t3_es_08 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0004625 | 2.943 |

## Usage
- original calls: {'n_calls': 129, 'n_from_cache': 0, 'prompt_tokens': 447728, 'completion_tokens': 56283, 'cost_usd_known_total': 0.0729143, 'n_cost_known': 129, 'n_cost_unknown': 0, 'mean_latency_s': 2.7337751937984494}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0

## Method diagnostics
- examples: 129; calls: 129 (mean 1.00 per example)
- verification triggered a revision on 0 example(s); revision accepted 0; label flipped by an accepted revision 0
- vote ties: 0; analysis steps not parseable as JSON (raw text passed on): 0
- TNS-AuditGraph examples: 129 (degenerate single-passage hierarchy: 0)
- hypothesis-laundering attempts: before revision=0, after revision=0
