"""Command line: `finaudit --help`. Every command that can cost money is free until you add --live --confirm-plan <ID>."""
from __future__ import annotations

import argparse
import json
import sys
import tomllib
from collections import Counter
from pathlib import Path
from typing import Any

from . import runner
from .data import DATASETS, graph_source, load_dataset, load_examples
from .graph.build import DocGraph, build_docgraph
from .llm import CostCapReached, make_client

DEFAULT_CFG = Path(__file__).resolve().parents[2] / "configs" / "default.toml"


def load_graph(arg: str) -> DocGraph:
    """`example:<id>` = the original filing behind a reviewed example; otherwise a path to a filing text file."""
    if arg.startswith("example:"):
        ex = next((e for e in load_examples(reviewed_only=False) if e["example_id"] == arg[8:]), None)
        if not ex:
            raise SystemExit(f"no example {arg[8:]!r} (see: finaudit data)")
        sid, txt = graph_source(None, ex)
        return build_docgraph(txt, sid, input_source=True)
    p = Path(arg)
    if not p.exists():
        raise SystemExit(f"{arg}: no such file. Pass a filing text file or example:<id>")
    # a file you pass is trusted to be the ORIGINAL filing; the leakage guard checks the id, so name restated files *_rest*
    return build_docgraph(p.read_text(errors="replace"), p.stem if p.stem.endswith(("_orig", "_filing")) else p.stem + "_orig")


def _cfg(path: str | None) -> dict[str, Any]:
    return tomllib.load(open(path or DEFAULT_CFG, "rb"))


def _live_gate(a, plan: str, worst: float, cap: float) -> bool:
    print(f"worst-case cost ${worst:.2f}; cap ${cap}\nPLAN ID: {plan}")
    if not a.live:
        print("free plan only. To spend money add:  --live --confirm-plan " + plan)
        return False
    if a.confirm_plan != plan:
        raise SystemExit(f"--confirm-plan must equal {plan}")
    return True


# ------------------------------------------------------------------------------------------------ commands
def cmd_data(a) -> None:
    from .data import gold_source, quality_flags
    bad = set(quality_flags())
    for task in ("task1", "task2", "task3"):
        rows = load_dataset(a.dataset, task)
        src = Counter(gold_source(r) for r in rows)
        print(f"{task}: {len(rows)} examples ({', '.join(f'{k} {v}' for k, v in sorted(src.items()))}), "
              f"{sum(r['example_id'] in bad for r in rows)} with a known input defect (quality.json)")
        if task != "task3" or a.all:
            for r in rows:
                print(f"   {r['example_id']}  gold={r['gold_label']}")


def cmd_graph(a) -> None:
    g = load_graph(a.file)
    st = g.stats()
    print(f"{g.source_id}: {st['nodes']} nodes, {st['edges']} edges")
    print("nodes:", ", ".join(f"{k} {v}" for k, v in sorted(st["node_types"].items(), key=lambda x: -x[1])))
    print("edges:", ", ".join(f"{k} {v}" for k, v in sorted(st["edge_types"].items(), key=lambda x: -x[1])))
    if a.json:
        Path(a.json).write_text(json.dumps(g.to_json()))
        print("wrote", a.json)
    if a.html:
        from .viz.html3d import write_html3d
        print("wrote", a.html, write_html3d(g, a.html, a.max_nodes))
    if a.mermaid:
        from .viz.mermaid import neighborhood_mermaid
        print(neighborhood_mermaid(g, a.mermaid, a.depth))


