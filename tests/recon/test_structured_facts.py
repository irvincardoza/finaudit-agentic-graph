"""Structured-facts method: deterministic, lossless, span-verified, label-free, zero extra inference (SYNTHETIC fixture + inline strings)."""
import json
import pathlib

import httpx
import pytest

from finaudit.recon.datasets.store import load_dataset
from finaudit.recon.datasets.validate import validate_dataset
from finaudit.recon.datasets.visibility import render_guarded_prompt
from finaudit.recon.experiments.config import load_config
from finaudit.recon.experiments.runner import build_plan, execute
from finaudit.recon.methods import structured_facts as sf
from finaudit.recon.methods.structured_facts import (EXTRA_INFERENCE_CALLS, LEXICON_SHA256, extract_facts, facts_json, render_method_prompt,
                                               representation_quality)
from finaudit.recon.models.dryrun import DryRunBackend
from finaudit.recon.models.openrouter import ModelConfig, OpenRouterClient, build_payload
from finaudit.recon.models.prompts import TASK3_LABELS, render_prompt
from finaudit.recon.util import hash_obj, read_jsonl

from .test_runner import CFG


def clean_examples(syn_ds):
    _, q = validate_dataset(syn_ds)
    return [syn_ds.examples[e] for e, r in q.items() if not r]


def test_spans_verify_lossless_no_invented_numbers_no_labels_on_every_clean_example(syn_ds):
    exs = clean_examples(syn_ds)
    assert {e.task for e in exs} == {"task1", "task2", "task3"}
    for ex in exs:
        f = extract_facts(ex.task, ex.inputs)
        q = representation_quality(ex.task, ex.inputs, f)
        assert q["spans_verify"] and q["cue_spans_verify"] and q["number_spans_verify"] and q["lossless_sentence_text"], ex.example_id
        assert q["numbers_not_in_source"] == [] and q["label_identifiers_present"] == [] and q["extra_inference_calls"] == 0


def test_facts_depend_only_on_model_visible_inputs(syn_ds):
    """Hidden evidence, labels, explanations and review text never reach the representation: it is a pure function of ex.inputs."""
    for ex in clean_examples(syn_ds):
        blob = facts_json(extract_facts(ex.task, ex.inputs))
        for t in (ex.proposed_explanation, ex.gold_explanation):
            if t:
                assert t not in blob
        for l in syn_ds.links_for(ex.example_id):
            if l.visibility.value == "hidden":
                assert syn_ds.evidence[l.evidence_id].quote not in blob
        assert not any(lab in blob for lab in TASK3_LABELS)
    src = pathlib.Path(sf.__file__).read_text()
    assert "httpx" not in src and "openrouter" not in src.lower() and "requests" not in src  # no network, no LLM
    assert EXTRA_INFERENCE_CALLS == 0


def test_deterministic_and_hash_stable(syn_ds):
    ex = syn_ds.examples["ex_syn_A_t1"]
    a, b = facts_json(extract_facts(ex.task, ex.inputs)), facts_json(extract_facts(ex.task, ex.inputs))
    assert a == b and hash_obj(sf.LEXICONS) == LEXICON_SHA256


T1 = {"reported_financials": {"unit": "USD thousands", "revenue": {"FY2016": 1250, "FY2015": 900}, "net_income": {"FY2016": -50, "FY2015": 10}, "only_reported": {"FY2016": 5}},
      "restated_financials": {"unit": "USD thousands", "revenue": {"FY2016": 1010, "FY2015": 880}, "net_income": {"FY2016": -90, "FY2015": 12}},
      "management_attribution": "Revenue grew 25%, driven by demand. Net income was weak."}


def test_task1_deltas_are_same_item_same_period_same_unit_restatement_adjustments():
    f = extract_facts("task1", T1)
    rows = {r["item"]: r for r in f["figures"]}
    r = rows["revenue.FY2016"]
    assert r["restated_minus_reported"] == -240 and r["pct_of_reported"] == -19.2 and r["kind"] == "restatement_adjustment" and r["period"] == "FY2016" and r["unit"] == "usd_thousands"
    assert rows["revenue.FY2015"]["restated_minus_reported"] == -20                     # FY2015 is compared only with FY2015
    assert "pct_of_reported" not in rows["net_income.FY2016"] and rows["net_income.FY2016"]["restated_minus_reported"] == -40   # negative base: no percent
    assert "restated_minus_reported" not in rows["only_reported.FY2016"] and any(o["item"] == "only_reported.FY2016" for o in f["delta_omitted"])
    assert f["figure_context_as_supplied"]["reported"]["unit"] == "USD thousands"
    assert not any("unit" == r["item"] or r["item"] == "source" for r in f["figures"])   # text leaves are context, not figures
    assert "not period-over-period growth" in f["figures_note"]
    # no growth figure (FY2016 vs FY2015 within one version) is ever derived
    assert not any("growth" in k for r in f["figures"] for k in r)


