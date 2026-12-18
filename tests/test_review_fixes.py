"""Regression tests for the issues an outside review found in the code (one test per issue)."""
import hashlib
import json
import math
import re
import sys
import tomllib
from collections import Counter
from pathlib import Path

import pytest

from finaudit import baselines, dense, report, runner
from finaudit.agents.tools import GraphTools
from finaudit.agents.walk import ABLATIONS, run_walk
from finaudit.data import TASK_DIRS, graph_source, input_source_for, load_dataset, load_examples
from finaudit.graph import build as B
from finaudit.graph.ablate import shuffled, without
from finaudit.graph.build import build_docgraph
from finaudit.graph.seeds import seed_nodes
from finaudit.llm import Client, ScriptedClient, make_client
from finaudit.query.agent import _check
from finaudit.query.tools import QueryTools
from finaudit.redflags.localize import localize
from finaudit.redflags.score import reviewed_filings
from finaudit.redflags.tables import core_label, find_row
from finaudit.verify import source_numbers, unsupported_number

BIG = """ITEM 7. MANAGEMENT'S DISCUSSION AND ANALYSIS

Net sales were $26.3 billion in the latest year, a small decline from the year before.

(in millions)
Year Ended December 31, | 2017 | 2016
Net sales | 26,232 | 26,487
"""


# --- same_number: the tolerance is 0.6% of the amount, so large amounts must reach buckets far from their own -------------
def test_same_number_matches_large_amounts_within_tolerance():
    g = build_docgraph(BIG, "big_orig")
    assert any(rel == "same_number" for _, rel, _ in g.edges)  # $26.3 billion vs 26,232 million: 0.26% apart, 680 buckets away


def test_significant_digits_count_decimal_zeros_but_not_trailing_zeros_of_whole_numbers():
    assert B._sig_digits("100.00") == 5 and B._sig_digits("120,000") == 2 and B._sig_digits("1,234.5") == 5 and B._sig_digits("0.05") == 1


def test_short_words_like_tax_and_fee_are_content_words():
    assert {"tax", "fee"} <= B._content("Tax fee")
    assert "the" not in B._content("the and for")


# --- leakage guard: no silent pairing of a restated-filing passage with the original --------------------------------------
def test_restated_filing_control_is_refused_not_paired_with_the_original():
    ex = next(e for e in load_examples(task="task2", reviewed_only=False) if e["example_id"].endswith("sncr_aaer4302_t2_ctrl"))
    with pytest.raises(ValueError, match="forbidden"):
        input_source_for(TASK_DIRS["task2"], ex)
    with pytest.raises(ValueError, match="forbidden"):
        graph_source(None, ex)  # used to fall back to the original filing (and only failed by a file-name accident)


def test_builder_refuses_forbidden_source_ids():
    for sid in ("x_rest10k", "x_amend10ka", "x_aaer", "x_companyfacts", "x_8k"):
        with pytest.raises(ValueError):
            build_docgraph(BIG, sid, input_source=True)


# --- traverse from an outline node ---------------------------------------------------------------------------------
def test_traverse_enters_sections_and_tables_through_their_children(toy_graph):
    t = GraphTools(toy_graph, [])
    sec = next(n.id for n in toy_graph.nodes.values() if n.type == "SECTION" and any(
        r == "contains" and d == "out" and toy_graph.nodes[o].type == "PARAGRAPH" for r, o, d in toy_graph.neighbors(n.id)))
    out = t.traverse([sec])
    assert out and all(r["how"].startswith("section start") for r in out)
    tbl = next(n.id for n in toy_graph.nodes.values() if n.type == "TABLE")
    assert any(r["how"].startswith("table row") for r in t.traverse([tbl]))
    assert t.traverse([sec], ["same_number"]) == []  # the edge filter still applies


# --- cache, spend and temperature ----------------------------------------------------------------------------------
class _Fake(Client):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.live_calls = 0

    def _call(self, cfg, prompt):
        self.live_calls += 1
        return f"reply {self.live_calls}", 1_000_000, 0


MODELS = {"judge": {"model": "m", "prompt_per_mtok": 1.0, "completion_per_mtok": 1.0}}