def cmd_run(a) -> None:
    from .agents.walk import ABLATIONS, FIXES
    from .baselines import METHODS
    cfg = _cfg(a.config)
    if a.temperature is not None:
        cfg["run"]["temperature"] = a.temperature
    method = "passage" if a.task == "task3" and a.method == "walk" else a.method
    ablate = sorted(set(a.ablate or []))
    bad = [x for x in ablate if x not in ABLATIONS]
    if bad or (ablate and method not in ("walk", "react")):
        raise SystemExit(f"--ablate takes {', '.join(ABLATIONS)} and only applies to --method walk or react")
    fixes = sorted(set(FIXES) if "all" in (a.fixes or []) else set(a.fixes or []))
    bad = [x for x in fixes if x not in FIXES]
    if bad or (fixes and method != "walk"):
        raise SystemExit(f"--fixes takes all or any of {', '.join(FIXES)} and only applies to --method walk")
    if a.task == "task3" and method not in ("passage", "passage_rules", "passage_guided"):
        raise SystemExit("Task 3 has no filing: use --method passage, passage_rules or passage_guided")
    ex = load_dataset(a.dataset, a.task, a.examples or None, skip_flagged=a.skip_flagged, split=a.split)
    ids = [e["example_id"] for e in ex]
    extra = {"method": method, "ablate": ablate, "runs": a.runs, "seed": a.seed}
    if fixes:   # only when set, so plans without fixes keep their earlier IDs
        extra["fixes"] = fixes
    plan = runner.plan_id(cfg, a.task, ids, extra)
    how = "graph-walking agents" if method == "walk" else ("one generic tool-using agent" if method == "react" else f"baseline '{method}', no graph walking")
    print(f"{a.task}: {len(ex)} examples from {a.dataset}{' split ' + a.split if a.split else ''}, {how}{' with ablation ' + ', '.join(ablate) if ablate else ''}{' with fixes ' + ', '.join(fixes) if fixes else ''}, {a.runs} run(s)")
    only = getattr(a, "only_run", None)
    if only is not None and not 1 <= only <= a.runs:
        raise SystemExit(f"--only-run takes 1..{a.runs}")
    todo = [only] if only else list(range(1, a.runs + 1))   # --only-run: one repeat of a --runs N plan, same folder/cache salt/seed
    if not _live_gate(a, plan, len(todo) * runner.worst_case_usd(cfg, a.task, len(ex), method, set(fixes)), cfg["run"]["max_cost_usd"]):
        return
    fix_tag = "" if not fixes else "_fixall" if set(fixes) == set(FIXES) else "_fix-" + "+".join(fixes)
    base, spent = Path("runs") / f"{a.task}_{method}{'_' + '+'.join(ablate) if ablate else ''}{fix_tag}_{plan}", 0.0
    for k in todo:
        left = dict(cfg, run={**cfg["run"], "max_cost_usd": float(cfg["run"]["max_cost_usd"]) - spent})
        # a different cache salt per run: with one shared cache every repeat would replay the first run's replies
        client = make_client(left, cache_salt=f"{plan}-run{k}", use_cache=not a.no_cache)
        out = base / f"run{k}" if a.runs > 1 else base
        try:
            r = runner.run_task(a.task, ex, client, out, method=method, ablate=ablate, seed=a.seed + k,
                                 dense_cfg=cfg.get("dense"), fixes=set(fixes))
        except CostCapReached as e:
            raise SystemExit(str(e))
        spent += client.spent
        print(r["summary"][:900], f"\nfull trace: {out}/records.jsonl")
    if a.runs > 1:
        print(f"compare repeats or methods with: finaudit report {base}")


def cmd_report(a) -> None:
    from .report import report
    print(report(a.runs))


def cmd_redflags(a) -> None:
    from .redflags.localize import localize
    from .redflags.score import reviewed_filings, score_key, summarize
    if a.file == "summary":
        print(json.dumps(summarize(), indent=1))
        return
    if a.file == "score":
        if not a.key:
            raise SystemExit("finaudit redflags score --key KEY.jsonl  (a human-made key; see src/finaudit/redflags/score.py)")
        print(json.dumps(score_key(a.key, reviewed_filings(), tuple(a.k)), indent=1))
        return
    g = load_graph(a.file)
    ask = None
    if a.triage:
        cfg = _cfg(a.config)
        plan = runner.plan_id(cfg, "redflags", [g.source_id, a.top])
        if not _live_gate(a, plan, 0.5, cfg["run"]["max_cost_usd"]):
            return
        ask = make_client(cfg).ask
    out = localize(g, a.top, ask)
    print(f"{out['source_id']}: {out['n_candidates']} candidate flags ({out['mode']} ranking)")
    for f in out["flags"]:
        print(f"{f['rank']:>2}. [{f['rule']}] {f['rule_name']}  nodes {', '.join(f['nodes'][:4])}  | {f['section']}\n      {f['detail'][:150]}")
        if f["reason"]:
            print("      why:", f["reason"])
    if a.json:
        Path(a.json).write_text(json.dumps(out, indent=1))


