import re
import json

import pytest

from finaudit.recon.docgraph.agent import failure_analysis, menu, run_case
from finaudit.recon.docgraph.build import build_docgraph, original_source, seed_nodes

D = "data/recon/irvin_t1_v2"


def _amyris():
    ex = next(json.loads(l) for l in open(f"{D}/task_examples.jsonl") if "aaer4264" in l)
    sid, txt = original_source(D, ex["case_id"])
    g = build_docgraph(txt, sid)
    return ex, g, seed_nodes(g, ex["inputs"])


def test_only_original_filing_allowed():
    with pytest.raises(ValueError):
        build_docgraph("text", "src_case_x_rest")
    with pytest.raises(ValueError):
        build_docgraph("text", "src_case_x_order")


def test_amyris_graph_finds_the_related_party_link():
    ex, g, seeds = _amyris()
    assert seeds[0].startswith("P") and "Total revenue increased by 19%" in g.nodes[seeds[0]].text
    st = g.stats()
    assert st["nodes"] > 500 and {"SECTION", "PARAGRAPH", "TABLE", "ROW", "ACCOUNT", "ENTITY"} <= set(st["node_types"])
    m = {nid: why for nid, why, _, _ in menu(g, seeds)}
    dsm_rows = [nid for nid in m if "DSM - related party" in g.nodes[nid].text]
    assert dsm_rows and "entity DSM" in m[dsm_rows[0]]   # the cross-section link the quote alone does not show


def test_loop_validates_ids_and_stops_when_confident():
    ex, g, seeds = _amyris()
    dsm = next(nid for nid, _, _, _ in menu(g, seeds) if "DSM - related party" in g.nodes[nid].text)
    replies = iter([
        json.dumps({"attribution_correct": True, "explanation": "S", "confidence": 0.5,
                    "questions": ["Who paid the royalty revenue?"], "doubts": []}),
        json.dumps({"add": [{"id": dsm, "why": "royalty payer"}, {"id": "P99999", "why": "made up"}],
                    "search": ["related party"], "doubt_replies": [], "not_in_filing": []}),
        json.dumps({"attribution_correct": False, "explanation": f"{dsm} shows royalties came from a related party",
                    "confidence": 0.9, "questions": [], "doubts": []}),
    ])
    out = run_case("task1", ex["inputs"], g, seeds, lambda role, p: next(replies))
    assert out["final"]["attribution_correct"] is False and out["n_rounds"] == 2
    r0 = out["rounds"][0]
    assert dsm in r0["added"] and any(d.get("item", {}).get("id") == "P99999" for d in r0["dropped"])
    assert out["rounds"][1]["stop"] == "confident"


def test_failure_analyst_is_constrained():
    ex, g, seeds = _amyris()
    res = {"final": {"attribution_correct": True, "confidence": 0.9}, "rounds": []}
    out = failure_analysis("task1", res, False, lambda r, p: '{"cause": "made_up", "explanation": "x"}')
    assert out["cause"] == "other"


def test_judge_cannot_stop_on_layer_zero():
    ex, g, seeds = _amyris()
    replies = iter([
        json.dumps({"attribution_correct": False, "explanation": "x", "confidence": 0.95, "questions": ["q"], "doubts": []}),
        json.dumps({"add": [], "search": ["related party"], "doubt_replies": [], "not_in_filing": []}),
        json.dumps({"attribution_correct": False, "explanation": "y", "confidence": 0.95, "questions": [], "doubts": []}),
    ])
    out = run_case("task1", ex["inputs"], g, seeds, lambda role, p: next(replies))
    assert out["n_rounds"] == 2 and out["rounds"][0].get("added")


