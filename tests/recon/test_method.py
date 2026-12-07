"""Proposed method: pipeline steps, voting, verification/revision, Task 3 rules, runner gates (all offline)."""
import json

import pytest

from finaudit.recon.datasets.store import load_dataset
from finaudit.recon.experiments.config import load_config
from finaudit.recon.experiments.method_runner import build_method_plan, execute_method
from finaudit.recon.method.pipeline import MethodConfig, run_method, suggest_category
from finaudit.recon.method.verify import check_explanation
from finaudit.recon.models.dryrun import DryRunBackend
from finaudit.recon.util import read_jsonl

from .conftest import make_response

T1 = {"reported_financials": {"net_revenues_usd_thousands": {"FY2015": 428117, "FY2016": 476750}},
      "restated_financials": {"net_revenues_usd_thousands": {"FY2015": 372561, "FY2016": 426294}},
      "management_attribution": "Net revenues increased $48.6 million to $476.8 million driven by new customers."}


class StepBackend:
    """Scripted per step name; records (step, prompt, temperature, seed)."""

    def __init__(self, by_step):
        self.by_step, self.calls = by_step, []

    def __call__(self, step, prompt, overrides):
        self.calls.append((step, prompt, overrides))
        out = self.by_step[step] if not callable(self.by_step.get(step)) else self.by_step[step](len(self.calls))
        if out is None:
            out = self.by_step[step.rsplit("_v", 1)[0]]
            out = out(len(self.calls)) if callable(out) else out
        return make_response(out)


def test_procedure_task1_uses_computed_facts_and_returns_paper_schema():
    be = StepBackend({"task1_analyze": json.dumps({"stated_drivers": ["new customers"]}),
                      "task1_decide": json.dumps({"attribution_correct": False, "explanation": "Restated growth 53,733 vs 48,633 reported."})})
    res = run_method(MethodConfig(name="procedure"), "task1", T1, be)
    assert [c[0] for c in be.calls] == ["task1_analyze", "task1_decide"]
    assert "restated change 53,733" in be.calls[0][1]  # deterministic facts are in the prompt
    assert json.loads(res.final_text) == {"attribution_correct": False, "explanation": "Restated growth 53,733 vs 48,633 reported."}
    assert res.verification["defects"] == []


def test_unsupported_amount_triggers_exactly_one_revision_and_is_accepted_only_if_better():
    bad = json.dumps({"attribution_correct": False, "explanation": "Revenue was overstated by $99.9 million in FY2016."})
    good = json.dumps({"attribution_correct": False, "explanation": "FY2016 revenue fell by $50.5 million on restatement."})
    be = StepBackend({"task1_analyze": "not json at all", "task1_decide": bad, "task1_revise": good})
    res = run_method(MethodConfig(name="procedure"), "task1", T1, be)
    assert [c[0] for c in be.calls] == ["task1_analyze", "task1_decide", "task1_revise"]
    assert res.revision["accepted"] and not res.revision["label_flipped"]
    assert json.loads(res.final_text)["explanation"].startswith("FY2016 revenue fell")
    assert any("not parseable" in n for n in res.notes)  # degraded analysis is recorded, not hidden
    be2 = StepBackend({"task1_analyze": "{}", "task1_decide": bad, "task1_revise": bad})
    res2 = run_method(MethodConfig(name="procedure"), "task1", T1, be2)
    assert not res2.revision["accepted"] and json.loads(res2.final_text)["explanation"].startswith("Revenue was overstated")
    be3 = StepBackend({"task1_analyze": "{}", "task1_decide": bad})
    run_method(MethodConfig(name="procedure", revise=False), "task1", T1, be3)
    assert len(be3.calls) == 2


def test_voting_majority_with_distinct_sampling_and_tie_break_by_rule_hint():
    labels = iter(["REVENUE_TIMING", "NARRATIVE_DISTORTION", "NARRATIVE_DISTORTION"])
    mech = {"accounting_area": "disclosure_or_statement_only", "falsified_item_is_recognised_gaap_amount": False}
    be = StepBackend({"task3_analyze": json.dumps(mech),
                      "task3_decide": lambda n: json.dumps({"fraud_category": next(labels), "explanation": "mechanism"})})
    be.by_step.update({f"task3_decide_v{i}": None for i in (1, 2, 3)})
    res = run_method(MethodConfig(name="procedure", votes=3), "task3", {"misconduct_description": "told investors false savings"}, be)
    assert json.loads(res.final_text)["fraud_category"] == "NARRATIVE_DISTORTION"
    assert res.votes["counts"] == {'"REVENUE_TIMING"': 1, '"NARRATIVE_DISTORTION"': 2}
    temps = [c[2] for c in be.calls if c[0].startswith("task3_decide")]
    assert len({t["seed_offset"] for t in temps}) == 3 and all(t["temperature"] == 0.7 for t in temps)
    assert "suggests NARRATIVE_DISTORTION" in be.calls[1][1]
    # tie: the deterministic rule suggestion wins
    labels2 = iter(["REVENUE_TIMING", "NARRATIVE_DISTORTION"])
    be2 = StepBackend({"task3_analyze": json.dumps(mech), "task3_decide": lambda n: json.dumps({"fraud_category": next(labels2), "explanation": "m"})})
    be2.by_step.update({"task3_decide_v1": None, "task3_decide_v2": None})
    res2 = run_method(MethodConfig(name="procedure", votes=2, revise=False), "task3", {"misconduct_description": "x"}, be2)
    assert res2.votes["tie"] and json.loads(res2.final_text)["fraud_category"] == "NARRATIVE_DISTORTION"