def cmd_query(a) -> None:
    from .query.tools import QueryTools
    g = load_graph(a.file)
    t = QueryTools(g, [])
    hits = t.find_change(a.min_pct / 100, a.direction, a.label or "", a.min_abs, a.limit)
    print(f"{len(hits)} rows changed more than {a.min_pct}% ({a.direction})")
    for h in hits:
        print(f"  {h['id']:<10} {h['label'][:48]:<48} {h['prior']:>16,.0f} -> {h['current']:>16,.0f}  {h['change_pct']:>9.1f}%  | {h['section'][:30]}")


def cmd_ask(a) -> None:
    from .query.agent import ask_filing
    g = load_graph(a.file)
    cfg = _cfg(a.config)
    plan = runner.plan_id(cfg, "ask", [g.source_id, a.question])
    if not _live_gate(a, plan, 0.4, cfg["run"]["max_cost_usd"]):
        return
    client = make_client(cfg)
    r = ask_filing(g, a.question, client.ask)
    whole = sum(len(n.text) for n in g.nodes.values() if n.type in ("PARAGRAPH", "ROW")) // 4
    used = sum(u["prompt_tokens"] for u in client.usage.values())
    print(json.dumps({k: r[k] for k in ("answer", "cited", "valid", "why")}, indent=1))
    print(f"tokens sent {used:,.0f} vs about {whole:,} to send the whole filing; nodes read {r['nodes_read']}")
    if a.json:
        Path(a.json).write_text(json.dumps(r, indent=1))


def cmd_questions(a) -> None:
    from .query.questions import make_questions
    qs = make_questions(load_graph(a.file))
    Path(a.out).write_text("\n".join(json.dumps(q) for q in qs) + "\n")
    print(f"wrote {len(qs)} starter questions to {a.out} (gold is computed by code: have a person check it before reporting)")


def cmd_app(a) -> None:
    from .web.build_app import write_app
    g = load_graph(a.file)
    info = write_app(g, a.out, a.title or g.source_id)
    print(f"wrote {a.out} ({info['bytes'] // 1024} KB, {info['flags']} flags, {info['rows']} comparable rows). Open it in a browser.")


def cmd_demo(a) -> None:
    """Everything that needs no API key, on one real filing."""
    from .query.tools import QueryTools
    from .redflags.localize import localize
    from .viz.html3d import write_html3d
    g = load_graph("example:ex_case_sncr_aaer4302_t2")
    st = g.stats()
    print(f"[1/4] graph: {g.source_id}: {st['nodes']} nodes, {st['edges']} edges")
    out = localize(g, 5)
    print(f"[2/4] Task 4 red flags: {out['n_candidates']} candidates, top 5:")
    for f in out["flags"]:
        print(f"      [{f['rule']}] {f['rule_name']} at {', '.join(f['nodes'][:3])}: {f['detail'][:90]}")
    hits = QueryTools(g, []).find_change(0.5, "up", "", 5e7, 5)
    print("[3/4] Task 5 query 'rows up more than 50% (amounts over $50M)':")
    for h in hits:
        print(f"      {h['id']:<10} {h['label'][:40]:<40} {h['change_pct']:.0f}%")
    print("[4/4] 3D view:", a.out, write_html3d(g, a.out, 1500, {"P390": 0}))


