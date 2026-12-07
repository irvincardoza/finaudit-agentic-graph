"""Audit checks: number parsing, Task 1 financial analysis, per-example findings on the REAL frozen drafts, v2_draft integrity."""
from pathlib import Path

import pytest

from finaudit.recon.audit.checks import audit_dataset, bridge_components, category_cues, shared_content_ngrams
from finaudit.recon.audit.financials import analyze_task1
from finaudit.recon.audit.numbers import extract_amounts, parse_table_row, supported
from finaudit.recon.audit.report import apply_audit_revisions, run_audit, load_findings
from finaudit.recon.datasets.store import load_dataset
from finaudit.recon.datasets.validate import BLOCKING_CODES, validate_dataset

ROOT = Path(__file__).resolve().parents[2]
V1 = ROOT / "data" / "recon" / "v1_draft"
V2 = ROOT / "data" / "recon" / "v2_draft"
FINDINGS = ROOT / "data" / "recon" / "review" / "archive" / "v3" / "audit_findings.json"


def codes(findings):
    return {f["code"] for f in findings}


def test_parse_table_row_handles_parentheses_dashes_and_dollar_cells():
    r = parse_table_row("Net revenues | $ | 476,750 | $ | (39,492 | ) | $ | 9,435 | $ | — | $ | 426,294")
    assert r.label == "Net revenues"
    assert r.values == [476750, -39492, 9435, None, 426294]


def test_extract_amounts_scales_and_ignores_quarter_labels_and_years():
    a = {x.raw: x.value for x in extract_amounts("Q1 2016 EPS rose to $0.15; revenue -$50.5M, up $48.6 million in 2016.")}
    assert "1" not in a and "2016" not in a
    assert a["$0.15"] == 0.15 and a["-$50.5M"] == -50.5e6 and a["$48.6 million"] == 48.6e6


def test_supported_respects_rounding_of_the_stated_figure():
    amt = extract_amounts("$50.5 million")[0]
    assert supported(amt, [50456], (1e3,))  # 50,456 thousand rounds to 50.5 million
    assert not supported(amt, [50956], (1e3,))


def test_task1_analysis_flags_growth_that_survives_restatement_and_mixed_periods():
    sncr = {"reported_financials": {"net_revenues_usd_thousands": {"FY2015": 428117, "FY2016": 476750}},
            "restated_financials": {"net_revenues_usd_thousands": {"FY2015": 372561, "FY2016": 426294}}, "management_attribution": "x"}
    an = analyze_task1(sncr)
    assert "growth_survives_restatement" in codes(an.flags)
    assert any("restated change 53,733" in f.text for f in an.facts)
    mat = {"reported_financials": {"nine_months_2017_va_usd_thousands": 561915, "q3_2017_usd_thousands": {"net_loss": -603247}},
           "restated_financials": {"nine_months_2017_va_usd_thousands": 670873, "q3_2017_usd_thousands": {"net_loss": -713445}},
           "management_attribution": "x"}
    assert "mixed_period_granularity" in codes(analyze_task1(mat).flags)


def test_audit_catches_the_synchronoss_sign_error_in_the_original_draft():
    ds = load_dataset(V1)
    f = audit_dataset(ds)["ex_case_sncr_aaer4302_t1"]
    assert "explanation_component_direction" in codes(f)
    bridges = bridge_components(ds, "ev_case_sncr_aaer4302_sncr_rest16")
    assert bridges and bridges[0]["sum_check_ok"]
    assert {c["name"]: c["value"] for c in bridges[0]["components"]}["Revenue - Evidence of Arrangement and Other Revenue"] == 9435


def test_audit_handles_side_by_side_bridges_and_other_task_specific_signals():
    ds = load_dataset(V1)
    out = audit_dataset(ds)
    assert "bridge_sum_mismatch" not in codes(out["ex_case_mat_aaer4355_t1"])  # three-month and nine-month groups
    assert "enforcement_record_quotes_passage" in codes(out["ex_case_rol_aaer4294_t2"])
    assert "no_fraud_finding" in codes(out["ex_case_mat_aaer4355_t3"])
    assert "multi_mechanism_order" in codes(out["ex_case_cmp_aaer4340_t3"])
    assert "category_cue_overlap" in codes(out["ex_case_rol_aaer4294_t3"])


