"""Compute all metrics from stored prediction rows (so a run can be re-evaluated offline)."""
from __future__ import annotations

from collections import Counter
from typing import Any

from ..evaluation.baselines import constant_label_baselines, majority_class_baseline
from ..evaluation.metrics import classification_report, pr_auc, roc_auc
from ..evaluation.rouge import explanation_metrics
from ..models.prompts import DECLARED_LABELS

POSITIVE_LABEL = {"task1": False, "task2": True}  # Task 1: attribution_correct=False ('Misleading'); Task 2: is_misleading=True


def _labels(rows: list[dict], use_repair: bool) -> tuple[list, list, list, list]:
    gold = [r["gold_label"] for r in rows]
    gold_e = [r.get("gold_explanation") for r in rows]
    pred, pred_e = [], []
    for r in rows:
        if r["valid"]:
            pred.append(r["pred_label"]), pred_e.append(r["pred_explanation"])
        elif use_repair and r.get("repair") and r["repair"].get("valid"):
            pred.append(r["repair"]["pred_label"]), pred_e.append(r["repair"]["pred_explanation"])
        else:
            pred.append(None), pred_e.append(None)
    return gold, pred, gold_e, pred_e


def _faithfulness(rows: list[dict]) -> dict[str, Any]:
    """Share of valid explanations that state amounts or periods absent from (and not derivable from) the input.
    Lower is better. Rows from runs made before this diagnostic existed have no ``explanation_check`` and are not counted."""
    checked = [r["explanation_check"] for r in rows if r.get("valid") and r.get("explanation_check") is not None]
    if not checked:
        return {"n_checked": 0, "note": "no explanation checks recorded"}
    with_amounts = [c for c in checked if c["n_amounts"] > 0]
    bad_amt = [c for c in checked if c["unsupported_amounts"]]
    bad_per = [c for c in checked if c["unsupported_years"]]
    return {"n_checked": len(checked), "n_with_amounts": len(with_amounts),
            "unsupported_amount_rate": len(bad_amt) / len(checked), "unsupported_period_rate": len(bad_per) / len(checked),
            "any_unsupported_rate": sum(1 for c in checked if c["unsupported_amounts"] or c["unsupported_years"]) / len(checked),
            "definition": "share of valid explanations with >=1 amount or period not present in / derivable from the model input"}


def _threshold_free(task: str, rows: list[dict]) -> dict[str, Any] | None:
    """Threshold-free binary discrimination (ROC-AUC, PR-AUC) when continuous positive-class scores exist."""
    pos_lab = POSITIVE_LABEL.get(task)
    if pos_lab is None:
        return None
    y_true: list[bool] = []
    y_score: list[float] = []
    for r in rows:
        sc = r.get("confidence_positive")
        if sc is None and isinstance(r.get("method"), dict):
            sc = (r["method"].get("graph") or {}).get("confidence_positive")
        if sc is None:
            continue
        y_true.append(r["gold_label"] == pos_lab)
        y_score.append(float(sc))
    if not y_score:
        return None
    return {
        "n_scored": len(y_score),
        "n_total": len(rows),
        "roc_auc": roc_auc(y_true, y_score),
        "pr_auc": pr_auc(y_true, y_score),
    }


def _graph_diagnostics(rows: list[dict]) -> dict[str, Any] | None:
    gs = [(r.get("method") or {}).get("graph") for r in rows if isinstance(r.get("method"), dict) and (r["method"].get("graph"))]
    if not gs:
        return None
    revs = [(r.get("method") or {}).get("revision") for r in rows if isinstance(r.get("method"), dict) and (r["method"].get("revision"))]
    e_rates = [g["diagnostics"]["entity_grounding_rate"] for g in gs if (g.get("diagnostics") or {}).get("entity_grounding_rate") is not None]
    s_rates = [g["diagnostics"]["stated_grounding_rate"] for g in gs if (g.get("diagnostics") or {}).get("stated_grounding_rate") is not None]
    c_prec = [g["citation_precision"] for g in gs if g.get("citation_precision") is not None]
    lb = [g["laundering_before"] for g in gs if g.get("laundering_before") is not None]
    la = [g["laundering_after"] for g in gs if g.get("laundering_after") is not None]
    return {
        "n_graph_examples": len(gs),
        "hierarchy_degenerate_rate": sum(1 for g in gs if (g.get("diagnostics") or {}).get("hierarchy_degenerate")) / len(gs),
        "mean_entity_grounding_rate": (sum(e_rates) / len(e_rates)) if e_rates else None,
        "mean_stated_grounding_rate": (sum(s_rates) / len(s_rates)) if s_rates else None,
        "mean_citation_precision": (sum(c_prec) / len(c_prec)) if c_prec else None,
        "laundering_rate_before": (sum(1 for x in lb if x) / len(lb)) if lb else None,
        "laundering_rate_after": (sum(1 for x in la if x) / len(la)) if la else None,
        "revision_trigger_rate": len(revs) / len(gs),
        "revision_accept_rate": (sum(1 for r in revs if r.get("accepted")) / len(revs)) if revs else None,
        "revision_flip_rate": (sum(1 for r in revs if r.get("accepted") and r.get("label_flipped")) / len(revs)) if revs else None,
    }


