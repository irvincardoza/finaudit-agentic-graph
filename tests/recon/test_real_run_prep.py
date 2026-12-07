import json

import pytest

from finaudit.recon.datasets.store import load_dataset
from finaudit.recon.experiments.config import load_config
from finaudit.recon.experiments.runner import BANNER_REAL_DEV, build_plan, execute
from finaudit.recon.models import preflight as pf
from finaudit.recon.models.openrouter import ModelConfig
from finaudit.recon.util import read_jsonl

from .conftest import ScriptedBackend, gold_echo
from .test_runner import CFG

IDS = '["ex_syn_A_t2", "ex_syn_A_t3", "ex_syn_B_t3"]'


def cfg_ids(tmp_path, ds, ids=IDS):
    p = tmp_path / "c.toml"
    txt = CFG.format(ds=ds, mode="development", out=tmp_path / "runs", maxreq=10, repair="false")
    p.write_text(txt.replace('mode = "development"', f'mode = "development"\nexample_ids = {ids}\ndataset_version = "synthetic_test"'))
    return load_config(p)


def test_explicit_example_ids_select_exactly_those(tmp_path, syn_dir):
    plan = build_plan(cfg_ids(tmp_path, syn_dir), load_dataset(syn_dir), True, False)
    assert sorted(e.example_id for e in plan.examples) == ["ex_syn_A_t2", "ex_syn_A_t3", "ex_syn_B_t3"]


def test_requested_ids_that_are_excluded_or_unknown_fail_loudly(tmp_path, syn_dir):
    with pytest.raises(SystemExit, match="not eligible"):
        build_plan(cfg_ids(tmp_path, syn_dir, '["ex_syn_A_t3", "ex_syn_C_t3_leak", "nope"]'), load_dataset(syn_dir), True, False)


def test_smoke_limit_then_resume_and_separate_records(tmp_path, syn_dir):
    cfg, ds = cfg_ids(tmp_path, syn_dir), load_dataset(syn_dir)
    plan = build_plan(cfg, ds, True, False)
    run = tmp_path / "run"
    b = ScriptedBackend(gold_echo)
    m1 = execute(cfg, ds, plan, b, run, dry_run=False, max_new_requests=1)
    assert len(b.calls) == 1 and m1["n_completed"] == 1 and "--limit" in m1["stop_reason"]
    m2 = execute(cfg, ds, plan, b, run, dry_run=False)               # continue the approved batch; the smoke request is not re-sent
    assert len(b.calls) == 3 and m2["n_completed"] == 3 and m2["stop_reason"] is None
    prompts = [o for _, o in read_jsonl(run / "prompts.jsonl")]
    gold = [o for _, o in read_jsonl(run / "gold_records.jsonl")]
    assert len(prompts) == 3 and len(gold) == 3 and all(len(p["prompt_sha256"]) == 64 for p in prompts)
    assert all(g["review_status"] == "unreviewed" and g["label_source"] == "UNREVIEWED_proposed" for g in gold)
    man = json.loads((run / "manifest.json").read_text(encoding="utf-8"))
    assert len(man["code_sha256"]) == 64 and man["dataset_version"] == "synthetic_test" and man["requested_model"] == "test/model"
    assert BANNER_REAL_DEV in man["banner"] and set(man["review_status_of_examples"].values()) == {"unreviewed"}
    rep = (run / "report.md").read_text(encoding="utf-8")
    assert "REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES" in rep and "Per-example results" in rep and "UNREVIEWED proposed label; provisional" in rep
    raw = [o for _, o in read_jsonl(run / "raw_responses.jsonl")]
    assert len(raw) == 3 and all(r["response"]["raw"] is not None for r in raw)   # raw responses retained


def test_dry_run_never_carries_the_real_model_banner(tmp_path, syn_dir):
    from finaudit.recon.models.dryrun import DryRunBackend
    cfg, ds = cfg_ids(tmp_path, syn_dir), load_dataset(syn_dir)
    plan = build_plan(cfg, ds, True, True)
    assert BANNER_REAL_DEV not in plan.banners


# ---- preflight (network mocked) -------------------------------------------------------------------
EP = {"data": {"id": "vendor/m", "name": "V: M", "endpoints": [{"name": "V | vendor/m-2025", "provider_name": "V", "tag": "v", "context_length": 100000, "max_completion_tokens": 4096,
        "quantization": "unknown", "pricing": {"prompt": "0.0000004", "completion": "0.0000016"}, "supported_parameters": ["temperature", "max_tokens", "seed", "response_format"]}]}}


def fake_get(key_ok=True, ep=EP, accessible=("vendor/m",)):
    def _get(path, key, timeout=30.0):
        if path.endswith("/endpoints"):
            return 200, ep
        if path == "/key":
            return (200, {"data": {"limit": 1.0, "limit_remaining": 0.9, "usage": 0.1}}) if key_ok else (401, None)
        if path == "/models/user":
            return 200, {"data": [{"id": i} for i in accessible]}
        return 404, None
    return _get


def cfg(**kw):
    base = dict(model="vendor/m", seed=1, provider={"only": ["v"], "allow_fallbacks": False, "require_parameters": True}, accepted_returned_models=["vendor/m-2025"])
    base.update(kw)
    return ModelConfig(**base)


def status(res, name):
    return next(c["status"] for c in res["checks"] if name in c["check"])


def test_preflight_all_pass_with_key(monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "sk-or-test-aaaaaaaaaaaaaaaaaaaa")
    monkeypatch.setattr(pf, "_get", fake_get())
    res = pf.preflight(cfg(), ["x" * 3000])
    assert res["ok"] is True and "sk-or-test" not in json.dumps(res)


def test_preflight_without_key_is_not_verified_never_pass(monkeypatch):
    monkeypatch.delenv("OPENROUTER_API_KEY", raising=False)
    monkeypatch.setattr(pf, "_get", fake_get())
    res = pf.preflight(cfg(), ["x" * 3000])
    assert res["ok"] is False and status(res, "API key present") == "FAIL"
    assert status(res, "accessible to THIS key") == "NOT_VERIFIED" and status(res, "limit visible") == "NOT_VERIFIED"


def test_preflight_catches_unsupported_param_wrong_provider_and_identity(monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "sk-or-test-aaaaaaaaaaaaaaaaaaaa")
    monkeypatch.setattr(pf, "_get", fake_get())
    assert status(pf.preflight(cfg(response_format="json_object", seed=1), ["x"]), "required parameters") == "PASS"
    ep2 = json.loads(json.dumps(EP)); ep2["data"]["endpoints"][0]["supported_parameters"] = ["temperature", "max_tokens"]
    monkeypatch.setattr(pf, "_get", fake_get(ep=ep2))
    assert status(pf.preflight(cfg(), ["x"]), "required parameters") == "FAIL"           # seed requested but unsupported
    monkeypatch.setattr(pf, "_get", fake_get())
    assert status(pf.preflight(cfg(provider={"only": ["other"], "allow_fallbacks": False}), ["x"]), "one explicit provider endpoint") == "FAIL"
    assert status(pf.preflight(cfg(accepted_returned_models=[]), ["x"]), "returned-model identity") == "FAIL"
    assert status(pf.preflight(cfg(max_tokens=9999), ["x"]), "max_tokens within endpoint limit") == "FAIL"
    monkeypatch.setattr(pf, "_get", fake_get(accessible=("other/model",)))
    assert status(pf.preflight(cfg(), ["x"]), "accessible to THIS key") == "FAIL"