def test_cache_replays_are_free_and_salts_make_repeats_independent(tmp_path):
    a = _Fake(MODELS, 1.5, str(tmp_path), cache_salt="run1")
    assert a.ask("judge", "p") == "reply 1"
    assert a.ask("judge", "p") == "reply 1" and a.live_calls == 1          # same salt: replayed, not re-sampled
    assert abs(a.spent - 1.0) < 1e-9 and abs(a.replayed - 1.0) < 1e-9      # the replay is not charged against the cap
    a.ask("judge", "p")                                                    # a third replay must not trip the 1.5 cap
    b = _Fake(MODELS, 1.5, str(tmp_path), cache_salt="run2")
    assert b.ask("judge", "p") == "reply 1" and b.live_calls == 1          # new salt: a real call (counter restarts per object)
    assert abs(b.spent - 1.0) < 1e-9
    c = _Fake(MODELS, 5.0, str(tmp_path), cache_salt="run2", use_cache=False)
    c.ask("judge", "p"); c.ask("judge", "p")
    assert c.live_calls == 2                                                # cache off: every call is live


def test_temperature_is_sent_when_configured(monkeypatch):
    seen = {}
    monkeypatch.setattr("finaudit.llm._post", lambda url, headers, body, **k: seen.update(body) or
                        {"content": [{"text": "x"}], "usage": {"input_tokens": 1, "output_tokens": 1}})
    monkeypatch.setenv("ANTHROPIC_API_KEY", "k")
    cfg = {"run": {"provider": "anthropic", "max_cost_usd": 1.0, "temperature": 0.0},
           "models": {"judge": {"model": "m", "prompt_per_mtok": 1, "completion_per_mtok": 1}}}
    make_client(cfg, None).ask("judge", "hi")
    assert seen["temperature"] == 0.0
    seen.clear()
    make_client(cfg, None, temperature=0.7).ask("judge", "hi")
    assert seen["temperature"] == 0.7
    del cfg["run"]["temperature"]
    seen.clear()
    make_client(cfg, None).ask("judge", "hi")
    assert "temperature" not in seen                                        # not configured: provider default


# --- walk: no pointless second judge call, ablations ----------------------------------------------------------------
Q = {"reported_financials": {}, "restated_financials": {}, "management_attribution": "Net revenues increased $120.0 million to $620.0 million in 2016."}


def _script():
    def ask(role, prompt):
        ask.calls.append(role)
        return {"planner": json.dumps({"subquestions": []}),
                "explorer": json.dumps({"thought": "t", "action": "finish", "args": {"answer": "none", "ids": []}}),
                "judge": json.dumps({"attribution_correct": True, "reasoning": [], "explanation": "e", "confidence": 0.8, "replies": []}),
                "critic": json.dumps({"challenges": []})}[role]
    ask.calls = []
    return ask


def test_no_challenge_means_one_judge_call(toy_graph):
    ask = _script()
    out = run_walk("task1", Q, toy_graph, seed_nodes(toy_graph, Q), ask)
    assert ask.calls.count("judge") == 1 and out["judge_calls"] == 1 and out["final"]["attribution_correct"] is True


def test_ablations_switch_off_their_part(toy_graph):
    seeds = seed_nodes(toy_graph, Q)
    ask = _script()
    run_walk("task1", Q, toy_graph, seeds, ask, {"no_planner", "no_critic"})
    assert "planner" not in ask.calls and "critic" not in ask.calls
    with pytest.raises(ValueError):
        run_walk("task1", Q, toy_graph, seeds, _script(), {"nonsense"})
    assert set(ABLATIONS) >= {"shuffle_edges", "no_same_number", "no_planner", "no_critic", "no_codecheck"}


def test_shuffled_graph_keeps_degrees_and_types_but_changes_pairs(toy_graph):
    real = reviewed_filings()
    g = next(iter(real.values()))
    s = shuffled(g, seed=1)
    deg = lambda gr, rel, k: Counter(e[k] for e in gr.edges if e[1] == rel)
    for rel in ("same_number", "mentions", "about", "refers_to"):
        assert deg(g, rel, 0) == deg(s, rel, 0) and deg(g, rel, 2) == deg(s, rel, 2)
    assert Counter(e[1] for e in g.edges) == Counter(e[1] for e in s.edges)
    assert set(g.edges) != set(s.edges)
    assert sorted(e for e in g.edges if e[1] in ("contains", "next")) == sorted(e for e in s.edges if e[1] in ("contains", "next"))
    assert not any(e[1] == "same_number" for e in without(g, ("same_number",)).edges)