def test_no_graph_control_has_no_evidence():
    from finaudit.recon.docgraph.agent import judge_prompt, run_case_nograph
    ex, g, seeds = _amyris()
    p = judge_prompt("task1", ex["inputs"], None)
    assert "EVIDENCE" not in p and "Decision rule" in p
    out = run_case_nograph("task1", ex["inputs"], lambda r, q: '{"attribution_correct": false, "explanation": "x", "confidence": 0.7, "questions": [], "doubts": []}')
    assert out["final"]["attribution_correct"] is False and out["evidence_final"] == []


def test_analyst_sees_judge_reasoning():
    seen = {}
    res = {"final": {"attribution_correct": False, "confidence": 0.95},
           "rounds": [{"round": 0, "evidence": ["P1"], "judge_reply": '{"explanation": "numbers changed so wrong"}',
                       "judge": {"attribution_correct": False, "confidence": 0.95, "questions": []}}]}
    failure_analysis("task1", res, True, lambda r, p: seen.setdefault("p", p) and '{"cause": "other", "explanation": "x"}')
    assert "numbers changed so wrong" in seen["p"]


def test_council_routes_validates_and_requires_answering_the_critic():
    from finaudit.recon.docgraph.council import region_of, run_council
    ex, g, seeds = _amyris()
    assert region_of(g, "P169") == "mdna" and region_of(g, "T37.R4") == "fin"
    calls = []
    judge_replies = iter([
        {"attribution_correct": False, "explanation": "r0", "confidence": 0.9,
         "questions": [{"to": "fin", "q": "related party royalty revenue DSM"}], "replies": []},
        {"attribution_correct": False, "explanation": "r1", "confidence": 0.9,
         "questions": [], "replies": [{"challenge": "C0.1", "verdict": "rebut", "why": "T37.R4", "ids": ["T37.R4"]}]},
    ])

    def ask(role, prompt):
        calls.append(role)
        if role == "judge":
            return json.dumps(next(judge_replies))
        if role == "critic":
            return json.dumps({"challenges": [{"id": "C1", "text": "royalties may be real", "ask": "fin",
                                               "look_for": "royalty revenue related party"}], "strength": 0.4})
        menu_ids = re.findall(r"^(\S+) \| ", prompt, re.M)
        pick = next((m for m in menu_ids if m == "T37.R4"), menu_ids[0] if menu_ids else "X")
        return json.dumps({"add": [{"id": pick, "stance": "supports_judge", "why": "x"}, {"id": "BOGUS", "why": "y"}],
                           "not_in_my_section": []})

    out = run_council("task1", ex["inputs"], g, seeds, ask)
    r0 = out["rounds"][0]
    assert r0["critic"]["challenges"] and "fin" in r0["analysts"]
    assert "analyst_fin" in calls and all(a.startswith("analyst_") or a in ("judge", "critic") for a in calls)
    assert any(d.get("item", {}).get("id") == "BOGUS" for d in r0["dropped"])
    assert out["rounds"][1]["stop"].startswith("confident") and not out["open_challenges_at_end"]


def test_council_salvages_truncated_replies():
    from finaudit.recon.docgraph.council import _salvage_adds, _salvage_challenges
    a = _salvage_adds('{"add": [{"id": "P171", "stance": "context", "why": "x"}, {"id": "P172", "stance": "supports_judge", "why": "cut of')
    assert [x["id"] for x in a["add"]] == ["P171", "P172"]
    c = _salvage_challenges('{"challenges": [{"id": "C1", "text": "the driver still grew", "ask": "fin", "look_for": "segment rows"}, {"id": "C2", "text": "cut')
    assert c["challenges"] == [{"text": "the driver still grew", "ask": "fin", "look_for": "segment rows"}]


