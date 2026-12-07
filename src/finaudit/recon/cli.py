"""`afb` command line interface (argparse; no framework)."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .datasets.fixtures import write_synthetic_fixture
from .datasets.review import apply_reviews, export_review_packet, import_reviews
from .datasets.splits import make_splits
from .datasets.store import load_dataset, save_dataset
from .datasets.validate import BLOCKING_CODES, readiness_report, render_readiness_markdown, validate_dataset
from .evaluation.table2_check import render_markdown as table2_md
from .ingestion.packet import import_packet
from .ingestion.store import reextract_source, register_document
from .models.prompts import TEMPLATE_FIXES, render_prompt
from .schemas import SourceKind
from .util import atomic_write_text, load_dotenv


def _print_banners(banners: list[str]) -> None:
    for b in banners:
        print(f"*** {b} ***")


def cmd_make_fixture(a) -> int:
    ds = write_synthetic_fixture(a.out)
    print(f"SYNTHETIC FIXTURE written to {a.out}: {len(ds.examples)} examples. Software tests only.")
    return 0


def cmd_import_packet(a) -> int:
    res = import_packet(a.packet, a.out, keep_unknown_fields=a.keep_unknown_fields, allow_partial=a.allow_partial)
    for e in res.errors[:50]:
        print("ERROR", e)
    rep = Path(a.out) / "packet_validation_report.md"
    print("packet import OK" if res.ok else f"packet import FAILED ({len(res.errors)} import errors)"
          + (f"; see {rep}" if rep.exists() else ""))
    return 0 if res.ok else 1


def cmd_validate(a) -> int:
    ds = load_dataset(a.data)
    issues, _ = validate_dataset(ds)
    blocking = [i for i in issues if i.severity == "error" and i.code in BLOCKING_CODES]
    for i in issues:
        if i.severity != "info":
            tag = "BLOCKING" if i in blocking else i.severity.upper()
            print(f"{tag:8} {i.code} {i.ref}: {i.message}")
    print(f"{len(ds.cases)} cases, {len(ds.sources)} sources, {len(ds.evidence)} evidence, {len(ds.examples)} examples; "
          f"{len(blocking)} blocking error(s), {sum(1 for i in issues if i.severity == 'error') - len(blocking)} per-example error(s) (become exclusions)")
    return 1 if blocking else 0


def cmd_readiness(a) -> int:
    ds = load_dataset(a.data)
    rep = readiness_report(ds)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    atomic_write_text(out / "readiness.json", json.dumps(rep, indent=2, default=str))
    atomic_write_text(out / "readiness.md", render_readiness_markdown(rep))
    print(f"wrote {out}/readiness.md  formal-ready={rep['any_formal_ready']}")
    return 0


def cmd_splits(a) -> int:
    ds = load_dataset(a.data)
    fr = {k: float(v) for k, v in (kv.split("=") for kv in a.fractions.split(","))}
    m = make_splits(ds, fr, a.seed)
    ds.splits[m.split_id] = m
    save_dataset(ds)
    print(f"split {m.split_id} status={m.status}: {m.notes}")
    return 0


def cmd_review_export(a) -> int:
    ds = load_dataset(a.data)
    from .datasets.review import select_examples
    keep = select_examples(ds, a.examples, a.case_ids)
    c, md = export_review_packet(ds, a.out, only_unreviewed=not a.all, example_ids=keep)
    print(f"wrote {c} and {md}")
    return 0


def cmd_review_import(a) -> int:
    ds = load_dataset(a.data)
    new, errs = import_reviews(ds, a.csv)
    for e in errs:
        print("ERROR", e)
    if errs and not a.skip_bad_rows:
        print("nothing imported (fix rows or use --skip-bad-rows)")
        return 1
    apply_reviews(ds, new)
    save_dataset(ds)
    print(f"imported {len(new)} review(s); {len(errs)} row(s) skipped")
    return 0


def cmd_extract(a) -> int:
    ds = load_dataset(a.data)
    for sid in ([a.source_id] if a.source_id else list(ds.sources)):
        s = reextract_source(ds, sid)
        print(sid, s.extraction_status.value, s.extraction_flags)
    save_dataset(ds)
    return 0


def _sec_client(a):
    from .sec.client import SECClient
    load_dotenv(".env")
    return SECClient(cache_dir=a.cache)


def cmd_sec(a) -> int:
    if a.sec_cmd == "import-file":
        ds = load_dataset(a.data)
        p = Path(a.file)
        src = register_document(ds, p.read_bytes(), case_id=a.case_id, kind=SourceKind(a.kind), url=a.url,
                                accession_number=a.accession, document_date=a.document_date, retrieval_method="manual_import",
                                filename=p.name, media_type=a.media_type)
        save_dataset(ds)
        print(f"imported {p.name} as {src.source_id} sha256={src.sha256[:12]} extraction={src.extraction_status.value}")
        return 0
    print("LIVE SEC ACCESS: declared UA from SEC_USER_AGENT, <=1 req/s, cached.")
    c = _sec_client(a)
    try:
        if a.sec_cmd == "submissions":
            sub = c.get_submissions(a.cik)
            rows = [r for r in sub["filings"] if not a.form or r["form"] in a.form.split(",")]
            print(f"{sub['name']} CIK {sub['cik']}: {len(rows)} filings")
            for r in rows[: a.limit]:
                print(r["filing_date"], r["form"], r["accession_number"], r["primary_document"])
        elif a.sec_cmd == "fetch":
            ds = load_dataset(a.data)
            r = c.fetch_filing_document(a.cik, a.accession, a.document)
            src = register_document(ds, r.body, case_id=a.case_id, kind=SourceKind(a.kind), url=r.url, accession_number=a.accession,
                                    document_date=a.document_date, retrieved_at=r.retrieved_at, retrieval_method="sec_client",
                                    media_type=r.content_type, filename=a.document)
            save_dataset(ds)
            print(f"fetched {r.url} (cache={r.from_cache}) -> {src.source_id}")
    finally:
        c.close()
    return 0


def cmd_collect(a) -> int:
    from .collection.aaer_index import fetch_index_page
    from .collection.build import BuildError, build_from_spec, render_collection_markdown
    print("LIVE SEC ACCESS: declared UA from SEC_USER_AGENT, <=1 req/s, cached; no LLM/API calls.")
    c = _sec_client(a)
    try:
        if a.collect_cmd == "aaer-index":
            for r in fetch_index_page(c, a.year, a.page):
                if not a.entities_only or r.looks_like_entity:
                    print(r.date, r.aaer_number, r.respondent[:80], "|", r.url)
            return 0
        if a.collect_cmd == "discover":
            from .collection.discovery import aaer_rows, cross_reference, restatement_8ks
            y0, _, y1 = a.aaer_years.partition("-")
            rest = restatement_8ks(c, a.start, a.end, max_pages=a.max_pages)
            aaers = aaer_rows(c, range(int(y0), int(y1 or y0) + 1))
            cands = cross_reference(rest, aaers)
            out = Path(a.out)
            out.parent.mkdir(parents=True, exist_ok=True)
            atomic_write_text(out, json.dumps({"generated_by": "afb collect discover", "window": [a.start, a.end], "aaer_years": a.aaer_years,
                                               "n_item_402_filings": len(rest), "n_aaer_rows": len(aaers), "status": "CANDIDATES ONLY",
                                               "candidates": cands}, indent=2, ensure_ascii=False))
            both = sum(1 for x in cands if x.get("has_aaer") and x.get("has_restatement"))
            print(f"{len(rest)} Item 4.02 8-Ks, {len(aaers)} AAER rows -> {len(cands)} candidates ({both} with restatement + AAER); wrote {out}")
            return 0
        try:
            rep = build_from_spec(a.spec, a.out, c, force=a.force)
        except BuildError as exc:
            print("BUILD FAILED:", exc)
            return 1
        ds = load_dataset(a.out)
        out = Path(a.report_dir)
        out.mkdir(parents=True, exist_ok=True)
        atomic_write_text(out / "collection_report.md", render_collection_markdown(rep, ds))
        print(f"built {rep['counts']}; report -> {out}/collection_report.md")
        return 0
    finally:
        c.close()


def cmd_dataset_merge(a) -> int:
    from .datasets.merge import merge_datasets
    print(merge_datasets(a.a, a.b, a.out))
    return 0


def cmd_links_derive(a) -> int:
    from .datasets.merge import add_links_in_place, copy_with_links
    from .datasets.validate import validate_dataset
    if a.in_place:
        print({"links_written": add_links_in_place(a.src)})
        a.out = a.src
    else:
        print(copy_with_links(a.src, a.out))
    issues, q = validate_dataset(load_dataset(a.out))
    bad = {k: [r for r in v if r.startswith("visibility:")] for k, v in q.items()}
    bad = {k: v for k, v in bad.items() if v}
    print("visibility problems (examples excluded):", json.dumps(bad, indent=1) if bad else "none")
    return 0


def cmd_review_packet(a) -> int:
    from .datasets.review_packet import write_review_v1
    ds = load_dataset(a.data)
    paths = write_review_v1(ds, a.audit, a.out, local_prefix=a.local_prefix)
    for k, v in paths.items():
        print(k, v)
    return 0


def cmd_prompts(a) -> int:
    if a.show_fixes:
        print("\n".join(f"- {f}" for f in TEMPLATE_FIXES))
        return 0
    ds = load_dataset(a.data)
    ex = ds.examples[a.example_id]
    print(render_prompt(ex.task, ex.inputs))
    return 0


def _load_cfg(a):
    from .experiments.config import load_config
    load_dotenv(".env")
    cfg = load_config(a.config, model_override=getattr(a, "model", None))
    cfg_model = (cfg.raw.get("model") or {}).get("model")
    if getattr(a, "model", None) and cfg.model is not None and a.model != cfg_model and cfg.model.accepted_returned_models:
        print(f"note: --model {a.model} overrides {cfg_model}; its accepted_returned_models {cfg.model.accepted_returned_models} are dropped. "
              "If OpenRouter returns a dated snapshot id the strict check stops the run after the first call: inspect it, then add it "
              "to a config copy under [model].accepted_returned_models.")
        cfg.model.accepted_returned_models = []
        cfg.raw = {**cfg.raw, "model": {**cfg.raw.get("model", {}), "model": a.model, "accepted_returned_models": []}}
    return cfg


def _maybe_live_pricing(a, cfg) -> bool:
    """--live-pricing: fill [pricing] from the OpenRouter catalog for the exact model id (free read-only call).
    Returns True when the run must stop. Warns when --model overrides a config whose [pricing] names another model."""
    if not getattr(a, "live_pricing", False):
        if getattr(a, "model", None) and cfg.pricing:
            src = str(cfg.pricing.get("source", "")) + str(cfg.pricing.get("model_id", ""))
            if a.model not in src:
                print(f"WARNING: --model {a.model} overrides the config model but [pricing] may belong to another model ({src or 'no source'}); "
                      "pass --live-pricing to use the catalog price of this model")
        return False
    if cfg.model is None:
        print("--live-pricing needs an explicit model id")
        return True
    from .models.openrouter import OpenRouterClient, pricing_from_catalog_entry
    from .util import utc_now_iso
    entry = next((e for e in OpenRouterClient().fetch_models() if e.get("id") == cfg.model.model), None)
    pr = pricing_from_catalog_entry(entry) if entry else None
    if pr is None:
        print(f"model {cfg.model.model!r} not found in the OpenRouter catalog or has no fixed price; pricing stays UNKNOWN")
        return True
    pr["retrieved_at"] = utc_now_iso()
    cfg.pricing = pr
    cfg.raw = {**cfg.raw, "pricing": {k: v for k, v in pr.items() if k != "retrieved_at"}}
    print(f"pricing from catalog: ${pr['prompt_per_mtok']:.4f} / ${pr['completion_per_mtok']:.4f} per Mtok (prompt/completion) for {cfg.model.model}")
    return False


def cmd_preflight(a) -> int:
    from .experiments.method_runner import build_method_plan
    from .models.preflight import preflight
    from .models.estimate import check_start_allowed
    cfg = _load_cfg(a)
    if cfg.model is None:
        print("no model configured")
        return 2
    ds = load_dataset(cfg.dataset_dir)
    plan = build_method_plan(cfg, ds, a.allow_unreviewed_dev, dry_run=False)
    res = preflight(cfg.model, list(plan.prompts.values()))
    _print_banners(plan.banners)
    for c in res["checks"]:
        print(f"[{c['status']:12}] {c['check']}: {c['detail']}")
    blocked = check_start_allowed(plan.estimate, a.allow_unknown_cost)
    print("PLAN ID:", plan.plan_id)
    print("start blocked by:" if blocked else "limits/estimate checks pass", *blocked, sep="\n  ")
    print("PREFLIGHT:", "all checks PASS" if res["ok"] else "NOT ready (see FAIL / NOT_VERIFIED above)")
    return 0 if res["ok"] and not blocked else 3


def cmd_plan(a) -> int:
    from .experiments.method_runner import build_method_plan
    cfg = _load_cfg(a)
    if _maybe_live_pricing(a, cfg):
        return 2
    ds = load_dataset(cfg.dataset_dir)
    plan = build_method_plan(cfg, ds, a.allow_unreviewed_dev, dry_run=False)
    _print_banners(plan.banners)
    print(f"method: {cfg.method.public_dict()}")
    print("\n".join(plan.selection_notes))
    print(json.dumps(plan.estimate, indent=2, default=str))
    blocked = __import__("finaudit.recon.models.estimate", fromlist=["x"]).check_start_allowed(plan.estimate, a.allow_unknown_cost)
    print("PLAN ID:", plan.plan_id)
    print("live run blocked by:" if blocked else "live run allowed by limits/estimate checks", *blocked, sep="\n  ")
    extra = (f"--model {a.model} " if a.model else "") + ("--live-pricing " if a.live_pricing else "")
    print(f"\nTo execute live (PAID; needs explicit approval):\n  afb run {a.config} {extra}{'--allow-unreviewed-dev ' if a.allow_unreviewed_dev else ''}--live --confirm-plan {plan.plan_id}")
    return 0


def cmd_run(a) -> int:
    from .experiments.method_runner import build_method_plan, execute_method
    from .experiments.runner import execute, make_backend
    from .models.estimate import check_start_allowed
    cfg = _load_cfg(a)
    dry = not a.live
    if a.live and a.dry_run:
        print("choose --dry-run or --live, not both")
        return 2
    if a.live and _maybe_live_pricing(a, cfg):
        return 2
    ds = load_dataset(cfg.dataset_dir)
    plan = build_method_plan(cfg, ds, a.allow_unreviewed_dev, dry_run=dry)
    _print_banners(plan.banners)
    if not dry:
        if cfg.model is None:
            print("no model: set OPENROUTER_MODEL or [model].model (explicit id)")
            return 2
        if a.confirm_plan != plan.plan_id:
            print(f"--confirm-plan must equal the current plan id {plan.plan_id} (run `afb plan` and read it first)")
            return 2
        blocked = check_start_allowed(plan.estimate, a.allow_unknown_cost)
        if blocked:
            print("refusing to start paid run:", *blocked, sep="\n  ")
            return 2
        if getattr(a, "stop_at_usd", None) is not None:  # runtime-only LOWER stop (never raises the approved cap; plan id unchanged)
            cfg.max_cost_usd = min(cfg.max_cost_usd if cfg.max_cost_usd is not None else float("inf"), float(a.stop_at_usd))
            print(f"runtime cost stop: ${cfg.max_cost_usd:.4f} (checked before each example)")
    slug ="" if cfg.model is None else "_" + cfg.model.model.replace("/", "-").replace(":", "-")
    run_dir = Path(cfg.output_dir) / f"{cfg.name}{slug}_{'dry' if dry else 'live'}_{plan.plan_id[:8]}"
    backend = make_backend(dry, cfg, run_dir)
    if cfg.method is not None and cfg.method.name != "baseline":
        metrics = execute_method(cfg, ds, plan, backend, run_dir, dry_run=dry, max_new_examples=a.limit)
    else:
        metrics = execute(cfg, ds, plan, backend, run_dir, dry_run=dry, max_new_requests=a.limit,
                          stop_on_reasoning=not dry, max_consecutive_invalid=None if dry else 3)
    print(f"run dir: {run_dir}  completed {metrics['n_completed']}/{metrics['n_planned']}  stop={metrics['stop_reason']}")
    _print_banners(plan.banners)
    return 0


def cmd_reanalyze(a) -> int:
    from .evaluation.reanalysis import write_reanalysis
    outs = []
    for run in a.runs:
        r = write_reanalysis(run, a.mode)
        outs.append(r)
        print(f"{r['run']}: wrote analysis_{a.mode}.json/.md  complete={r['complete']}  strict_valid={r['format_compliance_overall']['strict_valid']}/{r['format_compliance_overall']['n']}  "
              f"{a.mode}_valid={r['format_compliance_overall']['alt_valid']}/{r['format_compliance_overall']['n']}")
    if a.summary:
        from .evaluation.reanalysis import render_cross_run
        from .util import atomic_write_text
        atomic_write_text(Path(a.summary), render_cross_run(outs))
        print(f"wrote {a.summary}")
    return 0


def _dataset_of_runs(runs: list[str], data: str | None):
    """Dataset for a set of runs: the explicit --data, else the version recorded in the first run's manifest (never a silent default)."""
    if data:
        return load_dataset(data)
    man = json.loads((Path(runs[0]) / "manifest.json").read_text())
    return load_dataset("data/recon/" + man["dataset_version"])


