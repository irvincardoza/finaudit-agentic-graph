"""Offline tests for BA handoff packet/CSV generation and Cohen's kappa agreement script."""
from __future__ import annotations

import csv
import importlib.util
from pathlib import Path

import pytest

from finaudit.recon.audit.checks import audit_dataset
from finaudit.recon.datasets.review import apply_reviews, import_reviews
from finaudit.recon.datasets.store import load_dataset
from finaudit.recon.schemas import ReviewStatus

ROOT = Path(__file__).resolve().parents[2]


def _load_script(rel: str):
    path = ROOT / "scripts" / "recon" / f"{rel}.py"
    name = Path(rel).name
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_ba_adjudication_sheet_imports_cleanly_on_synthetic(syn_ds, tmp_path):
    exp = _load_script("review/export_ba_handoff")
    checks = audit_dataset(syn_ds)
    eids = sorted(syn_ds.examples.keys())
    paths = exp.write_batch_bundle(
        syn_ds, eids, checks, tmp_path / "adj", view="adjudication",
        title="Synthetic Adj", subtitle="Synthetic test", local_prefix="data/recon/fixtures/synthetic",
    )
    rows = list(csv.DictReader(paths["csv"].open(newline="", encoding="utf-8")))
    assert len(rows) == len(eids)
    # Generated CSV must have strictly blank reviewer columns
    assert all(r["reviewer_decision"] == "" and r["reviewer_name"] == "" for r in rows)

    # Simulate human-filled decisions on synthetic fixture ONLY
    rows[0].update({
        "annotation_supported": "yes",
        "task_fit": "core",
        "input_evidence_sufficient": "yes",
        "supporting_evidence_ids": syn_ds.examples[rows[0]["example_id"]].evidence_ids[0],
        "reviewer_decision": "approve",
        "reviewer_background": "Synthetic BA",
        "reviewer_comment": "T1-R1 verified",
        "reviewer_name": "SYN_BA",
        "reviewed_at": "2099-01-01",
    })
    rows[1].update({
        "annotation_supported": "no",
        "task_fit": "boundary",
        "input_evidence_sufficient": "no",
        "reviewer_explanation": "Revised synthetic explanation",
        "reviewer_decision": "revise",
        "reviewer_background": "Synthetic BA",
        "reviewer_comment": "Fixed synthetic explanation",
        "reviewer_name": "SYN_BA",
        "reviewed_at": "2099-01-01",
    })
    filled = tmp_path / "filled_adj.csv"
    with open(filled, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=exp.BA_ADJ_COLUMNS)
        w.writeheader()
        w.writerows(rows)

    new, errs = import_reviews(syn_ds, filled)
    assert errs == [] and len(new) == 2
    apply_reviews(syn_ds, new)
    assert syn_ds.examples[rows[0]["example_id"]].review_status == ReviewStatus.accepted
    assert syn_ds.examples[rows[1]["example_id"]].gold_explanation == "Revised synthetic explanation"


def test_ba_blind_packet_hides_proposals_and_refuses_import(syn_ds, tmp_path):
    exp = _load_script("review/export_ba_handoff")
    checks = audit_dataset(syn_ds)
    eids = sorted(syn_ds.examples.keys())
    paths = exp.write_batch_bundle(
        syn_ds, eids, checks, tmp_path / "blind", view="blind",
        title="Synthetic Blind", subtitle="Synthetic blind test", local_prefix="data/recon/fixtures/synthetic",
    )
    blind_text = paths["md"].read_text(encoding="utf-8") + paths["html"].read_text(encoding="utf-8")
    for ex in syn_ds.examples.values():
        if ex.proposed_explanation:
            assert ex.proposed_explanation not in blind_text
    for banned in ("Proposed Label", "Proposed Explanation", "Automated Audit Flags", "DRAFT CONTROL"):
        assert banned not in blind_text

    header = next(csv.reader(paths["csv"].open(newline="", encoding="utf-8")))
    assert "proposed_label" not in header and "proposed_explanation" not in header and "automated_flags" not in header
    new, errs = import_reviews(syn_ds, paths["csv"])
    assert new == [] and errs and "BLIND" in errs[0]


