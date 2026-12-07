"""Build review/v3/audit_notes.json = v2 audit notes (10 examples, unchanged) + assistant audit notes for the 5 examples added in additions_v2.
ASSISTANT'S PRELIMINARY ANALYSIS; not a review; nothing approved. Run: PYTHONPATH=src uv run --no-sync python review/v3/make_audit_notes_v3.py"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
base = json.loads((ROOT / "review/v2/audit_notes.json").read_text())
base["audit_version"] = "v3-audit-0"
base["dataset_label"] = "v3_draft"
base["dataset_version"] = "v3_draft (v0 frozen + 2 cases [v1_draft] + 5 cases [additions_v2]; evidence links explicit)"
E = base["examples"]
E["ex_case_hcsg_aaer4244_t3"] = {
    "short_title": "Healthcare Services Group: litigation settlements not accrued, inflating EPS",
    "plain_summary": "The model reads that the company did not accrue for probable, estimable litigation settlements, so reported net income and EPS were higher than they should have been and consensus EPS was met. Proposed: EXPENSE_DEFERRAL ('failure to record liabilities').",
    "input_shows": ["Order summary: the CFO did not direct the accrual/disclosure of loss contingencies for wage-and-hour class-action settlements, inflating net income and EPS.", "With proper accruals EPS would have been lower, consensus missed in many quarters, and EPS growth would not have been reported."],
    "input_lacks": ["Amounts, the quarters affected and the legal findings (not needed for the category)."],
    "A": {"prelim": "yes", "why": "The order describes one coherent mechanism: an unrecorded liability. The category mapping is the judgement; the definition of EXPENSE_DEFERRAL names 'failure to record liabilities'."},
    "B": {"prelim": "yes", "why": "The input states the mechanism and effect."},
    "C": {"prelim": "core", "why": "Single mechanism; closest wording is EXPENSE_DEFERRAL. ACCOUNTING_ESTIMATE (loss-contingency accrual is an estimate) and EARNINGS_SMOOTHING (consensus targets) are weaker alternatives."},
    "must_decide": ["Is an omitted loss-contingency accrual EXPENSE_DEFERRAL ('failure to record liabilities') or ACCOUNTING_ESTIMATE?"],
    "extra_ambiguities": ["Findings are settled and not binding on others."], "sections": [], "located": [], "buckets": ["core_candidate"]}
E["ex_case_ups_aaer4542_t3"] = {
    "short_title": "UPS: goodwill impairment test ignored the company's own valuation of UPS Freight",
    "plain_summary": "The model reads that UPS avoided a ~$500M goodwill impairment on its Freight unit by relying on a consultant valuation built on assumptions a buyer would not make, while ignoring internal analysis showing much lower value. Proposed: ACCOUNTING_ESTIMATE ('impairment judgments').",
    "input_shows": ["Order summary: fair value is the price in an orderly sale; UPS's 2019 internal analysis put Freight at $350-650M against a $1.4B carrying amount; UPS did not record impairment."],
    "input_lacks": ["The 2020 term sheet and the later periods (evidence, not input)."],
    "A": {"prelim": "unclear", "why": "The mechanism is clear (an impairment not recorded because of a flawed fair-value estimate) but two definitions describe it: ACCOUNTING_ESTIMATE ('impairment judgments') and EXPENSE_DEFERRAL ('delayed impairment recognition')."},
    "B": {"prelim": "yes", "why": "The input states the mechanism."},
    "C": {"prelim": "boundary", "why": "Genuine definitional overlap between two of the five labels; do not force one."},
    "must_decide": ["Is the dominant mechanism the flawed estimate (ACCOUNTING_ESTIMATE) or the unrecorded charge (EXPENSE_DEFERRAL)?"],
    "extra_ambiguities": ["No restatement is described, so no Task 1."], "sections": [], "located": [], "buckets": ["boundary", "needs_domain_adjudication"]}
E["ex_case_elan_aaer4537_t3"] = {
    "short_title": "Elanco: undisclosed quarter-end incentivized sales behind reported revenue growth",
    "plain_summary": "The model reads that Elanco pushed distributors to buy ahead of demand with rebates and extended terms to hit quarterly targets, and did not tell investors while attributing growth to consumer demand. Proposed: NARRATIVE_DISTORTION (nondisclosure); REVENUE_TIMING (channel stuffing) is the main alternative.",
    "input_shows": ["Order summary: failure to disclose the sales practice rendered revenue-growth statements misleading; incentives (rebates, extended payment terms) induced end-of-quarter purchases beyond demand; Elanco publicly attributed growth to strong consumer demand."],
    "input_lacks": ["The specific statements found misleading and the channel-inventory amounts (evidence, not input)."],
    "A": {"prelim": "unclear", "why": "The practice described is channel stuffing (named in the REVENUE_TIMING definition), but the order's violation is misleading omission (NARRATIVE_DISTORTION). Both are supportable."},
    "B": {"prelim": "yes", "why": "The input states the practice and the nondisclosure."},
    "C": {"prelim": "boundary", "why": "Real overlap: what the company did vs what the order charges."},
    "must_decide": ["Should a category follow the underlying conduct (REVENUE_TIMING) or the charged violation (NARRATIVE_DISTORTION)?"],
    "extra_ambiguities": ["No restatement. A Task 2 candidate passage (FY2019 10-K MD&A 'increased demand') was located but deliberately not turned into an example (evidence e_mda_a; the order does not quote it)."], "sections": [], "located": [], "buckets": ["boundary", "needs_domain_adjudication"]}
E["ex_case_bbsi_aaer3977_t1"] = {
    "short_title": "BBSI: FY2014 workers' compensation increase explained as a 2014 change in estimate vs restated figures",
    "plain_summary": "In its original FY2014 10-K BBSI explained the jump in workers' compensation expense mainly by a $61.3M change in estimate for prior-period claims. A 2016 restatement raised FY2013 expense by about $14.8M, said the $61.3M charge belonged in Q2 2014, and found liabilities understated since 2011. Proposed: attribution not correct (False), but this depends on the Task 1 reading.",
    "input_shows": ["Workers' compensation expense, gross margin and net (loss) income for FY2014 and FY2013, as originally reported and as restated (USD thousands).", "Management's original MD&A explanation of the FY2014 gross-margin decline and workers' compensation increase."],
    "input_lacks": ["The restatement note (the charge should have been recorded in Q2 2014; omitted data understated 2011-2015 liabilities) and the SEC findings: both are annotation evidence only.", "Which restated lines come from workers' compensation vs payroll-tax corrections (gross margin mixes them)."],
    "A": {"prelim": "unclear", "why": "Restated FY2014 workers' compensation (213,451) is close to the original (212,524) and the restatement still shows a large 2014 charge, so the stated driver is partly corroborated. What the narrative omits is that earlier years were understated (FY2013 +$14.8M). Whether that makes the attribution 'incorrect' depends on the Task 1 reading (R1 vs R2) and on the driver-vs-amount rule."},
    "B": {"prelim": "unclear", "why": "From the input a reader sees that FY2013 expense was raised on restatement, but not why; the restatement note is hidden."},
    "C": {"prelim": "boundary", "why": "Fits the paper's design (original explanation vs restated evidence) but the label depends on unresolved rules."},
    "must_decide": ["Task 1 reading: compare the narrative with the original change (R1) or with the true driver of the restated performance (R2)?", "Is an explanation that names the right driver but omits that prior periods were understated 'incomplete in a materially misleading way'?"],
    "extra_ambiguities": ["Gross margin and net income also reflect payroll-tax corrections (a separate restatement item)."], "sections": [], "located": [], "buckets": ["boundary", "needs_domain_adjudication", "disputed"]}
E["ex_case_bbsi_aaer3977_t3"] = {
    "short_title": "BBSI: understated workers' compensation expense and liability to mask negative trends",
    "plain_summary": "The model reads that the CFO misclassified expenses to understate workers' compensation expense, spread unemployment-tax expense across periods, and under-reported the reserve by concealing an actuarial report. Proposed: EXPENSE_DEFERRAL; EARNINGS_SMOOTHING and ACCOUNTING_ESTIMATE are real alternatives.",
    "input_shows": ["Order summary listing three practices (misclassifying expenses; recognizing unemployment-tax expense over several periods rather than when incurred; under-reporting the workers' compensation liability by concealing a second actuarial report) 'primarily to mask negative trends'."],
    "input_lacks": ["Amounts and periods (evidence, not input)."],
    "A": {"prelim": "unclear", "why": "The order names three distinct practices without a dominant one; each maps to a different definition."},
    "B": {"prelim": "yes", "why": "The input states all three practices."},
    "C": {"prelim": "boundary", "why": "Multi-mechanism case. Do not force a category; keep out of the core set unless reviewers identify a dominant mechanism."},
    "must_decide": ["Is there a dominant mechanism? If not, should multi-mechanism orders be out of scope for Task 3?"],
    "extra_ambiguities": [], "sections": [], "located": [], "buckets": ["boundary", "needs_domain_adjudication"]}
(ROOT / "review/v3/audit_notes.json").write_text(json.dumps(base, indent=2, ensure_ascii=False) + "\n")
print("wrote review/v3/audit_notes.json:", len(E), "examples")