def cmd_audit_runs(a) -> int:
    from .datasets.store import load_dataset
    from .experiments.audit import audit_runs, render_audit_markdown
    from .util import atomic_write_text
    res = audit_runs(a.runs, a.data)
    ds = load_dataset(a.data or ("data/recon/" + res["runs"][0]["dataset_version"]))
    out = Path(a.out or f"docs/recon/reports/PROVENANCE_AUDIT_{Path(a.runs[0]).name}.md")
    if out.exists() and not a.force:
        raise SystemExit(f"refusing to overwrite existing {out}; pass --out <new path> or --force")
    atomic_write_text(out, render_audit_markdown(res, ds, a.focus_case))
    print(f"audit {'PASS' if res['ok'] else 'FAIL'}; wrote {out}")
    return 0 if res["ok"] else 1


def _guard_out(path: str | None, default: str, force: bool) -> Path:
    out = Path(path or default)
    if out.exists() and not force:
        raise SystemExit(f"refusing to overwrite existing {out}; pass --out <new path> or --force")
    return out


def cmd_eval_report(a) -> int:
    from .evaluation import standard_report as SR
    from .util import atomic_write_text
    runs = dict(x.split("=", 1) for x in a.run)
    strata = SR.load_strata(a.strata_csv) if a.strata_csv else None
    if a.by_case:
        ds = _dataset_of_runs(list(runs.values()), a.data)
        strata = {eid: ex.case_id for eid, ex in ds.examples.items()}
    try:
        group_of = {eid: ex.case_id for eid, ex in _dataset_of_runs(list(runs.values()), a.data).examples.items()}
    except Exception:  # no dataset available: fall back to item-level resampling, which the report states
        group_of = None
    rep = SR.build_report(runs, a.task, strata=strata, group_of=group_of)
    out = _guard_out(a.out, f"docs/recon/reports/EVAL_REPORT_{a.task}.md", a.force)
    atomic_write_text(out, SR.render_markdown(rep))
    atomic_write_text(out.with_suffix(".json"), json.dumps(rep, indent=2, default=str))
    print(f"wrote {out}")
    return 0


