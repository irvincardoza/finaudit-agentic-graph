import pytest

from finaudit.data import graph_source, input_source_for, load_examples
from finaudit.graph.build import DocGraph, build_docgraph
from finaudit.graph.seeds import seed_nodes


def test_only_the_original_filing_can_become_a_graph():
    for bad in ("src_x_rest10k", "src_x_order", "src_x_8k", "src_x_companyfacts", "src_x_aaer", "plain"):
        with pytest.raises(ValueError):
            build_docgraph("text", bad)


def test_toy_graph_structure(toy_graph):
    g = toy_graph
    types = {n.type for n in g.nodes.values()}
    assert {"FILING", "SECTION", "PARAGRAPH", "TABLE", "ROW", "ACCOUNT"} <= types
    rows = {n.data["label"]: n for n in g.nodes.values() if n.type == "ROW"}
    assert rows["Net revenues"].data["values"] == [620000.0, 500000.0] and rows["Net revenues"].data["unit"] == 1000.0
    assert any(r == "same_number" for _, r, _ in g.edges)  # "$620.0 million" in the MD&A matches the Net revenues row
    assert any(r == "next" for _, r, _ in g.edges)
    assert [n.text for n in g.nodes.values() if n.type == "SECTION" and n.data.get("note")] == ["1. BUSINESS", "2. Revenue Recognition"]


def test_same_number_needs_the_row_to_be_about_the_sentence():
    txt = ("ITEM 7. MANAGEMENT'S DISCUSSION AND ANALYSIS\n\n"
           "Research and development expense was $17.7 million in 2011, up from the prior year because of new hiring.\n\n"
           "(in thousands)\nMicroelectronic products | 17,673 | 16,000\nResearch and development | 17,701 | 15,000\n")
    g = build_docgraph(txt, "x_orig")
    assert {g.nodes[b].data["label"] for a, r, b in g.edges if r == "same_number"} == {"Research and development"}


def test_json_round_trip(toy_graph):
    g2 = DocGraph.from_json(toy_graph.to_json())
    assert g2.stats() == toy_graph.stats()


def test_seed_nodes_find_the_input_paragraph(toy_graph):
    seeds = seed_nodes(toy_graph, {"passage": "Net revenues increased $120.0 million to $620.0 million in 2016, primarily due to new customers"})
    assert len(seeds) == 1 and toy_graph.nodes[seeds[0]].type == "PARAGRAPH"


# ---- real data (the auditor's reviewed filings shipped in data/)
def test_reviewed_filings_build_and_controls_from_restated_filings_are_refused():
    ex = {e["example_id"]: e for e in load_examples(task="task2")}
    sid, txt = input_source_for("data/task2", ex["ex_case_sncr_aaer4302_t2"])
    assert sid == "src_case_sncr_aaer4302_orig10k"  # the SEC order also carries input evidence: skipped
    g = build_docgraph(txt, sid, input_source=True)
    assert g.stats()["nodes"] > 1500 and seed_nodes(g, ex["ex_case_sncr_aaer4302_t2"]["inputs"])
    with pytest.raises((FileNotFoundError, ValueError)):
        graph_source("data/task2", ex["ex_case_sncr_aaer4302_t2_ctrl"])  # quoted from the restated 10-K


def test_dataset_counts():
    from finaudit.data import load_dataset
    assert tuple(len(load_dataset("reviewed_v1", t)) for t in ("task1", "task2", "task3")) == (4, 10, 99)
    assert tuple(len(load_examples(task=t)) for t in ("task1", "task2", "task3")) == (100, 68, 129)  # + Irvin's 30 + batch 4
    assert tuple(len(load_dataset("irvin_t1", t)) for t in ("task1", "task2", "task3")) == (30, 0, 0)
    assert len(load_dataset("task1_all", "task1")) == 50 and len(load_dataset("all223", "task1")) == 20
    assert len(load_dataset("sourced_batch4", "task1")) == 50 and len(load_dataset("task1_100", "task1")) == 100


def test_batch4_original_filings_and_guard():
    from finaudit.data import gold_source, load_dataset
    rows = load_dataset("sourced_batch4", "task1")
    assert all(gold_source(r) == "auditor_sourced_b4" and r["gold_label"] == r["proposed_label"] for r in rows)
    import json
    restating = {json.loads(l)["source_id"] for l in open("data/task1/sources.jsonl")
                 if json.loads(l).get("extra", {}).get("form_description") == "restating filing"}
    refused, ok = [], 0
    for r in rows:
        try:
            sid, txt = graph_source(None, r)
            ok += 1
            assert sid not in restating and txt
        except ValueError:
            refused.append(r["example_id"])
    # original filings that also restated EARLIER years say so in their description; the guard skips them
    assert ok == 47 and sorted(x.split("_nt1_")[1] for x in refused) == [
        "weatherford_2010_tax_reorganization_boundary", "weatherford_2011_tax_provision", "xerox_2000_revenue_boundary"]
