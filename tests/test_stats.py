import math

from finaudit import stats as S


def test_wilson_matches_hand_value():
    lo, hi = S.wilson(3, 4)   # the interval the reviewer quotes for 3 of 4
    assert abs(lo - 0.301) < 0.001 and abs(hi - 0.954) < 0.001
    lo, hi = S.wilson(6, 9)
    assert abs(lo - 0.354) < 0.001 and abs(hi - 0.879) < 0.001


def test_mcnemar_exact_and_holm():
    seven = S.mcnemar_exact([True] * 7 + [False] * 6, [False] * 7 + [False] * 6)
    eight = S.mcnemar_exact([True] * 8 + [False] * 5, [False] * 13)
    assert (seven["a_only"], seven["b_only"]) == (7, 0) and abs(seven["p"] - 2 / 128) < 1e-12
    assert abs(eight["p"] - 2 / 256) < 1e-12
    # six comparisons, all with the 7-0 / 8-0 p-values: the adjusted values show why 13 examples cannot reach p < .05 at 7-0
    assert abs(S.holm([seven["p"]] * 6)[0] - 0.09375) < 1e-12
    assert abs(S.holm([eight["p"]] * 6)[0] - 0.046875) < 1e-12
    assert S.mcnemar_exact([True, False], [True, False])["p"] == 1.0


def test_holm_orders_and_is_monotone():
    adj = S.holm([0.04, 0.01, 0.03])
    assert abs(adj[1] - 0.03) < 1e-12 and adj[2] >= adj[1] and adj[0] >= adj[2] and max(adj) <= 1.0


def test_binary_metrics_and_mcc():
    gold = [True, True, False, False, False]
    pred = [True, False, False, False, None]    # None = invalid answer: wrong for its class
    m = S.binary_metrics(gold, pred)
    assert (m["tp"], m["fn"], m["tn"], m["fp"]) == (1, 1, 2, 1)
    assert abs(m["tpr"] - 0.5) < 1e-12 and abs(m["tnr"] - 2 / 3) < 1e-12 and abs(m["balanced_accuracy"] - 7 / 12) < 1e-12
    assert abs(m["mcc"] - (1 * 2 - 1 * 1) / math.sqrt(2 * 2 * 3 * 3)) < 1e-12
    assert S.binary_metrics([True, True], [True, True])["mcc"] is None   # undefined when a class is empty


def test_calibration():
    assert abs(S.brier([1.0, 0.0], [True, False])) < 1e-12 and abs(S.brier([0.8, 0.8], [True, False]) - 0.34) < 1e-12
    assert abs(S.ece([0.9] * 10, [True] * 5 + [False] * 5) - 0.4) < 1e-12


def test_issuer_clustering_and_ci():
    recs = [{"example_id": f"e{i}", "case_id": f"case_{c}_aaer1", "gold": g, "pred": g}
            for i, (c, g) in enumerate([("a", True), ("a", False), ("b", True), ("b", False), ("c", True), ("c", False)])]
    assert S.issuer_of({"case_id": "case_khc_aaer4248_x"}) == "khc"
    assert S.cluster_bootstrap(recs, S.balanced_accuracy_of, 200) == (1.0, 1.0)
    bad = [{**r, "pred": not r["gold"]} for r in recs]
    d = S.paired_difference_ci(recs, bad, 200)
    assert d["n"] == 6 and d["diff"] == 1.0
