import json

from finaudit.agents.tools import GraphTools
from finaudit.agents.walk import _check_note, run_walk
from finaudit.graph.seeds import seed_nodes

Q = {"management_attribution": "Net revenues increased $120.0 million to $620.0 million in 2016, primarily due to new customers and expansion of services.",
     "reported_financials": {"revenue": {"2016": 620}}, "restated_financials": {"revenue": {"2016": 560}}}


def test_tools_search_traverse_read_and_layers(toy_graph):
    seeds = seed_nodes(toy_graph, Q)
    t = GraphTools(toy_graph, seeds)
    assert "ITEM 7" in t.outline()
    hits = t.search("receivables payment terms")
    assert hits and all(t.layer[h["id"]] is None for h in hits)  # a search is a jump
    nb = t.traverse(seeds, ["same_number"])
    assert nb and t.layer[nb[0]["id"]] == 1  # reached by an edge from layer 0
    row = nb[0]["id"]
    assert "620,000" in t.read([row])[0]["text"] and row in t.read_ids


def test_notes_are_checked_by_code(toy_graph):
    seeds = seed_nodes(toy_graph, Q)
    t = GraphTools(toy_graph, seeds)
    row = t.traverse(seeds, ["same_number"])[0]["id"]
    note = {"fact": "Net revenues were 620,000", "ids": [row]}
    assert "not read" in _check_note(note, t)
    t.read([row])
    assert _check_note(note, t) is None
    assert "not in the cited text" in _check_note({"fact": "Net revenues were 999,999", "ids": [row]}, t)
    assert _check_note({"fact": "x", "ids": ["NOPE"]}, t) == "NOPE does not exist"
    assert _check_note({"fact": f"{row} shows 620,000", "ids": [row]}, t) is None  # node IDs are not numbers


def test_full_walk_with_a_scripted_model(toy_graph):
    seeds = seed_nodes(toy_graph, Q)
    row = GraphTools(toy_graph, seeds).traverse(seeds, ["same_number"])[0]["id"]
    step = lambda **k: json.dumps(k)
    script = {
        "planner": [json.dumps({"understanding": "u", "subquestions": [{"id": "Q1", "q": "total revenue", "start": seeds}]})],
        "explorer": [step(thought="follow", action="traverse", args={"ids": seeds, "edges": ["same_number"]}),
                     step(thought="read", action="read", args={"ids": [row]}),
                     step(thought="save", action="note", args={"fact": "revenue 620,000", "ids": [row]}),
                     step(thought="bad", action="note", args={"fact": "revenue 123,456", "ids": [row]}),
                     step(thought="done", action="finish", args={"answer": "620,000", "ids": [row]}),
                     step(thought="check", action="finish", args={"answer": "nothing more", "ids": []})],
        "judge": [json.dumps({"attribution_correct": False, "reasoning": ["N1"], "explanation": "d", "confidence": 0.6, "replies": []}),
                  json.dumps({"attribution_correct": True, "reasoning": ["N1"], "explanation": "f", "confidence": 0.7,
                              "replies": [{"challenge": "C1", "verdict": "accept", "why": "y"}]})],
        "critic": [json.dumps({"challenges": [{"text": "still the main driver", "subq": "customers", "start": seeds}]})],
    }
    calls = []

    def ask(role, prompt):
        calls.append(role)
        return script[role].pop(0)

    out = run_walk("task1", Q, toy_graph, seeds, ask)
    assert [n["fact"] for n in out["notebook"]][:2] == ["revenue 620,000", "[Q1 answer] 620,000"]
    assert out["dropped_notes"] and "not in the cited text" in out["dropped_notes"][0]["why"]
    assert out["layers"][row] == 1
    assert out["challenges"][0]["id"] == "C1" and out["final"]["attribution_correct"] is True
    assert calls[0] == "planner" and calls.count("judge") == 2 and calls.count("critic") == 1


def test_traverse_tolerates_malformed_edges(toy_graph):
    # a model once sent edges as a list of objects, which crashed a whole run: keep string names, else use every type
    seeds = seed_nodes(toy_graph, Q)
    t = GraphTools(toy_graph, seeds)
    assert t.traverse(seeds, "same_number") == t.traverse(seeds, ["same_number"])
    assert t.traverse(seeds, [{"type": "same_number"}]) == t.traverse(seeds, None)


def test_post_retries_a_cut_off_reply(monkeypatch):
    import http.client, time
    from finaudit import llm
    calls = []

    class Reply:
        def __enter__(self): return self
        def __exit__(self, *a): return False
        def read(self): return b'{"ok": 1}'

    def fake(req, timeout):
        calls.append(1)
        if len(calls) == 1:
            raise http.client.IncompleteRead(b"")
        return Reply()
    monkeypatch.setattr(llm.urllib.request, "urlopen", fake)
    monkeypatch.setattr(time, "sleep", lambda s: None)
    assert llm._post("https://example.invalid", {}, {}) == {"ok": 1} and len(calls) == 2
