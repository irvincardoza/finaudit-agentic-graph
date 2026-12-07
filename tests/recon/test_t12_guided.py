"""t1_guided_v1 / t2_guided_v1 and ag2_guided (Tasks 1-2): frozen guided prompts (offline, no model call)."""
import pytest

from finaudit.recon.graph2 import pipeline as GP
from finaudit.recon.graph2.render import wrap_prompt
from finaudit.recon.method.pipeline import AG2_DOC_METHODS, AG2_REUSE_METHODS, AUGMENTED_METHODS, MethodConfig
from finaudit.recon.method.prompts import T1_RULE
from finaudit.recon.methods import structured_facts as SF
from finaudit.recon.methods.t12_guided import BLOCKS, T12G_METHODS, render, template_hash
from finaudit.recon.models.prompts import render_prompt

T1 = {"reported_financials": {"revenue_usd_m": {"FY2098": 100, "FY2099": 130}},
      "restated_financials": {"revenue_usd_m": {"FY2098": 100, "FY2099": 110}},
      "management_attribution": "Revenue grew because of new licence agreements."}
T2 = {"passage": "Record revenue for the 40th consecutive quarter, driven by strong demand."}


@pytest.mark.parametrize("method,task,inputs", [("t1_guided_v1", "task1", T1), ("t2_guided_v1", "task2", T2)])
def test_paper_template_kept_word_for_word_plus_one_block(method, task, inputs):
    paper, guided = render_prompt(task, inputs), render(method, task, inputs)
    assert guided.replace(BLOCKS[task] + "\n", "", 1) == paper   # removing the block gives the paper prompt back
    assert guided.index(BLOCKS[task]) < guided.index("Task:\n")
    assert method in SF.METHODS and SF.render_method_prompt(method, task, inputs) == guided
    assert SF.method_template_hash(method) == template_hash()


def test_wrong_task_refused_and_no_hidden_evidence():
    with pytest.raises(ValueError):
        render("t1_guided_v1", "task2", T2)
    with pytest.raises(ValueError):
        render("t2_guided_v1", "task3", {"misconduct_description": "x"})
    for b in BLOCKS.values():  # no label words from hidden evidence, no item text
        for w in ("AAER", "enforcement", "restated filing", "10-K/A", "licence agreements"):
            assert w not in b
    assert set(T12G_METHODS) == {"t1_guided_v1", "t2_guided_v1"}


def test_ag2_guided_registered_as_doc_track_reuse_condition():
    assert "ag2_guided" in AG2_DOC_METHODS and "ag2_guided" in AG2_REUSE_METHODS and "ag2_guided" in AUGMENTED_METHODS
    assert GP.BLOCK_KIND["ag2_guided"] == GP.BLOCK_KIND["ag2"] == "graph"
    assert "ag2_guided" not in GP.EXTRACTORS and "ag2_guided" not in GP.REPAIRS
    with pytest.raises(ValueError):
        MethodConfig(name="ag2_guided")  # needs the frozen ag2 index
    mc = MethodConfig(name="ag2_guided", reuse_extraction_run="runs/x")
    assert mc.evidence_augmented and mc.max_calls_per_example("task1") == 1 and "t12g_hash" in mc.public_dict()


@pytest.mark.parametrize("task,inputs", [("task1", T1), ("task2", T2)])
def test_ag2_guided_prompt_is_guided_plus_same_block(task, inputs):
    guided = wrap_prompt(task, inputs, "GRAPH BLOCK", guided=True)
    plain = wrap_prompt(task, inputs, "GRAPH BLOCK")
    assert BLOCKS[task] in guided and BLOCKS[task] not in plain
    if task == "task1":
        assert T1_RULE in plain and T1_RULE not in guided
    tail = lambda p: p[p.index("GRAPH BLOCK"):]  # noqa: E731  same note position, block, question and output contract
    assert tail(guided) == tail(plain) and '"confidence": 0.0' in guided


def test_reuse_condition_decides_over_an_empty_index_like_the_extractor():
    """An extractor run whose index call was refused stores index_text None; the reuse run gets "" (same parse)."""
    from finaudit.recon.graph2 import extract as X
    assert X.parse_doc_lines(None, {"t1"}, set(), {"t1": "x"}, set()) == X.parse_doc_lines("", {"t1"}, set(), {"t1": "x"}, set())
