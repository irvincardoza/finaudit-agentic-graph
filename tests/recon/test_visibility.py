"""Per-example evidence visibility: explicit allowlists, fail-closed rendering, and leak paths (SYNTHETIC fixture only)."""
import pytest

from finaudit.recon.datasets.store import load_dataset, save_dataset
from finaudit.recon.datasets.validate import validate_dataset
from finaudit.recon.datasets.visibility import (JOIN, VisibilityError, allowlisted_inputs, check_visibility, derive_links, render_guarded_prompt)
from finaudit.recon.models.prompts import render_prompt
from finaudit.recon.schemas import (EvidenceLink, EvidenceRole, ExampleEvidenceRole, ExampleVisibility, Review)


def codes(issues):
    return {i.code for i in issues if i.severity == "error"}


def test_clean_examples_render_and_match_plain_render(syn_ds):
    ex = syn_ds.examples["ex_syn_A_t3"]
    assert not check_visibility(syn_ds, ex)
    assert render_guarded_prompt(syn_ds, ex) == render_prompt("task3", ex.inputs)


def test_unknown_visibility_fails_closed(syn_ds):
    ex = syn_ds.examples["ex_syn_A_t2"]
    for l in syn_ds.links_for(ex.example_id):
        del syn_ds.links[l.link_id]
    assert "visibility_unknown" in codes(check_visibility(syn_ds, ex))
    with pytest.raises(VisibilityError):
        render_guarded_prompt(syn_ds, ex)
    _, quality = validate_dataset(syn_ds)
    assert any(r.startswith("visibility:visibility_unknown") for r in quality[ex.example_id])  # excluded from every run


def test_one_missing_link_is_enough_to_fail(syn_ds):
    ex = syn_ds.examples["ex_syn_A_t1"]
    victim = next(l for l in syn_ds.links_for(ex.example_id) if l.visibility == ExampleVisibility.hidden)
    del syn_ds.links[victim.link_id]
    assert "visibility_unknown" in codes(check_visibility(syn_ds, ex))


def test_invalid_link_values_are_rejected_by_schema():
    with pytest.raises(Exception):
        EvidenceLink(link_id="l", example_id="e", evidence_id="v", example_role="model_input", visibility="maybe", field="passage")
    with pytest.raises(ValueError):  # model_input but hidden
        EvidenceLink(link_id="l", example_id="e", evidence_id="v", example_role=ExampleEvidenceRole.model_input, visibility=ExampleVisibility.hidden, field="passage")
    with pytest.raises(ValueError):  # label_support but visible
        EvidenceLink(link_id="l", example_id="e", evidence_id="v", example_role=ExampleEvidenceRole.label_support, visibility=ExampleVisibility.visible)
    with pytest.raises(ValueError):  # visible without a field
        EvidenceLink(link_id="l", example_id="e", evidence_id="v", example_role=ExampleEvidenceRole.model_input, visibility=ExampleVisibility.visible)


def test_same_evidence_is_input_for_one_example_and_hidden_for_another(syn_ds):
    """Roles live on (example, evidence) links: one AAER sentence is the Task 3 input and ALSO hidden label support for Task 2 of the same case."""
    shared = "ev_syn_A_t3_in"
    t2 = syn_ds.examples["ex_syn_A_t2"]
    syn_ds.examples[t2.example_id] = t2.model_copy(update={"evidence_ids": [*t2.evidence_ids, shared]})
    links = derive_links(syn_ds)
    syn_ds.links = links
    assert links["lnk_ex_syn_A_t3__" + shared].visibility == ExampleVisibility.visible
    assert links["lnk_ex_syn_A_t2__" + shared].visibility == ExampleVisibility.hidden
    assert links["lnk_ex_syn_A_t2__" + shared].example_role == ExampleEvidenceRole.label_support
    assert not check_visibility(syn_ds, syn_ds.examples["ex_syn_A_t2"]) and not check_visibility(syn_ds, syn_ds.examples["ex_syn_A_t3"])
    assert syn_ds.evidence[shared].quote not in render_guarded_prompt(syn_ds, syn_ds.examples["ex_syn_A_t2"])
    assert syn_ds.evidence[shared].quote in render_guarded_prompt(syn_ds, syn_ds.examples["ex_syn_A_t3"])


def test_hidden_evidence_text_in_input_is_rejected(syn_ds):
    ex = syn_ds.examples["ex_syn_A_t2"]
    hidden = next(syn_ds.evidence[l.evidence_id] for l in syn_ds.links_for(ex.example_id) if l.visibility == ExampleVisibility.hidden)
    leaky = ex.model_copy(update={"inputs": {"passage": ex.inputs["passage"] + JOIN + hidden.quote}})
    syn_ds.examples[ex.example_id] = leaky
    c = codes(check_visibility(syn_ds, leaky))
    assert "hidden_evidence_in_input" in c and "input_not_from_allowlist" in c
    with pytest.raises(VisibilityError):
        render_guarded_prompt(syn_ds, leaky)


def test_text_not_in_the_allowlist_is_rejected_even_if_innocent(syn_ds):
    ex = syn_ds.examples["ex_syn_A_t3"]
    extra = ex.model_copy(update={"inputs": {"misconduct_description": ex.inputs["misconduct_description"] + " Extra unlisted sentence."}})
    assert "input_not_from_allowlist" in codes(check_visibility(syn_ds, extra))


