"""Paired comparison of two runs on IDENTICAL examples, and offline ensembles of several runs.

``compare_runs`` refuses to compare runs whose gold labels differ for a shared example (different dataset versions)
and refuses to mix dry-run stubs with real-model runs. Statistics (per task):

* accuracy and macro-F1 (declared label set, invalid counted as wrong) for both runs and their difference;
* exact two-sided McNemar test on the discordant pairs (b = only A correct, c = only B correct);
* paired bootstrap 95% CIs (resampling examples) for the accuracy, macro-F1 and ROUGE-L-gated differences;
* explanation-faithfulness rates and known cost per example.

With few examples no difference is significant; the report says so instead of claiming an improvement.

``ensemble_runs`` majority-votes the labels of several runs per example (ties: first listed run) WITHOUT new calls,
e.g. one condition run on three different models. It writes a run directory that ``afb evaluate``/``afb compare`` read.
"""
from __future__ import annotations

import json
import math
import random
from collections import Counter
from pathlib import Path
from typing import Any

from ..experiments.evaluate_run import evaluate_rows
from ..models.prompts import DECLARED_LABELS
from ..util import append_jsonl, atomic_write_text, read_jsonl, utc_now_iso
from .metrics import classification_report
from .rouge import score_pair


def load_run(run_dir: Path | str, reparse: str | None = None) -> tuple[dict[str, Any], list[dict[str, Any]], dict[str, Any]]:
    d = Path(run_dir)
    manifest = json.loads((d / "manifest.json").read_text(encoding="utf-8"))
    metrics = json.loads((d / "metrics.json").read_text(encoding="utf-8"))
    rows = [o for _, o in read_jsonl(d / "predictions.jsonl")]
    if reparse:
        rows = reparse_rows(d, rows, reparse)
        manifest = {**manifest, "banner": [*manifest.get("banner", []), f"RE-SCORED WITH parse_mode={reparse} (secondary; primary is the run's own parse mode)"]}
    return manifest, rows, metrics


def reparse_rows(run_dir: Path, rows: list[dict[str, Any]], mode: str) -> list[dict[str, Any]]:
    """Re-parse each stored final answer with another parse mode (e.g. 'lenient' accepts a ```json fence).

    Uses ``raw_text`` when the row has it, else the last 'original' response text in raw_responses.jsonl (baseline runs made
    before raw_text was stored). Vote runs: the composed answer only contains samples that parsed in the run's mode."""
    from ..models.parse import parse_output
    raw_by_ex: dict[str, str | None] = {}
    rp = run_dir / "raw_responses.jsonl"
    if rp.exists():
        for _, o in read_jsonl(rp):
            if o.get("kind") == "original":
                raw_by_ex[o["example_id"]] = (o.get("response") or {}).get("text")
    out = []
    for r in rows:
        text = r.get("raw_text") if "raw_text" in r else raw_by_ex.get(r["example_id"])
        p = parse_output(r["task"], text, mode)
        out.append({**r, "valid": p.ok, "pred_label": p.label if p.ok else None, "pred_explanation": p.explanation if p.ok else None,
                    "invalid_reason": None if p.ok else p.invalid_reason, "reparsed": mode})
    return out


def _pred(r: dict[str, Any]) -> Any:
    return r["pred_label"] if r.get("valid") else None


def mcnemar_exact(b: int, c: int) -> float:
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    tail = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def _macro_f1(task: str, gold: list, pred: list) -> float:
    return classification_report(gold, pred, DECLARED_LABELS[task])["macro_f1"]


def _rouge_l_gated(rows: list[dict[str, Any]]) -> list[float | None]:
    out: list[float | None] = []
    for r in rows:
        ge = r.get("gold_explanation")
        if not ge or not str(ge).strip():
            out.append(None)  # not scorable (e.g. no gold explanation)
            continue
        if r.get("valid") and r["pred_label"] == r["gold_label"]:
            out.append(score_pair(r.get("pred_explanation") or "", ge)["rougeL"]["fmeasure"])
        else:
            out.append(0.0)
    return out


