from finaudit.recon.evaluation.table2_check import FIGURE2_IMPLIED_COUNTS, TABLE1_CLASS_COUNTS, analyze


def test_published_accuracies_are_integer_consistent_with_table1_n():
    assert all(r["acc_integer_consistent"] for r in analyze())


def test_gated_equals_conditional_times_accuracy_in_published_table():
    assert all(r["gated_equals_cond_x_acc"] for r in analyze())


def test_every_f1_matches_exactly_one_convention_by_model_family():
    for r in analyze():
        assert r["f1_consistent_with"] != ["neither"]
        if r["printed_f1"] < 1.0:
            fam = "A_macro_union_of_labels" if r["model"].startswith(("GPT", "Deepseek")) else "B_binary_or_gold_only"
            assert r["f1_consistent_with"] == [fam], r


def test_table1_and_figure2_counts_have_same_total_but_differ():
    assert sum(TABLE1_CLASS_COUNTS.values()) == sum(FIGURE2_IMPLIED_COUNTS.values()) == 295
    assert TABLE1_CLASS_COUNTS != FIGURE2_IMPLIED_COUNTS
