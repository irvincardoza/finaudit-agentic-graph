import csv
import json
import shutil

import pytest

from finaudit.recon.datasets.fixtures import write_synthetic_fixture
from finaudit.recon.datasets.review import apply_reviews, export_review_packet, import_reviews
from finaudit.recon.datasets.splits import case_groups, make_splits, validate_splits
from finaudit.recon.datasets.store import load_dataset, save_dataset
from finaudit.recon.datasets.validate import BLOCKING_CODES, formal_exclusions, readiness_report, validate_dataset
from finaudit.recon.schemas import DataOrigin, ReviewStatus, SplitManifest


def codes(issues, severity="error"):
    return {i.code for i in issues if i.severity == severity}


def test_fixture_validates_with_only_intended_per_example_defects(syn_ds):
    issues, quality = validate_dataset(syn_ds)
    assert not (codes(issues) & BLOCKING_CODES)
    assert codes(issues) == {"quote_not_found", "label_identifier_in_input", "input_not_from_allowlist"}
    assert {i.ref for i in issues if i.code == "input_not_from_allowlist"} == {"ex_syn_C_t2_placeholder", "ex_syn_C_t3_leak"}
    assert any(r.startswith("placeholder_input") for r in quality["ex_syn_C_t2_placeholder"])
    assert "no_input_source_evidence" in quality["ex_syn_C_t2_placeholder"]
    assert any(r.startswith("quote_unverified") for r in quality["ex_syn_C_t2_badquote"])
    assert "leakage:label_identifier_in_input" in quality["ex_syn_C_t3_leak"]
    clean = [e for e, r in quality.items() if not r]
    assert len(clean) == 8 and len(syn_ds.examples) == 11


def test_readiness_reports_exclusions_single_class_and_nothing_formal(syn_ds):
    rep = readiness_report(syn_ds)
    assert rep["any_formal_ready"] is False and rep["data_origin"] == ["synthetic_fixture"]
    assert rep["tasks"]["task2"]["eligible_development"] == 2 and rep["tasks"]["task2"]["eligible_formal"] == 0
    assert rep["case_task_coverage"]["case_syn_D"]["task1"] == "no_example_in_dataset"   # unsupported task: explicit, not assumed
    assert rep["case_task_coverage"]["case_syn_C"]["task2"].startswith("excluded:")


def test_all_generated_annotations_start_unreviewed(syn_ds):
    assert {e.review_status for e in syn_ds.examples.values()} == {ReviewStatus.unreviewed}
    assert all(e.gold_label is None for e in syn_ds.examples.values())


def test_raw_bytes_tamper_detected(syn_dir):
    ds = load_dataset(syn_dir)
    src = next(iter(ds.sources.values()))
    (syn_dir / src.raw_path).write_bytes(b"tampered")
    issues, _ = validate_dataset(load_dataset(syn_dir))
    assert "raw_sha_mismatch" in codes(issues)


def test_stale_offsets_after_text_version_change(syn_dir):
    ds = load_dataset(syn_dir)
    ev = ds.evidence["ev_syn_A_t1_in"]
    ds.evidence[ev.evidence_id] = ev.model_copy(update={"text_sha256": "0" * 64})
    save_dataset(ds)
    assert "stale_offsets" in codes(validate_dataset(load_dataset(syn_dir))[0])


def test_missing_evidence_reference_blocks(syn_dir):
    ds = load_dataset(syn_dir)
    ex = ds.examples["ex_syn_A_t2"]
    ds.examples["ex_syn_A_t2"] = ex.model_copy(update={"evidence_ids": ["ev_nope"]})
    save_dataset(ds)
    issues, quality = validate_dataset(load_dataset(syn_dir))
    assert "dangling_evidence" in codes(issues) and "dangling_evidence" in codes(issues) & BLOCKING_CODES
    assert "no_input_source_evidence" in quality["ex_syn_A_t2"]


def test_hidden_evidence_leak_into_task2_input_is_flagged(syn_dir):
    ds = load_dataset(syn_dir)
    hidden = ds.evidence["ev_syn_A_t2_sup"].quote          # label_support quote from the AAER (must stay hidden)
    long_hidden = "Synthetica recognized revenue on widgets before delivery by shipping early to distributors at period end."
    ev = ds.evidence["ev_syn_A_t2_sup"].model_copy(update={"quote": long_hidden, "char_start": None, "char_end": None})
    ds.evidence[ev.evidence_id] = ev
    ex = ds.examples["ex_syn_A_t2"]
    ds.examples[ex.example_id] = ex.model_copy(update={"inputs": {"passage": "Context. " + long_hidden}})
    save_dataset(ds)
    issues, quality = validate_dataset(load_dataset(syn_dir))
    assert "hidden_evidence_in_input" in codes(issues) and "leakage:hidden_evidence_in_input" in quality["ex_syn_A_t2"]


def test_mixed_synthetic_and_research_origin_is_blocking(syn_dir):
    ds = load_dataset(syn_dir)
    c = ds.cases["case_syn_A"]
    ds.cases["case_syn_A"] = c.model_copy(update={"data_origin": DataOrigin.research})
    save_dataset(ds)
    assert "mixed_data_origin" in codes(validate_dataset(load_dataset(syn_dir))[0])


# ---- splits --------------------------------------------------------------------------------------
def test_related_cases_share_a_group(syn_ds):
    g = case_groups(syn_ds)
    assert g["case_syn_C"] == g["case_syn_D"] and g["case_syn_A"] != g["case_syn_B"]


