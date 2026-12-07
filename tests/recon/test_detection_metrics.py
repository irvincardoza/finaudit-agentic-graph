from finaudit.recon.evaluation.metrics import bootstrap_ci, classification_report, detection_metrics, mcc_multiclass


def test_constant_answer_cannot_game_mcc_or_balanced_accuracy():
    gold = [True] * 8 + [False] * 2
    pred = [True] * 10
    d = detection_metrics(gold, pred, [True, False], positive_label=True)
    assert d["balanced_accuracy"] == 0.5
    assert d["mcc"] is None or abs(d["mcc"]) < 1e-12
    assert d["predicted_positive_rate"] == 1.0 and d["tpr"] == 1.0 and d["tnr"] == 0.0


def test_perfect_and_inverted_binary_mcc():
    gold = [True, True, False, False]
    assert abs(mcc_multiclass(gold, gold) - 1.0) < 1e-12
    assert abs(mcc_multiclass(gold, [not g for g in gold]) + 1.0) < 1e-12


def test_invalid_is_always_wrong_and_never_credited():
    gold = [True, False]
    d = detection_metrics(gold, [None, None], [True, False], positive_label=True)
    assert d["balanced_accuracy"] == 0.0 and d["tpr"] == 0.0 and d["tnr"] == 0.0


def test_multiclass_balanced_accuracy_and_report_block():
    labs = ["A", "B", "C"]
    gold = ["A", "A", "B", "C"]
    pred = ["A", "B", "B", None]
    r = classification_report(gold, pred, labs)
    assert abs(r["detection"]["balanced_accuracy"] - (0.5 + 1.0 + 0.0) / 3) < 1e-12
    assert r["detection"]["mcc"] is not None


def test_bootstrap_ci_brackets_point_estimate():
    xs = [1, 0, 1, 1, 0, 1, 1, 1, 0, 1]
    lo, hi = bootstrap_ci(len(xs), lambda idx: sum(xs[i] for i in idx) / len(idx), n_boot=500)
    assert lo <= 0.7 <= hi


def test_rules_condition_uses_procedure_rule_text_and_paper_schema():
    from finaudit.recon.method import prompts as P
    from finaudit.recon.method.pipeline import MethodConfig
    from finaudit.recon.models.prompts import render_prompt
    assert P.T1_RULE.strip() in P.T1_DECIDE.replace("{{", "{").replace("}}", "}")
    assert P.T2_RULE.strip() in P.T2_DECIDE
    inputs = {"passage": "Revenue grew 40% on strong demand."}
    pr = P.rules_prompt("task2", render_prompt("task2", inputs))
    assert pr.startswith(render_prompt("task2", inputs).split("Return your answer")[0])
    assert pr.endswith(render_prompt("task2", inputs).split("Return your answer")[1]) and P.T2_RULE in pr
    assert MethodConfig(name="rules").max_calls_per_example("task2") == 1


def test_omit_seed_drops_seed_from_payload():
    from finaudit.recon.models.openrouter import ModelConfig, build_payload
    assert "seed" in build_payload("x", ModelConfig(model="openai/gpt-4.1", seed=13))
    p = build_payload("x", ModelConfig(model="anthropic/claude-haiku-5.5", seed=13, omit_seed=True, omit_temperature=True))
    assert "seed" not in p and "temperature" not in p
    assert "omit_seed" not in ModelConfig(model="openai/gpt-4.1").public_dict()
