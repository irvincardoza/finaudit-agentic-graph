# Document-grounded context: reviewed_v2

Built by `scripts/data/build_doc_context.py` from the SAME original filing as each example's input (see `src/afbrecon/graph/doc_context.py` for the routing rules and the anti-leakage contract). Labels are shown here for review only; they are never model-visible.

| example | gold | sections found | passages | XBRL | flags |
|---|---|---|---|---|---|
|  `ex_case_adtinc_aaer4009_b3_t2a_adt_fy2017_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_adtinc_aaer4009_b3_t2a_adt_fy2017_pos` | None | – | – | – | no_original_filing |
|  `ex_case_adtinc_aaer4009_b3_t2a_adt_q12018_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_adtinc_aaer4009_b3_t2a_adt_q12018_pos` | None | – | – | – | no_original_filing |
|  `ex_case_archerda_aaer4582_b3_t1_adm_01` | None | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | FS, FS, MDNA, RISK, LEGAL | ok | – |
|  `ex_case_barrettb_aaer3977_b3_t1_bbsi_01` | None | MDNA, CONTROLS, RISK, LEGAL, GOVERNANCE | MDNA, RISK, LEGAL | ok | GMI |
|  `ex_case_barrettb_aaer3977_b3_t1_bbsi_02` | None | MDNA, CONTROLS, RISK, LEGAL, GOVERNANCE | MDNA, RISK, LEGAL | ok | GMI |
|  `ex_case_broogeen_aaer4480_b3_t2new_brooge_fy20_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_broogeen_aaer4480_b3_t2new_brooge_fy20_pos` | None | MDNA, LEGAL, ACCOUNTANTS, GOVERNANCE | MDNA, LEGAL | unavailable | AUDITOR_CHANGE |
|  `ex_case_calumets_aaer4102_b3_t2new_calumet_fy17_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_calumets_aaer4102_b3_t2new_calumet_fy17_pos` | None | – | – | – | no_original_filing |
|  `ex_case_celsiush_aaer4559_b3_t2new_celsius_stock_comp_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_celsiush_aaer4559_b3_t2new_celsius_stock_comp_pos` | None | FS | – | ok | SGI, OCF_VS_NI |
|  `ex_case_cloopeng_aaer4487_b3_t2new_cloopen_revenue_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_cloopeng_aaer4487_b3_t2new_cloopen_revenue_pos` | None | – | – | – | no_original_filing |
|  `ex_case_cmp_aaer4340_x_t2_cap_fy2017` | True | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | MDNA, RISK | ok | – |
|  `ex_case_cmp_aaer4340_x_t2_ctrl_cap_fy2020` | None | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | MDNA, RISK | ok | – |
|  `ex_case_cpiaeros_aaer4510_b3_t1_cpi_01` | None | MDNA, CONTROLS | MDNA, CONTROLS | ok | ICFR, DSRI, OCF_VS_NI, TATA |
|  `ex_case_cpiaeros_aaer4510_b3_t1_cpi_02` | None | MDNA, CONTROLS | MDNA, CONTROLS | ok | ICFR, DSRI, OCF_VS_NI, TATA |
|  `ex_case_cpiaeros_aaer4510_b3_t1_cpi_03` | None | MDNA, CONTROLS | MDNA, CONTROLS | ok | ICFR, DSRI, OCF_VS_NI, TATA |
|  `ex_case_cpiaeros_aaer4510_b3_t2a_cpiaero_fy2018_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_cpiaeros_aaer4510_b3_t2a_cpiaero_fy2018_pos` | None | MDNA, CONTROLS | MDNA, CONTROLS | ok | ICFR, DSRI, OCF_VS_NI, TATA |
|  `ex_case_dadanexu_aaer4600_b3_t2new_dada_q223_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_dadanexu_aaer4600_b3_t2new_dada_q223_pos` | None | – | – | – | no_original_filing |
|  `ex_case_dxctechn_aaer4391_b3_t2new_dxc_tsi_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_dxctechn_aaer4391_b3_t2new_dxc_tsi_pos` | None | – | – | – | no_original_filing |
|  `ex_case_fluorcor_rel3498292_b3_t1_flr_02` | None | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | MDNA, LEGAL, CONTROLS | ok | – |
|  `ex_case_granitec_aaer4325_b3_t1b_gva_2017_materials_revenue` | None | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | MDNA, RISK | ok | – |
|  `ex_case_granitec_aaer4325_b3_t1b_gva_2018_transportation_gross_profit` | None | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | MDNA, RISK | ok | – |
|  `ex_case_greatlak_aaer3593_b3_t2a_gldd_q32012_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_greatlak_aaer3593_b3_t2a_gldd_q32012_pos` | None | MDNA, FS, CONTROLS, RISK | FS, MDNA | ok | GMI, OCF_VS_NI |
|  `ex_case_homeloan_aaer3713_b3_t2a_hlss_fy2013_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_homeloan_aaer3713_b3_t2a_hlss_fy2013_pos` | None | FS, CONTROLS, RISK, LEGAL, GOVERNANCE | RISK, CONTROLS | ok | SGI |
|  `ex_case_kbrinc_aaer3946_b3_t2new_kbr_backlog_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_kbrinc_aaer3946_b3_t2new_kbr_backlog_pos` | None | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | FS, FS, MDNA, RISK, CONTROLS | ok | ICFR |
|  `ex_case_kcapfina_aaer3995_b3_t2a_kcap_fy2013_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_kcapfina_aaer3995_b3_t2a_kcap_fy2013_pos` | None | CONTROLS, RISK, GOVERNANCE | RISK, DOC, DOC, DOC | unavailable | – |
|  `ex_case_khc_aaer4248_t1` | True | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | FS, MDNA, RISK | ok | TATA |
|  `ex_case_khc_aaer4248_t2` | True | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | MDNA | ok | TATA |
|  `ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021` | False | MDNA, FS, CONTROLS, RISK, GOVERNANCE | MDNA, RISK | ok | – |
|  `ex_case_khc_aaer4248_x_t2_ebitda_fy2017` | True | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | FS, MDNA, RISK | ok | TATA |
|  `ex_case_l3techno_aaer3844_b3_t2b_l3_2013_c12_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_l3techno_aaer3844_b3_t2b_l3_2013_c12_pos` | None | MDNA, CONTROLS, RISK, LEGAL, GOVERNANCE | MDNA, RISK | ok | – |
|  `ex_case_latchinc_aaer4604_b3_t2new_latch_revenue_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_latchinc_aaer4604_b3_t2new_latch_revenue_pos` | None | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | FS, FS, MDNA, RISK, CONTROLS | ok | ICFR, SGI |
|  `ex_case_lordstow_aaer4490_b3_t2b_lordstown_2020_preorders_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_lordstow_aaer4490_b3_t2b_lordstown_2020_preorders_pos` | None | – | – | – | no_original_filing |
|  `ex_case_marvellt_aaer4076_b3_t2new_marvell_pull_ins_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_marvellt_aaer4076_b3_t2new_marvell_pull_ins_pos` | None | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | FS, FS, MDNA, RISK | ok | – |
|  `ex_case_mat_aaer4355_t1` | True | MDNA, FS, CONTROLS, LEGAL | MDNA | ok | – |
|  `ex_case_mat_aaer4355_t1_ctrl` | True | MDNA, FS, CONTROLS, LEGAL | FS, FS, MDNA | ok | – |
|  `ex_case_mat_aaer4355_t2` | None | MDNA, FS, CONTROLS, LEGAL | MDNA | ok | – |
|  `ex_case_maxwellt_aaer3932_b3_t1_mxwl_01` | None | MDNA, FS, CONTROLS, RISK, LEGAL | FS, FS, MDNA, RISK, LEGAL, CONTROLS | ok | OCF_VS_NI, TATA |
|  `ex_case_maxwellt_aaer3932_b3_t2b_maxwell_2012_q3_receivables_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_maxwellt_aaer3932_b3_t2b_maxwell_2012_q3_receivables_pos` | None | MDNA, FS, CONTROLS, RISK, LEGAL | FS, FS, MDNA | ok | OCF_VS_NI |
|  `ex_case_ocwenfin_aaer3733_b3_t2b_ocwen_2013_hlss_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_ocwenfin_aaer3733_b3_t2b_ocwen_2013_hlss_pos` | None | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | MDNA, RISK | ok | SGI |
|  `ex_case_overseas_aaer3855_b3_t2a_osg_fy2011_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_overseas_aaer3855_b3_t2a_osg_fy2011_pos` | None | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | FS, MDNA, RISK | ok | – |
|  `ex_case_pareteum_aaer4247_b3_t1_pare_01` | None | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | FS, FS, MDNA, RISK, CONTROLS | ok | ICFR, SGI, DSRI |
|  `ex_case_pareteum_aaer4247_b3_t2b_pareteum_2018_revenue_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_pareteum_aaer4247_b3_t2b_pareteum_2018_revenue_pos` | None | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | FS, FS, MDNA, RISK, CONTROLS | ok | ICFR, SGI, DSRI |
|  `ex_case_parknati_aaer3804_b3_t2b_park_2010_vision_reserve_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_parknati_aaer3804_b3_t2b_park_2010_vision_reserve_pos` | None |  | DOC, DOC, DOC | partial | – |
|  `ex_case_plugpowe_aaer4452_b3_t1_plug_03` | None | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | MDNA, RISK, LEGAL | ok | – |
|  `ex_case_plugpowe_aaer4452_b3_t1_plug_04` | None | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | MDNA, RISK, LEGAL | ok | – |
|  `ex_case_powersol_aaer4169_b3_t1_psi_02` | None | MDNA, CONTROLS, RISK, LEGAL, GOVERNANCE | MDNA, RISK | ok | GMI, OCF_VS_NI, TATA |
|  `ex_case_pyxusint_aaer3993_b3_t1_pyx_02` | None | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | FS, FS, MDNA, RISK, CONTROLS | ok | – |
|  `ex_case_rol_aaer4294_t2` | True |  | DOC, DOC, DOC | ok | – |
|  `ex_case_rol_aaer4294_x_t2_ctrl_q1_2019` | False | RISK | DOC, DOC, DOC | ok | – |
|  `ex_case_rol_aaer4294_x_t2_q2_2017` | True |  | DOC, DOC, DOC | ok | – |
|  `ex_case_saexplor_aaer4402_b3_t2b_saexploration_2018_receivable_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_saexplor_aaer4402_b3_t2b_saexploration_2018_receivable_pos` | None | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | FS, FS, MDNA, RISK | ok | DSRI |
|  `ex_case_sequenti_aaer4277_b3_t2b_sequential_2017_q3_goodwill_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_sequenti_aaer4277_b3_t2b_sequential_2017_q3_goodwill_pos` | None | MDNA, FS | FS, FS, MDNA | ok | – |
|  `ex_case_singular_aaer4557_b3_t1b_sing_2021_doubtful_accounts` | None | LEGAL, GOVERNANCE | DOC, DOC, DOC | ok | GMI |
|  `ex_case_sncr_aaer4302_t1` | False | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | FS, FS, MDNA, RISK, LEGAL, CONTROLS | ok | – |
|  `ex_case_sncr_aaer4302_t2` | True | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | FS, FS, MDNA, RISK, LEGAL, CONTROLS | ok | – |
|  `ex_case_sncr_aaer4302_t2_ctrl` | False | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | FS, FS, MDNA, RISK, LEGAL, CONTROLS | ok | ICFR, REVENUE_DIRECTION |
|  `ex_case_sncr_aaer4302_x_t2_ctrl_rev_fy2021` | False | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | FS, FS, MDNA, RISK, CONTROLS | ok | REVENUE_DIRECTION |
|  `ex_case_stonemor_aaer4107_b3_t2b_stonemor_2016_h1_cash_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_stonemor_aaer4107_b3_t2b_stonemor_2016_h1_cash_pos` | None | MDNA, FS, CONTROLS | FS, FS, MDNA | ok | – |
|  `ex_case_underarm_aaer4220_b3_t2b_under_armour_2016_q3_growth_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_underarm_aaer4220_b3_t2b_under_armour_2016_q3_growth_pos` | None | – | – | – | no_original_filing |
|  `ex_case_unitedpa_aaer4542_b3_t2b_ups_2020_q3_freight_goodwill_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_unitedpa_aaer4542_b3_t2b_ups_2020_q3_freight_goodwill_pos` | None | MDNA, FS, CONTROLS, RISK | FS, FS, MDNA, RISK | ok | – |
|  `ex_case_vereitin_aaer4149_b3_t2new_vereit_affo_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_vereitin_aaer4149_b3_t2new_vereit_affo_pos` | None | – | – | – | no_original_filing |
|  `ex_case_weatherf_aaer3806_b3_t2b_weatherford_2011_tax_ctrl` | None | – | – | – | no_original_filing |
|  `ex_case_weatherf_aaer3806_b3_t2b_weatherford_2011_tax_pos` | None | MDNA, FS, CONTROLS, RISK, LEGAL, GOVERNANCE | FS, FS, MDNA, RISK, CONTROLS | ok | ICFR |

## Model-visible context per example

###  ex_case_adtinc_aaer4009_b3_t2a_adt_fy2017_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_adtinc_aaer4009_b3_t2a_adt_fy2017_pos

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_adtinc_aaer4009_b3_t2a_adt_q12018_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_adtinc_aaer4009_b3_t2a_adt_q12018_pos

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_archerda_aaer4582_b3_t1_adm_01

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Financial statements and notes]
For physically settled derivative sales contracts that are outside the scope of Topic 606, the Company recognizes revenue when control of the inventory is transferred within the meaning of Topic 606 as required by ASC 610-20, Gains and Losses from the Derecognition of Nonfinancial Assets (“Topic 610-20”).

[C2 | Financial statements and notes]
The Company principally generates revenue from merchandising and transporting agricultural commodities, and manufacturing products for use in food, beverages, feed, energy, and industrial applications, and ingredients and solutions for human and animal nutrition. Revenue is measured based on the consideration specified in the contract with a customer, and excludes any sales incentives and amounts collected on behalf of third parties. The Company follows a policy of recognizing revenue at a single point in time when it satisfies its performance obligation by transferring control over a product or service to a customer.

[C3 | MD&A]
Carbohydrate Solutions revenues increased 31% to $11.1 billion due to higher sales prices ($2.6 billion). Nutrition revenues increased 16% to $6.7 billion due to higher sales prices ($1.0 billion), partially offset by lower sales volumes of ($0.1 billion).

[C4 | Risk factors]
As the Company executes its growth strategy, through both organic and inorganic growth, it may encounter risks which could result in increased costs, decreased revenues, and delayed synergies. Growth in new geographies outside the U.S. can expose the Company to volatile economic, political, and regulatory risks that may negatively impact its operations and ability to achieve its growth strategy.

