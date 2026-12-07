# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

# PROPOSED METHOD RUN (ag2_t3): same model-visible inputs as the baseline; compare only on identical examples

Run `a223_task3_qwen3-32b__ag2_t3`  mode=development  plan=bb184d55bdca9106
Output mode: prompt_only_json (paper-style) · method: {'name': 'ag2_t3', 'votes': 1, 'vote_temperature': 0.7, 'revise': True, 'rule_hint': True, 'template_hash': '76abb8d973ba926bc0f94c9e404314d2aedc2e1531fdf2dffa8a778a97e513d8', 'ag2_version': 'auditgraph-v2.0', 'ag2_hash': '48a8d6846c45a9e76be12f0715a619248ef9e6eeb5beaaa0e18e6909ee90d54e', 'rules_hash': 'd1c69db55219db9f7ac0ca9f8ff1670235193fa3956a7ecba218ff0c64e53c59', 't4_hash': 'a74b182929eb4ff77b814987bd83ca0d49d25b7972dc5db9e14433429e731a24', 'max_revision_rounds': 1, 'evidence_augmented': False, 'reuse_extraction_run': None} · parse mode: strict
Requested model: `qwen/qwen3-32b`  prompt-template hash: `964166d36c06`
Completed 129/129

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task3 (n=129)
- accuracy 0.705; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.689; by universe: declared=0.689, gold_present=0.689, gold_or_pred_present=0.689
- ROUGE (stemmer_false; n_cond=91/129, no-gold-expl=0): R1 cond 0.217 gated 0.153; RL cond 0.160 gated 0.113
- ROUGE (stemmer_true; n_cond=91/129, no-gold-expl=0): R1 cond 0.233 gated 0.164; RL cond 0.168 gated 0.118
- baseline majority_class: accuracy 0.271, macro-F1 0.085 (oracle on eval set)
- explanation faithfulness (lower is better): unsupported amounts 0.000, unsupported periods 0.000 (n=129 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_adtinc_aaer4009_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.00019468000000000003 | 3.006 |
| ex_case_american_rel2021252_b3_t3_es_03 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0003006 | 12.531 |
| ex_case_amyris_aaer4264_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00026871999999999996 | 8.233 |
| ex_case_anchorba_aaer3475_t3 | task3 | EARNINGS_SMOOTHING | ACCOUNTING_ESTIMATE | True | False | stop | 0.00033779999999999997 | 5.159 |
| ex_case_apexglob_aaer4199_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.00033352 | 8.189 |
| ex_case_archerda_aaer4582_b3_t3_nd_04 | task3 | EARNINGS_SMOOTHING | REVENUE_TIMING | True | False | stop | 0.00031999999999999997 | 10.561 |
| ex_case_axesstel_aaer3945_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00034404 | 8.51 |
| ex_case_bankrate_aaer3683_b3_t3_es_02 | task3 | EARNINGS_SMOOTHING | REVENUE_TIMING | True | False | stop | 0.0003338 | 14.083 |
| ex_case_barrettb_aaer3977_b3_t3_ed_03 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.00023892 | 5.723 |
| ex_case_borgwarn_aaer4164_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.00032444 | 7.7 |
| ex_case_brixmorp_aaer4061_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.00022468 | 7.329 |
| ex_case_canadian_aaer3613_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00034856 | 10.402 |
| ex_case_cantalou_aaer4417_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00032344000000000003 | 8.213 |
| ex_case_capitalo_aaer3456_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.00072244 | 14.981 |
| ex_case_celadong_rel201960_b3_t3_ed_07 | task3 | EXPENSE_DEFERRAL | REVENUE_TIMING | True | False | stop | 0.00046084 | 13.973 |
| ex_case_celsiush_aaer4559_b3_t3_ed_17 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.00032691999999999997 | 13.267 |
| ex_case_chinaint_aaer3484_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.00068176 | 14.422 |
| ex_case_chinamed_aaer3479_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0006276000000000001 | 21.181 |
| ex_case_chinanat_aaer3463_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.00042619999999999995 | 19.768 |
| ex_case_chsinc_aaer4330_t3 | task3 | ACCOUNTING_ESTIMATE | NARRATIVE_DISTORTION | True | False | stop | 0.00023812 | 7.157 |
| ex_case_cmp_aaer4340_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0002546 | 18.136 |
| ex_case_codiagno_aaer4428_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.00058956 | 20.187 |
| ex_case_computer_aaer3662_t3 | task3 | ACCOUNTING_ESTIMATE | REVENUE_TIMING | True | False | stop | 0.00040052 | 9.082 |
| ex_case_comscore_aaer4091_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00067028 | 20.342 |
| ex_case_conagraf_rel20206_b3_t3_es_10 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.00050084 | 18.331 |
| ex_case_cpiaeros_aaer4510_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00025984 | 7.408 |
| ex_case_cronosgr_aaer4357_t3 | task3 | EXPENSE_DEFERRAL | REVENUE_TIMING | True | False | stop | 0.00040436 | 16.536 |
| ex_case_desarrol_aaer3862_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00063844 | 28.285 |
| ex_case_diamondf_aaer3527_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.00034728 | 7.491 |
| ex_case_dieboldi_aaer3137_b3_t3_es_07 | task3 | EARNINGS_SMOOTHING | REVENUE_TIMING | True | False | stop | 0.00042532 | 10.561 |
| ex_case_dmkpharm_aaer4555_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00021768 | 5.559 |
| ex_case_elancoan_aaer4537_t3 | task3 | NARRATIVE_DISTORTION | REVENUE_TIMING | True | False | stop | 0.00044864000000000004 | 18.184 |
| ex_case_ener1_aaer3766_t3 | task3 | EXPENSE_DEFERRAL | REVENUE_TIMING | True | False | stop | 0.00029668 | 7.06 |
| ex_case_evoquawa_aaer4390_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003248 | 8.778 |
| ex_case_federaln_aaer2433_b3_t3_es_09 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.00026188 | 6.247 |
| ex_case_fifththi_aaer3514_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.00033120000000000003 | 16.397 |
| ex_case_firstban_aaer3660_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.00033196 | 10.897 |
| ex_case_firstnat_aaer3622_t3 | task3 | ACCOUNTING_ESTIMATE | EXPENSE_DEFERRAL | True | False | stop | 0.00047096 | 12.55 |
| ex_case_fluorcor_rel3498292_b3_t3_ed_11 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0002842 | 10.824 |
| ex_case_fultonfi_aaer4174_b3_t3_es_01 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0003254 | 14.097 |
| ex_case_fuqiinte_aaer3483_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.00040868 | 14.355 |
| ex_case_futurefi_aaer4425_t3 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.00019967999999999999 | 4.412 |
| ex_case_generalc_aaer3840_b3_t3_ed_16 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.00070148 | 14.366 |
| ex_case_generale_aaer4194_b3_t3_nd_02 | task3 | NARRATIVE_DISTORTION | ACCOUNTING_ESTIMATE | True | False | stop | 0.00047972 | 13.639 |
| ex_case_gentexco_aaer4373_t3 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.00039364 | 11.696 |
| ex_case_granitec_rel2022150_b3_t3_ed_13 | task3 | EXPENSE_DEFERRAL | REVENUE_TIMING | True | False | stop | 0.00034484 | 8.959 |
| ex_case_greatlak_aaer3593_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0002824 | 9.597 |
| ex_case_gttcommu_aaer4459_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.00062724 | 22.473 |
| ex_case_hamptonr_aaer3600_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0003054 | 12.133 |
| ex_case_healthca_aaer4244_b3_t3_ed_01 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.00032839999999999996 | 7.848 |
| ex_case_hertzglo_aaer4012_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.00041547999999999997 | 12.221 |
| ex_case_hffoodsg_aaer4506_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.00037136 | 10.799 |
| ex_case_hillinte_aaer4185_t3 | task3 | EXPENSE_DEFERRAL | EARNINGS_SMOOTHING | True | False | stop | 0.00033468 | 8.466 |
| ex_case_homeloan_aaer3713_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.000676 | 17.089 |
| ex_case_homestre_aaer3852_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.00028552 | 6.849 |
| ex_case_hpinc_aaer4183_b3_t3_nd_03 | task3 | NARRATIVE_DISTORTION | REVENUE_TIMING | True | False | stop | 0.00029468 | 13.414 |
| ex_case_huroncon_aaer3394_b3_t3_ed_15 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0002828 | 7.167 |
| ex_case_imagingd_aaer3486_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.00053104 | 17.002 |
| ex_case_imperial_aaer3485_t3 | task3 | NARRATIVE_DISTORTION | REVENUE_TIMING | True | False | stop | 0.00059348 | 20.998 |
| ex_case_interfac_aaer4175_t3 | task3 | EARNINGS_SMOOTHING | NARRATIVE_DISTORTION | True | False | stop | 0.0003978 | 14.901 |
| ex_case_intlfcst_aaer3764_t3 | task3 | ACCOUNTING_ESTIMATE | REVENUE_TIMING | True | False | stop | 0.00022356 | 10.137 |
| ex_case_jdasoftw_aaer3585_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00043952 | 8.181 |
| ex_case_kcapfina_aaer3995_t3 | task3 | REVENUE_TIMING | NARRATIVE_DISTORTION | True | False | stop | 0.00041568 | 14.177 |
| ex_case_keyuanpe_aaer3447_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.00033608 | 9.077 |
| ex_case_khc_aaer4248_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.00023435999999999997 | 11.589 |
| ex_case_koppersh_aaer4360_b3_t3_nd_01 | task3 | NARRATIVE_DISTORTION | EXPENSE_DEFERRAL | True | False | stop | 0.00028996 | 6.729 |
| ex_case_l3techno_aaer3844_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00042148 | 8.015 |
| ex_case_logitech_aaer3765_b3_t3_ed_04 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.00030008 | 8.666 |
| ex_case_lordstow_aaer4490_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.00058124 | 20.6 |
| ex_case_malvernb_aaer4441_t3 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.00055776 | 19.922 |
| ex_case_manitexi_aaer4177_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00068596 | 17.61 |
| ex_case_mat_aaer4355_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.00036376 | 12.65 |
| ex_case_maxwellt_aaer3932_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0005306 | 12.48 |
| ex_case_mdcpartn_aaer3849_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.00044628 | 15.956 |
| ex_case_medifast_aaer3487_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.00050364 | 11.679 |
| ex_case_mercanti_aaer3493_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0007162399999999999 | 18.672 |
| ex_case_monsanto_aaer3741_b3_t3_ed_05 | task3 | REVENUE_TIMING | EARNINGS_SMOOTHING | True | False | stop | 0.00071728 | 13.9 |
| ex_case_motagrou_aaer3991_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00024152 | 5.147 |
| ex_case_mylannv_aaer4096_b3_t3_ed_10 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.00067888 | 17.13 |
| ex_case_national_aaer4514_b3_t3_ed_02 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.000456 | 17.623 |
| ex_case_newellbr_aaer4469_t3 | task3 | NARRATIVE_DISTORTION | REVENUE_TIMING | True | False | stop | 0.00032132 | 7.913 |
| ex_case_ocwenfin_aaer3733_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.00045184 | 9.232 |
| ex_case_orrstown_aaer3807_t3 | task3 | ACCOUNTING_ESTIMATE | NARRATIVE_DISTORTION | True | False | stop | 0.00072564 | 10.477 |
| ex_case_osiristh_aaer3905_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00036808 | 4.317 |
| ex_case_overseas_aaer3855_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0004192 | 10.745 |
| ex_case_pareteum_aaer4247_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00068496 | 22.463 |
| ex_case_parknati_aaer3804_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.00065764 | 28.76 |
| ex_case_pennwest_aaer4133_b3_t3_ed_08 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003732 | 12.764 |
| ex_case_plugpowe_aaer4452_t3 | task3 | ACCOUNTING_ESTIMATE | EXPENSE_DEFERRAL | True | False | stop | 0.00033356 | 14.875 |
| ex_case_powersol_aaer4169_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00068352 | 26.314 |
| ex_case_ppgindus_aaer4094_t3 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.00058064 | 19.557 |
| ex_case_primoris_aaer3978_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.00069592 | 25.138 |
| ex_case_pyxusint_aaer3993_t3 | task3 | EXPENSE_DEFERRAL | REVENUE_TIMING | True | False | stop | 0.0006979600000000001 | 15.593 |
| ex_case_quantumc_aaer4110_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00023892 | 6.133 |
| ex_case_revoluti_aaer4170_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00029068000000000003 | 6.107 |
| ex_case_rinointe_aaer3482_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00035404 | 6.337 |
| ex_case_roadrunn_aaer4375_t3 | task3 | EXPENSE_DEFERRAL | EARNINGS_SMOOTHING | True | False | stop | 0.0002672 | 7.289 |
| ex_case_rol_aaer4294_t3 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.00027528 | 12.804 |
| ex_case_rpminter_rel23639_b3_t3_ed_12 | task3 | EXPENSE_DEFERRAL | NARRATIVE_DISTORTION | True | False | stop | 0.00026347999999999996 | 4.97 |
| ex_case_sabasoft_aaer3583_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00038276 | 9.86 |
| ex_case_saexplor_aaer4402_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.000371 | 4.908 |
| ex_case_santande_aaer4002_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.00031959999999999996 | 13.966 |
| ex_case_sequenti_aaer4277_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.00062524 | 17.576 |
| ex_case_sncr_aaer4302_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00044388 | 12.542 |
| ex_case_steinmar_aaer3704_t3 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.00040300000000000004 | 7.61 |
| ex_case_stonemor_aaer4107_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.00033736 | 10.482 |
| ex_case_subaye_aaer3458_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00030396000000000004 | 8.459 |
| ex_case_sunbeamc_aaer1393_b3_t3_es_12 | task3 | EARNINGS_SMOOTHING | REVENUE_TIMING | True | False | stop | 0.00029424 | 6.598 |
| ex_case_supermic_aaer4161_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00031168 | 5.753 |
| ex_case_surgalig_aaer4318_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00029816 | 6.585 |
| ex_case_swisherh_aaer3775_t3 | task3 | EARNINGS_SMOOTHING | ACCOUNTING_ESTIMATE | True | False | stop | 0.00055688 | 9.911 |
| ex_case_thebanco_aaer4081_b3_t3_ed_06 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.00050448 | 14.744 |
| ex_case_thephoen_aaer3789_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.00052756 | 12.186 |
| ex_case_thestjoe_aaer3716_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.00023428 | 4.731 |
| ex_case_thorindu_aaer3280_b3_t3_ed_14 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.00055332 | 13.654 |
| ex_case_trinityc_aaer3706_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0006360000000000001 | 31.823 |
| ex_case_truenort_aaer3478_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00029628 | 5.971 |
| ex_case_tupperwa_aaer4343_t3 | task3 | EXPENSE_DEFERRAL | REVENUE_TIMING | True | False | stop | 0.00038876 | 13.279 |
| ex_case_underarm_aaer4220_t3 | task3 | NARRATIVE_DISTORTION | REVENUE_TIMING | True | False | stop | 0.0006270399999999999 | 16.522 |
| ex_case_unitedpa_aaer4542_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.00046504 | 11.38 |
| ex_case_universa_aaer3494_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.00040664 | 11.456 |
| ex_case_viewinc_rel3311208_b3_t3_ed_09 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.00031976 | 8.489 |
| ex_case_vitesses_aaer3495_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00032368 | 7.3 |
| ex_case_vmware_aaer4333_t3 | task3 | NARRATIVE_DISTORTION | REVENUE_TIMING | True | False | stop | 0.0003258 | 8.465 |
| ex_case_voltinfo_aaer3439_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00038732 | 8.502 |
| ex_case_weatherf_aaer3806_t3 | task3 | EARNINGS_SMOOTHING | ACCOUNTING_ESTIMATE | True | False | stop | 0.00072024 | 22.608 |
| ex_case_wilmingt_aaer3582_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.00028396 | 9.389 |
| ex_case_worldcom_aaer1585_b3_t3_ed_18 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.00028236 | 10.302 |
| ex_case_wrgracec_aaer1140_b3_t3_es_08 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.00025072 | 8.661 |

## Usage
- original calls: {'n_calls': 129, 'n_from_cache': 0, 'prompt_tokens': 489097, 'completion_tokens': 51043, 'cost_usd_known_total': 0.0534198, 'n_cost_known': 129, 'n_cost_unknown': 0, 'mean_latency_s': 12.210573643410852}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0

## Method diagnostics
- examples: 129; calls: 300 (mean 2.33 per example)
- verification triggered a revision on 42 example(s); revision accepted 18; label flipped by an accepted revision 0
- vote ties: 0; analysis steps not parseable as JSON (raw text passed on): 0
- TNS-AuditGraph examples: 129 (degenerate single-passage hierarchy: 0)
- hypothesis-laundering attempts: before revision=0, after revision=0
