"""Offline tests for the collection code (mock HTTP; SYNTHETIC documents and spec)."""
import csv
import json

import httpx
import pytest

from finaudit.recon.collection.aaer_index import parse_index
from finaudit.recon.collection.build import BuildError, build_from_spec, render_collection_markdown
from finaudit.recon.datasets.review import export_review_packet
from finaudit.recon.datasets.store import load_dataset
from finaudit.recon.datasets.validate import readiness_report, validate_dataset, BLOCKING_CODES
from finaudit.recon.sec.client import RateLimiter, SECClient

UA = "AFB Recon Tests tester@research-lab.test"

INDEX_HTML = b"""<html><body><table><tbody>
<tr class="pr-list-page-row"><td><time datetime="2022-06-07T20:59:30Z">June 7, 2022</time></td>
<td><div class="release-view__respondents"><a href="https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf">Synthetic Widgets, Inc.</a></div>
<div class="view-table_subfield view-table_subfield_release_number"><span class="view-table_subfield_value">34-95049, AAER-4302</span></div>
<div class="view-table_subfield view-table_subfield_see_also"><span class="view-table_subfield_value"><a href="/enforcement-litigation/administrative-proceedings/34-95049-s">Administrative Summary</a></span></div></td></tr>
<tr class="pr-list-page-row"><td><time datetime="2022-06-01T00:00:00Z">June 1, 2022</time></td>
<td><div class="release-view__respondents"><a href="/files/litigation/admin/2022/34-1.pdf">Jane Roe, CPA</a></div>
<div class="view-table_subfield view-table_subfield_release_number"><span class="view-table_subfield_value">34-1, AAER-4301</span></div></td></tr>
</tbody></table></body></html>"""


def test_parse_aaer_index_rows():
    rows = parse_index(INDEX_HTML)
    assert [r.aaer_number for r in rows] == ["AAER-4302", "AAER-4301"]
    assert rows[0].date == "2022-06-07" and rows[0].url.endswith("34-95049.pdf") and rows[0].looks_like_entity
    assert rows[0].see_also[0]["url"] == "https://www.sec.gov/enforcement-litigation/administrative-proceedings/34-95049-s"
    assert not rows[1].looks_like_entity and rows[1].url.startswith("https://www.sec.gov/files/")


# ---- build from a SYNTHETIC spec over mocked HTTP ------------------------------------------------
ORIG = ("<html><body><p>ITEM 7 MD&A (SYNTHETIC)</p><p>Net revenues increased 10% to $1,100 thousand because of new customers.</p>"
        "<table><tr><td>Net revenues</td><td>$</td><td>1,100</td></tr></table>" + "<p>filler text</p>" * 40 + "</body></html>")
REST = ("<html><body><p>Restated (SYNTHETIC)</p><table><tr><td>Net revenues</td><td>$</td><td>1,100</td><td>(300</td><td>)</td><td>800</td></tr></table>"
        + "<p>filler text</p>" * 40 + "</body></html>")
AAER = ("<html><body><p>SYNTHETIC ORDER</p><p>The company recognized revenue early on shipments. Respondent has submitted an Offer of Settlement and "
        "without admitting or denying the findings herein, except as to jurisdiction, which are admitted.</p>" + "<p>filler</p>" * 40 + "</body></html>")
FACTS = {"facts": {"us-gaap": {"Revenues": {"units": {"USD": [
    {"start": "2016-01-01", "end": "2016-12-31", "val": 1100000, "accn": "0000000001-17-000001", "form": "10-K", "filed": "2017-02-01"},
    {"start": "2016-01-01", "end": "2016-12-31", "val": 800000, "accn": "0000000001-18-000002", "form": "10-K", "filed": "2018-02-01"}]}}}}}


