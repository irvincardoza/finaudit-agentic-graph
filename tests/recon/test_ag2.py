"""AuditGraph v2 (graph2/) offline tests. Synthetic strings only; no research text, no network."""
from __future__ import annotations

import json
import re
from collections import Counter
from types import SimpleNamespace as NS

import pytest

from finaudit.recon.graph2 import extract as X
from finaudit.recon.graph2 import render as R
from finaudit.recon.graph2 import verify as VF
from finaudit.recon.graph2.facts import row_edges, task1_facts
from finaudit.recon.graph2.pipeline import build_graph, run_ag2
from finaudit.recon.graph2.spine import make_unit, section_spans_v2, segment, t3_units
from finaudit.recon.graph2.vocab import accounts_of, canon_periods
from finaudit.recon.method.pipeline import MethodConfig
from finaudit.recon.schemas import SourceKind

T1_INPUTS = {
    "management_attribution": "Revenue in 2099 increased to $157.3 million. Widget revenue increased to $97.0 million due to higher volume.",
    "reported_financials": {"revenue_usd_millions": {"FY2098": 121.9, "FY2099": 157.3}, "widget_revenue_usd_millions": {"FY2098": 68.5, "FY2099": 97.0}},
    "restated_financials": {"revenue_usd_millions": {"FY2098": 121.9, "FY2099": 147.2}, "widget_revenue_usd_millions": {"FY2098": 68.5, "FY2099": 86.8}},
}


def _spine(units):
    return {"status": "ok", "units": units, "checks": [{"id": "ICFR", "name": "Controls conclusion", "value": "effective", "flag": False}],
            "input_periods": ["6M-2099"]}


def _ctx_units():
    return [make_unit("m1", "MDNA", 100, "Depreciation rates were adjusted to reflect changes in estimated residual values."),
            make_unit("m2", "MDNA", 300, "The average holding period for non-program vehicles is longer than for program vehicles."),
            make_unit("n1", "FS", 900, "Adjustment of depreciation upon disposal | 10.0 | (80.6 | )", row=True, header="2099 | 2098", caption="Depreciation")]


T2_INPUTS = {"passage": "In the six months ended June 30, 2099, per vehicle depreciation decreased due to improved residual values and fleet mix."}
INDEX = """C|C1|t1|DEPRECIATION_AMORTIZATION|down|6M-2099
D|C1.1|t1|improved residual values|residual_value_or_estimate_change
D|C1.2|t1|fleet mix|asset_or_fleet_mix
E|n1|CONTRADICTS|C1.1
E|m2|OTHER_FACTOR|C1.2
E|m1|QUALIFIES|C1.1
END"""


def test_periods_and_accounts():
    assert canon_periods("for the six months ended June 30, 2099 and fiscal 2098") == ["6M-2099", "FY2098"]
    assert "REVENUE" not in accounts_of("depreciation of revenue earning equipment")
    assert "DEPRECIATION_AMORTIZATION" in accounts_of("depreciation of revenue earning equipment")


def test_toc_sized_fs_span_is_rejected_and_refound():
    body = "x\n" * 50 + "NOTES TO CONDENSED CONSOLIDATED FINANCIAL STATEMENTS\n" + ("Note text sentence here. " * 800) + "\n"
    text = "ITEM 1. Financial Statements | 1\nITEM 2. MD&A | 20\n" + body + "ITEM 2. Management's Discussion\n" + ("MD&A text. " * 2000)
    secs = [{"label": "ITEM 1. Financial Statements | 1", "char_start": 0, "char_end": 33},
            {"label": "ITEM 2. MD&A | 20", "char_start": 33, "char_end": 51},
            {"label": "ITEM 2. Management's Discussion", "char_start": text.index("ITEM 2. Management"), "char_end": len(text)}]
    spans = section_spans_v2(text, secs, SourceKind.f10q)
    assert "FS" in spans and spans["FS"][1] - spans["FS"][0] >= 8000
    assert text[spans["FS"][0]:].startswith("NOTES TO CONDENSED")