# --- number checks ---------------------------------------------------------------------------------------------------
def test_number_check_matches_whole_numbers_decimals_scales_and_derived_arithmetic():
    src = source_numbers(["Revenue | 476,750 | 400,000", "Net income 12.5", "year 2016 2015"])
    ok = ["revenue was $476,750", "$476.8 million", "grew 19.2%", "12.5 percent", "P204 and 2 segments", "up 76,750"]
    for c in ok:
        assert unsupported_number(c, src) is None, c
    bad = ["revenue was $999,999", "it grew 45%", "$4.5 million", "net income 12.6", "$1,000,000"]  # the last is 2016 - 2015 scaled: years are labels
    for c in bad:
        assert unsupported_number(c, src) is not None, c
    assert unsupported_number("it was 476", source_numbers(["Revenue 4760"])) == "476"  # a substring of another number is not a match


def test_triage_reason_may_cite_node_ids_with_three_digits(toy_graph):
    def triage(role, prompt):
        return '{"ranked": [{"flag": "F1", "reason": "See P390 and T116.R5 for the receivables"}]}'
    out = localize(toy_graph, 5, triage)
    assert out["flags"][0]["reason"].startswith("See P390") and not out["dropped_triage"]


def test_task5_answer_with_a_number_must_cite_the_rows_it_rests_on(toy_graph):
    t = QueryTools(toy_graph, [])
    hit = t.find_change(0.5, "up")[0]
    assert _check(f"{hit['id']} grew {hit['change_pct']}%", [hit["id"]], t) is None     # a computed percentage is allowed
    assert "no node is cited" in _check("revenue was 620,000", [], t)
    other = next(n.id for n in toy_graph.nodes.values() if n.type == "ROW" and n.id != hit["id"])
    t.read([other])
    assert "not in the cited nodes" in _check("revenue was 999,111", [hit["id"]], t)
    assert _check("the filing does not say", [], t) is None


# --- red-flag finder -------------------------------------------------------------------------------------------------
LONG = """ITEM 8. FINANCIAL STATEMENTS

(in thousands)
December 31, | 2016 | 2015
Accounts receivable, net of allowance for doubtful accounts of $1,756 and $3,029 at December 31, 2016 and 2015, respectively | 300,000 | 150,000
Allowance for doubtful accounts | 1,756 | 3,029
Unearned revenues | 20,000 | 30,000
Total assets | 900,000 | 700,000

Year Ended December 31, | 2016 | 2015
Customer services | 620,000 | 500,000
Cost of services provided | 400,000 | 300,000

(in thousands)
Year Ended December 31, | 2016 | 2015
Accounts receivable | (150,000) | (20,000)
Net cash provided by operating activities | 90,000 | 70,000
"""


def test_core_label_and_row_finder_handle_long_labels():
    assert core_label("Accounts receivable, net of allowance for doubtful accounts of $1,756 and $3,029 at December 31") == "Accounts receivable"
    assert core_label("Cost of services*") == "Cost of services" and core_label("Product cost (a)(c)") == "Product cost"
    g = build_docgraph(LONG, "long_orig")
    from finaudit.redflags import detectors as D
    ar = find_row(g, D.AR, D.AR_EXCLUDE)
    assert ar and g.nodes[ar].data["label"].startswith("Accounts receivable, net of allowance")
    assert find_row(g, D.DEF) and find_row(g, D.REV) and find_row(g, D.COST)
    assert g.nodes[ar].data["label"].startswith("Accounts receivable, net of")   # not the cash-flow line "Accounts receivable"


def test_one_filing_stored_under_two_source_ids_counts_once():
    filings = reviewed_filings()
    texts = {hash(g.to_json()["nodes"][0]["text"] + str(len(g.nodes)) + str(len(g.edges))) for g in filings.values()}
    assert len(filings) == len(texts) == 9      # Kraft Heinz FY2017 is in the data twice (as _orig10k and as x_khc_fy2017)


# --- baselines, methods, report ---------------------------------------------------------------------------------------
def test_bm25_finds_the_matching_paragraph(toy_graph):
    top = baselines.bm25_top(toy_graph, "company changed its method of accounting for license revenue")
    assert top and "license" in toy_graph.nodes[top[0]].text.lower()
    assert baselines.bm25_top(toy_graph, "zzzz qqqq") == []