def test_delta_omitted_when_period_or_unit_not_established():
    f = extract_facts("task1", {"reported_financials": {"revenue": 1250}, "restated_financials": {"revenue": 1010}, "management_attribution": "x."})
    assert "restated_minus_reported" not in f["figures"][0] and f["delta_omitted"][0]["reason"].startswith("period not identifiable")
    g = extract_facts("task1", {"reported_financials": {"revenue": {"FY2016": 5}, "unit": "USD thousands"}, "restated_financials": {"revenue": {"FY2016": 4}, "unit": "USD millions"}, "management_attribution": "x."})
    assert "restated_minus_reported" not in g["figures"][0] and "unit" in g["delta_omitted"][0]["reason"]


def test_format_control_has_paired_figures_but_no_derived_values():
    c = extract_facts("task1", T1, annotate=False)
    assert all(set(r) == {"item", "reported", "restated"} for r in c["figures"]) and "delta_omitted" not in c and "unstated" not in c


def test_sentence_figure_tag_uses_measure_names_not_period_labels():
    f = extract_facts("task1", dict(T1, management_attribution="Revenue grew 25%. Net income fell in FY2016."))
    tags = {t for s in f["sentences"] for t in s.get("mentions_figure_items", [])}
    assert tags == {"revenue", "net_income"} and not any(t.lower().startswith("fy") for t in tags)


def test_real_derived_deltas_are_all_supported_by_source_rows_and_bridges():
    from finaudit.recon.datasets.store import load_dataset
    from finaudit.recon.methods.derivation_audit import audit_all
    ds = load_dataset(pathlib.Path(__file__).resolve().parents[2] / "data/recon/v3_draft")
    rows = audit_all(ds)
    assert len(rows) == 11 and all(r["supported"] for r in rows), [r["item"] for r in rows if not r["supported"]]


def test_unstated_flags_are_scoped_to_the_model_visible_input():
    for task, inp in (("task1", T1), ("task2", {"passage": "Results improved compared to last year."}), ("task3", {"misconduct_description": "The company recorded entries."})):
        f = extract_facts(task, inp)
        assert f["unstated"] and all(u.startswith("Not explicitly stated in this input:") for u in f["unstated"])
        assert "not a finding" in f["unstated_meaning"] and "does not mean the company left it out" in f["unstated_meaning"]
        blob = " ".join(f["unstated"]).lower()
        for bad in ("omit", "misleading", "other filings", "concealed", "fail"):
            assert bad not in blob
    assert not any("mislead" in p or "omit" in p or "conceal" in p or "false" in p or "improperly" in p for pats in sf.LEXICONS["task3"].values() for p in pats)  # characterising words removed


def test_uncertainty_is_marked_when_the_text_gives_no_figures_or_base():
    f = extract_facts("task2", {"passage": "Results improved significantly compared to last year."})
    assert any("comparison base" in u for u in f["unstated"])
    f1 = extract_facts("task1", {"reported_financials": {"a": 1}, "restated_financials": {"a": 2}, "management_attribution": "Things happened."})
    assert any("any figure" in u for u in f1["unstated"]) and any("account for the reported-versus-restated" in u for u in f1["unstated"])


def test_dates_are_not_extracted_as_figures_and_abbreviations_do_not_split_sentences():
    f = extract_facts("task2", {"passage": "For the year ended December 31, 2016, Acme Inc. reported revenue of $5.2 million. It was up 3%."})
    texts = [n["text"] for s in f["sentences"] for n in s.get("numbers", [])]
    assert "$5.2 million" in texts and "3%" in texts and "31" not in texts
    assert len(f["sentences"]) == 2


def test_excerpt_separator_is_respected():
    f = extract_facts("task3", {"misconduct_description": "First excerpt here. [...] Second excerpt here."})
    assert [s["excerpt"] for s in f["sentences"]] == ["E1", "E2"]