def test_rows_are_units_with_signed_aligned_values():
    text = "Depreciation table:\n2099 | 2098\nAdjustment of depreciation upon disposal | 10.0 | (80.6 | )\nOther sentence that is long enough to keep."
    us = segment(text, 0, len(text), "FS", "n")
    row = next(u for u in us if u["row"])
    assert text[row["start"]:row["end"]] == row["text"]
    assert row["values"]["aligned"] and row["values"]["cols"] == [["2099", 10.0], ["2098", -80.6]]
    e = row_edges([row])
    assert e and e[0]["kind"] == "SIGN_CHANGE" and "+90.60" in e[0]["text"]


def test_task1_driver_share_and_survival():
    f = {x["kind"]: x for x in task1_facts(T1_INPUTS)}
    v = f["DRIVER_SHARE"]["values"]
    assert round(v["share_reported"], 3) == 0.805 and round(v["share_restated"], 3) == 0.723
    assert round(f["DRIVER_SURVIVAL"]["values"]["survival"], 3) == 0.642


def test_parse_lines_drops_with_reasons_and_keeps_lines_before_truncation():
    g = build_graph("task2", "ex_syn", T2_INPUTS, _spine(_ctx_units()))
    bad = INDEX.replace("END", "").replace("E|m1|QUALIFIES|C1.1", "E|zz|QUALIFIES|C1.1\nE|m1|MAYBE|C1\nD|C1.3|t1|words not in the unit|other")
    idx = X.parse_doc_lines(bad, {"t1"}, {"m1", "m2", "n1"}, {"t1": T2_INPUTS["passage"]}, set(g["periods"]))
    assert idx["status"] == "partial" and len(idx["claims"]) == 1 and len(idx["edges"]) == 2
    assert idx["drops"] == {"unknown_id": 1, "bad_enum": 1, "phrase_not_in_unit": 1}
    assert X.parse_doc_lines("", set(), set(), {}, set())["status"] == "empty"


def _graph_with_index():
    g = build_graph("task2", "ex_syn", T2_INPUTS, _spine(_ctx_units()))
    from finaudit.recon.graph2.pipeline import parse_index
    idx = parse_index(g, INDEX)
    g["records"] = {k: idx[k] for k in ("claims", "drivers", "edges")}
    return g


def _content(block: str) -> Counter:
    lines = [ln.strip() for ln in block.splitlines()]
    units = Counter(re.sub(r"^(\w+ <- |- )", "", ln) for ln in lines if re.match(r"^(\w+ <- )?\[[mn]\d+\]", ln) or ln.startswith("row:"))
    return units


def test_flat_graph_shuf_carry_the_same_unit_strings():
    g = _graph_with_index()
    flat, graph, shuf = (R.render_doc_block(g, k) for k in ("flat", "graph", "shuf"))
    for u in g["context_units"]:
        for blk in (flat, graph, shuf):
            assert blk.count(u["text"]) == 1, (u["id"], blk)
    for blk in (flat, graph, shuf):
        assert blk.count("=> computed: SIGN_CHANGE") == 1
    rel = Counter(e["rel"] for e in g["records"]["edges"])
    assert Counter(e["rel"] for e in R.shuffle_edges(g["records"]["edges"], "x")) == rel
    assert R.render_doc_block(g, "graph") == graph  # deterministic


def test_v1_is_symmetric():
    g = _graph_with_index()
    pol = VF.polarity_items("task2", g)
    assert pol["AGAINST"] >= {"n1", "m2"}
    neg = VF.check_invariants("task2", g, T2_INPUTS, {"label": False, "explanation": "Depreciation fell [m1]."}, "")
    assert any(d.startswith("V1") for d in neg)
    ok = VF.check_invariants("task2", g, T2_INPUTS, {"label": False, "explanation": "Despite [n1] the claim holds."}, "")
    assert not any(d.startswith("V1") for d in ok)
    g["records"]["edges"].append({"src": "m1", "rel": "SUPPORTS", "dst": "C1"})
    pos = VF.check_invariants("task2", g, T2_INPUTS, {"label": True, "explanation": "See [n1]."}, "")
    assert any("consistent with the claim" in d for d in pos)
    bad = VF.check_invariants("task2", g, T2_INPUTS, {"label": True, "explanation": "See [q99] and [m1]."}, "")
    assert any(d.startswith("V3") for d in bad)