@pytest.mark.parametrize("mech,expected", [
    ({"accounting_area": "revenue", "falsified_item_is_recognised_gaap_amount": True, "revenue_recognised_improperly": True}, "REVENUE_TIMING"),
    ({"accounting_area": "revenue", "falsified_item_is_recognised_gaap_amount": False}, "NARRATIVE_DISTORTION"),  # circulation-type metric
    ({"accounting_area": "reserve_allowance_or_estimate", "falsified_item_is_recognised_gaap_amount": True, "driven_by_earnings_target": True}, "EARNINGS_SMOOTHING"),
    ({"accounting_area": "reserve_allowance_or_estimate", "falsified_item_is_recognised_gaap_amount": True}, "ACCOUNTING_ESTIMATE"),
    ({"accounting_area": "expense_or_cost", "falsified_item_is_recognised_gaap_amount": True, "expense_or_loss_understated_or_deferred": True}, "EXPENSE_DEFERRAL"),
    ({"accounting_area": "asset_capitalisation_or_impairment", "falsified_item_is_recognised_gaap_amount": True, "expense_or_loss_understated_or_deferred": True}, "EXPENSE_DEFERRAL"),
    ({"accounting_area": "disclosure_or_statement_only"}, "NARRATIVE_DISTORTION"),
    (None, None),
])
def test_task3_rule_suggestions_follow_the_guideline(mech, expected):
    assert suggest_category(mech) == expected


def test_facts_condition_only_changes_task1_and_baseline_is_one_call():
    be = StepBackend({"task1_facts": json.dumps({"attribution_correct": False, "explanation": "e"}),
                      "task2_facts": json.dumps({"is_misleading": True, "explanation": "e"}),
                      "task2_baseline": json.dumps({"is_misleading": True, "explanation": "e"})})
    r1 = run_method(MethodConfig(name="facts"), "task1", T1, be)
    assert "Computed facts" in r1.first_prompt and r1.first_prompt.index("Computed facts") < r1.first_prompt.index("Task:")
    r2 = run_method(MethodConfig(name="facts"), "task2", {"passage": "p"}, be)
    r0 = run_method(MethodConfig(name="baseline"), "task2", {"passage": "p"}, be)
    assert r2.first_prompt == r0.first_prompt and len(be.calls) == 3


def test_check_explanation_flags_amounts_periods_and_label_contradictions():
    v = check_explanation("task1", T1, False, "In FY2019 revenue was cut by $12.3 million.")
    assert v["unsupported_amounts"] == ["$12.3 million"] and v["unsupported_years"] == ["2019"]
    assert check_explanation("task1", T1, False, "Restated FY2016 revenue is $426.3 million, $50.5 million lower.")["defects"] == []
    assert check_explanation("task2", {"passage": "Sales rose 5%."}, False, "The passage is misleading.")["defects"]
    assert check_explanation("task3", {"misconduct_description": "x"}, "ACCOUNTING_ESTIMATE", "This is EARNINGS_SMOOTHING.")["defects"]


def test_method_config_validation():
    with pytest.raises(ValueError):
        MethodConfig(name="debate")
    with pytest.raises(ValueError):
        MethodConfig(name="procedure", votes=0)
    assert MethodConfig(name="procedure", votes=3).max_calls_per_example("task1") == 5


CFG = """
[experiment]
name = "m"
dataset_dir = '{ds}'
mode = "development"
output_dir = '{out}'
[method]
name = "{method}"
votes = {votes}
[model]
model = "test/model"
max_tokens = 200
[limits]
max_requests = {maxreq}
max_cost_usd = 1.0
[pricing]
prompt_per_mtok = 1.0
completion_per_mtok = 2.0
"""


def mcfg(tmp_path, ds, method="procedure", votes=1, maxreq=200):
    p = tmp_path / f"{method}{votes}.toml"
    p.write_text(CFG.format(ds=ds, out=tmp_path / "runs", method=method, votes=votes, maxreq=maxreq), encoding="utf-8")
    return load_config(p)


def test_method_plan_is_worst_case_and_has_its_own_plan_id(tmp_path, syn_dir):
    ds = load_dataset(syn_dir)
    base = build_method_plan(mcfg(tmp_path, syn_dir, "baseline"), ds, True, True)
    proc = build_method_plan(mcfg(tmp_path, syn_dir, "procedure", votes=3), ds, True, True)
    n = len(proc.examples)
    assert base.estimate["n_requests_planned"] == n
    assert proc.estimate["n_requests_planned"] == n * (1 + 3 + 1)
    assert proc.plan_id != base.plan_id and any("PROPOSED METHOD" in b for b in proc.banners)


