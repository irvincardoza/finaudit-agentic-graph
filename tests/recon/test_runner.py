import json

import pytest

from finaudit.recon.datasets.review import apply_reviews
from finaudit.recon.datasets.store import load_dataset, save_dataset
from finaudit.recon.experiments.config import load_config
from finaudit.recon.experiments.runner import BANNER_DEV, BANNER_DRY, BANNER_SYNTH, build_plan, execute
from finaudit.recon.models.dryrun import DryRunBackend
from finaudit.recon.models.openrouter import OpenRouterError
from finaudit.recon.schemas import Review
from finaudit.recon.util import read_jsonl

from .conftest import ScriptedBackend, gold_echo

CFG = """
[experiment]
name = "t"
dataset_dir = '{ds}'  # TOML literal string: Windows paths have backslashes
mode = "{mode}"
max_examples_per_task = 10
output_dir = '{out}'
[model]
model = "test/model"
max_tokens = 200
[limits]
max_requests = {maxreq}
max_cost_usd = 1.0
[pricing]
prompt_per_mtok = 1.0
completion_per_mtok = 2.0
[repair]
enabled = {repair}
"""


def cfg_for(tmp_path, ds_dir, mode="development", maxreq=100, repair="false"):
    p = tmp_path / "c.toml"
    p.write_text(CFG.format(ds=ds_dir, mode=mode, out=tmp_path / "runs", maxreq=maxreq, repair=repair))
    return load_config(p)


def test_formal_mode_rejects_unreviewed_examples(tmp_path, syn_dir):
    with pytest.raises(SystemExit, match="no eligible examples"):
        build_plan(cfg_for(tmp_path, syn_dir, "formal"), load_dataset(syn_dir), allow_unreviewed_dev=False, dry_run=True)


def test_development_mode_needs_explicit_override_flag(tmp_path, syn_dir):
    with pytest.raises(SystemExit, match="allow-unreviewed-dev"):
        build_plan(cfg_for(tmp_path, syn_dir), load_dataset(syn_dir), False, True)
    with pytest.raises(SystemExit, match="contradicts"):
        build_plan(cfg_for(tmp_path, syn_dir, "formal"), load_dataset(syn_dir), True, True)


def test_formal_mode_still_rejects_reviewed_synthetic_data(tmp_path, syn_dir):
    ds = load_dataset(syn_dir)
    r = Review(review_id="r1", example_id="ex_syn_A_t3", reviewer="SYNTHETIC_TEST_REVIEWER", reviewed_at="2099-01-01", decision="accept")
    apply_reviews(ds, [r])
    save_dataset(ds)
    with pytest.raises(SystemExit, match="no eligible"):
        build_plan(cfg_for(tmp_path, syn_dir, "formal"), load_dataset(syn_dir), False, True)


def test_offline_end_to_end_dry_run_with_banners_and_artifacts(tmp_path, syn_dir):
    cfg = cfg_for(tmp_path, syn_dir)
    ds = load_dataset(syn_dir)
    plan = build_plan(cfg, ds, True, True)
    assert {BANNER_DEV, BANNER_SYNTH, BANNER_DRY} <= set(plan.banners)
    assert len(plan.examples) == 8  # 3 defective examples excluded with reasons
    run = tmp_path / "run"
    m = execute(cfg, ds, plan, DryRunBackend(), run, dry_run=True)
    assert m["n_completed"] == 8 and BANNER_DEV in m["banner"]
    for f in ("manifest.json", "metrics.json", "predictions.jsonl", "raw_responses.jsonl", "report.md"):
        assert (run / f).is_file()
    rep = (run / "report.md").read_text(encoding="utf-8")
    assert rep.startswith("# SYNTHETIC FIXTURE") and "UNREVIEWED DEVELOPMENT RESULTS" in rep and "context only" in rep
    man = json.loads((run / "manifest.json").read_text(encoding="utf-8"))
    assert man["dry_run"] is True and man["model_config"]["model"] == "test/model" and len(man["prompt_template_hash"]) == 64
    rows = [o for _, o in read_jsonl(run / "predictions.jsonl")]
    assert all(r["gold_source"] == "UNREVIEWED_proposed" for r in rows)
    assert all(r["response"]["dry_run"] and r["response"]["model_returned"] == "dry-run/stub" for r in rows)


def test_invalid_outputs_are_retained_and_counted_not_dropped(tmp_path, syn_dir):
    cfg = cfg_for(tmp_path, syn_dir)
    ds = load_dataset(syn_dir)
    plan = build_plan(cfg, ds, True, False)
    be = ScriptedBackend(lambda p, n: "I think it is misleading" if n % 2 else gold_echo(p, n))
    run = tmp_path / "run"
    m = execute(cfg, ds, plan, be, run, dry_run=False)
    assert m["n_completed"] == 8
    for t in m["tasks"].values():
        c = t["classification"]
        assert c["n_total"] == t["n"] and c["n_invalid"] > 0 and t["invalid_reasons"] == {"not_json": c["n_invalid"]}
    raw = [o for _, o in read_jsonl(run / "raw_responses.jsonl")]
    assert any(r["response"]["text"] == "I think it is misleading" for r in raw)  # invalid text kept verbatim


