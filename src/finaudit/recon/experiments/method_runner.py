"""Plan and execute runs of the proposed method conditions (``[method].name`` = facts | procedure).

Same gates as the baseline runner (formal/development mode, review status, validation, banners, explicit plan id,
max_requests, max_cost_usd, strict model identity, cache, resumability). Differences:

* several calls per example: the plan's request count and cost estimate are WORST CASE (analysis + every vote +
  one revision, with each earlier output at its max_tokens length);
* ``--limit N`` means N new EXAMPLES (not requests);
* max_requests is checked before each example against its worst-case number of calls; the cost budget is checked
  before each example (cost is known only after calls), so a run can overshoot by at most one example's calls.
"""
from __future__ import annotations

import dataclasses
import json
from pathlib import Path
from typing import Any

from .. import __version__
from ..datasets.store import Dataset
from ..method import prompts as MP
from ..method.pipeline import AG2_DOC_METHODS, AG2_T3_METHODS, DOC_METHODS, MethodConfig, run_method
from ..method.verify import check_explanation
from ..models.estimate import estimate_run
from ..models.openrouter import Backend, FatalAPIError, ModelConfig, ModelMismatch, ModelResponse
from ..models.parse import parse_output
from ..models.prompts import prompt_template_hash, render_prompt
from ..schemas import TaskExample
from ..util import append_jsonl, atomic_write_text, hash_obj, read_jsonl, sha256_text, utc_now_iso
from .config import ExperimentConfig
from .evaluate_run import evaluate_rows
from .runner import Plan, build_plan, code_hash, is_transport_failure, render_report

BANNER_METHOD = "PROPOSED METHOD RUN ({name}): same model-visible inputs as the baseline; compare only on identical examples"
BANNER_AUGMENTED = (
    "EVIDENCE-AUGMENTED CONDITION (E: {name}): uses contemporaneous original-filing context beyond task-visible inputs; "
    "NEVER pool into primary comparison"
)



def _t4_tmpl(cfg) -> dict:
    """Task 4 template hash enters the plan id of Task 4 runs only (Task 1-3 plan ids unchanged)."""
    if "task4" not in (cfg.tasks or []):
        return {}
    from ..task4.prompts import task4_template_hash
    return {"tmpl4": task4_template_hash()}

def _filler(n_tokens: int) -> str:
    return "x" * (n_tokens * 4)


_DOC_CTX_CACHE: dict[str, tuple[dict[str, dict], str]] = {}


def doc_contexts(ds: Dataset) -> tuple[dict[str, dict], str]:
    """({example_id: context}, sha256) of <dataset>/doc_context.jsonl, cached per dataset root."""
    from ..graph.doc_context import DOC_CONTEXT_FILE, load_doc_contexts
    key = str(ds.root)
    if key not in _DOC_CTX_CACHE:
        try:
            _DOC_CTX_CACHE[key] = load_doc_contexts(ds.root)
        except FileNotFoundError as exc:
            raise FileNotFoundError(f"{ds.root / DOC_CONTEXT_FILE} missing: run scripts/recon/data/build_doc_context.py {ds.root}") from exc
    return _DOC_CTX_CACHE[key]


def doc_context_for(ds: Dataset | None, ex: TaskExample) -> dict:
    if ds is None:
        raise ValueError("document-grounded methods need the dataset (doc_context.jsonl)")
    ctxs, _sha = doc_contexts(ds)
    if ex.example_id not in ctxs:
        raise KeyError(f"no doc_context for {ex.example_id}: rebuild with scripts/recon/data/build_doc_context.py {ds.root}")
    return ctxs[ex.example_id]


_AG2_SPINE_CACHE: dict[str, tuple[dict[str, dict], str]] = {}