def test_extractor_prompts_have_no_label_words():
    g = _graph_with_index()
    from finaudit.recon.graph2.pipeline import extract_prompt
    t3 = build_graph("task3", "ex_t3", {"misconduct_description": "1. The company recognized revenue early. 2. It issued statements."}, None)
    for p in (extract_prompt(g), extract_prompt(t3)):
        low = p.lower()
        for w in ("misleading", "attribution_correct", "revenue_timing", "expense_deferral", "earnings_smoothing", "narrative_distortion",
                  "accounting_estimate", "fraud_category", "is_misleading"):
            assert w not in low


T3_DESC = ("1. These proceedings arise from misconduct at the company. The company recognized $5.0 million of revenue on "
           "unshipped orders to meet analyst estimates. 2. The company also issued press releases repeating the inflated revenue. "
           "3. As a result the company violated Section 13(a) of the Exchange Act.")
T3_INDEX = """F|F1|p1.2|REVENUE|recognized_early|revenue_overstated|y|p1.2|p1.2
F|F2|p2.1|DISCLOSURE_OR_OPERATIONAL_METRIC|statement_or_omission|none|n|-|-
R|F2|F1
END"""


def test_t3_spine_findings_dominance_and_implied_label():
    us = t3_units(T3_DESC)
    assert [u["id"] for u in us][:3] == ["p1.1", "p1.2", "p2.1"] and "statute" in us[-1]["flags"]
    g = build_graph("task3", "ex_t3", {"misconduct_description": T3_DESC}, None)
    idx = X.parse_t3_lines(T3_INDEX, {u["id"] for u in g["input_units"]})
    assert idx["status"] == "ok" and len(idx["findings"]) == 2 and idx["repeats"] == [{"stmt": "F2", "entry": "F1"}]
    g["records"] = {"findings": idx["findings"], "repeats": idx["repeats"]}
    assert R.t3_dominance(g)["dominant"] == "F1"
    assert R.implied_label(g) == "REVENUE_TIMING"
    flat, graph = R.render_t3_block(g, "t3_flat"), R.render_t3_block(g, "t3_graph")
    for u in g["input_units"]:
        assert flat.count(u["text"]) == 1 and graph.count(u["text"]) == 1
    assert "fraud_category" not in flat.lower()


def _fake_call(outs):
    it = iter(outs)
    log = []

    def call(step, prompt, ov):
        log.append(step)
        return NS(text=next(it), cost_usd=0.0, finish_reason="stop")
    return call, log


def test_run_ag2_end_to_end_with_repair_and_projection():
    call, log = _fake_call([INDEX, '{"is_misleading": false, "explanation": "It fell [m1].", "confidence": 0.6}',
                            '{"is_misleading": true, "explanation": "[n1] swings sign; [m2] is another cause.", "confidence": 0.7}'])
    out = run_ag2("ag2", "task2", T2_INPUTS, call, example_id="ex_syn", spine_row=_spine(_ctx_units()))
    res = out["result"]
    assert log == ["task2_ag2_extract", "task2_ag2_decide", "task2_ag2_repair"]
    assert res.revision["accepted"] and res.graph["pre_repair"]["label"] is False
    assert json.loads(res.final_text) == {"is_misleading": True, "explanation": "[n1] swings sign; [m2] is another cause."}
    assert out["confidence_positive"] == pytest.approx(0.7)


def test_reuse_conditions_need_a_frozen_index_and_make_one_call():
    with pytest.raises(ValueError):
        MethodConfig(name="ag2_flat")
    with pytest.raises(ValueError):
        MethodConfig(name="ag2", reuse_extraction_run="runs/x")
    mc = MethodConfig(name="ag2_shuf", reuse_extraction_run="runs/x")
    assert mc.evidence_augmented and mc.max_calls_per_example("task2") == 1
    call, log = _fake_call(['```json\n{"is_misleading": true, "explanation": "[n1].", "confidence": 0.5}\n```'])
    out = run_ag2("ag2_shuf", "task2", T2_INPUTS, call, example_id="ex_syn", spine_row=_spine(_ctx_units()), frozen_index_text=INDEX,
                  parse_mode="strict")
    assert log == ["task2_ag2_shuf_decide"]
    assert out["result"].final_text.startswith("```")  # strict mode never silently repairs a fenced answer
    assert MethodConfig(name="ag2_t3").evidence_augmented is False


