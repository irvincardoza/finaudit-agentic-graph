"""Plan and execute an evaluation run (dry-run offline, or live behind explicit gates)."""
from __future__ import annotations

import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .. import __version__
from ..datasets.store import Dataset, load_dataset
from ..datasets.visibility import VisibilityError, render_guarded_prompt
from ..datasets.validate import BLOCKING_CODES, formal_exclusions, validate_dataset
from ..models.dryrun import DryRunBackend
from ..models.estimate import check_start_allowed, estimate_run
from ..models.openrouter import (Backend, FatalAPIError, ModelConfig, ModelMismatch, ModelResponse, OpenRouterClient)
from ..methods.structured_facts import EXTRA_INFERENCE_CALLS, LEXICON_SHA256, method_template_hash, render_method_prompt
from ..methods.probability import score_key_for
from ..models.parse import parse_output
from ..models.prompts import TASK_LABEL_KEY, prompt_template_hash, render_prompt
from ..schemas import DataOrigin, TaskExample
from ..util import append_jsonl, atomic_write_text, hash_obj, read_jsonl, sha256_text, utc_now_iso
from .config import ExperimentConfig
from .evaluate_run import evaluate_rows

BANNER_DEV = "UNREVIEWED DEVELOPMENT RESULTS"
BANNER_SYNTH = "SYNTHETIC FIXTURE: SOFTWARE TEST ONLY, NOT RESEARCH RESULTS"
BANNER_DRY = "DRY RUN: STUB OUTPUTS, NOT MODEL RESULTS"
BANNER_REAL_DEV = "REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES"

REPAIR_PROMPT = ("The text below was meant to be a single JSON object with exactly the keys {keys}. "
                 "Return ONLY the corrected JSON object, changing nothing else.\n\n{raw}")


@dataclass
class Plan:
    examples: list[TaskExample]
    prompts: dict[str, str]
    gold: dict[str, dict[str, Any]]
    estimate: dict[str, Any]
    banners: list[str]
    plan_id: str
    dataset_sha: str
    selection_notes: list[str]



def _t4_tmpl(cfg) -> dict:
    """Task 4 template hash enters the plan id of Task 4 runs only (Task 1-3 plan ids unchanged)."""
    if "task4" not in (cfg.tasks or []):
        return {}
    from ..task4.prompts import task4_template_hash
    return {"tmpl4": task4_template_hash()}

def _gold_for(ex: TaskExample, mode: str) -> dict[str, Any]:
    if mode == "formal":
        return {"label": ex.gold_label, "explanation": ex.gold_explanation, "source": "reviewed_gold"}
    if ex.gold_label is not None:
        return {"label": ex.gold_label, "explanation": ex.gold_explanation, "source": "reviewed_gold"}
    return {"label": ex.proposed_label, "explanation": ex.proposed_explanation, "source": "UNREVIEWED_proposed"}