def cmd_threshold_eval(a) -> int:
    from .evaluation import threshold as TH
    from .evaluation.reanalysis import reparse_rows
    from .experiments.evaluate_run import POSITIVE_LABEL
    from .util import atomic_write_text
    ds = _dataset_of_runs([a.run], a.data)
    pos = POSITIVE_LABEL[a.task]
    rows = [r for r in reparse_rows(Path(a.run), "fence_tolerant") if r["task"] == a.task]
    scored = [r for r in rows if r["valid"] and r.get("confidence_positive") is not None]
    if len(scored) < len(rows):
        print(f"note: {len(rows) - len(scored)} of {len(rows)} rows have no valid score and are excluded from the threshold analysis (reported, not hidden)")
    y = [r["gold_label"] == pos for r in scored]
    sc = [float(r["confidence_positive"]) for r in scored]
    groups = [ds.examples[r["example_id"]].case_id if a.group_by == "case" else r["example_id"] for r in scored]
    res = TH.leave_group_out(y, sc, groups)
    L = ["# Threshold evaluation (leave-one-" + a.group_by + "-out)", "", "**PROVISIONAL: labels UNREVIEWED unless stated; tiny n; the fitted thresholds come only from the other groups.**", "",
         f"Run: `{a.run}`; task {a.task}; scored items {res['n']} ({res['n_pos']} positive / {res['n_neg']} negative); groups {res['n_groups']}.", "",
         "| decision rule | TPR | TNR | balanced accuracy | ROC-AUC (threshold-free) |", "|---|---|---|---|---|"]
    f = lambda v: "n/a" if v is None else f"{v:.2f}"
    for name, t in (("fixed threshold 0.5", res["fixed_0.5"]), ("threshold fitted on other groups", res)):
        L.append(f"| {name} | {f(t['tpr'])} | {f(t['tnr'])} | {f(t['balanced_accuracy'])} | {f(t['roc_auc'])} |")
    L += ["", f"Folds that fell back to 0.5 (training part lacked a class): {res['folds_fallback_to_0.5'] or 'none'}.",
          "Fitted threshold per held-out group: " + ", ".join(f"{k}: {f(v)}" for k, v in res["thresholds_by_held_out_group"].items()) + ".", "",
          "If AUC is near 0.5 no threshold can help: the scores do not rank misleading above non-misleading passages."]
    out = _guard_out(a.out, f"docs/recon/reports/THRESHOLD_EVAL_{Path(a.run).name}.md", a.force)
    atomic_write_text(out, "\n".join(L) + "\n")
    print(f"wrote {out}")
    return 0


