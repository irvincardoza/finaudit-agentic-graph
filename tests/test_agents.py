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


# ------------------------------------------------------------------------------------------------ fixes (all off by default)
def _scripted_walk(toy_graph, fixes, follow_up_steps, final_verdict=True, explorer_steps=None):
    """The scripted full walk with chosen fixes; returns (output, prompts by role)."""
    seeds = seed_nodes(toy_graph, Q)
    row = GraphTools(toy_graph, seeds).traverse(seeds, ["same_number"])[0]["id"]
    step = lambda **k: json.dumps(k)
    script = {
        "planner": [json.dumps({"understanding": "u", "subquestions": [{"id": "Q1", "q": "total revenue", "start": seeds}]})],
        "explorer": (explorer_steps(seeds, row) if explorer_steps else
                     [step(thought="follow", action="traverse", args={"ids": seeds, "edges": ["same_number"]}),
                      step(thought="read", action="read", args={"ids": [row]}),
                      step(thought="done", action="finish", args={"answer": "620,000", "ids": [row]})]) + follow_up_steps(row),
        "judge": [json.dumps({"attribution_correct": False, "reasoning": ["N1"], "explanation": "d", "confidence": 0.6, "replies": []}),
                  json.dumps({"attribution_correct": final_verdict, "reasoning": ["N1"], "explanation": "f", "confidence": 0.7,
                              "replies": [{"challenge": "C1", "verdict": "accept", "why": "y"}]})],
        "critic": [json.dumps({"challenges": [{"text": "still the main driver", "subq": "customers", "start": seeds}]})],
    }
    prompts = {}

    def ask(role, prompt):
        prompts.setdefault(role, []).append(prompt)
        return script[role].pop(0)

    return run_walk("task1", Q, toy_graph, seeds, ask, fixes=frozenset(fixes)), prompts, row


def _nothing_found(row):
    return [json.dumps({"thought": "x", "action": "finish", "args": {"answer": "nothing more", "ids": []}})]


def test_unknown_fix_is_refused(toy_graph):
    import pytest
    seeds = seed_nodes(toy_graph, Q)
    with pytest.raises(ValueError, match="unknown fix"):
        run_walk("task1", Q, toy_graph, seeds, lambda r, p: "{}", fixes={"no_such_fix"})


def test_filing_context_and_absence_rule_reach_the_right_prompts(toy_graph):
    from finaudit.agents.walk import ABSENCE_RULE, FILING_CONTEXT
    out, prompts, _ = _scripted_walk(toy_graph, {"filing_context", "absence_rule"}, _nothing_found)
    ctx, absn = FILING_CONTEXT["task1"], ABSENCE_RULE["task1"]
    assert ctx in prompts["planner"][0] and ctx in prompts["critic"][0] and all(ctx in p for p in prompts["explorer"])
    assert all(absn in p for p in prompts["judge"]) and ctx not in prompts["judge"][0]
    assert out["fixes"] == ["absence_rule", "filing_context"]
    off, prompts_off, _ = _scripted_walk(toy_graph, set(), _nothing_found)
    assert "FILING CONTEXT" not in json.dumps(prompts_off) and absn not in json.dumps(prompts_off) and "fixes" not in off