def build_plan(cfg: ExperimentConfig, ds: Dataset, allow_unreviewed_dev: bool, dry_run: bool) -> Plan:
    if cfg.mode == "development" and not allow_unreviewed_dev:
        raise SystemExit("mode='development' needs the explicit --allow-unreviewed-dev flag (formal runs reject unreviewed examples).")
    if cfg.mode == "formal" and allow_unreviewed_dev:
        raise SystemExit("--allow-unreviewed-dev contradicts mode='formal'.")
    if not (ds.root / "task_examples.jsonl").is_file():
        raise SystemExit(f"no dataset at {ds.root} (task_examples.jsonl missing). No source packet has been ingested yet: "
                         "run `afb import-packet <packet_dir> --out <dir>` first.")
    issues, quality = validate_dataset(ds)
    errs = [i for i in issues if i.severity == "error" and i.code in BLOCKING_CODES]
    if errs:
        raise SystemExit(f"dataset has {len(errs)} validation error(s); run `afb validate` first. First: {errs[0].code} {errs[0].ref}: {errs[0].message}")
    manifest = None
    if cfg.split:
        manifest = next((m for m in ds.splits.values() if m.split_id == cfg.split), None)
        if manifest is None:
            raise SystemExit(f"split manifest {cfg.split!r} not found")
    notes: list[str] = []
    chosen: list[TaskExample] = []
    for task in cfg.tasks:
        pool = [e for e in ds.examples.values() if e.task == task and not quality[e.example_id]]
        dropped_q = sum(1 for e in ds.examples.values() if e.task == task and quality[e.example_id])
        if cfg.mode == "formal":
            pool2 = [e for e in pool if not formal_exclusions(ds, e)]
            notes.append(f"{task}: {len(pool2)} formal-eligible of {len(pool)} quality-clean ({dropped_q} excluded by quality checks)")
            pool = pool2
        else:
            notes.append(f"{task}: {len(pool)} development-eligible ({dropped_q} excluded by quality checks)")
        if manifest is not None:
            pool = [e for e in pool if manifest.assignments.get(e.example_id) == "test"]
        if cfg.example_ids is not None:
            pool = [e for e in pool if e.example_id in cfg.example_ids]
        pool.sort(key=lambda e: sha256_text(f"{cfg.selection_seed}:{e.example_id}"))
        if cfg.max_examples_per_task is not None:
            pool = pool[: cfg.max_examples_per_task]
        chosen.extend(pool)
    if cfg.example_ids is not None:
        missing = sorted(set(cfg.example_ids) - {e.example_id for e in chosen})
        if missing:
            raise SystemExit(f"requested example_ids not eligible/selected (excluded by quality checks, wrong task list, or unknown): {missing}")
    if not chosen:
        raise SystemExit("no eligible examples. Formal runs need human-reviewed examples: export a review packet "
                         "(`afb review-export`), have it reviewed, then `afb review-import`.")
    mc = cfg.model or ModelConfig(model="dry-run/stub")
    try:
        prompts = {e.example_id: render_guarded_prompt(ds, e) for e in chosen}  # explicit per-example allowlist; fails closed
    except VisibilityError as exc:
        raise SystemExit(f"prompt rendering refused (fail closed): {exc}")
    if cfg.evidence_method != "baseline":  # same visibility-checked inputs, different evidence presentation; deterministic, no extra inference
        prompts = {e.example_id: render_method_prompt(cfg.evidence_method, e.task, e.inputs, e.example_id) for e in chosen}
    est = estimate_run(list(prompts.values()), mc, cfg.pricing, cfg.max_requests, cfg.max_cost_usd, cfg.repair_enabled)
    banners: list[str] = []
    if any(e.data_origin == DataOrigin.synthetic_fixture for e in chosen):
        banners.append(BANNER_SYNTH)
    if cfg.mode == "development" and any(formal_exclusions(ds, e) for e in chosen):
        banners.append(BANNER_DEV)
    if dry_run:
        banners.append(BANNER_DRY)
    elif cfg.mode == "development" and BANNER_DEV in banners:
        banners.append(BANNER_REAL_DEV)
    ds_sha = hash_obj({e.example_id: e.model_dump(mode="json") for e in sorted(chosen, key=lambda e: e.example_id)})
    plan_id = hash_obj({"est": est["estimate_id"], "ds": ds_sha, "cfg": cfg.config_hash(), "tmpl": prompt_template_hash(), **_t4_tmpl(cfg),
                        "mode": cfg.mode, **({"method": cfg.evidence_method, "mtmpl": method_template_hash(cfg.evidence_method)} if cfg.evidence_method != "baseline" else {})})[:16]
    return Plan(chosen, prompts, {e.example_id: _gold_for(e, cfg.mode) for e in chosen}, est, banners, plan_id, ds_sha, notes)


def is_transport_failure(r: ModelResponse) -> bool:
    """True when retries were exhausted without any model output (HTTP 408/429/5xx, network, provider errors)."""
    return bool(r.error) and str(r.error).startswith(("gave_up:", "body_error_")) and not (r.text or "").strip()


def _usage_row(r: ModelResponse) -> dict[str, Any]:
    return {k: getattr(r, k) for k in ("model_requested", "model_returned", "provider", "finish_reason", "usage", "cost_usd",
                                       "latency_s", "attempts", "request_hash", "from_cache", "dry_run", "model_mismatch",
                                       "error", "http_status", "retry_log", "response_id")}


