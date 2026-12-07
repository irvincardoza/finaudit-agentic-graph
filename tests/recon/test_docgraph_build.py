"""Offline tests for the full-filing document graph (no model calls, no network)."""
import pytest

from finaudit.recon.docgraph.build import build_docgraph, original_source


def test_only_the_original_filing_can_become_a_graph():
    for bad in ("src_case_x_rest", "src_case_x_order", "src_case_x_8k"):
        with pytest.raises(ValueError):
            build_docgraph("text", bad)


def test_same_number_needs_the_row_to_be_about_the_sentence():
    txt = ("ITEM 7. MANAGEMENT'S DISCUSSION AND ANALYSIS\n\n"
           "Research and development expense was $17.7 million in 2011, up from the prior year because of new hiring.\n\n"
           "(in thousands)\n"
           "Microelectronic products | 17,673 | 16,000\n"
           "Research and development | 17,701 | 15,000\n")
    g = build_docgraph(txt, "src_x_orig")
    linked = {g.nodes[b].data["label"] for a, r, b in g.edges if r == "same_number"}
    assert linked == {"Research and development"}  # same rounded amount, unrelated row: no link


def test_notes_refers_to_and_about():
    txt = ("Item 8. Financial Statements and Supplementary Data\n\n"
           "1. BUSINESS\n\nThe company sells vending payment devices to operators across the country.\n\n"
           "Note 2: Revenue Recognition\n\nWe recognize license fees over the contract term as service is provided.\n\n"
           "Note 2: Revenue Recognition (Continued)\n\nFees are explained further in Note 2 above for all periods.\n")
    g = build_docgraph(txt, "src_x_orig")
    secs = [n.text for n in g.nodes.values() if n.type == "SECTION"]
    assert "1. BUSINESS" in secs and sum(1 for s in secs if s.startswith("Note 2")) == 1
    assert any(r == "about" and b == "A:REVENUE" for a, r, b in g.edges)
    assert any(r == "refers_to" for a, r, b in g.edges)


def test_real_10k_builds():
    sid, txt = original_source("data/recon/irvin_t1_v2", "case_irv_aaer3932")
    st = build_docgraph(txt, sid).stats()
    assert st["nodes"] > 1000 and {"contains", "next", "mentions", "same_number", "refers_to"} <= set(st["edge_types"])


# ---------------------------------------------------------------- graph-walking agents (offline, scripted fake model)
import json  # noqa: E402

from finaudit.recon.docgraph.build import seed_nodes  # noqa: E402
from finaudit.recon.docgraph.walk import GraphTools, _check_note, run_walk  # noqa: E402


def _maxwell():
    ex = next(json.loads(l) for l in open("data/recon/irvin_t1_v2/task_examples.jsonl") if "aaer3932" in l)
    sid, txt = original_source("data/recon/irvin_t1_v2", ex["case_id"])
    g = build_docgraph(txt, sid)
    return ex, g, seed_nodes(g, ex["inputs"])


def test_tools_search_traverse_read_and_layers():
    ex, g, seeds = _maxwell()
    t = GraphTools(g, seeds)
    assert "Item 7." in t.outline()
    hits = t.search("ultracapacitor revenue")
    assert hits and all(t.layer[h["id"]] is None for h in hits if h["id"] not in seeds)  # a search is a jump
    nb = t.traverse(seeds, ["same_number"])
    assert any(n["id"] == "T61.R5" for n in nb)
    r = t.read(["T61.R5"])
    assert "157,311" in r[0]["text"] and "T61.R5" in t.read_ids


def test_notes_are_checked_by_code():
    ex, g, seeds = _maxwell()
    t = GraphTools(g, seeds)
    assert _check_note({"fact": "Total revenue was 157,311", "ids": ["T61.R5"]}, t) == "T61.R5 was not read before citing"
    t.read(["T61.R5"])
    assert _check_note({"fact": "Total revenue was 157,311", "ids": ["T61.R5"]}, t) is None
    assert "not in the cited text" in _check_note({"fact": "Total revenue was 999,999", "ids": ["T61.R5"]}, t)
    assert _check_note({"fact": "x", "ids": ["NOPE"]}, t) == "NOPE does not exist"
    assert _check_note({"fact": "T61.R5 (cited from P186) shows 157,311", "ids": ["T61.R5"]}, t) is None  # IDs are not numbers


