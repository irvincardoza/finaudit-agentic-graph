import json

from finaudit.query.agent import ask_filing
from finaudit.query.questions import make_questions, score_answer
from finaudit.query.tools import QueryTools


def test_find_change_only_compares_year_columns(toy_graph):
    t = QueryTools(toy_graph, [])
    up = {h["label"]: h for h in t.find_change(0.5, "up")}
    assert up["Accounts receivable, net"]["change_pct"] == 100.0 and up["Inventories"]["current"] == 80000 * 1000
    assert "Net revenues" not in up  # +24%
    down = [h["label"] for h in t.find_change(0.3, "down")]
    assert "Deferred revenues" in down
    assert all(h["id"] in t.read_ids for h in t.find_change(0.5, "up"))  # a returned row can be cited


def test_find_rows_and_label_filter(toy_graph):
    t = QueryTools(toy_graph, [])
    assert t.find_rows("total assets")[0]["current"] == 900000 * 1000
    assert [h["label"] for h in t.find_change(0.1, "either", label="inventories")] == ["Inventories"]


def _script(steps):
    it = iter(steps)
    return lambda role, prompt: json.dumps(next(it))


def test_ask_filing_valid_answer(toy_graph):
    row = QueryTools(toy_graph, []).find_change(0.5, "up")[0]["id"]
    r = ask_filing(toy_graph, "Which rows grew over 50%?", _script([
        {"thought": "use the change tool", "action": "find_change", "args": {"min_pct": 0.5, "direction": "up"}},
        {"thought": "answer", "action": "answer", "args": {"answer": f"{row} grew 100%", "ids": [row]}}]))
    assert r["valid"] and r["cited"] == [row] and len(r["steps"]) == 2


def test_ask_filing_rejects_unread_nodes_and_invented_numbers(toy_graph):
    r = ask_filing(toy_graph, "q", _script([{"thought": "t", "action": "answer", "args": {"answer": "x", "ids": ["P1"]}}]))
    assert not r["valid"] and "never read" in r["why"]
    r = ask_filing(toy_graph, "q", _script([
        {"thought": "t", "action": "find_rows", "args": {"label": "total assets"}},
        {"thought": "t", "action": "answer", "args": {"answer": "assets were 123,456,789", "ids": []}}]))
    assert not r["valid"] and "no node is cited" in r["why"]  # a numeric answer must cite the rows it rests on


def test_questions_and_scoring(toy_graph):
    qs = make_questions(toy_graph, per_kind=5)
    assert qs and qs[0]["gold_status"] == "computed_by_code_unverified"
    gold = qs[0]["gold_ids"]
    s = score_answer({"cited": gold[:1], "valid": True}, gold)
    assert s["precision"] == 1.0 and s["recall"] == round(1 / len(gold), 3)


def test_percentage_columns_do_not_shift_year_values():
    from finaudit.graph.build import build_docgraph
    from finaudit.redflags.tables import cur_prior
    g = build_docgraph("ITEM 7. MD&A\n\n(in thousands)\nYear Ended December 31, | 2016 | 2015 | Change\n"
                       "Net revenues | $ | 476,750 | 100 | % | $ | 428,117 | 100 | % | $ | 48,633 | 11 | %\n", "t_orig")
    row = next(n.id for n in g.nodes.values() if n.type == "ROW" and n.data["label"] == "Net revenues")
    assert cur_prior(g, row, strict=True) == (476750000.0, 428117000.0)
