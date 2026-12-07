# UNREVIEWED DEVELOPMENT RESULTS

# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

# PROPOSED METHOD RUN (rules): same model-visible inputs as the baseline; compare only on identical examples

Run `a223_task3_gpt-6-luna__rules`  mode=development  plan=9bd2bb2d9a39ecc4
Output mode: prompt_only_json (paper-style) · method: {'name': 'rules', 'votes': 1, 'vote_temperature': 0.7, 'revise': True, 'rule_hint': True, 'template_hash': '76abb8d973ba926bc0f94c9e404314d2aedc2e1531fdf2dffa8a778a97e513d8', 'rules_hash': 'd1c69db55219db9f7ac0ca9f8ff1670235193fa3956a7ecba218ff0c64e53c59'} · parse mode: strict
Requested model: `openai/gpt-6-luna`  prompt-template hash: `964166d36c06`
Completed 129/129

Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.

## task3 (n=129)
- accuracy 0.806; invalid 0 (0.000); policy `count_as_wrong`
- macro-F1 primary (`declared`) 0.808; by universe: declared=0.808, gold_present=0.808, gold_or_pred_present=0.808
- ROUGE (stemmer_false; n_cond=104/129, no-gold-expl=0): R1 cond 0.290 gated 0.234; RL cond 0.213 gated 0.172
- ROUGE (stemmer_true; n_cond=104/129, no-gold-expl=0): R1 cond 0.319 gated 0.257; RL cond 0.228 gated 0.184
- baseline majority_class: accuracy 0.271, macro-F1 0.085 (oracle on eval set)
- explanation faithfulness (lower is better): unsupported amounts 0.000, unsupported periods 0.000 (n=129 valid explanations)

## Per-example results (gold = UNREVIEWED proposed label; provisional)

| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |
|---|---|---|---|---|---|---|---|---|
| ex_case_adtinc_aaer4009_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0001039 | 1.2 |
| ex_case_american_rel2021252_b3_t3_es_03 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0001298 | 0.997 |
| ex_case_amyris_aaer4264_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0001195 | 0.768 |
| ex_case_anchorba_aaer3475_t3 | task3 | EARNINGS_SMOOTHING | ACCOUNTING_ESTIMATE | True | False | stop | 0.00017405 | 0.72 |
| ex_case_apexglob_aaer4199_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0001242 | 0.817 |
| ex_case_archerda_aaer4582_b3_t3_nd_04 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0001284 | 0.853 |
| ex_case_axesstel_aaer3945_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00018205 | 0.863 |
| ex_case_bankrate_aaer3683_b3_t3_es_02 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0001633 | 0.944 |
| ex_case_barrettb_aaer3977_b3_t3_ed_03 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.0001257 | 0.847 |
| ex_case_borgwarn_aaer4164_t3 | task3 | ACCOUNTING_ESTIMATE | EXPENSE_DEFERRAL | True | False | stop | 0.0001344 | 0.884 |
| ex_case_brixmorp_aaer4061_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0001049 | 0.754 |
| ex_case_canadian_aaer3613_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 9.33e-05 | 0.625 |
| ex_case_cantalou_aaer4417_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.000164425 | 1.22 |
| ex_case_capitalo_aaer3456_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.000198175 | 1.057 |
| ex_case_celadong_rel201960_b3_t3_ed_07 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0001208 | 1.058 |
| ex_case_celsiush_aaer4559_b3_t3_ed_17 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0001292 | 0.973 |
| ex_case_chinaint_aaer3484_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.000189175 | 0.914 |
| ex_case_chinamed_aaer3479_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0001703 | 0.934 |
| ex_case_chinanat_aaer3463_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.000196925 | 0.775 |
| ex_case_chsinc_aaer4330_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0001048 | 0.844 |
| ex_case_cmp_aaer4340_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0001029 | 0.912 |
| ex_case_codiagno_aaer4428_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.00016505 | 0.824 |
| ex_case_computer_aaer3662_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.000185175 | 0.817 |
| ex_case_comscore_aaer4091_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.000182925 | 1.018 |
| ex_case_conagraf_rel20206_b3_t3_es_10 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0001185 | 0.942 |
| ex_case_cpiaeros_aaer4510_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0001095 | 0.766 |
| ex_case_cronosgr_aaer4357_t3 | task3 | EXPENSE_DEFERRAL | REVENUE_TIMING | True | False | stop | 0.000183175 | 0.993 |
| ex_case_desarrol_aaer3862_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0001798 | 0.772 |
| ex_case_diamondf_aaer3527_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0001308 | 0.917 |
| ex_case_dieboldi_aaer3137_b3_t3_es_07 | task3 | EARNINGS_SMOOTHING | REVENUE_TIMING | True | False | stop | 0.000200675 | 0.909 |
| ex_case_dmkpharm_aaer4555_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.000108 | 0.781 |
| ex_case_elancoan_aaer4537_t3 | task3 | NARRATIVE_DISTORTION | REVENUE_TIMING | True | False | stop | 0.0002158 | 1.009 |
| ex_case_ener1_aaer3766_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0001219 | 0.803 |
| ex_case_evoquawa_aaer4390_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0001693 | 0.872 |
| ex_case_federaln_aaer2433_b3_t3_es_09 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0001339 | 0.922 |
| ex_case_fifththi_aaer3514_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.000128 | 0.719 |
| ex_case_firstban_aaer3660_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0001583 | 0.849 |
| ex_case_firstnat_aaer3622_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.000207675 | 0.819 |
| ex_case_fluorcor_rel3498292_b3_t3_ed_11 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.000127 | 0.866 |
| ex_case_fultonfi_aaer4174_b3_t3_es_01 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0001326 | 1.088 |
| ex_case_fuqiinte_aaer3483_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.000179925 | 0.804 |
| ex_case_futurefi_aaer4425_t3 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 9.96e-05 | 0.893 |
| ex_case_generalc_aaer3840_b3_t3_ed_16 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.00018555 | 0.959 |
| ex_case_generale_aaer4194_b3_t3_nd_02 | task3 | NARRATIVE_DISTORTION | ACCOUNTING_ESTIMATE | True | False | stop | 0.0001318 | 0.826 |
| ex_case_gentexco_aaer4373_t3 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0001653 | 0.808 |
| ex_case_granitec_rel2022150_b3_t3_ed_13 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.00016355 | 0.756 |
| ex_case_greatlak_aaer3593_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0001171 | 0.812 |
| ex_case_gttcommu_aaer4459_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.000180425 | 0.99 |
| ex_case_hamptonr_aaer3600_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0001274 | 0.95 |
| ex_case_healthca_aaer4244_b3_t3_ed_01 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.00016905 | 1.028 |
| ex_case_hertzglo_aaer4012_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.000199925 | 0.926 |
| ex_case_hffoodsg_aaer4506_t3 | task3 | EXPENSE_DEFERRAL | NARRATIVE_DISTORTION | True | False | stop | 0.0001783 | 0.944 |
| ex_case_hillinte_aaer4185_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.000177925 | 0.882 |
| ex_case_homeloan_aaer3713_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0002083 | 1.106 |
| ex_case_homestre_aaer3852_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0001293 | 0.983 |
| ex_case_hpinc_aaer4183_b3_t3_nd_03 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0001263 | 0.908 |
| ex_case_huroncon_aaer3394_b3_t3_ed_15 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0001268 | 1.067 |
| ex_case_imagingd_aaer3486_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0001264 | 1.013 |
| ex_case_imperial_aaer3485_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.00016755 | 1.042 |
| ex_case_interfac_aaer4175_t3 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0001043 | 0.875 |
| ex_case_intlfcst_aaer3764_t3 | task3 | ACCOUNTING_ESTIMATE | REVENUE_TIMING | True | False | stop | 0.0001072 | 0.732 |
| ex_case_jdasoftw_aaer3585_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00020955 | 1.012 |
| ex_case_kcapfina_aaer3995_t3 | task3 | REVENUE_TIMING | NARRATIVE_DISTORTION | True | False | stop | 0.000194925 | 0.797 |
| ex_case_keyuanpe_aaer3447_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.000174175 | 0.997 |
| ex_case_khc_aaer4248_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0001126 | 0.793 |
| ex_case_koppersh_aaer4360_b3_t3_nd_01 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0001319 | 1.039 |
| ex_case_l3techno_aaer3844_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00020405 | 0.85 |
| ex_case_logitech_aaer3765_b3_t3_ed_04 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0001232 | 1.103 |
| ex_case_lordstow_aaer4490_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.000168925 | 0.911 |
| ex_case_malvernb_aaer4441_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.000128 | 1.016 |
| ex_case_manitexi_aaer4177_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00020305 | 0.953 |
| ex_case_mat_aaer4355_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0001063 | 1.046 |
| ex_case_maxwellt_aaer3932_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.000246925 | 1.016 |
| ex_case_mdcpartn_aaer3849_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0001174 | 0.825 |
| ex_case_medifast_aaer3487_t3 | task3 | ACCOUNTING_ESTIMATE | EXPENSE_DEFERRAL | True | False | stop | 0.0001267 | 0.719 |
| ex_case_mercanti_aaer3493_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0001938 | 0.925 |
| ex_case_monsanto_aaer3741_b3_t3_ed_05 | task3 | REVENUE_TIMING | EXPENSE_DEFERRAL | True | False | stop | 0.000200425 | 0.882 |
| ex_case_motagrou_aaer3991_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0001171 | 1.516 |
| ex_case_mylannv_aaer4096_b3_t3_ed_10 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0001918 | 0.901 |
| ex_case_national_aaer4514_b3_t3_ed_02 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0001162 | 0.874 |
| ex_case_newellbr_aaer4469_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0001339 | 0.921 |
| ex_case_ocwenfin_aaer3733_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0002143 | 0.872 |
| ex_case_orrstown_aaer3807_t3 | task3 | ACCOUNTING_ESTIMATE | EXPENSE_DEFERRAL | True | False | stop | 0.000203925 | 1.097 |
| ex_case_osiristh_aaer3905_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.000186175 | 0.905 |
| ex_case_overseas_aaer3855_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.000195925 | 0.892 |
| ex_case_pareteum_aaer4247_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00018955 | 0.916 |
| ex_case_parknati_aaer3804_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.000168425 | 0.992 |
| ex_case_pennwest_aaer4133_b3_t3_ed_08 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.00017405 | 0.908 |
| ex_case_plugpowe_aaer4452_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.000162675 | 0.941 |
| ex_case_powersol_aaer4169_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00019005 | 0.921 |
| ex_case_ppgindus_aaer4094_t3 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.00015955 | 0.883 |
| ex_case_primoris_aaer3978_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.00020105 | 0.873 |
| ex_case_pyxusint_aaer3993_t3 | task3 | EXPENSE_DEFERRAL | REVENUE_TIMING | True | False | stop | 0.000196425 | 1.143 |
| ex_case_quantumc_aaer4110_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0001105 | 0.984 |
| ex_case_revoluti_aaer4170_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0001305 | 1.026 |
| ex_case_rinointe_aaer3482_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.000180675 | 0.908 |
| ex_case_roadrunn_aaer4375_t3 | task3 | EXPENSE_DEFERRAL | EARNINGS_SMOOTHING | True | False | stop | 0.0001065 | 0.854 |
| ex_case_rol_aaer4294_t3 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0001061 | 0.895 |
| ex_case_rpminter_rel23639_b3_t3_ed_12 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.000125 | 0.881 |
| ex_case_sabasoft_aaer3583_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.000173425 | 0.91 |
| ex_case_saexplor_aaer4402_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.000199925 | 1.058 |
| ex_case_santande_aaer4002_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0001225 | 1.024 |
| ex_case_sequenti_aaer4277_t3 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0001763 | 0.927 |
| ex_case_sncr_aaer4302_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0001123 | 0.911 |
| ex_case_steinmar_aaer3704_t3 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.000200925 | 0.857 |
| ex_case_stonemor_aaer4107_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.0001378 | 0.997 |
| ex_case_subaye_aaer3458_t3 | task3 | REVENUE_TIMING | NARRATIVE_DISTORTION | True | False | stop | 0.000134 | 0.913 |
| ex_case_sunbeamc_aaer1393_b3_t3_es_12 | task3 | EARNINGS_SMOOTHING | REVENUE_TIMING | True | False | stop | 0.0001238 | 1.06 |
| ex_case_supermic_aaer4161_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0001279 | 0.824 |
| ex_case_surgalig_aaer4318_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.0001226 | 0.887 |
| ex_case_swisherh_aaer3775_t3 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0001346 | 0.83 |
| ex_case_thebanco_aaer4081_b3_t3_ed_06 | task3 | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | True | False | stop | 0.0001266 | 0.84 |
| ex_case_thephoen_aaer3789_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.000132 | 0.875 |
| ex_case_thestjoe_aaer3716_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0001054 | 0.861 |
| ex_case_thorindu_aaer3280_b3_t3_ed_14 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0001251 | 0.897 |
| ex_case_trinityc_aaer3706_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.0001653 | 0.93 |
| ex_case_truenort_aaer3478_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.000158925 | 0.908 |
| ex_case_tupperwa_aaer4343_t3 | task3 | EXPENSE_DEFERRAL | REVENUE_TIMING | True | False | stop | 0.000184675 | 0.937 |
| ex_case_underarm_aaer4220_t3 | task3 | NARRATIVE_DISTORTION | REVENUE_TIMING | True | False | stop | 0.00018005 | 0.74 |
| ex_case_unitedpa_aaer4542_t3 | task3 | ACCOUNTING_ESTIMATE | ACCOUNTING_ESTIMATE | True | True | stop | 0.00020655 | 0.914 |
| ex_case_universa_aaer3494_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.000194175 | 1.071 |
| ex_case_viewinc_rel3311208_b3_t3_ed_09 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0001316 | 1.046 |
| ex_case_vitesses_aaer3495_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.000162675 | 0.799 |
| ex_case_vmware_aaer4333_t3 | task3 | NARRATIVE_DISTORTION | REVENUE_TIMING | True | False | stop | 0.000165675 | 0.983 |
| ex_case_voltinfo_aaer3439_t3 | task3 | REVENUE_TIMING | REVENUE_TIMING | True | True | stop | 0.00017005 | 0.778 |
| ex_case_weatherf_aaer3806_t3 | task3 | EARNINGS_SMOOTHING | ACCOUNTING_ESTIMATE | True | False | stop | 0.0001983 | 0.789 |
| ex_case_wilmingt_aaer3582_t3 | task3 | NARRATIVE_DISTORTION | NARRATIVE_DISTORTION | True | True | stop | 0.00013 | 0.764 |
| ex_case_worldcom_aaer1585_b3_t3_ed_18 | task3 | EXPENSE_DEFERRAL | EXPENSE_DEFERRAL | True | True | stop | 0.0001284 | 26.405 |
| ex_case_wrgracec_aaer1140_b3_t3_es_08 | task3 | EARNINGS_SMOOTHING | EARNINGS_SMOOTHING | True | True | stop | 0.0001121 | 0.844 |

## Usage
- original calls: {'n_calls': 129, 'n_from_cache': 0, 'prompt_tokens': 138306, 'completion_tokens': 7967, 'cost_usd_known_total': 0.019836225, 'n_cost_known': 129, 'n_cost_unknown': 0, 'mean_latency_s': 1.1125193798449613}
- repair calls (separate): {'n_calls': 0, 'n_from_cache': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'cost_usd_known_total': 0, 'n_cost_known': 0, 'n_cost_unknown': 0, 'mean_latency_s': None}
- model mismatches: 0

## Method diagnostics
- examples: 129; calls: 129 (mean 1.00 per example)
- verification triggered a revision on 0 example(s); revision accepted 0; label flipped by an accepted revision 0
- vote ties: 0; analysis steps not parseable as JSON (raw text passed on): 0