def _fake_embedder(texts, is_query):
    """Bag of hashed words in 64 dimensions, unit length: similar words give similar vectors, with no model to download."""
    out = []
    for t in texts:
        v = [0.0] * 64
        for w in re.findall(r"[a-z]{3,}", t.lower()):
            v[int(hashlib.md5(w.encode()).hexdigest(), 16) % 64] += 1.0
        n = math.sqrt(sum(x * x for x in v)) or 1.0
        out.append([x / n for x in v])
    return out


def test_dense_finds_the_matching_paragraph_and_embeds_a_filing_once(toy_graph, tmp_path):
    calls = []

    def counting(texts, is_query):
        calls.append((len(texts), is_query))
        return _fake_embedder(texts, is_query)

    cfg = {"cache_dir": str(tmp_path)}
    top = dense.dense_top(toy_graph, "company changed its method of accounting for license revenue", counting, cfg=cfg)
    assert top and "license" in toy_graph.nodes[top[0]].text.lower()
    again = dense.dense_top(toy_graph, "company changed its method of accounting for license revenue", counting, cfg=cfg)
    assert again == top
    assert [c for c in calls if not c[1]] == [calls[0]]            # the filing's texts went to the model once; the second call read the file
    assert dense.dense_top(toy_graph, "   ", counting, cfg=cfg) == []
    assert len(dense.dense_top(toy_graph, "revenue", counting, k=2, cfg=cfg)) <= 2


def test_dense_cache_is_keyed_on_the_model_and_the_text(toy_graph, tmp_path):
    seen = []
    cfg = {"cache_dir": str(tmp_path), "model": "m1"}
    dense.filing_vectors(toy_graph, lambda t, q: seen.append(len(t)) or _fake_embedder(t, q), cfg)
    dense.filing_vectors(toy_graph, lambda t, q: seen.append(len(t)) or _fake_embedder(t, q), {**cfg, "model": "m2"})
    assert len(seen) == 2 and len(list(tmp_path.glob("*.f32"))) == 2


def test_dense_without_the_optional_package_says_how_to_install_it(monkeypatch):
    monkeypatch.setitem(sys.modules, "sentence_transformers", None)    # makes `import sentence_transformers` raise ImportError
    with pytest.raises(RuntimeError, match=r"pip install -e '\.\[dense\]'"):
        dense.get_embedder()


def test_dense_is_wired_into_the_cli_and_the_plan():
    assert "dense" in baselines.METHODS and "dense" in baselines.NEEDS_FILING
    cfg = tomllib.load(open(Path(__file__).parent.parent / "configs" / "default.toml", "rb"))
    assert cfg["dense"]["model"] == "Qwen/Qwen3-Embedding-0.6B" and cfg["dense"]["k"] == baselines.BM25_K
    assert runner.worst_case_usd(_CFG, "task2", 4, "dense") == runner.worst_case_usd(_CFG, "task2", 4, "bm25")


def test_every_method_runs_offline_and_writes_the_same_fields(tmp_path):
    ex = [e for e in load_examples(task="task2") if not e["example_id"].endswith("ctrl")][:3]
    reply = '{"is_misleading": true, "explanation": "e", "confidence": 0.7}'
    seen_prompts = {}
    for method in baselines.METHODS:
        c = ScriptedClient(lambda role, p, m=method: seen_prompts.setdefault(m, p) and (reply if role in ("judge", "") else
                           json.dumps({"subquestions": []}) if role == "planner" else
                           json.dumps({"thought": "t", "action": "finish", "args": {"answer": "n", "ids": []}}) if role == "explorer" else
                           json.dumps({"challenges": []})))
        r = runner.run_task("task2", ex, c, tmp_path / method, method=method, embedder=_fake_embedder,
                            dense_cfg={"cache_dir": str(tmp_path / "emb")})
        assert len(r["records"]) == 3, method
        assert all(rec["method"] == method and "latency_s" in rec and "pred" in rec for rec in r["records"])
    assert "Decision rule" not in seen_prompts["passage"] and "Judge it as an auditor" in seen_prompts["passage_rules"]
    assert "ORIGINAL FILING (full text)" in seen_prompts["whole"] and "RETRIEVED PASSAGES" in seen_prompts["bm25"]
    assert "RETRIEVED PASSAGES" in seen_prompts["dense"] and "Decision rule" not in seen_prompts["dense"]
    assert runner.worst_case_usd(json.loads(json.dumps(_CFG)), "task2", 4, "whole") > runner.worst_case_usd(_CFG, "task2", 4, "passage")