def _mean(xs: list[float]) -> float | None:
    return sum(xs) / len(xs) if xs else None


def _cost(rows: list[dict[str, Any]]) -> dict[str, Any]:
    known = [r["response"].get("cost_usd") for r in rows if r["response"].get("cost_usd") is not None]
    return {"known_total_usd": sum(known), "n_known": len(known), "n_unknown": len(rows) - len(known),
            "per_example_usd_known": (sum(known) / len(known)) if known else None,
            "calls_per_example": _mean([float(r["response"].get("n_calls", 1)) for r in rows])}


def _faith(rows: list[dict[str, Any]]) -> float | None:
    cs = [r["explanation_check"] for r in rows if r.get("valid") and r.get("explanation_check") is not None]
    return (sum(1 for c in cs if c["unsupported_amounts"] or c["unsupported_years"]) / len(cs)) if cs else None


def compare_runs(run_a: Path | str, run_b: Path | str, n_boot: int = 2000, seed: int = 13, reparse: str | None = None) -> dict[str, Any]:
    ma, ra, _ = load_run(run_a, reparse)
    mb, rb, _ = load_run(run_b, reparse)
    if bool(ma.get("dry_run")) != bool(mb.get("dry_run")):
        raise ValueError("refusing to compare a dry-run (stub outputs) with a real-model run")
    A = {r["example_id"]: r for r in ra}
    B = {r["example_id"]: r for r in rb}
    shared = sorted(set(A) & set(B))
    for eid in shared:
        if json.dumps(A[eid]["gold_label"]) != json.dumps(B[eid]["gold_label"]):
            raise ValueError(f"gold label differs for {eid}: the runs used different dataset versions")
    rng = random.Random(seed)
    out: dict[str, Any] = {"run_a": str(run_a), "run_b": str(run_b), "label_a": _label(ma), "label_b": _label(mb),
                           "banners": sorted(set(ma.get("banner", [])) | set(mb.get("banner", []))),
                           "only_in_a": sorted(set(A) - set(B)), "only_in_b": sorted(set(B) - set(A)), "tasks": {},
                           "generated_at": utc_now_iso(), "n_boot": n_boot, "seed": seed}
    for task in sorted({A[e]["task"] for e in shared}):
        ids = [e for e in shared if A[e]["task"] == task]
        gold = [A[e]["gold_label"] for e in ids]
        pa, pb = [_pred(A[e]) for e in ids], [_pred(B[e]) for e in ids]
        ca = [p == g for p, g in zip(pa, gold)]
        cb = [p == g for p, g in zip(pb, gold)]
        b = sum(1 for x, y in zip(ca, cb) if x and not y)
        c = sum(1 for x, y in zip(ca, cb) if y and not x)
        rla, rlb = _rouge_l_gated([A[e] for e in ids]), _rouge_l_gated([B[e] for e in ids])
        n = len(ids)
        boots: dict[str, list[float]] = {"accuracy": [], "macro_f1": [], "rougeL_gated": []}
        for _ in range(n_boot):
            idx = [rng.randrange(n) for _ in range(n)]
            boots["accuracy"].append(sum(cb[i] for i in idx) / n - sum(ca[i] for i in idx) / n)
            g2 = [gold[i] for i in idx]
            boots["macro_f1"].append(_macro_f1(task, g2, [pb[i] for i in idx]) - _macro_f1(task, g2, [pa[i] for i in idx]))
            sa = [rla[i] for i in idx if rla[i] is not None]
            sb = [rlb[i] for i in idx if rlb[i] is not None]
            if sa and sb:
                boots["rougeL_gated"].append(sum(sb) / len(sb) - sum(sa) / len(sa))

        def ci(xs: list[float]) -> list[float] | None:
            if not xs:
                return None
            s = sorted(xs)
            return [s[int(0.025 * (len(s) - 1))], s[int(0.975 * (len(s) - 1))]]
        acc_a, acc_b = sum(ca) / n, sum(cb) / n
        p = mcnemar_exact(b, c)
        sa_all = [x for x in rla if x is not None]
        sb_all = [x for x in rlb if x is not None]
        out["tasks"][task] = {
            "n": n, "single_class_gold": len(set(json.dumps(g) for g in gold)) == 1,
            "accuracy": {"a": acc_a, "b": acc_b, "diff": acc_b - acc_a, "ci95": ci(boots["accuracy"])},
            "macro_f1": {"a": _macro_f1(task, gold, pa), "b": _macro_f1(task, gold, pb),
                         "diff": _macro_f1(task, gold, pb) - _macro_f1(task, gold, pa), "ci95": ci(boots["macro_f1"])},
            "rougeL_gated": {"a": _mean(sa_all), "b": _mean(sb_all),
                             "diff": (_mean(sb_all) - _mean(sa_all)) if sa_all and sb_all else None, "ci95": ci(boots["rougeL_gated"]),
                             "n_scorable": len(sa_all)},
            "mcnemar": {"only_a_correct": b, "only_b_correct": c, "p_value_exact": p},
            "invalid": {"a": sum(1 for x in pa if x is None), "b": sum(1 for x in pb if x is None)},
            "unsupported_claim_rate": {"a": _faith([A[e] for e in ids]), "b": _faith([B[e] for e in ids])},
            "cost": {"a": _cost([A[e] for e in ids]), "b": _cost([B[e] for e in ids])},
            "verdict": _verdict(n, acc_b - acc_a, p),
        }
    return out