def cmd_facts_quality(a) -> int:
    from .methods.structured_facts import quality_report_markdown
    from .util import atomic_write_text
    ds = load_dataset(a.data)
    atomic_write_text(Path(a.out), quality_report_markdown(ds))
    print(f"wrote {a.out}")
    return 0


def cmd_compare_runs(a) -> int:
    from .evaluation.dev_compare import compare_runs, render_compare_markdown
    from .util import atomic_write_text
    runs = dict(x.split("=", 1) for x in a.run)
    vp = Path(a.validity)
    tiers = {r["example_id"]: r["evaluation_tier"] for r in json.loads(vp.read_text())["records"]} if vp.is_file() else {}
    ds = _dataset_of_runs(list(runs.values()), a.data)
    c = compare_runs(runs, tiers, ds=ds)
    atomic_write_text(Path(a.out), render_compare_markdown(c))
    atomic_write_text(Path(a.out).with_suffix(".json"), json.dumps(c, indent=2, default=str))
    print(f"wrote {a.out}")
    return 0


def cmd_claim_audit(a) -> int:
    from .evaluation.claim_audit import build_packet, summarize, write_packet
    runs = dict(x.split("=", 1) for x in a.run)
    rows = build_packet(_dataset_of_runs(list(runs.values()), a.data), runs)
    paths = write_packet(rows, a.out)
    from .evaluation.claim_audit import render_summary_md
    from .util import atomic_write_text
    atomic_write_text(Path(a.out) / "CLAIM_AUDIT_SUMMARY.md", render_summary_md(rows))
    print(json.dumps({"claims": len(rows), "responses": len({r['response_id'] for r in rows}), "by_condition": {k: {"claims": v["claims"], "with_candidate_issue": v["claims_with_candidate_issue"]} for k, v in summarize(rows).items()}, "files": {k: str(v) for k, v in paths.items()}}, indent=1))
    return 0