def cmd_recon(argv: list[str]) -> int:
    """`finaudit recon ...` runs the afbrecon toolkit (the `afb` command; docs/recon/README.md). It needs the `recon` extra."""
    try:
        from .recon.cli import main as recon_main
    except ImportError as e:
        raise SystemExit(f"finaudit recon needs the optional packages: pip install -e \".[recon]\"  ({e})")
    return recon_main(argv)


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ["recon"]:     # passed through untouched, so every `afb` command and flag works as documented
        return cmd_recon(argv[1:])
    ap = argparse.ArgumentParser(prog="finaudit", description="Agentic document graphs for SEC 10-K auditing.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    def live(p):
        p.add_argument("--config", help="model config (default configs/default.toml)")
        p.add_argument("--live", action="store_true", help="make paid model calls")
        p.add_argument("--confirm-plan", help="the PLAN ID printed by the free plan")

    p = sub.add_parser("data", help="list the auditor's reviewed examples"); p.add_argument("--all", action="store_true")
    p.add_argument("--dataset", choices=sorted(DATASETS), default="reviewed_v1", help="reviewed_v1 (default), sourced_batch3, all223, irvin_t1 or task1_all"); p.set_defaults(f=cmd_data)
    sub.add_parser("recon", help="the afbrecon toolkit behind docs/results_all223 (same as `afb`; needs the recon extra)")
    p = sub.add_parser("demo", help="no-key demo on one real filing"); p.add_argument("--out", default="graph3d.html"); p.set_defaults(f=cmd_demo)
    p = sub.add_parser("app", help="one-file web app for Tasks 4 and 5 on a filing (open it in a browser)")
    p.add_argument("file"); p.add_argument("--out", default="app.html"); p.add_argument("--title"); p.set_defaults(f=cmd_app)
    p = sub.add_parser("graph", help="build a filing graph; stats, JSON, 3D html, Mermaid")
    p.add_argument("file", help="filing text file, or example:<id>"); p.add_argument("--json"); p.add_argument("--html")
    p.add_argument("--max-nodes", type=int, default=1500); p.add_argument("--mermaid", metavar="NODE_ID"); p.add_argument("--depth", type=int, default=1)
    p.set_defaults(f=cmd_graph)
    p = sub.add_parser("run", help="Tasks 1-3 on the auditor's reviewed examples"); p.add_argument("task", choices=["task1", "task2", "task3"])
    p.add_argument("--examples", nargs="*"); live(p)
    p.add_argument("--dataset", choices=sorted(DATASETS), default="reviewed_v1",
                   help="reviewed_v1 (default, the auditor-reviewed set), sourced_batch3 (auditor-sourced batch 3) or all223 (both)")
    p.add_argument("--split", help="keep one split from SPLIT.json, e.g. test_t3 (the frozen Task 3 test), test_t2_b3")
    p.add_argument("--method", choices=["walk", "react", "passage", "passage_rules", "passage_guided", "whole", "bm25", "dense"], default="walk",
                   help="walk = graph agents (default); the rest are baselines (see docs/experiments.md)")
    p.add_argument("--ablate", nargs="*", metavar="PART", help="switch off a part of the walk: shuffle_edges no_same_number no_planner no_critic no_codecheck")
    p.add_argument("--fixes", nargs="*", metavar="FIX", help="walk only: switch on fixes (all, or any of filing_context forced_finish gated_critic bm25_search absence_rule; see docs/agents.md)")
    p.add_argument("--runs", type=int, default=1, help="independent repeats; each gets its own cache namespace")
    p.add_argument("--only-run", type=int, help="run only repeat K of a --runs N plan (same plan id, folder runK, seed and cache salt); lets repeats run as separate jobs")
    p.add_argument("--seed", type=int, default=0, help="seed for shuffle_edges")
    p.add_argument("--temperature", type=float, help="override the config's sampling temperature (default 0.0)")
    p.add_argument("--no-cache", action="store_true", help="never read or write the disk cache")
    p.add_argument("--skip-flagged", action="store_true", help="leave out examples whose input has a known extraction defect (quality.json)")
    p.set_defaults(f=cmd_run)
    p = sub.add_parser("report", help="compare finished runs: intervals, exact paired tests, MCC, calibration")
    p.add_argument("runs", nargs="+", help="run folders (records.jsonl) or folders of repeats (run1/, run2/ ...); the first is the reference"); p.set_defaults(f=cmd_report)
    p = sub.add_parser("redflags", help="Task 4: red-flag localization ('summary' = flags per rule, 'score' = against a human key)")
    p.add_argument("file", help="filing text file, example:<id>, or the word summary or score"); p.add_argument("--top", type=int, default=10)
    p.add_argument("--k", type=int, nargs="*", default=[5, 10, 20]); p.add_argument("--triage", action="store_true", help="model ranks and explains flags")
    p.add_argument("--json"); p.add_argument("--key", help="JSONL key for `score`"); live(p); p.set_defaults(f=cmd_redflags)
    p = sub.add_parser("query", help="Task 5, no model: rows that changed more than X%%")
    p.add_argument("file"); p.add_argument("--min-pct", type=float, default=25); p.add_argument("--direction", choices=["up", "down", "either"], default="up")
    p.add_argument("--label"); p.add_argument("--min-abs", type=float, default=0); p.add_argument("--limit", type=int, default=15); p.set_defaults(f=cmd_query)
    p = sub.add_parser("ask", help="Task 5: ask a filing a question in plain words"); p.add_argument("file"); p.add_argument("question")
    p.add_argument("--json"); live(p); p.set_defaults(f=cmd_ask)
    p = sub.add_parser("questions", help="write a starter Task 5 question set"); p.add_argument("file"); p.add_argument("out"); p.set_defaults(f=cmd_questions)
    a = ap.parse_args(argv)
    a.f(a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