def test_clustered_weighted_diff_equals_bacc_difference():
    import numpy as np
    from finaudit.recon.evaluation.clustered import holm, macro_recall, paired_test
    gold = [True, True, True, False]
    A = np.array([[1, 0, 0, 1], [1, 1, 0, 1]])
    B = np.array([[1, 1, 1, 0], [1, 1, 1, 1]])
    out = paired_test(gold, A, B, n_perm=2000, n_boot=500)
    expect = np.mean([macro_recall(gold, B[m]) - macro_recall(gold, A[m]) for m in range(2)])
    assert out["diff"] == pytest.approx(expect)
    assert out["ci95"][0] <= out["diff"] <= out["ci95"][1] and 0 < out["p_sign_flip"] <= 1
    assert paired_test(gold, A, A, n_perm=100, n_boot=50)["p_sign_flip"] == 1.0
    h = holm({"P1": 0.01, "P2": 0.04})
    assert h["P1"]["reject"] and h["P2"]["reject"] is True and h["P1"]["threshold"] == 0.025


def test_index_normalization_is_counted_not_silent():
    # bracketed ids, a unit id used as claim id, a missing claim id, a bare k.j driver id (all seen in the smoke test)
    txt = """C|[a1]|[a1]|REVENUE|up|FY2099
C|[a2]|NET_INCOME_EPS|down|-
D|[a1].1|[a1]|higher unit volume|volume_or_demand
D|2.1|[a2]|lower margin|other
E|[m7]|SUPPORTS|[a1].1
E|[F1]|QUALIFIES|[a2]
END"""
    ut = {"a1": "Revenue grew on higher unit volume.", "a2": "Net income fell on lower margin."}
    idx = X.parse_doc_lines(txt, {"a1", "a2"}, {"m7", "F1"}, ut, {"FY2099"})
    assert [c["cid"] for c in idx["claims"]] == ["C1", "C2"]
    assert {d["did"] for d in idx["drivers"]} == {"C1.1", "C2.1"}
    assert {(e["src"], e["dst"]) for e in idx["edges"]} == {("m7", "C1.1"), ("F1", "C2")}
    assert idx["drops"] == {} and idx["normalized"]["claim_id_missing"] == 1 and idx["normalized"]["brackets"] >= 4


def test_driver_phrase_reattribution_and_near_verbatim_are_counted():
    ut = {"a1": "Revenue grew in fiscal 2099.", "a2": "Gross margin rose on retail sales mix and the compromise of our data security."}
    txt = """C|C1|a1,a2|REVENUE|up|-
D|C1.1|a1|retail sales mix|price_or_mix
D|C1.2|a2|compromise of data security|other
D|C1.3|a2|non-compliance with statutes|other
END"""
    idx = X.parse_doc_lines(txt, {"a1", "a2"}, set(), ut, set())
    assert [(d["did"], d["unit"]) for d in idx["drivers"]] == [("C1.1", "a2"), ("C1.2", "a2")]
    assert idx["normalized"]["driver_unit_corrected"] == 1 and idx["normalized"]["phrase_near_verbatim"] == 1
    assert idx["drops"] == {"phrase_not_in_unit": 1}


def test_mde80_matches_sign_flip_variance():
    import numpy as np
    from finaudit.recon.evaluation.clustered import paired_test
    A = np.zeros((1, 50))
    B = np.ones((1, 50))
    out = paired_test(None, A, B, n_perm=200, n_boot=50)
    assert out["diff"] == pytest.approx(1.0) and out["mde80"] == pytest.approx(2.8016 * np.sqrt(50 * (1 / 50) ** 2))