_CFG = {"models": {r: {"prompt_per_mtok": 4.0, "completion_per_mtok": 20.0} for r in ("planner", "explorer", "judge", "critic")}}


def test_task3_rules_are_used_by_passage_rules(tmp_path):
    ex = load_examples(task="task3")[:1]
    prompts = []
    c = ScriptedClient(lambda role, p: prompts.append(p) or '{"fraud_category": "REVENUE_TIMING"}')
    runner.run_task("task3", ex, c, tmp_path / "a", method="passage_rules")
    runner.run_task("task3", ex, c, tmp_path / "b", method="passage")
    assert "Decision rules for overlapping definitions" in prompts[0] and "Decision rules" not in prompts[1]


def test_report_compares_methods_pairwise(tmp_path):
    def write(name, preds):
        d = tmp_path / name
        d.mkdir()
        with open(d / "records.jsonl", "w") as f:
            for i, (g, p) in enumerate(preds):
                f.write(json.dumps({"example_id": f"e{i}", "case_id": f"case_{'ab'[i % 2]}_aaer1", "gold": g, "pred": p, "confidence": 0.9,
                                    "usage": {"judge": {"cost_usd": 0.01}}, "latency_s": 1.0}) + "\n")
        return str(d)
    gold = [True, False] * 6
    a = write("A", [(g, g) for g in gold])
    b = write("B", [(g, (not g) if i < 4 else g) for i, g in enumerate(gold)])
    text = report.report([a, b])
    assert "| A |" in text and "| B |" in text and "Holm p" in text and "only first right" in text
    d = report.compare(report.load_runs(a), report.load_runs(b))
    assert (d["first_better"], d["second_better"]) == (4, 0) and abs(d["p"] - 0.125) < 1e-12


def test_questions_include_lookups_that_do_not_use_the_agents_tool(toy_graph):
    from finaudit.query.questions import make_questions, score_answer
    qs = {q["kind"]: q for q in make_questions(toy_graph)}
    assert {"lookup_revenue", "lookup_total_assets", "margin_change"} <= set(qs)
    assert qs["lookup_revenue"]["gold_values"] == [620000 * 1000, 500000 * 1000]
    s = score_answer({"cited": qs["lookup_revenue"]["gold_ids"], "answer": "620,000 and 500,000", "valid": True},
                     qs["lookup_revenue"]["gold_ids"], qs["lookup_revenue"]["gold_values"])
    assert s["recall"] == 1.0 and s["values_stated"] == 1.0


# --- data quality ------------------------------------------------------------------------------------------------------
def test_quality_flags_match_the_data_and_can_be_skipped():
    import importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("auditq", Path(__file__).resolve().parents[1] / "scripts" / "audit_data_quality.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    rows = [json.loads(l) for d in TASK_DIRS.values() for l in open(d / "task_examples.jsonl")]
    found = mod.audit(rows)
    from finaudit.data import quality_flags
    reviewed = {r["example_id"] for r in rows if r.get("review_status") == "accepted"}
    assert found == {k: v for k, v in quality_flags().items() if k in reviewed}  # quality.json is up to date with the rule script
    assert sum("truncated" in v for v in found.values()) == 35 and "ex_case_rol_aaer4294_x_t2_ctrl_q1_2019" in found
    all3, clean3 = load_dataset("reviewed_v1", "task3"), load_dataset("reviewed_v1", "task3", skip_flagged=True)
    assert len(all3) == 99 and len(clean3) == 99 - sum(1 for e in all3 if e["example_id"] in found)
    assert not any(str(r.get("gold_explanation") or "").startswith("DRAFT:") for r in rows)
    assert mod.audit([{"task": "task3", "review_status": "accepted", "gold_label": "X", "example_id": "e",
                       "inputs": {"misconduct_description": "A full sentence. And then a cut"}}]) == {"e": ["truncated"]}


def test_anonymous_copy_is_clean_and_importable(tmp_path):
    import importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("anon", Path(__file__).resolve().parents[1] / "scripts" / "make_anonymous_copy.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    out = tmp_path / "anon"
    files = mod.copy(out)
    assert mod.scan(files, out) == []
    assert (out / "src" / "anonpkg" / "cli.py").exists() and not (out / "src" / "finaudit").exists()
    assert not any(f.name == ".env" for f in files)