def ag2_spines(ds: Dataset) -> tuple[dict[str, dict], str]:
    """({example_id: spine row}, sha256) of <dataset>/ag2_spine.jsonl (built offline by scripts/recon/data/build_ag2_spine.py)."""
    from ..graph2.spine import SPINE_FILE, load_spines
    key = str(ds.root)
    if key not in _AG2_SPINE_CACHE:
        try:
            _AG2_SPINE_CACHE[key] = load_spines(ds.root)
        except FileNotFoundError as exc:
            raise FileNotFoundError(f"{ds.root / SPINE_FILE} missing: run scripts/recon/data/build_ag2_spine.py {ds.root}") from exc
    return _AG2_SPINE_CACHE[key]


def ag2_spine_for(ds: Dataset | None, ex: TaskExample) -> dict:
    if ds is None:
        raise ValueError("AG2 doc-track methods need the dataset (ag2_spine.jsonl)")
    rows, _sha = ag2_spines(ds)
    if ex.example_id not in rows:
        raise KeyError(f"no ag2 spine for {ex.example_id}: rebuild with scripts/recon/data/build_ag2_spine.py {ds.root}")
    return rows[ex.example_id]


def frozen_indexes(run_dir: str | Path) -> tuple[dict[str, str | None], str]:
    """{example_id: index text} from an ag2 / ag2_t3 run's predictions.jsonl, plus that file's sha256 (part of the plan id)."""
    p = Path(run_dir) / "predictions.jsonl"
    if not p.exists():
        raise FileNotFoundError(f"reuse_extraction_run {run_dir}: predictions.jsonl not found (run the ag2/ag2_t3 condition first)")
    raw = p.read_text(encoding="utf-8")
    out: dict[str, str | None] = {}
    for line in raw.splitlines():
        if line.strip():
            o = json.loads(line)
            g = (o.get("method") or {}).get("graph") or {}
            if g.get("ag2") and g.get("index_source") == "this_run":
                out[o["example_id"]] = g.get("index_text")
    return out, sha256_text(raw)


