"""Offline re-analysis of a stored run: NO model call, NO repair, original strict results are never overwritten.

Reads raw_responses.jsonl (original calls only) and predictions.jsonl, re-parses the stored text under a named parse mode
(default ``fence_tolerant`` = exactly one complete outer Markdown fence may be removed; JSON, required keys, types and allowed
values are still enforced) and writes ``analysis_<mode>.json`` / ``.md`` NEXT TO the original files.
"""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
from typing import Any

from ..experiments.evaluate_run import evaluate_rows
from ..methods.probability import score_key_for
from ..models.parse import parse_output
from ..models.prompts import DECLARED_LABELS
from ..util import atomic_write_text, read_jsonl

BANNER = "REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES: tiny sample, no ranking implied"


def _original_texts(run_dir: Path) -> dict[str, str | None]:
    out: dict[str, str | None] = {}
    for _, o in read_jsonl(run_dir / "raw_responses.jsonl"):
        if o.get("kind") == "original":
            out[o["example_id"]] = (o.get("response") or {}).get("text")
    return out


def reparse_rows(run_dir: Path, mode: str) -> list[dict[str, Any]]:
    """Copy of the stored prediction rows with validity/label/explanation recomputed from the STORED raw text under ``mode``."""
    texts = _original_texts(run_dir)
    man_p = run_dir / "manifest.json"
    skey = score_key_for(json.loads(man_p.read_text()).get("method")) if man_p.exists() else None
    rows: list[dict[str, Any]] = []
    for _, r in read_jsonl(run_dir / "predictions.jsonl"):
        p = parse_output(r["task"], texts.get(r["example_id"]), mode, skey)
        n = dict(r)
        if p.score is not None:
            n["confidence_positive"] = p.score
        n.update(valid=p.ok, pred_label=p.label if p.ok else None, pred_explanation=p.explanation if p.ok else None,
                 invalid_reason=None if p.ok else p.invalid_reason, repair=None, fence_removed=p.fence_removed)
        rows.append(n)
    return rows


def format_compliance(strict_rows: list[dict], alt_rows: list[dict]) -> dict[str, Any]:
    """Output-format compliance, reported separately from answer correctness."""
    n = len(strict_rows)
    s_ok = sum(1 for r in strict_rows if r["valid"])
    a_ok = sum(1 for r in alt_rows if r["valid"])
    return {"n": n, "strict_valid": s_ok, "strict_valid_rate": s_ok / n if n else None,
            "alt_valid": a_ok, "alt_valid_rate": a_ok / n if n else None,
            "fence_wrapped_but_otherwise_valid": sum(1 for r in alt_rows if r.get("fence_removed")),
            "invalid_after_alt": n - a_ok,
            "invalid_reasons_strict": dict(Counter(r["invalid_reason"] for r in strict_rows if not r["valid"])),
            "invalid_reasons_alt": dict(Counter(r["invalid_reason"] for r in alt_rows if not r["valid"]))}


def answer_summary(task: str, rows: list[dict]) -> dict[str, Any]:
    """Substantive accuracy and class counts, for one parse mode (invalid outputs count as wrong)."""
    n = len(rows)
    valid = [r for r in rows if r["valid"]]
    correct = sum(1 for r in valid if r["pred_label"] == r["gold_label"])
    declared = DECLARED_LABELS[task]
    key = lambda l: ("true" if l else "false") if isinstance(l, bool) else str(l)
    gold_c = Counter(key(r["gold_label"]) for r in rows)
    pred_c = Counter(key(r["pred_label"]) for r in valid)
    return {"n": n, "n_valid": len(valid), "n_correct": correct,
            "accuracy_all_invalid_wrong": correct / n if n else None,
            "accuracy_valid_only": correct / len(valid) if valid else None,
            "gold_support": {key(l): gold_c.get(key(l), 0) for l in declared},
            "predicted_counts": {key(l): pred_c.get(key(l), 0) for l in declared},
            "n_classes_represented_in_gold": sum(1 for l in declared if gold_c.get(key(l), 0) > 0), "n_classes_declared": len(declared)}


def explain_f1_gap(task: str, cls: dict[str, Any]) -> dict[str, Any]:
    """Exactly why fixed-class and represented-class macro-F1 differ."""
    per = cls["per_class"]
    rep = cls["class_universes"]["gold_present"]
    decl = cls["class_universes"]["declared"]
    unrep = [c for c in decl if c not in rep]
    s_rep = sum(per[c]["f1"] for c in rep)
    s_unrep = sum(per[c]["f1"] for c in unrep)
    f_decl, f_rep = cls["macro_f1_by_universe"]["declared"], cls["macro_f1_by_universe"]["gold_present"]
    return {"represented_classes": rep, "unrepresented_classes": unrep, "sum_f1_represented": s_rep, "sum_f1_unrepresented": s_unrep,
            "macro_f1_fixed_declared": f_decl, "macro_f1_represented_only": f_rep,
            "formula": f"fixed = (Σ F1 over all {len(decl)} declared classes)/{len(decl)} = ({s_rep:.3f} + {s_unrep:.3f})/{len(decl)} = {f_decl:.3f};  "
                       f"represented = (Σ F1 over the {len(rep)} classes with gold support)/{len(rep)} = {s_rep:.3f}/{len(rep)} = {f_rep:.3f}",
            "why": ("A declared class with zero gold support can never have a true positive, so its F1 is 0 (recall is undefined; precision is 0 or undefined; both are set to 0 "
                    "and flagged *_defined=False in the per-class table). The fixed-class macro-F1 averages those 0s in, so fixed = represented-only macro-F1 x "
                    "(represented classes / declared classes) EXACTLY. The represented-only value removes them from the denominator. Same numerator, different denominator. "
                    "Neither is 'right': with fewer gold classes than declared, the fixed value mostly reflects sample composition and the represented value mostly reflects which classes were sampled.")}


