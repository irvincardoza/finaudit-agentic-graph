"""Schema-constrained output mode is a separately named condition; no healing/plugins/fallbacks; compliance reported separately from accuracy."""
import json

import pytest

from finaudit.recon.models import preflight as pf
from finaudit.recon.models.openrouter import ModelConfig, build_payload, json_schema_for
from finaudit.recon.models.parse import parse_output
from finaudit.recon.models.prompts import TASK3_LABELS

from .test_real_run_prep import EP, cfg, fake_get, status


@pytest.mark.parametrize("task,key,typ", [("task1", "attribution_correct", "boolean"), ("task2", "is_misleading", "boolean"), ("task3", "fraud_category", "string")])
def test_json_schema_matches_the_paper_output_contract_exactly(task, key, typ):
    js = json_schema_for(task)
    sch = js["schema"]
    assert js["strict"] is True and sch["additionalProperties"] is False and sch["required"] == [key, "explanation"]
    assert set(sch["properties"]) == {key, "explanation"} and sch["properties"][key]["type"] == typ
    if task == "task3":
        assert tuple(sch["properties"][key]["enum"]) == TASK3_LABELS and len(TASK3_LABELS) == 5   # five labels, no sixth, no "unknown"


def test_schema_payload_has_no_plugins_healing_router_or_fallbacks_and_prompt_is_unchanged():
    base = build_payload("PROMPT", ModelConfig(model="vendor/m", max_tokens=300, seed=1, provider={"only": ["x"], "allow_fallbacks": False, "require_parameters": True}), "task3")
    sch = build_payload("PROMPT", ModelConfig(model="vendor/m", max_tokens=300, seed=1, response_format="json_schema",
                                              provider={"only": ["x"], "allow_fallbacks": False, "require_parameters": True}), "task3")
    assert sch["messages"] == base["messages"]                       # the prompt text is NOT altered by the schema condition
    assert sch["response_format"]["type"] == "json_schema"
    assert not ({"plugins", "models", "route", "tools", "reasoning"} & sch.keys())
    assert "response-healing" not in json.dumps(sch) and sch["provider"]["allow_fallbacks"] is False and sch["provider"]["require_parameters"] is True
    assert {k: v for k, v in sch.items() if k != "response_format"} == base   # the ONLY difference is response_format


def test_preflight_requires_structured_outputs_support_for_schema_mode(monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "sk-or-test-aaaaaaaaaaaaaaaaaaaa")
    monkeypatch.setattr(pf, "_get", fake_get())  # EP supports response_format but NOT structured_outputs
    assert status(pf.preflight(cfg(response_format="json_object"), ["x"]), "required parameters") == "PASS"
    assert status(pf.preflight(cfg(response_format="json_schema"), ["x"]), "required parameters") == "FAIL"
    ep2 = json.loads(json.dumps(EP)); ep2["data"]["endpoints"][0]["supported_parameters"] += ["structured_outputs"]
    monkeypatch.setattr(pf, "_get", fake_get(ep=ep2))
    assert status(pf.preflight(cfg(response_format="json_schema"), ["x"]), "required parameters") == "PASS"


def test_compliance_is_a_parse_property_not_an_accuracy_property():
    wrong_but_valid = '{"fraud_category": "REVENUE_TIMING", "explanation": "x"}'
    p = parse_output("task3", wrong_but_valid, "strict")
    assert p.ok                                    # compliant; whether it equals gold is decided elsewhere
    assert not parse_output("task3", '{"fraud_category": "UNKNOWN", "explanation": "x"}', "strict").ok  # schema violation is still invalid (no sixth label)