def cmd_evaluate(a) -> int:
    from .experiments.evaluate_run import evaluate_rows
    from .util import read_jsonl
    run = Path(a.run)
    manifest = json.loads((run / "manifest.json").read_text(encoding="utf-8"))
    settings = json.loads((run / "metrics.json").read_text(encoding="utf-8"))["settings"]
    rows = [o for _, o in read_jsonl(run / "predictions.jsonl")]
    if a.reparse:
        from .evaluation.compare import reparse_rows
        rows = reparse_rows(run, rows, a.reparse)
        manifest["banner"] = [*manifest["banner"], f"RE-SCORED WITH parse_mode={a.reparse} (secondary)"]
    m = evaluate_rows(rows, settings)
    m["banner"] = manifest["banner"]
    _print_banners(m["banner"])
    print(json.dumps({t: _headline(v) for t, v in m["tasks"].items()}, indent=2))
    return 0


def cmd_models(a) -> int:
    if not a.live:
        print("Catalog lookup is a live (free) OpenRouter call; pass --live. Without credentials, pick an exact id from "
              "https://openrouter.ai/models and set OPENROUTER_MODEL.")
        return 0
    from .models.openrouter import OpenRouterClient, pricing_from_catalog_entry
    load_dotenv(".env")
    c = OpenRouterClient()
    cat = c.fetch_models()
    for e in cat:
        if not a.filter or a.filter.lower() in e["id"].lower():
            pr = pricing_from_catalog_entry(e)
            print(e["id"], f"${pr['prompt_per_mtok']:.3f}/${pr['completion_per_mtok']:.3f} per Mtok" if pr else "pricing n/a")
    return 0


def cmd_table2(a) -> int:
    print(table2_md())
    return 0


