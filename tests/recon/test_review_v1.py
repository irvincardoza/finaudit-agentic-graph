"""Tests for the v1 review packets, review fields and the frozen v0 snapshot.
Packet tests use the real v0 snapshot + audit notes in the repo (skipped if absent); importer tests use the SYNTHETIC fixture."""
import csv
import hashlib
import json
import re
from pathlib import Path

import pytest

from finaudit.recon.datasets.review import apply_reviews, import_reviews
from finaudit.recon.datasets.review_packet import ADJ_COLUMNS, BLIND_COLUMNS, visibility, write_review_v1
from finaudit.recon.datasets.store import load_dataset
from finaudit.recon.datasets.validate import formal_exclusions
from finaudit.recon.extraction.quotes import verify_quote
from finaudit.recon.models.prompts import TASK3_TEMPLATE
from finaudit.recon.schemas import ReviewStatus

ROOT = Path(__file__).resolve().parents[2]
V0 = ROOT / "data" / "recon" / "v0"
AUDIT = ROOT / "data" / "recon" / "review" / "archive" / "v1" / "audit_notes.json"
needs_v0 = pytest.mark.skipif(not (V0 / "task_examples.jsonl").exists() or not AUDIT.exists(), reason="v0 snapshot / audit notes not present")
REQUIRED_FIELDS = ["annotation_supported", "task_fit", "input_evidence_sufficient", "reviewer_label", "reviewer_explanation",
                   "supporting_evidence_ids", "reviewer_decision", "reviewer_background", "reviewer_comment"]


@pytest.fixture(scope="module")
def v0():
    return load_dataset(V0)


