import pytest

from finaudit.recon.evaluation.standard_report import binary_table, mcc_binary, wilson
from finaudit.recon.evaluation.threshold import balanced_accuracy, fit_threshold, leave_group_out
from finaudit.recon.methods.probability import SCORE_KEY, render, score_key_for, template_hash
from finaudit.recon.methods.structured_facts import METHODS, method_template_hash, render_method_prompt
from finaudit.recon.models.parse import parse_output
from finaudit.recon.models.prompts import render_prompt


def J(label="true", prob="0.7", extra=""):
    return '{"is_misleading": %s, "probability_misleading": %s, "explanation": "x"%s}' % (label, prob, extra)


def test_parse_score_accepted_and_validated():
    p = parse_output("task2", J(), "strict", SCORE_KEY)
    assert p.ok and p.label is True and p.score == 0.7
    for bad in ('1.5', '-0.1', '"0.7"', 'true', 'null'):
        q = parse_output("task2", J(prob=bad), "strict", SCORE_KEY)
        assert not q.ok and q.invalid_reason.startswith("bad_score")
    assert not parse_output("task2", '{"is_misleading": true, "explanation": "x"}', "strict", SCORE_KEY).ok  # score key required
    assert parse_output("task2", J(extra=', "other": 1'), "strict", SCORE_KEY).invalid_reason.startswith("extra_keys")
    assert not parse_output("task2", J(), "strict").ok  # without a declared score key an extra key is still refused (paper contract)


def test_probability_prompt_keeps_paper_instruction_and_is_task2_only():
    base = render_prompt("task2", {"passage": "P"})
    out = render_method_prompt("probability_t2", "task2", {"passage": "P"})
    assert base.split("Task:\n")[0] == out.split("Task:\n")[0]
    assert "Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment." in out
    with pytest.raises(ValueError):
        render("probability_t2", "task1", {})
    assert "probability_t2" in METHODS and score_key_for("probability_t2") == SCORE_KEY and score_key_for("baseline") is None
    assert method_template_hash("probability_t2") == template_hash() != method_template_hash()


def test_fit_threshold_separable_and_degenerate():
    y = [False, False, False, True, True]
    s = [0.1, 0.2, 0.3, 0.6, 0.9]
    t = fit_threshold(y, s)
    assert 0.3 < t <= 0.6 and balanced_accuracy(y, [x >= t for x in s]) == 1.0
    assert fit_threshold([True, True], [0.2, 0.9]) is None  # one class only
    assert fit_threshold([False, True], [0.5, 0.5]) is not None  # ties do not crash


def test_leave_group_out_never_trains_on_held_out_group():
    # group A holds the only extreme scores; its threshold must come from B and C alone
    y = [True, False, True, False, True, False]
    s = [0.99, 0.98, 0.8, 0.2, 0.7, 0.3]
    g = ["A", "A", "B", "B", "C", "C"]
    r = leave_group_out(y, s, g)
    assert r["n"] == 6 and r["n_groups"] == 3 and r["folds_fallback_to_0.5"] == []
    ta = r["thresholds_by_held_out_group"]["A"]
    assert 0.3 < ta <= 0.7  # fitted on B and C only (A's 0.98 negative cannot raise it)


def test_leave_group_out_reports_fallback_not_silent():
    r = leave_group_out([True, True, False], [0.9, 0.8, 0.1], ["A", "B", "C"])
    assert r["folds_fallback_to_0.5"] == ["C"]  # C is the only negative; without it the training part has one class (reported, not hidden)
    r2 = leave_group_out([True, False], [0.9, 0.1], ["A", "B"])  # training part has a single item -> one class missing
    assert set(r2["folds_fallback_to_0.5"]) == {"A", "B"}


def test_wilson_matches_known_value():
    lo, hi = wilson(18, 22)
    assert abs(lo - 0.615) < 0.01 and abs(hi - 0.927) < 0.01
    assert wilson(0, 0) is None


def rows(spec):
    return [{"gold_label": g, "valid": v, "pred_label": p} for g, v, p in spec]


def test_binary_table_counts_invalid_as_wrong_and_reports_constant_baselines():
    t = binary_table(rows([(True, True, True), (True, True, False), (False, True, False), (False, False, None)]), True)
    assert t["n"] == 4 and t["n_valid"] == 3
    assert t["always_positive_accuracy"] == 0.5 and t["always_negative_accuracy"] == 0.5
    assert t["tpr"] == 0.5 and t["tnr"] == 0.5 and t["accuracy"] == 0.5  # the invalid negative is wrong, not a free pass
    assert t["balanced_accuracy"] == 0.5


def test_binary_table_constant_answer_is_zero_signal():
    all_pos = rows([(True, True, True)] * 3 + [(False, True, True)] * 3)
    t = binary_table(all_pos, True)
    assert t["tpr"] == 1.0 and t["tnr"] == 0.0 and t["balanced_accuracy"] == 0.5 and t["mcc"] is None


def test_task1_positive_class_is_attribution_incorrect():
    r = rows([(False, True, False), (True, True, True)])  # Task 1: positive class = attribution_correct False
    t = binary_table(r, False)
    assert t["n_pos"] == 1 and t["tpr"] == 1.0 and t["tnr"] == 1.0


def test_mcc_perfect_and_inverse():
    assert mcc_binary(5, 5, 0, 0) == 1.0 and mcc_binary(0, 0, 5, 5) == -1.0


def test_cluster_bootstrap_resamples_whole_groups():
    from finaudit.recon.evaluation.standard_report import cluster_bootstrap_ci
    seen = []
    def stat(idx):
        seen.append(sorted(idx))
        return len(idx) / 10
    assert cluster_bootstrap_ci(["A"], stat) is None  # one group: no interval claimed
    cluster_bootstrap_ci(["A", "A", "B", "B"], stat, n_boot=50)
    # every resample contains items in whole groups (counts of 0 and 1 never appear alone for group members)
    for idx in seen[1:]:
        assert {0, 1} <= set(idx) or not ({0, 1} & set(idx))
        assert {2, 3} <= set(idx) or not ({2, 3} & set(idx))
