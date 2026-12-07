import json

import httpx
import pytest

from finaudit.recon.models.estimate import check_start_allowed, estimate_run
from finaudit.recon.models.openrouter import (FatalAPIError, ModelConfig, OpenRouterClient, OpenRouterError, build_payload,
                                        pricing_from_catalog_entry, validate_model_id)

KEY = "sk-or-test-SECRET-1234567890"
MODEL = "vendor/exact-model"


def ok_body(model=MODEL, cost=0.0002, content='{"is_misleading": true, "explanation": "x"}', provider="ProviderX"):
    return {"id": "gen-1", "model": model, "provider": provider, "choices": [{"finish_reason": "stop", "message": {"content": content}}],
            "usage": {"prompt_tokens": 12, "completion_tokens": 7, "total_tokens": 19, "cost": cost}}


def client(tmp_path, handler, **kw):
    sleeps = []
    return OpenRouterClient(api_key=KEY, cache_dir=tmp_path / "cache", transport=httpx.MockTransport(handler), sleep=sleeps.append, **kw), sleeps


def test_model_id_rules():
    assert validate_model_id("vendor/model") == "vendor/model"
    for bad in (None, "", "gpt", "openrouter/auto", "openrouter/free", "vendor/model:online", "vendor/model:nitro"):
        with pytest.raises(OpenRouterError):
            validate_model_id(bad)
    assert validate_model_id("vendor/model:free", allow_variant_suffix=True)


def test_payload_has_no_fallback_router_or_plugin_fields_and_strict_caps():
    p = build_payload("hi", ModelConfig(model=MODEL, temperature=0.0, max_tokens=300, seed=7))
    assert p["model"] == MODEL and p["max_tokens"] == 300 and p["temperature"] == 0.0 and p["stream"] is False
    assert not ({"models", "route", "plugins"} & p.keys())
    assert p["provider"] == {"allow_fallbacks": False} and p["messages"] == [{"role": "user", "content": "hi"}]
    assert "response_format" not in p  # paper-faithful default: JSON requested in the prompt only
    with pytest.raises(OpenRouterError):
        ModelConfig(model=MODEL, max_tokens=0)
    with pytest.raises(OpenRouterError):
        ModelConfig(model=MODEL, provider={"bogus": 1})
    js = build_payload("hi", ModelConfig(model=MODEL, response_format="json_schema"), task="task3")
    assert js["response_format"]["json_schema"]["schema"]["properties"]["fraud_category"]["enum"][0] == "REVENUE_TIMING"


def test_successful_call_records_all_metadata_and_never_leaks_key(tmp_path):
    seen = {}

    def h(req):
        seen["auth"], seen["body"] = req.headers["authorization"], json.loads(req.content)
        return httpx.Response(200, json=ok_body())

    c, _ = client(tmp_path, h)
    r = c.complete("prompt text", ModelConfig(model=MODEL))
    assert seen["auth"] == f"Bearer {KEY}" and KEY not in json.dumps(seen["body"])
    assert r.model_requested == MODEL and r.model_returned == MODEL and r.provider == "ProviderX"
    assert r.usage["total_tokens"] == 19 and r.cost_usd == 0.0002 and r.latency_s >= 0 and r.raw["id"] == "gen-1"
    assert not r.model_mismatch and len(r.request_hash) == 64
    assert KEY not in repr(c) and "***" in repr(c)
    assert KEY not in "".join(p.read_text(encoding="utf-8") for p in (tmp_path / "cache").iterdir())


def test_key_inside_prompt_is_refused(tmp_path):
    c, _ = client(tmp_path, lambda r: httpx.Response(200, json=ok_body()))
    with pytest.raises(OpenRouterError):
        c.complete(f"please use {KEY}", ModelConfig(model=MODEL))


def test_missing_cost_is_unknown_not_zero(tmp_path):
    body = ok_body()
    del body["usage"]["cost"]
    c, _ = client(tmp_path, lambda r: httpx.Response(200, json=body))
    assert c.complete("p", ModelConfig(model=MODEL)).cost_usd is None


