"""Add audit-v3 evidence and matched CONTROL (negative) drafts to data/versions/v2_draft, OFFLINE.

Uses only documents already downloaded in the dataset (no SEC or LLM call). Every quote is cut from the stored
extracted text between anchors and verified with ``verify_quote``; every Task 1 number must appear in a cited quote
(same rule as ``collection.build``). All new examples are ``unreviewed`` / ``llm_proposed`` drafts.

    PYTHONPATH=src python curation/archive/make_v2_additions.py data/versions/v2_draft

Additions (see review/archive/v3/audit_findings.json and docs/annotation/GUIDELINE.md):
1. ev_case_sncr_aaer4302_sncr_rest_mdna16 (label_support for the Synchronoss Task 1 example): the restating 10-K's MD&A
   on FY2016 vs FY2015 net revenues (growth mainly from the Openwave acquisition).
2. ex_case_sncr_aaer4302_t2_ctrl (Task 2, proposed false, control=corrected_narrative, guideline T2-R4(a)).
3. ex_case_mat_aaer4355_t1_ctrl (Task 1, proposed true, control=unrelated_restatement, guideline T1-R7(b)): Q3 2017 net
   sales were not adjusted by the restatement (tax-only), so management's net-sales explanation still holds.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from afbrecon.datasets.store import Dataset, load_dataset, save_dataset  # noqa: E402
from afbrecon.extraction.quotes import verify_quote  # noqa: E402
from afbrecon.extraction.text import page_of_offset  # noqa: E402
from afbrecon.schemas import DataOrigin, Evidence, EvidenceRole, QuoteStatus, TaskExample  # noqa: E402

BY = "claude-code-audit-v3 (LLM, no API call; quotes cut from stored SEC text and verified)"


def cut(ds: Dataset, source_id: str, start: str, end: str | None = None) -> str:
    text = ds.text_of(ds.sources[source_id]) or ""
    a = text.find(start)
    if a < 0:
        raise SystemExit(f"anchor not found in {source_id}: {start[:60]!r}")
    if end is None:
        b = text.find("\n", a)
        b = len(text) if b < 0 else b
    else:
        b = text.find(end, a)
        if b < 0:
            raise SystemExit(f"end anchor not found in {source_id}: {end[:60]!r}")
        b += len(end)
    return text[a:b].strip()


def add_evidence(ds: Dataset, case_id: str, key: str, source_id: str, role: EvidenceRole, quote: str, note: str) -> str:
    eid = f"ev_{case_id}_{key}"
    if eid in ds.evidence:
        raise SystemExit(f"{eid} already exists (additions were applied already)")
    src = ds.sources[source_id]
    status, a, b = verify_quote(ds.text_of(src) or "", quote)
    if status not in (QuoteStatus.verified_exact, QuoteStatus.verified_normalized):
        raise SystemExit(f"{eid}: quote not verified ({status.value})")
    page = page_of_offset(src.page_offsets, a) if (a is not None and src.page_offsets) else None
    ds.evidence[eid] = Evidence(evidence_id=eid, case_id=case_id, source_id=source_id, role=role, quote=quote, page=page,
                                char_start=a, char_end=b, text_sha256=src.text_sha256, quote_status=status, note=note)
    return eid


def numbers_backed(fin: dict, quotes: list[str]) -> None:
    from afbrecon.audit.financials import flatten
    joined = " ".join(quotes)
    for path, v in flatten(fin).items():
        if f"{abs(int(v)):,}" not in joined:
            raise SystemExit(f"value {v} at {path} not found in the cited quotes")


def main(data_dir: str) -> None:
    ds = load_dataset(data_dir)
    if ds.load_errors:
        raise SystemExit(ds.load_errors[:3])
    # ---------------------------------------------------------------- 1. Synchronoss restated-basis MD&A
    sn = "case_sncr_aaer4302"
    para = cut(ds, f"src_{sn}_rest10k", "Net revenues increased $53.7 million to $426.3 million for the year ended December 31, 2016")
    ev_ls = add_evidence(ds, sn, "sncr_rest_mdna16", f"src_{sn}_rest10k", EvidenceRole.label_support, para,
                         "Restating FY2017 10-K MD&A, FY2016 vs FY2015 on the RESTATED basis: growth mainly from the Openwave acquisition. "
                         "Supports the Task 1 true driver (audit v3).")
    t1 = ds.examples[f"ex_{sn}_t1"]
    ds.examples[t1.example_id] = t1.model_copy(update={"evidence_ids": [*t1.evidence_ids, ev_ls]})
    # ---------------------------------------------------------------- 2. Synchronoss Task 2 control (corrected narrative)
    ev_in = add_evidence(ds, sn, "sncr_rest_mdna16_in", f"src_{sn}_rest10k", EvidenceRole.input_source, para,
                         "Same paragraph used as the model-visible passage of the corrected-narrative control (Task 2).")
    restnote = f"ev_{sn}_sncr_restnote"
    ds.examples[f"ex_{sn}_t2_ctrl"] = TaskExample(
        example_id=f"ex_{sn}_t2_ctrl", case_id=sn, task="task2", data_origin=DataOrigin.research, inputs={"passage": para},
        proposed_label=False,
        proposed_explanation=("DRAFT (control): Not misleading. Restated-basis MD&A from the restating 10-K: it explains FY2016 growth on the "
                              "corrected figures and attributes most of it to the Openwave acquisition (+$40.9M of $53.7M), so the driver of "
                              "growth is disclosed; the enforcement record concerns the original filings, not this corrected discussion."),
        evidence_ids=[ev_in, restnote], annotation_origin="llm_proposed",
        provenance={"created_by": BY, "spec": "curation/make_v2_additions.py", "input_assembly": "verbatim paragraph from the restating 10-K"},
        extra={"control": "corrected_narrative", "paired_with": f"ex_{sn}_t2",
               "drafting_notes": {"alternatives": [], "is_summary": False, "ambiguities": [
                   "A control is 'not misleading' by construction only if the corrected filing itself was not challenged; reviewer confirms (T2-R4(a)).",
                   "The passage mentions revenue-recognition-free drivers only; its length/format matches the positive from the same issuer."]},
               "review_status_note": "UNREVIEWED draft; label and explanation are proposals only"})
    # ---------------------------------------------------------------- 3. Mattel Task 1 control (unrelated restatement)
    mt = "case_mat_aaer4355"
    mgmt = cut(ds, f"src_{mt}_orig10q", "Net sales in the third quarter of 2017 were $1.56 billion",
               "reversed approximately $43 million of net sales in the third quarter of 2017.")
    rep_row = cut(ds, f"src_{mt}_orig10q", "Net Sales | $ | 1,560,983 | $ | 1,795,575")
    rest_row = cut(ds, f"src_{mt}_amend10ka", "Net Sales | $ | 1,560,983 | $ | — | $ | 1,560,983")
    e_m = add_evidence(ds, mt, "mat_sales_mgmt", f"src_{mt}_orig10q", EvidenceRole.input_source, mgmt,
                       "Original Q3 2017 10-Q MD&A summary: management's explanation of the net-sales decline")
    e_r = add_evidence(ds, mt, "mat_sales_rep", f"src_{mt}_orig10q", EvidenceRole.input_source, rep_row,
                       "Original Q3 2017 10-Q income statement: Q3 2017 | Q3 2016 | 9M 2017 | 9M 2016 (USD thousands)")
    e_s = add_evidence(ds, mt, "mat_sales_rest", f"src_{mt}_amend10ka", EvidenceRole.label_support, rest_row,
                       "10-K/A restated Q3 2017 income statement: Q3 as previously reported | adjustment | as restated | 9M same (USD thousands): "
                       "net sales NOT adjusted")
    reported = {"net_sales_usd_thousands": {"Q3_2016": 1795575, "Q3_2017": 1560983}}
    restated = {"net_sales_usd_thousands": {"Q3_2017": 1560983}}
    numbers_backed(reported, [rep_row])
    numbers_backed(restated, [rest_row])
    ds.examples[f"ex_{mt}_t1_ctrl"] = TaskExample(
        example_id=f"ex_{mt}_t1_ctrl", case_id=mt, task="task1", data_origin=DataOrigin.research,
        inputs={"reported_financials": reported, "restated_financials": restated, "management_attribution": " ".join(mgmt.split())},
        proposed_label=True,
        proposed_explanation=("DRAFT (control): Correct. The Q3 2017 restatement corrected the tax valuation allowance; net sales were not "
                              "adjusted ($1,560,983K as previously reported and as restated), so management's explanation of the net-sales "
                              "decline (down 13%, including about $43M reversed after the Toys \"R\" Us bankruptcy) is unaffected."),
        evidence_ids=[e_m, e_r, e_s, f"ev_{mt}_mat_amend_purpose"], annotation_origin="llm_proposed",
        provenance={"created_by": BY, "spec": "curation/make_v2_additions.py", "input_assembly": "verbatim quotes; numbers backed by cited rows"},
        extra={"control": "unrelated_restatement",
               "drafting_notes": {"alternatives": [], "is_summary": False, "ambiguities": [
                   "Restated Q3 2016 net sales are not in the 10-K/A table (only 2017 quarters were restated), so the restated side has Q3_2017 only.",
                   "Under reading R1 (prompt literal) a model may answer either way because there is no restatement change to explain; under R2 the label is true.",
                   "Gross profit WAS adjusted (+2,600K) in the same table; the explanation concerns net sales only."]},
               "review_status_note": "UNREVIEWED draft; label and explanation are proposals only"})
    # ---------------------------------------------------------------- 4./5. Kraft Heinz Task 1 (boundary) + Task 2 (positive)
    kh = "case_khc_aaer4248"
    oi_para = cut(ds, f"src_{kh}_orig10k", "Operating income increased 10.3% to $6.8 billion in 2017 compared to $6.1 billion in 2016.")
    oi_rep = cut(ds, f"src_{kh}_orig10k", "Operating income | 6,773 | 6,142 | 10.3 | %")
    oi_rest = cut(ds, f"src_{kh}_rest10k", "Operating income/(loss) | 6,773 | (80 | ) | 6,693")
    ebitda = cut(ds, f"src_{kh}_orig10k", "United States Segment Adjusted EBITDA increased primarily driven by Integration Program savings")
    k_m = add_evidence(ds, kh, "khc_oi_mgmt", f"src_{kh}_orig10k", EvidenceRole.input_source, oi_para,
                       "Original FY2017 10-K MD&A: management's explanation of the FY2017 operating-income increase")
    k_r = add_evidence(ds, kh, "khc_oi_rep", f"src_{kh}_orig10k", EvidenceRole.input_source, oi_rep,
                       "Original FY2017 10-K results table: FY2017 | FY2016 | % change (USD millions)")
    k_s = add_evidence(ds, kh, "khc_oi_rest", f"src_{kh}_rest10k", EvidenceRole.label_support, oi_rest,
                       "FY2018 10-K restatement of FY2017: as previously reported | restatement impacts | as restated | ASU recast | restated & recast "
                       "(USD millions). Use 'as restated' (6,693), not the ASU recast.")
    k_e = add_evidence(ds, kh, "khc_ebitda_mgmt", f"src_{kh}_orig10k", EvidenceRole.input_source, ebitda,
                       "Original FY2017 10-K MD&A bullet: US segment Adjusted EBITDA growth attributed to Integration Program savings")
    rep = {"operating_income_usd_millions": {"FY2016": 6142, "FY2017": 6773}}
    rest = {"operating_income_usd_millions": {"FY2017": 6693}}
    numbers_backed(rep, [oi_rep])
    numbers_backed(rest, [oi_rest])
    ds.examples[f"ex_{kh}_t1"] = TaskExample(
        example_id=f"ex_{kh}_t1", case_id=kh, task="task1", data_origin=DataOrigin.research,
        inputs={"reported_financials": rep, "restated_financials": rest, "management_attribution": oi_para}, proposed_label=False,
        proposed_explanation=("DRAFT: Management attributes the FY2017 operating-income increase partly to savings from the Integration Program "
                              "and other restructuring and to lower overhead. The restatement lowers FY2017 operating income from $6,773M to $6,693M "
                              "(-$80M); the order finds procurement cost savings were recognised prematurely through misleading supplier contracts "
                              "(supplier-rebate correction +$94M cost of products sold in FY2017), so part of the stated savings driver was improper."),
        evidence_ids=[k_m, k_r, k_s, f"ev_{kh}_khc_a", f"ev_{kh}_khc_b", f"ev_{kh}_khc_fn_a", f"ev_{kh}_khc_fn_c"], annotation_origin="llm_proposed",
        provenance={"created_by": BY, "spec": "curation/make_v2_additions.py", "input_assembly": "verbatim quotes; numbers backed by cited rows"},
        extra={"drafting_notes": {"alternatives": [], "is_summary": False, "ambiguities": [
                   "Materiality: the net restatement (-$80M) is small against the +$631M reported increase; growth survives. Under T1-R2 the label rests on "
                   "whether 'savings' as a stated driver is contradicted; a reviewer may judge it immaterial and label true.",
                   "The net -$80M mixes the supplier-rebate item (a) (+$94M COGS) with other corrections (e.g. (c) customer-incentive "
                   "misclassification) that are unrelated to the order.",
                   "FY2016 restated operating income is not in this table; the restated side has FY2017 only."]},
               "review_status_note": "UNREVIEWED draft; label and explanation are proposals only"})
    ds.examples[f"ex_{kh}_t2"] = TaskExample(
        example_id=f"ex_{kh}_t2", case_id=kh, task="task2", data_origin=DataOrigin.research, inputs={"passage": ebitda}, proposed_label=True,
        proposed_explanation=("DRAFT: The passage attributes US Adjusted EBITDA growth to Integration Program savings; the order finds the procurement "
                              "division recognised cost savings prematurely through false and misleading supplier contracts, savings that were "
                              "externally touted and inflated EBITDA, so the savings-driven growth impression was misleading."),
        evidence_ids=[k_e, f"ev_{kh}_khc_a", f"ev_{kh}_khc_b", f"ev_{kh}_khc_c"], annotation_origin="llm_proposed",
        provenance={"created_by": BY, "spec": "curation/make_v2_additions.py", "input_assembly": "verbatim MD&A bullet"},
        extra={"drafting_notes": {"alternatives": [], "is_summary": False, "ambiguities": [
                   "T2-R2 (inferred): the order does not quote this bullet. 'Integration Program savings' and the procurement 'cost savings' in the order "
                   "may not be the same programme; reviewer checks the order's description of which savings were touted.",
                   "Short passage (one bullet) compared with other Task 2 inputs."]},
               "review_status_note": "UNREVIEWED draft; label and explanation are proposals only"})
    save_dataset(ds)
    print(f"added 9 evidence records, 2 control examples and 2 Kraft Heinz drafts to {data_dir}; Synchronoss T1 gained label evidence {ev_ls}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data/versions/v2_draft")