def _complete(backend: Backend, prompt: str, mc: ModelConfig, task: str) -> ModelResponse:
    try:
        return backend.complete(prompt, mc, task=task)  # type: ignore[call-arg]
    except TypeError:
        return backend.complete(prompt, mc)


def code_hash() -> str:
    """No Git repository exists, so code is identified by a content hash of src/**/*.py + uv.lock."""
    import hashlib
    root = Path(__file__).resolve().parents[4]
    h = hashlib.sha256()
    for f in sorted((root / "src").rglob("*.py")) + [root / "uv.lock"]:
        if f.is_file():
            h.update(str(f.relative_to(root)).encode() + b"\0" + f.read_bytes())
    return h.hexdigest()


def execute(cfg: ExperimentConfig, ds: Dataset, plan: Plan, backend: Backend, run_dir: Path, dry_run: bool,
            max_consecutive_errors: int = 3, max_new_requests: int | None = None,
            stop_on_reasoning: bool = False, max_consecutive_invalid: int | None = None) -> dict[str, Any]:
    mc = cfg.model or ModelConfig(model="dry-run/stub")
    run_dir.mkdir(parents=True, exist_ok=True)
    pred_p, raw_p = run_dir / "predictions.jsonl", run_dir / "raw_responses.jsonl"
    if not (run_dir / "prompts.jsonl").exists():
        for ex0 in sorted(plan.examples, key=lambda e: e.example_id):
            append_jsonl(run_dir / "prompts.jsonl", {"example_id": ex0.example_id, "task": ex0.task, "prompt": plan.prompts[ex0.example_id], "prompt_sha256": sha256_text(plan.prompts[ex0.example_id])})
            append_jsonl(run_dir / "gold_records.jsonl", {"example_id": ex0.example_id, "task": ex0.task, "label": plan.gold[ex0.example_id]["label"], "explanation": plan.gold[ex0.example_id]["explanation"],
                                                         "label_source": plan.gold[ex0.example_id]["source"], "review_status": ex0.review_status.value, "dataset_version": cfg.dataset_version})
    new_requests = 0
    done = {o["example_id"]: o for _, o in read_jsonl(pred_p)} if pred_p.exists() else {}
    spent = sum((o["response"].get("cost_usd") or 0.0) + ((o.get("repair") or {}).get("response", {}).get("cost_usd") or 0.0)
                for o in done.values())
    n_requests = len(done)
    consecutive_err = 0
    consecutive_invalid = 0
    stop_reason = None
    for ex in sorted(plan.examples, key=lambda e: e.example_id):
        if ex.example_id in done:
            continue
        if max_new_requests is not None and new_requests >= max_new_requests:
            stop_reason = f"stopped after {new_requests} new request(s) this invocation (--limit)"
            break
        if cfg.max_requests is not None and n_requests >= cfg.max_requests:
            stop_reason = "max_requests reached"
            break
        if not dry_run and cfg.max_cost_usd is not None and spent >= cfg.max_cost_usd:
            stop_reason = f"cumulative reported cost ${spent:.4f} >= max_cost_usd"
            break
        prompt = plan.prompts[ex.example_id]
        try:
            resp = _complete(backend, prompt, mc, ex.task)
        except FatalAPIError as exc:
            stop_reason = f"fatal API error: {exc}"
            break
        n_requests += 1
        new_requests += 1
        append_jsonl(raw_p, {"example_id": ex.example_id, "kind": "original", "response": resp.to_dict()})
        if is_transport_failure(resp):
            # No model output exists (rate limit / 5xx / network after all retries). Not a prediction: it is logged in
            # api_failures.jsonl, counted in the report, and retried when the same command is re-run.
            append_jsonl(run_dir / "api_failures.jsonl", {"example_id": ex.example_id, "error": resp.error, "at": utc_now_iso()})
            consecutive_err += 1
            if consecutive_err >= max_consecutive_errors:
                stop_reason = f"{consecutive_err} consecutive API failures; last: {resp.error} (re-run the same command to retry)"
                break
            continue
        if resp.model_mismatch and mc.strict_model_match:
            stop_reason = f"returned model {resp.model_returned!r} != requested {mc.model!r} (strict_model_match)"
            row = _row(ex, plan, prompt, resp, parse_output(ex.task, None), None)
            append_jsonl(pred_p, row)
            break
        parsed = parse_output(ex.task, resp.text, cfg.parse_mode, score_key_for(cfg.evidence_method))
        if resp.finish_reason == "length" and not parsed.ok:
            parsed.invalid_reason = f"truncated:{parsed.invalid_reason}"
        repair = None
        if cfg.repair_enabled and not parsed.ok and resp.text and resp.error is None:
            keys = '"' + '", "'.join([TASK_LABEL_KEY[ex.task], "explanation"]) + '"'
            rr = _complete(backend, REPAIR_PROMPT.format(keys=keys, raw=resp.text), mc, ex.task)
            n_requests += 1
            append_jsonl(raw_p, {"example_id": ex.example_id, "kind": "repair", "response": rr.to_dict()})
            rp = parse_output(ex.task, rr.text, cfg.parse_mode)
            repair = {"valid": rp.ok, "pred_label": rp.label, "pred_explanation": rp.explanation,
                      "invalid_reason": rp.invalid_reason, "response": _usage_row(rr)}
            spent += rr.cost_usd or 0.0
        spent += resp.cost_usd or 0.0
        append_jsonl(pred_p, _row(ex, plan, prompt, resp, parsed, repair))
        consecutive_err = consecutive_err + 1 if resp.error else 0
        if consecutive_err >= max_consecutive_errors:
            stop_reason = f"{consecutive_err} consecutive API errors; last: {resp.error}"
            break
        if stop_on_reasoning and _used_reasoning(resp):
            stop_reason = "HOLD: reasoning output/tokens detected in the response (no reasoning setting was requested); the response is retained, the run stops"
            break
        consecutive_invalid = 0 if parsed.ok else consecutive_invalid + 1
        if max_consecutive_invalid is not None and consecutive_invalid >= max_consecutive_invalid:
            stop_reason = f"{consecutive_invalid} consecutive format-invalid responses (stop rule); responses retained, no repair attempted"
            break
    rows = [o for _, o in read_jsonl(pred_p)] if pred_p.exists() else []
    metrics = evaluate_rows(rows, cfg.eval_settings())
    metrics.update({"banner": plan.banners, "n_planned": len(plan.examples), "n_completed": len(rows), "stop_reason": stop_reason})
    atomic_write_text(run_dir / "metrics.json", json.dumps(metrics, indent=2, default=str))
    manifest = {
        "afbrecon_version": __version__, "created_at": utc_now_iso(), "run_name": cfg.name, "mode": cfg.mode,
        "banner": plan.banners, "dry_run": dry_run, "plan_id": plan.plan_id, "config_hash": cfg.config_hash(),
        "model_config": mc.public_dict(), "model_config_hash": mc.config_hash(), "prompt_template_hash": prompt_template_hash(),
        "dataset_selection_sha": plan.dataset_sha, "n_examples": len(plan.examples), "selection_notes": plan.selection_notes,
        "estimate": plan.estimate, "stop_reason": stop_reason, "dataset_version": cfg.dataset_version, "code_sha256": code_hash(),
        "git": git_revision(), "code_identification": "content hash of src/**/*.py + uv.lock (code_sha256); git commit recorded under 'git'", "example_ids": sorted(e.example_id for e in plan.examples),
        "review_status_of_examples": {e.example_id: e.review_status.value for e in plan.examples},
        "provider_controls": mc.provider, "requested_model": mc.model,
        "output_mode": {"none": "prompt_only_json (paper-style)", "json_object": "json_object", "json_schema": "json_schema_strict (schema-constrained)"}[mc.response_format],
        "parse_mode": cfg.parse_mode, "method": cfg.evidence_method, "method_template_hash": method_template_hash(cfg.evidence_method) if cfg.evidence_method != "baseline" else None,
        "method_lexicon_sha256": LEXICON_SHA256 if cfg.evidence_method != "baseline" else None,
        "extra_inference_calls_for_method": EXTRA_INFERENCE_CALLS if cfg.evidence_method != "baseline" else 0,
    }
    atomic_write_text(run_dir / "manifest.json", json.dumps(manifest, indent=2, default=str))
    atomic_write_text(run_dir / "report.md", render_report(manifest, metrics, rows))
    return metrics