def estimate_prompts(mc: MethodConfig, ex: TaskExample, max_tokens: int, ds: Dataset | None = None) -> list[str]:
    """Worst-case prompts for one example (used only for the cost/request estimate)."""
    if mc.name == "probe_identity":
        from ..probe.identity import render_probe
        issuer = ds.cases[ex.case_id].issuer_name if (ds is not None and ex.case_id in ds.cases) else "Company"
        return [render_probe(ex.task, ex.inputs, issuer)[0]]
    if mc.name in AG2_DOC_METHODS or mc.name in AG2_T3_METHODS:
        from ..graph2 import pipeline as AP
        from ..graph2.verify import render_repair
        spine = ag2_spine_for(ds, ex) if mc.name in AG2_DOC_METHODS else None
        g = AP.build_graph(ex.task, ex.example_id, ex.inputs, spine)
        out = []
        if mc.name in AP.EXTRACTORS:
            out.append(AP.extract_prompt(g))
        # + room for the index records (<= ~400 tokens) that the decision block will carry
        dec = AP.decision_prompt(mc.name, ex.task, ex.inputs, g) + _filler(min(600, max_tokens // 2) + (400 if mc.name in AP.NEEDS_INDEX else 0))
        out.append(dec)
        if mc.name in AP.REPAIRS and mc.revise and mc.max_revision_rounds > 0:
            out.append(render_repair(dec, _filler(max_tokens // 2), ["y" * 240]))
        return out
    if mc.name == "rules_doc":
        from ..method.pipeline import rules_doc_prompt
        return [rules_doc_prompt(ex.task, ex.inputs, doc_context_for(ds, ex))]
    if mc.name in ("graph_facts", "graph_hierarchy", "audit_graph", "audit_graph_ext", "audit_graph_doc"):
        from ..graph import prompts as GP
        from ..graph.builder import build_deterministic_graph, extract_contemporaneous_context
        if mc.name == "audit_graph_doc":
            from ..graph.doc_context import to_extra_passages
            extra = to_extra_passages(doc_context_for(ds, ex))
        else:
            extra = (
                extract_contemporaneous_context(ds, ex, max_passages=mc.max_context_passages)
                if (mc.evidence_augmented and ds is not None) else None
            )
        g = build_deterministic_graph(ex.task, ex.inputs, extra_passages=extra, evidence_augmented=mc.evidence_augmented)
        if mc.name == "graph_facts":
            return [GP.render_graph_facts_prompt(ex.task, ex.inputs, g)]
        include_h = mc.name in ("audit_graph", "audit_graph_ext", "audit_graph_doc")
        p_ext = GP.render_extract_prompt(ex.task, ex.inputs, g, include_hypotheses=include_h, max_hypotheses=mc.max_hypotheses)
        p_dec = GP.render_decide_prompt(ex.task, ex.inputs, g, include_hypotheses=include_h) + _filler(max_tokens // 2)
        out = [p_ext, p_dec]
        if include_h and mc.revise and mc.max_revision_rounds > 0:
            p_rev = GP.render_revise_prompt(ex.task, p_dec, _filler(max_tokens // 2), ["y" * 240])
            out.extend([p_rev] * mc.max_revision_rounds)
        return out
    if mc.name == "concepts":
        from ..method.pipeline import concepts_task_prompt
        return [concepts_task_prompt(ex.task, ex.inputs, mc.concept_suggestion)[0]]
    if mc.name == "rules":
        return [MP.rules_prompt(ex.task, render_prompt(ex.task, ex.inputs))]
    if mc.name == "facts":
        from ..method.pipeline import _facts_prompt
        return [_facts_prompt(ex.inputs) if ex.task == "task1" else render_prompt(ex.task, ex.inputs)]
    fill = _filler(max_tokens)
    if ex.task == "task1":
        from ..audit.financials import analyze_task1
        f = MP.t1_fields(ex.inputs, analyze_task1(ex.inputs).facts_block())
        a, d = MP.render("t1_analyze", **f), MP.render("t1_decide", analysis=fill, **f)
    elif ex.task == "task2":
        a, d = MP.render("t2_analyze", passage=ex.inputs["passage"]), MP.render("t2_decide", passage=ex.inputs["passage"], analysis=fill)
    else:
        a = MP.render("t3_analyze", text=ex.inputs["misconduct_description"])
        d = MP.t3_decide(ex.inputs["misconduct_description"], fill, "A rule-based reading suggests X." * 3)
    out = [a] + [d] * mc.votes
    if mc.revise:
        out.append(MP.render("revise", defects="- " + "y" * 300, task_prompt=d, answer=fill))
    return out


def build_method_plan(cfg: ExperimentConfig, ds: Dataset, allow_unreviewed_dev: bool, dry_run: bool) -> Plan:
    plan = build_plan(cfg, ds, allow_unreviewed_dev, dry_run)
    mc_method: MethodConfig = cfg.method
    if mc_method is None or mc_method.name == "baseline":
        return plan
    mc = cfg.model or ModelConfig(model="dry-run/stub")
    est_prompts = [p for ex in plan.examples for p in estimate_prompts(mc_method, ex, mc.max_tokens, ds=ds)]
    est = estimate_run(est_prompts, mc, cfg.pricing, cfg.max_requests, cfg.max_cost_usd, False)
    est.update(method=mc_method.public_dict(), n_examples=len(plan.examples),
               max_calls_per_example={t: mc_method.max_calls_per_example(t) for t in cfg.tasks},
               request_count_note="n_requests_planned is the WORST CASE over all examples (every vote and revision round each)")
    plan.estimate = est
    id_parts = {"est": est["estimate_id"], "ds": plan.dataset_sha, "cfg": cfg.config_hash(), "tmpl": prompt_template_hash(), **_t4_tmpl(cfg),
                "method": mc_method.public_dict(), "mode": cfg.mode}
    if mc_method.name in DOC_METHODS:
        est["doc_context_sha256"] = doc_contexts(ds)[1]  # the frozen model-visible context is part of what is approved
        id_parts["doc_ctx"] = est["doc_context_sha256"]
    if mc_method.name in AG2_DOC_METHODS:
        est["ag2_spine_sha256"] = ag2_spines(ds)[1]
        id_parts["ag2_spine"] = est["ag2_spine_sha256"]
    if mc_method.reuse_extraction_run:
        # The reused index is the output of the SAME model's already-approved ag2/ag2_t3 run (its directory, which
        # embeds that run's plan id, is in the config and hence in this plan id). Its sha256 is recorded, not hashed
        # into the plan id, so both plans can be approved before either runs; execution refuses missing indexes.
        try:
            idx, sha = frozen_indexes(mc_method.reuse_extraction_run)
            missing = [e.example_id for e in plan.examples if e.example_id not in idx]
            est["reused_index_sha256"] = sha
            est["reused_index_missing"] = len(missing)
        except FileNotFoundError:
            est["reused_index_sha256"] = "pending: run the extraction condition first"
    plan.plan_id = hash_obj(id_parts)[:16]
    banner = BANNER_AUGMENTED.format(name=mc_method.name) if mc_method.evidence_augmented else BANNER_METHOD.format(name=mc_method.name)
    if mc_method.name == "probe_identity":
        banner = "CONTAMINATION PROBE RUN: masked-company identification; not a task condition, never scored as one"
    plan.banners = [*plan.banners, banner]
    return plan


def _complete_step(backend: Backend, prompt: str, mc: ModelConfig, task: str, step: str) -> ModelResponse:
    try:
        return backend.complete(prompt, mc, task=task, step=step)  # type: ignore[call-arg]
    except TypeError:
        try:
            return backend.complete(prompt, mc, task=task)  # type: ignore[call-arg]
        except TypeError:
            return backend.complete(prompt, mc)


def _aggregate(steps: list[Any]) -> dict[str, Any]:
    rs = [s.response for s in steps]
    known = [r.cost_usd for r in rs if r.cost_usd is not None]
    usage: dict[str, int] = {}
    for r in rs:
        for k in ("prompt_tokens", "completion_tokens", "total_tokens"):
            usage[k] = usage.get(k, 0) + int((r.usage or {}).get(k, 0) or 0)
    last = rs[-1] if rs else None
    return {"model_requested": last.model_requested if last else None, "model_returned": last.model_returned if last else None,
            "provider": last.provider if last else None, "finish_reason": last.finish_reason if last else None, "usage": usage,
            "cost_usd": sum(known) if rs and len(known) == len(rs) else None, "cost_usd_known_partial": sum(known),
            "n_calls": len(rs), "latency_s": round(sum(r.latency_s or 0 for r in rs), 3), "attempts": sum(r.attempts for r in rs),
            "request_hash": hash_obj([r.request_hash for r in rs]), "from_cache": bool(rs) and all(r.from_cache for r in rs),
            "dry_run": bool(rs) and all(r.dry_run for r in rs), "model_mismatch": any(r.model_mismatch for r in rs),
            "error": next((r.error for r in rs if r.error), None), "http_status": last.http_status if last else None,
            "retry_log": [x for r in rs for x in r.retry_log], "response_id": last.response_id if last else None}


def execute_method(cfg: ExperimentConfig, ds: Dataset, plan: Plan, backend: Backend, run_dir: Path, dry_run: bool,
                   max_consecutive_errors: int = 3, max_new_examples: int | None = None) -> dict[str, Any]:
    mc = cfg.model or ModelConfig(model="dry-run/stub")
    meth: MethodConfig = cfg.method
    run_dir.mkdir(parents=True, exist_ok=True)
    pred_p, raw_p, mp_p = run_dir / "predictions.jsonl", run_dir / "raw_responses.jsonl", run_dir / "method_prompts.jsonl"
    if not (run_dir / "gold_records.jsonl").exists():
        for ex0 in sorted(plan.examples, key=lambda e: e.example_id):
            g = plan.gold[ex0.example_id]
            append_jsonl(run_dir / "gold_records.jsonl", {"example_id": ex0.example_id, "task": ex0.task, "label": g["label"],
                                                          "explanation": g["explanation"], "label_source": g["source"],
                                                          "review_status": ex0.review_status.value, "dataset_version": cfg.dataset_version})
    done = {o["example_id"]: o for _, o in read_jsonl(pred_p)} if pred_p.exists() else {}
    spent = sum(o["response"].get("cost_usd_known_partial") or o["response"].get("cost_usd") or 0.0 for o in done.values())
    n_requests = sum(o["response"].get("n_calls", 1) for o in done.values())
    new_examples, consecutive_err, stop_reason = 0, 0, None
    for ex in sorted(plan.examples, key=lambda e: e.example_id):
        if ex.example_id in done:
            continue
        if max_new_examples is not None and new_examples >= max_new_examples:
            stop_reason = f"stopped after {new_examples} new example(s) this invocation (--limit)"
            break
        worst = meth.max_calls_per_example(ex.task)
        if cfg.max_requests is not None and n_requests + worst > cfg.max_requests:
            stop_reason = f"max_requests would be exceeded ({n_requests} used + up to {worst} for the next example > {cfg.max_requests})"
            break
        if not dry_run and cfg.max_cost_usd is not None and spent >= cfg.max_cost_usd:
            stop_reason = f"cumulative reported cost ${spent:.4f} >= max_cost_usd"
            break
        calls: list[ModelResponse] = []

        def call(step: str, prompt: str, overrides: dict[str, Any]) -> ModelResponse:
            m = mc
            if overrides:
                seed = mc.seed if "seed_offset" not in overrides else (mc.seed or 0) + 1 + int(overrides["seed_offset"])
                m = dataclasses.replace(mc, temperature=overrides.get("temperature", mc.temperature), seed=seed)
            resp = _complete_step(backend, prompt, m, ex.task, step)
            calls.append(resp)
            append_jsonl(raw_p, {"example_id": ex.example_id, "kind": "method_step", "step": step, "response": resp.to_dict()})
            append_jsonl(mp_p, {"example_id": ex.example_id, "step": step, "prompt_sha256": sha256_text(prompt), "prompt": prompt,
                                "temperature": m.temperature, "seed": m.seed})
            if resp.model_mismatch and mc.strict_model_match:
                raise ModelMismatch(f"returned model {resp.model_returned!r} != requested {mc.model!r} (strict_model_match)")
            return resp

        extra_passages = None
        doc_ctx = None
        spine_row = None
        frozen_text = None
        if meth.name in AG2_DOC_METHODS:
            spine_row = ag2_spine_for(ds, ex)
            extra_passages = [{"text": u["text"]} for u in spine_row.get("units", [])]  # grounding = model-visible context
        if meth.reuse_extraction_run:
            frozen = frozen_indexes(meth.reuse_extraction_run)[0]
            if ex.example_id not in frozen:
                stop_reason = f"no frozen index for {ex.example_id} in {meth.reuse_extraction_run} (finish that run first)"
                break
            # The extractor run recorded this example but its index call returned no text (e.g. a provider refusal):
            # that run decided over an EMPTY index, so the reuse condition does too ("" parses exactly like None).
            frozen_text = frozen[ex.example_id] or ""
        if meth.name in DOC_METHODS:
            from ..graph.doc_context import to_extra_passages
            doc_ctx = doc_context_for(ds, ex)
            extra_passages = to_extra_passages(doc_ctx)  # explanation grounding sees exactly the model-visible context
        elif meth.evidence_augmented and meth.name not in AG2_DOC_METHODS:
            from ..graph.builder import extract_contemporaneous_context
            extra_passages = extract_contemporaneous_context(ds, ex, max_passages=meth.max_context_passages)

        try:
            res = run_method(meth, ex.task, ex.inputs, call, cfg.parse_mode, extra_passages=extra_passages, doc_context=doc_ctx,
                             example_id=ex.example_id, ag2_spine=spine_row, frozen_index_text=frozen_text,
                             probe_issuer=ds.cases[ex.case_id].issuer_name if meth.name == "probe_identity" and ex.case_id in ds.cases else None)
        except FatalAPIError as exc:
            stop_reason = f"fatal API error: {exc}"
            n_requests += len(calls)
            break
        except ModelMismatch as exc:
            stop_reason = str(exc)
            n_requests += len(calls)
            break
        n_requests += len(res.steps)
        new_examples += 1
        spent += sum(s.response.cost_usd or 0.0 for s in res.steps)
        failed = [s for s in res.steps if is_transport_failure(s.response)]
        if failed:
            # A step got no model output after all retries: the example is not scored now (no silent degradation);
            # it is logged and retried when the same command is re-run.
            append_jsonl(run_dir / "api_failures.jsonl", {"example_id": ex.example_id, "steps": [s.step for s in failed],
                                                         "error": failed[0].response.error, "at": utc_now_iso()})
            consecutive_err += 1
            if consecutive_err >= max_consecutive_errors:
                stop_reason = f"{consecutive_err} consecutive examples with API failures; last: {failed[0].response.error} (re-run to retry)"
                break
            continue
        if not (run_dir / "prompts.jsonl").exists() or ex.example_id not in {o["example_id"] for _, o in read_jsonl(run_dir / "prompts.jsonl")}:
            append_jsonl(run_dir / "prompts.jsonl", {"example_id": ex.example_id, "task": ex.task, "prompt": res.first_prompt,
                                                    "prompt_sha256": sha256_text(res.first_prompt), "note": "first step; all steps in method_prompts.jsonl"})
        parsed = parse_output(ex.task, res.final_text, cfg.parse_mode)
        if meth.name == "probe_identity":
            parsed.invalid_reason = "probe_run_not_a_task_answer"
        agg = _aggregate(res.steps)
        if agg["finish_reason"] == "length" and not parsed.ok:
            parsed.invalid_reason = f"truncated:{parsed.invalid_reason}"
        g = plan.gold[ex.example_id]
        expl_inputs = dict(ex.inputs)
        if extra_passages:
            expl_inputs["_augmented_context"] = "\n".join(p["text"] for p in extra_passages)
        conf_pos = (res.graph or {}).get("confidence_positive")
        row = {
            "example_id": ex.example_id, "task": ex.task, "gold_label": g["label"], "gold_explanation": g["explanation"],
            "gold_source": g["source"], "data_origin": ex.data_origin.value, "prompt_hash": sha256_text(res.decision_prompt or res.first_prompt),
            "valid": parsed.ok, "pred_label": parsed.label, "pred_explanation": parsed.explanation,
            "invalid_reason": parsed.invalid_reason if not parsed.ok else None, "response": agg, "repair": None,
            "confidence_positive": conf_pos,
            "explanation_check": check_explanation(ex.task, expl_inputs, parsed.label, parsed.explanation) if parsed.ok else None,
            "raw_text": res.final_text,  # final answer text (for votes: the composed majority answer); see afb evaluate --reparse
            "method": {"name": meth.name, "n_calls": len(res.steps), "votes": res.votes, "verification": res.verification,
                       "revision": res.revision, "rule_suggestion": res.rule_suggestion, "concepts": res.concepts,
                       "graph": res.graph, "notes": res.notes,
                       "steps": [{"step": s.step, "prompt_sha256": sha256_text(s.prompt), "finish_reason": s.response.finish_reason,
                                  "usage": s.response.usage, "cost_usd": s.response.cost_usd, "error": s.response.error,
                                  "parsed_ok": s.parsed is not None, "note": s.note} for s in res.steps]},
        }
        append_jsonl(pred_p, row)
        consecutive_err = consecutive_err + 1 if agg["error"] else 0
        if consecutive_err >= max_consecutive_errors:
            stop_reason = f"{consecutive_err} consecutive examples with API errors; last: {agg['error']}"
            break
    rows = [o for _, o in read_jsonl(pred_p)] if pred_p.exists() else []
    metrics = evaluate_rows(rows, cfg.eval_settings())
    metrics.update({"banner": plan.banners, "n_planned": len(plan.examples), "n_completed": len(rows), "stop_reason": stop_reason})
    atomic_write_text(run_dir / "metrics.json", json.dumps(metrics, indent=2, default=str))
    manifest = {
        "afbrecon_version": __version__, "created_at": utc_now_iso(), "run_name": cfg.name, "mode": cfg.mode, "banner": plan.banners,
        "dry_run": dry_run, "plan_id": plan.plan_id, "config_hash": cfg.config_hash(), "model_config": mc.public_dict(),
        "model_config_hash": mc.config_hash(), "prompt_template_hash": prompt_template_hash(), "method": meth.public_dict(),
        "method_template_hash": MP.method_template_hash(), "dataset_selection_sha": plan.dataset_sha, "n_examples": len(plan.examples),
        "selection_notes": plan.selection_notes, "estimate": plan.estimate, "stop_reason": stop_reason, "dataset_version": cfg.dataset_version,
        "code_sha256": code_hash(), "code_identification": "content hash of src/**/*.py + uv.lock",
        "example_ids": sorted(e.example_id for e in plan.examples),
        "review_status_of_examples": {e.example_id: e.review_status.value for e in plan.examples},
        "provider_controls": mc.provider, "requested_model": mc.model, "limit_semantics": "--limit counts examples for method runs",
    }
    atomic_write_text(run_dir / "manifest.json", json.dumps(manifest, indent=2, default=str))
    atomic_write_text(run_dir / "report.md", render_report(manifest, metrics, rows) + render_method_section(rows))
    return metrics


def render_method_section(rows: list[dict[str, Any]]) -> str:
    ms = [r["method"] for r in rows if r.get("method")]
    if not ms:
        return ""
    n = len(ms)
    calls = sum(m["n_calls"] for m in ms)
    rev = [m["revision"] for m in ms if m.get("revision")]
    acc = sum(1 for r in rev if r.get("accepted"))
    flips = sum(1 for r in rev if r.get("label_flipped") and r.get("accepted"))
    ties = sum(1 for m in ms if (m.get("votes") or {}).get("tie"))
    bad_steps = sum(1 for m in ms for s in m["steps"] if not s["parsed_ok"] and s["step"].endswith("_analyze"))
    L = ["", "## Method diagnostics", f"- examples: {n}; calls: {calls} (mean {calls / n:.2f} per example)",
         f"- verification triggered a revision on {len(rev)} example(s); revision accepted {acc}; label flipped by an accepted revision {flips}",
         f"- vote ties: {ties}; analysis steps not parseable as JSON (raw text passed on): {bad_steps}"]
    gs = [m["graph"] for m in ms if m.get("graph")]
    if gs:
        e_rates = [g["diagnostics"]["entity_grounding_rate"] for g in gs if (g.get("diagnostics") or {}).get("entity_grounding_rate") is not None]
        s_rates = [g["diagnostics"]["stated_grounding_rate"] for g in gs if (g.get("diagnostics") or {}).get("stated_grounding_rate") is not None]
        lb = sum(1 for g in gs if g.get("laundering_before") is True)
        la = sum(1 for g in gs if g.get("laundering_after") is True)
        deg = sum(1 for g in gs if (g.get("diagnostics") or {}).get("hierarchy_degenerate"))
        L.append(f"- TNS-AuditGraph examples: {len(gs)} (degenerate single-passage hierarchy: {deg})")
        if e_rates:
            L.append(f"- mean LLM entity quote-grounding rate: {sum(e_rates)/len(e_rates):.3f}")
        if s_rates:
            L.append(f"- mean LLM stated-relation quote-grounding rate: {sum(s_rates)/len(s_rates):.3f}")
        L.append(f"- hypothesis-laundering attempts: before revision={lb}, after revision={la}")
    return "\n".join(L) + "\n"
