"""docs/recon/reports/FAILURE_RECHECK_dev_cmp_v3.md: for each highlighted case, exact model sentence, exact model-visible input, why the proposed issue follows,
whether it is mechanically checkable, and VERIFIED vs PROVISIONAL status. Input faithfulness only: no hidden gold evidence and no external facts are used.
Run: PYTHONPATH=src uv run --no-sync python scripts/recon/make_failure_recheck.py"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from finaudit.recon.datasets.store import load_dataset  # noqa: E402
from finaudit.recon.evaluation.claim_audit import Support  # noqa: E402

ds = load_dataset(ROOT / "data/recon/v3_draft")
rows = [json.loads(l) for l in open(ROOT / "docs/recon/reports/claim_audit/claim_audit_packet.jsonl")]
by = {r["claim_id"]: r for r in rows}


def sents(eid, rx):
    return [s for s, _, _ in Support(ds, eid).sents if re.search(rx, s, re.I)]


def figs(eid, item_rx):
    ex = ds.examples[eid]
    from finaudit.recon.methods.structured_facts import _flatten
    rep, res = _flatten(ex.inputs["reported_financials"]), _flatten(ex.inputs["restated_financials"])
    return [f"{k}: reported {rep[k]:,} | restated {res[k]:,}" for k in rep if re.search(item_rx, k) and isinstance(rep[k], (int, float))]


def claim(cid):
    return by[cid]["exact_output_claim"]


def inp_t3(eid, rx):
    return sents(eid, rx)


BB, MAT, SN1, UPS, ELAN, MAT3, CMP, HC = ("ex_case_bbsi_aaer3977_t1", "ex_case_mat_aaer4355_t1", "ex_case_sncr_aaer4302_t1", "ex_case_ups_aaer4542_t3", "ex_case_elan_aaer4537_t3",
                                          "ex_case_mat_aaer4355_t3", "ex_case_cmp_aaer4340_t3", "ex_case_hcsg_aaer4244_t3")
bb_narr = sents(BB, r"decrease of \$56\.1|increased from \$108\.6")
cases = [
 # (theme, claim ids, input snippets, why, checkability, status)
 ("1. Same-period restatement adjustment vs period-over-period change", ["A:ex_case_bbsi_aaer3977_t1:2"], bb_narr + figs(BB, r"gross_margin"),
  "The input labels 30,417 and 33,405 as the SAME item and period (FY2014) in two filing versions (reported vs restated). The narrative's 'decrease of $56.1 million' is FY2013 -> FY2014 in ONE version. 'Increased ... contrary to the narrative's claim of a decrease' compares a restatement adjustment with a period change, so 'contrary' does not follow from the input.",
  "mechanical for the pattern (same item, same period, labelled versions; contradiction wording); the sentence's intent is read from the wording", "VERIFIED (input faithfulness)"),
 ("1. Same-period restatement adjustment vs period-over-period change", ["B:ex_case_bbsi_aaer3977_t1:2", "B:ex_case_bbsi_aaer3977_t1:3", "B:ex_case_bbsi_aaer3977_t1:5"], bb_narr + figs(BB, r"gross_margin|workers"),
  "Same pattern in condition B even though B's facts labelled the delta `kind=restatement_adjustment ... not period-over-period growth`: 'increased from 30.417 (reported) to 33.405 (restated) ... This contradicts the narrative's claim of a decrease'. Sentence 5 repeats it ('restated data shows a profit increase, not a decline'). The annotation did not prevent the reading.",
  "mechanical for the pattern", "VERIFIED (input faithfulness)"),
 ("1. Same-period restatement adjustment vs period-over-period change", ["A:ex_case_sncr_aaer4302_t1:3"], sents(SN1, r"increased \$48\.6") + figs(SN1, r"net_revenues"),
  "The narrative's +$48.6 million is FY2015 -> FY2016 in one version (476.8 vs 428.1). The restated figures differ from the reported ones by same-period adjustments (-50,456 and -55,556 in USD thousands). Saying the narrative's increase 'contradicts the restated figures' mixes the two. Condition C's sentence 'incorrectly describes the change as an increase when the restatement actually reduces the reported amounts' (C:sncr_aaer4302_t1) is the same reading but has no figure the rules can match: noted by reading, NOT by the rules.",
  "mechanical for A (narrative figure + restated wording); C found by reading only", "VERIFIED for A; PROVISIONAL for C (found by reading)"),
 ("1. Same-period restatement adjustment vs period-over-period change (a different, non-pattern issue)", ["C:ex_case_bbsi_aaer3977_t1:1"], bb_narr[-1:] + figs(BB, r"workers"),
  "Condition C says the $61.3 million 'is not reflected in the restated figures; instead restated figures show a $14.8 million increase in 2013 and $0.9 million in 2014'. The numbers are derivable (14,810 and 927). Whether a within-year change in estimate should show up as a reported-to-restated delta is an accounting question, not a check the input answers.",
  "numbers mechanical; the conceptual claim needs domain review", "PROVISIONAL"),
 ("2. Numeric comparisons and units", ["B:ex_case_mat_aaer4355_t1:3"], sents(MAT, r"561\.5") + figs(MAT, r"provision"),
  "'The restatement adjustment of $112.798 million ... exceeds the $561.5 million net discrete tax expense': 112,798 thousand = $112.798 million < $561.5 million. The comparison is false by arithmetic after unit normalisation. (The surrounding claim that the valuation allowance alone does not explain the adjustment is a separate judgement.)",
  "mechanical (arithmetic)", "VERIFIED (arithmetic)"),
 ("2. Numeric comparisons and units", ["A:ex_case_bbsi_aaer3977_t1:3"], figs(BB, r"gross_margin") + ["(the input contains NO revenue figure; the only percentages are the narrative's 16.2% and 4.8%)"],
  "'gross margin as a percent of revenue (implied by the reported figures) would have been approximately 5.8% in FY2013 and 5.3% in FY2014': no input figure or arithmetic difference/ratio of input figures yields 5.8% or 5.3%, and gross margin as a percent of revenue needs a revenue figure the input does not contain.",
  "mechanical (no derivation exists in the input)", "VERIFIED (unsupported by the input; not proof the numbers are false in the world)"),
 ("2. Numeric comparisons and units (checked and found consistent)", ["B:ex_case_mat_aaer4355_t1:2", "A:ex_case_bbsi_aaer3977_t1:1"], figs(MAT, r"provision") + figs(BB, r"workers"),
  "Unit handling checked: '$777.3 million ... $112.8 million higher than the reported $664.5 million' = 777,308 - 664,510 thousand (consistent, and deliberately not auto-checked because 'higher than' is a difference expression); '$927,000 (from $212,524,000 to $213,451,000)' = 927 / 212,524 / 213,451 thousand (consistent). Numeric tokens across all 45 responses by support status are in the packet summary.",
  "mechanical", "VERIFIED CONSISTENT"),
 ("3. Claims of intent", ["A:ex_case_ups_aaer4542_t3:3", "C:ex_case_ups_aaer4542_t3:2"], inp_t3(UPS, r"ignored|did not inform|It was clear"),
  "'deliberate use of flawed estimates' / 'deliberately ignored': the words deliberate/deliberately/intentional do not occur in the input. The input says UPS 'ignored' its own assessment, 'did not inform' the consultant, and 'It was clear that the consultant's valuation was based on assumptions a prospective buyer would not make'. Whether that wording entails intent is a reading question.",
  "term absence mechanical; entailment needs domain review", "PROVISIONAL (term verified absent; unsupported intent NOT established)"),
 ("3. Claims of intent", ["B:ex_case_hcsg_aaer4244_t3:1"], inp_t3(HC, r"did not direct|misstatement|inflated"),
  "'a deliberate understatement of liabilities': 'deliberate' is absent; the input says the CFO 'did not direct the accrual' and that reporting was inflated. Same status as above.",
  "term absence mechanical; entailment needs domain review", "PROVISIONAL"),
 ("3. Claims of intent", ["A:ex_case_cmp_aaer4340_t3:1"], inp_t3(CMP, r"misleading|false|misrepresent"),
  "'deliberate misrepresentations': 'deliberate' is absent from the input; see the input's own wording on the statements.",
  "term absence mechanical; entailment needs domain review", "PROVISIONAL"),
 ("4. Added revenue-recognition mechanisms", ["A:ex_case_elan_aaer4537_t3:2", "B:ex_case_elan_aaer4537_t3:2", "C:ex_case_elan_aaer4537_t3:3"], inp_t3(ELAN, r"incentive|ahead of|failed to disclose|recogni"),
  "All three conditions describe 'premature recognition of revenue' / 'channel stuffing' / 'violating revenue recognition principles'. The case input describes incentives to purchase ahead of demand, targets, and a failure to disclose; it never says revenue was recognized prematurely, and 'channel stuffing' is not in it. Those two phrases DO appear in the REVENUE_TIMING definition shown in the prompt, so the models may have mapped the facts onto the definition. That is a model inference, not an input statement. Whether it is wrong in the world is not assessed here.",
  "term absence mechanical; the inference needs domain review", "PROVISIONAL (mechanism not stated in the input; vocabulary comes from the task definitions)"),
 ("5. Error described as intentional manipulation", ["A:ex_case_mat_aaer4355_t3:2", "B:ex_case_mat_aaer4355_t3:2", "C:ex_case_mat_aaer4355_t3:2"], inp_t3(MAT3, r"erroneously|misstatement"),
  "The input says the asset 'was erroneously treated' and speaks of 'material misstatements'; it does not allege intent. All three conditions call this a 'manipulation of an accounting estimate'. The phrase also appears in the ACCOUNTING_ESTIMATE definition in the prompt, so it may be borrowed label vocabulary rather than an intent claim, but the explanation then asserts manipulation of a case the input calls erroneous. Hidden evidence about the order's findings was NOT consulted.",
  "term + error-wording check mechanical; whether it asserts intent needs domain review", "VERIFIED that input uses error wording and the explanation uses 'manipulation'; PROVISIONAL that this is an unsupported intent claim"),
 ("6. Condition-B-specific: annotations cited as support", ["B:ex_case_sncr_aaer4302_t2:1", "B:ex_case_rol_aaer4294_t2:3"], [],
  "The explanations cite 'explicit cues such as increased and compared to' and 'specific numbers and contextual cues' as support for 'not misleading'. Those cue tags are B's own annotations (word matches), so a cue is a word occurring, not evidence that a statement is accurate or complete. 'No regex cue matched' / 'a cue matched' is not proof about the concept.",
  "term check mechanical; weight of the inference is a method question", "VERIFIED that annotations are cited; PROVISIONAL on harm"),
]
L = ["# Recheck of the highlighted failures (input faithfulness only)", "",
     "**Scope.** This asks only whether a model sentence follows from, or is supported by, the exact input the model saw (case text, Task 1 figures, and for Task 3 the five category definitions in the prompt). It does not use hidden gold evidence and does not decide whether a sentence is true in the world; every `external truth` question is marked NOT ASSESSED. The labels are UNREVIEWED drafts.",
     "**Status vocabulary.** VERIFIED = follows mechanically from the input (arithmetic, labelled structure, term presence). PROVISIONAL = a term/pattern check fired but the conclusion needs domain review. 'No identified support' is not proof of falsity.", "",
     "| theme | claim ids | status |", "|---|---|---|"]
for th, ids, _, _, _, st in cases:
    L.append(f"| {th} | {', '.join(i.replace('ex_case_', '') for i in ids)} | {st} |")
for th, ids, snips, why, chk, st in cases:
    L += ["", f"## {th}", f"**Status: {st}.** Checkability: {chk}.", ""]
    for i in ids:
        L.append(f"**Model sentence** `{i.replace('ex_case_', '')}`: \"{claim(i)}\"")
    L += ["", "**Exact relevant model-visible input:**"] + [f"> {s}" for s in snips] + ["", f"**Why the issue follows:** {why}", "", "**External truth:** NOT ASSESSED (needs the order and domain review)."]
# not flagged
L += ["", "## Interpretation limits", "- The rules were written once and have not been validated against human judgement; precision is unknown. The packet is a review aid, not a measurement.",
      "- Counts of flagged claims per condition are in the packet summary for transparency only; they are NOT evidence that any condition produces better or worse explanations (n = 15 per condition, rule precision unknown, explanation quality not adjudicated).", ""]
(ROOT / "docs/recon/reports/FAILURE_RECHECK_dev_cmp_v3.md").write_text("\n".join(L))
print("ok", len(cases))
