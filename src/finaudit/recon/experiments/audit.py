"""Run provenance audit (offline, read-only): does every stored response map to the exact dataset version, rendered input,
request payload, source document bytes and quotation offsets that produced it?"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from ..datasets.store import load_dataset
from ..models.openrouter import ModelConfig, build_payload
from ..datasets.visibility import render_guarded_prompt
from ..methods.structured_facts import method_template_hash, render_method_prompt
from ..models.prompts import prompt_template_hash, render_prompt
from ..util import hash_obj, read_jsonl, sha256_bytes, sha256_text
from ..extraction.quotes import normalize_quote

JOIN = " [...] "


def _check(name: str, ok: bool, detail: str = "") -> dict[str, Any]:
    return {"check": name, "ok": bool(ok), "detail": detail}


def source_chain(ds, example) -> list[dict[str, Any]]:
    """Per evidence record of one example: raw bytes hash, text-version hash, and quote == extracted_text[start:end]."""
    out = []
    for eid in example.evidence_ids:
        ev = ds.evidence[eid]
        src = ds.sources[ev.source_id]
        raw = ds.raw_file(src)
        raw_ok = bool(raw and raw.is_file() and sha256_bytes(raw.read_bytes()) == src.sha256)
        text = ds.text_of(src)
        text_ok = bool(text is not None and sha256_text(text) == src.text_sha256)
        span_ok = bool(text is not None and ev.char_start is not None and ev.char_end is not None
                       and normalize_quote(text[ev.char_start:ev.char_end]) == normalize_quote(ev.quote) and ev.text_sha256 == src.text_sha256)
        out.append({"evidence_id": eid, "source_id": src.source_id, "kind": src.kind.value, "url": src.url, "accession": src.accession_number,
                    "document_date": src.document_date, "retrieved_at": src.retrieved_at, "sha256": src.sha256, "raw_bytes_match_sha256": raw_ok,
                    "text_version_matches": text_ok, "quote_matches_offsets": span_ok, "quote_status": ev.quote_status.value, "stored_role": ev.role.value,
                    "chars": len(ev.quote)})
    return out


def audit_run(run_dir: Path | str, dataset_root: Path | str | None = None) -> dict[str, Any]:
    run_dir = Path(run_dir)
    man = json.loads((run_dir / "manifest.json").read_text())
    ds = load_dataset(dataset_root or ("data/recon/" + man["dataset_version"]))
    checks: list[dict[str, Any]] = []
    ids = man["example_ids"]
    examples = {i: ds.examples[i] for i in ids if i in ds.examples}
    checks.append(_check("all manifest example_ids exist in dataset", len(examples) == len(ids), f"{len(examples)}/{len(ids)} in {ds.root}"))
    sha_now = hash_obj({e.example_id: e.model_dump(mode="json") for e in sorted(examples.values(), key=lambda e: e.example_id)})
    checks.append(_check("dataset examples unchanged since the run was planned (dataset_selection_sha)", sha_now == man["dataset_selection_sha"],
                         f"manifest {man['dataset_selection_sha'][:12]} vs recomputed {sha_now[:12]}"))
    checks.append(_check("prompt template unchanged", prompt_template_hash() == man["prompt_template_hash"], man["prompt_template_hash"][:12]))
    if man.get("method", "baseline") != "baseline":
        checks.append(_check("method template/lexicon unchanged since the run", method_template_hash(man["method"]) == man["method_template_hash"], str(man["method_template_hash"])[:12]))
    mcfg = man["model_config"]
    cfg = ModelConfig(**{k: v for k, v in mcfg.items()})
    prompts = {o["example_id"]: o for _, o in read_jsonl(run_dir / "prompts.jsonl")}
    preds = {o["example_id"]: o for _, o in read_jsonl(run_dir / "predictions.jsonl")}
    golds = {o["example_id"]: o for _, o in read_jsonl(run_dir / "gold_records.jsonl")}
    raws = {o["example_id"]: o["response"] for _, o in read_jsonl(run_dir / "raw_responses.jsonl") if o["kind"] == "original"}
    per_ex: list[dict[str, Any]] = []
    for eid, pr in preds.items():
        ex = examples[eid]
        method = man.get("method", "baseline")
        rendered = render_prompt(ex.task, ex.inputs) if method == "baseline" else render_method_prompt(method, ex.task, ex.inputs, ex.example_id)
        r = raws[eid]
        payload = build_payload(rendered, cfg, ex.task)
        c = [
            _check("rendered prompt == stored prompts.jsonl text", rendered == prompts[eid]["prompt"]),
            _check("sha256(rendered) == prompts.jsonl sha == predictions.prompt_hash", sha256_text(rendered) == prompts[eid]["prompt_sha256"] == pr["prompt_hash"]),
            _check("request_hash == hash(payload rebuilt from manifest model config + rendered prompt)", hash_obj(payload) == r["request_hash"], r["request_hash"][:12]),
            _check("model_returned == model requested", r["model_returned"] == cfg.model and not r["model_mismatch"], f"{r['model_returned']}"),
            _check("response had no error / was a live call", r["error"] is None and not r["dry_run"], f"from_cache={r['from_cache']} finish={r['finish_reason']}"),
            _check("gold record == dataset label (unreviewed draft, or human-reviewed gold for accepted items)",
                   (golds[eid]["label"] == ex.proposed_label and ex.review_status.value == "unreviewed" and golds[eid]["label_source"] == "UNREVIEWED_proposed")
                   or (ex.review_status.value == "accepted" and golds[eid]["label"] == ex.gold_label and golds[eid]["label_source"] != "UNREVIEWED_proposed")),
        ]
        chain = source_chain(ds, ex)
        c.append(_check("every evidence source: raw bytes hash, text version hash, quote offsets", all(x["raw_bytes_match_sha256"] and x["text_version_matches"] and x["quote_matches_offsets"] for x in chain)))
        field = {"task1": "management_attribution", "task2": "passage", "task3": "misconduct_description"}[ex.task]
        quotes = [normalize_quote(ds.evidence[e].quote) for e in ex.evidence_ids]
        parts = str(ex.inputs[field]).split(JOIN)
        c.append(_check("model-visible text == verbatim evidence quotes joined by ' [...] ' (no summary, no other text)",
                        all(any(p == q or normalize_quote(p) == q for q in quotes) for p in parts), f"{len(parts)} segment(s)"))
        per_ex.append({"example_id": eid, "task": ex.task, "case_id": ex.case_id, "prompt_sha256": sha256_text(rendered), "checks": c, "source_chain": chain,
                       "ok": all(x["ok"] for x in c)})
    checks.append(_check("every planned example has a stored response", set(preds) == set(ids) or bool(man.get("stop_reason")),
                         f"{len(preds)}/{len(ids)} completed; stop_reason={man.get('stop_reason')}"))
    return {"method": man.get("method", "baseline"), "run": run_dir.name, "requested_model": man["requested_model"], "dataset_version": man["dataset_version"], "plan_id": man["plan_id"],
            "run_level_checks": checks, "examples": per_ex, "ok": all(x["ok"] for x in checks) and all(e["ok"] for e in per_ex)}


def audit_runs(run_dirs: list[Path | str], dataset_root: Path | str | None = None) -> dict[str, Any]:
    runs = [audit_run(r, dataset_root) for r in run_dirs]
    by_ex: dict[str, set[str]] = {}
    for r in runs:
        for e in r["examples"]:
            by_ex.setdefault((e["example_id"], r.get("method", "baseline")), set()).add(e["prompt_sha256"])
    same = {f"{k[0]} [{k[1]}]": len(v) == 1 for k, v in by_ex.items()}  # identical prompt across models WITHIN a method
    return {"runs": runs, "identical_prompt_across_models": same, "ok": all(r["ok"] for r in runs) and all(same.values())}


def render_audit_markdown(a: dict[str, Any], ds, focus_case: str | None = None) -> str:
    L = ["# Provenance audit of stored dev runs (offline, read-only)", "",
         "Question: does every stored response map to the exact dataset version, rendered input, request payload, source bytes and quotation offsets that produced it? "
         "This audit checks hashes and offsets only; it does **not** make any label correct (all labels are still UNREVIEWED).", "",
         f"Overall: **{'ALL CHECKS PASS' if a['ok'] else 'FAILURES PRESENT'}**. Same rendered prompt hash across all models for each example: "
         + ", ".join(f"`{k}`={'yes' if v else 'NO'}" for k, v in a["identical_prompt_across_models"].items()), "",
         "| run | requested model | dataset | plan | examples audited | result |", "|---|---|---|---|---|---|"]
    for r in a["runs"]:
        L.append(f"| {r['run']} | `{r['requested_model']}` | {r['dataset_version']} | {r['plan_id']} | {len(r['examples'])} | {'PASS' if r['ok'] else 'FAIL'} |")
    r0 = a["runs"][0]
    L += ["", "## Checks performed per run / per example", ""] + [f"- {c['check']}" for c in r0["run_level_checks"]] + [f"- (per example) {c['check']}" for c in r0["examples"][0]["checks"]]
    if focus_case:
        case = ds.cases[focus_case]
        L += ["", f"## Focus: {case.issuer_name} ({case.aaer_number}), `{focus_case}`", "",
              f"CIK {case.cik}; event group `{case.event_group_id}`; AAER date {case.extra.get('aaer', {}).get('date')}; status of order: {case.extra.get('aaer', {}).get('status')}",
              f"CIK verification: {case.extra.get('cik_verification', {}).get('status')} ({case.extra.get('cik_verification', {}).get('method')}). Third-party (Hugging Face) text was used for discovery only.", ""]
        for r in a["runs"]:
            for e in r["examples"]:
                if e["case_id"] == focus_case:
                    L += [f"### Example `{e['example_id']}` ({e['task']}): prompt sha256 `{e['prompt_sha256'][:16]}…` (identical in every run that contains it)", "",
                          "| evidence | document | date | accession | source sha256 | raw bytes ok | text ver ok | quote == offsets | chars |", "|---|---|---|---|---|---|---|---|---|"]
                    for x in e["source_chain"]:
                        L.append(f"| {x['evidence_id']} | {x['kind']} | {x['document_date']} | {x['accession'] or '-'} | {x['sha256'][:12]} | {x['raw_bytes_match_sha256']} | {x['text_version_matches']} | {x['quote_matches_offsets']} | {x['chars']} |")
                    L += ["", "Retrieval URLs and times:"] + sorted({f"- {x['url']} (retrieved {x['retrieved_at']})" for x in e["source_chain"]}) + [""]
                    break
            else:
                continue
            break
    L += ["## What this does NOT establish", "- That the proposed labels are right (UNREVIEWED, LLM-drafted).", "- That the SEC order text was reproduced faithfully by the PDF-to-text step beyond exact substring agreement with the stored extraction (a human check against the PDF is part of review).", ""]
    return "\n".join(L)