def test_format_control_has_same_wrapper_without_annotations():
    inputs = {"passage": "Revenue increased 5% to $10 million because of demand."}
    full, ctl = extract_facts("task2", inputs), extract_facts("task2", inputs, annotate=False)
    assert ctl["sentences"][0]["text"] == full["sentences"][0]["text"] and ctl["sentences"][0]["span"] == full["sentences"][0]["span"]
    s = ctl["sentences"][0]
    assert "numbers" not in s and "cues" not in s and "unstated" not in ctl
    assert "numbers" in full["sentences"][0] and "cues" in full["sentences"][0]


@pytest.mark.parametrize("task", ["task1", "task2", "task3"])
def test_method_prompt_keeps_instructions_and_output_contract_identical_to_baseline(syn_ds, task):
    ex = next(e for e in clean_examples(syn_ds) if e.task == task)
    base, fact = render_prompt(task, ex.inputs), render_method_prompt("structured_facts", task, ex.inputs)
    assert base.split("Task:")[1:] == fact.split("Task:")[1:]          # task wording + required JSON keys unchanged
    assert fact != base and "structured facts" in fact
    if task == "task3":                                                  # the five definitions are still present, verbatim
        assert base[base.index("Classify the case"):] == fact[fact.index("Classify the case"):]
    ctl = render_method_prompt("facts_format_control", task, ex.inputs)
    assert ctl.split("Task:")[1:] == base.split("Task:")[1:] and ctl != fact
    with pytest.raises(ValueError):
        render_method_prompt("baseline", task, ex.inputs)


def test_runner_uses_method_prompts_records_zero_extra_calls_and_changes_plan_id(tmp_path, syn_dir):
    ds = load_dataset(syn_dir)
    base_cfg_p = tmp_path / "b.toml"
    base_cfg_p.write_text(CFG.format(ds=syn_dir, mode="development", out=tmp_path / "runs", maxreq=100, repair="false"))
    fact_cfg_p = tmp_path / "f.toml"
    fact_cfg_p.write_text(CFG.format(ds=syn_dir, mode="development", out=tmp_path / "runs", maxreq=100, repair="false").replace('mode = "development"', 'mode = "development"\nmethod = "structured_facts"'))
    b, f = load_config(base_cfg_p), load_config(fact_cfg_p)
    pb, pf = build_plan(b, ds, True, True), build_plan(f, ds, True, True)
    assert pb.plan_id != pf.plan_id
    for eid, p in pf.prompts.items():
        assert p == render_method_prompt("structured_facts", ds.examples[eid].task, ds.examples[eid].inputs)
        assert pb.prompts[eid] == render_guarded_prompt(ds, ds.examples[eid])
    execute(f, ds, pf, DryRunBackend(), tmp_path / "run_f", dry_run=True)
    man = json.loads((tmp_path / "run_f" / "manifest.json").read_text())
    assert man["method"] == "structured_facts" and man["extra_inference_calls_for_method"] == 0 and man["method_lexicon_sha256"] == LEXICON_SHA256
    assert json.loads((tmp_path / "run_f" / "metrics.json").read_text())["usage"]["original_calls"]["n_calls"] == len(pf.examples)  # exactly one call per example
    with pytest.raises(ValueError):
        bad = tmp_path / "bad.toml"
        bad.write_text(base_cfg_p.read_text().replace('mode = "development"', 'mode = "development"\nmethod = "magic"'))
        load_config(bad)


def test_readonly_cache_reuses_identical_requests_only(tmp_path):
    calls = []

    def handler(req):
        calls.append(1)
        return httpx.Response(200, json={"id": "g", "model": "vendor/exact-model", "provider": "P", "choices": [{"finish_reason": "stop", "message": {"content": "{}"}}],
                                         "usage": {"prompt_tokens": 1, "completion_tokens": 1, "cost": 0.001}})
    cfg = ModelConfig(model="vendor/exact-model", max_tokens=50)
    c1 = OpenRouterClient(api_key="sk-test-xx", cache_dir=tmp_path / "old", transport=httpx.MockTransport(handler), sleep=lambda s: None)
    c1.complete("same prompt", cfg)
    assert len(calls) == 1
    c2 = OpenRouterClient(api_key="sk-test-xx", cache_dir=tmp_path / "new", readonly_cache_dirs=[tmp_path / "old"], transport=httpx.MockTransport(handler), sleep=lambda s: None)
    assert c2.complete("same prompt", cfg).from_cache and len(calls) == 1          # identical payload: reused, no HTTP
    assert not c2.complete("different prompt", cfg).from_cache and len(calls) == 2  # any change: real call
    assert not c2.complete("same prompt", ModelConfig(model="vendor/exact-model", max_tokens=51)).from_cache  # any parameter change: real call
