import json

import pytest

from finaudit import runner
from finaudit.cli import main
from finaudit.llm import CostCapReached, ScriptedClient, make_client
from finaudit.viz.html3d import graph_payload, write_html3d
from finaudit.viz.mermaid import neighborhood_mermaid


def test_html3d_is_self_contained_and_limited(toy_graph, tmp_path):
    out = tmp_path / "g.html"
    info = write_html3d(toy_graph, out, max_nodes=30, highlight={"P1": 0})
    html = out.read_text()
    assert "3d-force-graph" in html and '"id": "P1"' in html and info["nodes_shown"] <= 40
    p = graph_payload(toy_graph, 10)
    ids = {n["id"] for n in p["nodes"]}
    assert all(l["source"] in ids and l["target"] in ids for l in p["links"])


def test_mermaid(toy_graph):
    m = neighborhood_mermaid(toy_graph, "P1", 1)
    assert m.startswith("flowchart LR") and "-->" in m
    with pytest.raises(KeyError):
        neighborhood_mermaid(toy_graph, "NOPE")


def test_cost_cap_and_cache(tmp_path):
    from finaudit.llm import Client

    class Fake(Client):
        def _call(self, cfg, prompt):
            return "ok", 1_000_000, 0
    models = {"judge": {"model": "m", "prompt_per_mtok": 1.0, "completion_per_mtok": 1.0}}
    c = Fake(models, 1.5, str(tmp_path))
    c.ask("judge", "a")
    assert abs(c.spent - 1.0) < 1e-9
    with pytest.raises(CostCapReached):
        c.ask("judge", "b")


def test_free_plan_makes_no_calls_and_live_needs_the_plan_id(capsys):
    assert main(["run", "task3", "--examples", "ex_case_sncr_aaer4302_t3"]) == 0
    out = capsys.readouterr().out
    assert "PLAN ID:" in out and "free plan only" in out
    with pytest.raises(SystemExit):
        main(["run", "task3", "--examples", "ex_case_sncr_aaer4302_t3", "--live", "--confirm-plan", "wrong"])


def test_task3_and_skips_with_scripted_model(tmp_path):
    from finaudit.data import load_examples
    c = ScriptedClient(lambda role, p: '{"fraud_category": "REVENUE_TIMING", "explanation": "e"}')
    r = runner.run_task("task3", load_examples(task="task3")[:3], c, tmp_path)
    assert len(r["records"]) == 3 and "task3 run" in r["summary"]
    c2 = ScriptedClient(lambda role, p: "not json")
    ex = [e for e in load_examples(task="task2") if e["example_id"].endswith("t2_ctrl")][:1]
    r2 = runner.run_task("task2", ex, c2, tmp_path / "t2")
    assert r2["skipped"] and not r2["records"]  # restated-filing control: skipped with a reason, never silently dropped


def test_demo_runs_offline(tmp_path, capsys):
    assert main(["demo", "--out", str(tmp_path / "g.html")]) == 0
    assert (tmp_path / "g.html").exists() and "[4/4]" in capsys.readouterr().out


def test_help_renders_for_every_command(capsys):
    for cmd in (None, "data", "demo", "app", "graph", "run", "report", "redflags", "query", "ask", "questions"):
        with pytest.raises(SystemExit) as e:
            main(([cmd] if cmd else []) + ["--help"])
        assert e.value.code == 0


def test_web_app_builds_with_flags_rows_and_links(toy_graph, tmp_path):
    from finaudit.web.build_app import app_data, write_app
    d = app_data(toy_graph, "Toy company")
    assert d["flags"] and any(f["kind"] == "numeric" for f in d["flags"]) and d["rows"] and d["stats"]["nodes"] == len(toy_graph.nodes)
    assert all(n in d["texts"] for f in d["flags"] for n in f["nodes"])
    out = tmp_path / "app.html"
    info = write_app(toy_graph, out, "Toy company")
    html = out.read_text()
    assert "__DATA__" not in html and "Toy company" in html and info["flags"] == len(d["flags"])


def test_only_run_keeps_the_plan_and_checks_its_range(capsys):
    # --only-run K must not change the plan id (so its runK folder joins the other repeats) and must be in 1..runs
    assert main(["run", "task3", "--examples", "ex_case_sncr_aaer4302_t3", "--runs", "3"]) == 0
    full = capsys.readouterr().out
    assert main(["run", "task3", "--examples", "ex_case_sncr_aaer4302_t3", "--runs", "3", "--only-run", "2"]) == 0
    one = capsys.readouterr().out
    pid = lambda s: s.split("PLAN ID: ")[1].split()[0]
    assert pid(full) == pid(one)
    with pytest.raises(SystemExit):
        main(["run", "task3", "--examples", "ex_case_sncr_aaer4302_t3", "--runs", "3", "--only-run", "4"])


def test_fixes_change_the_plan_only_when_set(capsys):
    # no --fixes keeps the earlier plan id; --fixes gives a new one, is checked, and only applies to the walk
    ex = ["run", "task1", "--examples", "ex_case_sncr_aaer4302_t1", "--method", "walk"]
    pid = lambda s: s.split("PLAN ID: ")[1].split()[0]
    assert main(ex) == 0
    plain = capsys.readouterr().out
    assert main(ex + ["--fixes"]) == 0
    assert pid(capsys.readouterr().out) == pid(plain)
    assert main(ex + ["--fixes", "all"]) == 0
    out = capsys.readouterr().out
    assert pid(out) != pid(plain) and "with fixes absence_rule, bm25_search, filing_context, forced_finish, gated_critic" in out
    assert main(ex + ["--fixes", "forced_finish"]) == 0
    assert pid(capsys.readouterr().out) not in (pid(plain), pid(out))
    for bad in (["--fixes", "nope"], ["--method", "bm25", "--fixes", "all"]):
        with pytest.raises(SystemExit):
            main(ex[:4] + bad if bad[0] == "--method" else ex + bad)