@pytest.fixture(scope="module")
def audit():
    return json.loads(AUDIT.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def packets(v0, tmp_path_factory):
    out = tmp_path_factory.mktemp("v1")
    return {k: p.read_text(encoding="utf-8") for k, p in write_review_v1(v0, AUDIT, out).items()}, out


@needs_v0
def test_v0_snapshot_is_frozen_and_untouched():
    manifest = (V0 / "MANIFEST.sha256").read_text(encoding="utf-8").splitlines()
    assert len(manifest) >= 20
    for line in manifest:
        digest, rel = line.split("  ", 1)
        assert hashlib.sha256((V0 / rel).read_bytes()).hexdigest() == digest, rel


@needs_v0
def test_v0_annotations_are_all_unreviewed_with_no_gold(v0):
    assert len(v0.examples) == 7 and not v0.reviews
    for ex in v0.examples.values():
        assert ex.review_status == ReviewStatus.unreviewed and ex.gold_label is None and ex.gold_explanation is None


@needs_v0
def test_audit_covers_all_examples_and_every_located_quote_verifies(v0, audit):
    assert set(audit["examples"]) == set(v0.examples)
    n = 0
    for eid, a in audit["examples"].items():
        for key in ("A", "B", "C"):
            assert a[key]["prelim"] and a[key]["why"]
        for lq in a["located"]:
            text = v0.text_of(v0.sources[lq["source_id"]])
            status, s, e = verify_quote(text, lq["quote"])
            assert status.value.startswith("verified") and (s, e) == (lq["char_start"], lq["char_end"])
            n += 1
    assert n >= 15
    assert "Not a review" in audit["status"] or "Not a review" in audit["status"].capitalize()


@needs_v0
def test_blind_view_hides_proposals_notes_and_opinions(v0, audit, packets):
    texts, out = packets
    blind = texts["blind_md"] + texts["blind_html"]
    for ex in v0.examples.values():
        assert ex.proposed_explanation not in blind
        for note in ex.extra["drafting_notes"]["ambiguities"]:
            assert note not in blind
    for a in audit["examples"].values():
        assert a["plain_summary"] not in blind
        assert all(x not in blind for x in a["extra_ambiguities"])
        assert a["A"]["why"] not in blind
    for phrase in ("Proposed answer", "preliminary view", "DISPUTED", "Known ambiguity", "PROPOSED RULE"):
        assert phrase not in blind
    header = next(csv.reader(open(out / "review_sheet_blind.csv", newline="", encoding="utf-8")))
    assert header == BLIND_COLUMNS and "proposed_label" not in header and "proposed_explanation" not in header
    assert "UNREVIEWED" in texts["blind_md"]


@needs_v0
def test_adjudication_view_has_required_content(v0, audit, packets):
    texts, out = packets
    adj = texts["adjudication_md"]
    for eid in v0.examples:
        assert eid in adj
    assert adj.count("The three separate questions") == 7
    for token in ("A. Is the PROPOSED answer supported", "B. Is the evidence NEEDED", "C. Does this example BELONG"):
        assert token in adj
    assert "DISPUTED" in adj and "PROPOSED RULE (requires reviewer/professor approval)" in adj
    assert "The audit committee did not find that management had engaged in fraud." in adj
    assert "does not require scienter and may rest on a finding of negligence" in adj
    assert "ACCOUNTING_ESTIMATE" in adj and "What you must decide" in adj and "Known ambiguity" in adj
    header = next(csv.reader(open(out / "review_sheet_adjudication.csv", newline="", encoding="utf-8")))
    assert header == ADJ_COLUMNS
    for f in REQUIRED_FIELDS:
        assert f in header
    rows = list(csv.DictReader(open(out / "review_sheet_adjudication.csv", newline="", encoding="utf-8")))
    assert len(rows) == 7 and all(r["reviewer_decision"] == "" and r["reviewer_name"] == "" for r in rows)
    assert all(r["sheet_type"] == "adjudication" for r in rows)


@needs_v0
def test_each_example_shows_exact_input_source_location_and_full_prompt(v0, packets):
    texts, _ = packets
    md = texts["adjudication_md"]
    for ex in v0.examples.values():
        for k, v in ex.inputs.items():
            if isinstance(v, str):
                assert v in md
    assert md.count("Where in the document") >= 30 and md.count("Local reference") >= 30
    assert "order paragraph" in md and "page " in md
    assert md.count("You are ") >= 7  # Appendix A: full prompts


@needs_v0
def test_visibility_is_decided_per_example(v0):
    t2 = v0.examples["ex_case_sncr_aaer4302_t2"]
    vis = {e: visibility(t2, v0.evidence[e]) for e in t2.evidence_ids}
    assert vis["ev_case_sncr_aaer4302_sncr_mgmt"] == "visible"
    assert vis["ev_case_sncr_aaer4302_sncr_aaer_sum2"] == "hidden"   # stored role input_source, but NOT in this example's input
    t1 = v0.examples["ex_case_sncr_aaer4302_t1"]
    assert visibility(t1, v0.evidence["ev_case_sncr_aaer4302_sncr_rest16"]) == "partial"
    assert visibility(t1, v0.evidence["ev_case_sncr_aaer4302_sncr_aaer_sum2"]) == "hidden"


@needs_v0
def test_task3_definitions_in_instructions_match_the_paper_prompt():
    doc = (ROOT / "docs" / "recon" / "archive" / "REVIEWER_INSTRUCTIONS.md").read_text(encoding="utf-8").replace("’", "'")
    defs = re.findall(r'"Assigned when[^"]+"', TASK3_TEMPLATE.replace('",\n', '"\n'))
    assert len(defs) == 5
    for d in defs:
        assert d.strip('"') in doc
    for must in ("No reliability claim", "does not describe any reviewer as an accounting expert", "escalate", "not** by itself evidence of fraud", "reviewer_background"):
        assert must in doc


# ---- importer for the v1 adjudication sheet (SYNTHETIC fixture) -----------------------------------
def v1_row(ds, eid, **kw):
    row = {"sheet_type": "adjudication", "example_id": eid, "reviewer_name": "SYNTHETIC_TEST_REVIEWER", "reviewed_at": "2099-01-02",
           "reviewer_background": "synthetic test background", "annotation_supported": "yes", "task_fit": "core", "input_evidence_sufficient": "yes",
           "reviewer_decision": "approve", "reviewer_label": "", "reviewer_explanation": "", "supporting_evidence_ids": "", "reviewer_comment": ""}
    row.update(kw)
    return row


def write_sheet(path, rows):
    cols = list(rows[0].keys())
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    return path


def test_blind_sheet_is_never_imported_as_approval(syn_ds, tmp_path):
    p = write_sheet(tmp_path / "b.csv", [v1_row(syn_ds, "ex_syn_A_t3", sheet_type="blind_first_pass")])
    new, errs = import_reviews(syn_ds, p)
    assert new == [] and "BLIND" in errs[0]


def test_partial_reviewed_at_is_an_error_not_a_crash(syn_ds, tmp_path):
    p = write_sheet(tmp_path / "d.csv", [v1_row(syn_ds, "ex_syn_A_t3", reviewed_at="2099-01")])
    new, errs = import_reviews(syn_ds, p)
    assert new == [] and "YYYY-MM-DD" in errs[0]


def test_v1_adjudication_approve_revise_escalate_reject(syn_ds, tmp_path):
    rows = [v1_row(syn_ds, "ex_syn_A_t3", supporting_evidence_ids="ev_syn_A_t3_in", reviewer_comment="ok"),
            v1_row(syn_ds, "ex_syn_B_t3", reviewer_decision="revise", reviewer_label="NARRATIVE_DISTORTION", task_fit="boundary"),
            v1_row(syn_ds, "ex_syn_A_t1", reviewer_decision="escalate", annotation_supported="unclear", task_fit="unclear", input_evidence_sufficient="unclear"),
            v1_row(syn_ds, "ex_syn_A_t2", reviewer_decision="reject", annotation_supported="no", task_fit="out_of_scope", input_evidence_sufficient="no"),
            v1_row(syn_ds, "ex_syn_B_t1", reviewer_decision="")]  # blank decision => stays unreviewed
    new, errs = import_reviews(syn_ds, write_sheet(tmp_path / "a.csv", rows))
    assert errs == [] and len(new) == 4
    apply_reviews(syn_ds, new)
    ex = syn_ds.examples
    assert ex["ex_syn_A_t3"].review_status == ReviewStatus.accepted and ex["ex_syn_A_t3"].gold_label == "REVENUE_TIMING"
    assert ex["ex_syn_B_t3"].gold_label == "NARRATIVE_DISTORTION" and ex["ex_syn_B_t3"].proposed_label == "ACCOUNTING_ESTIMATE"
    assert ex["ex_syn_A_t1"].review_status == ReviewStatus.escalated and ex["ex_syn_A_t1"].gold_label is None
    assert ex["ex_syn_A_t2"].review_status == ReviewStatus.rejected and ex["ex_syn_B_t1"].review_status == ReviewStatus.unreviewed
    r = next(r for r in syn_ds.reviews.values() if r.example_id == "ex_syn_A_t3")
    assert r.annotation_supported == "yes" and r.task_fit == "core" and r.supporting_evidence_ids == ["ev_syn_A_t3_in"] and r.reviewer_background
    assert "data_origin:synthetic_fixture" in formal_exclusions(syn_ds, ex["ex_syn_A_t3"])  # still never formal-eligible
    assert "no_human_review_record" not in formal_exclusions(syn_ds, ex["ex_syn_A_t3"])
    assert "no_human_review_record" in formal_exclusions(syn_ds, ex["ex_syn_A_t1"])      # escalate is not an approval


@pytest.mark.parametrize("override,frag", [
    ({"reviewer_background": ""}, "reviewer_background"),
    ({"reviewer_name": ""}, "reviewer_name"),
    ({"reviewed_at": ""}, "reviewed_at"),
    ({"annotation_supported": ""}, "'approve' requires"),
    ({"annotation_supported": "no"}, "cannot 'approve'"),
    ({"task_fit": "out_of_scope"}, "cannot 'approve'"),
    ({"reviewer_label": "NARRATIVE_DISTORTION"}, "use 'revise'"),
    ({"reviewer_explanation": "different"}, "use 'revise'"),
    ({"reviewer_decision": "maybe"}, "reviewer_decision must be one of"),
    ({"task_fit": "mostly"}, "task_fit must be one of"),
    ({"supporting_evidence_ids": "ev_does_not_exist"}, "unknown supporting_evidence_ids"),
    ({"reviewer_decision": "revise"}, "'revise' needs"),
    ({"reviewer_decision": "revise", "reviewer_label": "SIXTH_CATEGORY"}, "five categories"),
])
def test_v1_import_rejects_incomplete_or_contradictory_rows(syn_ds, tmp_path, override, frag):
    new, errs = import_reviews(syn_ds, write_sheet(tmp_path / "a.csv", [v1_row(syn_ds, "ex_syn_A_t3", **override)]))
    assert new == [] and len(errs) == 1 and frag in errs[0], errs


def test_legacy_import_still_works(syn_ds, tmp_path):
    p = write_sheet(tmp_path / "l.csv", [{"example_id": "ex_syn_A_t3", "decision": "accept", "reviewer": "SYNTHETIC_TEST_REVIEWER", "reviewed_at": "2099-01-02",
                                           "label_override": "", "explanation_override": "", "notes": ""}])
    new, errs = import_reviews(syn_ds, p)
    assert errs == [] and len(new) == 1 and new[0].decision == "accept"