def spec(**over):
    s = {
        "spec_version": 1, "name": "synthetic_spec", "candidate_log": [{"aaer": "AAER-1", "issuer": "Synthetic", "decision": "accepted", "reason": "test"}],
        "xbrl_checks": [{"case_id": "case_x", "cik": "1", "taxonomy": "us-gaap", "concept": "Revenues", "start": "2016-01-01", "end": "2016-12-31",
                         "original_accession": "0000000001-17-000001", "later_accession": "0000000001-18-000002"}],
        "cases": [{
            "case_id": "case_x", "issuer_name": "Synthetic Widgets Inc", "cik": "1", "event_group_id": "evt_x",
            "aaer": {"number": "AAER-1", "date": "2022-01-01", "url": "https://www.sec.gov/files/litigation/admin/2022/x.html",
                     "document_type": "order", "status": "settled"},
            "affected_periods": ["FY2016"],
            "documents": [
                {"key": "aaer", "kind": "AAER", "url": "https://www.sec.gov/files/litigation/admin/2022/x.html", "document_date": "2022-01-01"},
                {"key": "orig", "kind": "10-K", "cik": "1", "accession": "0000000001-17-000001", "document": "a.htm", "document_date": "2017-02-01"},
                {"key": "rest", "kind": "10-K/A", "cik": "1", "accession": "0000000001-18-000002", "document": "b.htm", "document_date": "2018-02-01"}],
            "evidence": [
                {"key": "mgmt", "doc": "orig", "role": "input_source", "quote": "Net revenues increased 10% to $1,100 thousand because of new customers."},
                {"key": "rep", "doc": "orig", "role": "input_source", "quote": "Net revenues | $ | 1,100"},
                {"key": "rest", "doc": "rest", "role": "label_support", "quote": "Net revenues | $ | 1,100 | (300 | ) | 800"},
                {"key": "aaer_a", "doc": "aaer", "role": "input_source", "quote": "The company recognized revenue early on shipments."}],
            "examples": [
                {"key": "t1", "task": "task1", "inputs": {"financials_from": {"reported": {"revenue_usd_thousands": 1100}, "restated": {"revenue_usd_thousands": 800}},
                                                          "management_attribution_from": ["mgmt"]},
                 "value_evidence": {"reported": ["rep"], "restated": ["rest"]}, "proposed_label": False, "proposed_explanation": "DRAFT",
                 "evidence": ["mgmt", "rep", "rest"], "notes": {"ambiguities": ["amb"], "alternatives": [], "is_summary": False}},
                {"key": "t3", "task": "task3", "inputs": {"misconduct_from": ["aaer_a"]}, "proposed_label": "REVENUE_TIMING", "proposed_explanation": "DRAFT",
                 "evidence": ["aaer_a"], "notes": {"ambiguities": [], "alternatives": ["NARRATIVE_DISTORTION"], "is_summary": False}}],
            "unsupported": {"task2": "no charged passage collected"}}]}
    s.update(over)
    return s


def client(tmp_path, facts=FACTS, drop=()):
    bodies = {"/files/litigation/admin/2022/x.html": AAER, "/Archives/edgar/data/1/000000000117000001/a.htm": ORIG,
              "/Archives/edgar/data/1/000000000118000002/b.htm": REST}

    def h(req):
        p = req.url.path
        if "companyfacts" in p:
            return httpx.Response(200, json=facts)
        if p in bodies and p not in drop:
            return httpx.Response(200, content=bodies[p].encode(), headers={"content-type": "text/html"})
        return httpx.Response(404)

    return SECClient(tmp_path / "cache", user_agent=UA, limiter=RateLimiter(10, clock=lambda: 0.0, sleep=lambda s: None), transport=httpx.MockTransport(h))


def write_spec(tmp_path, s):
    p = tmp_path / "spec.json"
    p.write_text(json.dumps(s))
    return p


