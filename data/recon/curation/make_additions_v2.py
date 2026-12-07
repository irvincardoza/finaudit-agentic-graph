"""Generate curation/additions_v2.json: five NEW issuer/events verified against SEC originals (HCSG, UPS, Elanco, BBSI, Plug Power).
Quotes are cut from downloaded SEC documents between anchors (never hand-typed). All labels/explanations are UNREVIEWED drafts written by the
coding assistant; no LLM/API call. Candidates were chosen from curation/candidates/candidate_inventory.json (HF discovery + SEC AAER URLs) and
re-ranked by curation/rank_candidates.py; the five existing issuers (Synchronoss, Compass, Mattel, Kraft Heinz, Rollins) were excluded to limit overlap.

    PYTHONPATH=src uv run --no-sync python curation/make_additions_v2.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "curation"))
from make_pilot_spec import AAER_DOCTYPE, client, ev, flat, span  # noqa: E402
from afbrecon.sec.client import filing_document_url  # noqa: E402

SETTLE_ONE = ("Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the order without admitting or denying "
              "the findings (except jurisdiction). Not binding on any other person.")
SETTLE_MANY = SETTLE_ONE.replace("Respondent's Offer of Settlement", "the respondents' Offers of Settlement").replace("respondent consented", "respondents consented")
HF = "WaguyMZ/Financial_statements_fraud_dataset@b4c976c8 (discovery only; third-party text not used as evidence or gold)"

H_AAER = "https://www.sec.gov/files/litigation/admin/2021/33-10967.pdf"
U_AAER = "https://www.sec.gov/files/litigation/admin/2024/33-11328.pdf"
E_AAER = "https://www.sec.gov/files/litigation/admin/2024/33-11326.pdf"
E_10K = filing_document_url("1739104", "0001739104-20-000005", "elan-20191231.htm")
B_AAER = "https://www.sec.gov/files/litigation/admin/2018/33-10557.pdf"
B_10K14 = filing_document_url("902791", "0001193125-15-093444", "d838375d10k.htm")
B_10K15 = filing_document_url("902791", "0001193125-16-602543", "d62398d10k.htm")
P_AAER = "https://www.sec.gov/files/litigation/admin/2023/34-98243.pdf"


def edgar_name(cik: str) -> str:
    import json as _j
    d = _j.loads(client.get(f"https://data.sec.gov/submissions/CIK{int(cik):010d}.json").body)
    return d["name"]


def cikv(cik: str, extra: str) -> dict:
    return {"method": f"Third-party CIK (HF dataset) matched to the EDGAR submissions entity name; {extra}", "edgar_name": edgar_name(cik),
            "status": "verified_by_name_and_filing", "discovery": HF}


def case_aaer(num: str, date: str, url: str, rel: str, fileno: str, status: str, doctype: str = AAER_DOCTYPE) -> dict:
    """file_no is READ from the order text (never typed): the argument is only a cross-check."""
    import re
    t = flat(url)
    m = re.search(r"File No\. (3-\d+)", t)
    if not m or m.group(1) != fileno and fileno != "AUTO":
        raise SystemExit(f"{num}: file number in order is {m.group(1) if m else None!r}, spec said {fileno!r}")
    return {"number": num, "date": date, "url": url, "release_no": rel, "file_no": m.group(1), "document_type": doctype, "status": status}


def build() -> dict:
    cases = []
    # ============================================================== Healthcare Services Group (loss contingencies not accrued)
    cases.append({
        "case_id": "case_hcsg_aaer4244", "issuer_name": "Healthcare Services Group, Inc.", "cik": "731012",
        "cik_verification": cikv("731012", "AAER-4244 names the issuer; no filing needed for the order-only example"),
        "event_group_id": "evt_hcsg_loss_contingency_accruals_2014_2015",
        "aaer": case_aaer("AAER-4244", "2021-08-24", H_AAER, "33-10967", "AUTO", SETTLE_MANY, "Order Instituting Public Administrative and Cease-and-Desist Proceedings (Securities Act s.8A; Exchange Act ss.4C, 21C; Rule 102(e))"),
        "affected_periods": ["2014", "2015 (multiple quarters)"],
        "documents": [{"key": "aaer", "kind": "AAER", "url": H_AAER, "document_date": "2021-08-24", "form": "AAER order"}],
        "evidence": [
            ev("h1", "aaer", "input_source", span(H_AAER, "This matter involves the failure of Healthcare Services Group, Inc.", "underlying performance in multiple quarters."), "AAER summary para 1"),
            ev("h2", "aaer", "input_source", span(H_AAER, "The company also would not have been able to report multiple quarters of EPS growth", "materially misleading during these periods."), "AAER summary para 2 (second part)"),
            ev("h2a", "aaer", "label_support", span(H_AAER, "Had HCSG properly recorded the financial impact of the loss contingencies", "in many of the applicable quarters,"), "AAER summary para 2 (first part): counterfactual EPS / consensus"),
            ev("h_hdr", "aaer", "label_support", span(H_AAER, "ACCOUNTING AND AUDITING ENFORCEMENT Release No. 4244 / August 24, 2021"), "Release identification"),
            ev("h_settle", "aaer", "label_support", span(H_AAER, "have submitted Offers of Settlement", "which are admitted"), "Allegation/finding/admission status"),
        ],
        "examples": [
            {"key": "t3", "task": "task3", "inputs": {"misconduct_from": ["h1", "h2"]}, "proposed_label": "EXPENSE_DEFERRAL",
             "proposed_explanation": "DRAFT: The company did not accrue for loss contingencies (litigation settlements) when they were probable and estimable, understating expenses and liabilities and inflating net income and EPS; the EXPENSE_DEFERRAL definition names 'failure to record liabilities'.",
             "evidence": ["h1", "h2", "h2a"],
             "notes": {"ambiguities": ["Loss-contingency accruals are accounting estimates; ACCOUNTING_ESTIMATE ('discretionary estimates used to affect reported earnings') is a defensible alternative, but the order's central failing is an unrecorded liability, matching EXPENSE_DEFERRAL wording.",
                                       "The order ties the omission to meeting consensus EPS and EPS growth, which a reviewer could read as EARNINGS_SMOOTHING; the conduct is omission of a charge, not shifting of income across periods."],
                       "alternatives": ["ACCOUNTING_ESTIMATE", "EARNINGS_SMOOTHING"], "is_summary": False, "task_fit": "core"}}],
        "unsupported": {"task1": "Not constructed: the order describes no restatement of reported figures and no corrected financial statements were collected.",
                        "task2": "Not constructed: no specific misleading narrative passage is identified in the order, and no filing text was collected for this case."},
    })
    # ============================================================== UPS (delayed goodwill impairment)
    cases.append({
        "case_id": "case_ups_aaer4542", "issuer_name": "United Parcel Service, Inc.", "cik": "1090727",
        "cik_verification": cikv("1090727", "AAER-4542 names the issuer; no filing needed for the order-only example"),
        "event_group_id": "evt_ups_freight_goodwill_impairment_2019_2020",
        "aaer": case_aaer("AAER-4542", "2024-11-22", U_AAER, "33-11328", "AUTO", SETTLE_ONE),
        "affected_periods": ["FY2019", "FY2020"],
        "documents": [{"key": "aaer", "kind": "AAER", "url": U_AAER, "document_date": "2024-11-22", "form": "AAER order"}],
        "evidence": [
            ev("u1", "aaer", "input_source", span(U_AAER, "This matter concerns UPS’s failures to adhere to the basic accounting principle", "earnings and other reported items and activities."), "AAER summary para 1"),
            ev("u2", "aaer", "input_source", span(U_AAER, "In 2019, UPS’s corporate strategy group conducted", "shareowners’ equity."), "AAER summary para 2"),
            ev("u3", "aaer", "input_source", span(U_AAER, "However when conducting the goodwill impairment testing", "did not record a goodwill impairment."), "AAER summary para 3"),
            ev("u_hdr", "aaer", "label_support", span(U_AAER, "ACCOUNTING AND AUDITING ENFORCEMENT Release No. 4542 / November 22, 2024"), "Release identification"),
            ev("u_settle", "aaer", "label_support", span(U_AAER, "has submitted an Offer of Settlement", "which are admitted"), "Allegation/finding/admission status"),
        ],
        "examples": [
            {"key": "t3", "task": "task3", "inputs": {"misconduct_from": ["u1", "u2", "u3"]}, "proposed_label": "ACCOUNTING_ESTIMATE",
             "proposed_explanation": "DRAFT: The misconduct is a failed fair-value judgment in the goodwill impairment test (ignoring internal valuation evidence and relying on a consultant fed one-sided assumptions), which avoided a ~$500M impairment; closest to 'impairment judgments' in ACCOUNTING_ESTIMATE.",
             "evidence": ["u1", "u2", "u3"],
             "notes": {"ambiguities": ["The definitions overlap: ACCOUNTING_ESTIMATE lists 'impairment judgments' while EXPENSE_DEFERRAL lists 'delayed impairment recognition'; the order describes both an unreasonable estimate and a charge that was not recorded.",
                                       "No restatement is described, so this is a Task 3 (and possibly Task 2) candidate only."],
                       "alternatives": ["EXPENSE_DEFERRAL"], "is_summary": False, "task_fit": "boundary"}}],
        "unsupported": {"task1": "Not constructed: no restatement or corrected financial statements are described in the order (the impairment was never recorded for the periods concerned).",
                        "task2": "Not constructed: no specific misleading passage identified without further filing collection."},
    })
    # ============================================================== Elanco (quarter-end incentivized sales not disclosed)
    cases.append({
        "case_id": "case_elan_aaer4537", "issuer_name": "Elanco Animal Health Incorporated", "cik": "1739104",
        "cik_verification": cikv("1739104", "FY2019 Form 10-K accession 0001739104-20-000005 (filed 2020-02-28) is named by date in the order"),
        "event_group_id": "evt_elanco_quarter_end_incentivized_sales_2019_2020",
        "aaer": case_aaer("AAER-4537", "2024-11-12", E_AAER, "33-11326", "AUTO", SETTLE_ONE),
        "affected_periods": ["Q1 2019 - Q1 2020"],
        "documents": [{"key": "aaer", "kind": "AAER", "url": E_AAER, "document_date": "2024-11-12", "form": "AAER order"},
                      {"key": "orig10k", "kind": "10-K", "cik": "1739104", "accession": "0001739104-20-000005", "document": "elan-20191231.htm", "document_date": "2020-02-28", "form": "10-K FY2019 (original; the order says it described revenue as driven by demand)"}],
        "evidence": [
            ev("e1", "aaer", "input_source", span(E_AAER, "This matter concerns Elanco’s failure to disclose material information", "revenue growth misleading."), "AAER summary para 1"),
            ev("e2", "aaer", "input_source", span(E_AAER, "From the first quarter of 2019 to the first quarter of 2020, Elanco relied on", "in each quarter in 2019."), "AAER summary para 2"),
            ev("e3", "aaer", "input_source", span(E_AAER, "Internally, Elanco employees raised concerns", "strong consumer demand."), "AAER summary para 3"),
            ev("e_p32", "aaer", "label_support", span(E_AAER, "In its fourth quarter 2019 earnings release (furnished with the Commission on Form 8-K on February 19, 2020)", "impact on future revenue."), "AAER para 32: the statements the order finds misleading, incl. the 10-K"),
            ev("e_hdr", "aaer", "label_support", span(E_AAER, "ACCOUNTING AND AUDITING ENFORCEMENT Release No. 4537 / November 12, 2024"), "Release identification"),
            ev("e_settle", "aaer", "label_support", span(E_AAER, "has submitted an Offer of Settlement", "which are admitted"), "Allegation/finding/admission status"),
            ev("e_mda_a", "orig10k", "label_support", span(E_10K, "CA Therapeutics revenue increased by $64.9 million or 23%, driven by increased volume and to a lesser extent price", "as a result of the acquisition of Aratana."),
               "CANDIDATE Task 2 passage (FY2019 10-K MD&A): attributes growth to 'increased demand'. Located but NOT used as an example: the order does not quote this text", "MD&A"),
        ],
        "examples": [
            {"key": "t3", "task": "task3", "inputs": {"misconduct_from": ["e1", "e2", "e3"]}, "proposed_label": "NARRATIVE_DISTORTION",
             "proposed_explanation": "DRAFT: The order's charge is nondisclosure: Elanco did not tell investors that quarter-end incentivized sales drove its revenue, making its growth statements misleading; closest to NARRATIVE_DISTORTION (omission of material information).",
             "evidence": ["e1", "e2", "e3", "e_p32"],
             "notes": {"ambiguities": ["The underlying practice (incentivizing distributors to buy ahead of demand to hit quarterly targets) is channel stuffing, which the REVENUE_TIMING definition names explicitly; the order frames the violation as misleading statements and omissions (Securities Act 17(a)(2)-(3), Exchange Act 13(a)), supporting NARRATIVE_DISTORTION.",
                                       "The order reports no restatement."],
                       "alternatives": ["REVENUE_TIMING"], "is_summary": False, "task_fit": "boundary"}}],
        "unsupported": {"task1": "Not constructed: no restatement.",
                        "task2": "Not constructed (deliberately): the FY2019 10-K MD&A passage that credits growth to 'increased demand' was located (evidence e_mda_a) but the order does not quote it, and the decisive facts (quarter-end incentives, +$100M channel inventory) are not in the passage. Labelling it misleading would rest on the issuer's enforcement history, not on the passage."},
    })
    # ============================================================== BBSI (workers' compensation reserve; Task 1 candidate)
    b_mgmt = span(B_10K14, "Gross margin for 2014 totaled approximately $30.4 million", "change in estimate relating to prior period claims at September 30, 2014.")
    b_rep = span(B_10K14, "Workers’ compensation | 212,524 | 108,617", "Net (loss) income | (27,084 | ) | 17,892")
    b_res = span(B_10K15, "Workers’ compensation | 171,137 | 213,451 | 123,427", "Net income (loss) | $ | 25,494 | $ | (25,546 | ) | $ | 15,673")
    cases.append({
        "case_id": "case_bbsi_aaer3977", "issuer_name": "Barrett Business Services, Inc.", "cik": "902791",
        "cik_verification": cikv("902791", "FY2014 10-K accession 0001193125-15-093444 and restating FY2015 10-K accession 0001193125-16-602543 (filed 2016-05-26) located in EDGAR submissions"),
        "event_group_id": "evt_bbsi_workers_comp_reserve_2012_2014",
        "aaer": case_aaer("AAER-3977", "2018-09-20", B_AAER, "33-10557", "AUTO", SETTLE_MANY),
        "affected_periods": ["FY2012", "FY2013", "FY2014", "Q1-Q2 2015 (restated)"],
        "documents": [
            {"key": "aaer", "kind": "AAER", "url": B_AAER, "document_date": "2018-09-20", "form": "AAER order"},
            {"key": "orig10k", "kind": "10-K", "cik": "902791", "accession": "0001193125-15-093444", "document": "d838375d10k.htm", "document_date": "2015-03-16", "form": "10-K FY2014 (original)"},
            {"key": "rest10k", "kind": "10-K", "cik": "902791", "accession": "0001193125-16-602543", "document": "d62398d10k.htm", "document_date": "2016-05-26", "form": "10-K FY2015 (contains restated FY2014 and FY2013)"}],
        "evidence": [
            ev("b_mgmt", "orig10k", "input_source", b_mgmt, "FY2014 10-K MD&A: original explanation of the 2014 gross-margin decline and workers' compensation increase", "MD&A"),
            ev("b_rep", "orig10k", "input_source", b_rep, "FY2014 10-K selected data rows (FY2014, FY2013, ...; USD thousands): workers' comp, gross margin, net (loss) income as originally reported"),
            ev("b_res", "rest10k", "input_source", b_res, "FY2015 10-K restated selected data rows (FY2015, FY2014 AS RESTATED, FY2013 AS RESTATED, ...; USD thousands)"),
            ev("b_note1", "rest10k", "label_support", span(B_10K15, "management concluded that the large workers’ compensation charge taken in the third quarter of 2014 should have been recorded in the second quarter of 2014", "claims liabilities at June 30, 2014 by $84.7 million (unaudited)."),
               "Restatement note: the $61.3M Q3-2014 charge belonged in Q2 2014"),
            ev("b_note2", "rest10k", "label_support", span(B_10K15, "The Company separately discovered errors resulting from the omission of MCC expense information", "beginning retained earnings as of January 1, 2013."),
               "Restatement note: omitted MCC expense data understated workers' comp liabilities and expense in 2012-2014"),
            ev("b_a2a", "aaer", "input_source", span(B_AAER, "From 2012 through 2014, BBSI through its former Chief Financial Officer", "primarily to mask negative trends"), "AAER summary para 2 (first part; page-break footnotes omitted)"),
            ev("b_a2b", "aaer", "input_source", span(B_AAER, "in BBSI’s workers’ compensation exposure including (1) misclassifying expenses", "increase its workers’ compensation reserve by $80 million."), "AAER summary para 2 (continuation after the page break)"),
            ev("b_a3", "aaer", "input_source", span(B_AAER, "BBSI’s former Controller, Mark Cannon, improperly approved journal entries", "federal and state unemployment tax expenses."), "AAER summary para 3"),
            ev("b_hdr", "aaer", "label_support", span(B_AAER, "ACCOUNTING AND AUDITING ENFORCEMENT Release No. 3977 / September 20, 2018"), "Release identification"),
            ev("b_settle", "aaer", "label_support", span(B_AAER, "have submitted Offers of Settlement", "which are admitted"), "Allegation/finding/admission status"),
        ],
        "examples": [
            {"key": "t1", "task": "task1",
             "inputs": {"management_attribution_from": ["b_mgmt"],
                        "financials_from": {"reported": {"unit": "USD thousands", "source": "FY2014 Form 10-K as originally filed",
                                                         "workers_compensation_expense": {"FY2014": 212524, "FY2013": 108617}, "gross_margin": {"FY2014": 30417, "FY2013": 86524}, "net_income_loss": {"FY2014": -27084, "FY2013": 17892}},
                                            "restated": {"unit": "USD thousands", "source": "FY2015 Form 10-K (FY2014 and FY2013 as restated)",
                                                         "workers_compensation_expense": {"FY2014": 213451, "FY2013": 123427}, "gross_margin": {"FY2014": 33405, "FY2013": 82501}, "net_income_loss": {"FY2014": -25546, "FY2013": 15673}}}},
             "value_evidence": {"reported": ["b_rep"], "restated": ["b_res"]}, "proposed_label": False,
             "proposed_explanation": "DRAFT: Management attributed the 2014 workers' compensation increase mainly to a $61.3M 2014 change in estimate for prior-period claims. The restatement raised FY2013 workers' compensation expense by about $14.8M (108.6M -> 123.4M) and explains that prior-year liabilities were understated (omitted MCC data; charge belonged in Q2 2014), so the original narrative of a 2014 'change in estimate' leaves out that earlier periods' expense was understated and the year-over-year jump was overstated.",
             "evidence": ["b_mgmt", "b_rep", "b_res", "b_note1", "b_note2", "b_a2b"],
             "notes": {"ambiguities": ["READING AMBIGUITY (Task 1 R1 vs R2): the narrative explains the change between FY2013 and FY2014 as originally reported; the restatement changes both years. A reviewer must decide whether 'correct attribution' compares the narrative with the ORIGINAL change or with the RESTATED change.",
                                       "The restated FY2014 workers' comp (213,451) is close to the original (212,524): the stated $61.3M estimate change is largely corroborated, only moved to Q2 2014 within the same year. A reviewer could judge the attribution 'broadly correct but incomplete' and label it True.",
                                       "Restated FY2014 gross margin also reflects payroll-tax corrections (a separate item), so the gross-margin and net-income lines mix several corrections; workers' compensation is the relevant line.",
                                       "The restatement notes quoted as support are labelled unaudited in the filing for the quarterly effects."],
                       "alternatives": [], "is_summary": False, "task_fit": "boundary"}},
            {"key": "t3", "task": "task3", "inputs": {"misconduct_from": ["b_a2a", "b_a2b", "b_a3"]}, "proposed_label": "EXPENSE_DEFERRAL",
             "proposed_explanation": "DRAFT: The CFO understated workers' compensation expense (misclassification), improperly spread unemployment-tax expense over multiple periods, and under-reported the workers' compensation liability by concealing an actuarial report; the dominant theme is understating expenses and liabilities, matching EXPENSE_DEFERRAL.",
             "evidence": ["b_a2a", "b_a2b", "b_a3"],
             "notes": {"ambiguities": ["Three distinct practices are listed; no single one is called dominant by the order. Spreading expense over multiple periods and 'masking negative trends' also fit EARNINGS_SMOOTHING; the reserve under-reporting also fits ACCOUNTING_ESTIMATE.",
                                       "Multi-mechanism case: keep out of the core set unless a reviewer confirms a dominant mechanism."],
                       "alternatives": ["EARNINGS_SMOOTHING", "ACCOUNTING_ESTIMATE"], "is_summary": False, "task_fit": "boundary"}}],
        "unsupported": {"task2": "Not constructed: no passage from the original filings is identified by the order as the misleading statement; the MD&A explanation is used as the Task 1 attribution input instead."},
    })
    # ============================================================== Plug Power (verified; NO example built: multi-item restatement)
    cases.append({
        "case_id": "case_plug_aaer4452", "issuer_name": "Plug Power Inc.", "cik": "1093691",
        "cik_verification": cikv("1093691", "FY2019 10-K 0001558370-20-002267 (filed 2020-03-10) and restating FY2020 10-K 0001558370-21-007147 (filed 2021-05-14, the date named in the order) located in EDGAR submissions; filings not downloaded"),
        "event_group_id": "evt_plug_power_multi_item_restatement_2018_2020",
        "aaer": case_aaer("AAER-4452", "2023-08-30", P_AAER, "34-98243", "3-21588", SETTLE_ONE),
        "affected_periods": ["FY2018", "FY2019", "2019-2020 quarters"],
        "documents": [{"key": "aaer", "kind": "AAER", "url": P_AAER, "document_date": "2023-08-30", "form": "AAER order"}],
        "evidence": [
            ev("p_sum", "aaer", "label_support", span(P_AAER, "This matter involves financial reporting, accounting, and controls failures by Plug Power", "and loss accruals for service contracts."), "AAER para 1: the restatement covered several unrelated items"),
            ev("p_restate", "aaer", "label_support", span(P_AAER, "On March 16, 2021, Plug Power announced that its prior annual reports", "in the Company’s 2020 Form 10-K filing on May 14, 2021."), "AAER para 2 (part): non-reliance and restatement dates"),
        ],
        "examples": [],
        "unsupported": {"task1": "REJECTED: the restatement combines at least three unrelated corrections (sale-leaseback ROU assets/lease liabilities, reclassification of R&D costs to cost of revenue, loss accruals on service contracts) plus other items; no single management explanation can be compared with a single corrected driver without a full reconciliation of the restatement table that was not collected.",
                        "task3": "REJECTED: the order lists several unrelated mechanisms with no dominant one; choosing a category would be arbitrary.",
                        "task2": "No specific misleading passage identified."},
    })
    return {
        "spec_version": 1, "name": "additions_v2",
        "generated_by": "curation/make_additions_v2.py (quotes cut from downloaded SEC documents between anchors)",
        "drafting_agent": "Claude Code (LLM). All labels/explanations are UNREVIEWED drafts.",
        "xbrl_checks": [], "cases": cases,
        "candidate_log": [
            {"aaer": "AAER-4244", "issuer": "Healthcare Services Group", "decision": "accepted (Task 3)", "reason": "Single clear mechanism (loss contingencies not accrued); order-only evidence; no restatement so no Task 1."},
            {"aaer": "AAER-4542", "issuer": "United Parcel Service", "decision": "accepted (Task 3, boundary)", "reason": "Single mechanism (goodwill impairment test) but definitions of ACCOUNTING_ESTIMATE and EXPENSE_DEFERRAL both name impairment."},
            {"aaer": "AAER-4537", "issuer": "Elanco Animal Health", "decision": "accepted (Task 3, boundary); Task 2 rejected", "reason": "Order frames the violation as nondisclosure; Task 2 passage located but not linked to the order's findings."},
            {"aaer": "AAER-3977", "issuer": "Barrett Business Services", "decision": "accepted (Task 1 + Task 3, both boundary)", "reason": "Clean original/restated figures and management explanation; Task 1 reading ambiguity; multi-mechanism order."},
            {"aaer": "AAER-4452", "issuer": "Plug Power", "decision": "REJECTED for all tasks (documents retained)", "reason": "Multi-item restatement: no single driver for Task 1; no dominant mechanism for Task 3."},
            {"aaer": "AAER-4510", "issuer": "CPI Aerostructures", "decision": "reserve", "reason": "Order summary read: multiple restatements across revenue, inventory, loss reserves and taxes; multi-mechanism."},
            {"aaer": "AAER-4228", "issuer": "Tandy Leather Factory", "decision": "reserve (out_of_scope for fraud-category Task 3)", "reason": "Order summary read: inventory-system and control failures causing a restatement, no manipulation alleged: an accounting error, not a fraud pattern."},
            {"aaer": "AAER-4469", "issuer": "Newell Brands", "decision": "reserve (promising Task 3/Task 2)", "reason": "Order summary read: misleading non-GAAP 'core sales growth' statements with undisclosed pull-forward and accrual reductions; not yet collected."},
        ],
        "discovery_http_notes": ["Candidates came from the third-party HF inventory plus SEC AAER order URLs; SEC originals fetched through the shared SECClient (<=1 req/s, cached)."],
        "not_reviewed_listed_only": [],
    }


if __name__ == "__main__":
    spec = build()
    out = ROOT / "curation" / "additions_v2.json"
    out.write_text(json.dumps(spec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {out}: {len(spec['cases'])} cases, {sum(len(c['evidence']) for c in spec['cases'])} quotations, "
          f"{sum(len(c['examples']) for c in spec['cases'])} draft examples; HTTP events: {client.events}")