def _label(m: dict[str, Any]) -> str:
    meth = (m.get("method") or {}).get("name", "baseline")
    return f"{m.get('run_name')} [{meth}] {m.get('requested_model') or (m.get('model_config') or {}).get('model')}"


def _verdict(n: int, diff: float, p: float) -> str:
    if n < 20:
        return f"n={n}: too few examples for any significance claim (descriptive only)"
    if p < 0.05:
        return f"difference significant at 0.05 (exact McNemar p={p:.3g}); direction: {'B better' if diff > 0 else 'A better'}"
    return f"no significant difference (exact McNemar p={p:.3g})"


def _f(x: Any) -> str:
    if x is None:
        return "n/a"
    return f"{x:.3f}" if isinstance(x, float) else str(x)


def render_compare_markdown(c: dict[str, Any]) -> str:
    L = [f"# {b}" for b in c["banners"]] + ["", "# Paired comparison (identical examples)", "",
         f"- **A**: {c['label_a']}  (`{c['run_a']}`)", f"- **B**: {c['label_b']}  (`{c['run_b']}`)",
         f"- examples only in A: {len(c['only_in_a'])}; only in B: {len(c['only_in_b'])} (excluded)",
         f"- bootstrap: {c['n_boot']} resamples, seed {c['seed']}; McNemar: exact two-sided", "",
         "| task | n | acc A | acc B | Δacc [95% CI] | macro-F1 A | macro-F1 B | ΔF1 [95% CI] | ROUGE-L gated A | B | McNemar p | unsupported-claim rate A→B | cost/ex A→B (USD) |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for t, r in c["tasks"].items():
        ci = lambda x: "" if not x else f" [{x[0]:+.3f}, {x[1]:+.3f}]"  # noqa: E731
        ca, cb = r["cost"]["a"]["per_example_usd_known"], r["cost"]["b"]["per_example_usd_known"]
        L.append(f"| {t} | {r['n']} | {r['accuracy']['a']:.3f} | {r['accuracy']['b']:.3f} | {r['accuracy']['diff']:+.3f}{ci(r['accuracy']['ci95'])} | "
                 f"{r['macro_f1']['a']:.3f} | {r['macro_f1']['b']:.3f} | {r['macro_f1']['diff']:+.3f}{ci(r['macro_f1']['ci95'])} | "
                 f"{_f(r['rougeL_gated']['a'])} | {_f(r['rougeL_gated']['b'])} | {r['mcnemar']['p_value_exact']:.3g} | "
                 f"{_f(r['unsupported_claim_rate']['a'])} → {_f(r['unsupported_claim_rate']['b'])} | {_f(ca)} → {_f(cb)} |")
    L.append("")
    for t, r in c["tasks"].items():
        L.append(f"- {t}: {r['verdict']}" + ("; WARNING single-class gold (accuracy = recall of one class; read macro-F1 and the "
                                              "constant baselines)" if r["single_class_gold"] else ""))
    L += ["", "Scores on UNREVIEWED data are provisional. A difference on this reconstructed dataset does not show a difference on the "
          "published benchmark."]
    return "\n".join(L) + "\n"


def ensemble_runs(run_dirs: list[Path | str], out_dir: Path | str) -> dict[str, Any]:
    out = Path(out_dir)
    if out.exists() and any(out.iterdir()):
        raise FileExistsError(f"{out} is not empty")
    loaded = [load_run(d) for d in run_dirs]
    if len({bool(m.get("dry_run")) for m, _, _ in loaded}) > 1:
        raise ValueError("refusing to ensemble dry-run and real-model runs")
    by_run = [{r["example_id"]: r for r in rows} for _, rows, _ in loaded]
    shared = sorted(set.intersection(*(set(d) for d in by_run)))
    out.mkdir(parents=True, exist_ok=True)
    rows_out = []
    for eid in shared:
        members = [d[eid] for d in by_run]
        if len({json.dumps(m["gold_label"]) for m in members}) > 1:
            raise ValueError(f"gold label differs for {eid} across runs")
        valid = [m for m in members if m.get("valid")]
        base = dict(members[0])
        costs = [m["response"].get("cost_usd") for m in members]
        resp = {"n_calls": sum(m["response"].get("n_calls", 1) for m in members),
                "cost_usd": sum(costs) if all(x is not None for x in costs) else None,
                "cost_usd_known_partial": sum(x for x in costs if x is not None), "usage": {}, "dry_run": all(m["response"].get("dry_run") for m in members),
                "model_mismatch": any(m["response"].get("model_mismatch") for m in members), "from_cache": True, "latency_s": None}
        if valid:
            counts = Counter(json.dumps(m["pred_label"]) for m in valid)
            top = max(counts.values())
            winner = next(json.dumps(m["pred_label"]) for m in valid if counts[json.dumps(m["pred_label"])] == top)
            pick = next(m for m in valid if json.dumps(m["pred_label"]) == winner)
            base.update(valid=True, pred_label=pick["pred_label"], pred_explanation=pick["pred_explanation"], invalid_reason=None,
                        explanation_check=pick.get("explanation_check"))
            base["ensemble"] = {"counts": dict(counts), "n_members": len(members), "n_valid": len(valid), "tie": list(counts.values()).count(top) > 1}
        else:
            base.update(valid=False, pred_label=None, pred_explanation=None, invalid_reason="all_members_invalid")
            base["ensemble"] = {"counts": {}, "n_members": len(members), "n_valid": 0}
        base["response"] = resp
        base.pop("method", None)
        rows_out.append(base)
        append_jsonl(out / "predictions.jsonl", base)
    settings = loaded[0][2]["settings"]
    metrics = evaluate_rows(rows_out, settings)
    banners = sorted({b for m, _, _ in loaded for b in m.get("banner", [])} | {"OFFLINE ENSEMBLE (majority vote of stored runs; no new calls)"})
    metrics.update(banner=banners, n_planned=len(shared), n_completed=len(rows_out), stop_reason=None)
    manifest = {"run_name": "ensemble", "created_at": utc_now_iso(), "banner": banners, "dry_run": all(m.get("dry_run") for m, _, _ in loaded),
                "members": [str(d) for d in run_dirs], "member_labels": [_label(m) for m, _, _ in loaded],
                "method": {"name": "ensemble", "members": [(m.get("method") or {}).get("name", "baseline") for m, _, _ in loaded]},
                "requested_model": "+".join(str(m.get("requested_model")) for m, _, _ in loaded), "n_examples": len(shared),
                "example_ids": shared, "tie_rule": "first listed run among tied labels"}
    atomic_write_text(out / "metrics.json", json.dumps(metrics, indent=2, default=str))
    atomic_write_text(out / "manifest.json", json.dumps(manifest, indent=2, default=str))
    return {"out": str(out), "n_examples": len(shared), "metrics": metrics}
