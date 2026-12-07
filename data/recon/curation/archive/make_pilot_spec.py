"""Generate curation/archive/pilot_v0.json from official SEC documents (fetched through the shared SECClient).

Every quotation in the spec is cut from the extracted text of a downloaded document between a start
and an end anchor, so quotes are source-derived rather than hand-typed. `afb collect build` later
re-verifies every quote against the stored extracted text. Run (needs SEC_USER_AGENT):

    PYTHONPATH=src uv run --no-sync python curation/archive/make_pilot_spec.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from afbrecon.extraction.text import extract_bytes  # noqa: E402
from afbrecon.sec.client import SECClient, filing_document_url  # noqa: E402
from afbrecon.util import load_dotenv  # noqa: E402

load_dotenv(ROOT / ".env")
client = SECClient(ROOT / ".cache" / "sec")
_TEXT: dict[str, str] = {}


def flat(url: str) -> str:
    if url not in _TEXT:
        r = client.get(url)
        _TEXT[url] = re.sub(r"\s+", " ", extract_bytes(r.body, r.content_type, url).text)
    return _TEXT[url]


def span(url: str, start: str, end: str | None = None) -> str:
    t = flat(url)
    i = t.find(start)
    if i < 0:
        raise SystemExit(f"start anchor not found: {start[:60]!r} in {url}")
    if end is None:
        return t[i : i + len(start)]
    j = t.find(end, i)
    if j < 0:
        raise SystemExit(f"end anchor not found: {end[:60]!r} in {url}")
    return t[i : j + len(end)]


AAER_STATUS = ("Findings made pursuant to Respondent's Offer of Settlement, accepted by the Commission; respondent consented to the "
               "order without admitting or denying the findings (except jurisdiction). Not binding on any other person.")
AAER_DOCTYPE = "Administrative proceeding: Order Instituting Cease-and-Desist Proceedings, Making Findings, and Imposing a Cease-and-Desist Order"

# ------------------------------------------------------------------ Synchronoss
S_AAER = "https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf"
S_OLD = filing_document_url("1131554", "0001131554-17-000037", "sncr-12311610xk.htm")
S_NEW = filing_document_url("1131554", "0001131554-18-000025", "sncr-12311710xk.htm")
# ------------------------------------------------------------------ Compass
C_AAER = "https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf"
C_10K = filing_document_url("1227654", "0001227654-18-000031", "cmp-20171231x10k.htm")
# ------------------------------------------------------------------ Mattel
M_AAER = "https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf"
M_10Q = filing_document_url("63276", "0001628280-17-010230", "mat9301710-q.htm")
M_10KA = filing_document_url("63276", "0001628280-19-013975", "mat1231201810-ka.htm")

SETTLE_END = "which are admitted"


def settle(url):
    return span(url, "Respondent has submitted an Offer of Settlement", SETTLE_END)


def ev(key, doc, role, quote, note="", section=None):
    return {"key": key, "doc": doc, "role": role, "quote": quote, "note": note, "section": section}


def build() -> dict:
    cases = []

    # ============================== Synchronoss
    mg = span(S_OLD, "Net revenues. Net revenues increased $48.6 million", "expansion of services with our customers.")
    sncr_t3a = span(S_AAER, "In July 2018, SNCR announced a restatement", "ratably over the term of the arrangements.")
    sncr_t3b = span(S_AAER, "Certain instances of SNCR’s improper accounting were the result of misconduct", "senior executives and other employees.")
    cases.append({
        "case_id": "case_sncr_aaer4302", "issuer_name": "Synchronoss Technologies, Inc.", "cik": "1131554",
        "cik_verification": {"method": "AAER respondent name matched to EDGAR submissions entity name; AAER-cited 10-K (filed 2018-07-02) matched by filing date to accession 0001131554-18-000025",
                             "edgar_name": "SYNCHRONOSS TECHNOLOGIES INC", "status": "verified_by_name_and_filing_date"},
        "event_group_id": "evt_synchronoss_revenue_restatement_2013_2016",
        "aaer": {"number": "AAER-4302", "date": "2022-06-07", "url": S_AAER, "release_no": "34-95049", "file_no": "3-20883",
                 "document_type": AAER_DOCTYPE, "status": AAER_STATUS},
        "affected_periods": ["FY2015 (restated)", "FY2016 (restated)", "FY2013-FY2014 selected data (restated)", "quarterly periods 2015-2016"],
        "documents": [
            {"key": "aaer", "kind": "AAER", "url": S_AAER, "document_date": "2022-06-07", "form": "AAER order"},
            {"key": "orig10k", "kind": "10-K", "cik": "1131554", "accession": "0001131554-17-000037", "document": "sncr-12311610xk.htm",
             "document_date": "2017-02-27", "form": "10-K FY2016 (original)"},
            {"key": "rest10k", "kind": "10-K", "cik": "1131554", "accession": "0001131554-18-000025", "document": "sncr-12311710xk.htm",
             "document_date": "2018-07-02", "form": "10-K FY2017 (contains restated FY2015/FY2016; filed late)"}],
        "evidence": [
            ev("sncr_mgmt", "orig10k", "input_source", mg, "Original FY2016 MD&A revenue explanation", "MD&A"),
            ev("sncr_rep16", "orig10k", "input_source", "Net revenues | $ | 476,750 | $ | 428,117 | $ | 307,301", "Original statement of operations row: FY2016 | FY2015 | FY2014, USD thousands"),
            ev("sncr_rest16", "rest10k", "label_support", span(S_NEW, "Net revenues | $ | 476,750 | $ | (39,492 | )", "| $ | 426,294"),
               "Restatement bridge FY2016: as previously reported | adjustments (hosting; evidence of arrangement; acquisitions/divestitures; capitalized software; taxes) | as restated; USD thousands"),
            ev("sncr_rest15", "rest10k", "label_support", span(S_NEW, "Net revenues | $ | 428,117 | $ | (26,908 | )", "| $ | 372,561"),
               "Restatement bridge FY2015 (same layout). 2015 'as previously reported' equals the original FY2016 10-K comparative"),
            ev("sncr_restnote", "rest10k", "label_support",
               span(S_NEW, "The following table presents the Consolidated Statement of Operations as previously reported, restatement adjustments", "for the year ended December 31, 2016:"),
               "Introduces the FY2016 bridge table"),
            ev("sncr_aaer_sum2", "aaer", "input_source", sncr_t3a, "AAER summary para 2 (restatement and improper revenue categories)"),
            ev("sncr_aaer_sum3", "aaer", "input_source", sncr_t3b, "AAER summary para 3 (misconduct by senior executives)"),
            ev("sncr_aaer_viol", "aaer", "label_support", span(S_AAER, "As a result of conduct related to certain of the transactions described above, SNCR violated Section 10(b)", "which prohibit fraudulent conduct in connection with the purchase or sale of securities."),
               "AAER violations paragraph (antifraud finding tied to certain transactions)"),
            ev("sncr_aaer_hdr", "aaer", "label_support", span(S_AAER, "ACCOUNTING AND AUDITING ENFORCEMENT Release No. 4302 / June 7, 2022"), "Release identification"),
            ev("sncr_aaer_settle", "aaer", "label_support", settle(S_AAER), "Allegation/finding/admission status"),
        ],
        "examples": [
            {"key": "t1", "task": "task1",
             "inputs": {"financials_from": {"reported": {"net_revenues_usd_thousands": {"FY2016": 476750, "FY2015": 428117}},
                                             "restated": {"net_revenues_usd_thousands": {"FY2016": 426294, "FY2015": 372561}}},
                        "management_attribution_from": ["sncr_mgmt"]},
             "value_evidence": {"reported": ["sncr_rep16"], "restated": ["sncr_rest16", "sncr_rest15"]},
             "proposed_label": False,
             "proposed_explanation": "DRAFT: Management attributes the FY2016 revenue increase to new subscription arrangements and new license agreements, but the restated figures show FY2016 revenue $426.3M instead of $476.8M (-$50.5M); the restatement bridge attributes the reduction to improperly recognized hosting/license revenue, evidence-of-arrangement and acquisition/divestiture transactions, not to customer expansion.",
             "evidence": ["sncr_mgmt", "sncr_rep16", "sncr_rest16", "sncr_rest15", "sncr_restnote", "sncr_aaer_sum2"],
             "notes": {"ambiguities": ["Restated growth FY2015->FY2016 (372.6 -> 426.3) is still positive, so 'growth' itself survives restatement; the label rests on the stated drivers not explaining the restated change.",
                                       "2015 comparatives in the restated column exclude discontinued operations only via a dagger note in selected data; revenue bridge rows reconcile to the original comparatives."],
                       "alternatives": [], "is_summary": False}},
            {"key": "t2", "task": "task2", "inputs": {"passage_from": ["sncr_mgmt"]}, "proposed_label": True,
             "proposed_explanation": "DRAFT: The passage attributes revenue growth to new subscriptions/licences and customer expansion; the AAER finds revenue was improperly recognized (e.g. multi-term SaaS converted to perpetual licences with upfront recognition) and the company later restated FY2016 revenue downward by $50.5M. Evidence is the AAER + restatement, kept out of the model input.",
             "evidence": ["sncr_mgmt", "sncr_aaer_sum2", "sncr_rest16"],
             "notes": {"ambiguities": ["The passage contains no explicitly false statement; misleading status is inferred from the restatement and AAER, not from the passage itself.",
                                       "The AAER does not quote this passage; reviewer must judge whether license-revenue language is the misleading element."],
                       "alternatives": [], "is_summary": False}},
            {"key": "t3", "task": "task3", "inputs": {"misconduct_from": ["sncr_aaer_sum2", "sncr_aaer_sum3"]}, "proposed_label": "REVENUE_TIMING",
             "proposed_explanation": "DRAFT: Improper revenue recognition (no persuasive evidence of an arrangement; licence revenue split from acquisitions; SaaS agreements converted to perpetual licences with upfront instead of ratable recognition) matches the REVENUE_TIMING definition (improper timing/recognition of revenue).",
             "evidence": ["sncr_aaer_sum2", "sncr_aaer_sum3", "sncr_aaer_viol"],
             "notes": {"ambiguities": ["Misconduct by executives and 'misstated financial statements' also fits NARRATIVE_DISTORTION weakly."],
                       "alternatives": ["NARRATIVE_DISTORTION"], "is_summary": False}}],
        "unsupported": {},
    })

    # ============================== Compass Minerals
    cm_a = span(C_AAER, "This case involves various disclosure violations by Compass Minerals.", "production levels at its Goderich salt mine.")
    cm_b = span(C_AAER, "In 2017, Compass told investors this upgrade was", "These statements were materially misleading.")
    cm_c = span(C_AAER, "In early 2018, Compass told investors the upgrade had already saved", "the upgrade had instead increased costs that year.")
    cm_alt = span(C_AAER, "In addition to these violations involving Goderich, from the fourth quarter of 2017 to the first quarter of 2022, Compass failed to adequately assess")
    cases.append({
        "case_id": "case_cmp_aaer4340", "issuer_name": "Compass Minerals International, Inc.", "cik": "1227654",
        "cik_verification": {"method": "AAER respondent name matched to EDGAR submissions entity name; FY2017 10-K content references the Goderich mine discussed in the AAER",
                             "edgar_name": "COMPASS MINERALS INTERNATIONAL INC", "status": "verified_by_name"},
        "event_group_id": "evt_compass_goderich_disclosures_2017_2018",
        "aaer": {"number": "AAER-4340", "date": "2022-09-23", "url": C_AAER, "release_no": "33-11107", "file_no": "3-21145",
                 "document_type": AAER_DOCTYPE, "status": AAER_STATUS},
        "affected_periods": ["2017 statements (May 2017 call; Feb 2018 call)", "Q1 2018 (May 2018 call)", "Q4 2017 - Q1 2022 (Brazil subsidiary accrual/disclosure issue)"],
        "documents": [
            {"key": "aaer", "kind": "AAER", "url": C_AAER, "document_date": "2022-09-23", "form": "AAER order"},
            {"key": "orig10k", "kind": "10-K", "cik": "1227654", "accession": "0001227654-18-000031", "document": "cmp-20171231x10k.htm",
             "document_date": "2018-02-27", "form": "10-K FY2017 (screened; hedged cost-savings statement; not a charged statement)"}],
        "evidence": [
            ev("cmp_a", "aaer", "input_source", cm_a, "AAER summary para 1"),
            ev("cmp_b", "aaer", "input_source", cm_b, "AAER summary para 3"),
            ev("cmp_c", "aaer", "input_source", cm_c, "AAER summary para 4"),
            ev("cmp_alt", "aaer", "label_support", cm_alt, "Second mechanism: failure to assess financial consequences at an acquired subsidiary (loss-contingency/accrual style issue); basis for alternative categories"),
            ev("cmp_interim", "aaer", "label_support", span(C_AAER, "In addition to the disclosure issues described above, Compass materially misstated its interim financial results", "did not affect Compass’s annual financial results."),
               "Third mechanism: interim salt-inventory costing not GAAP-compliant (forecasted vs actual cost per ton); basis for alternative ACCOUNTING_ESTIMATE"),
            ev("cmp_restated", "aaer", "label_support", span(C_AAER, "Compass subsequently restated its quarterly segment results for the first quarter of 2019 through the first quarter of 2021."),
               "Restatement mentioned by the order (interim segment results Q1 2019 - Q1 2021)"),
            ev("cmp_hdr", "aaer", "label_support", span(C_AAER, "ACCOUNTING AND AUDITING ENFORCEMENT Release No. 4340 / September 23, 2022"), "Release identification"),
            ev("cmp_settle", "aaer", "label_support", settle(C_AAER), "Allegation/finding/admission status"),
            ev("cmp_10k_hedged", "orig10k", "explanation_support",
               span(C_10K, "We continue to invest in our continuous mining project at our Goderich mine.", "if all efficiencies are realized."),
               "FY2017 10-K statement is hedged ($15M in 2018, $30M in 2019 'if all efficiencies are realized') and is NOT identified by the AAER as a charged statement; reason Task 2 is not constructed from this filing"),
        ],
        "examples": [
            {"key": "t3", "task": "task3", "inputs": {"misconduct_from": ["cmp_a", "cmp_b", "cmp_c"]}, "proposed_label": "NARRATIVE_DISTORTION",
             "proposed_explanation": "DRAFT: The misconduct is misleading statements to investors about cost savings and production levels (and a deficient disclosure process), i.e. deceptive narrative framing rather than a specific accounting entry.",
             "evidence": ["cmp_a", "cmp_b", "cmp_c", "cmp_alt", "cmp_interim", "cmp_restated"],
             "notes": {"ambiguities": ["The same order makes THREE findings: (1) misleading Goderich cost-savings/production statements (used as the input), (2) failure to assess/accrue the financial consequences at an acquired Brazilian subsidiary (liability recognition; EXPENSE_DEFERRAL-like), (3) non-GAAP interim salt-inventory costing with a quarterly restatement (ACCOUNTING_ESTIMATE-like). The 'dominant mechanism' is a reviewer judgement.",
                                       "Input excerpts are three verbatim AAER excerpts joined with [...]; they cover only mechanism (1). A description including mechanisms (2)-(3) could be labelled differently."],
                       "alternatives": ["ACCOUNTING_ESTIMATE", "EXPENSE_DEFERRAL"], "is_summary": False}}],
        "unsupported": {
            "task1": "No supported comparison for management's cost-savings explanation: the AAER's only restatement concerns interim salt-inventory costing (quarterly segment results Q1 2019-Q1 2021), for which no management attribution of a performance change was collected and the restated 10-Q/A or later-period documents were not downloaded in this pass. Not constructed (nothing invented); could be revisited by collecting those filings.",
            "task2": "The statements charged by the AAER were made on earnings calls (May 2017, Feb 2018, May 2018), which are not SEC filings and were not collected; the FY2017 10-K passage that was downloaded is hedged and is not identified in the AAER as a charged statement. Labeling it misleading merely because of the enforcement action would be unsupported."},
    })

    # ============================== Mattel
    ma_t1 = span(M_10Q, "Mattel’s provision for income taxes was $664.5 million and $57.8 million in the third quarter of 2017", "in various jurisdictions around the world.")
    ma_t2 = span(M_10Q, "Mattel regularly assesses the need for a valuation allowance against its deferred tax assets.", "realizable at each period end.")
    ma_t3 = span(M_AAER, "The audit committee’s investigation concluded that there were material misstatements in the tax-related valuation allowance", "indefinite-lived asset on Mattel’s balance sheet.")
    cases.append({
        "case_id": "case_mat_aaer4355", "issuer_name": "Mattel, Inc.", "cik": "63276",
        "cik_verification": {"method": "AAER respondent name matched to EDGAR submissions entity name; AAER-cited 10-K/A filed 2019-11-12 matched to accession 0001628280-19-013975",
                             "edgar_name": "MATTEL INC /DE/", "status": "verified_by_name_and_filing_date"},
        "event_group_id": "evt_mattel_valuation_allowance_q3_2017",
        "aaer": {"number": "AAER-4355", "date": "2022-10-21", "url": M_AAER, "release_no": "33-11122", "file_no": "3-21213",
                 "document_type": AAER_DOCTYPE, "status": AAER_STATUS},
        "affected_periods": ["Q3 2017 (restated)", "Q4 2017 (restated)", "FY2017 not restated (errors offset)"],
        "documents": [
            {"key": "aaer", "kind": "AAER", "url": M_AAER, "document_date": "2022-10-21", "form": "AAER order"},
            {"key": "orig10q", "kind": "10-Q", "cik": "63276", "accession": "0001628280-17-010230", "document": "mat9301710-q.htm",
             "document_date": "2017-10-26", "form": "10-Q Q3 2017 (original)"},
            {"key": "amend10ka", "kind": "10-K/A", "cik": "63276", "accession": "0001628280-19-013975", "document": "mat1231201810-ka.htm",
             "document_date": "2019-11-12", "form": "10-K/A FY2018 (restates Q3 2017 and Q4 2017 quarterly data; also revises immaterial items)"}],
        "evidence": [
            ev("mat_mgmt", "orig10q", "input_source", ma_t1, "Original Q3 2017 MD&A explanation of the tax provision", "MD&A"),
            ev("mat_rep_prov", "orig10q", "input_source", "Provision for income taxes | 664,510 | 57,778 | 614,402 | 26,620", "Original: Q3 2017 | Q3 2016 | 9M 2017 | 9M 2016, USD thousands"),
            ev("mat_rep_nl", "orig10q", "input_source", "Net (Loss) Income | $ | (603,247 | ) | $ | 236,250 | $ | (772,553 | ) | $ | 144,177", "Original: Q3 2017 | Q3 2016 | 9M 2017 | 9M 2016, USD thousands"),
            ev("mat_rep_va", "orig10q", "input_source", "Valuation allowance on deferred tax assets | 561,915 | —", "Original: 9M 2017 | 9M 2016 non-cash adjustment, USD thousands"),
            ev("mat_rest_prov", "amend10ka", "label_support", span(M_10KA, "Provision for income taxes | 664,510 | 112,798 | 777,308", "| 728,835"),
               "Restated: Q3 2017 as previously reported | adjustment | as restated, then 9M 2017 (same order), USD thousands"),
            ev("mat_rest_nl", "amend10ka", "label_support", span(M_10KA, "Net Loss | $ | (603,247 | ) | $ | (110,198 | )", "| $ | (879,286 | )"), "Restated net loss, same layout"),
            ev("mat_rest_va", "amend10ka", "label_support", "Valuation allowance on deferred tax assets | 561,915 | 108,958 | 670,873", "Restated 9M 2017 valuation allowance adjustment"),
            ev("mat_amend_purpose", "amend10ka", "label_support",
               span(M_10KA, "The purpose of this Amendment is to restate the Company’s previously issued unaudited consolidated financial statements", "to correct for material tax misstatements."),
               "States what the 10-K/A restates"),
            ev("mat_t2", "orig10q", "input_source", ma_t2, "Original Q3 2017 valuation-allowance discussion (contains the $561.9M figure later found understated)", "MD&A / Income taxes"),
            ev("mat_aaer_para1", "aaer", "input_source", ma_t3, "AAER summary para 1 (cause of the misstatement)"),
            ev("mat_aaer_para2", "aaer", "label_support", span(M_AAER, "Because the Q3 understatement and Q4 overstatement self-corrected", "net loss and net loss per share were overstated by 63% for that period."),
               "AAER summary para 2 (restatement effects)"),
            ev("mat_aaer_nofraud", "aaer", "label_support", span(M_AAER, "The audit committee did not find that management had engaged in fraud."), "Important qualifier"),
            ev("mat_aaer_ceo", "aaer", "label_support", span(M_AAER, "Mattel’s CFO did not inform Mattel’s CEO of the $109 million error."), "Supports alternative NARRATIVE_DISTORTION (communication/disclosure failure)"),
            ev("mat_hdr", "aaer", "label_support", span(M_AAER, "ACCOUNTING AND AUDITING ENFORCEMENT Release No. 4355 / October 21, 2022"), "Release identification"),
            ev("mat_settle", "aaer", "label_support", settle(M_AAER), "Allegation/finding/admission status"),
        ],
        "examples": [
            {"key": "t1", "task": "task1",
             "inputs": {"financials_from": {"reported": {"q3_2017_usd_thousands": {"provision_for_income_taxes": 664510, "net_loss": -603247}, "nine_months_2017_valuation_allowance_adjustment_usd_thousands": 561915},
                                             "restated": {"q3_2017_usd_thousands": {"provision_for_income_taxes": 777308, "net_loss": -713445}, "nine_months_2017_valuation_allowance_adjustment_usd_thousands": 670873}},
                        "management_attribution_from": ["mat_mgmt"]},
             "value_evidence": {"reported": ["mat_rep_prov", "mat_rep_nl", "mat_rep_va"], "restated": ["mat_rest_prov", "mat_rest_nl", "mat_rest_va"]},
             "proposed_label": True,
             "proposed_explanation": "DRAFT: Management attributes the Q3 2017 tax provision to establishment of a valuation allowance on deferred tax assets; the restatement confirms the valuation allowance is the driver but shows it was understated by about $109M (provision $664.5M -> $777.3M). The source of the change is correctly identified; the amount was wrong.",
             "evidence": ["mat_mgmt", "mat_rep_prov", "mat_rep_nl", "mat_rep_va", "mat_rest_prov", "mat_rest_nl", "mat_rest_va", "mat_amend_purpose", "mat_aaer_para2"],
             "notes": {"ambiguities": ["A reviewer could label this False because the attribution omitted that the allowance was materially understated ('incomplete in a materially misleading way'); proposed True because the identified source is right.",
                                       "Unlike the paper's all-misleading Task 1, this is a candidate 'correct attribution' case; it may be a useful negative but needs reviewer judgement."],
                       "alternatives": [], "is_summary": False}},
            {"key": "t2", "task": "task2", "inputs": {"passage_from": ["mat_t2"]}, "proposed_label": True,
             "proposed_explanation": "DRAFT: The passage reports a $561.9M valuation-allowance charge; the audit committee/AAER found this amount understated by $109M and the quarter restated. The misleading element is a numeric misstatement, not framing.",
             "evidence": ["mat_t2", "mat_aaer_para1", "mat_aaer_para2", "mat_rest_va"],
             "notes": {"ambiguities": ["Reasoning in the passage (cumulative US losses as negative evidence) appears accurate; only the dollar amount was wrong, and the AAER found no management fraud. A reviewer may prefer to exclude this as a numeric error rather than a misleading narrative."],
                       "alternatives": [], "is_summary": False}},
            {"key": "t3", "task": "task3", "inputs": {"misconduct_from": ["mat_aaer_para1"]}, "proposed_label": "ACCOUNTING_ESTIMATE",
             "proposed_explanation": "DRAFT: The core misconduct is an error in the tax valuation allowance (a judgmental/estimate-based reserve) calculation, which understated Q3 2017 provision.",
             "evidence": ["mat_aaer_para1", "mat_aaer_para2", "mat_aaer_nofraud", "mat_aaer_ceo"],
             "notes": {"ambiguities": ["The error was a misclassification (indefinite- vs definite-lived asset), arguably a calculation error rather than an estimate manipulation.",
                                       "Order also stresses failure to timely communicate/disclose a known error, supporting NARRATIVE_DISTORTION; no fraud was found."],
                       "alternatives": ["NARRATIVE_DISTORTION"], "is_summary": False}}],
        "unsupported": {},
    })

    return {
        "spec_version": 1, "name": "pilot_v0",
        "generated_by": "curation/make_pilot_spec.py (quotes cut from downloaded documents between anchors)",
        "drafting_agent": "Claude Code (LLM). All labels/explanations are UNREVIEWED drafts.",
        "xbrl_checks": [
            {"case_id": "case_sncr_aaer4302", "cik": "1131554", "taxonomy": "us-gaap", "concept": "Revenues", "start": "2016-01-01", "end": "2016-12-31",
             "original_accession": "0001131554-17-000037", "later_accession": "0001131554-18-000025"},
            {"case_id": "case_mat_aaer4355", "cik": "63276", "taxonomy": "us-gaap", "concept": "IncomeTaxExpenseBenefit", "start": "2017-07-01", "end": "2017-09-30",
             "original_accession": "0001628280-17-010230", "later_accession": "0001628280-19-013975"}],
        "cases": cases,
        "candidate_log": [
            {"aaer": "AAER-4302", "issuer": "Synchronoss Technologies, Inc.", "decision": "accepted", "reason": "Clear original 10-K and restated figures (restatement bridge table); revenue-recognition findings; supports Tasks 1-3."},
            {"aaer": "AAER-4340", "issuer": "Compass Minerals International, Inc.", "decision": "accepted", "reason": "Task 3 (narrative distortion) well documented; Tasks 1-2 deliberately unsupported (see case); adds a non-restatement case."},
            {"aaer": "AAER-4355", "issuer": "Mattel, Inc.", "decision": "accepted", "reason": "Original 10-Q vs 10-K/A restated quarter with quantified differences; AAER explicit about cause; adds an ambiguous/possibly 'correct attribution' Task 1 case."},
            {"aaer": "AAER-4318", "issuer": "Surgalign Holdings, Inc. (formerly RTI Surgical)", "decision": "deferred", "reason": "Order states an amended Form 10-K was filed June 8, 2020 and appears suitable, but the post-reorganization registrant filed under a different CIK than 1100441 (old CIK 1100441, RTI Surgical, Inc., shows no 10-K/10-Q after March 2019 and Form 15-12G / S-8 POS filings on 2019-03-11/19, consistent with a holding-company reorganization; inferred, not confirmed). The successor CIK could not be resolved: EDGAR company-browse returned 503/timeouts, the SEC ticker file has no entry. Not guessed; see manual checklist."},
            {"aaer": "AAER-4357", "issuer": "Cronos Group Inc.", "decision": "deferred", "reason": "Foreign-private-issuer period (IFRS, 6-K/40-F) then US GAAP; the restated quarters span different form types and standards, so 'original vs restated' comparability needs more verification than this pass allowed."},
            {"aaer": "AAER-4343", "issuer": "Tupperware Brands Corporation", "decision": "deferred", "reason": "Screening text mentions restating the ICFR report rather than restated financial statements; no clear corrected financial comparison found in the order's text search. Not read in depth."},
        ],
        "discovery_http_notes": [
            "AAER index (www.sec.gov) fetched for year=2022 page 0 (88 rows; page 1 empty) with the shared client: HTTP 200, no retries.",
            "EDGAR company browse (cgi-bin/browse-edgar, Surgalign lookup): attempt 1 ReadTimeout x5 (bounded retries exhausted); attempt 2 (max_retries=1) HTTP 503 then give-up. Not retried further; no denial (403) was received.",
            "https://www.sec.gov/files/company_tickers.json: HTTP 200, no Surgalign/RTI entry.",
            "Document and submissions downloads: HTTP 200, no 403/429; 1 request/second limiter; all cached under .cache/sec."],
        "not_reviewed_listed_only": ["AAER-4368 Honeywell", "AAER-4360 Koppers", "AAER-4344 Barclays", "AAER-4333 VMware", "AAER-4330 CHS", "AAER-4323 The Bancorp", "AAER-4321 Eagle Bancorp", "AAER-4283/4/5 Baxter", "AAER-4294 Rollins"],
    }


if __name__ == "__main__":
    spec = build()
    out = ROOT / "curation" / "archive" / "pilot_v0.json"
    out.write_text(json.dumps(spec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    n_ev = sum(len(c["evidence"]) for c in spec["cases"])
    print(f"wrote {out}: {len(spec['cases'])} cases, {n_ev} quotations; HTTP events: {client.events}")
    for c in spec["cases"]:
        for e in c["evidence"]:
            print(f"- {e['key']:<18} {len(e['quote']):5d} chars | {e['quote'][:110]}")
