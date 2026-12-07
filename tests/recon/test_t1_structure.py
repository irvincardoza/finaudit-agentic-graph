import pytest

from finaudit.recon.methods.structured_facts import METHODS, method_template_hash, render_method_prompt
from finaudit.recon.methods.t1_structure import SHORTCUT_RULES, T1S_METHODS, template_hash
from finaudit.recon.models.prompts import render_prompt

CHANGED = {"reported_financials": {"net_revenues": {"FY2015": 428117, "FY2016": 476750}},
           "restated_financials": {"net_revenues": {"FY2015": 372561, "FY2016": 426294}},
           "management_attribution": "Net revenues increased due to new subscriptions."}
SAME = {"reported_financials": {"net_revenues": {"FY2015": 100, "FY2016": 120}},
        "restated_financials": {"net_revenues": {"FY2015": 100, "FY2016": 120}},
        "management_attribution": "Revenue grew because of pricing."}


@pytest.mark.parametrize("m", T1S_METHODS)
def test_same_instructions_and_contract_as_paper_template(m):
    base = render_prompt("task1", CHANGED)
    out = render_method_prompt(m, "task1", CHANGED, "ex1")
    head, _, tail = base.partition("Task:\n")
    assert out.startswith(head) and out.endswith("Task:\n" + tail)  # only an inserted block differs
    assert len(out) > len(base)


def test_noflag_removes_only_the_shortcut_statement():
    full = render_method_prompt("t1s_numeric", "task1", SAME, "x")
    nof = render_method_prompt("t1s_numeric_noflag", "task1", SAME, "x")
    assert len(nof) < len(full)
    assert "100" in nof and "120" in nof  # the tables still show the (equal) numbers


def test_shuffle_is_deterministic_and_changes_linkage():
    a = render_method_prompt("t1s_graph_shuf", "task1", CHANGED, "ex1")
    assert a == render_method_prompt("t1s_graph_shuf", "task1", CHANGED, "ex1")
    assert a != render_method_prompt("t1s_graph", "task1", CHANGED, "ex1")


def test_registered_task1_only_and_separate_hash():
    assert set(T1S_METHODS) <= set(METHODS) and SHORTCUT_RULES
    with pytest.raises(ValueError):
        render_method_prompt("t1s_graph", "task2", {"passage": "p"})
    assert method_template_hash("t1s_graph") == template_hash() != method_template_hash()
