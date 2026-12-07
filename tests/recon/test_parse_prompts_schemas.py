import json

import pytest
from pydantic import ValidationError

from finaudit.recon.models.parse import parse_output
from finaudit.recon.models.prompts import (TASK3_LABELS, TEMPLATES, TEMPLATE_FIXES, compact_json, render_prompt)
from finaudit.recon.schemas import (Case, FraudCategory, TaskExample, is_placeholder_text, normalize_cik)


# ---- parsing / invalid handling -------------------------------------------------------------
def j(**kw):
    return json.dumps(kw)


def test_valid_outputs_per_task():
    assert parse_output("task1", j(attribution_correct=False, explanation="x")).label is False
    assert parse_output("task2", j(is_misleading=True, explanation="x")).ok
    assert parse_output("task3", j(fraud_category="REVENUE_TIMING", explanation="x")).label == "REVENUE_TIMING"


@pytest.mark.parametrize("text,reason", [
    (None, "empty_response"), ("   ", "empty_response"), ("not json at all", "not_json"), ("[1,2]", "not_object"),
    (j(is_misleading=True), "missing_key:explanation"),
    (j(explanation="x"), "missing_key:is_misleading"),
    (j(is_misleading=True, explanation="x", confidence=1), "extra_keys:confidence"),
    (j(is_misleading="true", explanation="x"), "wrong_type:label_not_bool"),
    (j(is_misleading=True, explanation=""), "empty_explanation"),
    (j(is_misleading=True, explanation=5), "wrong_type:explanation_not_string"),
])
def test_invalid_task2_outputs(text, reason):
    p = parse_output("task2", text)
    assert not p.ok and p.invalid_reason == reason


def test_task3_rejects_sixth_or_inexact_label():
    for bad in ("UNKNOWN", "revenue_timing", "REVENUE TIMING", "INSUFFICIENT_EVIDENCE"):
        p = parse_output("task3", j(fraud_category=bad, explanation="x"))
        assert not p.ok and p.invalid_reason == "bad_label"
    assert parse_output("task3", j(fraud_category=3, explanation="x")).invalid_reason == "wrong_type:label_not_string"


def test_strict_vs_lenient_fences():
    fenced = "```json\n" + j(is_misleading=True, explanation="x") + "\n```"
    assert parse_output("task2", fenced, "strict").invalid_reason == "not_json"
    assert parse_output("task2", fenced, "lenient").ok
    assert parse_output("task2", "Sure! " + j(is_misleading=False, explanation="x") + " Hope that helps", "lenient").ok


# ---- prompts ---------------------------------------------------------------------------------
def test_templates_have_no_unfixed_placeholders():
    for t in TEMPLATES.values():
        assert "compact_json(" not in t and "input_text\n" not in t.replace("{input_text}", "")
    assert "\npassage\n" not in TEMPLATES["task2"].replace("{passage}", "")
    assert len(TEMPLATE_FIXES) >= 5


def test_task3_has_exactly_five_categories_with_definitions():
    p = TEMPLATES["task3"]
    assert len(TASK3_LABELS) == 5 == len(FraudCategory)
    for i, lab in enumerate(TASK3_LABELS, 1):
        assert f'({i}) "{lab}": "Assigned when the misconduct primarily involves' in p
    assert "(6)" not in p and "UNKNOWN" not in p and "INSUFFICIENT" not in p


def test_rendering_each_task():
    t1 = render_prompt("task1", {"reported_financials": {"ni": 1.2}, "restated_financials": {"ni": -3.7}, "management_attribution": "MGMT TEXT"})
    assert '{"ni":1.2}' in t1 and '{"ni":-3.7}' in t1 and "MGMT TEXT" in t1
    assert '{ "attribution_correct": true or false,' in t1       # {{ }} -> literal braces
    assert "{{" not in t1 and "{reported" not in t1
    t2 = render_prompt("task2", {"passage": "PASSAGE BODY"})
    assert "Input passage:\nPASSAGE BODY\nTask:" in t2 and '{ "is_misleading": true or false' in t2
    t3 = render_prompt("task3", {"misconduct_description": "DESC"})
    assert "Case narrative:\nDESC\nClassify" in t3 and t3.rstrip().endswith("}")


def test_user_text_containing_braces_is_not_interpreted():
    t = render_prompt("task2", {"passage": "profit was {0} and {name}"})
    assert "profit was {0} and {name}" in t


def test_compact_json_is_compact_and_order_preserving():
    assert compact_json({"b": 1, "a": [1, 2]}) == '{"b":1,"a":[1,2]}'


# ---- schemas ---------------------------------------------------------------------------------
def test_cik_normalization():
    assert normalize_cik(320193) == "0000320193" and normalize_cik("CIK0000320193") == "0000320193"
    assert normalize_cik(None) is None
    for bad in ("abc", "12345678901", "", "-5"):
        with pytest.raises(ValueError):
            normalize_cik(bad)
    assert Case(case_id="c", issuer_name="x", cik="7").cik == "0000000007"


def test_task_inputs_forbid_hidden_fields():
    base = dict(example_id="e", case_id="c", task="task2")
    TaskExample(**base, inputs={"passage": "p"})
    with pytest.raises(ValidationError):
        TaskExample(**base, inputs={"passage": "p", "restatement_evidence": "hidden"})
    with pytest.raises(ValidationError):
        TaskExample(example_id="e", case_id="c", task="task3", inputs={"misconduct_description": "d"}, proposed_label="SIXTH")
    with pytest.raises(ValidationError):
        TaskExample(**base, inputs={"passage": "p"}, proposed_label="REVENUE_TIMING")


def test_new_annotations_default_to_unreviewed():
    e = TaskExample(example_id="e", case_id="c", task="task2", inputs={"passage": "p"}, proposed_label=True)
    assert e.review_status.value == "unreviewed" and e.gold_label is None


def test_placeholder_detection():
    for s in ("", "  ", "N/A", "TBD", "[placeholder]", "None", "lorem ipsum dolor"):
        assert is_placeholder_text(s)
    assert not is_placeholder_text("Revenue grew 4% on higher volume.")
