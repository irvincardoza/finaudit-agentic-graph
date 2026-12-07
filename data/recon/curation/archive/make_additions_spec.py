"""Generate curation/archive/additions_v1.json: two additional cases (Kraft Heinz, Rollins) discovered via the third-party HF inventory and
VERIFIED against SEC originals (quotes cut from downloaded documents). Only supported draft examples are built; unsupported tasks are
recorded with reasons. All labels/explanations are UNREVIEWED drafts. No LLM/API call.

    PYTHONPATH=src uv run --no-sync python curation/archive/make_additions_spec.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "curation" / "archive"))
from make_pilot_spec import AAER_DOCTYPE, ev, span, settle, client  # noqa: E402
from afbrecon.sec.client import filing_document_url  # noqa: E402

STATUS = ("Findings made pursuant to the respondents' Offers of Settlement, accepted by the Commission; respondents consented to the order "
          "without admitting or denying the findings (except jurisdiction). Not binding on any other person.")
K_AAER = "https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf"
K_10K17 = filing_document_url("1637459", "0001637459-18-000015", "form10-k2017.htm")
K_10K18 = filing_document_url("1637459", "0001637459-19-000049", "form10-k2018.htm")
R_AAER = "https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf"
R_10Q = filing_document_url("84839", "0001552781-16-001596", "e00254_rol-10q.htm")
HF = "WaguyMZ/Financial_statements_fraud_dataset@b4c976c8 (discovery only; third-party text not used as evidence or gold)"


def build() -> dict:
    cases = []
    # ============================================================== Kraft Heinz
    k1 = span(K_AAER, "This matter concerns a multi-year expense management scheme", "a key performance metric for investors.")
    k2 = span(K_AAER, "In accordance with accounting principles generally accepted in the United States", "in order to improperly recognize costs savings prematurely.")
    k3 = span(K_AAER, "Over the Relevant Period, KHC entered into approximately 59 transactions", "approximately $50 million higher than reported.")
    cases.append({
        "case_id": "case_khc_aaer4248", "issuer_name": "The Kraft Heinz Company", "cik": "1637459",
        "cik_verification": {"method": "Third-party CIK (HF dataset) matched to EDGAR submissions entity name; AAER-cited June 2019 10-K restatement matched by date to accession 0001637459-19-000049",
                             "edgar_name": "Kraft Heinz Co", "status": "verified_by_name_and_filing_date", "discovery": HF},
        "event_group_id": "evt_kraftheinz_procurement_expense_management_2015_2018",
        "aaer": {"number": "AAER-4248", "date": "2021-09-03", "url": K_AAER, "release_no": "33-10977", "file_no": "3-20523", "document_type": "Corrected " + AAER_DOCTYPE, "status": STATUS},
        "affected_periods": ["Q4 2015 - FY2018 (relevant period per order)", "restated: FY2015, FY2016, FY2017, Q1-Q3 2018"],
        "documents": [
            {"key": "aaer", "kind": "AAER", "url": K_AAER, "document_date": "2021-09-03", "form": "AAER order (corrected)"},
            {"key": "orig10k", "kind": "10-K", "cik": "1637459", "accession": "0001637459-18-000015", "document": "form10-k2017.htm", "document_date": "2018-02-16", "form": "10-K FY2017 (original)"},
            {"key": "rest10k", "kind": "10-K", "cik": "1637459", "accession": "0001637459-19-000049", "document": "form10-k2018.htm", "document_date": "2019-06-07", "form": "10-K FY2018 (contains the restatement of FY2015-FY2018 quarters)"}],
        "evidence": [
            ev("khc_a", "aaer", "input_source", k1, "AAER summary para 1"), ev("khc_b", "aaer", "input_source", k2, "AAER summary para 2"), ev("khc_c", "aaer", "input_source", k3, "AAER summary para 3"),
            ev("khc_restate", "aaer", "label_support", span(K_AAER, "These misleading transactions, along with numerous other misstated accounting entries", "as reflected in the restatement."), "AAER para 4: restatement scope and size"),
            ev("khc_hdr", "aaer", "label_support", span(K_AAER, "ACCOUNTING AND AUDITING ENFORCEMENT Release No. 4248 / September 3, 2021"), "Release identification"),
            ev("khc_settle", "aaer", "label_support", span(K_AAER, "have submitted Offers of Settlement", "which are admitted"), "Allegation/finding/admission status"),
            ev("khc_cogs_orig", "orig10k", "explanation_support", "Cost of products sold | 16,529 | 16,901 | 12,577", "Original FY2017 10-K income statement: FY2017 | FY2016 | FY2015, USD millions"),
            ev("khc_cogs_rest", "rest10k", "explanation_support", span(K_10K18, "Cost of products sold | 16,529 | (44 | ) | (a)(b)(c)(g) | 16,485", "| 558 | 17,043"),
               "FY2018 10-K restatement table, FY2017: as previously reported | restatement impacts | references | as restated | ASU 2017-07 recast impact | as restated and recast (USD millions)"),
            ev("khc_fn_a", "rest10k", "explanation_support", span(K_10K18, "(a) Supplier Rebates—The correction of these misstatements resulted in an increase to cost of products sold of $94 million", "for the year ended December 30, 2017."),
               "Restatement item (a): the supplier-rebate component the AAER is about"),
            ev("khc_fn_c", "rest10k", "explanation_support", span(K_10K18, "(c) Customer Incentive Program Expense Misclassifications—As previously disclosed in March 2018", "for the year ended December 30, 2017."),
               "Restatement item (c): a DIFFERENT correction that lowers cost of products sold; offsets item (a) in the net -44"),
        ],
        "examples": [
            {"key": "t3", "task": "task3", "inputs": {"misconduct_from": ["khc_a", "khc_b", "khc_c"]}, "proposed_label": "EXPENSE_DEFERRAL",
             "proposed_explanation": "DRAFT: Supplier contracts were documented so that upfront payments tied to future commitments appeared to be same-year savings, causing cost savings (and thus cost of goods sold) to be recognized too early, i.e. expenses understated in the period; closest to the EXPENSE_DEFERRAL definition (understating expenses; delayed recognition).",
             "evidence": ["khc_a", "khc_b", "khc_c", "khc_restate", "khc_fn_a"],
             "notes": {"ambiguities": ["The mechanism is premature recognition of cost SAVINGS (a reduction in cost of goods sold), not the usual deferral of an ordinary expense; the definition's 'understating expenses' is the closest wording.",
                                       "False supplier documentation and unrealistic savings targets could support NARRATIVE_DISTORTION; no smoothing purpose is alleged, so EARNINGS_SMOOTHING is unlikely.",
                                       "The order's findings against the company are settled and not binding on others; individual-respondent findings (internal controls, §13(b)(5)) are not the subject of this item."],
                       "alternatives": ["NARRATIVE_DISTORTION"], "is_summary": False}}],
        "unsupported": {
            "task1": "PENDING, not constructed. The restated FY2017 cost of products sold combines several corrections: supplier rebates (+$94M, the AAER's subject) and a customer-incentive misclassification (-$139M), giving a net -$44M. A clean 'management's explanation vs corrected driver' comparison needs the original MD&A cost explanation (none found in the original 10-K text by keyword search) and a decomposition the collected evidence does not isolate. Comparable original/restated rows are collected as explanation_support evidence for a later decision.",
            "task2": "Not constructed: no specific misleading disclosure passage identified in the order or located in the filings in this pass."},
    })

    # ============================================================== Rollins
    r_mda = span(R_10Q, "On April 27, 2016, the Company reported its 40th consecutive quarter of improved revenue and earnings", "for the same period in 2015.")
    r1 = span(R_AAER, "This matter involves improper earnings management practices by Rollins, Inc.", "by one penny.")
    cases.append({
        "case_id": "case_rol_aaer4294", "issuer_name": "Rollins, Inc.", "cik": "84839",
        "cik_verification": {"method": "Third-party CIK (HF dataset) matched to EDGAR submissions entity name; AAER-cited Q1 2016 Form 10-Q matched to accession 0001552781-16-001596 (filed 2016-04-28)",
                             "edgar_name": "ROLLINS INC", "status": "verified_by_name_and_filing", "discovery": HF},
        "event_group_id": "evt_rollins_reserve_reductions_q1_2016_q2_2017",
        "aaer": {"number": "AAER-4294", "date": "2022-04-18", "url": R_AAER, "release_no": "33-11052", "file_no": "3-20824", "document_type": AAER_DOCTYPE, "status": STATUS},
        "affected_periods": ["Q1 2016", "Q2 2017"],
        "documents": [
            {"key": "aaer", "kind": "AAER", "url": R_AAER, "document_date": "2022-04-18", "form": "AAER order"},
            {"key": "orig10q", "kind": "10-Q", "cik": "84839", "accession": "0001552781-16-001596", "document": "e00254_rol-10q.htm", "document_date": "2016-04-28", "form": "10-Q Q1 2016 (original; the order says it contained misstated net income and EPS)"}],
        "evidence": [
            ev("rol_mda", "orig10q", "input_source", r_mda, "Q1 2016 10-Q MD&A overview paragraph", "MD&A"),
            ev("rol_a1", "aaer", "input_source", r1, "AAER summary para 1"),
            ev("rol_a2", "aaer", "label_support", span(R_AAER, "As a result of such conduct, Rollins reported misstated net income and EPS", "regarding its EPS performance in those two quarters."), "AAER para 2: the order's statement that Q1 2016 / Q2 2017 disclosures were false and misleading"),
            ev("rol_a7", "aaer", "label_support", span(R_AAER, "For example, in the first quarter of 2016, Rollins issued an earnings release", "consecutive quarter of improved revenues and earnings[.]”"), "AAER para 7: the earnings-release 'consecutive quarter' claim for Q1 2016"),
            ev("rol_a18", "aaer", "label_support", span(R_AAER, "As a result of the inadequately supported adjustments to the termite, medical, and outside services reserves", "by one penny."), "AAER para 18: reported EPS $0.15 vs $0.14 without the reserve reductions"),
            ev("rol_a16", "aaer", "label_support", span(R_AAER, "Later that same day, on April 8, 2016, Northen directed a $1.3 million reduction of the termite reserve account."), "AAER para 16: the reserve reduction"),
            ev("rol_cookie", "aaer", "label_support", span(R_AAER, "“Cookie jar” reserve accounting is a practice by which companies manipulate earnings", "inflate its actual earnings.”)"), "Order footnote 3 defines cookie-jar reserve accounting (relevant to the EARNINGS_SMOOTHING vs ACCOUNTING_ESTIMATE overlap)"),
            ev("rol_hdr", "aaer", "label_support", span(R_AAER, "ACCOUNTING AND AUDITING ENFORCEMENT RELEASE Release No. 4294 / April 18, 2022"), "Release identification"),
            ev("rol_settle", "aaer", "label_support", span(R_AAER, "have submitted Offers of Settlement", "which are admitted"), "Allegation/finding/admission status"),
        ],
        "examples": [
            {"key": "t2", "task": "task2", "inputs": {"passage_from": ["rol_mda"]}, "proposed_label": True,
             "proposed_explanation": "DRAFT: The passage presents Q1 2016 as the 40th consecutive quarter of improved revenue and earnings, with EPS up from $0.14 to $0.15. The order finds Q1 2016 net income and EPS were misstated because reserves were reduced to reach consensus; without the reductions EPS would have been $0.14, equal to the prior-year quarter.",
             "evidence": ["rol_mda", "rol_a2", "rol_a7", "rol_a18", "rol_a16"],
             "notes": {"ambiguities": ["Decisive evidence (the reserve reductions and the $0.14 counterfactual) is NOT in the passage; a passage-only reader cannot detect the problem.",
                                       "The documented problem concerns the reported EPS figure and the 'improved earnings' impression; the passage's net-income comparison ($31.9M vs $30.3M) may still have been an improvement without the reductions (not computed in the collected evidence).",
                                       "Numeric-misstatement boundary: like Mattel Task 2, but here the order describes intentional earnings management by the CFO."],
                       "alternatives": [], "is_summary": False}},
            {"key": "t3", "task": "task3", "inputs": {"misconduct_from": ["rol_a1"]}, "proposed_label": "EARNINGS_SMOOTHING",
             "proposed_explanation": "DRAFT: The CFO directed reductions to corporate-level reserves at quarter-end so reported EPS would meet analyst consensus (a 'cookie-jar' reserve practice), matching the EARNINGS_SMOOTHING definition's mention of cookie-jar reserves and meeting performance targets.",
             "evidence": ["rol_a1", "rol_cookie", "rol_a16"],
             "notes": {"ambiguities": ["Strong overlap with ACCOUNTING_ESTIMATE, whose definition lists 'improper reserve releases' and 'allowance manipulation'. Both definitions describe this conduct; the choice turns on whether the dominant mechanism is the reserve estimate or the target-driven earnings management. Reviewer judgement required.",
                                       "The order describes reserve reductions in two separate quarters to hit EPS targets; it does not describe income being shifted between periods as in classic smoothing."],
                       "alternatives": ["ACCOUNTING_ESTIMATE"], "is_summary": False}}],
        "unsupported": {
            "task1": "Not constructed: the order does not describe a restatement or corrected financial statements, so there is no corrected financial evidence to compare with management's explanation; none was collected."},
    })

    return {
        "spec_version": 1, "name": "additions_v1",
        "generated_by": "curation/make_additions_spec.py (quotes cut from downloaded SEC documents between anchors)",
        "drafting_agent": "Claude Code (LLM). All labels/explanations are UNREVIEWED drafts.",
        "xbrl_checks": [],
        "cases": cases,
        "candidate_log": [
            {"aaer": "AAER-4248", "issuer": "The Kraft Heinz Co.", "decision": "accepted (Task 3 only; Task 1 pending)", "reason": "Clear restatement and mechanism (premature recognition of procurement cost savings); Task 1 comparison is confounded by offsetting restatement items."},
            {"aaer": "AAER-4294", "issuer": "Rollins, Inc.", "decision": "accepted (Tasks 2 and 3)", "reason": "Cookie-jar reserve mechanism absent from v0; specific 10-Q passage; Task 3 overlaps two categories."},
        ],
        "discovery_http_notes": ["Discovery source was the third-party HF file (separate record in curation/candidates); SEC originals were fetched through the shared client: HTTP 200, no retries or denials in this pass."],
        "not_reviewed_listed_only": [],
    }


if __name__ == "__main__":
    spec = build()
    out = ROOT / "curation" / "archive" / "additions_v1.json"
    out.write_text(json.dumps(spec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {out}: {len(spec['cases'])} cases, {sum(len(c['evidence']) for c in spec['cases'])} quotations; HTTP events: {client.events}")
