from finaudit.recon.ccg.build import build_task1, build_task2, code_only_verdict_t1

RR = {"management_attribution": "Operating income increased by $1.0 million, or 1.0%, to $96.7 million in 2015 "
      "from $95.7 million in 2014. Within our TL business, operating income increased primarily due to new customers.",
      "reported_financials": {"operating_income_usd_millions": {"FY2014": 95.7, "FY2015": 96.7}},
      "restated_financials": {"operating_income_usd_millions": {"FY2014": 66.3, "FY2015": 62.4}}}


def test_task1_nodes_and_checks():
    g = build_task1(RR)
    types = {n.type for n in g.nodes}
    assert {"STATEMENT", "LINE", "NUMBER", "REASON", "CHECK"} <= types
    checks = {n.text: n.data["answer"] for n in g.of_type("CHECK")}
    assert checks["Did Operating income stay the same after the restatement?"] == "no"
    assert checks["Is Operating income still moving the same way (FY2014→FY2015)?"] == "no"
    assert code_only_verdict_t1(g) == "doesn't hold up"
    # every edge points at real nodes
    ids = {n.id for n in g.nodes}
    assert all(e.src in ids and e.dst in ids for e in g.edges)


def test_task1_unchanged_numbers():
    inp = dict(RR, restated_financials=RR["reported_financials"])
    g = build_task1(inp)
    assert code_only_verdict_t1(g) == "holds up"


def test_task2_claim_kinds():
    g = build_task2({"passage": "If our security measures are breached, we may incur losses. "
                                "Revenue increased 5% primarily due to higher volume."})
    kinds = [n.data["kind"] for n in g.of_type("CLAIM")]
    assert kinds == ["risk", "cause"]
    assert g.of_type("QUESTION")


# ---------------- AI-built graph (builder agent), offline with a scripted fake AI
import json as _json
from finaudit.recon.ccg.ai_build import build_task1_ai

AMY = {"management_attribution": "Total revenue increased by 19% to $46.2 million for the six months ended June 30, 2018, "
       "compared to the same period in 2017, primarily due to a $12.6 million increase in licenses and royalties revenue "
       "due to royalty revenue from DSM, and a $1.1 million increase in collaborations revenue, primarily from DSM.",
       "reported_financials": {"licenses_and_royalties_revenue_usd_thousands": {"H1_2018": 18324},
                               "total_revenue_usd_thousands": {"H1_2017": 38660, "H1_2018": 46192}},
       "restated_financials": {"licenses_and_royalties_revenue_usd_thousands": {"H1_2018": 7442},
                               "total_revenue_usd_thousands": {"H1_2018": 32918}}}


def _fake(replies):
    it = iter(replies)
    return lambda prompt: _json.dumps(next(it))


def test_ai_builder_keeps_exact_pieces_and_drops_invented_ones():
    ask = _fake([
        {"statements": ["Total revenue increased by 19% to $46.2 million for the six months ended June 30, 2018, compared to the same period in 2017,",
                        "primarily due to a $12.6 million increase in licenses and royalties revenue due to royalty revenue from DSM,",
                        "Revenue grew because customers loved us."]},  # invented -> dropped
        {"lines": [{"key": "licenses_and_royalties_revenue_usd_thousands", "name": "Licenses and royalties revenue"},
                   {"key": "total_revenue_usd_thousands", "name": "Total revenue"},
                   {"key": "made_up_row", "name": "x"}]},  # unknown -> dropped
        {"reasons": [{"statement": "S2", "reason": "a $12.6 million increase in licenses and royalties revenue"},
                     {"statement": "S1", "reason": "strong demand"}]},  # not in S1 -> dropped
        {"about": [{"from": "S1", "line": "L2"}, {"from": "R1", "line": "L1"}, {"from": "R9", "line": "L1"}]},  # R9 -> dropped
    ])
    g = build_task1_ai(AMY, ask)
    assert [n.id for n in g.of_type("STATEMENT")] == ["S1", "S2"]
    assert [n.text for n in g.of_type("LINE")] == ["Licenses and royalties revenue", "Total revenue"]
    assert [n.text for n in g.of_type("REASON")] == ["a $12.6 million increase in licenses and royalties revenue"]
    rel = {(e.src, e.rel, e.dst) for e in g.edges}
    assert ("R1", "explains", "S2") in rel and ("R1", "about", "L1") in rel and ("S1", "about", "L2") in rel
    k1 = next(n for n in g.of_type("CHECK") if "Licenses" in n.text)
    assert k1.data["answer"] == "no" and ("K1", "tests", "R1") in rel   # checks are code, reason inherits them
    assert len(g.dropped) == 4


def test_ai_builder_survives_garbage_reply():
    g = build_task1_ai(AMY, lambda p: "sorry, I cannot help")
    assert not g.of_type("STATEMENT") and len(g.of_type("LINE")) == 2 and g.of_type("CHECK")
    assert any("unparseable" in d["why"] for d in g.dropped)


from finaudit.recon.ccg.ai_build import build_task2_ai
from finaudit.recon.ccg.render import to_text as _to_text

HTZ = {"passage": "In the six months ended June 30, 2013, our monthly per vehicle depreciation costs decreased as compared to "
       "the prior year period due to improved residual values in the U.S., a continued move towards a greater proportion "
       "of non-program vehicles, mix optimization and improved procurement and remarketing efforts."}


def test_task2_ai_builder_checks_quotes():
    ask = _fake([
        {"claims": [{"text": HTZ["passage"], "kind": "cause"}, {"text": "Costs fell because we are great.", "kind": "cause"}]},
        {"reasons": [{"claim": "C1", "reason": "due to improved residual values in the U.S."}]},
        {"answers": [{"question": "Q1", "answer": "no", "quote": ""},
                     {"question": "Q2", "answer": "yes", "quote": "partially offset by higher interest"}]},  # quote not in passage
    ])
    g = build_task2_ai(HTZ, ask)
    assert [n.data["kind"] for n in g.of_type("CLAIM")] == ["cause"]
    assert [n.text for n in g.of_type("REASON")] == ["due to improved residual values in the U.S."]
    answers = {n.id: n.data["answer"] for n in g.of_type("QUESTION")}
    assert answers == {"Q1": "no", "Q2": "can't tell"}          # an unsupported "yes" is downgraded
    assert len(g.dropped) == 2 and "Q1" in _to_text(g)
