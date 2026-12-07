"""SYNTHETIC test fixture. Every company, filing, figure and label below is invented for
software tests only. It must never be mixed with research data or reported as a result.
All annotations are unreviewed; three examples are deliberately defective to exercise exclusions."""
from __future__ import annotations

from pathlib import Path

from ..extraction.quotes import verify_quote
from ..ingestion.store import register_document
from ..schemas import (Case, DataOrigin, Evidence, EvidenceRole, SourceKind, TaskExample)
from ..util import make_id
from .store import Dataset, save_dataset
from .visibility import derive_links

SYN = DataOrigin.synthetic_fixture
STAMP = "SYNTHETIC FIXTURE - NOT A REAL FILING"


def _html(title: str, paragraphs: list[str]) -> bytes:
    body = "".join(f"<p>{p}</p>" for p in paragraphs)
    return (f"<html><head><title>{title}</title></head><body><h1>{STAMP}</h1>"
            f"<p>ITEM 7. MANAGEMENT'S DISCUSSION (synthetic)</p>{body}</body></html>").encode()


def build_synthetic_fixture(out_dir: Path | str) -> Dataset:
    ds = Dataset(root=Path(out_dir))
    cases = [
        ("A", "Synthetica Widgets Inc (synthetic)", "1", "syn-event-A"),
        ("B", "Fictional Holdings Ltd (synthetic)", "2", "syn-event-B"),
        ("C", "Imaginary Services Corp (synthetic)", "3", "syn-event-CD"),
        ("D", "Hypothetical Media Co (synthetic)", "4", "syn-event-CD"),  # same event group as C
    ]
    for k, name, cik, ev in cases:
        cid = f"case_syn_{k}"
        ds.cases[cid] = Case(case_id=cid, issuer_name=name, cik=cik, event_group_id=ev, fiscal_periods=["FY2099"],
                             summary=STAMP, data_origin=SYN, provenance={"created_by": "afbrecon.fixtures"})

    def doc(k: str, kind: SourceKind, label: str, paras: list[str]):
        cid = f"case_syn_{k}"
        return register_document(ds, _html(f"{label} {k}", paras), case_id=cid, kind=kind, retrieval_method="synthetic_fixture",
                                 media_type="text/html", filename=f"{label}.html", data_origin=SYN,
                                 document_date="2099-03-31", source_id=f"src_syn_{k}_{label}")

    def ev(k: str, src, quote: str, role: EvidenceRole, tag: str) -> str:
        text = ds.text_of(src) or ""
        status, a, b = verify_quote(text, quote)
        eid = f"ev_syn_{k}_{tag}"
        ds.evidence[eid] = Evidence(evidence_id=eid, case_id=f"case_syn_{k}", source_id=src.source_id, role=role, quote=quote,
                                    char_start=a, char_end=b, text_sha256=src.text_sha256, quote_status=status)
        return eid

    def ex(k: str, tag: str, task: str, inputs: dict, label, expl, evids: list[str], **kw) -> None:
        eid = f"ex_syn_{k}_{tag}"
        ds.examples[eid] = TaskExample(example_id=eid, case_id=f"case_syn_{k}", task=task, data_origin=SYN, inputs=inputs,
                                       proposed_label=label, proposed_explanation=expl, evidence_ids=evids,
                                       annotation_origin="synthetic_fixture",
                                       provenance={"fixture": True, **kw.pop("provenance", {})})

    # --- Case A: misleading attribution / misleading passage / revenue timing
    a_orig = doc("A", SourceKind.f10k, "10-K", [
        "Revenue grew 25% in FY2099, driven by strong demand for Widget Pro and expanded distribution.",
        "Management believes growth is sustainable.",
        "Revenue was 1,250 and net income was 180 for FY2099."])
    a_rest = doc("A", SourceKind.f10ka, "10-K-A", [
        "The Company restated FY2099 revenue after determining that shipments recorded in December were not delivered until January.",
        "Restated revenue was 1,010 and restated net income was 60 for FY2099."])
    a_aaer = doc("A", SourceKind.aaer, "AAER", [
        "Synthetica recognized revenue on widgets before delivery by shipping early to distributors at period end."])
    pass_a = "Revenue grew 25% in FY2099, driven by strong demand for Widget Pro and expanded distribution."
    ex("A", "t1", "task1", {"reported_financials": {"revenue": 1250, "net_income": 180, "period": "FY2099"},
                            "restated_financials": {"revenue": 1010, "net_income": 60, "period": "FY2099"},
                            "management_attribution": pass_a}, False,
       "Revenue fell on restatement because December shipments were recognized before delivery, not because of demand.",
       [ev("A", a_orig, pass_a, EvidenceRole.input_source, "t1_in"),
        ev("A", a_orig, "Revenue was 1,250 and net income was 180 for FY2099.", EvidenceRole.input_source, "t1_rep"),
        ev("A", a_rest, "Restated revenue was 1,010 and restated net income was 60 for FY2099.", EvidenceRole.input_source, "t1_res"),
        ev("A", a_rest, "shipments recorded in December were not delivered until January", EvidenceRole.label_support, "t1_sup")])
    ex("A", "t2", "task2", {"passage": pass_a}, True, "Omits that growth depended on early shipment recognition.",
       [ev("A", a_orig, pass_a, EvidenceRole.input_source, "t2_in"),
        ev("A", a_aaer, "shipping early to distributors at period end", EvidenceRole.label_support, "t2_sup")])
    ex("A", "t3", "task3", {"misconduct_description": "Synthetica recognized revenue on widgets before delivery by shipping early to distributors at period end."},
       "REVENUE_TIMING", "Revenue was recognized before delivery.",
       [ev("A", a_aaer, "Synthetica recognized revenue on widgets before delivery by shipping early to distributors at period end.", EvidenceRole.input_source, "t3_in")])

    # --- Case B: correct attribution / non-misleading passage / accounting estimate
    b_orig = doc("B", SourceKind.f10k, "10-K", [
        "Net income rose in FY2099 because the Company lowered its allowance for doubtful accounts after collections improved.",
        "The allowance is discussed in Note 4."])
    b_aaer = doc("B", SourceKind.aaer, "AAER", [
        "Fictional Holdings reduced its allowance for doubtful accounts without support, inflating earnings."])
    pass_b = "Net income rose in FY2099 because the Company lowered its allowance for doubtful accounts after collections improved."
    ex("B", "t1", "task1", {"reported_financials": {"net_income": 90, "allowance": 10},
                            "restated_financials": {"net_income": 70, "allowance": 30},
                            "management_attribution": pass_b}, True, "Attribution to the lower allowance matches the restated figures.",
       [ev("B", b_orig, pass_b, EvidenceRole.input_source, "t1_in")])
    ex("B", "t2", "task2", {"passage": "The allowance is discussed in Note 4."}, False, None,
       [ev("B", b_orig, "The allowance is discussed in Note 4.", EvidenceRole.input_source, "t2_in")])
    ex("B", "t3", "task3", {"misconduct_description": "Fictional Holdings reduced its allowance for doubtful accounts without support, inflating earnings."},
       "ACCOUNTING_ESTIMATE", "Allowance estimate was manipulated.",
       [ev("B", b_aaer, "Fictional Holdings reduced its allowance for doubtful accounts without support, inflating earnings.", EvidenceRole.input_source, "t3_in")])

    # --- Cases C and D share an event group
    c_aaer = doc("C", SourceKind.aaer, "AAER", [
        "Imaginary Services spread large losses across several later periods to present steady results."])
    c_orig = doc("C", SourceKind.f10k, "10-K", ["Results were stable across the year.", "Quarterly results were consistent."])
    d_aaer = doc("D", SourceKind.aaer, "AAER", [
        "Hypothetical Media published inflated audience figures in its annual report and omitted known declines."])
    ex("C", "t3", "task3", {"misconduct_description": "Imaginary Services spread large losses across several later periods to present steady results."},
       "EARNINGS_SMOOTHING", "Losses were shifted across periods.",
       [ev("C", c_aaer, "Imaginary Services spread large losses across several later periods to present steady results.", EvidenceRole.input_source, "t3_in")])
    ex("D", "t3", "task3", {"misconduct_description": "Hypothetical Media published inflated audience figures in its annual report and omitted known declines."},
       "NARRATIVE_DISTORTION", "Misleading disclosure of an operating metric.",
       [ev("D", d_aaer, "Hypothetical Media published inflated audience figures in its annual report and omitted known declines.", EvidenceRole.input_source, "t3_in")])

    # --- deliberate defects (must be EXCLUDED, with reasons)
    ex("C", "t2_placeholder", "task2", {"passage": "N/A"}, True, "placeholder passage", [], provenance={"fixture_defect": "placeholder_input"})
    ex("C", "t3_leak", "task3", {"misconduct_description": "Case classified as REVENUE_TIMING by the enforcement staff."},
       "REVENUE_TIMING", "leaks the label identifier",
       [ev("C", c_aaer, "spread large losses across several later periods", EvidenceRole.input_source, "t3leak_in")])
    bad_q = Evidence(evidence_id="ev_syn_C_t2_badquote", case_id="case_syn_C", source_id=c_orig.source_id, role=EvidenceRole.input_source,
                     quote="This sentence does not occur in the source document.", quote_status="unchecked")  # type: ignore[arg-type]
    ds.evidence[bad_q.evidence_id] = bad_q
    ex("C", "t2_badquote", "task2", {"passage": "This sentence does not occur in the source document."}, True, "quote cannot be verified",
       [bad_q.evidence_id])
    ds.links = derive_links(ds)  # explicit links written to evidence_links.jsonl (the guard re-verifies them independently)
    return ds


def write_synthetic_fixture(out_dir: Path | str) -> Dataset:
    ds = build_synthetic_fixture(out_dir)
    save_dataset(ds)
    (Path(out_dir) / "README_SYNTHETIC.txt").write_text(
        "SYNTHETIC FIXTURE: invented companies, filings, figures and labels for software tests only.\n"
        "Not research data. Never report results computed on it as research findings.\n", encoding="utf-8")
    return ds
