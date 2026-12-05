from finaudit.redflags.detectors import detect, numeric_flags, text_flags
from finaudit.redflags.localize import localize
import json

from finaudit.redflags.score import reviewed_filings, score_key, summarize


def test_numeric_flags_on_the_toy_filing(toy_graph):
    rules = {f.rule for f in numeric_flags(toy_graph)}
    # receivables +100% vs revenue +24%; inventory +100% vs cost +33%; margin 40% -> 35.5%; TATA (90k+15k)/900k; deferred revenue -33%; CFO negative
    assert {"N1", "N2", "N3", "N5", "N6", "N7"} <= rules
    n1 = next(f for f in numeric_flags(toy_graph) if f.rule == "N1")
    assert "receivables grew 100% vs revenue 24%" in n1.detail
    assert any(toy_graph.nodes[n].type == "PARAGRAPH" for n in n1.nodes)  # the sentence tied to the revenue row by same_number


def test_text_flags_skip_negated_mentions(toy_graph):
    flags = text_flags(toy_graph)
    t2 = [f for f in flags if f.rule == "T2"]
    assert len(t2) == 1 and "disclosed a material weakness" in toy_graph.nodes[t2[0].nodes[0]].text
    assert {"T5", "T8"} <= {f.rule for f in flags}


def test_every_flag_points_at_real_nodes_and_has_a_source(toy_graph):
    for f in detect(toy_graph):
        assert f.nodes and all(n in toy_graph.nodes for n in f.nodes)


def test_localize_code_ranking_and_checked_triage(toy_graph):
    out = localize(toy_graph, 5)
    assert out["mode"] == "code" and 0 < len(out["flags"]) <= 5 and all(f["source"] for f in out["flags"])
    scores = [f["score"] for f in out["flags"]]
    assert scores == sorted(scores, reverse=True)

    def triage(role, prompt):  # ranks F2 first with a good reason, then F1 with an invented number, then a made-up flag
        return ('{"ranked": [{"flag": "F2", "reason": "cash is negative"}, {"flag": "F1", "reason": "value 987,654 is odd"},'
                ' {"flag": "F99", "reason": "x"}]}')
    out2 = localize(toy_graph, 5, triage)
    assert out2["flags"][0]["flag"] == "F2" and out2["flags"][0]["reason"] == "cash is negative"
    assert {d["why"][:6] for d in out2["dropped_triage"]} == {"number", "unknow"}
    assert len(out2["flags"]) == len(out["flags"])  # triage reorders, never deletes


def test_summary_is_descriptive_and_needs_no_key():
    s = summarize()
    assert s["filings"] >= 6 and s["mean_flags_per_filing"] > 0 and "accuracy" not in json.dumps(s)


def test_score_against_a_human_key(toy_graph, tmp_path):
    top = localize(toy_graph, 5)["flags"][0]["nodes"][0]
    key = tmp_path / "key.jsonl"
    key.write_text(json.dumps({"source_id": "toy_orig", "node_ids": [top]}) + "\n"
                   + json.dumps({"source_id": "toy_orig", "node_ids": ["P99999"]}) + "\n"
                   + json.dumps({"source_id": "absent_orig", "node_ids": ["P1"]}) + "\n")
    r = score_key(key, {"toy_orig": toy_graph}, (5,))
    assert r["located_problems"] == 2 and r["node_hit@5"] == "1/2" and r["missing_filings"] == ["absent_orig"]