[C5 | Legal proceedings]
The outcomes of these matters are not within the Company’s complete control and may not be known for prolonged periods of time. In some actions, claimants seek damages, as well as other relief, including injunctive relief, that could require significant expenditures or result in lost revenues. In accordance with applicable accounting standards, the Company records a liability in its consolidated financial statements for material loss contingencies when a loss is known or considered probable and the amount can be reasonably estimated.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based on that evaluation, the Company’s management, including the Chief Executive Officer and Chief Financial Officer, concluded the Company’s disclosure controls and procedures were effective to ensure that information required to be disclosed by the Company in reports that it files or submits unde …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 1. Evidence: "Item 3. | LEGAL PROCEEDINGS The Company is routinely involved in a number of actual or threatened legal actions, including those involving alleged personal injuries, employment law, product liability, intellectual property, environmental issues, alleged tax liability (see Note 13 in Item 8 for infor …"
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.325 (Beneish 1999 manipulator mean 1.607) [2021-01-01..2021-12-31 vs 2020-01-01..2020-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 0.895 (Beneish 1999 manipulator mean 1.465) [AR at 2021-12-31 vs 2020-12-31]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 0.985 (Beneish 1999 manipulator mean 1.193) [2021-01-01..2021-12-31 vs 2020-01-01..2020-12-31]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = -0.0883 [inventory at 2021-12-31 vs 2020-12-31].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=2,709,000,000, operating_cash_flow=6,595,000,000, ocf_minus_ni=3,886,000,000 [2021-01-01..2021-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.0692 (Beneish 1999 manipulator mean 0.031) [2021-01-01..2021-12-31; assets at 2021-12-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.1745, t-1=0.0536 [2021-01-01..2021-12-31 vs 2020-01-01..2020-12-31].
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=mixed, xbrl=up  [no flag].
```

###  ex_case_barrettb_aaer3977_b3_t1_bbsi_01

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | MD&A]
Our cost of revenues is comprised of direct payroll costs for staffing services, employer
payroll-related taxes and employee benefits and workers’ compensation. Direct payroll costs represent the gross payroll earned by staffing services employees based on salary or hourly wages. Payroll taxes and employee benefits consist of the
employer’s portion of Social Security and Medicare taxes, federal and state unemployment taxes, and staffing services employee reimbursements for materials, supplies and other expenses, which are paid by the customer.

[C2 | Risk factors]
During weak economic conditions in our markets, the level of unemployment claims tend to rise as a result of employee layoffs at our clients and
lack of work in our temporary staffing pool. The rise in unemployment claims often results in higher state and federal unemployment tax rates which in most instances cannot be concurrently passed on to our customers either due to existing client
services agreements or competitive pricing pressures. Increases in our state and federal unemployment tax rates could have a material adverse effect on our results of operations, particularly in the early part of the calendar year when effective
payroll tax rates are at or near their maximum.

[C3 | Legal proceedings]
The letter demands that BBSI’s Board of Directors take action against each of the Company’s officers and directors to recover these damages and the proceeds of sales
of stock by the officers and directors during 2013 and 2014. The letter states that if the Board does not take these actions within a reasonable period, the stockholder will commence a shareholder derivative action on behalf of the Company

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based on that evaluation, our Chief Executive Officer and Chief Financial Officer concluded that, as of December 31, 2014, our disclosure controls and procedures were effective to ensure that information we are required to disclose in reports that we file or submit under the Exchange Act is recorded …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 7. Evidence: "The action purports to be a class action brought on behalf of all of BBSI’s stockholders alleging violations of the federal securities laws."
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.194 (Beneish 1999 manipulator mean 1.607) [2014-01-01..2014-12-31 vs 2013-01-01..2013-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 1.004 (Beneish 1999 manipulator mean 1.465) [AR at 2014-12-31 vs 2013-12-31]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 3.396 (Beneish 1999 manipulator mean 1.193) [2014-01-01..2014-12-31 vs 2013-01-01..2013-12-31]  [FLAG].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=-27,084,000, operating_cash_flow=69,596,000, ocf_minus_ni=96,680,000 [2014-01-01..2014-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.2155 (Beneish 1999 manipulator mean 0.031) [2014-01-01..2014-12-31; assets at 2014-12-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.4026, t-1=0.2815 [2014-01-01..2014-12-31 vs 2013-01-01..2013-12-31].
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=up  [no flag].
```

###  ex_case_barrettb_aaer3977_b3_t1_bbsi_02

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | MD&A]
Revenues for 2014 totaled $636.2 million, an increase of approximately $103.3 million or 19.4%, which reflects an increase in both the
Company’s professional employer service fee revenue and staffing services revenue. Professional employer service fee revenue increased approximately $81.4 million or 20.9% over 2013, primarily from continued strength

[C2 | Risk factors]
Our
California operations accounted for approximately 77% of our total net revenues in 2014. As a result of the current importance of our California operations and anticipated continued growth from these operations, our profitability over the next
several years is expected to be largely dependent on economic and regulatory conditions in California. If California experiences an economic downturn, or if the regulatory environment changes in a way that adversely affects our ability to do
business or limits our competitive advantages, our profitability and growth prospects may be materially and adversely affected.

[C3 | Legal proceedings]
The letter demands that BBSI’s Board of Directors take action against each of the Company’s officers and directors to recover these damages and the proceeds of sales
of stock by the officers and directors during 2013 and 2014. The letter states that if the Board does not take these actions within a reasonable period, the stockholder will commence a shareholder derivative action on behalf of the Company

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based on that evaluation, our Chief Executive Officer and Chief Financial Officer concluded that, as of December 31, 2014, our disclosure controls and procedures were effective to ensure that information we are required to disclose in reports that we file or submit under the Exchange Act is recorded …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 7. Evidence: "The action purports to be a class action brought on behalf of all of BBSI’s stockholders alleging violations of the federal securities laws."
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.194 (Beneish 1999 manipulator mean 1.607) [2014-01-01..2014-12-31 vs 2013-01-01..2013-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 1.004 (Beneish 1999 manipulator mean 1.465) [AR at 2014-12-31 vs 2013-12-31]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 3.396 (Beneish 1999 manipulator mean 1.193) [2014-01-01..2014-12-31 vs 2013-01-01..2013-12-31]  [FLAG].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=-27,084,000, operating_cash_flow=69,596,000, ocf_minus_ni=96,680,000 [2014-01-01..2014-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.2155 (Beneish 1999 manipulator mean 0.031) [2014-01-01..2014-12-31; assets at 2014-12-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.4026, t-1=0.2815 [2014-01-01..2014-12-31 vs 2013-01-01..2013-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=none, unmatched=amount=$22.0 million.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=up  [no flag].
```

###  ex_case_broogeen_aaer4480_b3_t2new_brooge_fy20_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_broogeen_aaer4480_b3_t2new_brooge_fy20_pos

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (20-F filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | MD&A]
Subsequently, as part of a reorganization,
BPGIC PLC transferred 100% of the issued and outstanding ordinary shares of BPGIC to BPGIC Holdings. As a result, BPGIC Holdings
became the parent of the Company.

[C2 | Legal proceedings]
Phase I of the BPGIC
Terminal consists of 14 oil storage tanks with an aggregate geometric oil storage capacity of approximately 0.399 million m3 and
related infrastructure. On December 12, 2017, BPGIC entered into the Phase I End User Agreement, a five-year lease and service agreement
with the Initial Phase I End User. BPGIC’s revenues historically depended solely on the fees it received pursuant to the Phase I
End User Agreement which were comprised of (i) a monthly fixed fee to lease BPGIC’s Phase I storage capacity (regardless of whether
the Initial Phase I End User used any storage capacity) and (ii) monthly variable fees based on the Initial Phase I End User’s usage
of the following an …

Deterministic checks computed from the same filing (20-F filed undated; XBRL: unavailable - no XBRL facts tagged with this accession):
- AUDITOR_CHANGE: Changes in / disagreements with accountants (Item 9) = disclosed  [FLAG]. Evidence: "ITEM 9. THE OFFER AND LISTING A. Offer and Listing Details Our Ordinary Shares and Warrants are listed on the Nasdaq Capital Market under the symbols “BROG” and “BROGW,” respectively. Holders of our Ordinary Shares and Warrants should obtain current market quotations for their securities. B."
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
```

###  ex_case_calumets_aaer4102_b3_t2new_calumet_fy17_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_calumets_aaer4102_b3_t2new_calumet_fy17_pos

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_celsiush_aaer4559_b3_t2new_celsius_stock_comp_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_celsiush_aaer4559_b3_t2new_celsius_stock_comp_pos

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-Q filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

Deterministic checks computed from the same filing (10-Q filed undated; XBRL: ok):
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 2.209 (Beneish 1999 manipulator mean 1.607) [2021-01-01..2021-09-30 vs 2020-01-01..2020-09-30]  [FLAG].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 1.112 (Beneish 1999 manipulator mean 1.193) [2021-01-01..2021-09-30 vs 2020-01-01..2020-09-30]  [no flag].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=7,291,559, operating_cash_flow=-52,063,949, ocf_minus_ni=-59,355,508 [2021-01-01..2021-09-30]  [FLAG].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = 0.2012 [2021-01-01..2021-09-30; assets at 2021-09-30 (interim period: not compared with the annual threshold)].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$11.1 million, concept=GeneralAndAdministrativeExpense; amount=$4.8 million, concept=NetIncomeLoss; amount=$5.8 million, concept=StockOptionPlanExpense; amount=$1.0 million, concept=AccumulatedDepreciationDepletionAndAmortizationPropertyPlantAndEquipment; amount=$1.3 million, concept=OtherComprehensiveIncomeLossForeignCurrencyTransactionAndTranslationAdjustmentNetOfTax, unmatched=amount=$6.4 million; amount=$3.7 million; amount=$2.6 million.
```

###  ex_case_cloopeng_aaer4487_b3_t2new_cloopen_revenue_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_cloopeng_aaer4487_b3_t2new_cloopen_revenue_pos

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_cmp_aaer4340_x_t2_cap_fy2017

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed 2018-02-27; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | MD&A]
• | We continue to invest in our Goderich mine to increase our annual available salt production capability to nine million tons as demand warrants.

[C2 | Risk factors]
We recently completed a shaft relining project, implemented continuous mining at our Goderich, Ontario, Canada, mine and expanded our SOP processing plant at our facility in Ogden, Utah, which required us to make significant capital expenditures in 2014 through 2017. In addition, maintaining our existing facilities requires significant capital expenditures, which may fluctuate materially. We also may make significant capital expenditures in the future to expand our existing operations. These activities or other capital improvement projects may require the temporary suspension of production at our facilities, which could have a material adverse effect on the results of our operations.

Deterministic checks computed from the same filing (10-K filed 2018-02-27; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based on that evaluation, the CEO and CFO concluded that the disclosure controls and procedures were effective as of December 31, 2017, at the reasonable assurance level."
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.199 (Beneish 1999 manipulator mean 1.607) [2017-01-01..2017-12-31 vs 2016-01-01..2016-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 0.895 (Beneish 1999 manipulator mean 1.465) [AR at 2017-12-31 vs 2016-12-31]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 1.099 (Beneish 1999 manipulator mean 1.193) [2017-01-01..2017-12-31 vs 2016-01-01..2016-12-31]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = -0.1658 [inventory at 2017-12-31 vs 2016-12-31].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=42,700,000, operating_cash_flow=146,900,000, ocf_minus_ni=104,200,000 [2017-01-01..2017-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.0405 (Beneish 1999 manipulator mean 0.031) [2017-01-01..2017-12-31; assets at 2017-12-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.5842, t-1=0.1754 [2017-01-01..2017-12-31 vs 2016-01-01..2016-12-31].
```

###  ex_case_cmp_aaer4340_x_t2_ctrl_cap_fy2020

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | MD&A]
The following financial results represent consolidated financial information with respect to sales from our Salt, Plant Nutrition North America and Plant Nutrition South America segments for the years ended December 31, 2020, 2019 and 2018. Sales primarily include revenue from the sales of our products, or “product sales,” and the impact of shipping and handling costs incurred to deliver our salt and plant nutrition products to our customers.

[C2 | Risk factors]
In addition, maintaining our existing facilities requires significant capital expenditures, which may fluctuate materially. We also may make significant capital expenditures in the future to expand or modify our existing operations, including projects to expand or improve our facilities or equipment and projects to improve our computer systems, information technology and operations technology. These activities or other capital improvement projects may require the temporary suspension of production at our facilities, which could have a material adverse effect on the results of our operations.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based on that evaluation, the CEO and CFO concluded that the disclosure controls and procedures were effective as of December 31, 2020, at the reasonable assurance level."
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 0.922 (Beneish 1999 manipulator mean 1.607) [2020-01-01..2020-12-31 vs 2019-01-01..2019-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 0.94 (Beneish 1999 manipulator mean 1.465) [AR at 2020-12-31 vs 2019-12-31]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 0.994 (Beneish 1999 manipulator mean 1.193) [2020-01-01..2020-12-31 vs 2019-01-01..2019-12-31]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = 0.2682 [inventory at 2020-12-31 vs 2019-12-31].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=59,500,000, operating_cash_flow=175,200,000, ocf_minus_ni=115,700,000 [2020-01-01..2020-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.0511 (Beneish 1999 manipulator mean 0.031) [2020-01-01..2020-12-31; assets at 2020-12-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.1643, t-1=0.2612 [2020-01-01..2020-12-31 vs 2019-01-01..2019-12-31].
```

###  ex_case_cpiaeros_aaer4510_b3_t1_cpi_01

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | MD&A]
Cost of sales. Cost of sales for
the years ended December 31, 2018 and 2017 was $65,765,007 and $62,637,232, respectively, an increase of $3,127,775 or 5.0%.

[C2 | Controls and procedures]
Subsequent to that evaluation, in
connection with the restatement of the Company’s financial statements as of and for the three and nine months ended
September 30, 2018, discussed in Note 1 to the condensed financial statements included in the Form 10-Q/A filed with the
Securities and Exchange Commission on February 27, 2019, the Chief Executive Officer and Chief Financial Officer reevaluated
the effectiveness of the Company’s disclosure controls and procedures as of September 30, 2018, and determined that a
material weakness existed in the Company’s internal control over financial reporting.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = not_effective  [FLAG]. Evidence: "Because the foregoing material weakness in the Company’s internal control over financial reporting had not been remediated by or before the filing of the Original Form 10-Q, the Company’s Chief Executive Officer and Chief Financial Officer have concluded that the Company’s disclosure controls and pr …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.033 (Beneish 1999 manipulator mean 1.607) [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 1.552 (Beneish 1999 manipulator mean 1.465) [AR at 2018-12-31 vs 2017-12-31]  [FLAG].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 1.06 (Beneish 1999 manipulator mean 1.193) [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = 4.73 [inventory at 2018-12-31 vs 2017-12-31].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=2,211,563, operating_cash_flow=-2,535,038, ocf_minus_ni=-4,746,601 [2018-01-01..2018-12-31]  [FLAG].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = 0.033 (Beneish 1999 manipulator mean 0.031) [2018-01-01..2018-12-31; assets at 2018-12-31]  [FLAG].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.6687, t-1=0.3197 [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$83,929,270, concept=RevenueFromContractWithCustomerExcludingAssessedTax; amount=$81,283,148, concept=RevenueFromContractWithCustomerIncludingAssessedTax; amount=$6,647,248, concept=IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest, unmatched=amount=$2,646,122; amount=$9,216,671; amount=$2,569,422.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=up  [no flag].
```

###  ex_case_cpiaeros_aaer4510_b3_t1_cpi_02

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | MD&A]
Gross profit. Gross profit for the
year ended December 31, 2018 was $18,164,263 compared to $18,645,916 for the year ended December 31, 2017, a decrease of $481,653.
Gross profit percentage (“gross margin”) for the year ended December 31, 2018 was 21.6% compared to 22.9% for the same
period last year, predominately the result of fade in gross margin on the Company’s G650 program, as we experienced some
production issues in 2018 which resulted in higher labor costs than estimated.

[C2 | Controls and procedures]
Subsequent to that evaluation, in
connection with the restatement of the Company’s financial statements as of and for the three and nine months ended
September 30, 2018, discussed in Note 1 to the condensed financial statements included in the Form 10-Q/A filed with the
Securities and Exchange Commission on February 27, 2019, the Chief Executive Officer and Chief Financial Officer reevaluated
the effectiveness of the Company’s disclosure controls and procedures as of September 30, 2018, and determined that a
material weakness existed in the Company’s internal control over financial reporting.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = not_effective  [FLAG]. Evidence: "Because the foregoing material weakness in the Company’s internal control over financial reporting had not been remediated by or before the filing of the Original Form 10-Q, the Company’s Chief Executive Officer and Chief Financial Officer have concluded that the Company’s disclosure controls and pr …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.033 (Beneish 1999 manipulator mean 1.607) [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 1.552 (Beneish 1999 manipulator mean 1.465) [AR at 2018-12-31 vs 2017-12-31]  [FLAG].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 1.06 (Beneish 1999 manipulator mean 1.193) [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = 4.73 [inventory at 2018-12-31 vs 2017-12-31].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=2,211,563, operating_cash_flow=-2,535,038, ocf_minus_ni=-4,746,601 [2018-01-01..2018-12-31]  [FLAG].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = 0.033 (Beneish 1999 manipulator mean 0.031) [2018-01-01..2018-12-31; assets at 2018-12-31]  [FLAG].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.6687, t-1=0.3197 [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$8,635,380, concept=AccountsReceivableNetCurrent; amount=$10,196,322, concept=OperatingIncomeLoss, unmatched=none.
```

###  ex_case_cpiaeros_aaer4510_b3_t1_cpi_03

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | MD&A]
Selling, general and
administrative expenses. Selling, general and administrative expenses for the year ended December 31, 2018 were
$9,528,883 compared to $8,449,594 for the year ended December 31, 2017, an increase of $1,079,289, or 12.8%. This increase
was primarily due to a increase of approximately $874,000 in professional fees, predominately related to legal fees for the
acquisition of WMI and an increase of approximately $339,000 in salaries.

[C2 | Controls and procedures]
Subsequent to that evaluation, in
connection with the restatement of the Company’s financial statements as of and for the three and nine months ended
September 30, 2018, discussed in Note 1 to the condensed financial statements included in the Form 10-Q/A filed with the
Securities and Exchange Commission on February 27, 2019, the Chief Executive Officer and Chief Financial Officer reevaluated
the effectiveness of the Company’s disclosure controls and procedures as of September 30, 2018, and determined that a
material weakness existed in the Company’s internal control over financial reporting.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = not_effective  [FLAG]. Evidence: "Because the foregoing material weakness in the Company’s internal control over financial reporting had not been remediated by or before the filing of the Original Form 10-Q, the Company’s Chief Executive Officer and Chief Financial Officer have concluded that the Company’s disclosure controls and pr …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.033 (Beneish 1999 manipulator mean 1.607) [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 1.552 (Beneish 1999 manipulator mean 1.465) [AR at 2018-12-31 vs 2017-12-31]  [FLAG].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 1.06 (Beneish 1999 manipulator mean 1.193) [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = 4.73 [inventory at 2018-12-31 vs 2017-12-31].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=2,211,563, operating_cash_flow=-2,535,038, ocf_minus_ni=-4,746,601 [2018-01-01..2018-12-31]  [FLAG].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = 0.033 (Beneish 1999 manipulator mean 0.031) [2018-01-01..2018-12-31; assets at 2018-12-31]  [FLAG].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.6687, t-1=0.3197 [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$1,989,417, concept=DeferredTaxAssetsTaxCreditCarryforwards; amount=$1,698,914, concept=InterestExpense; amount=$8,635,380, concept=AccountsReceivableNetCurrent; amount=$10,196,322, concept=OperatingIncomeLoss, unmatched=amount=$290,503.
```

###  ex_case_cpiaeros_aaer4510_b3_t2a_cpiaero_fy2018_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_cpiaeros_aaer4510_b3_t2a_cpiaero_fy2018_pos

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | MD&A]
Cost of sales. Cost of sales for
the years ended December 31, 2018 and 2017 was $65,765,007 and $62,637,232, respectively, an increase of $3,127,775 or 5.0%.

[C2 | Controls and procedures]
Subsequent to that evaluation, in
connection with the restatement of the Company’s financial statements as of and for the three and nine months ended
September 30, 2018, discussed in Note 1 to the condensed financial statements included in the Form 10-Q/A filed with the
Securities and Exchange Commission on February 27, 2019, the Chief Executive Officer and Chief Financial Officer reevaluated
the effectiveness of the Company’s disclosure controls and procedures as of September 30, 2018, and determined that a
material weakness existed in the Company’s internal control over financial reporting.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = not_effective  [FLAG]. Evidence: "Because the foregoing material weakness in the Company’s internal control over financial reporting had not been remediated by or before the filing of the Original Form 10-Q, the Company’s Chief Executive Officer and Chief Financial Officer have concluded that the Company’s disclosure controls and pr …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.033 (Beneish 1999 manipulator mean 1.607) [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 1.552 (Beneish 1999 manipulator mean 1.465) [AR at 2018-12-31 vs 2017-12-31]  [FLAG].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 1.06 (Beneish 1999 manipulator mean 1.193) [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = 4.73 [inventory at 2018-12-31 vs 2017-12-31].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=2,211,563, operating_cash_flow=-2,535,038, ocf_minus_ni=-4,746,601 [2018-01-01..2018-12-31]  [FLAG].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = 0.033 (Beneish 1999 manipulator mean 0.031) [2018-01-01..2018-12-31; assets at 2018-12-31]  [FLAG].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.6687, t-1=0.3197 [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$83,929,270, concept=RevenueFromContractWithCustomerExcludingAssessedTax; amount=$81,283,148, concept=RevenueFromContractWithCustomerIncludingAssessedTax; amount=$6,647,248, concept=IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest, unmatched=amount=$2,646,122; amount=$9,216,671; amount=$2,569,422.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=up  [no flag].
```

###  ex_case_dadanexu_aaer4600_b3_t2new_dada_q223_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_dadanexu_aaer4600_b3_t2new_dada_q223_pos

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_dxctechn_aaer4391_b3_t2new_dxc_tsi_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_dxctechn_aaer4391_b3_t2new_dxc_tsi_pos

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_fluorcor_rel3498292_b3_t1_flr_02

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | MD&A]
The 2018 effective tax rate was unfavorably impacted due to a $79 million increase in valuation allowances to reduce certain deferred tax assets. The effective tax rate for 2017 was unfavorably impacted by a $37 million tax charge resulting from the enactment on December 22, 2017 of comprehensive tax legislation commonly referred to as the Tax Cuts and Jobs Act (the "2017 Tax Act"), as further discussed in Note 6 of the Notes to Consolidated Financial Statements.

[C2 | Legal proceedings]
For information on legal proceedings and matters in dispute, see "16. Contingencies and Commitments" in the Notes to Consolidated Financial Statements in this report.

[C3 | Controls and procedures]
Our audit included obtaining an understanding of internal control over financial reporting, assessing the risk that a material weakness exists, testing and evaluating the design and operating effectiveness of internal control based on the assessed risk, and performing such other procedures as we considered necessary in the circumstances. We believe that our audit provides a reasonable basis for our opinion.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based on their evaluation as of the end of the period covered by this report, our chief executive officer and chief financial officer have concluded that our disclosure controls and procedures were effective to ensure that the information required to be disclosed by us in this Annual Report on Form …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 0.982 (Beneish 1999 manipulator mean 1.607) [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 0.906 (Beneish 1999 manipulator mean 1.193) [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31]  [no flag].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=224,833,000, operating_cash_flow=162,164,000, ocf_minus_ni=-62,669,000 [2018-01-01..2018-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = 0.007 (Beneish 1999 manipulator mean 0.031) [2018-01-01..2018-12-31; assets at 2018-12-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.3919, t-1=0.3156 [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$40 million, concept=DefinedBenefitPlanAssetsForPlanBenefitsNoncurrent; amount=$40 million, concept=DefinedBenefitPlanAssetsForPlanBenefitsNoncurrent; amount=$53 million, concept=ConstructionInProgressGross; amount=$600 million, concept=NetCashProvidedByUsedInOperatingActivities; amount=$500 million, concept=DebtInstrumentFaceAmount, unmatched=none.
```

###  ex_case_granitec_aaer4325_b3_t1b_gva_2017_materials_revenue

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | MD&A]
Revenue: Transportation revenue in 2017 increased by $320.6 million, or 19.7%, compared to 2016 primarily due to entering the year with greater contract backlog in the California, Northwest, Heavy Civil and Federal operating groups as well as from an improved success rate on bidding activity in the California and Heavy Civil operating groups. The increases were partially offset by a net negative impact from revisions in estimates in the Heavy Civil operating group and declines in the Midwest operating group due to beginning the period with lower contract backlog.

[C2 | Risk factors]
• | We work in a highly competitive marketplace. We have multiple competitors in all of the areas in which we work, and some of our competitors are larger than we are and may have greater resources than we do. Government funding for public works projects is limited, thus contributing to competition for the limited number of public projects available. This increased competition may result in a decrease in new awards at acceptable profit margins. In addition, should downturns in residential and commercial construction activity occur, the competition for available public sector work would intensify, which could impact our revenue, contract backlog and profit margins.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based on that evaluation, our Chief Executive Officer and Chief Financial Officer concluded that, as of December 31, 2018, our disclosure controls and procedures were effective to provide reasonable assurance that material information required to be disclosed by us in reports we file under the Excha …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.11 (Beneish 1999 manipulator mean 1.607) [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 0.889 (Beneish 1999 manipulator mean 1.465) [AR at 2018-12-31 vs 2017-12-31]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 0.898 (Beneish 1999 manipulator mean 1.193) [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = 0.3081 [inventory at 2018-12-31 vs 2017-12-31].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=42,410,000, operating_cash_flow=86,390,000, ocf_minus_ni=43,980,000 [2018-01-01..2018-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.0178 (Beneish 1999 manipulator mean 0.031) [2018-01-01..2018-12-31; assets at 2018-12-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.1623, t-1=0.2744 [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=none, unmatched=amount=$31.6 million; amount=$2.8 billion; amount=$366.7 million.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=up  [no flag].
```

###  ex_case_granitec_aaer4325_b3_t1b_gva_2018_transportation_gross_profit

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | MD&A]
Transportation revenue in 2018 increased $29.3 million, or 1.5%, compared to 2017 due to entering the year with greater contract backlog in the Heavy Civil, California and Midwest operating groups as well as improved success rate on bidding activity in the California and Midwest groups. The increases were also partially offset by a decrease in the Northwest operating group due to beginning the year with lower contract backlog.

[C2 | Risk factors]
• | Accounting for our revenues and costs involves significant estimates. As further described in “Critical Accounting Policies and Estimates” under “Item 7. Management’s Discussion and Analysis of Financial Condition and Results of Operations,” accounting for our contract-related revenues and costs, as well as other expenses, requires management to make a variety of significant estimates and assumptions.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based on that evaluation, our Chief Executive Officer and Chief Financial Officer concluded that, as of December 31, 2018, our disclosure controls and procedures were effective to provide reasonable assurance that material information required to be disclosed by us in reports we file under the Excha …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.11 (Beneish 1999 manipulator mean 1.607) [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 0.889 (Beneish 1999 manipulator mean 1.465) [AR at 2018-12-31 vs 2017-12-31]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 0.898 (Beneish 1999 manipulator mean 1.193) [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = 0.3081 [inventory at 2018-12-31 vs 2017-12-31].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=42,410,000, operating_cash_flow=86,390,000, ocf_minus_ni=43,980,000 [2018-01-01..2018-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.0178 (Beneish 1999 manipulator mean 0.031) [2018-01-01..2018-12-31; assets at 2018-12-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.1623, t-1=0.2744 [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=none, unmatched=amount=$19.9 million.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=up  [no flag].
```

###  ex_case_greatlak_aaer3593_b3_t2a_gldd_q32012_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_greatlak_aaer3593_b3_t2a_gldd_q32012_pos

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-Q filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Financial statements and notes]
(including depreciation, maintenance, insurance and long-term rentals), subcontracts, fuel and project overhead. Hourly labor is generally hired on a project-by-project basis. Costs of contract revenues vary significantly depending on the type and
location of work performed and assets utilized. Generally, capital projects have the highest margins due to the complexity of the projects, while beach nourishment projects have the most volatile margins because they are most often exposed to
variability in weather conditions.

[C2 | MD&A]
Beach nourishment projects involve moving sand from
the ocean floor to shoreline locations where erosion threatens shoreline assets. Beach nourishment revenue in the 2012 third quarter decreased $20.8 million, or 50%, from the 2011 third quarter. Year to date 2012 beach nourishment revenue increased
$4.6 million, or 5%, compared to the first three quarters of 2011. In the prior year, a significant number of beach nourishment jobs were bid and awarded in the second and third quarter which drove prior year third quarter revenue higher as the
dredging work was performed and revenue was earned. This drove the change from the prior year period.

Deterministic checks computed from the same filing (10-Q filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Our Chief Executive Officer and Chief Financial Officer concluded that our disclosure controls and procedures were effective in providing such reasonable assurance. b) Changes in internal control over financial reporting."
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.041 (Beneish 1999 manipulator mean 1.607) [2012-01-01..2012-09-30 vs 2011-01-01..2011-09-30]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 1.365 (Beneish 1999 manipulator mean 1.193) [2012-01-01..2012-09-30 vs 2011-01-01..2011-09-30]  [FLAG].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=3,373,000, operating_cash_flow=-39,210,000, ocf_minus_ni=-42,583,000 [2012-01-01..2012-09-30]  [FLAG].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = 0.0535 [2012-01-01..2012-09-30; assets at 2012-09-30 (interim period: not compared with the annual threshold)].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.3858, t-1=0.3923 [2012-01-01..2012-09-30 vs 2011-01-01..2011-09-30].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$166.8 million, concept=Revenues; amount=$8.3 million, concept=AccruedInsuranceCurrent; amount=$158.5 million, concept=Revenues; amount=$488.2 million, concept=Revenues; amount=$468.8 million, concept=Revenues; amount=$1.4 million, concept=IncomeTaxExpenseBenefit; amount=$0.1 million, concept=AdjustmentToAdditionalPaidInCapitalIncomeTaxEffectFromShareBasedCompensationNet, unmatched=amount=$19.8 million.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=up  [no flag].
```

###  ex_case_homeloan_aaer3713_b3_t2a_hlss_fy2013_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_homeloan_aaer3713_b3_t2a_hlss_fy2013_pos

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Risk factors]
Refinancings, also known as voluntary prepayments, are a small component of total prepayments with involuntary prepayments and liquidations being
the larger component. If subprime and Alt-A borrowers were able to refinance their mortgage loans at a faster rate than expected and had a financial incentive to do so, prepayment speeds could increase, resulting in a faster reductions of the
aggregate UPB of the underlying mortgage loans, adversely affecting our operating results.

[C2 | Controls and procedures]
Those standards
require that we plan and perform the audit to obtain reasonable assurance about whether effective internal control over financial reporting was maintained in all material respects. Our audit included obtaining an understanding of internal control
over financial reporting, assessing the risk that a material weakness exists, testing and evaluating the design and operating effectiveness of internal control based on the assessed risk, and performing such other procedures as we considered
necessary in the circumstances. We believe that our audit provides a reasonable basis for our opinion.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based on this evaluation, our Chief Executive Officer and Chief Financial Officer concluded that as of December 31, 2013, our disclosure controls and procedures are effective."
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 3. Evidence: "The failure of Ocwen to comply with the laws and regulations in connection with servicing mortgage loans underlying our Acquired Mortgage Servicing Rights could possibly lead to civil and criminal liability, loss of licensing, damage to our reputation, fines and penalties, and litigation including c …"
- SGI: Sales growth index (revenue_t / revenue_t-1) = 4.374 (Beneish 1999 manipulator mean 1.607) [2013-01-01..2013-12-31 vs 2012-01-01..2012-12-31]  [FLAG].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=127,694,000, operating_cash_flow=635,446,000, ocf_minus_ni=507,752,000 [2013-01-01..2013-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.0693 (Beneish 1999 manipulator mean 0.031) [2013-01-01..2013-12-31; assets at 2013-12-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.0018, t-1=0.0017 [2013-01-01..2013-12-31 vs 2012-01-01..2012-12-31].
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=up  [no flag].
```

###  ex_case_kbrinc_aaer3946_b3_t2new_kbr_backlog_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_kbrinc_aaer3946_b3_t2new_kbr_backlog_pos

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Financial statements and notes]
Contracts. Revenue from contracts to provide construction, engineering, design or similar services is reported on the percentage-of-completion method of accounting. Depending on the type of job, progress is generally measured based upon man-hours expended to total man-hours estimated at completion, costs incurred to total estimated costs at completion or physical progress. All known or anticipated losses on contracts are provided for in the period they become evident.

[C2 | Financial statements and notes]
Most of the services provided to the United States Government are governed by cost-reimbursable contracts. Generally, these contracts may contain base fees (a fixed profit percentage applied to our actual costs to complete the work).

[C3 | MD&A]
Gas Monetization revenue decreased by $851 million in 2013 compared to 2012, as a result of reduced volume on a GTL project in Nigeria and an LNG project in Algeria as these projects completed or neared completion. This decrease was partially offset by revenue of $71 million recorded in the third quarter of 2013 resulting from a change order on an LNG project in Australia, higher activity and growth on a second LNG project in Australia as a result of the project advancing to the EPC phase and increased activity on a number of FEED projects.

[C4 | Risk factors]
We conduct our business under various types of contracts where costs must be estimated in advance of our performance. Approximately 43% of the value of our backlog is attributable to fixed-price contracts where we bear a significant portion of the risk of cost over-runs. These types of contracts are priced based in part on cost and scheduling estimates that are based on assumptions including prices and availability of labor, equipment and materials as well as productivity, performance and future economic conditions.

[C5 | Controls and procedures]
As a result of the foregoing, we have concluded that as of December 31, 2013, our disclosure controls and procedures were not effective in providing reasonable assurance that information required to be disclosed in our reports filed under the Securities Exchange Act of 1934 was recorded, processed, summarized and reported within the time periods specified in the Securities and Exchange Commission’s rules and regulations, and that such information was accumulated and communicated to our management, including our Chief Executive Officer and Chief Financial Officer, to allow timely decisions regarding required disclosure.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = not_effective  [FLAG]. Evidence: "As a result of the foregoing, we have concluded that as of December 31, 2013, our disclosure controls and procedures were not effective in providing reasonable assurance that information required to be disclosed in our reports filed under the Securities Exchange Act of 1934 was recorded, processed, …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 0.937 (Beneish 1999 manipulator mean 1.607) [2013-01-01..2013-12-31 vs 2012-01-01..2012-12-31]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 0.836 (Beneish 1999 manipulator mean 1.193) [2013-01-01..2013-12-31 vs 2012-01-01..2012-12-31]  [no flag].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=229,000,000, operating_cash_flow=290,000,000, ocf_minus_ni=61,000,000 [2013-01-01..2013-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.0111 (Beneish 1999 manipulator mean 0.031) [2013-01-01..2013-12-31; assets at 2013-12-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.2937, t-1=0.2986 [2013-01-01..2013-12-31 vs 2012-01-01..2012-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$1.6 billion, concept=DefinedBenefitPlanFairValueOfPlanAssets; amount=$519 million, concept=GrossProfit; amount=$2.6 billion, concept=EquityMethodInvestmentSummarizedFinancialInformationRevenue; amount=$2.1 billion, concept=AdditionalPaidInCapital, unmatched=amount=$1.3 billion; amount=$727 million.
```

###  ex_case_kcapfina_aaer3995_b3_t2a_kcap_fy2013_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_kcapfina_aaer3995_b3_t2a_kcap_fy2013_pos

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Risk factors]
On June 18, 2013, KCAP Senior Funding I, LLC, a specialty finance subsidiary of the Company, was capitalized through the issuance of $140 million of notes (the “KCAP Senior Funding I Notes”). The KCAP Senior Funding I Notes are backed by a diversified portfolio of bank loans.

[C2 | Same filing (item not identified)]
At December 31, 2013 and December 31, 2012, our investments in income producing loans and debt securities, excluding CLO Fund securities, had a weighted average interest rate of approximately 7.3% and 7.5%, respectively.

[C3 | Same filing (item not identified)]
The weighted average yield on the performing investments debt securities portfolio was 7.3%, and 7.5%, as of December 31, 2013 and 2012, respectively.

[C4 | Same filing (item not identified)]
Our investment income is affected by fluctuations in various interest rates, including LIBOR and prime rates. As of December 31, 2013, approximately 87.6% of the Debt Securities in our portfolio were at floating rates with a spread to an interest rate index such as LIBOR or the prime rate. We generally expect that future portfolio investments will predominately be floating rate investments. As of December 31, 2013, we had $193 million of borrowings outstanding at a current weighted average rate of 5.1%.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: unavailable - no XBRL facts tagged with this accession):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based upon that evaluation, the Company’s CEO and CFO have concluded that the Company’s disclosure controls and procedures are effective as of the end of the period covered by this report."
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 1. Evidence: "From time to time, we may be subject to legal actions as well as various regulatory, governmental and law enforcement inquiries, investigations and subpoenas."
```

###  ex_case_khc_aaer4248_t1

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed 2018-02-16; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Financial statements and notes]
We recognize revenues when title and risk of loss pass to our customers. We record revenues net of consumer incentives and trade promotions and include all shipping and handling charges billed to customers. We also record provisions for estimated product returns and customer allowances as reductions to revenues within the same period that the revenue is recognized. We base these estimates principally on historical and current period experience factors.

[C2 | MD&A]
• | Canada Segment Adjusted EBITDA decreased primarily due to a decline in Organic Net Sales, partially offset by Integration Program savings, lower overhead costs in the current period, and the favorable impact of foreign currency (1.7 pp).

[C3 | Risk factors]
Continued volatility or sustained increases in the prices of commodities and other supplies we purchase could increase the costs of our products, and our profitability could suffer. Moreover, increases in the prices of our products to cover these increased costs may result in lower sales volumes. If we are not successful in our hedging activities, or if we are unable to price our products to cover increased costs, then commodity and other input price volatility or increases could materially and adversely affect our financial condition and operating results.

Deterministic checks computed from the same filing (10-K filed 2018-02-16; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based on that evaluation, the Chief Executive Officer and Chief Financial Officer concluded that our disclosure controls and procedures, as of December 30, 2017, were effective and provided reasonable assurance that the information required to be disclosed by us in reports filed or submitted under t …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 0.99 (Beneish 1999 manipulator mean 1.607) [2017-01-01..2017-12-30 vs 2016-01-04..2016-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 1.209 (Beneish 1999 manipulator mean 1.465) [AR at 2017-12-30 vs 2016-12-31]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 0.978 (Beneish 1999 manipulator mean 1.193) [2017-01-01..2017-12-30 vs 2016-01-04..2016-12-31]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = 0.0584 [inventory at 2017-12-30 vs 2016-12-31].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=10,999,000,000, operating_cash_flow=527,000,000, ocf_minus_ni=-10,472,000,000 [2017-01-01..2017-12-30]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = 0.0871 (Beneish 1999 manipulator mean 0.031) [2017-01-01..2017-12-30; assets at 2017-12-30]  [FLAG].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=-0.9873, t-1=0.2749 [2017-01-01..2017-12-30 vs 2016-01-04..2016-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$6.8 billion, concept=SalesRevenueGoodsNet; amount=$6.1 billion, concept=OperatingIncomeLoss, unmatched=none.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=mixed, xbrl=down  [no flag].
```

###  ex_case_khc_aaer4248_t2

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed 2018-02-16; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | MD&A]
• | United States Segment Adjusted EBITDA growth was primarily driven by savings from the Integration Program and favorable pricing net of key commodity costs, partially offset by volume/mix declines and the impact of a 53rd week of shipments (approximately 1.5 pp) in the prior period.

Deterministic checks computed from the same filing (10-K filed 2018-02-16; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based on that evaluation, the Chief Executive Officer and Chief Financial Officer concluded that our disclosure controls and procedures, as of December 30, 2017, were effective and provided reasonable assurance that the information required to be disclosed by us in reports filed or submitted under t …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 0.99 (Beneish 1999 manipulator mean 1.607) [2017-01-01..2017-12-30 vs 2016-01-04..2016-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 1.209 (Beneish 1999 manipulator mean 1.465) [AR at 2017-12-30 vs 2016-12-31]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 0.978 (Beneish 1999 manipulator mean 1.193) [2017-01-01..2017-12-30 vs 2016-01-04..2016-12-31]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = 0.0584 [inventory at 2017-12-30 vs 2016-12-31].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=10,999,000,000, operating_cash_flow=527,000,000, ocf_minus_ni=-10,472,000,000 [2017-01-01..2017-12-30]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = 0.0871 (Beneish 1999 manipulator mean 0.031) [2017-01-01..2017-12-30; assets at 2017-12-30]  [FLAG].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=-0.9873, t-1=0.2749 [2017-01-01..2017-12-30 vs 2016-01-04..2016-12-31].
```

###  ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed 2022-02-17; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | MD&A]
Net sales increased 6.5% to $1.7 billion in 2021 compared to $1.6 billion in 2020, including the favorable impact of foreign currency (7.0 pp) and the unfavorable impact of divestitures (0.1 pp). Organic Net Sales decreased 0.4% to $1.6 billion in 2021 compared to $1.6 billion in 2020, due to unfavorable volume/mix (3.3 pp), which more than offset higher pricing (2.9 pp). Unfavorable volume/mix was primarily due to extraordinary COVID-19-related retail takeaway in the prior year period, which more than offset higher foodservice sales in the current year period.

[C2 | Risk factors]
In 2021, we experienced higher than expected commodity costs and supply chain costs, including logistics, procurement, and manufacturing costs, largely due to inflationary pressures. We expect this cost inflation to remain elevated through at least 2022. Although we take measures to mitigate the impact of this inflation through pricing actions and efficiency gains, if these measures are not effective our financial condition, operating results, and cash flows could be materially adversely affected.

Deterministic checks computed from the same filing (10-K filed 2022-02-17; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based on that evaluation, our Chief Executive Officer and Chief Financial Officer concluded that our disclosure controls and procedures, as of December 25, 2021, were effective and provided reasonable assurance that the information required to be disclosed in the reports that we file or submit under …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 0.995 (Beneish 1999 manipulator mean 1.607) [2020-12-27..2021-12-25 vs 2019-12-29..2020-12-26]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 0.954 (Beneish 1999 manipulator mean 1.465) [AR at 2021-12-25 vs 2020-12-26]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 1.051 (Beneish 1999 manipulator mean 1.193) [2020-12-27..2021-12-25 vs 2019-12-29..2020-12-26]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = -0.0104 [inventory at 2021-12-25 vs 2020-12-26].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=1,012,000,000, operating_cash_flow=5,364,000,000, ocf_minus_ni=4,352,000,000 [2020-12-27..2021-12-25]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.0466 (Beneish 1999 manipulator mean 0.031) [2020-12-27..2021-12-25; assets at 2021-12-25]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.4005, t-1=0.6495 [2020-12-27..2021-12-25 vs 2019-12-29..2020-12-26].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$5.2 billion, concept=SellingGeneralAndAdministrativeExpense, unmatched=amount=$5.6 billion.
```

###  ex_case_khc_aaer4248_x_t2_ebitda_fy2017

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed 2018-02-16; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Financial statements and notes]
We recognize revenues when title and risk of loss pass to our customers. We record revenues net of consumer incentives and trade promotions and include all shipping and handling charges billed to customers. We also record provisions for estimated product returns and customer allowances as reductions to revenues within the same period that the revenue is recognized. We base these estimates principally on historical and current period experience factors.

[C2 | MD&A]
• | Canada Segment Adjusted EBITDA decreased primarily due to a decline in Organic Net Sales, partially offset by Integration Program savings, lower overhead costs in the current period, and the favorable impact of foreign currency (1.7 pp).

[C3 | Risk factors]
Continued volatility or sustained increases in the prices of commodities and other supplies we purchase could increase the costs of our products, and our profitability could suffer. Moreover, increases in the prices of our products to cover these increased costs may result in lower sales volumes. If we are not successful in our hedging activities, or if we are unable to price our products to cover increased costs, then commodity and other input price volatility or increases could materially and adversely affect our financial condition and operating results.

Deterministic checks computed from the same filing (10-K filed 2018-02-16; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based on that evaluation, the Chief Executive Officer and Chief Financial Officer concluded that our disclosure controls and procedures, as of December 30, 2017, were effective and provided reasonable assurance that the information required to be disclosed by us in reports filed or submitted under t …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 0.99 (Beneish 1999 manipulator mean 1.607) [2017-01-01..2017-12-30 vs 2016-01-04..2016-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 1.209 (Beneish 1999 manipulator mean 1.465) [AR at 2017-12-30 vs 2016-12-31]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 0.978 (Beneish 1999 manipulator mean 1.193) [2017-01-01..2017-12-30 vs 2016-01-04..2016-12-31]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = 0.0584 [inventory at 2017-12-30 vs 2016-12-31].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=10,999,000,000, operating_cash_flow=527,000,000, ocf_minus_ni=-10,472,000,000 [2017-01-01..2017-12-30]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = 0.0871 (Beneish 1999 manipulator mean 0.031) [2017-01-01..2017-12-30; assets at 2017-12-30]  [FLAG].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=-0.9873, t-1=0.2749 [2017-01-01..2017-12-30 vs 2016-01-04..2016-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=none, unmatched=amount=$7.9 billion.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=mixed, xbrl=down  [no flag].
```

###  ex_case_l3techno_aaer3844_b3_t2b_l3_2013_c12_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_l3techno_aaer3844_b3_t2b_l3_2013_c12_pos

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | MD&A]
Sales from services increased primarily due to sales growth primarily from airborne ISR logistics support and fleet management services, networked communications systems and Sensor Systems. These increases were partially offset by lower sales
primarily due to: (1) less demand from the USSOCOM IT support services due to our previous single-award contract converting to several multiple-award contracts, (2) a decline in IT support services for select non-DoD U.S. Government
agencies and (3) lower demand for intelligence support services due to the drawdown of U.S. military forces from Iraq. See the reportable segment results for additional discussion of our segment sales trends.

[C2 | Risk factors]
In addition, the FY 2013 DoD budget reduced contractor
support services and consolidation of enterprise IT systems as part of an effort to achieve another $60 billion of efficiency savings over the five fiscal years FY 2013 through FY 2017. This initiative primarily affects our businesses within the
National Security Solutions reportable segment and could result in the loss of certain of our existing contracts (revenue arrangements) depending on how the DoD implements this initiative.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based upon that evaluation, our Chairman, President and Chief Executive Officer, and our Senior Vice President and Chief Financial Officer concluded that, as of December 31, 2013, the design and operation of our disclosure controls and procedures were effective to accomplish their objectives at the …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 0.961 (Beneish 1999 manipulator mean 1.607) [2013-01-01..2013-12-31 vs 2012-01-01..2012-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 1.091 (Beneish 1999 manipulator mean 1.465) [AR at 2013-12-31 vs 2012-12-31]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 1.032 (Beneish 1999 manipulator mean 1.193) [2013-01-01..2013-12-31 vs 2012-01-01..2012-12-31]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = 0.0421 [inventory at 2013-12-31 vs 2012-12-31].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=778,000,000, operating_cash_flow=1,263,000,000, ocf_minus_ni=485,000,000 [2013-01-01..2013-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.0346 (Beneish 1999 manipulator mean 0.031) [2013-01-01..2013-12-31; assets at 2013-12-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.2819, t-1=0.3219 [2013-01-01..2013-12-31 vs 2012-01-01..2012-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$40 million, concept=FiniteLivedIntangibleAssetsAmortizationExpenseYearTwo, unmatched=none.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=mixed, xbrl=down  [no flag].
```

###  ex_case_latchinc_aaer4604_b3_t2new_latch_revenue_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_latchinc_aaer4604_b3_t2new_latch_revenue_pos

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Financial statements and notes]
(1)Exclusive of depreciation and amortization shown in operating expenses below.

[C2 | Financial statements and notes]
Consolidated Statements of Redeemable Convertible Preferred Stock and Stockholders’ Equity (Deficit)

[C3 | MD&A]
We currently generate revenue from three sources: (1) hardware devices that are both Latch-built (“first-party”) and partner-built (“third-party”), (2) professional services related to the hardware devices and (3) software products used by property managers via Web or mobile and by residents via mobile.

[C4 | Risk factors]
Our revenue, results of operations and cash flows depend on the overall demand for our software, services and products. Negative conditions in the general economy both in the United States and abroad, including conditions resulting from the COVID-19 pandemic, changes in gross domestic product growth, financial and credit market fluctuations, construction slowdowns, energy costs, international trade relations and other geopolitical issues, the availability and cost of credit and the

[C5 | Controls and procedures]
Our management, with the participation of our Chief Executive Officer and Chief Financial Officer, has evaluated the effectiveness of our disclosure controls and procedures (as such term is defined in Rules 13a-15(e) and 15d-15(e) under the Exchange Act) as of the end of the period covered by this Report. In making this evaluation, management considered the material weaknesses in our internal controls over financial reporting described above. Based on such evaluation, our Chief Executive Officer and Chief Financial Officer have concluded that, as of the end of such period, our disclosure controls and procedures were not effective.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = not_effective  [FLAG]. Evidence: "Based on such evaluation, our Chief Executive Officer and Chief Financial Officer have concluded that, as of the end of such period, our disclosure controls and procedures were not effective."
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 3. Evidence: "Noncompliance with applicable regulations or requirements could subject us to whistleblower complaints, investigations, sanctions, settlements, mandatory product recalls, enforcement actions, disgorgement of profits, fines, damages, civil and criminal penalties or injunctions, suspension or debarmen …"
- SGI: Sales growth index (revenue_t / revenue_t-1) = 2.29 (Beneish 1999 manipulator mean 1.607) [2021-01-01..2021-12-31 vs 2020-01-01..2020-12-31]  [FLAG].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 1.361 (Beneish 1999 manipulator mean 1.465) [AR at 2021-12-31 vs 2020-12-31]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = -0.8894 [inventory at 2021-12-31 vs 2020-12-31].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=-166,319,000, operating_cash_flow=-105,860,000, ocf_minus_ni=60,459,000 [2021-01-01..2021-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.1337 (Beneish 1999 manipulator mean 0.031) [2021-01-01..2021-12-31; assets at 2021-12-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=-0.0003, t-1=-0.0001 [2021-01-01..2021-12-31 vs 2020-01-01..2020-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=none, unmatched=amount=$23.3 million; amount=$18.9 million; amount=$4.4 million.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=up  [no flag].
```

###  ex_case_lordstow_aaer4490_b3_t2b_lordstown_2020_preorders_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_lordstow_aaer4490_b3_t2b_lordstown_2020_preorders_pos

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_marvellt_aaer4076_b3_t2new_marvell_pull_ins_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_marvellt_aaer4076_b3_t2new_marvell_pull_ins_pos

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Financial statements and notes]
The Company recognizes revenue when there is persuasive evidence of an arrangement, delivery has occurred, the fee is fixed or
determinable, and collection is reasonably assured.

[C2 | Financial statements and notes]
customers, net of accruals for estimated sales returns and rebates. However, some of the Company’s sales are made through distributors under agreements allowing for price protection, shipped from stock pricing adjustment rights, and limited
rights of stock rotation on products unsold by the distributors. Although title passes to the distributor upon shipment terms

[C3 | MD&A]
In addition, revenue for SSD controllers
increased significantly compared to the prior year, as these products continued to gain traction and popularity. We experienced growth in revenue for our mobile and wireless products in the second half of fiscal 2014 due to successful launches of
our new multi-core 3G mobile devices with key OEM’s into mobile handsets and tablets. In addition, we saw increased demand for our wireless products driven by the holiday ramp up of new gaming platforms at two of our customers and the launch of
new programs such as the Google Chromecast.

[C4 | Risk factors]
In that event, we may be unable to meet competitive challenges or exploit potential market opportunities, and our current or future business could be
materially and adversely affected. Conversely, if we expand our operations and workforce too rapidly in anticipation of increased demand for our products, and such demand does not materialize at the pace at which we expected, the rate of increase in
our costs and operating expenses may exceed the rate of increase in our revenue, which would adversely affect our results of operations.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based on this evaluation, our principal executive officer and principal financial officer concluded that, as of January 31, 2015, our disclosure controls and procedures were effective."
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 5. Evidence: "As a result of stock price volatility, we may be subject to securities class action litigation."
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.089 (Beneish 1999 manipulator mean 1.607) [2014-02-02..2015-01-31 vs 2013-02-03..2014-02-01]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 0.852 (Beneish 1999 manipulator mean 1.465) [AR at 2015-01-31 vs 2014-02-01]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 1.124 (Beneish 1999 manipulator mean 1.193) [2014-02-02..2015-01-31 vs 2013-02-03..2014-02-01]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = -0.203 [inventory at 2015-01-31 vs 2014-02-01].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=435,346,000, operating_cash_flow=728,936,000, ocf_minus_ni=293,590,000 [2014-02-02..2015-01-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.0499 (Beneish 1999 manipulator mean 0.031) [2014-02-02..2015-01-31; assets at 2015-01-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=-0.0074, t-1=-0.0296 [2014-02-02..2015-01-31 vs 2013-02-03..2014-02-01].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$3.7 billion, concept=Revenues; amount=$3.4 billion, concept=Revenues, unmatched=none.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=up  [no flag].
```

###  ex_case_mat_aaer4355_t1

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-Q filed 2017-10-26; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | MD&A]
The 36-month cumulative U.S. loss from operations is considered strong negative evidence and outweighs other positive subjective evidence, such as projections of future income. As a result, in the third quarter Mattel established a valuation allowance on its U.S. federal and state deferred tax assets. This results in a discrete non-cash charge to the quarter of $561.9 million for the balance of these net deferred tax assets as of December 31, 2016. Further, Mattel has provided zero tax benefit in the year-to-date tax expense for items such as the year-to-date U.S. operating loss and other effects occurring in the current year.

Deterministic checks computed from the same filing (10-Q filed 2017-10-26; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Euteneuer, Mattel’s principal financial officer, concluded that these disclosure controls and procedures were effective as of September 30, 2017."
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 0.903 (Beneish 1999 manipulator mean 1.607) [2017-01-01..2017-09-30 vs 2016-01-01..2016-09-30]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 1.091 (Beneish 1999 manipulator mean 1.465) [AR at 2017-09-30 vs 2016-09-30]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 1.153 (Beneish 1999 manipulator mean 1.193) [2017-01-01..2017-09-30 vs 2016-01-01..2016-09-30]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = 0.1842 [inventory at 2017-09-30 vs 2016-09-30].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=-772,553,000, operating_cash_flow=-740,070,000, ocf_minus_ni=32,483,000 [2017-01-01..2017-09-30]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.0052 [2017-01-01..2017-09-30; assets at 2017-09-30 (interim period: not compared with the annual threshold)].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=-3.885, t-1=0.1559 [2017-01-01..2017-09-30 vs 2016-01-01..2016-09-30].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$664.5 million, concept=IncomeTaxExpenseBenefit; amount=$57.8 million, concept=IncomeTaxExpenseBenefit; amount=$561.5 million, concept=DeferredTaxAssetsValuationAllowance; amount=$561.9 million, concept=DeferredTaxAssetsValuationAllowance; amount=$9.0 million, concept=OciBeforeReclassificationsNetOfTaxAttributableToParent, unmatched=none.
```

###  ex_case_mat_aaer4355_t1_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-Q filed 2017-10-26; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Financial statements and notes]
Segment assets are comprised of accounts receivable and inventories, net of applicable reserves and allowances.

[C2 | Financial statements and notes]
Early application is permitted after December 15, 2016. In March 2016, the FASB issued ASU 2016-08, Principal versus Agent Considerations (Reporting Revenue Gross versus Net), which clarifies the implementation guidance on principal versus agent considerations, and ASU 2016-10, Identifying Performance Obligations and Licensing, which clarifies the identification of performance obligations and the licensing implementation guidance.

[C3 | MD&A]
Cost of sales decreased 6% in the third quarter of 2017, as compared to a 21% decrease in net sales, primarily due to lower product and other costs, partially offset by higher freight and logistics expenses. Gross margin in the third quarter of 2017 decreased due to an unfavorable impact from Toys “R” Us filing for bankruptcy, higher freight and logistics expenses, and unfavorable product mix. As a result of the Toys “R” Us net sales reversal, gross margin includes the cost of sales for the inventory sold, but excludes the corresponding net sales.

Deterministic checks computed from the same filing (10-Q filed 2017-10-26; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Euteneuer, Mattel’s principal financial officer, concluded that these disclosure controls and procedures were effective as of September 30, 2017."
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 0.903 (Beneish 1999 manipulator mean 1.607) [2017-01-01..2017-09-30 vs 2016-01-01..2016-09-30]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 1.091 (Beneish 1999 manipulator mean 1.465) [AR at 2017-09-30 vs 2016-09-30]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 1.153 (Beneish 1999 manipulator mean 1.193) [2017-01-01..2017-09-30 vs 2016-01-01..2016-09-30]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = 0.1842 [inventory at 2017-09-30 vs 2016-09-30].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=-772,553,000, operating_cash_flow=-740,070,000, ocf_minus_ni=32,483,000 [2017-01-01..2017-09-30]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.0052 [2017-01-01..2017-09-30; assets at 2017-09-30 (interim period: not compared with the annual threshold)].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=-3.885, t-1=0.1559 [2017-01-01..2017-09-30 vs 2016-01-01..2016-09-30].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$1.56 billion, concept=SalesRevenueNet; amount=$1.80 billion, concept=SalesRevenueNet; amount=$43 million, concept=NetCashProvidedByUsedInFinancingActivities, unmatched=none.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=down, xbrl=down  [no flag].
```

###  ex_case_mat_aaer4355_t2

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-Q filed 2017-10-26; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | MD&A]
Mattel’s provision for income taxes was $664.5 million and $57.8 million in the third quarter of 2017 and 2016, respectively. Mattel recognized net discrete tax expense of $561.5 million in the third quarter of 2017 primarily related to a non-cash charge of $561.9 million resulting from the establishment of a valuation allowance on deferred tax assets that will likely not be realized and net discrete tax benefits of $9.0 million in the third quarter of 2016 primarily related to reassessments of prior years’ tax liabilities based on the status of audits and tax filings in various jurisdictions around the world.

Deterministic checks computed from the same filing (10-Q filed 2017-10-26; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Euteneuer, Mattel’s principal financial officer, concluded that these disclosure controls and procedures were effective as of September 30, 2017."
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 0.903 (Beneish 1999 manipulator mean 1.607) [2017-01-01..2017-09-30 vs 2016-01-01..2016-09-30]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 1.091 (Beneish 1999 manipulator mean 1.465) [AR at 2017-09-30 vs 2016-09-30]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 1.153 (Beneish 1999 manipulator mean 1.193) [2017-01-01..2017-09-30 vs 2016-01-01..2016-09-30]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = 0.1842 [inventory at 2017-09-30 vs 2016-09-30].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=-772,553,000, operating_cash_flow=-740,070,000, ocf_minus_ni=32,483,000 [2017-01-01..2017-09-30]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.0052 [2017-01-01..2017-09-30; assets at 2017-09-30 (interim period: not compared with the annual threshold)].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=-3.885, t-1=0.1559 [2017-01-01..2017-09-30 vs 2016-01-01..2016-09-30].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$561.9 million, concept=DeferredTaxAssetsValuationAllowance, unmatched=none.
```

###  ex_case_maxwellt_aaer3932_b3_t1_mxwl_01

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Financial statements and notes]
Revenue is derived primarily from the sale of manufactured products directly to customers. Product revenue is recognized, according to the
guidelines of the Securities and Exchange Commission (“SEC”) Staff Accounting Bulletin (“SAB”) Numbers 101, Revenue Recognition in Financial Statements, and 104, Revenue Recognition, when all of the following
criteria are met: (1) persuasive evidence of an arrangement exists (upon contract signing or receipt of an authorized purchase order from a customer); (2) title passes to the customer at either shipment from the Company’s facilities
or receipt at the customer facility, depending on shipping terms; (3) customer payment is deemed fixed or determinable …

[C2 | Financial statements and notes]
Inventory when written down to market value establishes a new cost basis and its value is not
subsequently increased based upon changes in underlying facts and circumstances. The Company makes adjustments to reduce the cost of inventory to its net realizable value, if required, for estimated excess or obsolete inventories. Factors
influencing these adjustments include inventories on-hand compared to historical and estimated future sales for existing and new products and assumptions about the likelihood of obsolescence. Unabsorbed and underabsorbed costs are treated as expense
in the period incurred.

[C3 | MD&A]
In 2010, net loss decreased $16.9 million, or 74%,
compared with the prior year. Net loss reported for 2010 was $6.1 million, or $0.23 per share, while net loss was $22.9 million, or $0.94 per share, in 2009. The decrease in net loss was driven primarily by an increase in revenues combined with
improvements in gross profit and

[C4 | Risk factors]
which would adversely affect the U.S. dollar value of our foreign currency denominated sales and earnings. Conversely, a strengthening of foreign currencies, while generally beneficial to our
foreign currency-denominated sales and earnings, could cause us to realize a reduction in our overall gross margin as the U.S. dollar value of our foreign currency-denominated expenses increases.

[C5 | Legal proceedings]
As a result of being a publicly traded company in the U.S., we are subject to the U.S. Foreign Corrupt Practices Act (“FCPA”),
which prohibits companies from making improper payments to foreign officials for the purpose of obtaining or keeping business. Beginning in 2009, we conducted an internal review into payments made to our former independent sales agent in China with
respect to sales of our high voltage capacitor products produced by our Swiss subsidiary. In January 2011, we reached settlements with the SEC and the U.S.

[C6 | Controls and procedures]
Those standards
require that we plan and perform the audit to obtain reasonable assurance about whether effective internal control over financial reporting was maintained in all material respects. Our audit included obtaining an understanding of internal control
over financial reporting, assessing the risk that a material weakness exists, and testing and evaluating the design and operating effectiveness of internal control based on the assessed risk. Our audit also included performing such other procedures
as we considered necessary in the circumstances. We believe that our audit provides a reasonable basis for our opinion.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based on this evaluation, our Principal Executive Officer and Principal Financial Officer concluded that our disclosure controls and procedures were effective as of the end of the period covered by this Annual Report on Form 10-K."
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 8. Evidence: "Department of Justice (“DOJ”) with respect to charges asserted by the SEC and DOJ relating to the anti-bribery, books and records, internal controls, and disclosure provisions of the FCPA and other securities law violations."
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.291 (Beneish 1999 manipulator mean 1.607) [2011-01-01..2011-12-31 vs 2010-01-01..2010-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 1.031 (Beneish 1999 manipulator mean 1.465) [AR at 2011-12-31 vs 2010-12-31]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 0.975 (Beneish 1999 manipulator mean 1.193) [2011-01-01..2011-12-31 vs 2010-01-01..2010-12-31]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = 0.121 [inventory at 2011-12-31 vs 2010-12-31].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=849,000, operating_cash_flow=-5,101,000, ocf_minus_ni=-5,950,000 [2011-01-01..2011-12-31]  [FLAG].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = 0.0379 (Beneish 1999 manipulator mean 0.031) [2011-01-01..2011-12-31; assets at 2011-12-31]  [FLAG].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.6861, t-1=-0.3686 [2011-01-01..2011-12-31 vs 2010-01-01..2010-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$1.8 million, concept=OperatingIncomeLoss; amount=$6.5 million, concept=OperatingIncomeLoss, unmatched=none.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=up  [no flag].
```

###  ex_case_maxwellt_aaer3932_b3_t2b_maxwell_2012_q3_receivables_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_maxwellt_aaer3932_b3_t2b_maxwell_2012_q3_receivables_pos

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-Q filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Financial statements and notes]
Unless the context otherwise requires, all references to
“Maxwell” and “the Company” refer to Maxwell Technologies, Inc. and its subsidiaries; all references to “Maxwell SA” refer to the Company’s Swiss subsidiary, Maxwell Technologies, SA.

[C2 | Financial statements and notes]
Until the conversion of the remaining principal balance in February 2011, the principal balance was convertible by the
holder at any time into common shares. In addition, after eighteen months from the issue date, the Company could have required that a specified amount of the principal of the Debentures be converted if certain conditions were satisfied for a period
of 20 consecutive trading days. The Company accounted for the conversion options in the Debentures as derivative liabilities in accordance with the Derivatives and Hedging Topic of the FASB ASC. The discount at the issuance date of $9.2

[C3 | MD&A]
Selling, general and administrative expenses were 16% of revenue for the third quarter of 2012, down from 23% in the same
quarter one year ago, while total expenses decreased by $2.3 million, or 24%. The decrease in absolute dollars was primarily driven by a $1.1 million decrease in bonus expense, which was primarily due to the reversal of previously accrued bonus
compensation related to the 2012 bonus program as the related financial targets will not likely be achieved, as well as no bonus expense having been recorded for the third quarter of 2012.

Deterministic checks computed from the same filing (10-Q filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based on this evaluation, our Principal Executive Officer and Principal Financial Officer concluded that our disclosure controls and procedures were effective as of the end of the period covered by this Quarterly Report on Form 10-Q."
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.08 (Beneish 1999 manipulator mean 1.607) [2012-01-01..2012-09-30 vs 2011-01-01..2011-09-30]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 0.963 (Beneish 1999 manipulator mean 1.193) [2012-01-01..2012-09-30 vs 2011-01-01..2011-09-30]  [no flag].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=8,565,000, operating_cash_flow=-11,593,000, ocf_minus_ni=-20,158,000 [2012-01-01..2012-09-30]  [FLAG].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = 0.1144 [2012-01-01..2012-09-30; assets at 2012-09-30 (interim period: not compared with the annual threshold)].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.1818, t-1=2.452 [2012-01-01..2012-09-30 vs 2011-01-01..2011-09-30].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$11.6 million, concept=NetCashProvidedByUsedInOperatingActivities; amount=$16.7 million, concept=IncreaseDecreaseInAccountsAndOtherReceivables; amount=$5.1 million, concept=Depreciation; amount=$6.8 million, concept=NetCashProvidedByUsedInOperatingActivities, unmatched=amount=$6.0 million; amount=$6.7 million.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=up  [no flag].
```

###  ex_case_ocwenfin_aaer3733_b3_t2b_ocwen_2013_hlss_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_ocwenfin_aaer3733_b3_t2b_ocwen_2013_hlss_pos

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | MD&A]
Investing activities also includes cash outflows in connection with our reverse mortgage securitizations of $609.6 million accounted for as secured financings. The related securitization liabilities and portion of the proceeds from the sales to HLSS to repay match funded liabilities and required prepayments of the SSTL are discussed below in financing activities.

[C2 | Risk factors]
Certain of our match funded advance facilities have provisions that limit new borrowings if average foreclosure timelines extend beyond a certain time period. As a result, an increase in foreclosure timelines could further increase the amount of servicing advances that we need to fund with our own capital. Such increases in foreclosure timelines could increase our interest expense, delay the collection of servicing fee revenue until the foreclosure has been resolved and, therefore, reduce the cash that we have available to pay our operating expenses.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based on such evaluation, our Chief Executive Officer and Chief Financial Officer have concluded that, as of the end of such period, our disclosure controls and procedures are effective."
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 4. Evidence: "Our failure to comply with applicable federal, state and local consumer protection laws could lead to: • | loss of our licenses and approvals to engage in our servicing and lending businesses • | damage to our reputation in the industry • | governmental investigations and enforcement actions • | adm …"
- SGI: Sales growth index (revenue_t / revenue_t-1) = 2.412 (Beneish 1999 manipulator mean 1.607) [2013-01-01..2013-12-31 vs 2012-01-01..2012-12-31]  [FLAG].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=294,149,000, operating_cash_flow=867,163,000, ocf_minus_ni=573,014,000 [2013-01-01..2013-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.0728 (Beneish 1999 manipulator mean 0.031) [2013-01-01..2013-12-31; assets at 2013-12-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.1225, t-1=0.2974 [2013-01-01..2013-12-31 vs 2012-01-01..2012-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$92.0 million, concept=FairValueMeasurementWithUnobservableInputsReconciliationRecurringBasisLiabilityPurchasesSalesIssuancesSettlements, unmatched=amount=$245.8 million; amount=$54.7 million; amount=$512.9 million.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=up  [no flag].
```

###  ex_case_overseas_aaer3855_b3_t2a_osg_fy2011_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_overseas_aaer3855_b3_t2a_osg_fy2011_pos

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Financial statements and notes]
Substantially all of the above foreign income resulted from the
operations of companies that were not subject to income taxes in their countries of incorporation.

[C2 | MD&A]
Each quarter, management evaluates the realizability of the deferred tax assets and assesses the need for a valuation allowance.
Any increase in the valuation allowance against deferred tax assets will result in additional income tax expense in the Company’s
statement of operations. During 2008, the Company established a valuation allowance of $48,031 against the deferred tax assets
resulting from the write-down of vessels in the fourth quarter of 2008 and from net operating loss carryforwards arising in 2008.

[C3 | Risk factors]
As a result of changes made by the 2004 Act, the Company does not include in its U.S tax return on a current
basis the unrepatriated shipping income earned by its international flag vessels, which in recent years represented substantially
all of the Company’s pre-tax income. These changes in the 2004 Act were made to make U.S. controlled shipping companies competitive
with foreign-controlled shipping companies, which are generally incorporated in jurisdictions in which they either do not pay income
taxes or pay minimal income taxes.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based on that evaluation, the Company’s management, including the CEO and CFO, concluded that the Company’s current disclosure controls and procedures are effective to ensure that information required to be disclosed by the Company in the reports the Company files or submits under the Exchange Act i …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.004 (Beneish 1999 manipulator mean 1.607) [2011-01-01..2011-12-31 vs 2010-01-01..2010-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 1.042 (Beneish 1999 manipulator mean 1.465) [AR at 2011-12-31 vs 2010-12-31]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = 0.2818 [inventory at 2011-12-31 vs 2010-12-31].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=-192,916,000, operating_cash_flow=-61,061,000, ocf_minus_ni=131,855,000 [2011-01-01..2011-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.0327 (Beneish 1999 manipulator mean 0.031) [2011-01-01..2011-12-31; assets at 2011-12-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.0251, t-1=0.0526 [2011-01-01..2011-12-31 vs 2010-01-01..2010-12-31].
```

###  ex_case_pareteum_aaer4247_b3_t1_pare_01

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Financial statements and notes]
Revenue primarily represents amounts earned
for our mobile and security solutions. Our mobile and security solutions are hosted software where the customer does not take possession
of the software and are therefore accounted for as subscriptions. We also offer customer support and professional services related
to implementing and supporting our suite of applications. Revenues generally are recognized net of any taxes collected from customers
and subsequently remitted to governmental authorities.

[C2 | Financial statements and notes]
for our mobile and security solutions. Our mobile and security solutions are hosted software where the customer does not take possession
of the software and are therefore accounted for as subscriptions. We also offer customer support and professional services related
to implementing and supporting our suite of applications. Revenues generally are recognized net of any taxes collected from customers
and subsequently remitted to governmental authorities.

[C3 | MD&A]
Cost of revenues for the twelve-month
period ended December 31, 2018 was $10,329,646, an increase of $6,646,037 or 180%, compared to $3,683,609 for the twelve-month
period ended December 31, 2017, this mainly due to the 139% increase in revenue and lower gross margin on revenue generated by
Artilium.

[C4 | Risk factors]
For the year ended December 31, 2018, we
had one significant customer which accounted for 40% of our revenue. Although no other customer accounted for greater than 10%
of our net sales during this period, other customers may account for more than 10% of our net sales in future periods. The loss,
or reduction in services to, this significant customer or other discontinuation of their relationship with us for any reason, or
if this significant customer reduces or postpones purchases that we expect to receive, it could have an adverse impact on our business,
results of operations and financial condition.

[C5 | Controls and procedures]
Based on that evaluation, our management
concluded that because of material weaknesses in its internal control over financial reporting, as further described below, our
disclosure controls and procedures were not effective as of December 31, 2018.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = not_effective  [FLAG]. Evidence: "Based on that evaluation, our management concluded that because of material weaknesses in its internal control over financial reporting, as further described below, our disclosure controls and procedures were not effective as of December 31, 2018."
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 2.394 (Beneish 1999 manipulator mean 1.607) [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31]  [FLAG].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 3.117 (Beneish 1999 manipulator mean 1.465) [AR at 2018-12-31 vs 2017-12-31]  [FLAG].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 1.068 (Beneish 1999 manipulator mean 1.193) [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31]  [no flag].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=-12,974,650, operating_cash_flow=-7,661,739, ocf_minus_ni=5,312,911 [2018-01-01..2018-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.033 (Beneish 1999 manipulator mean 0.031) [2018-01-01..2018-12-31; assets at 2018-12-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.011, t-1=-0.0087 [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$32,435,736, concept=Revenues; amount=$13,547,507, concept=Revenues, unmatched=amount=$11,380,870; amount=$5,171,680.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=up  [no flag].
```

###  ex_case_pareteum_aaer4247_b3_t2b_pareteum_2018_revenue_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_pareteum_aaer4247_b3_t2b_pareteum_2018_revenue_pos

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Financial statements and notes]
Revenue primarily represents amounts earned
for our mobile and security solutions. Our mobile and security solutions are hosted software where the customer does not take possession
of the software and are therefore accounted for as subscriptions. We also offer customer support and professional services related
to implementing and supporting our suite of applications. Revenues generally are recognized net of any taxes collected from customers
and subsequently remitted to governmental authorities.

[C2 | Financial statements and notes]
for our mobile and security solutions. Our mobile and security solutions are hosted software where the customer does not take possession
of the software and are therefore accounted for as subscriptions. We also offer customer support and professional services related
to implementing and supporting our suite of applications. Revenues generally are recognized net of any taxes collected from customers
and subsequently remitted to governmental authorities.

[C3 | MD&A]
Cost of revenues for the twelve-month
period ended December 31, 2018 was $10,329,646, an increase of $6,646,037 or 180%, compared to $3,683,609 for the twelve-month
period ended December 31, 2017, this mainly due to the 139% increase in revenue and lower gross margin on revenue generated by
Artilium.

[C4 | Risk factors]
For the year ended December 31, 2018, we
had one significant customer which accounted for 40% of our revenue. Although no other customer accounted for greater than 10%
of our net sales during this period, other customers may account for more than 10% of our net sales in future periods. The loss,
or reduction in services to, this significant customer or other discontinuation of their relationship with us for any reason, or
if this significant customer reduces or postpones purchases that we expect to receive, it could have an adverse impact on our business,
results of operations and financial condition.

[C5 | Controls and procedures]
Based on that evaluation, our management
concluded that because of material weaknesses in its internal control over financial reporting, as further described below, our
disclosure controls and procedures were not effective as of December 31, 2018.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = not_effective  [FLAG]. Evidence: "Based on that evaluation, our management concluded that because of material weaknesses in its internal control over financial reporting, as further described below, our disclosure controls and procedures were not effective as of December 31, 2018."
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 2.394 (Beneish 1999 manipulator mean 1.607) [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31]  [FLAG].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 3.117 (Beneish 1999 manipulator mean 1.465) [AR at 2018-12-31 vs 2017-12-31]  [FLAG].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 1.068 (Beneish 1999 manipulator mean 1.193) [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31]  [no flag].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=-12,974,650, operating_cash_flow=-7,661,739, ocf_minus_ni=5,312,911 [2018-01-01..2018-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.033 (Beneish 1999 manipulator mean 0.031) [2018-01-01..2018-12-31; assets at 2018-12-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.011, t-1=-0.0087 [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$32,435,736, concept=Revenues; amount=$13,547,507, concept=Revenues, unmatched=amount=$11,380,870; amount=$5,171,680.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=up  [no flag].
```

###  ex_case_parknati_aaer3804_b3_t2b_park_2010_vision_reserve_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_parknati_aaer3804_b3_t2b_park_2010_vision_reserve_pos

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Same filing (item not identified)]
In 2009, year-end loan balances increased by $149 million or 3.3%. Park’s Ohio-based subsidiaries increased loans by $162 million or 4.3% during 2009. Vision Bank had a small decline in loans of $13 million or 1.9% in 2009.

[C2 | Same filing (item not identified)]
In 2008, year-end loan balances increased by $267 million or 6.3%. During the fourth quarter of 2008, Park’s Ohio-based banking divisions sold $31 million of unsecured credit card balances. Exclusive of the sale of the credit card balances, year-end loan balances grew by $298 million or 7.0%. At Vision Bank, year-end loan balances increased by $51 million or 8.0% during 2008 to $690 million. Park’s Ohio-based subsidiaries increased loans by $216 million or 6.0% during 2008. Excluding the sale of the credit card balances, Park’s Ohio-based subsidiaries increased loans by $247 million or 6.9% in 2008.

[C3 | Same filing (item not identified)]
Year-end loan balances increased by $92 million or 2.0% in 2010 compared to 2009. Park’s Ohio-based subsidiaries increased loans by $129 million or 3.2% during 2010. Vision Bank had a decline in loans of $37 million or 5.4% during 2010.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: partial - no current/prior revenue pair (e.g. bank)):
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=74,217,000, operating_cash_flow=126,134,000, ocf_minus_ni=51,917,000 [2010-01-01..2010-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.0071 (Beneish 1999 manipulator mean 0.031) [2010-01-01..2010-12-31; assets at 2010-12-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.2543, t-1=0.2362 [2010-01-01..2010-12-31 vs 2009-01-01..2009-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$64.9 million, concept=ProvisionForLoanAndLeaseLosses; amount=$68.8 million, concept=OtherInvestmentsAndSecuritiesAtCost; amount=$70.5 million, concept=ProvisionForLoanAndLeaseLosses; amount=$60.2 million, concept=ProceedsFromIssuanceOfLongTermDebt; amount=$52.2 million, concept=StockIssuedDuringPeriodValueTreasuryStockReissued; amount=$44.4 million, concept=OtherRealEstateAndForeclosedAssets, unmatched=amount=$57.5 million; amount=$39.2 million.
```

###  ex_case_plugpowe_aaer4452_b3_t1_plug_03

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | MD&A]
Revenue – fuel delivered to customers. Revenue associated with fuel delivered to customers represents the sale of hydrogen to customers that has been purchased by the Company from a third party. As part of the GenKey solution, the Company contracts with fuel suppliers to purchase liquid hydrogen, which is then sold to its customers. At December 31, 2019, there were 76 sites associated with fuel contracts, as compared to 72 at December 31, 2018. The sites generally are the same as those which had purchased hydrogen installations within the GenKey solution.

[C2 | Risk factors]
On January 22, 2020, all outstanding shares of Series E Redeemable Preferred Stock were redeemed. In addition, as of December 31, 2019, we had outstanding options exercisable for an aggregate of 23,013,590 shares of common stock at a weighted average exercise price of $2.48 per share and 110,573,392 shares of common stock issuable upon the exercise of warrants, 26,188,434 of which were vested as of December 31, 2019.

[C3 | Legal proceedings]
Procter & Gamble has intervened in that suit to recover worker’s compensation benefits paid to or for the employees/dependents. Procter & Gamble has also filed suit for property damage, business interruption, loss of revenue, expenses, and other damages. Procter & Gamble alleges theories under the LPLA, breach of warranty and quasi-contractual claims under Louisiana law. Defendants include the Company and several of the same co-defendants from the August 2018 lawsuit, including Structural Composites Industries, Deep South Equipment Co., and Hyster-Yale Group, Inc. The Company intends to vigorously defend both cases.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Controls and Procedures (a) | Evaluation of Disclosure Controls and Procedures The chief executive officer and chief financial officer, based on their evaluation of disclosure controls and procedures (as defined in Exchange Act Rules 13a-15(e) and 15d-15(e)) as of the end of the period covered by th …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 1. Evidence: "In addition, we may be subject to securities class action litigation as a result of volatility in the price of our common stock, which could result in substantial costs and diversion of management’s attention and resources and could harm our stock price, business, prospects, results of operations an …"
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.318 (Beneish 1999 manipulator mean 1.607) [2019-01-01..2019-12-31 vs 2018-01-01..2018-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 0.517 (Beneish 1999 manipulator mean 1.465) [AR at 2019-12-31 vs 2018-12-31]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 0.124 (Beneish 1999 manipulator mean 1.193) [2019-01-01..2019-12-31 vs 2018-01-01..2018-12-31]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = 0.1926 [inventory at 2019-12-31 vs 2018-12-31].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=-85,465,000, operating_cash_flow=-51,522,000, ocf_minus_ni=33,943,000 [2019-01-01..2019-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.044 (Beneish 1999 manipulator mean 0.031) [2019-01-01..2019-12-31; assets at 2019-12-31]  [no flag].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$22.5 million, concept=LessorOperatingLeasePaymentsToBeReceivedTwoYears; amount=$2.2 million, concept=AccruedSalariesCurrent; amount=$3.1 million, concept=DeferredTaxAssetsTaxCreditCarryforwards, unmatched=amount=$6.6 million; amount=$29.1 million.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=up  [no flag].
```

###  ex_case_plugpowe_aaer4452_b3_t1_plug_04

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | MD&A]
Revenue – Power Purchase Agreements. Revenue from PPAs represents payments received from customers for power generated through the provision of equipment and service. The equipment and service are associated with sale/leaseback transactions in which the Company sells fuel cell systems and related infrastructure to a third party, leases them back and operates them at customers’ locations who are parties to PPAs with the Company. Alternatively, the Company can retain the equipment as leased property and provide it to customers under PPAs.

[C2 | Risk factors]
If hydrogen suppliers elect not to participate in the material handling market, there may be an insufficient supply of hydrogen for this market that could negatively affect our sales and deployment of our products and services.

[C3 | Legal proceedings]
Procter & Gamble has intervened in that suit to recover worker’s compensation benefits paid to or for the employees/dependents. Procter & Gamble has also filed suit for property damage, business interruption, loss of revenue, expenses, and other damages. Procter & Gamble alleges theories under the LPLA, breach of warranty and quasi-contractual claims under Louisiana law. Defendants include the Company and several of the same co-defendants from the August 2018 lawsuit, including Structural Composites Industries, Deep South Equipment Co., and Hyster-Yale Group, Inc. The Company intends to vigorously defend both cases.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Controls and Procedures (a) | Evaluation of Disclosure Controls and Procedures The chief executive officer and chief financial officer, based on their evaluation of disclosure controls and procedures (as defined in Exchange Act Rules 13a-15(e) and 15d-15(e)) as of the end of the period covered by th …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 1. Evidence: "In addition, we may be subject to securities class action litigation as a result of volatility in the price of our common stock, which could result in substantial costs and diversion of management’s attention and resources and could harm our stock price, business, prospects, results of operations an …"
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.318 (Beneish 1999 manipulator mean 1.607) [2019-01-01..2019-12-31 vs 2018-01-01..2018-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 0.517 (Beneish 1999 manipulator mean 1.465) [AR at 2019-12-31 vs 2018-12-31]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 0.124 (Beneish 1999 manipulator mean 1.193) [2019-01-01..2019-12-31 vs 2018-01-01..2018-12-31]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = 0.1926 [inventory at 2019-12-31 vs 2018-12-31].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=-85,465,000, operating_cash_flow=-51,522,000, ocf_minus_ni=33,943,000 [2019-01-01..2019-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.044 (Beneish 1999 manipulator mean 0.031) [2019-01-01..2019-12-31; assets at 2019-12-31]  [no flag].
```

###  ex_case_powersol_aaer4169_b3_t1_psi_02

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | MD&A]
Our consolidated financial statements for the year ended December 31, 2015, include the results of operations of the three acquisitions
which we completed during 2015, Powertrain, Bi-Phase and Buck’s. The cash paid for the acquisition of these businesses was $34,396,000 for the year ended December 31, 2015. In addition to the receivables and inventories acquired, we also
recognized amortizable intangible assets of $14,540,000, $700,000 and $600,000 for customer relationships, developed technology and backlog, respectively, plus goodwill of $17,720,000 in connection with these acquisitions.

[C2 | Risk factors]
In certain circumstances, acceptable investments or acquisition targets might not be available. Acquisitions involve a number of risks, including: (1) difficulty in integrating the
operations, technologies, products and personnel of an acquired business, including consolidating redundant facilities and infrastructure; (2) potential disruption of our ongoing business and the distraction of management from our day-to-day
operations; (3) difficulty entering markets in which we have limited or no prior experience and in which competitors have a stronger market position; (4) difficulty maintaining the quality of services that such acquired companies have
historically provided; (5) potential legal …

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based upon that evaluation, the Chief Executive Officer and Chief Financial Officer concluded that our disclosure controls and procedures were effective, as of the end of the period covered under this report."
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 3. Evidence: "Safeguards that we may implement to discourage these practices could prove to be ineffective, and violations of the FCPA and other laws may result in severe criminal or civil sanctions, or other liabilities or proceedings against us, including class action lawsuits and enforcement actions from the S …"
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.119 (Beneish 1999 manipulator mean 1.607) [2015-01-01..2015-12-31 vs 2014-01-01..2014-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 1.141 (Beneish 1999 manipulator mean 1.465) [AR at 2015-12-31 vs 2014-12-31]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 1.194 (Beneish 1999 manipulator mean 1.193) [2015-01-01..2015-12-31 vs 2014-01-01..2014-12-31]  [FLAG].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = 0.269 [inventory at 2015-12-31 vs 2014-12-31].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=14,278,000, operating_cash_flow=-23,049,000, ocf_minus_ni=-37,327,000 [2015-01-01..2015-12-31]  [FLAG].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = 0.1037 (Beneish 1999 manipulator mean 0.031) [2015-01-01..2015-12-31; assets at 2015-12-31]  [FLAG].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=-0.0279, t-1=0.3131 [2015-01-01..2015-12-31 vs 2014-01-01..2014-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$3,569,000, concept=CurrentIncomeTaxExpenseBenefit; amount=$4,582,000, concept=AmortizationOfIntangibleAssets; amount=$1,013,000, concept=AmortizationOfIntangibleAssets, unmatched=amount=$14,540,000; amount=$700,000; amount=$2,203,000; amount=$1,366,000.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=up  [no flag].
```

###  ex_case_pyxusint_aaer3993_b3_t1_pyx_02

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Financial statements and notes]
Other Income consists primarily of gains on sales of property, plant and equipment and assets held for sale. This caption also includes expenses related to the Company’s sale of receivables. See Note 17 “Sale of Receivables” to the “Notes to Consolidated Financial Statements” for further information.

[C2 | Financial statements and notes]
Goodwill represents the excess of purchase price over fair value of net assets acquired, and is allocated to the appropriate reporting unit when acquired. Goodwill is not amortized; rather it is evaluated for impairment annually or whenever events or changes in circumstances indicate that the value of the asset may be impaired. Goodwill is evaluated for impairment by determining the fair value of the related reporting unit. Fair value is measured based on a discounted cash flow method or relative market-based approach. If the carrying amount of goodwill exceeds its fair value, an impairment charge is recorded.

[C3 | MD&A]
Mainly as a result of gross margin decreases, operating income decreased 25.7% to $119.1 million when compared with the prior year.

[C4 | Risk factors]
We do business in more than 35 countries, some of which do not have stable economies or governments. Our international operations are subject to international business risks, including unsettled political conditions, uncertainty in the enforcement of legal obligations, including the collection of accounts receivable, expropriation, import and export restrictions, exchange controls, inflationary economies, currency risks and risks related to the restrictions on repatriation of earnings or proceeds from liquidated assets of foreign subsidiaries.

[C5 | Controls and procedures]
Those standards require that we plan and perform the audit to obtain reasonable assurance about whether effective internal control over financial reporting was maintained in all material respects. Our audit included obtaining an understanding of internal control over financial reporting, assessing the risk that a material weakness exists, testing and evaluating the design and operating effectiveness of internal control based on the assessed risk, and performing such other procedures as we considered necessary in the circumstances. We believe that our audit provides a reasonable basis for our opinion.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based on this evaluation, our Chief Executive Office and Chief Financial Officer concluded our disclosure controls and procedures (as defined in Rules 13a-15(e) and 15d-15(e) under the Exchange Act) were effective as of March 31, 2015."
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 2. Evidence: "Department of Justice to resolve their investigations regarding potential criminal and civil violations of the FCPA."
- SGI: Sales growth index (revenue_t / revenue_t-1) = 0.877 (Beneish 1999 manipulator mean 1.607) [2014-04-01..2015-03-31 vs 2013-04-01..2014-03-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 1.295 (Beneish 1999 manipulator mean 1.465) [AR at 2015-03-31 vs 2014-03-31]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 0.825 (Beneish 1999 manipulator mean 1.193) [2014-04-01..2015-03-31 vs 2013-04-01..2014-03-31]  [no flag].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=-15,597,000, operating_cash_flow=-55,187,000, ocf_minus_ni=-39,590,000 [2014-04-01..2015-03-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = 0.0238 (Beneish 1999 manipulator mean 0.031) [2014-04-01..2015-03-31; assets at 2015-03-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=5.076, t-1=-0.8093 [2014-04-01..2015-03-31 vs 2013-04-01..2014-03-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$4.5 million, concept=IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments, unmatched=none.
```

###  ex_case_rol_aaer4294_t2

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-Q filed 2016-04-28; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Same filing (item not identified)]
Capital expenditures for the first three months consisted
primarily of the purchase of equipment replacements and technology related projects. During the three months ended March 31, 2016,
the Company made expenditures for acquisitions totaling $21.1 million, compared to $28.2 million during the same period in 2015.
A total of $21.9 million was paid in cash dividends ($0.10 per share) during the first three months of 2016, compared to $17.5
million or ($0.08 per share) during the same period in 2015.

[C2 | Same filing (item not identified)]
The Company follows ASC 260, Earnings Per
Share (ASC 260) that requires the reporting of both basic and diluted earnings per share. Basic earnings per share is computed
by dividing net income available to participating common stockholders by the weighted average number of participating common shares
outstanding for the period.

[C3 | Same filing (item not identified)]
The Company’s balance sheet as of March
31, 2016 and December 31, 2015 includes short-term unearned revenues of $102.3 million and $96.2 million, respectively, representing
approximately 7% of our annual revenue. This represents cash paid to the Company by its customers in advance of services that will
be recognized over the next twelve months. The Company’s $131.2 million of total cash at March 31, 2016, is held at various
banking institutions. Approximately $35.3 million is held in cash accounts at foreign bank institutions and the remaining $95.9
million is primarily held in non-interest-bearing accounts at various domestic banks.

Deterministic checks computed from the same filing (10-Q filed 2016-04-28; XBRL: ok):
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.066 (Beneish 1999 manipulator mean 1.607) [2016-01-01..2016-03-31 vs 2015-01-01..2015-03-31]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 0.992 (Beneish 1999 manipulator mean 1.193) [2016-01-01..2016-03-31 vs 2015-01-01..2015-03-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.3761, t-1=0.3504 [2016-01-01..2016-03-31 vs 2015-01-01..2015-03-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$31.9 million, concept=NetIncomeLossAvailableToCommonStockholdersBasic; amount=$30.3 million, concept=AccruedInsuranceNoncurrent; amount=$352.7 million, concept=SalesRevenueServicesNet; amount=$330.9 million, concept=SalesRevenueServicesNet; amount=$9.0 million, concept=PaymentsToAcquirePropertyPlantAndEquipment; amount=$1.5 million, concept=DeferredIncomeTaxExpenseBenefit, unmatched=none.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=up  [no flag].
```

###  ex_case_rol_aaer4294_x_t2_ctrl_q1_2019

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-Q filed 2019-04-26; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Same filing (item not identified)]
The Company
follows ASC 260, Earnings Per Share (ASC 260) that requires the reporting of both basic and diluted earnings per share.
Basic earnings per share is computed by dividing net income available to participating common stockholders by the weighted average
number of participating common shares outstanding for the period.

[C2 | Same filing (item not identified)]
The Company’s
balance sheet as of March 31, 2019 and December 31, 2018 includes short-term unearned revenues of $123.9 million and $116.0 million,
respectively, representing approximately 6% of our annual revenue. This represents cash paid to the Company by its customers in
advance of services that will be recognized over the next twelve months. The Company’s $116.6 million of total cash and
cash equivalents at March 31, 2019, is held at various banking institutions. Approximately $60.5 million is held in cash accounts
at foreign bank institutions and the remaining balance is primarily held in non-interest-bearing accounts at various domestic
banks.

[C3 | Same filing (item not identified)]
During
the three months ended March 31, 2019, the Company paid $34.3 million or $0.105 per share in cash dividends compared to $30.6
million or $0.093 per share during the same period in 2018.

Deterministic checks computed from the same filing (10-Q filed 2019-04-26; XBRL: ok):
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.05 (Beneish 1999 manipulator mean 1.607) [2019-01-01..2019-03-31 vs 2018-01-01..2018-03-31]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 1.004 (Beneish 1999 manipulator mean 1.193) [2019-01-01..2019-03-31 vs 2018-01-01..2018-03-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.211, t-1=0.1802 [2019-01-01..2019-03-31 vs 2018-01-01..2018-03-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$429.1 million, concept=Revenues; amount=$408.7 million, concept=Revenues; amount=$44.2 million, concept=NetIncomeLossAvailableToCommonStockholdersBasic; amount=$48.5 million, concept=NetIncomeLossAvailableToCommonStockholdersBasic, unmatched=none.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=up  [no flag].
```

###  ex_case_rol_aaer4294_x_t2_q2_2017

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-Q filed 2017-07-28; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Same filing (item not identified)]
The Company’s balance sheet as of June
30, 2017 and December 31, 2016 includes short-term unearned revenues of $113.0 million and $99.8 million, respectively, representing
approximately 7% of our annual revenue. This represents cash paid to the Company by its customers in advance of services that will
be recognized over the next twelve months. The Company’s $194.8 million of total cash at June 30, 2017, is held at various
banking institutions. Approximately $56.5 million is held in cash accounts at foreign bank institutions and the remaining $138.3
million is primarily held in non-interest-bearing accounts at various domestic banks.

[C2 | Same filing (item not identified)]
Cost of Services provided for the six months ended June 30, 2017
increased $19.9 million or 5.3% to $393.6 million compared to $373.7 million for the six months ended June 30, 2016. Gross margin
increased to 51.3% an increase of 0.2 percentage points from 51.1% of revenues for the prior year-to-date. The year-to-date increase
in gross margin transpired as the Company benefited from lower service salaries, administrative salaries and personnel related
costs as a percent of revenue. Personnel related expenses were down as group insurance expense was less year-over-year. The Company
recorded lower insurance expense as worker’s compensation claims and auto liability expense were down from 2016.

[C3 | Same filing (item not identified)]
The Company has three primary service offerings:
commercial pest-control, residential pest-control and termite including ancillary services. During the second quarter ended June
30, 2017, commercial pest control revenue approximated 39% of the Company’s revenues, residential pest control approximated
42% of the Company’s revenues, and termite and ancillary service revenue approximated 19% of the Company’s revenues.
Comparing second quarter 2017 to second quarter 2016, the Company’s commercial pest control revenue grew 5.1%, residential
pest control revenue grew 5.9%, and termite and ancillary services revenue grew 6.1%.

Deterministic checks computed from the same filing (10-Q filed 2017-07-28; XBRL: ok):
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.059 (Beneish 1999 manipulator mean 1.607) [2017-01-01..2017-06-30 vs 2016-01-01..2016-06-30]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 0.995 (Beneish 1999 manipulator mean 1.193) [2017-01-01..2017-06-30 vs 2016-01-01..2016-06-30]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.3448, t-1=0.3779 [2017-01-01..2017-06-30 vs 2016-01-01..2016-06-30].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$53.7 million, concept=NetCashProvidedByUsedInInvestingActivitiesContinuingOperations; amount=$47.8 million, concept=NetIncomeLossAvailableToCommonStockholdersBasic; amount=$433.6 million, concept=SalesRevenueServicesNet; amount=$411.1 million, concept=SalesRevenueServicesNet, unmatched=none.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=up  [no flag].
```

###  ex_case_saexplor_aaer4402_b3_t2b_saexploration_2018_receivable_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_saexplor_aaer4402_b3_t2b_saexploration_2018_receivable_pos

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Financial statements and notes]
Our services are provided under cancelable service contracts that typically have an original expected duration of one year or less. These contracts are either fixed price agreements that provide for a fixed fee per unit of measure (“Turnkey”) or variable price agreements that provide for a fixed hourly, daily or monthly fee during the term of the project (“Term”). Under both types of agreements, we recognize revenue as the services are performed. We recognize revenue based upon quantifiable measures of progress, such as square or linear kilometers surveyed, each unit of data recorded or other methods using the total estimated revenue for the service contract.

[C2 | Financial statements and notes]
We use the liability method to determine our income tax provisions, under which current and deferred tax liabilities and assets are recorded in accordance with enacted tax laws and rates. Under this method, the amounts of deferred tax liabilities and assets at the end of each period are determined using the tax rate expected to be in effect when taxes are actually paid or recovered. Valuation allowances are established to reduce deferred tax assets when it is more likely than not that some portion or all of the deferred tax assets will not be realized.

[C3 | MD&A]
The most acute issue affecting our liquidity is the delay in receiving payments on our $58.2 million net receivable from one customer. Our liquidity and cash flows have been adversely affected by failure to receive payment on this receivable and may be further adversely affected by future events outside of our control relating to this receivable. While we continue to pursue other options to monetize the Tax Credits, at this time we believe that the most likely path to monetize the Tax Credit certificates is if bonds are issued by Alaska. There can be no assurances, however, that the bonds will be issued or when these expected payments will be received.

[C4 | Risk factors]
Seismic companies will have two options from which to pick on a program–by–program basis. One option allows for the purchase of the Tax Credit certificates at a 10% discount rate from the time Alaska would otherwise pay under the statutory minimum. The second option allows for the purchase of the Tax Credit certificates at Alaska’s cost of capital (estimated to be approximately 5.1%) but only if the seismic data is made publicly available.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based on that evaluation, our Chief Executive Officer and Chief Financial Officer concluded that our disclosure controls and procedures were effective as of December 31, 2018 to provide reasonable assurance that information required to be disclosed in our reports filed or submitted under the Exchang …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 0.745 (Beneish 1999 manipulator mean 1.607) [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 5.467 (Beneish 1999 manipulator mean 1.465) [AR at 2018-12-31 vs 2017-12-31]  [FLAG].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=-83,600,000, operating_cash_flow=-28,968,000, ocf_minus_ni=54,632,000 [2018-01-01..2018-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.3974 (Beneish 1999 manipulator mean 0.031) [2018-01-01..2018-12-31; assets at 2018-12-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=-0.0302, t-1=-0.1251 [2018-01-01..2018-12-31 vs 2017-01-01..2017-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$52.8 million, concept=AccountsReceivableNetNoncurrent; amount=$19.0 million, concept=ProvisionForDoubtfulAccounts; amount=$3.6 million, concept=CashAndCashEquivalentsAtCarryingValue; amount=$62.3 million, concept=OperatingIncomeLoss, unmatched=amount=$89.0 million; amount=$17.6 million.
```

###  ex_case_sequenti_aaer4277_b3_t2b_sequential_2017_q3_goodwill_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_sequenti_aaer4277_b3_t2b_sequential_2017_q3_goodwill_pos

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-Q filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Financial statements and notes]
Qualitative factors considered include, for example, macroeconomic and industry conditions, overall financial performance, and other relevant entity-specific events. If the Company bypasses the qualitative assessment, or concludes that it is more likely than not that the fair value of a reporting unit is less than its carrying value, it then performs a quantitative goodwill impairment test to identify potential goodwill impairment and measure the amount of goodwill impairment to be recognized, if any.

[C2 | Financial statements and notes]
Current income taxes are based on the respective periods’ taxable income for federal, foreign and state income tax reporting purposes. Deferred tax liabilities and assets are determined based on the difference between the financial statement and income tax bases of assets and liabilities, using statutory tax rates in effect for the year in which the differences are expected to reverse. In accordance with ASU No. 2015-17 “Balance Sheet Classification of Deferred Taxes,” all deferred income taxes are reported and classified as non-current.

[C3 | MD&A]
During the quarter ended September 30, 2017, the Company recorded non-cash impairment charges of $36.5 million for indefinite-lived intangible assets related to the trademarks of five of the Company’s non-core brands: Caribbean Joe, Revo, Franklin Mint, Nevados, and FUL. Fair value for each trademark was determined based on estimates of future discounted cash flows, a Level 3 measure within the fair value hierarchy. The impairments arose due to reduced contractual minimums or reduced sales forecasts in key distribution channels for these brands.

Deterministic checks computed from the same filing (10-Q filed undated; XBRL: ok):
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.095 (Beneish 1999 manipulator mean 1.607) [2017-01-01..2017-09-30 vs 2016-01-01..2016-09-30]  [no flag].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=-22,830,000, operating_cash_flow=19,260,000, ocf_minus_ni=42,090,000 [2017-01-01..2017-09-30]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.0305 [2017-01-01..2017-09-30; assets at 2017-09-30 (interim period: not compared with the annual threshold)].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.0073, t-1=0.469 [2017-01-01..2017-09-30 vs 2016-01-01..2016-09-30].
```

###  ex_case_singular_aaer4557_b3_t1b_sing_2021_doubtful_accounts

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Same filing (item not identified)]
We had an
increase in other receivables of approximately $5.8 million as we prepaid certain costs of commodities on behalf of our customers offset
by a decrease of approximately $1.1 million in accounts receivable, approximately $0.4 million of notes receivable and approximately
$0.4 million of due from related parties as a result of collections made during the year.

[C2 | Same filing (item not identified)]
Net cash used in investing activities
was $6,040,185 for the year ended June 30, 2021 due to the acquisition of property and equipment of approximately $1.5 million, loan receivable
of approximately $3.9 million and loan to related party of approximately $0.6 million.

[C3 | Same filing (item not identified)]
Our net cash used in operating activities was approximately $4.1 million
for the year ended June 30, 2021. The operating cash outflow for the year ended June 30, 2021 was primarily attributable to our net loss
of $6.8 million, non-cash items of approximately $1.0 million such as depreciation and amortization and impairment. We had an increase
in advances to suppliers - third parties as we made advances to our suppliers of approximately $1.3 million, and a decrease in accrued
expenses and other current liabilities of approximately $1.1 million offset by a decrease in other receivables of approximately $4.2 million
as we collected our outstanding balances.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 0.788 (Beneish 1999 manipulator mean 1.607) [2020-07-01..2021-06-30 vs 2019-07-01..2020-06-30]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 0.124 (Beneish 1999 manipulator mean 1.465) [AR at 2021-06-30 vs 2020-06-30]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 12.75 (Beneish 1999 manipulator mean 1.193) [2020-07-01..2021-06-30 vs 2019-07-01..2020-06-30]  [FLAG].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=-6,773,047, operating_cash_flow=-4,150,112, ocf_minus_ni=2,622,935 [2020-07-01..2021-06-30]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.0497 (Beneish 1999 manipulator mean 0.031) [2020-07-01..2021-06-30; assets at 2021-06-30]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=-0.0005, t-1=-0.0105 [2020-07-01..2021-06-30 vs 2019-07-01..2020-06-30].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$3,098,852, concept=PublicUtilitiesAllowanceForFundsUsedDuringConstructionCapitalizedInterest, unmatched=amount=$1,378,459; amount=$4,798,479; amount=$15,051,209; amount=$15,231,670.
```

###  ex_case_sncr_aaer4302_t1

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed 2017-02-27; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Financial statements and notes]
Transactional and Subscription Service Arrangements: Transaction and subscription revenues consist of revenues derived from the processing of transactions through the Company’s service platforms, providing enterprise portal management services on a subscription basis and maintenance agreements on software licenses. Transaction service arrangements include services such as processing equipment orders, new account set‑up and activation, number port requests, credit checks and inventory management. Subscription services include monthly active user fees, software as a service (“SaaS”) fees, hosting and storage and the related maintenance support for those services.

[C2 | Financial statements and notes]
(Amounts in tables in thousands, except for per share data or unless otherwise noted)

[C3 | MD&A]
Net revenues related to Activation Services increased $16.4 million to $112.3 million in 2015, compared to $95.8 million in 2014. Net revenues related to Activation Services represented 26% of our revenue for the year ended December 31, 2015, compared to 31% for 2014. The increase was driven by the expansion of our customer base.

[C4 | Risk factors]
customers enter into or otherwise negatively impacts their use of our solutions would have a material adverse effect on our revenues or gross margins, or both. Moreover, complying with increased or changed regulations could cause our operating expenses to increase as we may have to reconfigure our existing services or develop new services to adapt to new regulatory rules and policies, either of which would require additional expense and time.

[C5 | Legal proceedings]
On October 7, 2014, we filed an amended complaint in the United States District Court for the District of New Jersey (Civ Act. No. 3:14-cv-06220) against F-Secure Corporation and F-Secure, Inc. (collectively, “F-Secure"), claiming that F-Secure has infringed, and continues to infringe, several of our patents. In February 2015, we entered into a patent license and settlement agreement with F-Secure Corporation and F-Secure, Inc. whereby we granted each of these companies (but not their subsidiaries or affiliates) a limited license to our patents. As a result of entering into the patent license and settlement agreement, the parties filed a joint stipulation to dismiss the above complaint.

[C6 | Controls and procedures]
Those standards require that we plan and perform the audit to obtain reasonable assurance about whether effective internal control over financial reporting was maintained in all material respects. Our audit included obtaining an understanding of internal control over financial reporting, assessing the risk that a material weakness exists, testing and evaluating the design and operating effectiveness of internal control based on the assessed risk, and performing such other procedures as we considered necessary in the circumstances. We believe that our audit provides a reasonable basis for our opinion.

Deterministic checks computed from the same filing (10-K filed 2017-02-27; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based upon that evaluation, our Principal Executive Officer and Principal Financial Officer concluded that our disclosure controls and procedures are effective as of December 31, 2016, the end of the period covered by this yearly report."
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 4. Evidence: "We operate as a public company, and will continue to incur significant legal, accounting and other expenses as we comply with the Sarbanes-Oxley Act of 2002, or the Sarbanes-Oxley Act, the Dodd-Frank Wall Street Reform and Consumer Protection Act and other public company disclosure and corporate gov …"
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.114 (Beneish 1999 manipulator mean 1.607) [2016-01-01..2016-12-31 vs 2015-01-01..2015-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 0.905 (Beneish 1999 manipulator mean 1.465) [AR at 2016-12-31 vs 2015-12-31]  [no flag].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=19,588,000, operating_cash_flow=142,589,000, ocf_minus_ni=123,001,000 [2016-01-01..2016-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.1056 (Beneish 1999 manipulator mean 0.031) [2016-01-01..2016-12-31; assets at 2016-12-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.1072, t-1=0.4581 [2016-01-01..2016-12-31 vs 2015-01-01..2015-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$476.8 million, concept=Revenues; amount=$306.8 million, concept=Revenues, unmatched=amount=$48.6 million; amount=$275.9 million; amount=$170.0 million; amount=$152.2 million.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=up  [no flag].
```

###  ex_case_sncr_aaer4302_t2

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed 2017-02-27; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Financial statements and notes]
Transactional and Subscription Service Arrangements: Transaction and subscription revenues consist of revenues derived from the processing of transactions through the Company’s service platforms, providing enterprise portal management services on a subscription basis and maintenance agreements on software licenses. Transaction service arrangements include services such as processing equipment orders, new account set‑up and activation, number port requests, credit checks and inventory management. Subscription services include monthly active user fees, software as a service (“SaaS”) fees, hosting and storage and the related maintenance support for those services.

[C2 | Financial statements and notes]
(Amounts in tables in thousands, except for per share data or unless otherwise noted)

[C3 | MD&A]
Net revenues related to Activation Services increased $16.4 million to $112.3 million in 2015, compared to $95.8 million in 2014. Net revenues related to Activation Services represented 26% of our revenue for the year ended December 31, 2015, compared to 31% for 2014. The increase was driven by the expansion of our customer base.

[C4 | Risk factors]
customers enter into or otherwise negatively impacts their use of our solutions would have a material adverse effect on our revenues or gross margins, or both. Moreover, complying with increased or changed regulations could cause our operating expenses to increase as we may have to reconfigure our existing services or develop new services to adapt to new regulatory rules and policies, either of which would require additional expense and time.

[C5 | Legal proceedings]
On October 7, 2014, we filed an amended complaint in the United States District Court for the District of New Jersey (Civ Act. No. 3:14-cv-06220) against F-Secure Corporation and F-Secure, Inc. (collectively, “F-Secure"), claiming that F-Secure has infringed, and continues to infringe, several of our patents. In February 2015, we entered into a patent license and settlement agreement with F-Secure Corporation and F-Secure, Inc. whereby we granted each of these companies (but not their subsidiaries or affiliates) a limited license to our patents. As a result of entering into the patent license and settlement agreement, the parties filed a joint stipulation to dismiss the above complaint.

[C6 | Controls and procedures]
Those standards require that we plan and perform the audit to obtain reasonable assurance about whether effective internal control over financial reporting was maintained in all material respects. Our audit included obtaining an understanding of internal control over financial reporting, assessing the risk that a material weakness exists, testing and evaluating the design and operating effectiveness of internal control based on the assessed risk, and performing such other procedures as we considered necessary in the circumstances. We believe that our audit provides a reasonable basis for our opinion.

Deterministic checks computed from the same filing (10-K filed 2017-02-27; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based upon that evaluation, our Principal Executive Officer and Principal Financial Officer concluded that our disclosure controls and procedures are effective as of December 31, 2016, the end of the period covered by this yearly report."
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 4. Evidence: "We operate as a public company, and will continue to incur significant legal, accounting and other expenses as we comply with the Sarbanes-Oxley Act of 2002, or the Sarbanes-Oxley Act, the Dodd-Frank Wall Street Reform and Consumer Protection Act and other public company disclosure and corporate gov …"
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.114 (Beneish 1999 manipulator mean 1.607) [2016-01-01..2016-12-31 vs 2015-01-01..2015-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 0.905 (Beneish 1999 manipulator mean 1.465) [AR at 2016-12-31 vs 2015-12-31]  [no flag].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=19,588,000, operating_cash_flow=142,589,000, ocf_minus_ni=123,001,000 [2016-01-01..2016-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.1056 (Beneish 1999 manipulator mean 0.031) [2016-01-01..2016-12-31; assets at 2016-12-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.1072, t-1=0.4581 [2016-01-01..2016-12-31 vs 2015-01-01..2015-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$476.8 million, concept=Revenues; amount=$306.8 million, concept=Revenues, unmatched=amount=$48.6 million; amount=$275.9 million; amount=$170.0 million; amount=$152.2 million.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=up  [no flag].
```

###  ex_case_sncr_aaer4302_t2_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed 2018-07-02; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Financial statements and notes]
** See Note 6 -Investments in Affiliates and Related Transactions for related party transactions reflected in this account

[C2 | Financial statements and notes]
The Company typically sells hosting services to its subscription services customers, as well as to certain software license customers. As part of the Company’s review of its historical accounting, it has determined that adjustments are required related to certain transactions in each of these two categories of customers that purchase hosting services.

[C3 | MD&A]
Net revenues increased $33.4 million to $121.1 million for the three months ended June 30, 2016, compared to the same prior-year period primarily due to a $21.8 million increase in Cloud revenue due primarily to the deferral in the first quarter of 2016 of revenue to future periods until the delivery of services was completed for revenue recognition, the termination of a contract with an international carrier ; $13.8 million increase in Messaging revenue from the acquisition of Openwave in 2016; and a $2.1 million net decrease in Digital Transformation revenue from a decrease in digital activation and professional services revenue.

[C4 | Risk factors]
In order to be able to comply with the requirements of ASC 606 beginning in the first quarter of 2018, we have updated our processes and our internal controls over financial reporting. This has required, and will continue to require, additional investments by us, and may require incremental resources and system configurations that could increase our operating costs in future periods.

[C5 | Legal proceedings]
On October 7, 2014, we filed an amended complaint in the United States District Court for the District of New Jersey (Civ Act. No. 3:14-cv-06220) against F-Secure Corporation and F-Secure, Inc. (collectively, “F-Secure”), claiming that F-Secure has infringed, and continues to infringe, several of our patents. In February 2015, we entered into a patent license and settlement agreement with F-Secure Corporation and F-Secure, Inc. whereby we granted each of these companies (but not their subsidiaries or affiliates) a limited license to our patents. As a result of entering into the patent license and settlement agreement, the parties filed a joint stipulation to dismiss the above complaint.

[C6 | Controls and procedures]
Specifically, we did not establish effective program change and user access controls which restricted user access to IT applications consistent with their assigned authorities and responsibilities. Consequently, automated processes and controls over financial reporting which are dependent upon effective ITGCs, and manual controls which are dependent upon the completeness and accuracy of the information generated from the IT systems, were ineffective.

Deterministic checks computed from the same filing (10-K filed 2018-07-02; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = material_weakness_disclosed  [FLAG]. Evidence: "Based upon that evaluation, our Principal Executive Officer and Principal Financial Officer concluded that our disclosure controls and procedures were ineffective as of December 31, 2017 because of the restatement of previously issued financial statements noted above, and the material weaknesses in …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 16. Evidence: "LEGAL PROCEEDINGS On May 1, 2017, May 2, 2017, June 8, 2017 and June 14, 2017, four putative class actions were filed against us and certain of our officers and directors in the United States District Court for the District of New Jersey (the “Securities Law Action”)."
- SGI: Sales growth index (revenue_t / revenue_t-1) = 0.944 (Beneish 1999 manipulator mean 1.607) [2017-01-01..2017-12-31 vs 2016-01-01..2016-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 0.771 (Beneish 1999 manipulator mean 1.465) [AR at 2017-12-31 vs 2016-12-31]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 0.82 (Beneish 1999 manipulator mean 1.193) [2017-01-01..2017-12-31 vs 2016-01-01..2016-12-31]  [no flag].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=-109,438,000, operating_cash_flow=-18,248,000, ocf_minus_ni=91,190,000 [2017-01-01..2017-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.0945 (Beneish 1999 manipulator mean 0.031) [2017-01-01..2017-12-31; assets at 2017-12-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.1522, t-1=0.2614 [2017-01-01..2017-12-31 vs 2016-01-01..2016-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$53.7 million, concept=PrepaidExpenseAndOtherAssetsCurrent; amount=$426.3 million, concept=Revenues; amount=$40.9 million, concept=GrossProfit; amount=$7.5 million, concept=IncreaseDecreaseInAccruedLiabilities, unmatched=amount=$5.4 million.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=down  [FLAG].
```

###  ex_case_sncr_aaer4302_x_t2_ctrl_rev_fy2021

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Financial statements and notes]
1 Cost of revenues excludes depreciation and amortization which are shown separately.

[C2 | Financial statements and notes]
Revenues are recognized when control of the promised goods or services are transferred to the Company’s customers, in an amount that reflects the consideration that the Company expects to receive in exchange for those goods or services. The Company generates all of its revenue from contracts with customers.

[C3 | MD&A]
•a $2.3 million increase in Digital revenues was primarily driven by an uptick in subscription services partially offset by a reduction in professional service business.

[C4 | Risk factors]
If the adequacy decision is not renewed after its term, or the EU intervenes during the term, data may not be able to flow freely from the EEA to the UK unless additional measures are taken. In which case, we may be required to find alternative solutions for the compliant transfer of personal data into the UK from the EEA. Non-compliance with the UK GDPR may result in monetary penalties of up to £17.5 million or 4% of worldwide revenue, whichever is higher. Like the EU GDPR, the UK GDPR restricts personal data transfers outside the UK to countries not regarded by the UK as providing adequate protection (this means that personal data transfers from the UK to the EEA remain free flowing).

[C5 | Controls and procedures]
Our audit included obtaining an understanding of internal control over financial reporting, assessing the risk that a material weakness exists, testing and evaluating the design and operating effectiveness of internal control based on the assessed risk, and performing such other procedures as we considered necessary in the circumstances. We believe that our audit provides a reasonable basis for our opinion.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based on that evaluation, our CEO and CFO concluded that our disclosure controls and procedures were effective as of December 31, 2021."
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 14. Evidence: "Risks Related to our Series B Preferred Stock, Senior Notes and Common Stock •Our stock price may continue to experience significant fluctuations and could subject us to litigation."
- SGI: Sales growth index (revenue_t / revenue_t-1) = 0.962 (Beneish 1999 manipulator mean 1.607) [2021-01-01..2021-12-31 vs 2020-01-01..2020-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 1.034 (Beneish 1999 manipulator mean 1.465) [AR at 2021-12-31 vs 2020-12-31]  [no flag].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=-23,098,000, operating_cash_flow=4,945,000, ocf_minus_ni=28,043,000 [2021-01-01..2021-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.0622 (Beneish 1999 manipulator mean 0.031) [2021-01-01..2021-12-31; assets at 2021-12-31]  [no flag].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.2371, t-1=0.7235 [2021-01-01..2021-12-31 vs 2020-01-01..2020-12-31].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$11.1 million, concept=AccountsPayableCurrent; amount=$280.6 million, concept=RevenueFromContractWithCustomerExcludingAssessedTax; amount=$1.6 million, concept=EffectOfExchangeRateOnCashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents; amount=$13.2 million, concept=FiniteLivedIntangibleAssetsAmortizationExpenseYearTwo, unmatched=amount=$3.8 million.
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=down  [FLAG].
```

###  ex_case_stonemor_aaer4107_b3_t2b_stonemor_2016_h1_cash_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_stonemor_aaer4107_b3_t2b_stonemor_2016_h1_cash_pos

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-Q filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Financial statements and notes]
StoneMor Partners L.P. (the “Partnership”) is a provider of funeral and cemetery products and services in the death care industry in
the United States. As of June 30, 2016, the Partnership operated 307 cemeteries in 27 states and Puerto Rico, of which 276 are owned and 31 are operated under lease, management or operating agreements. The Partnership also owned and operated
107 funeral homes in 19 states and Puerto Rico.

[C2 | Financial statements and notes]
The Partnership evaluates declines in fair value below cost for each asset held in the merchandise trusts on a quarterly basis.

[C3 | MD&A]
Cash Flows - Six Months Ended June 30, 2016 Compared to Six Months Ended June 30, 2015

Deterministic checks computed from the same filing (10-Q filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based upon, and as of the date of this evaluation, our Chief Executive Officer and our Chief Financial Officer concluded that our disclosure controls and procedures were effective to provide reasonable assurance that information we are required to disclose in our reports under the Exchange Act is re …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.013 (Beneish 1999 manipulator mean 1.607) [2016-01-01..2016-06-30 vs 2015-01-01..2015-06-30]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 1.057 (Beneish 1999 manipulator mean 1.193) [2016-01-01..2016-06-30 vs 2015-01-01..2015-06-30]  [no flag].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=-16,738,000, operating_cash_flow=8,459,000, ocf_minus_ni=25,197,000 [2016-01-01..2016-06-30]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.0145 [2016-01-01..2016-06-30; assets at 2016-06-30 (interim period: not compared with the annual threshold)].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=-0.0476, t-1=-0.0299 [2016-01-01..2016-06-30 vs 2015-01-01..2015-06-30].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$8.5 million, concept=NetCashProvidedByUsedInOperatingActivitiesContinuingOperations; amount=$4.5 million, concept=IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest; amount=$4.0 million, concept=NetCashProvidedByUsedInOperatingActivitiesContinuingOperations; amount=$4.5 million, concept=IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest; amount=$6.2 million, concept=DepreciationAndAmortization; amount=$1.7 million, concept=FiniteLivedIntangibleAssetsAmortizationExpenseYearThree, unmatched=none.
```

###  ex_case_underarm_aaer4220_b3_t2b_under_armour_2016_q3_growth_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_underarm_aaer4220_b3_t2b_under_armour_2016_q3_growth_pos

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_unitedpa_aaer4542_b3_t2b_ups_2020_q3_freight_goodwill_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_unitedpa_aaer4542_b3_t2b_ups_2020_q3_freight_goodwill_pos

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-Q filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Financial statements and notes]
Substantially all of our revenues are from contracts associated with the pickup, transportation and delivery of packages and freight (“transportation services”), whether carried out by or arranged by UPS, either domestically or internationally, which generally occurs over a short period of time. Additionally, we provide value-added logistics services to customers, both domestically and internationally, through our global network of company-owned and leased distribution centers and field stocking locations.

[C2 | Financial statements and notes]
We account for a contract when both parties have approved the contract and are committed to perform their obligations, the rights of the parties are identified, payment terms are identified, the contract has commercial substance and collectability of consideration is probable.

[C3 | MD&A]
The cost associated with GFP that is allocated from the U.S. Domestic Package segment to UPS Freight, within the Supply Chain & Freight segment, was adjusted to better reflect operational activities associated with this product. As a result, expense allocated to UPS Freight for the third quarter increased by $5 million ($7 million year to date). There were no significant changes in our expense allocation methodologies in 2019.

[C4 | Risk factors]
The occurrence of any of the significant risk factors described in Part 1, Item 1A in our Annual Report on Form 10-K for the year ended December 31, 2019 and in Part II, Item 1A in our Quarterly Report on Form 10-Q for the quarter ended March 31, 2020 could materially affect us, including impacting our business, financial condition, results of operations, stock price or credit rating, as well as our reputation. These risks are not the only ones we face. We could also be materially adversely affected by other events, factors or uncertainties that are unknown to us, or that we do not currently consider to be significant.

Deterministic checks computed from the same filing (10-Q filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = effective  [no flag]. Evidence: "Based upon, and as of the date of, the evaluation, our Principal Executive Officer and Principal Financial Officer concluded that the disclosure controls and procedures were effective to ensure that information required to be disclosed in reports we file or submit under the Exchange Act is (1) recor …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 0.
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.116 (Beneish 1999 manipulator mean 1.607) [2020-01-01..2020-09-30 vs 2019-01-01..2019-09-30]  [no flag].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=4,690,000,000, operating_cash_flow=9,283,000,000, ocf_minus_ni=4,593,000,000 [2020-01-01..2020-09-30]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.0736 [2020-01-01..2020-09-30; assets at 2020-09-30 (interim period: not compared with the annual threshold)].
- EFFECTIVE_TAX_RATE: Effective tax rate from XBRL (tax / pre-tax income) = t=0.2352, t-1=0.2229 [2020-01-01..2020-09-30 vs 2019-01-01..2019-09-30].
- REVENUE_DIRECTION: Direction words in the input vs XBRL revenue change = stated=up, xbrl=up  [no flag].
```

###  ex_case_vereitin_aaer4149_b3_t2new_vereit_affo_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_vereitin_aaer4149_b3_t2new_vereit_affo_pos

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_weatherf_aaer3806_b3_t2b_weatherford_2011_tax_ctrl

```
ADDITIONAL CONTEXT FROM THE SAME FILING: none available (no 10-K/10-Q/20-F input source).
```

###  ex_case_weatherf_aaer3806_b3_t2b_weatherford_2011_tax_pos

```
ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING (10-K filed undated; nothing filed later, no SEC or restatement documents). Use it to cross-check the input; it is not proof by itself.

[C1 | Financial statements and notes]
Deferred tax assets and liabilities are recognized for the
future tax consequences attributable to differences between the financial statement carrying amounts of existing assets and liabilities and their respective tax bases. A valuation allowance for deferred tax assets is recorded when it is more likely
than not that some or all of the benefit from the deferred tax asset will not be realized. The impact of an unrecognized tax benefit taken or expected to be taken on an income tax return is recognized in the financial statements at the largest
amount that is more likely than not to be sustained upon examination by the relevant taxing authority.

[C2 | Financial statements and notes]
Work in process and finished goods inventories include the cost of materials, labor and
manufacturing overhead.

[C3 | MD&A]
The $41 million correction of income tax expense in 2010 resulted from an additional $23 million of reserves for
unrecognized tax benefits, $21 million in deferred tax adjustments for additional valuation allowances, offset by a benefit of $3 million in other net adjustments to our current and deferred tax accounts. The correction of these tax errors and the
immaterial errors impacting operating income resulted in a reduction to net income of approximately $1 million, $6 million, $6 million and $28 million for the first, second, third and fourth quarters, respectively.

[C4 | Risk factors]
In connection with this devaluation, we incurred a charge of $64 million for the remeasurement of our net monetary assets denominated in Venezuelan bolivars at the date of the devaluation, which was not tax
deductible in Venezuela. We also recorded a $24 million tax benefit for local Venezuelan income tax purposes related to our net U.S. dollar-denominated monetary liability position in the country. Effective January 1, 2011, the Venezuelan
government again modified the fixed rate of exchange, eliminating the two-tier structure and establishing 4.30 as the official exchange rate for all goods and services.

[C5 | Controls and procedures]
Although we have designed and implemented certain new internal controls in an effort to remediate the material weakness, we concluded
that the material weakness was not remediated as of December 31, 2011 because our processes, procedures and controls and oversight of the tax process were not effective to ensure that amounts related to current taxes payable, certain deferred
tax assets and liabilities, reserves for unrecognized tax benefits, the current and deferred income tax expense and related footnote disclosures were accurate.

Deterministic checks computed from the same filing (10-K filed undated; XBRL: ok):
- ICFR: Controls conclusion (Item 9A / 10-Q Item 4) = not_effective  [FLAG]. Evidence: "Although we have designed and implemented certain new internal controls in an effort to remediate the material weakness, we concluded that the material weakness was not remediated as of December 31, 2011 because our processes, procedures and controls and oversight of the tax process were not effecti …"
- REGULATORY_MENTIONS: Sentences in Legal proceedings / Risk factors naming SEC, DOJ, subpoenas, class or derivative actions = 3. Evidence: "Department of Justice (“DOJ”) and the SEC have undertaken investigations of our participation in the oil-for-food program and have subpoenaed certain documents in connection with these investigations."
- SGI: Sales growth index (revenue_t / revenue_t-1) = 1.271 (Beneish 1999 manipulator mean 1.607) [2011-01-01..2011-12-31 vs 2010-01-01..2010-12-31]  [no flag].
- DSRI: Days-sales-in-receivables index ((AR/revenue)_t / (AR/revenue)_t-1) = 0.968 (Beneish 1999 manipulator mean 1.465) [AR at 2011-12-31 vs 2010-12-31]  [no flag].
- GMI: Gross margin index (gross margin_t-1 / gross margin_t) = 1.009 (Beneish 1999 manipulator mean 1.193) [2011-01-01..2011-12-31 vs 2010-01-01..2010-12-31]  [no flag].
- INVENTORY_VS_SALES: Inventory growth minus revenue growth = -0.0516 [inventory at 2011-12-31 vs 2010-12-31].
- OCF_VS_NI: Operating cash flow vs net income (same period) = net_income=262,000,000, operating_cash_flow=833,000,000, ocf_minus_ni=571,000,000 [2011-01-01..2011-12-31]  [no flag].
- TATA: Total accruals to total assets ((net income - OCF) / assets) = -0.027 (Beneish 1999 manipulator mean 0.031) [2011-01-01..2011-12-31; assets at 2011-12-31]  [no flag].
- AMOUNTS_IN_STATEMENTS: Dollar amounts in the input that match a value tagged in this filing's financial statements (XBRL) = matched=amount=$486 million, concept=IncomeTaxExpenseBenefit; amount=$339 million, concept=IncomeTaxExpenseBenefit; amount=$137 million, concept=IncomeTaxExpenseBenefit, unmatched=none.
```
