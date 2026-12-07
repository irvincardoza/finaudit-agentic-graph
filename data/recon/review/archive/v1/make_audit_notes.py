"""Build review/archive/v1/audit_notes.json: the ASSISTANT's suitability audit of the 7 v0 examples.

Everything here is the drafting assistant's analysis of documents already in dataset v0 (no new
collection, no new downloads, no LLM/API call). It is NOT a review and approves nothing. Numbers are
computed from the figures stored in v0; additional quotations are located in v0's extracted texts
and verified (exact/normalized) with offsets.

    PYTHONPATH=src uv run --no-sync python review/archive/v1/make_audit_notes.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))

from afbrecon.datasets.store import load_dataset  # noqa: E402
from afbrecon.extraction.quotes import verify_quote  # noqa: E402

V0 = ROOT / "data" / "versions" / "v0"
ds = load_dataset(V0)
FLAT: dict[str, str] = {}


def src_id(case: str, key: str) -> str:
    return f"src_{case}_{key}"


def located(case: str, doc: str, start: str, end: str | None, why: str, key: str) -> dict:
    sid = src_id(case, doc)
    text = ds.text_of(ds.sources[sid]) or ""
    flat = re.sub(r"\s+", " ", text)
    i = flat.find(start)
    if i < 0:
        raise SystemExit(f"anchor not found for {key}: {start[:50]!r}")
    quote = flat[i: i + len(start)] if end is None else flat[i: flat.find(end, i) + len(end)]
    status, a, b = verify_quote(text, quote)
    if status.value not in ("verified_exact", "verified_normalized"):
        raise SystemExit(f"located quote {key} not verified ({status.value})")
    return {"key": key, "source_id": sid, "quote": quote, "why": why, "status": status.value, "char_start": a, "char_end": b,
            "text_sha256": ds.sources[sid].text_sha256}


# ------------------------------------------------------------------ numbers (from v0 figures)
rep16, rep15, rest16, rest15 = 476750, 428117, 426294, 372561
g_rep, g_rest = rep16 - rep15, rest16 - rest15
sn = {"level_over": rep16 - rest16, "level_over_pct": 100 * (rep16 - rest16) / rest16, "g_rep": g_rep, "g_rep_pct": 100 * g_rep / rep15,
      "g_rest": g_rest, "g_rest_pct": 100 * g_rest / rest15, "l15_over": rep15 - rest15}
m_rep_prov, m_rest_prov, m_rep_va, m_rest_va = 664510, 777308, 561915, 670873
mt = {"d_prov": m_rest_prov - m_rep_prov, "d_va": m_rest_va - m_rep_va, "share_rep": 100 * m_rep_va / m_rep_prov, "share_rest": 100 * m_rest_va / m_rest_prov,
      "rest_other": (m_rest_prov - m_rep_prov) - (m_rest_va - m_rep_va), "pct_prov": 100 * (m_rest_prov - m_rep_prov) / m_rep_prov}
assert (mt["d_prov"], mt["d_va"], mt["rest_other"]) == (112798, 108958, 3840)

S, C, M = "case_sncr_aaer4302", "case_cmp_aaer4340", "case_mat_aaer4355"

AUDIT: dict = {
    "audit_version": "v1-audit-0",
    "status": "ASSISTANT'S PRELIMINARY ANALYSIS. Not a review. Nothing is approved. Every example remains UNREVIEWED.",
    "dataset_version": "v0 (frozen: data/versions/v0)",
    "tasks": {
        "task1": {
            "title": "Task 1: Profit Source Attribution",
            "paper": "Paper §2.1/§2.3.1 and Eq. (1): given the original financial evidence, the restated/corrected evidence and management's stated explanation, decide whether management's explanation correctly attributes the source of the reported performance change.",
            "plain": "Management once explained why a result moved. A later restatement revised the numbers. Was management's explanation of the underlying driver right?",
            "answer": "A yes/no judgement (attribution_correct: true or false) plus a short explanation.",
            "gold_note": "In the paper every Task 1 item is 'Misleading' (attribution incorrect); a 'Correct' example is therefore unusual and needs a clear rule."},
        "task2": {
            "title": "Task 2: Misleading Narrative Detection",
            "paper": "Paper §2.1/§2.3.2 and Eq. (2): given ONLY an original disclosure passage, decide whether it creates a misleading impression for investors, even if not explicitly false in isolation.",
            "plain": "Read one passage from a company filing. Does it leave a misleading impression? The model sees nothing but the passage.",
            "answer": "A yes/no judgement (is_misleading: true or false) plus a short explanation.",
            "gold_note": "The paper's gold labels come from the later enforcement record, which the model never sees. In the paper all Task 2 passages are 'Misleading'."},
        "task3": {
            "title": "Task 3: Fraud Pattern Classification",
            "paper": "Paper §2.1/§2.3.3 and Eq. (3)-(4): given an enforcement-grounded misconduct description, choose ONE dominant category from exactly five.",
            "plain": "Read a description of what went wrong and pick the single best-fitting category of the five (definitions are in REVIEWER_INSTRUCTIONS.md).",
            "answer": "One of REVENUE_TIMING, ACCOUNTING_ESTIMATE, EARNINGS_SMOOTHING, EXPENSE_DEFERRAL, NARRATIVE_DISTORTION, plus a short explanation.",
            "gold_note": "Paper §2.3.3: for multi-mechanism cases annotators chose 'the dominant mechanism based on the enforcement record and the primary impact on reported performance'."},
    },
    "examples": {},
}
EX = AUDIT["examples"]

# =============================================================================== SYNCHRONOSS T1
EX[f"ex_{S}_t1"] = {
    "short_title": "Synchronoss: management's FY2016 revenue-growth explanation vs. restated revenue",
    "plain_summary": "In its original FY2016 annual report, Synchronoss explained a revenue increase by new subscriptions, new customers and new licence agreements. About 16 months later it restated FY2015 and FY2016 revenue downward. The question is whether the original explanation correctly names what drove revenue.",
    "input_shows": [
        "Net revenues FY2016 and FY2015 as originally reported (USD thousands): 476,750 and 428,117.",
        "The same two figures as restated: 426,294 and 372,561.",
        "Management's original MD&A paragraph attributing the increase to new subscription arrangements, new customers and new licence agreements.",
    ],
    "input_lacks": [
        "Why the figures were restated (the restatement bridge by category: hosting, evidence of arrangement, acquisitions/divestitures) is NOT in the input.",
        "Revenue split by type (subscription vs. licence) is NOT in the input, so the stated drivers cannot be tested against the numbers.",
        "The company's later (restated) explanation of FY2016 growth is NOT in the input or in v0's evidence (see 'Additional evidence located').",
    ],
    "A": {"prelim": "unclear", "why": "The AAER and the restatement show revenue was materially overstated and that licence/hosting revenue was improperly recognized, but they do not say the MD&A growth explanation itself was false. Restated growth is still positive. Support for 'incorrect attribution' is stronger only if the company's later restated MD&A explanation (acquisition-driven growth) is accepted as evidence."},
    "B": {"prelim": "unclear", "why": "A reader can see the restated totals and that the original explanation names customer/licence demand, but cannot see what actually drove the change; the input contains no breakdown. Whether that is 'sufficient' depends on which reading of Task 1 is adopted (see below)."},
    "C": {"prelim": "boundary", "why": "Fits the paper's design (original explanation vs. restated evidence) but the proposed label rests on a reading of the task that has not been settled, and the strongest evidence is not yet in the packet."},
    "must_decide": [
        "Which reading of Task 1 applies (reading R1 or R2 below)?",
        "Is `false` (attribution incorrect) supported, given restated growth is still positive?",
        "Should the company's later restated explanation (acquisition of Openwave) be added as annotation evidence in a new version? It is already in a downloaded document but not in v0 evidence.",
        "Is it acceptable that the input shows only revenue totals?",
    ],
    "extra_ambiguities": [
        "Two readings of the task (see below). Under R1 almost any pre-restatement growth narrative is 'incorrect' by construction; under R2 the label needs evidence that the stated drivers are not the true drivers.",
        "The v0 proposed explanation explains why revenue was restated (improper recognition); it does not directly test the stated growth drivers. That mismatch is itself a reason to revisit the explanation.",
    ],
    "sections": [
        {"title": "What management attributed, and what is being compared", "paras": [
            "Management's original statement (FY2016 10-K MD&A, filed 2017-02-27): net revenues increased $48.6 million to $476.8 million; the increase in transaction and subscription revenue is 'primarily driven by new subscription arrangements as a result of our expansion with new customers'; the increase in professional service and licence revenue is 'primarily due to new license agreements and expansion of services with our customers'.",
            "Measure and periods: Net revenues, fiscal 2016 vs fiscal 2015, USD thousands. 'Reported' = original FY2016 10-K (filed 2017-02-27). 'Restated' = the 'As Restated' column in the FY2017 10-K (filed 2018-07-02)."],
         "table": {"header": ["Measure (USD thousands)", "Reported (original)", "Restated", "Difference"],
                   "rows": [["Net revenues FY2016", f"{rep16:,}", f"{rest16:,}", f"{rest16 - rep16:,} (reported overstated by {sn['level_over']:,}; {sn['level_over_pct']:.1f}% of restated)"],
                            ["Net revenues FY2015", f"{rep15:,}", f"{rest15:,}", f"{rest15 - rep15:,}"],
                            ["Growth FY2015→FY2016", f"+{sn['g_rep']:,} (+{sn['g_rep_pct']:.1f}%)", f"+{sn['g_rest']:,} (+{sn['g_rest_pct']:.1f}%)", "restated growth is larger, not smaller"]]},
         "note": "Arithmetic computed by the assistant from the v0 figures; the reviewer should recompute it."},
        {"title": "The two possible readings of Task 1 (decision needed)", "paras": [
            "R1 (literal prompt wording): 'does the narrative correctly explain the change from the reported financials to the restated financials?' Here the change is −$50.5M of FY2016 revenue. The original narrative, written a year earlier, says nothing about that change, so the answer is 'no' for almost any such narrative, regardless of whether it described growth correctly.",
            "R2 (paper §2.3.1 wording): management explained a reported performance change (here, revenue growth); the corrected evidence reveals the true source; was management's stated source correct? Here the restated figures still show growth (+14.4%), so 'incorrect' needs evidence that the stated drivers were not the true drivers.",
            "v0's label (`false`) is defensible under R1 and only weakly supported under R2 unless the later restated explanation is added. The prompt text (Appendix D) and §2.3.1 are not identical in wording; this is a question for the professor."]},
    ],
    "located": [
        located(S, "rest10k", "Net revenues increased $53.7 million to $426.3 million for the year ended December 31, 2016", "increases in license and professional services.",
                "The company's OWN restated explanation of FY2016 growth (FY2017 10-K MD&A): $53.7M increase attributed to the 2016 Openwave acquisition (Messaging +$40.9M), Digital Transformation (+$5.4M) and Cloud licence/professional services (+$7.5M). Contrasts with the original explanation (new subscription arrangements/new customers). NOT in v0 evidence.", "sncr_restated_mdna"),
    ],
    "buckets": ["needs_additional_evidence", "needs_domain_adjudication", "boundary"],
}

# =============================================================================== SYNCHRONOSS T2
EX[f"ex_{S}_t2"] = {
    "short_title": "Synchronoss: the same FY2016 MD&A revenue paragraph read as a stand-alone passage",
    "plain_summary": "The model sees only the paragraph from the original FY2016 annual report that explains why revenue grew. The proposed answer is 'misleading' because revenue was later restated and the SEC found improper revenue recognition. The reviewer must judge whether that is enough.",
    "input_shows": ["One MD&A paragraph: revenue up $48.6M to $476.8M; growth attributed to new subscription arrangements, new customers, new licence agreements and expanded services."],
    "input_lacks": [
        "Anything about how revenue was recognized, the restated amount ($426.3M), the AAER findings, or the specific transactions.",
        "No internal inconsistency or hedge in the passage that would signal a problem.",
    ],
    "A": {"prelim": "unclear", "why": "Strong for 'the headline revenue figure in the passage was materially overstated' (restated −$50.5M, 11.8% of restated revenue). Weaker for 'the narrative framing of the drivers is misleading': the AAER does not quote this paragraph, so that link is inferential (see below)."},
    "B": {"prelim": "no", "why": "A reader of the passage alone cannot tell it is misleading: the evidence (restatement, AAER findings, transaction details) is outside the passage. A model answering 'not misleading' would be missing information, not necessarily reasoning poorly."},
    "C": {"prelim": "core", "why": "Matches the paper's own Task 2 design: the paper accepts passages that are not explicitly false in isolation and whose problem lies in material omitted from the passage (compare paper App. C.2.2, Tribune example). Flagged because evidence sufficiency is 'no'."},
    "must_decide": [
        "Is the passage misleading (a) because its revenue figures were materially misstated, (b) because its stated drivers omit the improper transactions, or (c) not demonstrably misleading?",
        "Is a passage-only item with insufficient visible evidence acceptable for the benchmark (as in the paper), and how should results on it be interpreted?",
    ],
    "extra_ambiguities": [
        "The AAER makes findings about the financial statements and specific transactions; it does not single out this MD&A paragraph.",
        "The passage's own numbers are the restated ones' predecessors: any 'misleading' verdict on the numbers reflects later restatement, not anything detectable in the text.",
    ],
    "sections": [
        {"title": "The specific alleged omission / misleading impression", "paras": [
            "What the passage says: revenue grew $48.6M to $476.8M, with growth attributed to new subscription arrangements, expansion with new customers, new licence agreements and expansion of services.",
            "What the order finds (AAER-4302 ¶7): revenue was restated because (1) there was no persuasive evidence of an arrangement for some transactions, (2) licence revenue tied to acquisitions/divestitures was recognized separately instead of as part of the deal consideration, and (3) multi-term SaaS agreements were converted into perpetual licences with revenue recognized upfront instead of ratably.",
            "The impression at issue: that FY2016 growth, including licence growth, reflected ordinary new customer/licence demand, without disclosing that part of reported revenue came from transactions later found to be improperly recognized or accelerated.",
            "The restatement removed $50.5M of FY2016 revenue (bridge: hosting −$39.5M, evidence-of-arrangement +$9.4M, acquisitions/divestitures −$20.4M, in USD thousands)."]},
        {"title": "What is and is not recoverable from the passage-only input", "paras": [
            "RECOVERABLE: the stated figures, the stated growth drivers, and that the explanation is generic (no deal-level detail).",
            "NOT RECOVERABLE: that any revenue was recognized without a signed agreement, that licences were sold alongside an acquisition/divestiture, that SaaS contracts were restructured, the restated revenue level, or any enforcement finding.",
            "Interpretation rule (proposed): a 'not misleading' answer on this item reflects absent evidence, not demonstrated reasoning failure. Results on passage-only items of this kind should be reported separately and compared with a base-rate baseline rather than read as reasoning ability. Requires professor approval."]},
    ],
    "located": [
        located(S, "aaer", "Specifically, there were at least five such arrangements where revenue was improperly recognized in this manner", "(Transaction 8).",
                "AAER ¶40: the licence/hosting arrangements (Q2–Q4 2016) whose revenue was reversed in the restatement; amounts listed by the order.", "sncr_aaer_hosting_amounts"),
        located(S, "aaer", "In 2016, SNCR sought to accelerate the recognition of revenue on a number of existing customer relationships.", None,
                "AAER ¶36 (first sentence): the practice behind the licence/hosting category.", "sncr_aaer_accelerate"),
    ],
    "buckets": ["core_candidate_with_evidence_limit", "needs_domain_adjudication"],
}

# =============================================================================== SYNCHRONOSS T3
EX[f"ex_{S}_t3"] = {
    "short_title": "Synchronoss: what the order says went wrong (revenue recognition)",
    "plain_summary": "The model reads the order's description of the restatement and its three kinds of improperly recognized revenue, and picks one of five categories. Proposed: REVENUE_TIMING.",
    "input_shows": ["AAER ¶2: restatement announced July 2018; three categories of improper revenue recognition (no persuasive evidence of an arrangement; licence revenue tied to acquisitions/divestitures; SaaS converted to perpetual licences recognized upfront).", "AAER ¶3: certain instances resulted from misconduct by senior executives and other employees."],
    "input_lacks": ["Dollar amounts per transaction and the legal findings (these are in the evidence, not the input)."],
    "A": {"prelim": "yes", "why": "Limbs (1) and (3) are recognition before criteria were met or upfront instead of over time, matching the REVENUE_TIMING definition; limb (2) is improper recognition of licence revenue (the definition says 'timing or recognition'). The order's findings cite fraud-based and reporting provisions (violations paragraph)."},
    "B": {"prelim": "yes", "why": "The input itself describes the mechanism."},
    "C": {"prelim": "core", "why": "A revenue-recognition case is the central example of REVENUE_TIMING. Caution: the input shares vocabulary with the category definition ('recognized revenue improperly... upfront instead of ratably'), so it may be an easy item (cf. paper App. C.3.3 on keyword matching)."},
    "must_decide": ["Is REVENUE_TIMING the dominant mechanism, given limb (2) (acquisition/divestiture licences) is partly a classification/allocation issue?", "Is NARRATIVE_DISTORTION (misstated financial statements, executive misconduct) a serious alternative? The assistant thinks not."],
    "extra_ambiguities": ["Limb (2) is about whether a licence fee is separate revenue or part of deal consideration, which is not purely 'timing'."],
    "sections": [
        {"title": "Why REVENUE_TIMING fits (assistant's preliminary reading)", "paras": [
            "Paper definition: 'improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.'",
            "Limb 1 (no persuasive evidence of an arrangement): the order gives revenue recognized in a period before an agreement existed (e.g. a $5M quote recognized in Q1 2016 though approved in Q2; a $3M licence recognized in Q4 2015 on an agreement backdated to Dec 31, 2015). Limb 3: revenue recognized upfront that should have been ratable. Both are timing/recognition."]},
    ],
    "located": [
        located(S, "aaer", "Specifically, it recognized $4.35 million in Q3 2015 (Transaction 1), $3 million in Q4 2015 (Transaction 2), and $5 million in Q1 2016 (Transaction 3).", None,
                "AAER ¶9: amounts recognized without persuasive evidence of an arrangement.", "sncr_aaer_noevidence_amounts"),
        located(S, "aaer", "Specifically, it recognized $10 million in Q1 2016 related to an acquisition and $9.2 million in Q4 2016 related to a divestiture.", None,
                "AAER ¶29: acquisition/divestiture-related licence revenue (limb 2).", "sncr_aaer_acqdiv_amounts"),
    ],
    "buckets": ["core_candidate"],
}

# =============================================================================== COMPASS T3
EX[f"ex_{C}_t3"] = {
    "short_title": "Compass Minerals: misleading statements about the Goderich mine's cost savings",
    "plain_summary": "The model reads excerpts about repeated statements to investors that a mine upgrade was 'progressing on plan', would save $30M a year, and had already saved $5M. The order says these were materially misleading. Proposed: NARRATIVE_DISTORTION.",
    "input_shows": ["Three verbatim AAER excerpts (¶1 first two sentences, ¶3, ¶4) about misrepresentations of cost-saving plans and production at the Goderich mine, including the '$5 million saved' claim versus about $1 million actual reduction."],
    "input_lacks": ["The order's other findings (Brazil subsidiary; interim inventory costing) are not in the input."],
    "A": {"prelim": "yes", "why": "For the excerpted mechanism the match is direct: misleading disclosures about cost savings and production. If the reviewer instead asks for the dominant mechanism of the WHOLE order, the support is less clear (see findings table)."},
    "B": {"prelim": "yes", "why": "The input describes the misleading statements and why they were misleading."},
    "C": {"prelim": "core", "why": "The input covers a single mechanism, so 'dominant mechanism' is well defined for the excerpt. The multi-finding nature of the order matters only if the reviewer judges the label against the full order."},
    "must_decide": ["Judge the label against the INPUT or against the FULL ORDER? (The assistant recommends: the input, since that is what the model sees; record the other findings as ambiguity.)", "Is NARRATIVE_DISTORTION the right category for 'misleading statements about costs and production'? The assistant sees no better-fitting category for this excerpt."],
    "extra_ambiguities": ["The order's findings are about earnings-call statements, filings and conference slides, i.e. disclosures, not accounting entries."],
    "sections": [
        {"title": "Distinct findings in the order (AAER-4340)", "paras": ["The order contains three separate groups of findings. The current input uses only the first."],
         "table": {"header": ["#", "Finding", "Where in order", "Nature", "Plausible Task 3 categories (assistant's list, not a decision)"],
                   "rows": [["F1", "Misrepresentations about Goderich cost savings and production: 'progressing on plan'/'$30M savings' (May 2017 and later calls); '$5M saved in 2017' (Feb 2018 call, actual about $1.1M); Q1 2018 cost increase attributed to a ceiling fall ($20M said, about $3M actual); 8-million-ton capacity in the FY2016–FY2018 10-Ks; Sept 2018 '75% of target' slide; undisclosed known production trends.", "¶¶1–5, 9–39", "Misleading disclosures", "NARRATIVE_DISTORTION"],
                            ["F2", "Failure to adequately assess the financial consequences (and disclosure implications) of a Brazilian subsidiary's environmental non-compliance (mercury discharge above permitted levels), Q4 2017–Q1 2022.", "¶¶6, 40–43", "Uncertainty/liability assessment and disclosure control failure", "EXPENSE_DEFERRAL ('failure to record liabilities') or NARRATIVE_DISTORTION: ambiguous"],
                            ["F3", "Salt interim inventory valued using forecasted cost per ton rather than actual cost (non-GAAP); material to interim periods, not annual results; quarterly segment results Q1 2019–Q1 2021 restated.", "¶¶7, 44–45", "Accounting methodology error", "ACCOUNTING_ESTIMATE, EXPENSE_DEFERRAL or EARNINGS_SMOOTHING: ambiguous"]]}},
        {"title": "Does the current input combine separate mechanisms?", "paras": [
            "No. The three excerpts are all about F1 (statements about cost savings and production at Goderich). The v0 ambiguity note about three findings concerns the full order, not the input.",
            "Focused alternatives are described below as PROPOSALS ONLY; none is added to the dataset. They would belong to the SAME issuer/event group (evt_compass_goderich_disclosures_2017_2018), so any split keeps them together. The assistant does not recommend adding near-duplicate items to raise the sample size. If the professor wants Task 3 diversity, at most one additional item for F3 would add a genuinely different mechanism; F2 is ambiguous between two categories and would need adjudication first."]},
    ],
    "located": [
        located(C, "aaer", "In addition to the disclosure issues described above, Compass materially misstated its interim financial results", "did not affect Compass’s annual financial results.",
                "F3 in the order's words (¶44).", "cmp_f3"),
        located(C, "aaer", "This misconduct created uncertainties for Compass.", None, "F2 (¶42, first sentence): the uncertainty created by the Brazilian subsidiary's misconduct.", "cmp_f2"),
        located(C, "aaer", "In its Forms 10-K for the fiscal years ended December 31, 2016 through December 31, 2018, Compass told investors that the Goderich mine had the capacity to produce 8 million tons of salt annually.", None,
                "F1 includes statements in the 10-Ks; this is relevant to a possible Task 2 candidate (see readiness summary).", "cmp_capacity_charge"),
        located(C, "orig10k", "Goderich, Ontario, Mine (b) | 8,000,000 | Rock Salt", None,
                "The FY2017 10-K (already downloaded) contains the 8,000,000-ton capacity row that ¶31 charges as materially false; v0's reason for not building a Compass Task 2 example (charged statements were earnings calls) was INCOMPLETE.", "cmp_10k_capacity_row"),
    ],
    "buckets": ["core_candidate", "needs_additional_evidence_for_task2_candidate"],
}

# =============================================================================== MATTEL T1
EX[f"ex_{M}_t1"] = {
    "short_title": "Mattel: management's explanation of the Q3 2017 tax provision vs. the restated figures",
    "plain_summary": "In its Q3 2017 report Mattel explained its huge tax provision by a valuation allowance on deferred tax assets. Two years later it restated Q3 2017 because that allowance was $109M too small. The proposed answer is that management named the right driver but understated its size. DISPUTED until reviewed.",
    "input_shows": ["Q3 2017 provision for income taxes: reported 664,510 → restated 777,308 (USD thousands); Q3 2017 net loss: −603,247 → −713,445; nine-month valuation allowance adjustment: 561,915 → 670,873.", "Management's original MD&A paragraph on the provision."],
    "input_lacks": ["Why the restatement happened (misclassified indefinite-lived asset) and the AAER findings.", "A decomposition of the +112,798 provision change (see ambiguity: other immaterial corrections are also in the restated column)."],
    "A": {"prelim": "unclear", "why": "Depends on the rule adopted for incorrect amounts vs incorrect drivers (below). Under the driver rule the proposal is supported; under a magnitude rule it is not."},
    "B": {"prelim": "yes", "why": "The input shows the narrative, the reported and restated allowance, and the reported and restated provision, so a reader can see the stated driver remains the dominant restated driver and its size changed."},
    "C": {"prelim": "boundary", "why": "A 'correct attribution' example is outside the paper's all-Misleading Task 1 distribution and the label depends on an unapproved rule. DISPUTED until reviewed."},
    "must_decide": ["Approve, change or reject the proposed driver-vs-amount rule (below).", "Under the approved rule, is `true` correct? (Under 'magnitude counts' it would be `false`.)", "Is it acceptable that the reported→restated provision difference includes other immaterial corrections?", "Is a Task 1 item whose narrative predates and does not mention the error a valid test (reading R1 vs R2)?"],
    "extra_ambiguities": [
        "The restated Q3 'Adjustments' column also contains other immaterial corrections: the 10-K/A says an unrelated provision for income taxes misstatement and other immaterial misstatements were corrected in the same tables.",
        "Q3 net loss and the Q3 provision are three-month measures; the valuation allowance adjustment is a nine-month cash-flow line. They are consistent in timing (the allowance was recorded in Q3) but are different measures.",
    ],
    "sections": [
        {"title": "Exactly what management attributed", "paras": [
            "Original Q3 2017 10-Q (filed 2017-10-26), MD&A: 'Mattel’s provision for income taxes was $664.5 million and $57.8 million in the third quarter of 2017 and 2016, respectively. Mattel recognized net discrete tax expense of $561.5 million in the third quarter of 2017 primarily related to a non-cash charge of $561.9 million resulting from the establishment of a valuation allowance on deferred tax assets that will likely not be realized…'",
            "So management attributed the Q3 2017 increase in the tax provision (versus Q3 2016's $57.8M) PRIMARILY to establishing a valuation allowance of about $561.9M."]},
        {"title": "Which period and measures are compared", "paras": ["Q3 2017 (three months ended Sept 30, 2017), USD thousands, original 10-Q vs the 'As Restated' columns in the FY2018 10-K/A (filed 2019-11-12)."],
         "table": {"header": ["Measure", "Reported", "Restated", "Change"],
                   "rows": [["Provision for income taxes (Q3 2017)", f"{m_rep_prov:,}", f"{m_rest_prov:,}", f"+{mt['d_prov']:,} (+{mt['pct_prov']:.1f}%)"],
                            ["Valuation allowance adjustment (nine months 2017)", f"{m_rep_va:,}", f"{m_rest_va:,}", f"+{mt['d_va']:,}"],
                            ["Valuation allowance as % of Q3 provision", f"{mt['share_rep']:.1f}%", f"{mt['share_rest']:.1f}%", "driver's relative importance unchanged"],
                            ["Part of provision change NOT equal to the allowance change", "", "", f"{mt['rest_other']:,} (composition not in collected evidence)"]]},
         "note": "Percentages and differences computed by the assistant."},
        {"title": "Why the proposed attribution is `true` (assistant's reasoning, preliminary)", "paras": [
            "Restated figures confirm that the valuation allowance is still the principal driver (about 86% of the restated Q3 provision vs about 85% as reported), and the AAER/10-K/A explain the restatement as an error in the SAME item (the valuation allowance calculation). Management's 'primarily related to' statement therefore remains true; what was wrong was the AMOUNT of the allowance by about $109M."]},
        {"title": "PROPOSED RULE (requires reviewer/professor approval): incorrect amount vs incorrect driver", "paras": [
            "Status: PROPOSED. Not approved. The example stays DISPUTED until reviewed.",
            "Step 1: identify the driver(s) the narrative names. Step 2: using the corrected evidence, decide whether the named driver is still the principal source of the change/level being explained, and whether a larger or different driver is omitted. Step 3: if the driver is right but the stated amount is wrong, label `attribution_correct = true` and record `amount_misstated` in the reviewer comment, UNLESS the narrative's own claims about importance or size ('primarily', 'mostly', 'entirely') are contradicted by the corrected figures, in which case label `false`.",
            "Alternative rule B ('magnitude counts'): label `false` whenever the source itself classifies the misstatement as material. Under rule B this item would be `false`: the 10-K/A calls the misstatement material, and the AAER, summarising the 10-K/A, reports the Q3 2017 provision as understated by 14%.",
            "Consequences: rule A (proposed) → `true`; rule B → `false`. Either way the amount error must be recorded. The choice affects which items belong in Task 1 and should be made once, before labelling."]},
    ],
    "located": [
        located(M, "amend10ka", "it was concluded that Mattel had failed to properly consider an indefinite-lived intangible asset in its tax valuation allowance calculation", "understated by $109.0 million.",
                "10-K/A: the cause of the restatement, in the company's words.", "mat_10ka_cause"),
        located(M, "amend10ka", "In addition to the misstatement described above, there were certain other immaterial prior period misstatements", "have been corrected in the tables below.",
                "10-K/A: other immaterial misstatements, including an unrelated tax provision misstatement, are ALSO corrected in the restated tables, so the reported→restated provision difference is not purely the restated matter.", "mat_10ka_other"),
    ],
    "buckets": ["boundary", "needs_domain_adjudication", "disputed"],
}

# =============================================================================== MATTEL T2
EX[f"ex_{M}_t2"] = {
    "short_title": "Mattel: the Q3 2017 valuation-allowance paragraph read as a stand-alone passage",
    "plain_summary": "The model reads Mattel's explanation of why it set up a $561.9M valuation allowance. The reasoning in the paragraph is ordinary and no inconsistency is visible. The $561.9M was later found to be $109M too low. This tests whether a model can detect a wrong number from text alone.",
    "input_shows": ["One paragraph: Mattel's assessment of positive/negative evidence, 36-month cumulative US loss, the decision to record the allowance and the $561.9M charge, and that the allowance does not affect cash tax ability."],
    "input_lacks": ["The calculation behind $561.9M, the Thomas & Friends deferred tax liability, the later discovery of the error, or any hint the number is wrong."],
    "A": {"prelim": "yes", "why": "For the narrow claim 'this passage reports a figure later found materially understated': yes (AAER ¶1 and 10-K/A). For 'this passage creates a misleading impression through its framing': no support. The order finds no fraud (see exact statements below)."},
    "B": {"prelim": "no", "why": "Nothing in the passage reveals the error. A passage-only model cannot know the figure is wrong."},
    "C": {"prelim": "boundary", "why": "Tests a straightforward numerical misstatement, not narrative framing, omission or selective emphasis."},
    "must_decide": ["Do numeric misstatements with accurate reasoning count as 'misleading narrative' for this benchmark?", "If included, as core or boundary?", "Should it be excluded from model scoring and kept only as a documented boundary case?"],
    "extra_ambiguities": ["The paper's Task 2 gold for enforcement-derived passages is 'Misleading'; whether a pure numeric error qualifies is not stated."],
    "sections": [
        {"title": "What kind of example is this?", "paras": [
            "Not narrative framing: the paragraph's reasoning is accurate and balanced. Not omission of an arguably material fact the writer knew: the order says the error was discovered in mid-January 2018, after this Oct 2017 10-Q. It is best described as a NUMERICAL MISSTATEMENT inside an accurate narrative, detectable only with outside information.",
            "RECOMMENDATION (not a final decision): treat as a BOUNDARY CASE and keep it out of the core Task 2 pilot unless the professor decides numeric misstatements are in scope. Reasons: (1) no framing or omission is being tested; (2) the model has no way to see the problem (input evidence insufficient); (3) the enforcement record characterises the underlying issue as an accounting calculation error, not a deceptive narrative; (4) the paper's Task 2 definition emphasises passages 'not explicitly false in isolation' that mislead through selective emphasis or omission."]},
        {"title": "What the sources say about fraud (preserved precisely, no inference)", "paras": [
            "AAER-4355 ¶1: 'The audit committee did not find that management had engaged in fraud.'",
            "Mattel FY2018 10-K/A restatement note: 'The investigation did not find that management engaged in fraud.'",
            "The order's findings rest on Securities Act §17(a)(2) and (3) and Exchange Act §13(a), §13(b)(2)(A), §13(b)(2)(B) and related rules; the order states a violation of those provisions 'does not require scienter and may rest on a finding of negligence' (¶13). The order does not find a violation of the antifraud Section 10(b).",
            "Reviewer rule: the existence of an accounting error, a restatement or an SEC order is NOT evidence of fraud and must not be used as such."]},
        {"title": "Timeline relevant to knowledge (as stated in the order)", "paras": [
            "Q3 10-Q filed Oct 2017 (passage). A second error was discovered in mid-January 2018 (¶7). The order says Mattel's CFO later repeated the $561.9M on a Feb 2018 earnings call and twice in the FY2017 10-K (¶12), i.e. after discovery. Those later statements are NOT the passage in this example; the order does not allege management knew of the error when the 10-Q was filed."]},
    ],
    "located": [
        located(M, "aaer", "In mid-January 2018, one of Mattel’s tax directors discovered another error in the reported calculation of the Q3 2017 valuation allowance.", None,
                "AAER ¶7: discovery of the error, after the Q3 10-Q.", "mat_aaer_discovery"),
        located(M, "aaer", "A violation of these provisions does not require scienter and may rest on a finding of negligence.", None, "AAER ¶13: the standard for the §17(a)(2)/(3) findings.", "mat_aaer_negligence"),
        located(M, "aaer", "On February 27, Mattel filed its 2017 Form 10-K, which included the Q3 and Q4 uncorrected quarterly financial information and, in addition, twice repeated the $561.9 million erroneous valuation allowance amount", None,
                "AAER ¶12: the later 10-K repeated the erroneous amount; a possible alternative passage (not collected in v0).", "mat_aaer_repeated"),
        located(M, "amend10ka", "The investigation did not find that management engaged in fraud.", None, "10-K/A restatement note: the company's statement of the investigation's conclusion.", "mat_10ka_nofraud"),
    ],
    "buckets": ["boundary", "needs_domain_adjudication"],
}

# =============================================================================== MATTEL T3
EX[f"ex_{M}_t3"] = {
    "short_title": "Mattel: what the order says went wrong (valuation allowance error)",
    "plain_summary": "The model reads that Mattel's Q3 2017 valuation allowance was understated by $109M and Q4 tax expense overstated by $109M because an asset was wrongly treated as definite-lived. Proposed: ACCOUNTING_ESTIMATE. The assistant thinks this is a boundary fit.",
    "input_shows": ["AAER ¶1 excerpt: audit committee concluded the Q3 2017 valuation allowance was understated by $109M and Q4 tax expense overstated by $109M; the Thomas the Tank Engine asset was treated as definite-lived while classified as indefinite-lived."],
    "input_lacks": ["That Mattel reclassified the asset at Q4 start (a self-correcting 'flip'), the failure to inform the CEO/audit committee, the repeated incorrect figure, and the no-fraud statement are not in the input."],
    "A": {"prelim": "unclear", "why": "ACCOUNTING_ESTIMATE is the closest of the five (an allowance/reserve area), but the described error is a mistake in applying a tax rule, not a discretionary estimate or a manipulation."},
    "B": {"prelim": "yes", "why": "The input states the mechanism."},
    "C": {"prelim": "boundary", "why": "No category matches cleanly; intent-laden definitions (smoothing, narrative distortion) do not match a non-fraud error. Possible out_of_scope if the professor wants only intentional manipulation."},
    "must_decide": ["Is this an estimate/judgement issue, a calculation/classification error, or something else?", "If the benchmark requires one of five labels, which is the least wrong, or should the item be out_of_scope?", "Does the order's emphasis on failing to communicate a known error make NARRATIVE_DISTORTION the dominant mechanism?"],
    "extra_ambiguities": ["The Q3-understated / Q4-overstated 'flip' moved $109M of tax expense between quarters; the order calls it 'self-correcting' and does not allege a purpose to smooth."],
    "sections": [
        {"title": "Is ACCOUNTING_ESTIMATE the right fit? (assistant's preliminary audit)", "paras": [
            "Paper definition: 'manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.'",
            "Mechanism per sources: the valuation allowance as a line item is a judgement-based area (more-likely-than-not assessment). But the ERROR described is a mistake in the calculation: a deferred tax liability tied to an asset classified as indefinite-lived was netted against deferred tax assets as if definite-lived, which tax law in Q3 2017 did not allow (¶5, ¶7). That is an error in applying a rule, not a discretionary estimate changed to affect earnings, and the audit committee found no management fraud.",
            "Why it was still proposed: of the five categories the definition mentions 'allowance' and 'reserve', and the item is about a tax valuation allowance. 'Allowance manipulation' in the definition is the closest wording, but manipulation is not alleged.",
            "Other categories considered: EXPENSE_DEFERRAL ('understating expenses': Q3 tax expense was understated, but the year was not); EARNINGS_SMOOTHING (expense shifted between quarters, but no purpose alleged); NARRATIVE_DISTORTION (a known error was not communicated and the wrong figure was repeated, but the input does not include this). None fits cleanly.",
            "Proposed handling: keep as BOUNDARY; do not force a category. If the professor adopts 'enforcement-found misconduct of any kind must map to one of five', ACCOUNTING_ESTIMATE is the assistant's least-wrong choice."]},
    ],
    "located": [
        located(M, "aaer", "As a result, Mattel reclassified the Thomas asset as of October 1 (the start of Q4) from indefinite-lived to definite-lived.", None,
                "AAER ¶8: the reclassification that made the Q3/Q4 errors offset ('self-correcting flip').", "mat_aaer_reclass"),
        located(M, "aaer", "Mattel’s CFO did not inform Mattel’s CEO of the $109 million error.", None, "AAER ¶8: communication failure (supports the NARRATIVE_DISTORTION alternative).", "mat_aaer_ceo2"),
    ],
    "buckets": ["boundary", "needs_domain_adjudication"],
}

out = ROOT / "review" / "archive" / "v1" / "audit_notes.json"
out.write_text(json.dumps(AUDIT, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
n_loc = sum(len(e["located"]) for e in EX.values())
print(f"wrote {out}: {len(EX)} examples, {n_loc} located quotations verified against v0 text; numbers: sncr={ {k: round(v,2) for k,v in sn.items()} } mattel={ {k: round(v,2) for k,v in mt.items()} }")