def test_make_splits_never_separates_related_groups(syn_ds):
    for seed in range(20):
        m = make_splits(syn_ds, {"train": 0.5, "test": 0.5}, seed)
        assert not [i for i in validate_splits(syn_ds, m) if i.severity == "error"]
        assert m.status == "grouped_split"
        assert m.assignments["ex_syn_C_t3"] == m.assignments["ex_syn_D_t3"]


def test_split_leakage_detected(syn_ds):
    m = make_splits(syn_ds, {"train": 0.5, "test": 0.5}, 1)
    bad = dict(m.assignments)
    bad["ex_syn_C_t3"], bad["ex_syn_D_t3"] = "train", "test"          # related event group crosses splits
    issues = validate_splits(syn_ds, SplitManifest(**{**m.model_dump(), "assignments": bad}))
    assert "split_group_leakage" in codes(issues)


def test_single_split_is_labelled_development_pilot_not_heldout(syn_ds):
    m = make_splits(syn_ds, {"dev": 1.0}, 3)
    assert m.status == "development_pilot_not_heldout" and "NOT a validated held-out" in m.notes


# ---- review import/export ------------------------------------------------------------------------
def fill(csv_path, updates):
    rows = list(csv.DictReader(open(csv_path, newline="")))
    for r in rows:
        r.update(updates.get(r["example_id"], {}))
    with open(csv_path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=rows[0].keys())
        w.writeheader(); w.writerows(rows)


def test_review_export_contains_prompt_flags_and_blank_decisions(syn_ds, tmp_path):
    c, md = export_review_packet(syn_ds, tmp_path)
    rows = list(csv.DictReader(open(c, newline="")))
    assert len(rows) == 11 and all(r["decision"] == "" and r["reviewer"] == "" for r in rows)
    assert "SYNTHETIC FIXTURE" in md.read_text(encoding="utf-8")
    leak = next(r for r in rows if r["example_id"] == "ex_syn_C_t3_leak")
    assert "leakage:label_identifier_in_input" in leak["automated_flags"]


def test_blank_decisions_import_nothing_pipeline_never_fabricates(syn_ds, tmp_path):
    c, _ = export_review_packet(syn_ds, tmp_path)
    new, errs = import_reviews(syn_ds, c)
    assert new == [] and errs == []


def test_decision_without_reviewer_identity_is_rejected(syn_ds, tmp_path):
    c, _ = export_review_packet(syn_ds, tmp_path)
    fill(c, {"ex_syn_A_t1": {"decision": "accept"}})
    new, errs = import_reviews(syn_ds, c)
    assert new == [] and "reviewer and reviewed_at are required" in errs[0]


def test_accept_revise_reject_flow_and_formal_gating(syn_ds, tmp_path):
    c, _ = export_review_packet(syn_ds, tmp_path)
    who = {"reviewer": "SYNTHETIC_TEST_REVIEWER", "reviewed_at": "2099-01-02"}
    fill(c, {"ex_syn_A_t3": {**who, "decision": "accept"},
             "ex_syn_B_t3": {**who, "decision": "revise", "label_override": "NARRATIVE_DISTORTION"},
             "ex_syn_A_t2": {**who, "decision": "reject"}})
    new, errs = import_reviews(syn_ds, c)
    assert errs == [] and len(new) == 3
    apply_reviews(syn_ds, new)
    a, b, r = (syn_ds.examples[i] for i in ("ex_syn_A_t3", "ex_syn_B_t3", "ex_syn_A_t2"))
    assert a.review_status == ReviewStatus.accepted and a.gold_label == "REVENUE_TIMING"
    assert b.gold_label == "NARRATIVE_DISTORTION" and b.proposed_label == "ACCOUNTING_ESTIMATE"   # proposal preserved
    assert r.review_status == ReviewStatus.rejected and r.gold_label is None
    # even human-reviewed, synthetic data is never formal-eligible
    assert "data_origin:synthetic_fixture" in formal_exclusions(syn_ds, a)
    # re-import is idempotent
    assert import_reviews(syn_ds, c)[0] == []


def test_bad_override_rows_are_reported(syn_ds, tmp_path):
    c, _ = export_review_packet(syn_ds, tmp_path)
    who = {"reviewer": "R", "reviewed_at": "2099-01-02"}
    fill(c, {"ex_syn_A_t3": {**who, "decision": "revise", "label_override": "SIXTH_CATEGORY"},
             "ex_syn_A_t1": {**who, "decision": "accept", "label_override": "true"},
             "ex_syn_B_t3": {**who, "decision": "maybe"}})
    new, errs = import_reviews(syn_ds, c)
    assert new == [] and len(errs) == 3


def test_accepted_status_without_review_record_is_not_formal(syn_ds):
    ex = syn_ds.examples["ex_syn_A_t3"]
    syn_ds.examples[ex.example_id] = ex.model_copy(update={"review_status": ReviewStatus.accepted, "gold_label": "REVENUE_TIMING"})
    assert "no_human_review_record" in formal_exclusions(syn_ds, syn_ds.examples[ex.example_id])


def test_readiness_reports_documented_unsupported_task_reason(syn_ds):
    c = syn_ds.cases["case_syn_D"]
    syn_ds.cases["case_syn_D"] = c.model_copy(update={"extra": {"unsupported_tasks": {"task1": "no restatement exists"}}})
    rep = readiness_report(syn_ds)
    assert rep["case_task_coverage"]["case_syn_D"]["task1"] == "not_constructed: no restatement exists"
    assert rep["case_task_coverage"]["case_syn_D"]["task2"] == "no_example_in_dataset"
