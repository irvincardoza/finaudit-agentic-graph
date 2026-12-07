"""Paired DEVELOPMENT DIAGNOSTIC over the SAME examples under conditions A/B/C. Descriptive only: no significance claims, no ranking of methods or models,
no claim of improvement. 'Moves toward / away from the draft label' is used instead of 'improves / regresses' because the draft labels are UNREVIEWED.
Keeps format compliance, answers and compute (tokens, latency) in separate sections; preserves every explanation for later review."""
from __future__ import annotations

import json
import statistics
from pathlib import Path
from typing import Any

from .reanalysis import reparse_rows
from ..util import read_jsonl

BANNER = "REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES"
TIER_ORDER = ("core_preliminary", "boundary", "evidence_limited", "disputed", "out_of_scope")
SHORT = lambda e: e.replace("ex_case_", "")


def _load(run: Path, mode: str) -> dict[str, Any]:
    man = json.loads((run / "manifest.json").read_text())
    strict = {r["example_id"]: r for _, r in read_jsonl(run / "predictions.jsonl")}
    alt = {r["example_id"]: r for r in reparse_rows(run, mode)}
    return {"man": man, "strict": strict, "alt": alt}


def _ok(r: dict | None) -> str:
    if r is None:
        return "-"
    if not r["valid"]:
        return "INVALID"
    return "ok" if r["pred_label"] == r["gold_label"] else "wrong"


def _rel(a: str, b: str) -> str:
    """Movement of condition b relative to condition a with respect to the DRAFT label (a: reference). Not a verified improvement."""
    if a == "ok" and b != "ok":
        return "moves away from draft label"
    if a != "ok" and b == "ok":
        return "moves toward draft label"
    return "same match status (" + ("both match" if a == "ok" else "neither matches") + ")"


def _spans(ds: Any, example_id: str) -> dict[str, Any]:
    out = {"model_visible": [], "hidden_annotation_support": []}
    for l in ds.links_for(example_id):
        ev = ds.evidence[l.evidence_id]
        s = ds.sources[ev.source_id]
        ref = f"{l.evidence_id.split('_', 3)[-1]}: {s.kind.value}{' ' + s.accession_number if s.accession_number else ''} {s.document_date} chars {ev.char_start}-{ev.char_end}" + (f" p.{ev.page}" if ev.page else "")
        (out["model_visible"] if l.visibility.value != "hidden" else out["hidden_annotation_support"]).append(ref + (f" [{l.visibility.value}]" if l.visibility.value == "partial" else ""))
    return out


def _derived(ds: Any, example_id: str) -> list[str]:
    from ..methods.structured_facts import extract_facts
    ex = ds.examples[example_id]
    if ex.task != "task1":
        return []
    f = extract_facts("task1", ex.inputs)
    return [f"{r['item']}: {r['reported']:,} -> {r['restated']:,} ({r['restated_minus_reported']:+,}; {r['kind']})" for r in f["figures"] if "restated_minus_reported" in r]