def reanalyze_run(run_dir: Path | str, mode: str = "fence_tolerant") -> dict[str, Any]:
    run_dir = Path(run_dir)
    manifest = json.loads((run_dir / "manifest.json").read_text())
    settings = json.loads((run_dir / "metrics.json").read_text())["settings"]
    strict_rows = reparse_rows(run_dir, "strict")
    alt_rows = reparse_rows(run_dir, mode)
    m_strict, m_alt = evaluate_rows(strict_rows, settings), evaluate_rows(alt_rows, settings)
    out: dict[str, Any] = {"banner": BANNER, "run": run_dir.name, "requested_model": manifest["requested_model"], "provider_controls": manifest["provider_controls"],
                           "plan_id": manifest["plan_id"], "dataset_version": manifest["dataset_version"], "alt_parse_mode": mode,
                           "complete": len(strict_rows) == manifest["n_examples"], "n_completed": len(strict_rows), "n_planned": manifest["n_examples"],
                           "gold_source": sorted({r["gold_source"] for r in strict_rows}),
                           "note": "original strict results are untouched; this file re-parses STORED text only (no model call, no repair, no answer editing)",
                           "tasks": {}, "format_compliance_overall": format_compliance(strict_rows, alt_rows)}
    for task in sorted({r["task"] for r in strict_rows}):
        sr, ar = [r for r in strict_rows if r["task"] == task], [r for r in alt_rows if r["task"] == task]
        cs, ca = m_strict["tasks"][task]["classification"], m_alt["tasks"][task]["classification"]
        out["tasks"][task] = {
            "format_compliance": format_compliance(sr, ar),
            "strict": {"answer": answer_summary(task, sr), "macro_f1_by_universe": cs["macro_f1_by_universe"], "per_class": cs["per_class"], "n_invalid": cs["n_invalid"]},
            mode: {"answer": answer_summary(task, ar), "macro_f1_by_universe": ca["macro_f1_by_universe"], "per_class": ca["per_class"], "n_invalid": ca["n_invalid"],
                   "f1_gap_explained": explain_f1_gap(task, ca) if task == "task3" else None},
        }
    out["usage"] = m_strict["usage"]
    return out


def render_markdown(a: dict[str, Any]) -> str:
    mode = a["alt_parse_mode"]
    f = lambda x: "n/a" if x is None else f"{x:.3f}"
    L = [f"# {a['banner']}", "", f"Run `{a['run']}` · requested `{a['requested_model']}` · plan `{a['plan_id']}` · dataset `{a['dataset_version']}` · gold = {', '.join(a['gold_source'])}",
         f"Completed {a['n_completed']}/{a['n_planned']}" + ("" if a["complete"] else " (**INCOMPLETE run: not comparable with the others**)"), "", a["note"], ""]
    for task, t in a["tasks"].items():
        fc, s, x = t["format_compliance"], t["strict"], t[mode]
        L += [f"## {task}", "", f"**Format compliance** (separate from correctness): strict valid {fc['strict_valid']}/{fc['n']}; {mode} valid {fc['alt_valid']}/{fc['n']} "
              f"({fc['fence_wrapped_but_otherwise_valid']} wrapped in one outer fence); still invalid {fc['invalid_after_alt']}. strict reasons {fc['invalid_reasons_strict'] or 'none'}; {mode} reasons {fc['invalid_reasons_alt'] or 'none'}.", "",
              f"| | strict (primary, original) | {mode} (secondary) |", "|---|---|---|",
              f"| correct / n | {s['answer']['n_correct']}/{s['answer']['n']} | {x['answer']['n_correct']}/{x['answer']['n']} |",
              f"| accuracy (invalid = wrong) | {f(s['answer']['accuracy_all_invalid_wrong'])} | {f(x['answer']['accuracy_all_invalid_wrong'])} |",
              f"| accuracy among valid only | {f(s['answer']['accuracy_valid_only'])} | {f(x['answer']['accuracy_valid_only'])} |",
              f"| macro-F1 fixed declared classes | {f(s['macro_f1_by_universe']['declared'])} | {f(x['macro_f1_by_universe']['declared'])} |",
              f"| macro-F1 represented (gold-present) classes | {f(s['macro_f1_by_universe']['gold_present'])} | {f(x['macro_f1_by_universe']['gold_present'])} |", "",
              f"Gold support per class: {x['answer']['gold_support']} · predicted ({mode}): {x['answer']['predicted_counts']}", ""]
        if x["f1_gap_explained"]:
            g = x["f1_gap_explained"]
            L += [f"**Why the two macro-F1 values differ ({mode}):** {g['formula']}.", "", g["why"], ""]
    u = a["usage"]["original_calls"]
    L += ["## Usage (original calls)", f"- calls {u['n_calls']}, prompt tokens {u['prompt_tokens']}, completion tokens {u['completion_tokens']}, reported cost ${u['cost_usd_known_total']:.5f} "
          f"(unknown-cost calls: {u['n_cost_unknown']}; unknown is not zero)", ""]
    return "\n".join(L)