def _used_reasoning(resp: ModelResponse) -> bool:
    raw = resp.raw or {}
    msg = ((raw.get("choices") or [{}])[0].get("message") or {})
    det = (resp.usage or {}).get("completion_tokens_details") or {}
    return bool(msg.get("reasoning") or msg.get("reasoning_details") or (det.get("reasoning_tokens") or 0) > 0)


def git_revision() -> dict[str, Any]:
    """Best-effort git identification for the manifest (no network)."""
    import subprocess
    root = Path(__file__).resolve().parents[4]
    try:
        rev = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True, timeout=10).stdout.strip()
        dirty = bool(subprocess.run(["git", "status", "--porcelain", "--", "src", "configs", "uv.lock"], cwd=root, capture_output=True, text=True, timeout=10).stdout.strip())
        return {"commit": rev or None, "tracked_code_or_configs_dirty": dirty}
    except Exception:  # noqa: BLE001
        return {"commit": None, "tracked_code_or_configs_dirty": None}


def _row(ex: TaskExample, plan: Plan, prompt: str, resp: ModelResponse, parsed: Any, repair: Any) -> dict[str, Any]:
    g = plan.gold[ex.example_id]
    return {
        "example_id": ex.example_id, "task": ex.task, "gold_label": g["label"], "gold_explanation": g["explanation"],
        "gold_source": g["source"], "data_origin": ex.data_origin.value, "prompt_hash": sha256_text(prompt),
        "valid": parsed.ok, "pred_label": parsed.label, "pred_explanation": parsed.explanation,
        **({"confidence_positive": parsed.score} if parsed.score is not None else {}),
        "invalid_reason": parsed.invalid_reason if not parsed.ok else None,
        "response": _usage_row(resp), "repair": repair,
        "explanation_check": _expl_check(ex, parsed),
        "raw_text": resp.text,  # kept verbatim so a run can be re-scored with another parse mode (afb evaluate --reparse)
    }