def test_category_cues_and_ngram_overlap():
    assert set(category_cues("cookie jar reserves to meet consensus EPS")) >= {"EARNINGS_SMOOTHING", "ACCOUNTING_ESTIMATE"}
    g = shared_content_ngrams("reported its 40th consecutive quarter of improved revenue", "posted its 40th consecutive quarter of improved revenues")
    assert g
    assert not shared_content_ngrams("for the year ended December 31, 2016", "for the years ended December 31, 2016 and 2015")


def test_v2_draft_is_valid_unreviewed_and_has_matched_controls():
    ds = load_dataset(V2)
    assert not ds.load_errors
    issues, _ = validate_dataset(ds)
    assert not [i for i in issues if i.severity == "error" and i.code in BLOCKING_CODES]
    assert len(ds.examples) == 14
    assert all(e.review_status.value == "unreviewed" and e.gold_label is None for e in ds.examples.values())
    assert not ds.reviews  # the audit never creates a review decision
    ctrl = {e.example_id: e for e in ds.examples.values() if (e.extra or {}).get("control")}
    assert ctrl["ex_case_mat_aaer4355_t1_ctrl"].proposed_label is True
    assert ctrl["ex_case_sncr_aaer4302_t2_ctrl"].proposed_label is False
    # the corrected Synchronoss explanation no longer cites a positive adjustment as a reduction
    assert "explanation_component_direction" not in codes(audit_dataset(ds)["ex_case_sncr_aaer4302_t1"])
    # every new evidence quote verified against the stored text
    assert all(ev.quote_status.value.startswith("verified") for ev in ds.evidence.values())


def test_v1_draft_is_untouched_by_the_audit():
    ds = load_dataset(V1)
    assert len(ds.examples) == 10
    assert all("audit" not in (e.extra or {}) for e in ds.examples.values())


def test_apply_audit_revisions_writes_new_dir_and_keeps_history(tmp_path):
    res = apply_audit_revisions(V1, FINDINGS, tmp_path / "out")
    ds = load_dataset(tmp_path / "out")
    ex = ds.examples["ex_case_sncr_aaer4302_t1"]
    assert res["n_explanations_revised"] == 1
    assert ex.extra["revision_history"][0]["old"].startswith("DRAFT: Management attributes")
    assert ex.extra["audit"]["verdict"] == "revise" and ex.gold_label is None
    with pytest.raises(FileExistsError):
        apply_audit_revisions(V1, FINDINGS, tmp_path / "out")
    rep = run_audit(ds, load_findings(FINDINGS))
    assert rep["n_examples"] == 10 and rep["verdicts"]["accept"] >= 1


def test_audit_writes_batch_review_sheet(tmp_path):
    import csv
    from finaudit.recon.audit.report import write_audit
    from finaudit.recon.datasets.fixtures import write_synthetic_fixture
    from finaudit.recon.datasets.review import COLUMNS
    from finaudit.recon.datasets.store import load_dataset
    data = tmp_path / "fx"
    write_synthetic_fixture(data)
    ds = load_dataset(data)
    case = sorted(ds.cases)[0]
    want = {e for e, ex in ds.examples.items() if ex.case_id == case}
    paths = write_audit(data, None, tmp_path / "out", review_sheet=True, case_ids=[case])
    rows = list(csv.DictReader(open(paths["csv"], encoding="utf-8")))
    assert list(rows[0].keys()) == COLUMNS
    assert {r["example_id"] for r in rows} == want
    assert all(r["decision"] == r["reviewer"] == r["reviewed_at"] == "" for r in rows)


def test_batch_filter_rejects_unknown_ids(tmp_path):
    import pytest
    from finaudit.recon.datasets.fixtures import write_synthetic_fixture
    from finaudit.recon.datasets.review import select_examples
    from finaudit.recon.datasets.store import load_dataset
    write_synthetic_fixture(tmp_path / "fx")
    ds = load_dataset(tmp_path / "fx")
    assert select_examples(ds) is None
    with pytest.raises(ValueError):
        select_examples(ds, example_ids=["no_such_example"])