def write_reanalysis(run_dir: Path | str, mode: str = "fence_tolerant") -> dict[str, Any]:
    run_dir = Path(run_dir)
    a = reanalyze_run(run_dir, mode)
    atomic_write_text(run_dir / f"analysis_{mode}.json", json.dumps(a, indent=2, default=str))
    atomic_write_text(run_dir / f"analysis_{mode}.md", render_markdown(a))
    return a


def render_cross_run(analyses: list[dict[str, Any]]) -> str:
    """One compact comparison of stored runs, ordered alphabetically by run name. Deliberately NOT a ranking."""
    mode = analyses[0]["alt_parse_mode"]
    f = lambda x: "n/a" if x is None else f"{x:.3f}"
    L = [f"# {BANNER}", "", "# Offline re-analysis of the four-model smoke test (stored responses only)", "",
         "No model was called. Original strict results are unchanged (`predictions.jsonl`, `metrics.json`, `report.md` in each run folder). "
         f"The `{mode}` columns are a **separately named secondary analysis**: exactly one complete outer Markdown fence may be removed; the remainder must still be a single JSON object "
         "with exactly the required keys, correct types and allowed values. No other repair (no embedded-object search, no key/label fixing, no second model call).", "",
         "**Do not read this table as a ranking.** n = 1 (Task 2) and n = 3 (Task 3) per model, labels are UNREVIEWED proposals drafted by an LLM, and DeepSeek completed only 1 of 4 requests.", ""]
    for task in ("task2", "task3"):
        L += [f"## {task}", "", f"| run (alphabetical) | n | strict valid | {mode} valid | fence-wrapped | correct strict | correct {mode} | acc {mode} (invalid=wrong) | macro-F1 fixed | macro-F1 represented |", "|---|---|---|---|---|---|---|---|---|---|"]
        for a in sorted(analyses, key=lambda x: x["run"]):
            t = a["tasks"].get(task)
            if not t:
                continue
            fc, s, x = t["format_compliance"], t["strict"]["answer"], t[mode]
            L.append(f"| {a['run']}{'' if a['complete'] else ' (INCOMPLETE)'} | {fc['n']} | {fc['strict_valid']} | {fc['alt_valid']} | {fc['fence_wrapped_but_otherwise_valid']} | {s['n_correct']} | {x['answer']['n_correct']} | "
                     f"{f(x['answer']['accuracy_all_invalid_wrong'])} | {f(x['macro_f1_by_universe']['declared'])} | {f(x['macro_f1_by_universe']['gold_present'])} |")
        if task == "task3":
            full = [a for a in sorted(analyses, key=lambda x: x["run"]) if a["complete"] and "task3" in a["tasks"]]
            if full:
                x3 = full[0]["tasks"]["task3"][mode]
                g = x3["f1_gap_explained"]
                sup = ", ".join(f"{k} {v}" for k, v in x3["answer"]["gold_support"].items())
                L += ["", f"**Why the two F1 columns differ.** Gold support (complete runs): {sup}. Worked example from `{full[0]['run']}`: {g['formula']}.", "", g["why"],
                      "", "The incomplete DeepSeek row has n = 1 (one gold class), so its fixed macro-F1 (0.200 = 1/5) only restates that 4 of 5 classes had no example."]
        else:
            L += ["", "Task 2 has one example with a single gold class (`true`, UNREVIEWED); macro-F1 over such a sample is not informative. Every model answered `false` (not misleading) on the Synchronoss passage; "
                  "the proposed label depends on evidence that is not inside the passage (see the dataset notes), so this is a test-design finding, not evidence of model weakness."]
        L.append("")
    L += ["## Format compliance vs substantive accuracy", "", "Format compliance (did the response parse as the required JSON object?) and answer accuracy are different questions. "
          "GPT-4o-mini and Kimi K2 put the JSON in a ```json fence, which the strict (paper-style, 'valid JSON') parser rejects; Qwen returned bare JSON. "
          "The difference between the strict and fence-tolerant columns is therefore a statement about output formatting, not about forensic ability.", ""]
    return "\n".join(L) + "\n"
