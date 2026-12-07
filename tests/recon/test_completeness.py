import pytest

from finaudit.recon.methods.completeness import COMPLETENESS_METHODS, render, template_hash
from finaudit.recon.methods.structured_facts import METHODS, method_template_hash, render_method_prompt
from finaudit.recon.models.prompts import render_prompt

PASSAGE = "Revenue increased 12% due to strong demand."


def test_contract_and_passage_identical_to_baseline():
    base = render_prompt("task2", {"passage": PASSAGE})
    assert base.split("Task:\n")[0] == render("completeness_t2", "task2", {"passage": PASSAGE}).split("Task:\n")[0]
    for m in COMPLETENESS_METHODS:
        out = render_method_prompt(m, "task2", {"passage": PASSAGE})
        assert out.endswith(base[base.index("\nReturn your answer"):])  # same output contract, byte for byte
        assert PASSAGE in out


def test_control_has_no_completeness_question_and_similar_length():
    t = render("completeness_t2", "task2", {"passage": PASSAGE})
    c = render("completeness_control_t2", "task2", {"passage": PASSAGE})
    assert "omitting" in t and "omit" not in c and "need to know" not in c
    assert 0.7 < len(c) / len(t) < 1.3


def test_other_tasks_refused_and_registered():
    for task in ("task1", "task3"):
        with pytest.raises(ValueError):
            render("completeness_t2", task, {})
    assert set(COMPLETENESS_METHODS) <= set(METHODS)


def test_hashes_are_separate_and_legacy_hash_unchanged():
    assert method_template_hash("completeness_t2") == template_hash() != method_template_hash()
    assert method_template_hash("structured_facts") == method_template_hash()
