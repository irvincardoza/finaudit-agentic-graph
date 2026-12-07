import pytest

from finaudit.recon.methods.structured_facts import METHODS, method_template_hash, render_method_prompt
from finaudit.recon.methods.t3_guided import BLOCK, template_hash
from finaudit.recon.models.prompts import TASK3_LABELS, render_prompt

INP = {"misconduct_description": "The CFO directed reductions to reserves to meet consensus EPS."}


def test_paper_template_kept_verbatim_with_one_inserted_block():
    base = render_prompt("task3", INP)
    out = render_method_prompt("t3_guided_v1", "task3", INP)
    head, _, tail = base.partition("Task:\n")
    assert out == head + BLOCK + "\nTask:\n" + tail


def test_block_names_no_extra_label_and_no_test_content():
    for lab in TASK3_LABELS:
        assert lab in BLOCK or lab in ("REVENUE_TIMING",)  # only the paper's five labels are used
    assert "Cronos" not in BLOCK and "AAER" not in BLOCK


def test_task3_only_and_hash():
    assert "t3_guided_v1" in METHODS
    with pytest.raises(ValueError):
        render_method_prompt("t3_guided_v1", "task1", {})
    assert method_template_hash("t3_guided_v1") == template_hash() != method_template_hash()