def test_forced_finish_recovers_an_explorer_that_ran_out_of_steps(toy_graph):
    from finaudit.agents.walk import MAX_STEPS, _explore
    seeds = seed_nodes(toy_graph, Q)
    row = GraphTools(toy_graph, seeds).traverse(seeds, ["same_number"])[0]["id"]
    steps = [json.dumps({"thought": "read", "action": "read", "args": {"ids": [row]}})] + \
            [json.dumps({"thought": "look", "action": "search", "args": {"query": "revenue"}})] * (MAX_STEPS - 1)
    wrap = json.dumps({"answer": "revenue was 620,000", "ids": [row]})
    for forced in (False, True):
        script, calls, nb = list(steps) + [wrap], [], []
        t = GraphTools(toy_graph, seeds)
        res = _explore({"id": "Q1", "q": "total revenue", "start": seeds}, "question", t,
                       lambda role, p: (calls.append(p), script.pop(0))[1], MAX_STEPS, nb, "explorer_Q1", forced_finish=forced)
        if not forced:   # as first published: the reading is lost
            assert res["answer"] is None and nb == [] and len(calls) == MAX_STEPS
        else:
            assert len(calls) == MAX_STEPS + 1 and "no steps left" in calls[-1]
            assert res["answer"]["text"] == "revenue was 620,000" and res["steps"][-1]["forced"] is True
            assert nb and nb[0]["fact"].startswith("[Q1 answer]") and nb[0]["ids"] == [row]
    # a wrap-up that cites a node it never read is not saved (same code check as any answer)
    script, nb = [json.dumps({"thought": "look", "action": "search", "args": {"query": "revenue"}})] * MAX_STEPS + \
                 [json.dumps({"answer": "x", "ids": ["T999.R1"]})], []
    res = _explore({"id": "Q2", "q": "q"}, "question", GraphTools(toy_graph, seeds), lambda r, p: script.pop(0),
                   MAX_STEPS, nb, "explorer_Q2", forced_finish=True)
    assert nb == [] and res["steps"][-1]["dropped_note"]["why"]
    # an unparseable wrap-up is recorded, never dropped silently
    script = [json.dumps({"thought": "look", "action": "search", "args": {"query": "revenue"}})] * MAX_STEPS + ["not json"]
    res = _explore({"id": "Q3", "q": "q"}, "question", GraphTools(toy_graph, seeds), lambda r, p: script.pop(0),
                   MAX_STEPS, [], "explorer_Q3", forced_finish=True)
    assert res["answer"] is None and res["steps"][-1]["error"] == "unparseable reply"


def test_gated_critic_keeps_the_draft_unless_a_new_fact_was_found(toy_graph):
    # the critic's follow-up finds nothing new and the judge flips: as first published the flip stands, with the gate it does not
    out, prompts, _ = _scripted_walk(toy_graph, set(), _nothing_found)
    assert out["final"]["attribution_correct"] is True and "critic_gate" not in out
    out, prompts, _ = _scripted_walk(toy_graph, {"gated_critic"}, _nothing_found)
    assert out["final"]["attribution_correct"] is False
    assert out["critic_gate"] == {"new_facts": 0, "judge_changed_answer": True, "kept_draft": True}
    assert "Keep your draft answer unless a fact added after the draft (from N2 on)" in prompts["judge"][1]
    assert out["final"]["replies"][0]["challenge"] == "C1"   # the judge's replies to the critic are kept

    # the follow-up explorer saves a new checked fact: the judge's change is accepted
    def found(row):
        return [json.dumps({"thought": "read", "action": "read", "args": {"ids": [row]}}),
                json.dumps({"thought": "save", "action": "note", "args": {"fact": "revenue 620,000", "ids": [row]}}),
                json.dumps({"thought": "done", "action": "finish", "args": {"answer": "see N2", "ids": []}})]
    out, _, _ = _scripted_walk(toy_graph, {"gated_critic"}, found)
    assert out["final"]["attribution_correct"] is True
    assert out["critic_gate"] == {"new_facts": 1, "judge_changed_answer": True, "kept_draft": False}


def test_bm25_search_ranks_and_ignores_quotes(toy_graph):
    import pytest
    from finaudit.baselines import bm25_top
    seeds = seed_nodes(toy_graph, Q)
    t = GraphTools(toy_graph, seeds, search="bm25")
    hits = t.search('"receivables" "payment terms"')
    assert hits and [h["id"] for h in hits] == bm25_top(toy_graph, "receivables payment terms", 6)
    assert all(t.layer[h["id"]] is None for h in hits)   # still a jump
    assert t.search("") == [] and GraphTools(toy_graph, seeds).search("receivables payment terms")   # default unchanged
    with pytest.raises(ValueError):
        GraphTools(toy_graph, seeds, search="dense")