def compare_runs(runs: dict[str, Path | str], tiers: dict[str, str], mode: str = "fence_tolerant", ds: Any = None) -> dict[str, Any]:
    """runs: label -> run dir ('A','B','C'); tiers: example_id -> evaluation tier (assistant-proposed, NOT human-validated)."""
    L = {k: _load(Path(v), mode) for k, v in runs.items()}
    keys = list(L)
    ids = sorted(set.intersection(*[set(x["strict"]) for x in L.values()]))
    first = L[keys[0]]
    out: dict[str, Any] = {"banner": BANNER, "n_common_examples": len(ids), "conditions": {}, "per_example": [], "tiers": {}, "paired": {}, "adjudication_queue": []}
    for k, x in L.items():
        u = [r["response"] for r in x["strict"].values()]
        lat = [r["latency_s"] for r in u if r.get("latency_s") is not None and not r.get("from_cache")]
        pt = [(r.get("usage") or {}).get("prompt_tokens", 0) or 0 for r in u]
        ct = [(r.get("usage") or {}).get("completion_tokens", 0) or 0 for r in u]
        out["conditions"][k] = {"run": Path(runs[k]).name, "method": x["man"].get("method", "baseline"), "output_mode": x["man"].get("output_mode", "prompt_only_json (paper-style)"),
                                "model": x["man"]["requested_model"], "plan_id": x["man"].get("plan_id"), "calls": len(u), "from_cache": sum(1 for r in u if r.get("from_cache")),
                                "prompt_tokens": sum(pt), "completion_tokens": sum(ct), "mean_prompt_tokens": statistics.mean(pt) if pt else None, "mean_completion_tokens": statistics.mean(ct) if ct else None,
                                "latency_s_total_new_calls": sum(lat), "latency_s_mean_new_calls": statistics.mean(lat) if lat else None, "latency_s_median_new_calls": statistics.median(lat) if lat else None, "n_new_calls_timed": len(lat),
                                "reported_cost_usd": sum(r["cost_usd"] for r in u if r.get("cost_usd") is not None), "n_cost_unknown": sum(1 for r in u if r.get("cost_usd") is None),
                                "extra_inference_calls_for_method": x["man"].get("extra_inference_calls_for_method", 0), "stop_reason": x["man"].get("stop_reason"),
                                "strict_valid": sum(1 for i in ids if x["strict"][i]["valid"]), f"{mode}_valid": sum(1 for i in ids if x["alt"][i]["valid"])}
    for i in ids:
        f = first["strict"][i]
        row: dict[str, Any] = {"example_id": i, "task": f["task"], "tier": tiers.get(i, "unknown"), "draft_label": f["gold_label"]}
        for k, x in L.items():
            r, a = x["strict"][i], x["alt"][i]
            resp = r["response"]
            row[k] = {"strict": _ok(r), mode: _ok(a), "answer": a["pred_label"], "explanation": a["pred_explanation"], "invalid_reason_strict": r["invalid_reason"],
                      "prompt_tokens": (resp.get("usage") or {}).get("prompt_tokens"), "completion_tokens": (resp.get("usage") or {}).get("completion_tokens"),
                      "latency_s": resp.get("latency_s"), "from_cache": bool(resp.get("from_cache")), "finish_reason": resp.get("finish_reason")}
        if len(keys) > 1:
            row["movement"] = {f"{b} vs {keys[0]}": _rel(row[keys[0]][mode], row[b][mode]) for b in keys[1:]}
            if len(keys) > 2:
                row["movement"][f"{keys[2]} vs {keys[1]}"] = _rel(row[keys[1]][mode], row[keys[2]][mode])
        if ds is not None:
            row["source_spans"] = _spans(ds, i)
            row["derived_facts_used_in_B"] = _derived(ds, i)
        answers = {k: row[k]["answer"] if row[k][mode] != "INVALID" else "INVALID" for k in keys}
        row["answers_differ"] = len(set(map(str, answers.values()))) > 1
        out["per_example"].append(row)
        if row["answers_differ"]:
            out["adjudication_queue"].append(i)
    for tier in [t for t in TIER_ORDER if any(r["tier"] == t for r in out["per_example"])] + ["ALL"]:
        rows = [r for r in out["per_example"] if tier == "ALL" or r["tier"] == tier]
        out["tiers"][tier] = {"n": len(rows), **{k: {"strict_match": sum(1 for r in rows if r[k]["strict"] == "ok"), f"{mode}_match": sum(1 for r in rows if r[k][mode] == "ok"),
                                                      f"{mode}_valid": sum(1 for r in rows if r[k][mode] != "INVALID")} for k in keys}}
    for a in keys:
        for b in keys:
            if a < b:
                ra = out["per_example"]
                out["paired"][f"{a} vs {b} ({mode})"] = {"both_match_draft": sum(1 for r in ra if r[a][mode] == r[b][mode] == "ok"), f"only_{a}_matches": sum(1 for r in ra if r[a][mode] == "ok" and r[b][mode] != "ok"),
                                                         f"only_{b}_matches": sum(1 for r in ra if r[b][mode] == "ok" and r[a][mode] != "ok"), "neither_matches": sum(1 for r in ra if r[a][mode] != "ok" and r[b][mode] != "ok")}
    return out


def _f(x: Any, nd: int = 2) -> str:
    return "n/a" if x is None else f"{x:.{nd}f}"


