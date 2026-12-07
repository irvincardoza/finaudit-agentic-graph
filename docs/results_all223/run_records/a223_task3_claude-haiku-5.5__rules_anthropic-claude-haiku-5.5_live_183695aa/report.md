# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

# PROPOSED METHOD RUN (rules): same model-visible inputs as the baseline; compare only on identical examples

Run `a223_task3_claude-haiku-5.5__rules`  mode=development  plan=183695aadac34e14
Output mode: prompt_only_json (paper-style) · method: {'name': 'rules', 'votes': 1, 'vote_temperature': 0.7, 'revise': True, 'rule_hint': True, 'template_hash': '76abb8d973ba926bc0f94c9e404314d2aedc2e1531fdf2dffa8a778a97e513d8', 'rules_hash': 'd1c69db55219db9f7ac0ca9f8ff1670235193fa3956a7ecba218ff0c64e53c59'} · parse mode: strict
Requested model: `anthropic/claude-haiku-5.5`  prompt-template hash: `964166d36c06`
Completed 129/129

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task3 (n=129)
- accuracy 0.767; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.775; by universe: declared=0.775, gold_present=0.775, gold_or_pred_present=0.775
- ROUGE (stemmer_false; n_cond=99/129, no-gold-expl=0): R1 cond 0.212 gated 0.162; RL cond 0.153 gated 0.117
- ROUGE (stemmer_true; n_cond=99/129, no-gold-expl=0): R1 cond 0.227 gated 0.174; RL cond 0.160 gated 0.123
- baseline majority_class: accuracy 0.271, macro-F1 0.085 (oracle on eval set)
- explanation faithfulness (lower is better): unsupported amounts 0.016, unsupported periods 0.000 (n=129 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_adtinc_aaer4009_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0002761 | 2.211 |
| ex_case_american_rel2021252_b3_t3_es_03 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0002973 | 2.233 |
| ex_case_amyris_aaer4264_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003133 | 2.23 |
| ex_case_anchorba_aaer3475_t3 | task3 | EARNINGS_SMOOTHING | ACCOUNTING_ESTIMATE | True | False | stop | 0.0004024 | 2.173 |
| ex_case_apexglob_aaer4199_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003786 | 2.602 |
| ex_case_archerda_aaer4582_b3_t3_nd_04 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0003371 | 2.155 |
| ex_case_axesstel_aaer3945_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003737 | 2.613 |
| ex_case_bankrate_aaer3683_b3_t3_es_02 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0003888 | 2.499 |
| ex_case_barrettb_aaer3977_b3_t3_ed_03 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.0003273 | 1.98 |
| ex_case_borgwarn_aaer4164_t3 | task3 | ACCOUNTING_ESTIMATE | EXPENSE_DEFERRAL | True | False | stop | 0.0003427 | 2.24 |
| ex_case_brixmorp_aaer4061_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0002997 | 2.02 |
| ex_case_canadian_aaer3613_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0002833 | 2.453 |
| ex_case_cantalou_aaer4417_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.000326 | 2.341 |
| ex_case_capitalo_aaer3456_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0003862 | 2.135 |
| ex_case_celadong_rel201960_b3_t3_ed_07 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003287 | 2.813 |
| ex_case_celsiush_aaer4559_b3_t3_ed_17 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003608 | 2.263 |
| ex_case_chinaint_aaer3484_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0003925 | 2.45 |
| ex_case_chinamed_aaer3479_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.00035 | 2.093 |
| ex_case_chinanat_aaer3463_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0004019 | 2.25 |
| ex_case_chsinc_aaer4330_t3 | task3 | ACCOUNTING_ESTIMATE | REVENUE_TIMING | True | False | stop | 0.0003252 | 2.48 |
| ex_case_cmp_aaer4340_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0003056 | 2.397 |
| ex_case_codiagno_aaer4428_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0003377 | 1.744 |
| ex_case_computer_aaer3662_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.000401 | 2.14 |
| ex_case_comscore_aaer4091_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003786 | 2.196 |
| ex_case_conagraf_rel20206_b3_t3_es_10 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.000299 | 2.465 |
| ex_case_cpiaeros_aaer4510_t3 | task3 | REVENUE_TIMING | NARRATIVE_DISTORTION | True | False | stop | 0.0003314 | 2.918 |
| ex_case_cronosgr_aaer4357_t3 | task3 | EXPENSE_DEFERRAL | REVENUE_TIMING | True | False | stop | 0.0003918 | 2.203 |
| ex_case_desarrol_aaer3862_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003494 | 2.4 |
| ex_case_diamondf_aaer3527_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003507 | 2.313 |
| ex_case_dieboldi_aaer3137_b3_t3_es_07 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0004216 | 2.812 |
| ex_case_dmkpharm_aaer4555_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0002924 | 2.175 |
| ex_case_elancoan_aaer4537_t3 | task3 | NARRATIVE_DISTORTION | REVENUE_TIMING | True | False | stop | 0.0004085 | 2.152 |
| ex_case_ener1_aaer3766_t3 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.0003665 | 2.931 |
| ex_case_evoquawa_aaer4390_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003278 | 1.691 |
| ex_case_federaln_aaer2433_b3_t3_es_09 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.000339 | 1.784 |
| ex_case_fifththi_aaer3514_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003117 | 1.794 |
| ex_case_firstban_aaer3660_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0003201 | 2.932 |
| ex_case_firstnat_aaer3622_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.000412 | 2.473 |
| ex_case_fluorcor_rel3498292_b3_t3_ed_11 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003377 | 2.467 |
| ex_case_fultonfi_aaer4174_b3_t3_es_01 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.000318 | 2.025 |
| ex_case_fuqiinte_aaer3483_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0003429 | 1.776 |
| ex_case_futurefi_aaer4425_t3 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.0003133 | 2.612 |
| ex_case_generalc_aaer3840_b3_t3_ed_16 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003963 | 2.619 |
| ex_case_generale_aaer4194_b3_t3_nd_02 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0003497 | 2.657 |
| ex_case_gentexco_aaer4373_t3 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0003584 | 2.245 |
| ex_case_granitec_rel2022150_b3_t3_ed_13 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.000392 | 2.854 |
| ex_case_greatlak_aaer3593_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0002916 | 2.065 |
| ex_case_gttcommu_aaer4459_t3 | task3 | EXPENSE_DEFERRAL | NARRATIVE_DISTORTION | True | False | stop | 0.0003731 | 2.028 |
| ex_case_hamptonr_aaer3600_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0003613 | 2.665 |
| ex_case_healthca_aaer4244_b3_t3_ed_01 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003793 | 2.41 |
| ex_case_hertzglo_aaer4012_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0004574 | 2.936 |
| ex_case_hffoodsg_aaer4506_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003753 | 2.64 |
| ex_case_hillinte_aaer4185_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003823 | 2.009 |
| ex_case_homeloan_aaer3713_t3 | task3 | ACCOUNTING_ESTIMATE | NARRATIVE_DISTORTION | True | False | stop | 0.0004413 | 2.578 |
| ex_case_homestre_aaer3852_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0003301 | 2.14 |
| ex_case_hpinc_aaer4183_b3_t3_nd_03 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0003149 | 1.86 |
| ex_case_huroncon_aaer3394_b3_t3_ed_15 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003448 | 2.215 |
| ex_case_imagingd_aaer3486_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0003209 | 2.881 |
| ex_case_imperial_aaer3485_t3 | task3 | NARRATIVE_DISTORTION | REVENUE_TIMING | True | False | stop | 0.0003288 | 1.785 |
| ex_case_interfac_aaer4175_t3 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.000442 | 3.582 |
| ex_case_intlfcst_aaer3764_t3 | task3 | ACCOUNTING_ESTIMATE | REVENUE_TIMING | True | False | stop | 0.0002877 | 2.562 |
| ex_case_jdasoftw_aaer3585_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003911 | 3.264 |
| ex_case_kcapfina_aaer3995_t3 | task3 | REVENUE_TIMING | NARRATIVE_DISTORTION | True | False | stop | 0.0004692 | 3.033 |
| ex_case_keyuanpe_aaer3447_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0003555 | 2.305 |
| ex_case_khc_aaer4248_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003134 | 3.341 |
| ex_case_koppersh_aaer4360_b3_t3_nd_01 | task3 | NARRATIVE_DISTORTION | EXPENSE_DEFERRAL | True | False | stop | 0.0003204 | 2.417 |
| ex_case_l3techno_aaer3844_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0004413 | 2.855 |
| ex_case_logitech_aaer3765_b3_t3_ed_04 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003161 | 2.063 |
| ex_case_lordstow_aaer4490_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0003592 | 1.914 |
| ex_case_malvernb_aaer4441_t3 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.0003606 | 2.307 |
| ex_case_manitexi_aaer4177_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0004051 | 2.542 |
| ex_case_mat_aaer4355_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0003059 | 2.58 |
| ex_case_maxwellt_aaer3932_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0004452 | 2.069 |
| ex_case_mdcpartn_aaer3849_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0003424 | 2.955 |
| ex_case_medifast_aaer3487_t3 | task3 | ACCOUNTING_ESTIMATE | EXPENSE_DEFERRAL | True | False | stop | 0.0003795 | 2.583 |
| ex_case_mercanti_aaer3493_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003957 | 2.41 |
| ex_case_monsanto_aaer3741_b3_t3_ed_05 | task3 | REVENUE_TIMING | EXPENSE_DEFERRAL | True | False | stop | 0.0004176 | 3.032 |
| ex_case_motagrou_aaer3991_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003141 | 1.893 |
| ex_case_mylannv_aaer4096_b3_t3_ed_10 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0004136 | 2.626 |
| ex_case_national_aaer4514_b3_t3_ed_02 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.000297 | 2.568 |
| ex_case_newellbr_aaer4469_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0003371 | 2.41 |
| ex_case_ocwenfin_aaer3733_t3 | task3 | ACCOUNTING_ESTIMATE | NARRATIVE_DISTORTION | True | False | stop | 0.0004485 | 2.212 |
| ex_case_orrstown_aaer3807_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.000425 | 2.41 |
| ex_case_osiristh_aaer3905_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003453 | 1.673 |
| ex_case_overseas_aaer3855_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0004013 | 2.499 |
| ex_case_pareteum_aaer4247_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003671 | 2.199 |
| ex_case_parknati_aaer3804_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.000384 | 2.306 |
| ex_case_pennwest_aaer4133_b3_t3_ed_08 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003375 | 1.91 |
| ex_case_plugpowe_aaer4452_t3 | task3 | ACCOUNTING_ESTIMATE | EXPENSE_DEFERRAL | True | False | stop | 0.000351 | 3.405 |
| ex_case_powersol_aaer4169_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003956 | 2.022 |
| ex_case_ppgindus_aaer4094_t3 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0003757 | 3.162 |
| ex_case_primoris_aaer3978_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0004385 | 2.825 |
| ex_case_pyxusint_aaer3993_t3 | task3 | EXPENSE_DEFERRAL | REVENUE_TIMING | True | False | stop | 0.0003922 | 2.169 |
| ex_case_quantumc_aaer4110_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003001 | 1.907 |
| ex_case_revoluti_aaer4170_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003035 | 1.931 |
| ex_case_rinointe_aaer3482_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003552 | 2.067 |
| ex_case_roadrunn_aaer4375_t3 | task3 | EXPENSE_DEFERRAL | EARNINGS_SMOOTHING | True | False | stop | 0.0002962 | 1.755 |
| ex_case_rol_aaer4294_t3 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0003176 | 2.427 |
| ex_case_rpminter_rel23639_b3_t3_ed_12 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003382 | 2.373 |
| ex_case_sabasoft_aaer3583_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003546 | 2.189 |
| ex_case_saexplor_aaer4402_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003444 | 1.704 |
| ex_case_santande_aaer4002_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0003299 | 3.209 |
| ex_case_sequenti_aaer4277_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003596 | 2.042 |
| ex_case_sncr_aaer4302_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003303 | 2.489 |
| ex_case_steinmar_aaer3704_t3 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.0004395 | 2.448 |
| ex_case_stonemor_aaer4107_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0003428 | 2.381 |
| ex_case_subaye_aaer3458_t3 | task3 | REVENUE_TIMING | NARRATIVE_DISTORTION | True | False | stop | 0.0003439 | 2.376 |
| ex_case_sunbeamc_aaer1393_b3_t3_es_12 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0003305 | 3.338 |
| ex_case_supermic_aaer4161_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003669 | 2.349 |
| ex_case_surgalig_aaer4318_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003092 | 2.263 |
| ex_case_swisherh_aaer3775_t3 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0003387 | 1.904 |
| ex_case_thebanco_aaer4081_b3_t3_ed_06 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.0003624 | 2.002 |
| ex_case_thephoen_aaer3789_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0003588 | 2.461 |
| ex_case_thestjoe_aaer3716_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.000306 | 2.239 |
| ex_case_thorindu_aaer3280_b3_t3_ed_14 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003387 | 3.397 |
| ex_case_trinityc_aaer3706_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0003643 | 2.251 |
| ex_case_truenort_aaer3478_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003315 | 2.362 |
| ex_case_tupperwa_aaer4343_t3 | task3 | EXPENSE_DEFERRAL | REVENUE_TIMING | True | False | stop | 0.0003581 | 1.816 |
| ex_case_underarm_aaer4220_t3 | task3 | NARRATIVE_DISTORTION | REVENUE_TIMING | True | False | stop | 0.0003829 | 2.55 |
| ex_case_unitedpa_aaer4542_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.00045 | 2.284 |
| ex_case_universa_aaer3494_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0004024 | 2.569 |
| ex_case_viewinc_rel3311208_b3_t3_ed_09 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003255 | 2.137 |
| ex_case_vitesses_aaer3495_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003338 | 2.117 |
| ex_case_vmware_aaer4333_t3 | task3 | NARRATIVE_DISTORTION | REVENUE_TIMING | True | False | stop | 0.0003628 | 2.44 |
| ex_case_voltinfo_aaer3439_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003271 | 1.904 |
| ex_case_weatherf_aaer3806_t3 | task3 | EARNINGS_SMOOTHING | ACCOUNTING_ESTIMATE | True | False | stop | 0.0003945 | 2.329 |
| ex_case_wilmingt_aaer3582_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0003164 | 2.21 |
| ex_case_worldcom_aaer1585_b3_t3_ed_18 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003632 | 2.448 |
| ex_case_wrgracec_aaer1140_b3_t3_es_08 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0003124 | 3.174 |

## Usage
- original calls: {'n_calls': 129, 'n_from_cache': 0, 'prompt_tokens': 245186, 'completion_tokens': 42981, 'cost_usd_known_total': 0.0460091, 'n_cost_known': 129, 'n_cost_unknown': 0, 'mean_latency_s': 2.3811317829457366}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0

## Method diagnostics
- examples: 129; calls: 129 (mean 1.00 per example)
- verification triggered a revision on 0 example(s); revision accepted 0; label flipped by an accepted revision 0
- vote ties: 0; analysis steps not parseable as JSON (raw text passed on): 0