@pytest.mark.parametrize("field,value", [
    ("proposed_explanation", "Revenue was recognized before delivery by shipping early at period end."),
    ("gold_explanation", "Gold: the allowance estimate was manipulated to inflate earnings."),
])
def test_explanations_cannot_enter_input(syn_ds, field, value):
    ex = syn_ds.examples["ex_syn_A_t3"]
    ex2 = ex.model_copy(update={field: value, "inputs": {"misconduct_description": ex.inputs["misconduct_description"] + " " + value}})
    assert "answer_revealing_text_in_input" in codes(check_visibility(syn_ds, ex2))


def test_review_notes_cannot_enter_input(syn_ds):
    ex = syn_ds.examples["ex_syn_A_t3"]
    note = "Reviewer thinks this is clearly a premature revenue case, not smoothing."
    syn_ds.reviews["r1"] = Review(review_id="r1", example_id=ex.example_id, reviewer="Test Reviewer", reviewed_at="2099-01-01", decision="revise", notes=note)
    ex2 = ex.model_copy(update={"inputs": {"misconduct_description": ex.inputs["misconduct_description"] + " " + note}})
    assert "answer_revealing_text_in_input" in codes(check_visibility(syn_ds, ex2))


def test_drafting_notes_and_case_metadata_cannot_enter_input(syn_ds):
    ex = syn_ds.examples["ex_syn_A_t3"]
    note = "Ambiguity noted by the annotator about the dominant mechanism of this case."
    ex2 = ex.model_copy(update={"extra": {"drafting_notes": {"ambiguities": [note]}}, "inputs": {"misconduct_description": ex.inputs["misconduct_description"] + " " + note}})
    assert "answer_revealing_text_in_input" in codes(check_visibility(syn_ds, ex2))
    case = syn_ds.cases[ex.case_id]
    syn_ds.cases[ex.case_id] = case.model_copy(update={"summary": "Enforcement summary: the issuer was charged with premature revenue recognition."})
    ex3 = ex.model_copy(update={"inputs": {"misconduct_description": ex.inputs["misconduct_description"] + " Enforcement summary: the issuer was charged with premature revenue recognition."}})
    assert "answer_revealing_text_in_input" in codes(check_visibility(syn_ds, ex3))


def test_label_identifier_cannot_enter_task3_input(syn_ds):
    ex = syn_ds.examples["ex_syn_A_t3"]
    ex2 = ex.model_copy(update={"inputs": {"misconduct_description": ex.inputs["misconduct_description"] + " REVENUE_TIMING"}})
    assert "label_identifier_in_input" in codes(check_visibility(syn_ds, ex2))


def test_task1_figures_must_come_from_allowlisted_evidence(syn_ds):
    ex = syn_ds.examples["ex_syn_A_t1"]
    inputs = dict(ex.inputs, reported_financials={"revenue": 9999, "net_income": 180})
    ex2 = ex.model_copy(update={"inputs": inputs})
    assert "input_not_from_allowlist" in codes(check_visibility(syn_ds, ex2))


def test_prompt_contains_no_labels_explanations_or_hidden_evidence_for_every_clean_example(syn_ds):
    _, quality = validate_dataset(syn_ds)
    clean = [e for e, r in quality.items() if not r]
    assert clean
    for eid in clean:
        ex = syn_ds.examples[eid]
        prompt = render_guarded_prompt(syn_ds, ex)
        for l in syn_ds.links_for(eid):
            if l.visibility == ExampleVisibility.hidden:
                assert syn_ds.evidence[l.evidence_id].quote not in prompt
        for t in (ex.proposed_explanation, ex.gold_explanation):
            if t:
                assert t not in prompt
        assert "proposed_label" not in prompt and "UNREVIEWED" not in prompt and "gold" not in prompt.lower()
        assert not (set(allowlisted_inputs(syn_ds, ex)) - set(ex.inputs))


def test_links_round_trip_through_disk(syn_ds, tmp_path):
    syn_ds.root = tmp_path / "copy"
    syn_ds.root.mkdir()
    save_dataset(syn_ds)
    assert len(load_dataset(syn_ds.root).links) == len(syn_ds.links) > 0


def test_formal_research_mode_still_rejects_every_unreviewed_v3_example():
    """The real v3_draft dataset has 15 UNREVIEWED examples; a formal-mode plan must find none eligible (formal runs reject unreviewed data)."""
    import pathlib
    from finaudit.recon.experiments.config import load_config
    from finaudit.recon.experiments.runner import build_plan
    from finaudit.recon.datasets.validate import formal_exclusions
    root = pathlib.Path(__file__).resolve().parents[2]
    ds = load_dataset(root / "data/recon/v3_draft")
    assert len(ds.examples) == 15 and all(e.gold_label is None and e.review_status.value == "unreviewed" for e in ds.examples.values())
    assert all(formal_exclusions(ds, e) for e in ds.examples.values())
    cfg = load_config(root / "configs/recon/experiments/dev_cmp_v3_A_baseline_qwen.toml")
    cfg.mode = "formal"
    import pytest as _pt
    with _pt.raises(SystemExit, match="no eligible examples|not eligible/selected"):
        build_plan(cfg, ds, allow_unreviewed_dev=False, dry_run=True)
    cfg.mode = "development"
    with _pt.raises(SystemExit, match="allow-unreviewed-dev"):
        build_plan(cfg, ds, allow_unreviewed_dev=False, dry_run=True)
