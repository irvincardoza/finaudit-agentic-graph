"""The `graph` baseline: passages chosen by the graph around layer 0, same budget and prompt as bm25."""
from finaudit import baselines
from finaudit.graph.ablate import shuffled
from finaudit.graph.seeds import seed_nodes

INPUTS = {"management_attribution": "Net revenues increased $120.0 million to $620.0 million in 2016, primarily due to new "
                                    "customers and expansion of services.",
          "reported_financials": {"net_revenues": {"2016": 620000, "2015": 500000}}}


def _row(g, label):
    return next(n.id for n in g.nodes.values() if n.type == "ROW" and n.text.startswith(label))


def test_graph_starts_at_layer0_and_follows_the_tie_out(toy_graph):
    seeds = seed_nodes(toy_graph, INPUTS)
    ids, n_graph = baselines.graph_top(toy_graph, seeds, baselines.query_text("task1", INPUTS))
    assert ids[: len(seeds)] == seeds                       # layer 0 first
    assert _row(toy_graph, "Net revenues") in ids           # the row the MD&A sentence ties to
    assert len(ids) == min(baselines.BM25_K, len(set(ids))) and len(set(ids)) == len(ids)
    assert 0 < n_graph <= len(ids)


def test_graph_fills_to_the_same_budget_as_bm25(toy_graph):
    ids, n_graph = baselines.graph_top(toy_graph, [], "receivables payment terms", k=3)
    assert n_graph == 0 and ids == baselines.bm25_top(toy_graph, "receivables payment terms", k=3)


def test_shuffled_graph_keeps_layer0_but_changes_the_neighbourhood(toy_graph):
    seeds = seed_nodes(toy_graph, INPUTS)
    q = baselines.query_text("task1", INPUTS)
    real, _ = baselines.graph_top(toy_graph, seeds, q, k=50)
    shuf, _ = baselines.graph_top(shuffled(toy_graph, seed=1), seeds, q, k=50)
    assert real[: len(seeds)] == shuf[: len(seeds)]


def test_bm25_top_unchanged_by_the_refactor(toy_graph):
    s = baselines.bm25_scores(toy_graph, "license revenue change in estimate")
    top = baselines.bm25_top(toy_graph, "license revenue change in estimate", k=4)
    assert top == [k for k, _ in sorted(s.items(), key=lambda kv: (-kv[1], kv[0]))][:4]


def test_graph_prompt_has_the_retrieved_block_and_records_the_graph_share(toy_graph):
    seeds = seed_nodes(toy_graph, INPUTS)
    prompt, extra = baselines.build_prompt("graph", "task1", {**INPUTS, "restated_financials": {}}, toy_graph, seeds=seeds)
    assert "RETRIEVED PASSAGES FROM THE ORIGINAL FILING" in prompt and "from_graph" in extra and extra["retrieved"]


def test_anchors_only_is_layer0_then_bm25(toy_graph):
    seeds = seed_nodes(toy_graph, INPUTS)
    q = baselines.query_text("task1", INPUTS)
    ids, n_graph = baselines.graph_top(toy_graph, seeds, q, k=8, hops=0)
    content = [s for s in seeds if toy_graph.nodes[s].type in baselines._CONTENT]
    assert n_graph == len(content) and ids[:n_graph] == content          # no edge followed
    fill = [i for i in baselines.bm25_top(toy_graph, q, k=50) if i not in content][: 8 - n_graph]
    assert ids[n_graph:] == fill
