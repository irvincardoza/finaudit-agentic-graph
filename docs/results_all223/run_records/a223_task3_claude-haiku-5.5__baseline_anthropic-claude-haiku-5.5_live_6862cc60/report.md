# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

Run `a223_task3_claude-haiku-5.5__baseline`  mode=development  plan=6862cc60b9ff775d
Output mode: prompt_only_json (paper-style) · method: baseline · parse mode: lenient
Requested model: `anthropic/claude-haiku-5.5`  prompt-template hash: `964166d36c06`
Completed 129/129

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task3 (n=129)
- accuracy 0.698; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.679; by universe: declared=0.679, gold_present=0.679, gold_or_pred_present=0.679
- ROUGE (stemmer_false; n_cond=90/129, no-gold-expl=0): R1 cond 0.226 gated 0.157; RL cond 0.162 gated 0.113
- ROUGE (stemmer_true; n_cond=90/129, no-gold-expl=0): R1 cond 0.243 gated 0.170; RL cond 0.171 gated 0.120
- baseline majority_class: accuracy 0.271, macro-F1 0.085 (oracle on eval set)
- explanation faithfulness (lower is better): unsupported amounts 0.023, unsupported periods 0.000 (n=129 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_adtinc_aaer4009_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0002369 | 1.76 |
| ex_case_american_rel2021252_b3_t3_es_03 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0002876 | 2.055 |
| ex_case_amyris_aaer4264_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0002346 | 1.77 |
| ex_case_anchorba_aaer3475_t3 | task3 | EARNINGS_SMOOTHING | ACCOUNTING_ESTIMATE | True | False | stop | 0.0002992 | 1.91 |
| ex_case_apexglob_aaer4199_t3 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.0002924 | 3.191 |
| ex_case_archerda_aaer4582_b3_t3_nd_04 | task3 | EARNINGS_SMOOTHING | NARRATIVE_DISTORTION | True | False | stop | 0.0002899 | 2.414 |
| ex_case_axesstel_aaer3945_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0002975 | 1.953 |
| ex_case_bankrate_aaer3683_b3_t3_es_02 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0002876 | 2.057 |
| ex_case_barrettb_aaer3977_b3_t3_ed_03 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.0002481 | 2.44 |
| ex_case_borgwarn_aaer4164_t3 | task3 | ACCOUNTING_ESTIMATE | EXPENSE_DEFERRAL | True | False | stop | 0.0003 | 2.346 |
| ex_case_brixmorp_aaer4061_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0002215 | 1.689 |
| ex_case_canadian_aaer3613_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0002106 | 1.742 |
| ex_case_cantalou_aaer4417_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0002778 | 2.078 |
| ex_case_capitalo_aaer3456_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0003285 | 1.868 |
| ex_case_celadong_rel201960_b3_t3_ed_07 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.000261 | 2.302 |
| ex_case_celsiush_aaer4559_b3_t3_ed_17 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0002756 | 2.094 |
| ex_case_chinaint_aaer3484_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0003048 | 2.093 |
| ex_case_chinamed_aaer3479_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0002793 | 2.153 |
| ex_case_chinanat_aaer3463_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0002982 | 1.546 |
| ex_case_chsinc_aaer4330_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0002545 | 1.827 |
| ex_case_cmp_aaer4340_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0002289 | 2.522 |
| ex_case_codiagno_aaer4428_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.000292 | 2.307 |
| ex_case_computer_aaer3662_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0003648 | 2.43 |
| ex_case_comscore_aaer4091_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003204 | 1.919 |
| ex_case_conagraf_rel20206_b3_t3_es_10 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0002498 | 1.524 |
| ex_case_cpiaeros_aaer4510_t3 | task3 | REVENUE_TIMING | NARRATIVE_DISTORTION | True | False | stop | 0.0003237 | 3.163 |
| ex_case_cronosgr_aaer4357_t3 | task3 | EXPENSE_DEFERRAL | REVENUE_TIMING | True | False | stop | 0.0003136 | 2.075 |
| ex_case_desarrol_aaer3862_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0002802 | 2.001 |
| ex_case_diamondf_aaer3527_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.000269 | 2.076 |
| ex_case_dieboldi_aaer3137_b3_t3_es_07 | task3 | EARNINGS_SMOOTHING | REVENUE_TIMING | True | False | stop | 0.0003309 | 1.804 |
| ex_case_dmkpharm_aaer4555_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0002227 | 1.459 |
| ex_case_elancoan_aaer4537_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0003403 | 2.184 |
| ex_case_ener1_aaer3766_t3 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.0002578 | 1.721 |
| ex_case_evoquawa_aaer4390_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0002846 | 2.39 |
| ex_case_federaln_aaer2433_b3_t3_es_09 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0002713 | 1.924 |
| ex_case_fifththi_aaer3514_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.000269 | 1.907 |
| ex_case_firstban_aaer3660_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0002894 | 2.429 |
| ex_case_firstnat_aaer3622_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0003388 | 2.093 |
| ex_case_fluorcor_rel3498292_b3_t3_ed_11 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.000281 | 2.222 |
| ex_case_fultonfi_aaer4174_b3_t3_es_01 | task3 | EARNINGS_SMOOTHING | ACCOUNTING_ESTIMATE | True | False | stop | 0.0002703 | 1.878 |
| ex_case_fuqiinte_aaer3483_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0003137 | 1.854 |
| ex_case_futurefi_aaer4425_t3 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.0002281 | 1.928 |
| ex_case_generalc_aaer3840_b3_t3_ed_16 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003041 | 2.342 |
| ex_case_generale_aaer4194_b3_t3_nd_02 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0002795 | 2.178 |
| ex_case_gentexco_aaer4373_t3 | task3 | EARNINGS_SMOOTHING | ACCOUNTING_ESTIMATE | True | False | stop | 0.0002812 | 2.377 |
| ex_case_granitec_rel2022150_b3_t3_ed_13 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.0002683 | 1.576 |
| ex_case_greatlak_aaer3593_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0002684 | 1.88 |
| ex_case_gttcommu_aaer4459_t3 | task3 | EXPENSE_DEFERRAL | NARRATIVE_DISTORTION | True | False | stop | 0.0003404 | 2.234 |
| ex_case_hamptonr_aaer3600_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0002906 | 2.196 |
| ex_case_healthca_aaer4244_b3_t3_ed_01 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0002921 | 1.844 |
| ex_case_hertzglo_aaer4012_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0003492 | 2.063 |
| ex_case_hffoodsg_aaer4506_t3 | task3 | EXPENSE_DEFERRAL | NARRATIVE_DISTORTION | True | False | stop | 0.0003276 | 2.144 |
| ex_case_hillinte_aaer4185_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003016 | 1.854 |
| ex_case_homeloan_aaer3713_t3 | task3 | ACCOUNTING_ESTIMATE | NARRATIVE_DISTORTION | True | False | stop | 0.0003501 | 2.79 |
| ex_case_homestre_aaer3852_t3 | task3 | ACCOUNTING_ESTIMATE | EARNINGS_SMOOTHING | True | False | stop | 0.0002834 | 2.246 |
| ex_case_hpinc_aaer4183_b3_t3_nd_03 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0002772 | 1.959 |
| ex_case_huroncon_aaer3394_b3_t3_ed_15 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0002786 | 1.997 |
| ex_case_imagingd_aaer3486_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0002677 | 2.378 |
| ex_case_imperial_aaer3485_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0003291 | 2.82 |
| ex_case_interfac_aaer4175_t3 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0002413 | 1.842 |
| ex_case_intlfcst_aaer3764_t3 | task3 | ACCOUNTING_ESTIMATE | REVENUE_TIMING | True | False | stop | 0.000208 | 1.477 |
| ex_case_jdasoftw_aaer3585_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003379 | 2.079 |
| ex_case_kcapfina_aaer3995_t3 | task3 | REVENUE_TIMING | NARRATIVE_DISTORTION | True | False | stop | 0.0003345 | 2.314 |
| ex_case_keyuanpe_aaer3447_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0002813 | 1.714 |
| ex_case_khc_aaer4248_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0002587 | 2.191 |
| ex_case_koppersh_aaer4360_b3_t3_nd_01 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0002712 | 1.742 |
| ex_case_l3techno_aaer3844_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003066 | 1.741 |
| ex_case_logitech_aaer3765_b3_t3_ed_04 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.0002844 | 2.272 |
| ex_case_lordstow_aaer4490_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0003065 | 2.401 |
| ex_case_malvernb_aaer4441_t3 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.0002444 | 1.581 |
| ex_case_manitexi_aaer4177_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003454 | 2.101 |
| ex_case_mat_aaer4355_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0002227 | 2.467 |
| ex_case_maxwellt_aaer3932_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003665 | 1.843 |
| ex_case_mdcpartn_aaer3849_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0002532 | 2.111 |
| ex_case_medifast_aaer3487_t3 | task3 | ACCOUNTING_ESTIMATE | EXPENSE_DEFERRAL | True | False | stop | 0.0002613 | 1.983 |
| ex_case_mercanti_aaer3493_t3 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.0003295 | 2.244 |
| ex_case_monsanto_aaer3741_b3_t3_ed_05 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003639 | 2.198 |
| ex_case_motagrou_aaer3991_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0002879 | 2.068 |
| ex_case_mylannv_aaer4096_b3_t3_ed_10 | task3 | EXPENSE_DEFERRAL | NARRATIVE_DISTORTION | True | False | stop | 0.0003284 | 2.416 |
| ex_case_national_aaer4514_b3_t3_ed_02 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0002308 | 1.691 |
| ex_case_newellbr_aaer4469_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0002864 | 1.779 |
| ex_case_ocwenfin_aaer3733_t3 | task3 | ACCOUNTING_ESTIMATE | NARRATIVE_DISTORTION | True | False | stop | 0.0003863 | 2.434 |
| ex_case_orrstown_aaer3807_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0003428 | 2.381 |
| ex_case_osiristh_aaer3905_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003241 | 2.002 |
| ex_case_overseas_aaer3855_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0003251 | 2.082 |
| ex_case_pareteum_aaer4247_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0002859 | 1.432 |
| ex_case_parknati_aaer3804_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0002918 | 1.695 |
| ex_case_pennwest_aaer4133_b3_t3_ed_08 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0002883 | 1.856 |
| ex_case_plugpowe_aaer4452_t3 | task3 | ACCOUNTING_ESTIMATE | EXPENSE_DEFERRAL | True | False | stop | 0.0002858 | 2.567 |
| ex_case_powersol_aaer4169_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003284 | 2.205 |
| ex_case_ppgindus_aaer4094_t3 | task3 | EARNINGS_SMOOTHING | EXPENSE_DEFERRAL | True | False | stop | 0.0002555 | 2.028 |
| ex_case_primoris_aaer3978_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0003258 | 2.143 |
| ex_case_pyxusint_aaer3993_t3 | task3 | EXPENSE_DEFERRAL | REVENUE_TIMING | True | False | stop | 0.0003205 | 1.789 |
| ex_case_quantumc_aaer4110_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0002429 | 1.729 |
| ex_case_revoluti_aaer4170_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0002853 | 2.284 |
| ex_case_rinointe_aaer3482_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0002975 | 1.714 |
| ex_case_roadrunn_aaer4375_t3 | task3 | EXPENSE_DEFERRAL | EARNINGS_SMOOTHING | True | False | stop | 0.00024 | 2.22 |
| ex_case_rol_aaer4294_t3 | task3 | EARNINGS_SMOOTHING | ACCOUNTING_ESTIMATE | True | False | stop | 0.0002399 | 1.634 |
| ex_case_rpminter_rel23639_b3_t3_ed_12 | task3 | EXPENSE_DEFERRAL | NARRATIVE_DISTORTION | True | False | stop | 0.000267 | 2.049 |
| ex_case_sabasoft_aaer3583_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0002739 | 1.97 |
| ex_case_saexplor_aaer4402_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0003037 | 1.884 |
| ex_case_santande_aaer4002_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0002677 | 2.051 |
| ex_case_sequenti_aaer4277_t3 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.0003359 | 2.175 |
| ex_case_sncr_aaer4302_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0002466 | 1.974 |
| ex_case_steinmar_aaer3704_t3 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.0003803 | 2.369 |
| ex_case_stonemor_aaer4107_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0002626 | 1.511 |
| ex_case_subaye_aaer3458_t3 | task3 | REVENUE_TIMING | NARRATIVE_DISTORTION | True | False | stop | 0.0002917 | 2.251 |
| ex_case_sunbeamc_aaer1393_b3_t3_es_12 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0002563 | 2.284 |
| ex_case_supermic_aaer4161_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0002857 | 1.978 |
| ex_case_surgalig_aaer4318_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.000237 | 2.26 |
| ex_case_swisherh_aaer3775_t3 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0002815 | 1.824 |
| ex_case_thebanco_aaer4081_b3_t3_ed_06 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.0003007 | 3.28 |
| ex_case_thephoen_aaer3789_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0002656 | 1.904 |
| ex_case_thestjoe_aaer3716_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0002223 | 1.792 |
| ex_case_thorindu_aaer3280_b3_t3_ed_14 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.000258 | 1.774 |
| ex_case_trinityc_aaer3706_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0002941 | 1.969 |
| ex_case_truenort_aaer3478_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0002903 | 2.291 |
| ex_case_tupperwa_aaer4343_t3 | task3 | EXPENSE_DEFERRAL | REVENUE_TIMING | True | False | stop | 0.0002879 | 1.868 |
| ex_case_underarm_aaer4220_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0003272 | 2.145 |
| ex_case_unitedpa_aaer4542_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0003628 | 2.333 |
| ex_case_universa_aaer3494_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0003482 | 2.766 |
| ex_case_viewinc_rel3311208_b3_t3_ed_09 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.0002858 | 2.401 |
| ex_case_vitesses_aaer3495_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0002851 | 1.877 |
| ex_case_vmware_aaer4333_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0002831 | 1.916 |
| ex_case_voltinfo_aaer3439_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0002804 | 1.753 |
| ex_case_weatherf_aaer3806_t3 | task3 | EARNINGS_SMOOTHING | ACCOUNTING_ESTIMATE | True | False | stop | 0.0003368 | 1.965 |
| ex_case_wilmingt_aaer3582_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0002927 | 2.131 |
| ex_case_worldcom_aaer1585_b3_t3_ed_18 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0002955 | 2.101 |
| ex_case_wrgracec_aaer1140_b3_t3_es_08 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0002527 | 1.756 |

## Usage
- original calls: {'n_calls': 129, 'n_from_cache': 0, 'prompt_tokens': 191393, 'completion_tokens': 36303, 'cost_usd_known_total': 0.0372908, 'n_cost_known': 129, 'n_cost_unknown': 0, 'mean_latency_s': 2.069984496124031}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0