def test_method_dry_run_end_to_end_resumes_and_never_shows_gold(tmp_path, syn_dir):
    ds = load_dataset(syn_dir)
    cfg = mcfg(tmp_path, syn_dir)
    plan = build_method_plan(cfg, ds, True, True)
    run = tmp_path / "run"
    m = execute_method(cfg, ds, plan, DryRunBackend(), run, dry_run=True, max_new_examples=2)
    assert m["n_completed"] == 2 and "--limit" in m["stop_reason"]
    m = execute_method(cfg, ds, plan, DryRunBackend(), run, dry_run=True)
    assert m["n_completed"] == len(plan.examples)
    rows = [o for _, o in read_jsonl(run / "predictions.jsonl")]
    assert all(r["method"]["n_calls"] >= 2 and r["response"]["n_calls"] == r["method"]["n_calls"] for r in rows)
    prompts = [o["prompt"] for _, o in read_jsonl(run / "method_prompts.jsonl")]
    for ex in plan.examples:
        if ex.proposed_explanation:
            assert not any(ex.proposed_explanation in p for p in prompts)
    man = json.loads((run / "manifest.json").read_text(encoding="utf-8"))
    assert man["method"]["name"] == "procedure" and "DRY RUN: STUB OUTPUTS, NOT MODEL RESULTS" in man["banner"]
    assert "Method diagnostics" in (run / "report.md").read_text(encoding="utf-8")


def test_method_run_stops_before_an_example_that_could_exceed_max_requests(tmp_path, syn_dir):
    ds = load_dataset(syn_dir)
    cfg = mcfg(tmp_path, syn_dir, votes=1, maxreq=4)  # worst case 3 calls/example: the 1st fits (uses 2), 2+3 > 4 stops the 2nd
    plan = build_method_plan(cfg, ds, True, True)
    m = execute_method(cfg, ds, plan, DryRunBackend(), tmp_path / "r", dry_run=True)
    assert m["n_completed"] == 1 and "max_requests" in m["stop_reason"]


def test_model_substitution_stops_a_method_run(tmp_path, syn_dir):
    ds = load_dataset(syn_dir)
    cfg = mcfg(tmp_path, syn_dir)
    plan = build_method_plan(cfg, ds, True, True)

    class Sub2:  # emulates OpenRouterClient flagging a substituted model
        def complete(self, prompt, mc, task=None, step=None):
            x = make_response("{}", mc, returned="other/model")
            x.model_mismatch = True
            return x
    m = execute_method(cfg, ds, plan, Sub2(), tmp_path / "r2", dry_run=False)
    assert "strict_model_match" in m["stop_reason"] and m["n_completed"] == 0


def test_transport_failures_are_not_scored_and_are_retried_on_resume(tmp_path, syn_dir):
    from finaudit.recon.experiments.runner import build_plan, execute
    from finaudit.recon.util import read_jsonl as rj
    ds = load_dataset(syn_dir)
    cfg = mcfg(tmp_path, syn_dir, "baseline")
    plan = build_plan(cfg, ds, True, True)
    state = {"fail": True}

    class Flaky:
        def complete(self, prompt, mc, task=None):
            if state["fail"]:
                return make_response(None, mc, error="gave_up:http_429")
            return DryRunBackend().complete(prompt, mc)
    run = tmp_path / "flaky"
    m = execute(cfg, ds, plan, Flaky(), run, dry_run=True)
    assert m["n_completed"] == 0 and "consecutive API failures" in m["stop_reason"]
    assert len(list(rj(run / "api_failures.jsonl"))) == 3
    state["fail"] = False
    m = execute(cfg, ds, plan, Flaky(), run, dry_run=True)
    assert m["n_completed"] == len(plan.examples)


def test_lenient_reparse_is_secondary_and_uses_stored_raw_text(tmp_path, syn_dir):
    from finaudit.recon.evaluation.compare import load_run
    from finaudit.recon.experiments.runner import build_plan, execute
    ds = load_dataset(syn_dir)
    cfg = mcfg(tmp_path, syn_dir, "baseline")
    plan = build_plan(cfg, ds, True, True)

    class Fenced:
        def complete(self, prompt, mc, task=None):
            r = DryRunBackend().complete(prompt, mc)
            r.text = "```json\n" + r.text + "\n```"
            return r
    run = tmp_path / "fenced"
    m = execute(cfg, ds, plan, Fenced(), run, dry_run=True)
    assert all(t["classification"]["n_invalid"] == t["n"] for t in m["tasks"].values())  # strict: all invalid, kept
    man, rows, _ = load_run(run, reparse="lenient")
    assert all(r["valid"] for r in rows) and any("RE-SCORED" in b for b in man["banner"])