def test_compute_agreement_kappa_and_calibration_filter(tmp_path):
    agr = _load_script("analysis/compute_agreement")
    assert agr.cohen_kappa(["a", "b", "a", "b"], ["a", "b", "a", "b"]) == pytest.approx(1.0)
    # 3 of 4 agree, marginals (2,2) vs (3,1) -> p_o=0.75, p_e=0.5 -> kappa=0.5
    assert agr.cohen_kappa(["true", "true", "false", "false"], ["true", "true", "true", "false"]) == pytest.approx(0.5)

    cols = ["example_id", "task", "issuer", "calibration_group", "reviewer_label",
            "input_evidence_sufficient", "task_fit", "reviewer_comment", "reviewer_name"]
    rows_a = [
        {"example_id": "e_cal", "task": "task2", "issuer": "CalCo", "calibration_group": "LIVE_CALIBRATION_5",
         "reviewer_label": "true", "input_evidence_sufficient": "no", "task_fit": "core", "reviewer_comment": "cal", "reviewer_name": "BA_1"},
        {"example_id": "e1", "task": "task3", "issuer": "Co1", "calibration_group": "INDEPENDENT_BLIND_KAPPA",
         "reviewer_label": "REVENUE_TIMING", "input_evidence_sufficient": "yes", "task_fit": "core", "reviewer_comment": "ok", "reviewer_name": "BA_1"},
        {"example_id": "e2", "task": "task3", "issuer": "Co2", "calibration_group": "INDEPENDENT_BLIND_KAPPA",
         "reviewer_label": "EXPENSE_DEFERRAL", "input_evidence_sufficient": "yes", "task_fit": "core", "reviewer_comment": "T3-R6", "reviewer_name": "BA_1"},
        {"example_id": "e3", "task": "task3", "issuer": "Co3", "calibration_group": "INDEPENDENT_BLIND_KAPPA",
         "reviewer_label": "EARNINGS_SMOOTHING", "input_evidence_sufficient": "yes", "task_fit": "core", "reviewer_comment": "T3-R2", "reviewer_name": "BA_1"},
    ]
    rows_b = [
        {**rows_a[0], "reviewer_name": "ANN_2"},
        {**rows_a[1], "reviewer_name": "ANN_2"},
        {**rows_a[2], "reviewer_name": "ANN_2"},
        {**rows_a[3], "reviewer_label": "ACCOUNTING_ESTIMATE", "reviewer_comment": "thought estimate", "reviewer_name": "ANN_2"},
    ]
    pa, pb = tmp_path / "a.csv", tmp_path / "b.csv"
    for p, rs in ((pa, rows_a), (pb, rows_b)):
        with open(p, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=cols)
            w.writeheader()
            w.writerows(rs)

    rep = agr.compute_agreement_report(pa, pb, exclude_calibration=True)
    assert rep["n_shared_examples"] == 3
    assert rep["fields"]["reviewer_label"]["n_scored_by_both"] == 3
    assert rep["fields"]["reviewer_label"]["raw_agreement"] == pytest.approx(2 / 3, abs=1e-3)
    assert len(rep["label_disagreements"]) == 1
    assert rep["label_disagreements"][0]["example_id"] == "e3"


@pytest.mark.skipif(
    not (ROOT / "data" / "recon" / "review" / "ba_handoff" / "batch_1_dev50" / "review_sheet_adjudication.csv").is_file(),
    reason="BA handoff bundle not generated",
)
def test_generated_ba_handoff_invariants():
    handoff = ROOT / "data" / "recon" / "review" / "ba_handoff"
    b1_adj = list(csv.DictReader((handoff / "batch_1_dev50" / "review_sheet_adjudication.csv").open(newline="", encoding="utf-8")))
    b1_blind = list(csv.DictReader((handoff / "batch_1_dev50" / "review_sheet_blind_kappa_subset.csv").open(newline="", encoding="utf-8")))
    b2a = list(csv.DictReader((handoff / "batch_2a_test_t3_part1" / "review_sheet_adjudication.csv").open(newline="", encoding="utf-8")))
    b2b = list(csv.DictReader((handoff / "batch_2b_test_t3_part2" / "review_sheet_adjudication.csv").open(newline="", encoding="utf-8")))
    b2_blind = list(csv.DictReader((handoff / "batch_2_test_t3_blind_kappa" / "review_sheet_blind_kappa_subset.csv").open(newline="", encoding="utf-8")))

    assert len(b1_adj) == 51 and len(b1_blind) == 20
    assert len(b2a) == 34 and len(b2b) == 34 and len(b2_blind) == 18

    # Zero overlap between dev50 and batch_2 test pool (by example_id AND case_id)
    dev_cases = {r["case_id"] for r in b1_adj}
    test_cases = {r["case_id"] for r in b2a + b2b}
    assert not (dev_cases & test_cases)
    assert len({r["example_id"] for r in b2a} & {r["example_id"] for r in b2b}) == 0

    # Zero fabricated review decisions anywhere
    for rows in (b1_adj, b2a, b2b):
        assert all(r["reviewer_decision"] == "" and r["reviewer_name"] == "" and r["reviewed_at"] == "" for r in rows)
    for rows in (b1_blind, b2_blind):
        assert all(r["reviewer_label"] == "" and r["reviewer_name"] == "" and r["reviewed_at"] == "" for r in rows)

    # Blind HTML packets do not leak proposed explanations
    dev = load_dataset(ROOT / "data" / "recon" / "dev50")
    blind_html = (handoff / "batch_1_dev50" / "PACKET_blind_kappa_subset.html").read_text(encoding="utf-8")
    for r in b1_blind:
        expl = dev.examples[r["example_id"]].proposed_explanation
        if expl:
            assert expl not in blind_html