def _task_block(task: str, rows: list[dict], s: dict[str, Any], train_gold: list | None, use_repair: bool) -> dict[str, Any]:
    if task == "task4":  # set-valued labels: own metrics (task4/scoring.py)
        from ..task4.scoring import task4_block
        block = task4_block(rows)
        block["invalid_reasons"] = dict(Counter(r["invalid_reason"] for r in rows if not r["valid"]))
        return block
    gold, pred, gold_e, pred_e = _labels(rows, use_repair)
    declared = DECLARED_LABELS[task]
    kw = dict(invalid_policy=s["invalid_policy"], primary_universe=s["class_universe"])
    cls = classification_report(gold, pred, declared, positive_label=POSITIVE_LABEL.get(task), **kw)
    block: dict[str, Any] = {"n": len(rows), "classification": cls,
                             "explanation": {f"stemmer_{str(st).lower()}": explanation_metrics(gold, pred, gold_e, pred_e, st)
                                             for st in s["rouge_stemmer_settings"]},
                             "rouge_primary_stemmer": s["rouge_primary_stemmer"],
                             "invalid_reasons": dict(Counter(r["invalid_reason"] for r in rows if not r["valid"])),
                             "explanation_faithfulness": _faithfulness(rows)}
    tf = _threshold_free(task, rows)
    if tf is not None:
        block["threshold_free"] = tf
    gd = _graph_diagnostics(rows)
    if gd is not None:
        block["graph_diagnostics"] = gd
    if task in ("task1", "task2"):
        block["baselines"] = constant_label_baselines(task, gold, **kw)
    else:
        block["baselines"] = {"majority_class": majority_class_baseline(task, gold, train_gold, **kw)}
    return block


def evaluate_rows(rows: list[dict], settings: dict[str, Any], train_gold_by_task: dict[str, list] | None = None) -> dict[str, Any]:
    out: dict[str, Any] = {"settings": settings, "tasks": {}}
    has_repair = any(r.get("repair") for r in rows)
    for task in sorted({r["task"] for r in rows}):
        trows = [r for r in rows if r["task"] == task]
        tg = (train_gold_by_task or {}).get(task)
        out["tasks"][task] = _task_block(task, trows, settings, tg, use_repair=False)
        if has_repair:
            out["tasks"][task]["with_repair_secondary"] = _task_block(task, trows, settings, tg, use_repair=True)
    # usage / cost: original and repair calls reported separately; unknown cost is not zero
    def agg(items: list[dict]) -> dict[str, Any]:
        known = [i["cost_usd"] for i in items if i.get("cost_usd") is not None]
        return {"n_calls": len(items), "n_from_cache": sum(1 for i in items if i.get("from_cache")),
                "prompt_tokens": sum((i.get("usage") or {}).get("prompt_tokens", 0) or 0 for i in items),
                "completion_tokens": sum((i.get("usage") or {}).get("completion_tokens", 0) or 0 for i in items),
                "cost_usd_known_total": sum(known), "n_cost_known": len(known), "n_cost_unknown": len(items) - len(known),
                "mean_latency_s": (sum(i.get("latency_s") or 0 for i in items) / len(items)) if items else None}
    orig = [r["response"] for r in rows]
    rep = [r["repair"]["response"] for r in rows if r.get("repair")]
    out["usage"] = {"original_calls": agg(orig), "repair_calls": agg(rep),
                    "note": "cost_usd_known_total excludes calls with unknown cost; unknown != 0"}
    out["model_mismatch_count"] = sum(1 for r in orig if r.get("model_mismatch"))
    return out
