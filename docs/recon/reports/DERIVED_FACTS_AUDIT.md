# Audit of derived arithmetic facts in the structured-facts condition (B)

Offline. Scope: every `restated_minus_reported` value B (representation `structured_facts_v2`) derives. Only Task 1 has any; Tasks 2 and 3 derive nothing arithmetic (numbers there are parsed from text, never combined).

**Rule (enforced in code):** a delta is derived only for the SAME item, SAME period and SAME unit, with the period and unit identifiable from the model-visible input; it is labelled `kind=restatement_adjustment` (restated minus originally reported). No growth (period-over-period) figure is derived anywhere; items that cannot be aligned get no delta and appear under `delta_omitted`. `pct_of_reported` only when both figures are positive.

**Result: 11 of 11 derived deltas are supported** by the operand/filing/arithmetic checks below. No unsupported or misaligned delta remains in the revised representation.

| example | item | period / unit | reported (filing) | restated (filing) | delta | checks passed |
|---|---|---|---|---|---|---|
| bbsi_aaer3977_t1 | gross_margin.FY2013 | FY2013 / usd_thousands | 86,524 (10-K 0001193125-15-093444 filed 2015-03-16; `aaer3977_b_rep`) | 82,501 (10-K 0001193125-16-602543 filed 2016-05-26; `aaer3977_b_res`) | -4,023 | 6/6 |
| bbsi_aaer3977_t1 | gross_margin.FY2014 | FY2014 / usd_thousands | 30,417 (10-K 0001193125-15-093444 filed 2015-03-16; `aaer3977_b_rep`) | 33,405 (10-K 0001193125-16-602543 filed 2016-05-26; `aaer3977_b_res`) | +2,988 | 6/6 |
| bbsi_aaer3977_t1 | net_income_loss.FY2013 | FY2013 / usd_thousands | 17,892 (10-K 0001193125-15-093444 filed 2015-03-16; `aaer3977_b_rep`) | 15,673 (10-K 0001193125-16-602543 filed 2016-05-26; `aaer3977_b_res`) | -2,219 | 6/6 |
| bbsi_aaer3977_t1 | net_income_loss.FY2014 | FY2014 / usd_thousands | -27,084 (10-K 0001193125-15-093444 filed 2015-03-16; `aaer3977_b_rep`) | -25,546 (10-K 0001193125-16-602543 filed 2016-05-26; `aaer3977_b_res`) | +1,538 | 6/6 |
| bbsi_aaer3977_t1 | workers_compensation_expense.FY2013 | FY2013 / usd_thousands | 108,617 (10-K 0001193125-15-093444 filed 2015-03-16; `aaer3977_b_rep`) | 123,427 (10-K 0001193125-16-602543 filed 2016-05-26; `aaer3977_b_res`) | +14,810 | 6/6 |
| bbsi_aaer3977_t1 | workers_compensation_expense.FY2014 | FY2014 / usd_thousands | 212,524 (10-K 0001193125-15-093444 filed 2015-03-16; `aaer3977_b_rep`) | 213,451 (10-K 0001193125-16-602543 filed 2016-05-26; `aaer3977_b_res`) | +927 | 6/6 |
| mat_aaer4355_t1 | nine_months_2017_valuation_allowance_adjustment_usd_thousands | nine_months_2017 / usd_thousands | 561,915 (10-Q 0001628280-17-010230 filed 2017-10-26; `aaer4355_mat_rep_va`) | 670,873 (10-K/A 0001628280-19-013975 filed 2019-11-12; `aaer4355_mat_rest_va`) | +108,958 | 7/7 |
| mat_aaer4355_t1 | q3_2017_usd_thousands.net_loss | q3_2017 / usd_thousands | -603,247 (10-Q 0001628280-17-010230 filed 2017-10-26; `aaer4355_mat_rep_nl`) | -713,445 (10-K/A 0001628280-19-013975 filed 2019-11-12; `aaer4355_mat_rest_nl`) | -110,198 | 7/7 |
| mat_aaer4355_t1 | q3_2017_usd_thousands.provision_for_income_taxes | q3_2017 / usd_thousands | 664,510 (10-Q 0001628280-17-010230 filed 2017-10-26; `aaer4355_mat_rep_prov`) | 777,308 (10-K/A 0001628280-19-013975 filed 2019-11-12; `aaer4355_mat_rest_prov`) | +112,798 | 7/7 |
| sncr_aaer4302_t1 | net_revenues_usd_thousands.FY2015 | FY2015 / usd_thousands | 428,117 (10-K 0001131554-17-000037 filed 2017-02-27; `aaer4302_sncr_rep16`) | 372,561 (10-K 0001131554-18-000025 filed 2018-07-02; `aaer4302_sncr_rest15`) | -55,556 | 7/7 |
| sncr_aaer4302_t1 | net_revenues_usd_thousands.FY2016 | FY2016 / usd_thousands | 476,750 (10-K 0001131554-17-000037 filed 2017-02-27; `aaer4302_sncr_rep16`) | 426,294 (10-K 0001131554-18-000025 filed 2018-07-02; `aaer4302_sncr_rest16`) | -50,456 | 7/7 |

Checks per delta: reported operand found in its source row at the stated column; restated operand likewise; same row label (measure) on both sides; restated filing is a later, different filing; unit and period explicit; the filing's own `as previously reported + adjustments = as restated` row reconciles (Synchronoss and Mattel, where the filing prints a bridge); delta recomputed.

## Findings in the earlier representation (v1, before any model result existed) and what was changed

| # | finding in v1 | fixed in v2 |
|---|---|---|
| 1 | `change` / `change_percent` did not say what kind of difference it was; next to a management narrative about growth it could be read as growth. All 11 are restatement adjustments (same item and period, different filing versions), none is growth. | every delta carries `kind=restatement_adjustment`; `figures_note` states it is not growth; no growth figure is derived |
| 2 | `change_percent` was computed against negative bases (Mattel net loss -18.27 %, BBSI FY2014 net loss +5.68 %), whose sign is ambiguous. | `pct_of_reported` only when both operands are positive |
| 3 | Text fields `unit` and `source` (BBSI) were treated as figures and produced two spurious `unstated` flags ('not a number present on both sides'). | textual leaves go to `figure_context_as_supplied`; no flag |
| 4 | The 'which sentence mentions which figure' tag took the LAST path segment as the measure name, so for `net_revenues.FY2016` it matched the string `fy2016` rather than the measure (Synchronoss, BBSI). A mis-aligned derivation. | the measure name excludes period segments; matching normalises punctuation (now finds `workers' compensation expense`) |
| 5 | Compatibility (period, unit) was assumed from the key layout, not checked. | a delta is omitted unless period and unit are identifiable and equal on both sides (tests cover both omissions) |
| 6 | The format control (C) also carried the deltas, so C was not format-only. | C keeps paired figures but no deltas, no `kind`, no `unstated`, no cues |

## Caveats that remain (not defects of the arithmetic)
- BBSI gross margin and net income deltas are the COMBINED effect of all restatement items on that line (the FY2015 10-K also corrected payroll taxes); they are not attributable to workers' compensation alone. The workers' compensation rows are the line the narrative is about.
- Whether a restated figure should be compared with the original change (R1) or the true driver (R2) is the unresolved Task 1 reading; B only presents the adjustments.
- The assistant, not an independent reviewer, wrote the column positions in `src/afbrecon/methods/derivation_audit.py` from the evidence-note headers; the mechanical checks then confirm them.