def render_compare_markdown(c: dict[str, Any], mode: str = "fence_tolerant") -> str:
    ks = list(c["conditions"])
    L = [f"# {c['banner']}", "",
         f"Development diagnostic over {c['n_common_examples']} examples common to all conditions ({', '.join(ks)}). The 'draft label' is an UNREVIEWED, assistant-drafted proposal; tiers are assistant-proposed and **not human-validated**. "
         "'Match' means equal to the draft label, not correct. Descriptive counts only: **no significance test, no ranking of methods or models, no claim of improvement or of beating any published result.** ROUGE against draft explanations is not computed here and is not a decision metric.", "",
         "## 1. Conditions and additional compute", "",
         "Compute is NOT matched across conditions: B and C change the input length (and so the token budget and cost) even though neither adds an inference call; C is a format control, not an exact length or compute control. Measured values:", "",
         "| cond | method | output mode | calls (cached) | prompt tok total / mean | completion tok total / mean | latency s, new calls: total / mean / median (n) | reported cost USD | extra inference calls for the method | stop reason |", "|---|---|---|---|---|---|---|---|---|---|"]
    for k in ks:
        x = c["conditions"][k]
        L.append(f"| {k} | {x['method']} | {x['output_mode']} | {x['calls']} ({x['from_cache']}) | {x['prompt_tokens']:,} / {_f(x['mean_prompt_tokens'], 0)} | {x['completion_tokens']:,} / {_f(x['mean_completion_tokens'], 0)} | "
                 f"{_f(x['latency_s_total_new_calls'], 1)} / {_f(x['latency_s_mean_new_calls'])} / {_f(x['latency_s_median_new_calls'])} ({x['n_new_calls_timed']}) | {x['reported_cost_usd']:.5f} | {x['extra_inference_calls_for_method']} | {x['stop_reason'] or '-'} |")
    L += ["", "Cached calls keep the ORIGINAL call's tokens and cost (not new spend); their latency is excluded from the latency columns.", "",
          "## 2. Format compliance (separate from correctness)", "", f"| cond | strict valid | {mode} valid |", "|---|---|---|"]
    for k in ks:
        x = c["conditions"][k]
        L.append(f"| {k} | {x['strict_valid']}/{c['n_common_examples']} | {x[f'{mode}_valid']}/{c['n_common_examples']} |")
    L += ["", f"## 3. Answers equal to the draft label, by assistant-proposed tier (strict / {mode}; valid in brackets)", "", "| tier | n | " + " | ".join(ks) + " |", "|---|---|" + "---|" * len(ks)]
    for t, v in c["tiers"].items():
        L.append(f"| {t} | {v['n']} | " + " | ".join(f"{v[k]['strict_match']} / {v[k][f'{mode}_match']} [{v[k][f'{mode}_valid']}]" for k in ks) + " |")
    L += ["", "Tasks 1 and 2 have no core_preliminary example; results there are exploratory.", "", f"## 4. Paired counts ({mode}); movement relative to the draft label, not verified improvement", ""]
    for name, v in c["paired"].items():
        L.append(f"- {name}: " + ", ".join(f"{k}={n}" for k, n in v.items()))
    for tier in [t for t in c["tiers"] if t != "ALL"] + ["ALL"]:
        rows = [r for r in c["per_example"] if tier == "ALL" or r["tier"] == tier]
        L += ["", f"## 5.{list(c['tiers']).index(tier) + 1} Per example: {'ALL 15' if tier == 'ALL' else tier} ({len(rows)})", "",
              "| example | task | draft label | " + " | ".join(f"{k} answer ({mode}) / strict valid / prompt+completion tok / latency s" for k in ks) + " | movement vs draft |", "|---|---|---|" + "---|" * len(ks) + "---|"]
        for r in rows:
            cells = []
            for k in ks:
                z = r[k]
                cells.append(f"{z['answer'] if z[mode] != 'INVALID' else 'INVALID'} ({z[mode]}) / {'yes' if z['strict'] != 'INVALID' else 'NO'} / {z['prompt_tokens']}+{z['completion_tokens']} / {_f(z['latency_s'], 2)}{' (cached)' if z['from_cache'] else ''}")
            L.append(f"| {SHORT(r['example_id'])} | {r['task']} | {r['draft_label']} | " + " | ".join(cells) + " | " + "; ".join(f"{a}: {b}" for a, b in r.get("movement", {}).items()) + " |")
    L += ["", "## 6. Source spans and derived facts per example", "", "| example | model-visible source spans (evidence: document, offsets in extracted text) | hidden annotation support (never shown to the model) | derived facts in B |", "|---|---|---|---|"]
    for r in c["per_example"]:
        sp = r.get("source_spans", {"model_visible": [], "hidden_annotation_support": []})
        L.append(f"| {SHORT(r['example_id'])} | " + "<br>".join(sp["model_visible"]) + " | " + "<br>".join(sp["hidden_annotation_support"]) + " | " + ("<br>".join(r.get("derived_facts_used_in_B", [])) or "none") + " |")
    L += ["", "## 7. Adjudication queue: examples whose answers differ across conditions", "",
          "Unchanged answers are NOT assumed to mean no effect on explanation quality: every explanation is preserved in section 8 for later review. Nothing here is a verdict.", ""]
    q = [r for r in c["per_example"] if r["answers_differ"]]
    if not q:
        L.append("- none: every condition gave the same answer (or invalid status) on every example.")
    for r in q:
        L.append(f"- **{SHORT(r['example_id'])}** ({r['task']}, tier `{r['tier']}`, draft `{r['draft_label']}`): " + "; ".join(f"{k}={r[k]['answer'] if r[k][mode] != 'INVALID' else 'INVALID'}" for k in ks) + " → reviewer: which answer is better supported by the visible input?")
    L += ["", "## 8. Explanations (preserved verbatim; not scored)", ""]
    for r in c["per_example"]:
        L.append(f"**{SHORT(r['example_id'])}** (draft `{r['draft_label']}`)")
        for k in ks:
            z = r[k]
            L.append(f"- {k} → {z['answer'] if z[mode] != 'INVALID' else 'INVALID (' + str(z['invalid_reason_strict']) + ' under strict)'}: {z['explanation'] or '(no parsed explanation)'}")
        L.append("")
    return "\n".join(L) + "\n"