def test_model_substitution_is_flagged_and_never_cached(tmp_path):
    n = []
    c, _ = client(tmp_path, lambda r: (n.append(1), httpx.Response(200, json=ok_body(model="other/model")))[1])
    r = c.complete("p", ModelConfig(model=MODEL))
    assert r.model_mismatch and r.model_returned == "other/model"
    c.complete("p", ModelConfig(model=MODEL))
    assert len(n) == 2  # substitution was not cached
    r2 = c.complete("q", ModelConfig(model=MODEL, accepted_returned_models=["other/model"]))
    assert not r2.model_mismatch  # explicitly allow-listed snapshot id


def test_cache_hit_makes_no_second_request_and_is_marked(tmp_path):
    n = []
    c, _ = client(tmp_path, lambda r: (n.append(1), httpx.Response(200, json=ok_body()))[1])
    c.complete("p", ModelConfig(model=MODEL))
    r = c.complete("p", ModelConfig(model=MODEL))
    assert len(n) == 1 and r.from_cache
    c.complete("p", ModelConfig(model=MODEL, temperature=0.5))  # different config => different cache key
    assert len(n) == 2


def test_retries_are_bounded_logged_and_honour_retry_after(tmp_path):
    codes = iter([429, 500, 200])

    def h(req):
        code = next(codes)
        return httpx.Response(code, headers={"retry-after": "5"} if code == 429 else {}, json=ok_body())

    c, sleeps = client(tmp_path, h)
    r = c.complete("p", ModelConfig(model=MODEL))
    assert r.attempts == 3 and sleeps == [5.0, 4.0]  # Retry-After first, then exponential 2*2^1
    assert [x["reason"] for x in r.retry_log] == ["http_429", "http_500"]
    c2, _ = client(tmp_path / "b", lambda r: httpx.Response(503))
    r2 = c2.complete("p", ModelConfig(model=MODEL, max_retries=1))
    assert r2.error.startswith("gave_up") and r2.attempts == 2 and r2.text is None


@pytest.mark.parametrize("code", [401, 402, 403])
def test_auth_credit_budget_errors_abort_without_retry(tmp_path, code):
    n = []
    c, _ = client(tmp_path, lambda r: (n.append(1), httpx.Response(code, text=f"nope {KEY}"))[1])
    with pytest.raises(FatalAPIError) as e:
        c.complete("p", ModelConfig(model=MODEL))
    assert len(n) == 1 and KEY not in str(e.value)


def test_error_object_in_200_body_is_recorded(tmp_path):
    c, _ = client(tmp_path, lambda r: httpx.Response(200, json={"error": {"code": 400, "message": "bad"}}))
    r = c.complete("p", ModelConfig(model=MODEL))
    assert r.error.startswith("body_error") and r.text is None


def test_pricing_conversion_and_estimate_never_zero_when_unknown():
    pr = pricing_from_catalog_entry({"id": MODEL, "pricing": {"prompt": "0.0000005", "completion": "0.000002"}})
    assert pr["prompt_per_mtok"] == pytest.approx(0.5) and pr["completion_per_mtok"] == pytest.approx(2.0)
    assert pricing_from_catalog_entry({"id": "x", "pricing": {"prompt": "-1", "completion": "-1"}}) is None
    cfg = ModelConfig(model=MODEL, max_tokens=400)
    est = estimate_run(["a" * 400] * 10, cfg, pr, max_requests=10, max_cost_usd=0.5)
    assert est["cost_usd_worst_case_no_retries"] > est["cost_usd_expected"] > 0 and est["completion_tokens_hard_cap"] == 4000
    unk = estimate_run(["a" * 400] * 10, cfg, None, max_requests=10, max_cost_usd=0.5)
    assert unk["cost_usd_expected"] is None and "UNKNOWN" in unk["cost_status"]
    assert any("pricing unknown" in w for w in check_start_allowed(unk))
    assert check_start_allowed(unk, allow_unknown_cost=True) == []
    assert any("max_requests" in w for w in check_start_allowed(estimate_run(["a"] * 10, cfg, pr, 5, 0.5)))
    assert any("worst-case cost" in w for w in check_start_allowed(estimate_run(["a" * 4000] * 10, cfg, pr, 10, 0.0001)))
    assert "enforced_by_this_client" in est["controls"] and "NOT_enforceable_client_side" in est["controls"]