def cmd_compare(a) -> int:
    from .evaluation.compare import compare_runs, render_compare_markdown
    c = compare_runs(a.run_a, a.run_b, n_boot=a.n_boot, seed=a.seed, reparse=a.reparse)
    md = render_compare_markdown(c)
    print(md)
    if a.out:
        out = Path(a.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        atomic_write_text(out, md)
        atomic_write_text(out.with_suffix(".json"), json.dumps(c, indent=2, default=str))
        print(f"wrote {out} and {out.with_suffix('.json')}")
    return 0



def _headline(v: dict) -> dict:
    if "classification" in v:
        return {"accuracy": v["classification"]["accuracy"], "macro_f1": v["classification"]["macro_f1"]}
    return {"f1_directed_mean": v.get("f1_directed_mean"), "exact_match": v.get("exact_match")}  # Task 4

def cmd_ensemble(a) -> int:
    from .evaluation.compare import ensemble_runs
    res = ensemble_runs(a.runs, a.out)
    _print_banners(res["metrics"]["banner"])
    print(json.dumps({t: _headline(v) for t, v in res["metrics"]["tasks"].items()}, indent=2))
    print(f"ensemble of {len(a.runs)} runs over {res['n_examples']} shared examples -> {res['out']}")
    return 0


def cmd_find_passages(a) -> int:
    from .collection.passages import find_passages, spec_stub
    if a.file:
        from .extraction.text import extract_bytes
        p = Path(a.file)
        text, doc_key = extract_bytes(p.read_bytes(), None, p.name).text, p.stem
    else:
        ds = load_dataset(a.data)
        src = ds.sources[a.source_id]
        text, doc_key = ds.text_of(src) or "", (src.extra or {}).get("doc_key", a.source_id)
    recs = find_passages(text, max_results=a.limit)
    for i, r in enumerate(recs, 1):
        print(f"[{i}] score={r['score']} mdna={r['in_mdna']} pnl={r['pnl_line']} kinds={r['kinds']} chars={r['char_start']}-{r['char_end']}")
        print("    " + r["quote"][:400].replace("\n", " ") + ("..." if len(r["quote"]) > 400 else ""))
    if a.out:
        stubs = [spec_stub(r, f"cand{i}", doc_key) for i, r in enumerate(recs, 1)]
        atomic_write_text(Path(a.out), json.dumps({"status": "CANDIDATE PASSAGES (verify; not labels)", "evidence_stubs": stubs}, indent=2, ensure_ascii=False))
        print(f"wrote {len(stubs)} curation-spec evidence stubs to {a.out}")
    return 0


def cmd_audit(a) -> int:
    from .audit.report import write_audit
    paths = write_audit(a.data, a.findings, a.out, review_sheet=a.review_sheet, example_ids=a.examples, case_ids=a.case_ids)
    print(f"audit written: {paths['markdown']} and {paths['json']} (recommendations only; no review decision was created)")
    if "csv" in paths:
        print(f"review sheet: {paths['csv']} (+ {paths['packet']}); every decision column is blank for the reviewer")
    return 0


def cmd_audit_apply(a) -> int:
    from .audit.report import apply_audit_revisions
    res = apply_audit_revisions(a.data, a.findings, a.out)
    print(f"new dataset {res['out']}: {res['n_examples']} examples, {res['n_explanations_revised']} proposed explanation(s) revised; "
          "inputs untouched; all examples remain UNREVIEWED")
    return 0


def cmd_graph_inspect(a) -> int:
    from .graph.builder import build_deterministic_graph, extract_contemporaneous_context
    ds = load_dataset(a.data)
    if a.example_id not in ds.examples:
        print(f"example {a.example_id!r} not found in {a.data}")
        return 1
    ex = ds.examples[a.example_id]
    extra = extract_contemporaneous_context(ds, ex, max_passages=a.max_context_passages) if a.evidence_augmented else None
    g = build_deterministic_graph(ex.task, ex.inputs, extra_passages=extra, evidence_augmented=a.evidence_augmented)
    if a.mermaid:
        print(g.to_mermaid())
    elif a.json:
        print(json.dumps(g.to_dict(), indent=2, ensure_ascii=False))
    else:
        print(g.render_tiered_context(include_hierarchy=True, include_stated=True, include_normalized=True, include_hypotheses=False))
        print("\nDiagnostics:", json.dumps(g.diagnostics(), indent=2))
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="afb", description="Independent AuditFraudBench-style reconstruction toolkit")
    sp = p.add_subparsers(dest="cmd", required=True)

    s = sp.add_parser("make-fixture", help="write the SYNTHETIC test fixture")
    s.add_argument("--out", default="data/recon/fixtures/synthetic"); s.set_defaults(f=cmd_make_fixture)
    s = sp.add_parser("import-packet", help="validate and ingest a source packet")
    s.add_argument("packet"); s.add_argument("--out", default="data/research")
    s.add_argument("--keep-unknown-fields", action="store_true"); s.add_argument("--allow-partial", action="store_true")
    s.set_defaults(f=cmd_import_packet)
    s = sp.add_parser("validate"); s.add_argument("data"); s.set_defaults(f=cmd_validate)
    s = sp.add_parser("readiness"); s.add_argument("data"); s.add_argument("--out", default="reports"); s.set_defaults(f=cmd_readiness)
    s = sp.add_parser("splits"); s.add_argument("data"); s.add_argument("--seed", type=int, default=13)
    s.add_argument("--fractions", default="dev=1.0", help="e.g. train=0.6,dev=0.2,test=0.2 or dev=1.0 (development pilot)")
    s.set_defaults(f=cmd_splits)
    s = sp.add_parser("review-export"); s.add_argument("data"); s.add_argument("--out", default="review"); s.add_argument("--all", action="store_true")
    s.add_argument("--examples", nargs="+", help="only these example ids (one batch)"); s.add_argument("--case-ids", nargs="+", help="only these case ids")
    s.set_defaults(f=cmd_review_export)
    s = sp.add_parser("dataset-merge", help="merge dataset B into a copy of A (new directory; inputs untouched)")
    s.add_argument("a"); s.add_argument("b"); s.add_argument("--out", required=True); s.set_defaults(f=cmd_dataset_merge)
    s = sp.add_parser("review-packet", help="plain-language blind + adjudication packets and v1 review sheets from a frozen dataset + audit notes")
    s.add_argument("data"); s.add_argument("--audit", default="data/recon/review/archive/v1/audit_notes.json"); s.add_argument("--out", default="data/recon/review/archive/v1")
    s.add_argument("--local-prefix", default="data/recon/v0"); s.set_defaults(f=cmd_review_packet)
    s = sp.add_parser("review-import"); s.add_argument("data"); s.add_argument("csv"); s.add_argument("--skip-bad-rows", action="store_true")
    s.set_defaults(f=cmd_review_import)
    s = sp.add_parser("extract"); s.add_argument("data"); s.add_argument("--source-id"); s.set_defaults(f=cmd_extract)

    s = sp.add_parser("sec", help="SEC EDGAR access / manual import"); ss = s.add_subparsers(dest="sec_cmd", required=True)
    t = ss.add_parser("submissions"); t.add_argument("--cik", required=True); t.add_argument("--form"); t.add_argument("--limit", type=int, default=40)
    t.add_argument("--cache", default=".cache/sec")
    t = ss.add_parser("fetch"); [t.add_argument(f"--{x}", required=True) for x in ("data", "case-id", "cik", "accession", "document", "kind")]
    t.add_argument("--document-date"); t.add_argument("--cache", default=".cache/sec")
    t = ss.add_parser("import-file"); [t.add_argument(f"--{x}", required=True) for x in ("data", "case-id", "file", "kind")]
    t.add_argument("--url"); t.add_argument("--accession"); t.add_argument("--document-date"); t.add_argument("--media-type")
    s.set_defaults(f=cmd_sec)

    s = sp.add_parser("collect", help="discover (AAER index) and collect real SEC sources from a curation spec (LIVE SEC, no LLM)")
    cs = s.add_subparsers(dest="collect_cmd", required=True)
    t = cs.add_parser("aaer-index"); t.add_argument("--year", type=int); t.add_argument("--page", type=int, default=0)
    t.add_argument("--entities-only", action="store_true"); t.add_argument("--cache", default=".cache/sec")
    t = cs.add_parser("discover", help="Item 4.02 restatement 8-Ks (EDGAR full-text search) x AAER index -> ranked candidates (LIVE SEC)")
    t.add_argument("--start", required=True, help="YYYY-MM-DD"); t.add_argument("--end", required=True, help="YYYY-MM-DD")
    t.add_argument("--aaer-years", required=True, help="e.g. 2016-2025"); t.add_argument("--max-pages", type=int, default=10)
    t.add_argument("--out", default="data/recon/curation/candidates/discovery.json"); t.add_argument("--cache", default=".cache/sec")
    t = cs.add_parser("build"); t.add_argument("spec"); t.add_argument("--out", default="data/research")
    t.add_argument("--report-dir", default="docs/recon/reports/collection"); t.add_argument("--cache", default=".cache/sec"); t.add_argument("--force", action="store_true")
    s.set_defaults(f=cmd_collect)
    s = sp.add_parser("prompts"); s.add_argument("data", nargs="?"); s.add_argument("example_id", nargs="?")
    s.add_argument("--show-fixes", action="store_true"); s.set_defaults(f=cmd_prompts)
    for name, fn in (("plan", cmd_plan), ("run", cmd_run)):
        s = sp.add_parser(name); s.add_argument("config"); s.add_argument("--model")
        s.add_argument("--allow-unreviewed-dev", action="store_true"); s.add_argument("--allow-unknown-cost", action="store_true")
        s.add_argument("--live-pricing", action="store_true", help="read this model's price from the OpenRouter catalog (free live call; needs a key)")
        if name == "run":
            s.add_argument("--dry-run", action="store_true", help="offline stub (default when --live is absent)")
            s.add_argument("--live", action="store_true", help="PAID OpenRouter calls; needs --confirm-plan")
            s.add_argument("--stop-at-usd", type=float, help="stop this invocation once its reported cost reaches this (<= the config cap)")
            s.add_argument("--confirm-plan"); s.add_argument("--limit", type=int, help="stop after N NEW requests this invocation (use 1 for the smoke test); for method runs N new EXAMPLES")
        s.set_defaults(f=fn)
    s = sp.add_parser("preflight", help="read-only OpenRouter checks for a run config (no chat requests)"); s.add_argument("config"); s.add_argument("--model")
    s.add_argument("--allow-unreviewed-dev", action="store_true"); s.add_argument("--allow-unknown-cost", action="store_true"); s.set_defaults(f=cmd_preflight)
    s = sp.add_parser("evaluate"); s.add_argument("run"); s.add_argument("--reparse", choices=["strict", "lenient"]); s.set_defaults(f=cmd_evaluate)
    s = sp.add_parser("links-derive", help="copy a dataset to a NEW dir and add derived per-example evidence links (then re-verified)")
    s.add_argument("src"); s.add_argument("--out"); s.add_argument("--in-place", action="store_true", help="write only evidence_links.jsonl into SRC (other tables untouched)"); s.set_defaults(f=cmd_links_derive)
    s = sp.add_parser("eval-report", help="standard binary evaluation table from stored runs (LABEL=run_dir ...): constant baselines, balanced accuracy, MCC, AUC, intervals, strata")
    s.add_argument("run", nargs="+"); s.add_argument("--task", required=True, choices=["task1", "task2"]); s.add_argument("--data", help="default: dataset in the first run's manifest")
    s.add_argument("--strata-csv", help="CSV with columns example_id,stratum"); s.add_argument("--by-case", action="store_true", help="also report per issuer (case_id)")
    s.add_argument("--out"); s.add_argument("--force", action="store_true"); s.set_defaults(f=cmd_eval_report)
    s = sp.add_parser("threshold-eval", help="leave-one-group-out threshold evaluation for a run with probability scores")
    s.add_argument("run"); s.add_argument("--task", default="task2", choices=["task1", "task2"]); s.add_argument("--group-by", default="case", choices=["case", "example"])
    s.add_argument("--data"); s.add_argument("--out"); s.add_argument("--force", action="store_true"); s.set_defaults(f=cmd_threshold_eval)
    s = sp.add_parser("facts-quality", help="offline representation-quality report for the structured-facts method")
    s.add_argument("data"); s.add_argument("--out", default="docs/recon/reports/FACTS_REPRESENTATION_QUALITY.md"); s.set_defaults(f=cmd_facts_quality)
    s = sp.add_parser("compare-runs", help="paired descriptive comparison of runs over the same examples (LABEL=run_dir ...)")
    s.add_argument("run", nargs="+"); s.add_argument("--validity", default="data/recon/review/archive/v3/validity_records.json"); s.add_argument("--data", help="default: dataset version in the first run's manifest"); s.add_argument("--out", default="docs/recon/reports/DEV_COMPARISON.md"); s.set_defaults(f=cmd_compare_runs)
    s = sp.add_parser("claim-audit", help="deterministic claim-level audit of stored explanations (no model call)")
    s.add_argument("run", nargs="+"); s.add_argument("--data", help="default: dataset version in the first run's manifest"); s.add_argument("--out", default="docs/recon/reports/claim_audit"); s.set_defaults(f=cmd_claim_audit)
    s = sp.add_parser("audit-runs", help="offline provenance audit of stored runs")
    s.add_argument("runs", nargs="+"); s.add_argument("--data"); s.add_argument("--focus-case"); s.add_argument("--out", help="default: docs/recon/reports/PROVENANCE_AUDIT_<first run dir>.md"); s.add_argument("--force", action="store_true", help="allow overwriting an existing report"); s.set_defaults(f=cmd_audit_runs)
    s = sp.add_parser("reanalyze", help="offline re-parse of STORED responses (no model call, original results untouched)")
    s.add_argument("runs", nargs="+"); s.add_argument("--mode", default="fence_tolerant", choices=["fence_tolerant", "lenient"]); s.add_argument("--summary"); s.set_defaults(f=cmd_reanalyze)
    s = sp.add_parser("models-list"); s.add_argument("--live", action="store_true"); s.add_argument("--filter"); s.set_defaults(f=cmd_models)
    s = sp.add_parser("table2-check"); s.set_defaults(f=cmd_table2)
    s = sp.add_parser("audit", help="deterministic example audit (+ optional recommendations file) -> AUDIT.md / audit_checks.json")
    s.add_argument("data"); s.add_argument("--findings", help="JSON of per-example audit recommendations (e.g. data/recon/review/archive/v3/audit_findings.json)")
    s.add_argument("--out", default="data/recon/review/archive/v3")
    s.add_argument("--review-sheet", action="store_true", help="also write review_packet.csv/.md for the (batch's) unreviewed examples")
    s.add_argument("--examples", nargs="+", help="restrict to these example ids (one batch)")
    s.add_argument("--case-ids", nargs="+", help="restrict to these case ids (one batch)"); s.set_defaults(f=cmd_audit)
    s = sp.add_parser("compare", help="paired comparison of two runs on identical examples (McNemar, bootstrap CIs, cost)")
    s.add_argument("run_a"); s.add_argument("run_b"); s.add_argument("--n-boot", type=int, default=2000); s.add_argument("--seed", type=int, default=13)
    s.add_argument("--reparse", choices=["strict", "lenient"], help="re-score both runs' stored answers with this parse mode (secondary)")
    s.add_argument("--out", help="write markdown (+ .json) here"); s.set_defaults(f=cmd_compare)
    s = sp.add_parser("ensemble", help="offline majority vote of several stored runs (no new calls)")
    s.add_argument("runs", nargs="+"); s.add_argument("--out", required=True); s.set_defaults(f=cmd_ensemble)
    s = sp.add_parser("find-passages", help="offline: candidate Task 1/2 passages (driver attributions, performance claims) in a filing")
    s.add_argument("data", nargs="?"); s.add_argument("--source-id"); s.add_argument("--file", help="raw .htm/.pdf instead of a dataset source")
    s.add_argument("--limit", type=int, default=20); s.add_argument("--out", help="write curation-spec evidence stubs (JSON)")
    s.set_defaults(f=cmd_find_passages)
    s = sp.add_parser("audit-apply", help="copy a dataset to a NEW directory with audit recommendations and revised proposed explanations")
    s.add_argument("data"); s.add_argument("findings"); s.add_argument("--out", required=True); s.set_defaults(f=cmd_audit_apply)
    s = sp.add_parser("graph-inspect", help="inspect the deterministic Tiered Neuro-Symbolic Audit Graph for one example (offline)")
    s.add_argument("data"); s.add_argument("example_id")
    s.add_argument("--mermaid", action="store_true", help="output Mermaid flowchart diagram")
    s.add_argument("--json", action="store_true", help="output full JSON graph")
    s.add_argument("--evidence-augmented", action="store_true", help="include leakage-guarded contemporaneous original-filing context (E-mode)")
    s.add_argument("--max-context-passages", type=int, default=3)
    s.set_defaults(f=cmd_graph_inspect)

    a = p.parse_args(argv)
    return a.f(a)


if __name__ == "__main__":
    sys.exit(main())
