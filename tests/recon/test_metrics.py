import pytest

from finaudit.recon.evaluation.baselines import constant_label_baselines, majority_class_baseline
from finaudit.recon.evaluation.metrics import INVALID_COL, classification_report
from finaudit.recon.evaluation.rouge import explanation_metrics, score_pair

TF = (True, False)


def test_hand_checked_binary_scores():
    # gold T,T,F,F ; pred T,F,F,F
    # T: tp1 fp0 fn1 -> P1 R.5 F1 2/3 ; F: tp2 fp1 fn0 -> P2/3 R1 F1 .8 ; macro = (2/3+.8)/2
    r = classification_report([True, True, False, False], [True, False, False, False], TF)
    assert r["accuracy"] == 0.75
    assert r["per_class"]["true"]["precision"] == 1.0 and r["per_class"]["true"]["recall"] == 0.5
    assert r["per_class"]["true"]["f1"] == pytest.approx(2 / 3)
    assert r["per_class"]["false"]["f1"] == pytest.approx(0.8)
    assert r["macro_f1"] == pytest.approx((2 / 3 + 0.8) / 2)
    assert r["confusion_matrix"]["true"] == {"true": 1, "false": 1, INVALID_COL: 0}


def test_binary_vs_macro_on_single_class_gold():
    # Task-1-like: 34 gold all 'attribution_correct=False'; model gets 33 right, 1 wrong
    gold = [False] * 34
    pred = [False] * 33 + [True]
    r = classification_report(gold, pred, TF, positive_label=False)
    a = 33 / 34
    pos = 2 * 1.0 * a / (1.0 + a)
    assert r["single_class_gold"] is True
    assert r["binary_diagnostic"]["positive_class_f1"] == pytest.approx(pos)          # ~0.985
    assert r["macro_f1_by_universe"]["declared"] == pytest.approx(pos / 2)            # ~0.493 (unsupported class scores 0)
    assert r["macro_f1_by_universe"]["gold_present"] == pytest.approx(pos)            # only the gold class
    assert r["macro_f1_by_universe"]["gold_or_pred_present"] == pytest.approx(pos / 2)
    assert r["per_class"]["true"]["support"] == 0 and r["per_class"]["true"]["recall_defined"] is False


def test_perfect_single_class_differs_by_universe():
    r = classification_report([False] * 5, [False] * 5, TF)
    assert r["macro_f1_by_universe"]["declared"] == 0.5
    assert r["macro_f1_by_universe"]["gold_present"] == 1.0
    assert r["macro_f1_by_universe"]["gold_or_pred_present"] == 1.0


def test_zero_correct_predictions():
    r = classification_report([True, True, False], [False, False, True], TF)
    assert r["accuracy"] == 0.0 and r["macro_f1"] == 0.0
    assert r["per_class"]["true"]["precision_defined"] is True and r["per_class"]["true"]["f1"] == 0.0


def test_zero_predictions_of_a_class_flags_undefined_precision():
    r = classification_report([True, False], [False, False], TF)
    assert r["per_class"]["true"]["precision"] == 0.0 and r["per_class"]["true"]["precision_defined"] is False


def test_invalid_counted_as_wrong_by_default():
    r = classification_report([True, True, False, False], [True, None, False, None], TF)
    assert r["n_invalid"] == 2 and r["invalid_rate"] == 0.5
    assert r["accuracy"] == 0.5                        # denominator keeps all 4
    assert r["per_class"]["true"]["fp"] == 0           # invalid is never a false positive
    assert r["per_class"]["true"]["fn"] == 1
    assert r["confusion_matrix"]["true"][INVALID_COL] == 1


def test_invalid_exclusion_is_flagged_never_silent():
    r = classification_report([True, True, False, False], [True, None, False, None], TF, invalid_policy="exclude")
    assert r["accuracy"] == 1.0 and r["n_evaluated"] == 2
    assert r["n_invalid"] == 2 and r["invalid_excluded"] is True and r["n_total"] == 4


def test_rejects_labels_outside_declared_set():
    with pytest.raises(ValueError):
        classification_report(["NOT_A_CATEGORY"], ["NOT_A_CATEGORY"], ("A", "B"))
    with pytest.raises(ValueError):
        classification_report(["A"], ["C"], ("A", "B"))


def test_constant_and_majority_baselines():
    gold = [False] * 3 + [True]
    b = constant_label_baselines("task2", gold)
    assert b["constant_true"]["accuracy"] == 0.25 and b["constant_false"]["accuracy"] == 0.75
    g3 = ["REVENUE_TIMING", "REVENUE_TIMING", "ACCOUNTING_ESTIMATE"]
    m = majority_class_baseline("task3", g3)
    assert m["majority_label"] == "REVENUE_TIMING" and m["oracle_on_eval_set"] is True
    assert m["accuracy"] == pytest.approx(2 / 3)
    m2 = majority_class_baseline("task3", g3, train_gold=["ACCOUNTING_ESTIMATE"] * 2)
    assert m2["majority_label"] == "ACCOUNTING_ESTIMATE" and m2["oracle_on_eval_set"] is False
    with pytest.raises(ValueError):
        constant_label_baselines("task3", g3)


def test_rouge1_hand_checked():
    s = score_pair("the cat sat", "the cat sat down")["rouge1"]
    assert s["precision"] == 1.0 and s["recall"] == 0.75 and s["fmeasure"] == pytest.approx(6 / 7)
    sl = score_pair("cat the sat", "the cat sat")["rougeL"]          # LCS = 2 of 3
    assert sl["fmeasure"] == pytest.approx(2 / 3)


def test_conditional_vs_gated_relationship():
    gold = [True, True, True, True]
    pred = [True, False, None, True]
    ge = ["alpha beta gamma"] * 4
    pe = ["alpha beta gamma", "alpha beta gamma", "alpha", "alpha beta"]
    m = explanation_metrics(gold, pred, ge, pe)
    c, g = m["scores"]["rouge1"]["fmeasure"]["conditional"], m["scores"]["rouge1"]["fmeasure"]["gated"]
    assert m["n_conditional"] == 2 and m["n_scorable"] == 4
    assert c == pytest.approx((1.0 + 0.8) / 2)       # explanation 4: P=1 R=2/3 -> F=0.8
    assert g == pytest.approx(c * 2 / 4)              # gated = conditional * n_cond / n_scorable
    assert g == pytest.approx((1.0 + 0.8) / 4)


def test_rouge_zero_correct_is_undefined_conditional_zero_gated():
    m = explanation_metrics([True, True], [False, None], ["a b", "c d"], ["a b", "c d"])
    assert m["scores"]["rouge1"]["fmeasure"]["conditional"] is None
    assert m["scores"]["rouge1"]["fmeasure"]["gated"] == 0.0


def test_rouge_examples_without_gold_explanation_counted_not_silently_dropped():
    m = explanation_metrics([True, False], [True, False], ["a b", None], ["a b", "zzz"])
    assert m["n_no_gold_explanation"] == 1 and m["n_scorable"] == 1
    assert m["scores"]["rouge1"]["fmeasure"]["gated"] == 1.0


def test_rouge_stemmer_setting_is_recorded():
    m = explanation_metrics([True], [True], ["running tests"], ["run test"], use_stemmer=True)
    assert m["library"]["use_stemmer"] is True and m["library"]["library"] == "rouge-score"
    assert m["scores"]["rouge1"]["fmeasure"]["conditional"] == 1.0
    m0 = explanation_metrics([True], [True], ["running tests"], ["run test"], use_stemmer=False)
    assert m0["scores"]["rouge1"]["fmeasure"]["conditional"] == 0.0
