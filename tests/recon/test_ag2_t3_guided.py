"""ag2_t3_guided: the ag2_t3 graph block under the frozen t3_guided_v1 prompt (offline, no model call)."""
import pytest

from finaudit.recon.graph2 import pipeline as GP
from finaudit.recon.graph2.render import wrap_prompt
from finaudit.recon.method.pipeline import AG2_REUSE_METHODS, AG2_T3_METHODS, MethodConfig
from finaudit.recon.methods.t3_guided import BLOCK
from finaudit.recon.method.prompts import T3_RULES

INPUTS = {"misconduct_description": "The company did not record a $5 million impairment until the next year."}


def test_registered_as_reuse_condition():
    assert "ag2_t3_guided" in AG2_T3_METHODS and "ag2_t3_guided" in AG2_REUSE_METHODS
    assert GP.BLOCK_KIND["ag2_t3_guided"] == GP.BLOCK_KIND["ag2_t3"] == "t3_graph"
    assert "ag2_t3_guided" not in GP.EXTRACTORS and "ag2_t3_guided" not in GP.REPAIRS
    with pytest.raises(ValueError):
        MethodConfig(name="ag2_t3_guided")  # needs the frozen ag2_t3 index
    mc = MethodConfig(name="ag2_t3_guided", reuse_extraction_run="runs/x")
    assert mc.max_calls_per_example("task3") == 1 and "t3g_hash" in mc.public_dict()


def test_prompt_is_guided_plus_same_block():
    guided = wrap_prompt("task3", INPUTS, "FINDING F1: ...", guided=True)
    plain = wrap_prompt("task3", INPUTS, "FINDING F1: ...")
    assert BLOCK in guided and T3_RULES not in guided
    assert T3_RULES in plain and BLOCK not in plain
    for p in (guided, plain):  # same note, block, question and output contract
        assert "FINDING F1: ..." in p and '"confidence": 0.0' in p and "Now answer the task above (fraud_category)" in p
    with pytest.raises(ValueError):
        wrap_prompt("task4", INPUTS, "x", guided=True)  # no guided prompt for Task 4


def test_run_with_frozen_index_makes_one_call():
    calls = []

    class R:
        def __init__(self, text):
            self.text = text

    def call(step, prompt, _):
        calls.append(step)
        return R('{"fraud_category": "EXPENSE_DEFERRAL", "explanation": "impairment postponed [p0.0]", "confidence": 0.8}')

    idx = "F|F1|p0.0|ASSET_CAPITALISATION_IMPAIRMENT|loss_or_impairment_postponed|expense_understated|y|p0.0|-\nEND"
    out = GP.run_ag2("ag2_t3_guided", "task3", INPUTS, call, example_id="ex1", frozen_index_text=idx)
    assert calls == ["task3_ag2_t3_guided_decide"]
    assert out["result"].graph["index_source"] == "reused" and BLOCK in out["result"].decision_prompt