def test_full_walk_with_a_scripted_model():
    ex, g, seeds = _maxwell()
    assert seeds == ["P193"]
    script = {
        "planner": [json.dumps({"understanding": "u", "subquestions": [{"id": "Q1", "q": "total revenue", "start": ["P193"]}]})],
        "explorer": [json.dumps({"thought": "follow the number", "action": "traverse", "args": {"ids": ["P193"], "edges": ["same_number"]}}),
                     json.dumps({"thought": "read the row", "action": "read", "args": {"ids": ["T61.R5"]}}),
                     json.dumps({"thought": "save it", "action": "note", "args": {"fact": "2011 total revenue 157,311", "ids": ["T61.R5"]}}),
                     json.dumps({"thought": "bad number", "action": "note", "args": {"fact": "revenue 123,456", "ids": ["T61.R5"]}}),
                     json.dumps({"thought": "done", "action": "finish", "args": {"answer": "157,311", "ids": ["T61.R5"]}}),
                     json.dumps({"thought": "check", "action": "finish", "args": {"answer": "nothing more", "ids": []}})],
        "judge": [json.dumps({"attribution_correct": False, "reasoning": ["N1"], "explanation": "d", "confidence": 0.6, "replies": []}),
                  json.dumps({"attribution_correct": True, "reasoning": ["N1"], "explanation": "f", "confidence": 0.7,
                              "replies": [{"challenge": "C1", "verdict": "accept", "why": "y"}]})],
        "critic": [json.dumps({"challenges": [{"text": "still the main driver", "subq": "ultracapacitor share", "start": ["P193"]}]})],
    }
    calls = []

    def ask(role, prompt):
        calls.append(role)
        return script[role].pop(0)

    out = run_walk("task1", ex["inputs"], g, seeds, ask)
    assert [n["fact"] for n in out["notebook"]][:2] == ["2011 total revenue 157,311", "[Q1 answer] 157,311"]
    assert out["dropped_notes"] and "not in the cited text" in out["dropped_notes"][0]["why"]
    assert out["layers"]["T61.R5"] == 1  # reached by an edge from a layer-0 node
    assert out["challenges"][0]["id"] == "C1" and out["final"]["attribution_correct"] is True
    assert calls[0] == "planner" and calls.count("judge") == 2 and calls.count("critic") == 1


def test_input_filing_from_evidence_refuses_restated_sources():
    from finaudit.recon.docgraph.build import input_source_for
    rows = {json.loads(l)["example_id"]: json.loads(l) for l in open("data/recon/reviewed_v1/task_examples.jsonl")}
    sid, _ = input_source_for("data/recon/reviewed_v1", rows["ex_case_sncr_aaer4302_t2"])
    assert sid == "src_case_sncr_aaer4302_orig10k"  # the SEC order also carries input evidence; it is skipped
    with pytest.raises(FileNotFoundError):  # input quoted from the restated 10-K only: refused
        input_source_for("data/recon/reviewed_v1", rows["ex_case_sncr_aaer4302_t2_ctrl"])
    with pytest.raises(ValueError):
        build_docgraph("text", "src_case_sncr_aaer4302_rest10k", input_source=True)


def test_minus_sign_values_are_negative():
    g = build_docgraph("ITEM 8. FINANCIAL STATEMENTS\n\n(in thousands)\nNet cash from operations | -15,000 | (4,000) | 7,000\n", "src_x_orig")
    row = next(n for n in g.nodes.values() if n.type == "ROW" and n.data.get("label", "").startswith("Net cash"))
    assert row.data["values"] == [-15000.0, -4000.0, 7000.0]