# ---------------------------------------------------------------- graph v2 and the navigation controls (protocol item 10)
def test_v2_same_number_needs_the_row_to_be_about_the_sentence():
    txt = ("ITEM 7. MANAGEMENT'S DISCUSSION AND ANALYSIS\n\n"
           "Research and development expense was $17.7 million in 2011, up from the prior year because of new hiring.\n\n"
           "Product revenue was $25.3 million in 2011, driven by higher volume across the main product line.\n\n"
           "(in thousands)\n"
           "Microelectronic products | 17,673 | 16,000\n"
           "Research and development | 17,701 | 15,000\n"
           "Product revenue | 25,312 | 20,000\n")
    g = build_docgraph(txt, "src_x_orig")
    links = {(a, b) for a, r, b in g.edges if r == "same_number"}
    rows = {g.nodes[b].data["label"]: b for a, b in links}
    assert "Research and development" in rows and "Product revenue" in rows
    assert "Microelectronic products" not in rows  # same rounded amount, unrelated row: no link in v2


def test_v2_all_capital_notes_and_continued_headings():
    txt = ("Item 8. Financial Statements and Supplementary Data\n\n"
           "1. BUSINESS\n\nThe company sells vending payment devices to operators across the country.\n\n"
           "2. ACCOUNTING POLICIES\n\nRevenue is recognized when control of the equipment transfers to the customer.\n\n"
           "Note 3: Revenue Recognition\n\nWe recognize license fees over the contract term as service is provided.\n\n"
           "Note 3: Revenue Recognition (Continued)\n\nTransaction fees are recognized when transactions are processed.\n")
    g = build_docgraph(txt, "src_x_orig")
    secs = [n.text for n in g.nodes.values() if n.type == "SECTION"]
    assert "1. BUSINESS" in secs and "2. ACCOUNTING POLICIES" in secs
    assert sum(1 for s in secs if s.startswith("Note 3")) == 1  # the page-break repeat stays in the same note
    assert any(r == "about" and b == "A:REVENUE" for a, r, b in g.edges)


def test_menu_reports_the_edge_and_the_council_records_it():
    from finaudit.recon.docgraph.council import run_council
    ex, g, seeds = _amyris()
    for nid, why, rank, (edge, frm) in menu(g, seeds):
        assert frm in seeds and edge in ("same_number", "refers_to", "about", "entity", "same_table", "account", "next")
    replies = iter([{"attribution_correct": False, "explanation": "r0", "confidence": 0.5,
                     "questions": [{"to": "fin", "q": "related party royalty revenue DSM"}], "replies": []},
                    {"attribution_correct": False, "explanation": "r1", "confidence": 0.9, "questions": [], "replies": []}])

    def ask(role, prompt):
        if role == "judge":
            return json.dumps(next(replies))
        if role == "critic":
            return json.dumps({"challenges": [], "strength": 0.1})
        first = re.findall(r"^(\S+) \| ", prompt, re.M)[0]
        return json.dumps({"add": [{"id": first, "stance": "context", "why": "answers the DSM request via this link"}]})

    out = run_council("task1", ex["inputs"], g, seeds, ask)
    det = out["rounds"][0]["added_detail"]
    assert det and det[0]["reason"].startswith("answers") and det[0]["edge"] and det[0]["agent"].startswith("analyst_")


def test_keyword_control_has_no_graph_edges():
    from finaudit.recon.docgraph.council import region_menu
    ex, g, seeds = _amyris()
    m = region_menu(g, seeds, "fin", ["judge asks: related party royalty revenue DSM"], use_graph=False)
    assert m and all(edge == ("keyword", None) for _, _, edge in m)
    m2 = region_menu(g, seeds, "fin", ["judge asks: related party royalty revenue DSM"], use_graph=True)
    assert any(edge[0] != "keyword" for _, _, edge in m2)


def test_full_filing_control_sends_the_whole_filing_once():
    from finaudit.recon.docgraph.agent import run_case_full
    ex, g, seeds = _amyris()
    sid, txt = original_source(D, ex["case_id"])
    seen = []

    def ask(role, prompt):
        seen.append((role, prompt))
        return json.dumps({"attribution_correct": False, "explanation": "x", "confidence": 0.7, "questions": [], "doubts": []})

    out = run_case_full("task1", ex["inputs"], txt, ask)
    assert len(seen) == 1 and seen[0][0] == "judge" and txt in seen[0][1]
    assert out["final"]["attribution_correct"] is False and out["filing_chars"] == len(txt)