def _expl_check(ex: TaskExample, parsed: Any) -> dict[str, Any] | None:
    """Explanation-faithfulness diagnostic (amounts/periods not in the input); same function for every condition."""
    if not parsed.ok:
        return None
    from ..method.verify import check_explanation
    return check_explanation(ex.task, ex.inputs, parsed.label, parsed.explanation)


def _f(x: Any) -> str:
    return "n/a" if x is None else f"{x:.3f}"


def render_report(manifest: dict[str, Any], m: dict[str, Any], rows_for_report: list[dict[str, Any]] | None = None) -> str:
    L: list[str] = []
    for b in manifest["banner"]:
        L += [f"# {b}", ""]
    L += [f"Run `{manifest['run_name']}`  mode={manifest['mode']}  plan={manifest['plan_id']}",
          f"Output mode: {manifest.get('output_mode', 'prompt_only_json (paper-style)')} · method: {manifest.get('method', 'baseline')} · parse mode: {manifest.get('parse_mode', 'strict')}",
          f"Requested model: `{manifest['model_config']['model']}`  prompt-template hash: `{manifest['prompt_template_hash'][:12]}`",
          f"Completed {m['n_completed']}/{m['n_planned']}" + (f"; STOPPED: {m['stop_reason']}" if m.get("stop_reason") else ""), "",
          "Published AuditFraudBench scores are context only; this is a different, reconstructed dataset.", ""]
    for task, t in m["tasks"].items():
        if task == "task4":  # set-valued labels (task4/scoring.py)
            L += [f"## task4 (n={t['n']})", f"- direction-aware set F1 (mean) {_f(t['f1_directed_mean'])}; accounts-only F1 {_f(t['f1_accounts_mean'])}; "
                  f"exact match {_f(t['exact_match'])}; invalid {t['n_invalid']}",
                  f"- majority-set baseline {t['baselines']['majority_set']['set']}: F1 {_f(t['baselines']['majority_set']['f1_directed_mean'])}", ""]
            continue
        c = t["classification"]
        L += [f"## {task} (n={t['n']})", f"- accuracy {_f(c['accuracy'])}; invalid {c['n_invalid']} ({_f(c['invalid_rate'])}); policy `{c['invalid_policy']}`",
              f"- macro-F1 primary (`{c['primary_universe']}`) {_f(c['macro_f1'])}; by universe: "
              + ", ".join(f"{k}={_f(v)}" for k, v in c["macro_f1_by_universe"].items())]
        if "binary_diagnostic" in c:
            L.append(f"- binary positive-class ({c['binary_diagnostic']['positive_label']}) F1 diagnostic: {_f(c['binary_diagnostic']['positive_class_f1'])}")
        if c["single_class_gold"]:
            L.append("- WARNING single-class gold: macro-F1 includes an unsupported class; interpret with the binary diagnostic")
        for key, e in t["explanation"].items():
            r1, rl = e["scores"]["rouge1"]["fmeasure"], e["scores"]["rougeL"]["fmeasure"]
            L.append(f"- ROUGE ({key}; n_cond={e['n_conditional']}/{e['n_scorable']}, no-gold-expl={e['n_no_gold_explanation']}): "
                     f"R1 cond {_f(r1['conditional'])} gated {_f(r1['gated'])}; RL cond {_f(rl['conditional'])} gated {_f(rl['gated'])}")
        for bn, b in t["baselines"].items():
            L.append(f"- baseline {bn}: accuracy {_f(b['accuracy'])}, macro-F1 {_f(b['macro_f1'])}"
                     + (" (oracle on eval set)" if b.get("oracle_on_eval_set") else ""))
        if t["invalid_reasons"]:
            L.append(f"- invalid reasons: {t['invalid_reasons']}")
        fa = t.get("explanation_faithfulness") or {}
        if fa.get("n_checked"):
            L.append(f"- explanation faithfulness (lower is better): unsupported amounts {_f(fa['unsupported_amount_rate'])}, "
                     f"unsupported periods {_f(fa['unsupported_period_rate'])} (n={fa['n_checked']} valid explanations)")
        L.append("")
    if rows_for_report:
        L += ["## Per-example results (gold = " + ("UNREVIEWED proposed label; provisional" if any(r["gold_source"] != "reviewed_gold" for r in rows_for_report) else "reviewed gold") + ")", "",
              "| example | task | gold/proposed | model answer | valid | correct | finish | cost USD | latency s |", "|---|---|---|---|---|---|---|---|---|"]
        for r in rows_for_report:
            resp = r["response"]
            L.append(f"| {r['example_id']} | {r['task']} | {r['gold_label']} | {r['pred_label'] if r['valid'] else 'INVALID: ' + str(r['invalid_reason'])} | {r['valid']} | "
                     f"{(r['pred_label'] == r['gold_label']) if r['valid'] else False} | {resp.get('finish_reason')} | {resp.get('cost_usd') if resp.get('cost_usd') is not None else 'unknown'} | {resp.get('latency_s')} |")
        L.append("")
    u = m["usage"]
    L += ["## Usage", f"- original calls: {u['original_calls']}", f"- repair calls (separate): {u['repair_calls']}",
          f"- model mismatches: {m['model_mismatch_count']}"]
    return "\n".join(L) + "\n"


def make_backend(dry_run: bool, cfg: ExperimentConfig, run_dir: Path) -> Backend:
    if dry_run:
        return DryRunBackend()  # type: ignore[return-value]
    from ..util import load_dotenv
    load_dotenv(".env")
    reuse = list((cfg.raw.get("experiment") or {}).get("reuse_cache_dirs", []))
    return OpenRouterClient(cache_dir=run_dir / "cache", readonly_cache_dirs=reuse)  # type: ignore[return-value]
