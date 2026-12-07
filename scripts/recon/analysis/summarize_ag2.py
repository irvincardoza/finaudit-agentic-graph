"""Summarize the AuditGraph v2 matrix (configs/recon/experiments/ag2/PLAN.json) into docs/recon/reports/results/ag2/{RESULTS.md,results.json}.

Pre-registered (docs/recon/method/AUDITGRAPH_V2.md §9; docs/recon/benchmark/PROTOCOL.md task changes 5-8):
  metrics   Tasks 1-2 balanced accuracy (positive = doesn't-hold-up / misleading); Task 3 macro-recall;
            Task 4 per-example direction-aware set F1 (mean over examples). Invalid outputs score 0.
  unit      the example: per-example score averaged over models; sign-flip p; class-stratified bootstrap 95% CI
  primary   P1 ag2 vs rules_doc2 (doc track T1-X + T2-X, n = 62) | P2 ag2_t3 vs rules (Task 3) |
            P3 ag2_t4 vs rules (Task 4); Holm over {P1, P2, P3}. Secondary contrasts uncorrected.
  strata    Task 1 numbers changed / unchanged and driver survival; Task 3 single- vs multi-mechanism orders.
Only examples completed by EVERY model under BOTH conditions of a contrast enter it (n is reported).
Run:  PYTHONPATH=src python scripts/recon/analysis/summarize_ag2.py [--dry]   (--dry reads *_dry_* run dirs, for smoke tests)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))
from finaudit.recon.datasets.store import load_dataset  # noqa: E402
from finaudit.recon.evaluation.clustered import holm, macro_recall, paired_test  # noqa: E402
from finaudit.recon.experiments.config import load_config  # noqa: E402
from finaudit.recon.graph2.facts import task1_facts  # noqa: E402
from finaudit.recon.models.parse import parse_output  # noqa: E402
from finaudit.recon.task4.scoring import keyword_baseline, majority_set, set_f1  # noqa: E402

PLAN = ROOT / "configs" / "recon" / "experiments" / "ag2" / "PLAN.json"
OUT = ROOT / "docs" / "recon" / "reports" / "results" / "ag2"
GROUP = {"t1": "doc", "t2": "doc", "t3": "t3", "t4": "t4", "t3t": "t3test"}
LADDER = {
    "doc": ["baseline", "rules", "rules_doc", "rules_doc2", "ag2_flat_det", "ag2_flat", "ag2_norepair", "ag2", "ag2_shuf"],
    "t3": ["baseline", "rules", "ag2_t3_flat", "ag2_t3_norepair", "ag2_t3", "ag2_t3_shuf", "ag2_t3_implied"],
    "t4": ["baseline", "rules", "ag2_t4_flat", "ag2_t4_norepair", "ag2_t4", "ag2_t4_shuf", "ag2_t4_implied"],
}
LADDER["t3test"] = list(LADDER["t3"])
METRIC = {"doc": "balanced accuracy", "t3": "macro-recall (DEV: dev50)", "t3test": "macro-recall (TEST: frozen issuer-disjoint split)",
          "t4": "direction-aware set F1 (mean over examples)"}
EXTRACTOR = {"doc": "ag2", "t3": "ag2_t3", "t3test": "ag2_t3", "t4": "ag2_t4"}
PRIMARY = {"P1": ("doc", "rules_doc2", "ag2"), "P2": ("t3", "rules", "ag2_t3"), "P3": ("t4", "rules", "ag2_t4")}
SECONDARY = [("doc", "rules_doc", "rules_doc2", "routing (v2 vs v1)"), ("doc", "rules_doc2", "ag2_flat_det", "arithmetic"),
             ("doc", "ag2_flat_det", "ag2_flat", "LLM index, flat"), ("doc", "ag2_flat", "ag2_norepair", "structure (same strings, no repair)"),
             ("doc", "ag2_shuf", "ag2_norepair", "placebo (real vs shuffled edges)"), ("doc", "ag2_norepair", "ag2", "repair"),
             ("doc", "rules", "rules_doc2", "filing context vs passage only"),
             ("t3", "ag2_t3_flat", "ag2_t3_norepair", "structure"), ("t3", "ag2_t3_shuf", "ag2_t3_norepair", "placebo"),
             ("t3", "ag2_t3_implied", "ag2_t3", "LLM decision vs 0-call implied label"),
             ("t4", "ag2_t4_flat", "ag2_t4_norepair", "structure"), ("t4", "ag2_t4_shuf", "ag2_t4_norepair", "placebo"),
             ("t4", "ag2_t4_implied", "ag2_t4", "LLM decision vs 0-call implied accounts")]
# POST-HOC (added 2026-11-29 after the first look at P1-P3; labelled as such in every output, never Holm-pooled with P1-P3)
POST_HOC = [("doc", "baseline", "rules", "guideline rules"), ("t3", "baseline", "rules", "guideline rules"),
            ("t4", "baseline", "rules", "guideline rules"),
            ("doc", "rules_doc2", "ag2_norepair", "AG2 without the repair round vs the P1 comparator"),
            ("t3", "rules", "ag2_t3_norepair", "AG2 without the repair round vs the P2 comparator"),
            ("t4", "rules", "ag2_t4_norepair", "AG2 without the repair round vs the P3 comparator")]


def run_dir(cfg_path: str, plan_id: str, dry: bool) -> Path | None:
    cfg = load_config(ROOT / cfg_path)
    slug = "" if cfg.model is None else "_" + cfg.model.model.replace("/", "-").replace(":", "-")
    if dry:
        hits = sorted((ROOT / cfg.output_dir).glob(f"{cfg.name}{slug}_dry_*"))
        return hits[-1] if hits else None
    p = ROOT / cfg.output_dir / f"{cfg.name}{slug}_live_{plan_id[:8]}"
    return p if p.exists() else None


def load_preds(d: Path) -> dict[str, dict]:
    p = d / "predictions.jsonl"
    return {o["example_id"]: o for o in (json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip())} if p.exists() else {}


def score(o: dict, variant: str = "final") -> float:
    """Per-example score: 0/1 correctness (Tasks 1-3) or direction-aware set F1 (Task 4)."""
    g = (o.get("method") or {}).get("graph") or {}
    if variant == "pre":
        # what the run would have output with the repair round disabled: the first decider text, parsed exactly as the
        # final answer is (lenient, the pre-registered primary parse; same validity rules). Reproduces pred_label/valid
        # on every record where no repair ran.
        q = parse_output(o["task"], (g.get("pre_repair") or {}).get("final_text"), "lenient")
        pred, ok = q.label, q.ok
    elif variant == "implied":
        pred, ok = g.get("implied_label"), True
    else:
        pred, ok = o.get("pred_label"), bool(o.get("valid"))
    if o["task"] == "task4":
        return set_f1(o["gold_label"] or [], sorted(pred) if (ok and isinstance(pred, list)) else None)
    return float(ok and pred is not None and pred == o["gold_label"])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    data: dict[tuple[str, str, str], dict[str, dict]] = {}
    probe: dict[tuple[str, str], dict[str, bool]] = {}
    var: dict[tuple[str, str, str, int], dict[str, dict]] = {}
    status = []
    for r in plan:
        d = run_dir(r["config"], r["plan_id"], a.dry)
        preds = load_preds(d) if d else {}
        grp, kind = GROUP[r["track"]], r.get("kind", "ladder")
        if kind == "probe":
            probe.setdefault((grp, r["profile"]), {}).update(
                {i: bool((((o.get("method") or {}).get("graph") or {}).get("probe") or {}).get("recognized")) for i, o in preds.items()})
        elif kind == "variance":  # merged: the doc track has separate T1-X and T2-X variance runs
            vk = (grp, r["condition"], r["profile"], r["seed"])
            var[vk] = {**var.get(vk, {}), **preds}
        else:
            key = (grp, r["condition"], r["profile"])
            data[key] = {**data.get(key, {}), **preds}
        status.append({"config": r["config"], "run_dir": str(d.relative_to(ROOT)) if d else None, "n_done": len(preds), "n_planned": r["n_examples"]})
    models = sorted({r["profile"] for r in plan})
    for grp, base in EXTRACTOR.items():  # derived 0-call conditions read from the extractor runs' logs
        for m in models:
            src = data.get((grp, base, m), {})
            data[(grp, f"{base}_norepair", m)] = {k: {**v, "_variant": "pre"} for k, v in src.items()}
            if grp in ("t3", "t4"):
                data[(grp, f"{base}_implied", m)] = {k: {**v, "_variant": "implied"} for k, v in src.items()}

    def matrix(grp: str, cond: str, ids: list[str]) -> np.ndarray:
        return np.array([[score(data[(grp, cond, m)][i], data[(grp, cond, m)][i].get("_variant", "final")) for i in ids] for m in models])

    def common(grp: str, *conds: str) -> list[str]:
        sets = [set(data.get((grp, c, m), {})) for c in conds for m in models]
        return sorted(set.intersection(*sets)) if sets and all(sets) else []

    def gold_of(grp: str, cond: str, ids: list[str]) -> list | None:
        if grp == "t4":
            return None  # uniform weights (continuous per-example F1)
        any_m = next(m for m in models if data.get((grp, cond, m)))
        return [data[(grp, cond, any_m)][i]["gold_label"] for i in ids]

    def agg(grp: str, gold: list | None, row: np.ndarray) -> float:
        return float(row.mean()) if gold is None else macro_recall(gold, row)

    res: dict = {"status": status, "models": models, "tables": {}, "primary": {}, "secondary": [], "index": {}, "strata": {}}
    lines = ["# AuditGraph v2 results (generated by scripts/recon/analysis/summarize_ag2.py)", "",
             "Example-level statistics: per-example score averaged over models; sign-flip p; class-stratified bootstrap 95% CI.",
             "Invalid outputs score 0. Doc track = T1-X + T2-X (bannered cross-section setting; never pooled with passage-only).", ""]
    for grp, ladder in LADDER.items():
        lines += [f"## {grp}: {METRIC[grp]}", "", "| condition | n | " + " | ".join(models) + " | mean |", "|---|---|" + "---|" * (len(models) + 1)]
        res["tables"][grp] = {}
        for c in ladder:
            ids = common(grp, c)
            if not ids:
                lines.append(f"| {c} | 0 | " + " | ".join("–" for _ in models) + " | – |")
                continue
            gold = gold_of(grp, c, ids)
            M = matrix(grp, c, ids)
            per = [agg(grp, gold, M[k]) for k in range(len(models))]
            res["tables"][grp][c] = {"n": len(ids), "per_model": dict(zip(models, per)), "mean": float(np.mean(per))}
            lines.append(f"| {c} | {len(ids)} | " + " | ".join(f"{x:.3f}" for x in per) + f" | **{np.mean(per):.3f}** |")
        if grp == "t4":
            any_rows = next((data[(grp, c, m)] for c in ladder for m in models if data.get((grp, c, m))), {})
            if any_rows:
                ds = load_dataset(ROOT / "data" / "recon" / next(r["dataset"] for r in plan if r["track"] == "t4"))
                golds = {i: o["gold_label"] or [] for i, o in any_rows.items()}
                kw = np.mean([set_f1(g, keyword_baseline(ds.examples[i].inputs["misconduct_description"])) for i, g in golds.items()])
                maj = majority_set(list(golds.values()))
                mj = np.mean([set_f1(g, maj) for g in golds.values()])
                res["tables"][grp]["_baselines"] = {"keyword": float(kw), "majority_set": float(mj), "majority": maj}
                lines += [f"| keyword (non-LLM) | {len(golds)} | " + " | ".join("" for _ in models) + f" | {kw:.3f} |",
                          f"| majority set {maj} | {len(golds)} | " + " | ".join("" for _ in models) + f" | {mj:.3f} |"]
        lines.append("")
    pvals = {}
    primary = dict(PRIMARY)
    if common("t3test", "rules", "ag2_t3"):  # P2 on the frozen TEST split once it exists; otherwise DEV (dev50)
        primary["P2"] = ("t3test", "rules", "ag2_t3")
    res["p2_split"] = "TEST" if primary["P2"][0] == "t3test" else "DEV (dev50 informed the design; labelled as such)"
    for name, (grp, ca, cb) in primary.items():
        ids = common(grp, ca, cb)
        if not ids:
            res["primary"][name] = {"status": "not run"}
            continue
        t = paired_test(gold_of(grp, ca, ids), matrix(grp, ca, ids), matrix(grp, cb, ids))
        res["primary"][name] = {"track": grp, "A": ca, "B": cb, **t}
        pvals[name] = t["p_sign_flip"]
    hh = holm(pvals) if pvals else {}
    lines += [f"P2 split: {res['p2_split']}", "", "## Primary contrasts (Holm over P1-P3)", "",
              "MDE80 = minimum detectable effect at 80% power, two-sided alpha 0.05, from the observed per-example differences.", "",
              "| test | track | B vs A | n | diff | 95% CI | p | Holm reject | models +/- | MDE80 |", "|---|---|---|---|---|---|---|---|---|---|"]
    for name, t in res["primary"].items():
        if "diff" not in t:
            lines.append(f"| {name} | – | – | 0 | not run | | | | |")
            continue
        t["holm"] = hh.get(name)
        lines.append(f"| {name} | {t['track']} | {t['B']} vs {t['A']} | {t['n_examples']} | {t['diff']:+.3f} | [{t['ci95'][0]:+.3f}, {t['ci95'][1]:+.3f}] | "
                     f"{t['p_sign_flip']:.4f} | {hh[name]['reject']} | {t['models_positive']}/{t['models_negative']} | {t['mde80']:.3f} |")
    lines += ["", "## Secondary contrasts (uncorrected)", "", "| track | B vs A | isolates | n | diff | 95% CI | p | MDE80 |", "|---|---|---|---|---|---|---|---|"]
    for grp, ca, cb, what in SECONDARY:
        ids = common(grp, ca, cb)
        if not ids:
            continue
        t = paired_test(gold_of(grp, ca, ids), matrix(grp, ca, ids), matrix(grp, cb, ids))
        res["secondary"].append({"track": grp, "A": ca, "B": cb, "what": what, **t})
        lines.append(f"| {grp} | {cb} vs {ca} | {what} | {t['n_examples']} | {t['diff']:+.3f} | [{t['ci95'][0]:+.3f}, {t['ci95'][1]:+.3f}] | {t['p_sign_flip']:.4f} | {t['mde80']:.3f} |")
    lines += ["", "## Post-hoc contrasts (NOT pre-registered; added after the first look at P1-P3; uncorrected)", "",
              "| track | B vs A | question | n | diff | 95% CI | p | models +/- | MDE80 |", "|---|---|---|---|---|---|---|---|---|"]
    res["post_hoc"] = []
    for grp, ca, cb, what in POST_HOC:
        ids = common(grp, ca, cb)
        if not ids:
            continue
        t = paired_test(gold_of(grp, ca, ids), matrix(grp, ca, ids), matrix(grp, cb, ids))
        res["post_hoc"].append({"track": grp, "A": ca, "B": cb, "what": what, **t})
        lines.append(f"| {grp} | {cb} vs {ca} | {what} | {t['n_examples']} | {t['diff']:+.3f} | [{t['ci95'][0]:+.3f}, {t['ci95'][1]:+.3f}] | "
                     f"{t['p_sign_flip']:.4f} | {t['models_positive']}/{t['models_negative']} | {t['mde80']:.3f} |")

    # ---- pre-registered strata
    lines += ["", "## Strata"]
    t1 = next((r["dataset"] for r in plan if r["track"] == "t1"), None)
    if t1:
        ds = load_dataset(ROOT / "data" / "recon" / t1)
        strat = {}
        for e in ds.examples.values():
            if e.task != "task1" or e.gold_label is None:
                continue
            facts = task1_facts(e.inputs)
            changed = any(f["kind"] == "restatement_delta" and (f["values"].get("delta") or 0) != 0 for f in facts)
            surv = [f["values"]["survival"] for f in facts if f["kind"] == "DRIVER_SURVIVAL"]
            cls = "n/a" if not surv else ("holds" if min(surv) >= 0.9 else "reduced" if min(surv) >= 0.5 else "contradicted")
            strat[e.example_id] = {"numbers": "changed" if changed else "unchanged", "driver_survival": cls, "gold": e.gold_label}
        res["strata"]["task1"] = strat
        shortcut = [float((not v["numbers"] == "changed") == v["gold"]) for v in strat.values()]
        sc = macro_recall([v["gold"] for v in strat.values()], np.array(shortcut))
        lines += ["", f"Task 1 non-LLM shortcut 'numbers unchanged -> holds up' on {t1} (no restated line changed): balanced accuracy {sc:.3f} (n = {len(strat)}).",
                  "", "| condition | numbers changed: bacc (n) | numbers unchanged: accuracy (n) | driver survival holds / reduced / contradicted: accuracy |", "|---|---|---|---|"]
        for c in LADDER["doc"]:
            ids = [i for i in common("doc", c) if i in strat]
            if not ids:
                continue
            M = matrix("doc", c, ids).mean(axis=0)
            ch = [k for k, i in enumerate(ids) if strat[i]["numbers"] == "changed"]
            un = [k for k, i in enumerate(ids) if strat[i]["numbers"] == "unchanged"]
            bac = macro_recall([strat[ids[k]]["gold"] for k in ch], M[ch]) if ch else float("nan")
            sv = {s: [M[k] for k, i in enumerate(ids) if strat[i]["driver_survival"] == s] for s in ("holds", "reduced", "contradicted")}
            lines.append(f"| {c} | {bac:.3f} ({len(ch)}) | {np.mean(M[un]) if un else float('nan'):.3f} ({len(un)}) | "
                         + " / ".join(f"{np.mean(v):.2f} ({len(v)})" if v else "– (0)" for v in sv.values()) + " |")
    t3 = next((r["dataset"] for r in plan if r["track"] == "t3"), None)
    if t3:
        ds = load_dataset(ROOT / "data" / "recon" / t3)
        sec = {}
        for rv in ds.reviews.values():
            m = re.search(r"secondary_category\s*=\s*([A-Z_]+)", rv.reviewer_comment or rv.notes or "")
            if m:
                sec[rv.example_id] = m.group(1)
        res["strata"]["task3_secondary"] = sec
        lines += ["", f"Task 3 multi-mechanism orders (human secondary_category recorded): {len(sec)}.", "",
                  "| condition | accuracy single (n) | accuracy multi (n) | errors on multi that equal the human runner-up |", "|---|---|---|---|"]
        for c in LADDER["t3"]:
            ids = common("t3", c)
            if not ids:
                continue
            M = matrix("t3", c, ids)
            mu = [k for k, i in enumerate(ids) if i in sec]
            si = [k for k, i in enumerate(ids) if i not in sec]
            errs = [(m_, ids[k]) for m_ in range(len(models)) for k in mu if M[m_, k] == 0]
            runner = sum(1 for m_, i in errs if data[("t3", c, models[m_])][i].get("pred_label") == sec[i])
            lines.append(f"| {c} | {M[:, si].mean() if si else float('nan'):.3f} ({len(si)}) | {M[:, mu].mean() if mu else float('nan'):.3f} ({len(mu)}) | "
                         f"{runner}/{len(errs)} |")
        # pre-registered (AUDITGRAPH_V2.md §9): keyword-right vs keyword-wrong, where the LLM-free keyword annotator
        # (method/concept_graph.annotate, the cue source v1 injected) suggests the gold category or not (no suggestion = wrong).
        # Reference on the same 32 items, older 15-model panel: v1 audit_graph 0.913 / 0.482, rules 0.859 / 0.648.
        from finaudit.recon.method.concept_graph import annotate
        kw = {e.example_id: annotate(e.inputs["misconduct_description"]).suggestion == e.gold_label
              for e in ds.examples.values() if e.task == "task3" and e.gold_label is not None}
        res["strata"]["task3_keyword_right"] = kw
        lines += ["", f"Task 3 keyword-cue strata (annotator right on {sum(kw.values())}, wrong or silent on {sum(not v for v in kw.values())}; "
                  "accuracy averaged over models).", "", "| condition | keyword right (n) | keyword wrong (n) |", "|---|---|---|"]
        for c in LADDER["t3"]:
            ids = [i for i in common("t3", c) if i in kw]
            if not ids:
                continue
            M = matrix("t3", c, ids)
            r_ = [k for k, i in enumerate(ids) if kw[i]]
            w_ = [k for k, i in enumerate(ids) if not kw[i]]
            lines.append(f"| {c} | {M[:, r_].mean() if r_ else float('nan'):.3f} ({len(r_)}) | {M[:, w_].mean() if w_ else float('nan'):.3f} ({len(w_)}) |")

    # ---- contamination probe: recognized vs not recognized (per model and example)
    if probe:
        lines += ["", "## Contamination probe (masked-company identification)", "",
                  "| track | model | recognized / probed |", "|---|---|---|"]
        for (grp, m), rec in sorted(probe.items()):
            lines.append(f"| {grp} | {m} | {sum(rec.values())}/{len(rec)} |")
        res["strata"]["probe"] = {f"{g}/{m}": rec for (g, m), rec in probe.items()}
        lines += ["", "| track | condition | score when recognized (n pairs) | when not recognized (n pairs) |", "|---|---|---|---|"]
        for grp, ladder in LADDER.items():
            for c in ladder:
                ids = common(grp, c)
                if not ids:
                    continue
                M = matrix(grp, c, ids)
                rk = [(k, i) for k, mm in enumerate(models) for i in range(len(ids)) if (grp, mm) in probe and ids[i] in probe[(grp, mm)]]
                yes = [M[k, i] for k, i in rk if probe[(grp, models[k])][ids[i]]]
                no = [M[k, i] for k, i in rk if not probe[(grp, models[k])][ids[i]]]
                if yes or no:
                    lines.append(f"| {grp} | {c} | {np.mean(yes) if yes else float('nan'):.3f} ({len(yes)}) | {np.mean(no) if no else float('nan'):.3f} ({len(no)}) |")
    # ---- input-defect strata (Tasks 3-4: truncated / web residue inputs, flagged by the AG2 spine)
    from finaudit.recon.graph2.spine import t3_units
    lines += ["", "## Input-defect strata (Tasks 3-4)", "", "| track | condition | complete input (n) | truncated or web residue (n) |", "|---|---|---|---|"]
    for grp in ("t3", "t3test", "t4"):
        dsn = next((r["dataset"] for r in plan if GROUP[r["track"]] == grp), None)
        if not dsn:
            continue
        dsx = load_dataset(ROOT / "data" / "recon" / dsn)
        defect = {}
        for e in dsx.examples.values():
            if e.task in ("task3", "task4"):
                fl = {f for u in t3_units(e.inputs["misconduct_description"]) for f in u.get("flags", [])}
                defect[e.example_id] = bool(fl & {"truncated", "web_residue"})
        res["strata"][f"{grp}_input_defect"] = defect
        for c in LADDER[grp]:
            ids = [i for i in common(grp, c) if i in defect]
            if not ids:
                continue
            M = matrix(grp, c, ids).mean(axis=0)
            d1 = [M[k] for k, i in enumerate(ids) if defect[i]]
            d0 = [M[k] for k, i in enumerate(ids) if not defect[i]]
            lines.append(f"| {grp} | {c} | {np.mean(d0) if d0 else float('nan'):.3f} ({len(d0)}) | {np.mean(d1) if d1 else float('nan'):.3f} ({len(d1)}) |")
    # ---- run-to-run variance (temperature 0.7 repeats vs the temperature-0 run)
    if var:
        lines += ["", "## Run-to-run variance (2 extra samples at T = 0.7)", "",
                  "| track | condition | model | T=0 score | seed 1 | seed 2 | label flips vs T=0 |", "|---|---|---|---|---|---|---|"]
        res["variance"] = []
        for (grp, c, m, sd) in sorted({k[:3] + (0,) for k in var}):
            base = data.get((grp, c, m), {})
            sc = []
            flips = []
            for seed in (1, 2):
                pr = var.get((grp, c, m, seed), {})
                ids = sorted(set(pr) & set(base))
                if not ids:
                    sc.append(float("nan"))
                    continue
                gold = None if grp == "t4" else [base[i]["gold_label"] for i in ids]
                sc.append(agg(grp, gold, np.array([score(pr[i]) for i in ids])))
                flips.append(sum(1 for i in ids if pr[i].get("pred_label") != base[i].get("pred_label")) / len(ids))
            ids0 = sorted(base)
            t0 = agg(grp, None if grp == "t4" else [base[i]["gold_label"] for i in ids0], np.array([score(base[i]) for i in ids0])) if ids0 else float("nan")
            res["variance"].append({"track": grp, "condition": c, "model": m, "t0": t0, "seeds": sc, "flip_rates": flips})
            lines.append(f"| {grp} | {c} | {m} | {t0:.3f} | {sc[0]:.3f} | {sc[1]:.3f} | {', '.join(f'{x:.2f}' for x in flips) or '–'} |")

    # ---- doc track split by task (descriptive; the pre-registered doc metric pools T1-X and T2-X)
    lines += ["", "## Doc track by task (descriptive)", "", "| condition | T1-X bacc (n) | T2-X bacc (n) |", "|---|---|---|"]
    res["doc_by_task"] = {}
    for c in LADDER["doc"]:
        ids = common("doc", c)
        if not ids:
            continue
        M = matrix("doc", c, ids)
        any_m = next(m for m in models if data.get(("doc", c, m)))
        cells = []
        for task in ("task1", "task2"):
            ks = [k for k, i in enumerate(ids) if data[("doc", c, any_m)][i]["task"] == task]
            g = [data[("doc", c, any_m)][ids[k]]["gold_label"] for k in ks]
            v = float(np.mean([macro_recall(g, M[mm, ks]) for mm in range(len(models))])) if ks else float("nan")
            res["doc_by_task"].setdefault(c, {})[task] = {"bacc": v, "n": len(ks)}
            cells.append(f"{v:.3f} ({len(ks)})")
        lines.append(f"| {c} | " + " | ".join(cells) + " |")

    # ---- repair round: what it changed (POST-HOC diagnostic, written after the first look at the results)
    lines += ["", "## Repair round transitions (post-hoc diagnostic)", "",
              "Model x example pairs of the extractor runs whose first decision failed a verifier invariant and got one repair round. "
              "'first' = the first decision parsed exactly as a final answer (= the _norepair condition).", "",
              "| track | repaired / all | first right -> final wrong | first wrong -> final right | unchanged score | defects by invariant |",
              "|---|---|---|---|---|---|"]
    res["repair"] = {}
    for grp, base in EXTRACTOR.items():
        pairs = [o for m in models for o in data.get((grp, base, m), {}).values()]
        if not pairs:
            continue
        rep = [o for o in pairs if ((((o.get("method") or {}).get("graph") or {}).get("pre_repair")) or {}).get("defects")]
        harm = help_ = same = 0
        inv: dict[str, int] = defaultdict(int)
        for o in rep:
            s0, s1 = score(o, "pre"), score(o)
            harm += s1 < s0
            help_ += s1 > s0
            same += s1 == s0
            for x in o["method"]["graph"]["pre_repair"]["defects"]:
                inv[x.split(":")[0]] += 1
        res["repair"][grp] = {"n_pairs": len(pairs), "n_repaired": len(rep), "harm": harm, "help": help_, "same": same, "invariants": dict(inv)}
        lines.append(f"| {grp} | {len(rep)}/{len(pairs)} | {harm} | {help_} | {same} | {dict(inv)} |")

    # ---- runs, completeness and spend (from each run's metrics.json; unknown cost is reported, never counted as 0)
    lines += ["", "## Runs, completeness and spend", "", "| model | runs | examples done / planned | stopped early | cost known (USD) | calls with unknown cost |",
              "|---|---|---|---|---|---|"]
    spend: dict[str, list] = defaultdict(lambda: [0, 0, 0, 0, 0.0, 0])
    prof_of = {r["config"]: r["profile"] for r in plan}
    for s in status:
        row = spend[prof_of[s["config"]]]
        row[0] += 1
        mf = ROOT / s["run_dir"] / "metrics.json" if s["run_dir"] else None
        if not (mf and mf.exists()):
            row[3] += 1
            continue
        mt = json.loads(mf.read_text(encoding="utf-8"))
        row[1] += mt["n_completed"]
        row[2] += mt["n_planned"]
        row[3] += int(mt.get("stop_reason") is not None or mt["n_completed"] < mt["n_planned"])
        for u in (mt.get("usage") or {}).values():
            if isinstance(u, dict):
                row[4] += u.get("cost_usd_known_total") or 0.0
                row[5] += u.get("n_cost_unknown") or 0
    for m in models:
        r_ = spend[m]
        lines.append(f"| {m} | {r_[0]} | {r_[1]}/{r_[2]} | {r_[3]} | {r_[4]:.3f} | {r_[5]} |")
    outside = defaultdict(float)  # ag2 run dirs of profiles no longer in the panel (kept, unused)
    for d in (ROOT / "runs").glob("ag2_t*_live_*"):
        prof = d.name.split("__")[0].split("_", 2)[2]
        if prof not in models and (d / "metrics.json").exists():
            mt = json.loads((d / "metrics.json").read_text(encoding="utf-8"))
            outside[prof] += sum((u.get("cost_usd_known_total") or 0.0) for u in (mt.get("usage") or {}).values() if isinstance(u, dict))
    total = sum(r_[4] for r_ in spend.values())
    res["spend"] = {"per_model": {m: dict(zip(["runs", "done", "planned", "stopped", "cost_known", "n_cost_unknown"], spend[m])) for m in models},
                    "panel_total_known": total, "outside_panel": dict(outside)}
    lines.append(f"| **panel total** | | | | **{total:.3f}** | |")
    for prof, cst in sorted(outside.items()):
        lines.append(f"| {prof} (removed from panel; runs kept, not analysed) | | | | {cst:.3f} | |")

    # ---- index quality
    lines += ["", "## Index quality (extractor runs; intention-to-treat, nothing dropped silently)", "",
              "| track | model | ok | partial | empty | dropped lines by reason | normalizations | decider strict-valid |", "|---|---|---|---|---|---|---|---|"]
    for grp, base in EXTRACTOR.items():
        for m in models:
            rows = list(data.get((grp, base, m), {}).values())
            if not rows:
                continue
            gs = [(o.get("method") or {}).get("graph") or {} for o in rows]
            cnt, drops, norm = defaultdict(int), defaultdict(int), defaultdict(int)
            for g in gs:
                cnt[g.get("index_status")] += 1
                for k, v in (g.get("index_drops") or {}).items():
                    drops[k] += v
                for k, v in (g.get("index_normalized") or {}).items():
                    norm[k] += v
            strict = sum(1 for g in gs if g.get("decider_strict_ok"))
            res["index"][f"{grp}/{m}"] = {"status": dict(cnt), "drops": dict(drops), "normalized": dict(norm), "decider_strict_ok": strict, "n": len(rows)}
            lines.append(f"| {grp} | {m} | {cnt['ok']} | {cnt['partial']} | {cnt['empty']} | {dict(drops)} | {dict(norm)} | {strict}/{len(rows)} |")
    done = sum(s["n_done"] for s in status)
    lines += ["", f"Runs: {sum(1 for s in status if s['run_dir'])}/{len(status)} found, {done} predictions."]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=2, default=str), encoding="utf-8")
    (OUT / "RESULTS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[-8:]))


if __name__ == "__main__":
    main()