# ---------------------------------------------------------------- red-flag checklist (protocol item 11)
def test_change_table_is_exact():
    from finaudit.recon.docgraph.council import _change_table
    inp = {"reported_financials": {"revenue": {"FY2010": 121.9, "FY2011": 157.3}, "ultra": {"FY2010": 68.5, "FY2011": 97.0}},
           "restated_financials": {"revenue": {"FY2010": 121.9, "FY2011": 147.2}, "ultra": {"FY2010": 68.5, "FY2011": 86.8}}}
    t = _change_table(inp)
    assert "reported change +35.40, restated change +25.30, 29% of the reported change removed" in t
    assert "share of revenue change: reported 81%, restated 72%" in t


def test_checklist_routes_unknown_checks_and_blocks_stopping():
    from finaudit.recon.docgraph.council import CHECKS, run_council
    ex, g, seeds = _amyris()
    ids = [c["id"] for c in CHECKS["task1"]]
    replies = iter([
        {"attribution_correct": False, "explanation": "r0", "confidence": 0.95, "questions": [], "replies": [],
         "checks": [{"id": i, "status": "unknown" if i == "C3" else "clear", "ids": []} for i in ids]},
        {"attribution_correct": False, "explanation": "r1", "confidence": 0.95, "questions": [], "replies": [],
         "checks": [{"id": i, "status": "flag" if i == "C3" else "clear", "ids": ["P37"]} for i in ids]},
    ])
    prompts = []

    def ask(role, prompt):
        prompts.append((role, prompt))
        if role == "judge":
            return json.dumps(next(replies))
        if role == "critic":
            return json.dumps({"challenges": [], "strength": 0.1})
        first = re.findall(r"^(\S+) \| ", prompt, re.M)[0]
        return json.dumps({"add": [{"id": first, "stance": "context", "why": "x"}]})

    out = run_council("task1", ex["inputs"], g, seeds, ask, checklist=True)
    jp = next(p for r, p in prompts if r == "judge")
    assert "RED-FLAG CHECKLIST" in jp and "COMPUTED FACTS" in jp
    assert out["rounds"][0].get("stop") is None  # confident, but C3 was unknown: no stop
    assert any(r == "analyst_fin" and "check C3" in p for r, p in prompts)
    assert out["rounds"][1]["stop"].startswith("confident") and out["final"]["checks"]["C3"]["status"] == "flag"


def test_council_records_layers():
    from finaudit.recon.docgraph.council import run_council
    ex, g, seeds = _amyris()
    replies = iter([{"attribution_correct": False, "explanation": "r0", "confidence": 0.5,
                     "questions": [{"to": "fin", "q": "related party royalty revenue DSM"}], "replies": []},
                    {"attribution_correct": False, "explanation": "r1", "confidence": 0.5,
                     "questions": [{"to": "fin", "q": "related party royalty revenue DSM"}], "replies": []},
                    {"attribution_correct": False, "explanation": "r2", "confidence": 0.9, "questions": [], "replies": []}])

    def ask(role, prompt):
        if role == "judge":
            return json.dumps(next(replies))
        if role == "critic":
            return json.dumps({"challenges": [], "strength": 0.1})
        lines = [l for l in prompt.splitlines() if re.match(r"^\S+ \| ", l) and "keyword" not in l]
        return json.dumps({"add": [{"id": lines[0].split(" | ")[0], "stance": "context", "why": "x"}]} if lines else {"add": []})

    out = run_council("task1", ex["inputs"], g, seeds, ask)
    assert all(out["layers"][s] == 0 for s in seeds)
    got = [d for r in out["rounds"] for d in r.get("added_detail", [])]
    assert got and all(d["layer"] == out["layers"][d["from"]] + 1 for d in got)