def test_resumable_execution_skips_completed_examples(tmp_path, syn_dir):
    cfg = cfg_for(tmp_path, syn_dir)
    ds = load_dataset(syn_dir)
    plan = build_plan(cfg, ds, True, False)
    run = tmp_path / "run"
    b1 = ScriptedBackend(gold_echo)
    cfg.max_requests = 3
    m1 = execute(cfg, ds, plan, b1, run, dry_run=False)
    assert len(b1.calls) == 3 and m1["stop_reason"] == "max_requests reached"
    cfg.max_requests = 100
    b2 = ScriptedBackend(gold_echo)
    m2 = execute(cfg, ds, plan, b2, run, dry_run=False)
    assert len(b2.calls) == 5 and m2["n_completed"] == 8 and m2["stop_reason"] is None


def _repair_script(p, n):
    if "Return ONLY the corrected JSON" in p:
        if "is_misleading" in p:
            return ('{"is_misleading": true, "explanation": "fixed"}', {"cost": 0.002})
        if "attribution_correct" in p:
            return ('{"attribution_correct": false, "explanation": "fixed"}', {"cost": 0.002})
        return ('{"fraud_category": "REVENUE_TIMING", "explanation": "fixed"}', {"cost": 0.002})
    return ("not json", {"cost": 0.01})


def test_repair_is_off_by_default_and_costed_separately_when_on(tmp_path, syn_dir):
    ds = load_dataset(syn_dir)
    cfg = cfg_for(tmp_path, syn_dir, repair="true")
    m = execute(cfg, ds, build_plan(cfg, ds, True, False), ScriptedBackend(_repair_script), tmp_path / "r1", dry_run=False)
    u = m["usage"]
    assert u["repair_calls"]["n_calls"] == 8 and u["original_calls"]["n_calls"] == 8
    assert u["original_calls"]["cost_usd_known_total"] == pytest.approx(0.08)
    assert u["repair_calls"]["cost_usd_known_total"] == pytest.approx(0.016)
    for t in m["tasks"].values():
        assert t["classification"]["n_invalid"] == t["n"]  # primary metrics ignore repair
        assert t["with_repair_secondary"]["classification"]["n_invalid"] == 0
    cfg0 = cfg_for(tmp_path, syn_dir, repair="false")
    m0 = execute(cfg0, ds, build_plan(cfg0, ds, True, False), ScriptedBackend(_repair_script), tmp_path / "r2", dry_run=False)
    assert m0["usage"]["repair_calls"]["n_calls"] == 0


def test_model_substitution_stops_the_run(tmp_path, syn_dir):
    cfg = cfg_for(tmp_path, syn_dir)
    ds = load_dataset(syn_dir)
    be = ScriptedBackend(gold_echo)
    inner = be.complete

    def complete(prompt, mc, task=None):
        r = inner(prompt, mc, task)
        r.model_mismatch, r.model_returned = True, "other/model"
        return r

    be.complete = complete
    m = execute(cfg, ds, build_plan(cfg, ds, True, False), be, tmp_path / "run", dry_run=False)
    assert "returned model" in m["stop_reason"] and m["n_completed"] == 1


def test_cost_budget_stops_run_and_unknown_cost_is_not_zero(tmp_path, syn_dir):
    cfg = cfg_for(tmp_path, syn_dir)
    cfg.max_cost_usd = 0.015
    ds = load_dataset(syn_dir)
    be = ScriptedBackend(lambda p, n: (gold_echo(p, n), {"cost": 0.01}))
    m = execute(cfg, ds, build_plan(cfg, ds, True, False), be, tmp_path / "run", dry_run=False)
    assert m["n_completed"] == 2 and "max_cost_usd" in m["stop_reason"]
    cfg2 = cfg_for(tmp_path, syn_dir)
    be2 = ScriptedBackend(lambda p, n: (gold_echo(p, n), {"cost": None}))
    m2 = execute(cfg2, ds, build_plan(cfg2, ds, True, False), be2, tmp_path / "run2", dry_run=False)
    assert m2["usage"]["original_calls"]["n_cost_unknown"] == 8 and m2["usage"]["original_calls"]["n_cost_known"] == 0


def test_config_requires_explicit_model_and_rejects_router(tmp_path, syn_dir, monkeypatch):
    monkeypatch.delenv("OPENROUTER_MODEL", raising=False)
    p = tmp_path / "c.toml"
    base = CFG.format(ds=syn_dir, mode="development", out=tmp_path, maxreq=5, repair="false")
    p.write_text(base.replace('model = "test/model"', ""))
    assert load_config(p).model is None
    p.write_text(base.replace("test/model", "openrouter/auto"))
    with pytest.raises(OpenRouterError):
        load_config(p)


def test_missing_dataset_directory_gives_import_instructions(tmp_path):
    cfg = cfg_for(tmp_path, tmp_path / "nowhere", "formal")
    with pytest.raises(SystemExit, match="import-packet"):
        build_plan(cfg, load_dataset(tmp_path / "nowhere"), False, True)
