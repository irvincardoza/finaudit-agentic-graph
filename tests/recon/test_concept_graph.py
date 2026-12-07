from finaudit.recon.method.concept_graph import annotate, graph_hash, hint_block
from finaudit.recon.method.pipeline import MethodConfig, concepts_task_prompt
from finaudit.recon.models.prompts import render_prompt

ROLLINS = ("The CFO directed reductions to accrual and reserve balances at quarter end so that the company "
           "would meet the analysts' consensus EPS estimate.")


def test_override_edge_reserve_plus_target_is_smoothing():
    a = annotate(ROLLINS)
    assert {o["rule"] for o in a.overrides} == {"T3-R2"}
    assert a.suggestion == "EARNINGS_SMOOTHING"


def test_quotes_are_copied_from_the_narrative():
    text = "The company recognized revenue on bill-and-hold sales before delivery. It also issued press releases."
    a = annotate(text)
    assert all(m["quote"].strip("…") in text for m in a.mechanisms)
    assert a.suggestion == "REVENUE_TIMING"   # narrative is not a catch-all when an accounting entry is found (T3-R4)


def test_task3_prompt_keeps_paper_template_and_adds_block_before_task():
    inputs = {"misconduct_description": ROLLINS}
    base = render_prompt("task3", inputs)
    p, ann = concepts_task_prompt("task3", inputs, show_suggestion=False)
    assert p.startswith(base.split("\nTask:\n")[0]) and p.endswith(base.split("\nTask:\n")[1])
    assert "Automatically detected accounting concepts" in p and "Concept-graph reading" not in p
    p2, _ = concepts_task_prompt("task3", inputs, show_suggestion=True)
    assert "Concept-graph reading: EARNINGS_SMOOTHING" in p2


def test_other_tasks_unchanged_and_one_call():
    inputs = {"passage": "Revenue grew."}
    assert concepts_task_prompt("task2", inputs)[0] == render_prompt("task2", inputs)
    assert MethodConfig(name="concepts").max_calls_per_example("task3") == 1


def test_no_concepts_no_block_and_hash_is_stable():
    p, a = concepts_task_prompt("task3", {"misconduct_description": "Nothing relevant here."})
    assert p == render_prompt("task3", {"misconduct_description": "Nothing relevant here."}) and a.suggestion is None
    assert hint_block(a) == "" and graph_hash() == graph_hash()