def test_build_from_spec_end_to_end(tmp_path):
    rep = build_from_spec(write_spec(tmp_path, spec()), tmp_path / "out", client(tmp_path))
    ds = load_dataset(tmp_path / "out")
    assert not ds.load_errors and rep["counts"] == {"cases": 1, "sources": 4, "evidence": 4, "examples": 2}
    # provenance preserved for every document
    for d in rep["documents"]:
        assert len(d["sha256"]) == 64 and d["retrieved_at"] and d["url"].startswith("https://") and d["http_status"] == 200
    assert all((tmp_path / "out" / s.raw_path).is_file() for s in ds.sources.values())
    cf = ds.sources["src_case_x_companyfacts"]
    assert cf.media_type == "application/json" and cf.extraction_status.value == "not_attempted"
    # every draft is unreviewed, LLM-proposed, no gold
    for ex in ds.examples.values():
        assert ex.review_status.value == "unreviewed" and ex.gold_label is None and ex.annotation_origin == "llm_proposed"
    t1 = ds.examples["ex_case_x_t1"]
    assert t1.inputs["management_attribution"].startswith("Net revenues increased 10%")
    assert set(t1.inputs) == {"reported_financials", "restated_financials", "management_attribution"}
    assert all(q["status"].startswith("verified") for q in rep["quotes"])
    issues, quality = validate_dataset(ds)
    assert not [i for i in issues if i.severity == "error" and i.code in BLOCKING_CODES]
    assert all(not r for r in quality.values())
    x = rep["xbrl_checks"][0]
    assert x["status"] == "comparable_candidate" and x["value_changed"] is True and x["requires_human_review"] is True
    md = render_collection_markdown(rep, ds)
    assert "UNREVIEWED" in md and "NOT CONSTRUCTED" in md and "no charged passage collected" in md
    assert readiness_report(ds)["any_formal_ready"] is False


def test_review_csv_carries_notes_and_blank_reviewer_fields(tmp_path):
    build_from_spec(write_spec(tmp_path, spec()), tmp_path / "out", client(tmp_path))
    ds = load_dataset(tmp_path / "out")
    c, md = export_review_packet(ds, tmp_path / "rev")
    rows = {r["example_id"]: r for r in csv.DictReader(open(c, newline=""))}
    assert "AMBIGUITY: amb" in rows["ex_case_x_t1"]["drafting_notes"]
    assert "NARRATIVE_DISTORTION" in rows["ex_case_x_t3"]["drafting_notes"]
    assert all(r["decision"] == "" and r["reviewer"] == "" and r["reviewed_at"] == "" for r in rows.values())


def test_unverifiable_quote_aborts_build_and_writes_nothing(tmp_path):
    s = spec()
    s["cases"][0]["evidence"][0]["quote"] = "Net revenues increased 99% because of something not in the document."
    with pytest.raises(BuildError, match="not verified"):
        build_from_spec(write_spec(tmp_path, s), tmp_path / "out", client(tmp_path))
    assert not (tmp_path / "out" / "task_examples.jsonl").exists()


def test_task1_number_not_in_cited_evidence_is_rejected(tmp_path):
    s = spec()
    s["cases"][0]["examples"][0]["inputs"]["financials_from"]["restated"]["revenue_usd_thousands"] = 750  # not in the quote
    with pytest.raises(BuildError, match="value 750 not found"):
        build_from_spec(write_spec(tmp_path, s), tmp_path / "out", client(tmp_path))


def test_missing_document_is_an_error_not_a_guess(tmp_path):
    from finaudit.recon.sec.client import SECNotFound
    with pytest.raises(SECNotFound):
        build_from_spec(write_spec(tmp_path, spec()), tmp_path / "out", client(tmp_path, drop={"/Archives/edgar/data/1/000000000118000002/b.htm"}))


def test_xbrl_missing_fact_is_marked_unresolved(tmp_path):
    facts = {"facts": {"us-gaap": {"Revenues": {"units": {"USD": [FACTS["facts"]["us-gaap"]["Revenues"]["units"]["USD"][0]]}}}}}
    rep = build_from_spec(write_spec(tmp_path, spec()), tmp_path / "out", client(tmp_path, facts=facts))
    x = rep["xbrl_checks"][0]
    assert x["status"] == "unresolved" and "fact missing for later accession: True" in x["reasons"]


def test_existing_dataset_requires_force(tmp_path):
    p = write_spec(tmp_path, spec())
    build_from_spec(p, tmp_path / "out", client(tmp_path))
    with pytest.raises(BuildError, match="--force"):
        build_from_spec(p, tmp_path / "out", client(tmp_path))
    build_from_spec(p, tmp_path / "out", client(tmp_path), force=True)
