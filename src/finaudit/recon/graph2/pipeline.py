"""AuditGraph v2 pipeline: spine -> (LLM index, 1 call) -> verified graph -> one decision call -> invariants -> <=1 repair.

Conditions (method names):
  doc track (Tasks 1-2, bannered evidence-augmented): rules_doc2, ag2_flat_det, ag2_flat, ag2, ag2_shuf, ag2_guided
  Task 3 (input only, not augmented):                ag2_t3_flat, ag2_t3, ag2_t3_shuf, ag2_t3_guided
ag2_t3_guided (2026-12-06): the ag2_t3 graph block under the frozen t3_guided_v1 prompt instead of the rules prompt;
one decision call over the reused ag2_t3 index, no repair round.
ag2_guided (2026-12-06, Tasks 1-2): the same for the doc track: the ag2 graph block under the frozen t1_guided_v1 /
t2_guided_v1 prompt, over the reused ag2 index, one decision call, no repair round.
ag2_flat / ag2_shuf / ag2_t3_flat / ag2_t3_shuf reuse the index text frozen by the same model's ag2 / ag2_t3 run
([method].reuse_extraction_run), so the structure contrasts hold the extracted information fixed.
"""
from __future__ import annotations

import json
from typing import Any, Callable

from ..models.prompts import TASK_LABEL_KEY
from . import extract as X
from . import render as R
from . import verify as VF
from .facts import row_edges, task1_facts
from .spine import input_units

DOC_AG2 = ("rules_doc2", "ag2_flat_det", "ag2_flat", "ag2", "ag2_shuf", "ag2_guided")
T3_AG2 = ("ag2_t3_flat", "ag2_t3", "ag2_t3_shuf", "ag2_t3_guided")
T4_AG2 = ("ag2_t4_flat", "ag2_t4", "ag2_t4_shuf")   # Task 4 decides over the same finding index as Task 3
AG2_METHODS = DOC_AG2 + T3_AG2 + T4_AG2
NEEDS_INDEX = ("ag2_flat", "ag2", "ag2_shuf", "ag2_guided", "ag2_t3_flat", "ag2_t3", "ag2_t3_shuf", "ag2_t3_guided", "ag2_t4_flat", "ag2_t4", "ag2_t4_shuf")
EXTRACTORS = ("ag2", "ag2_t3", "ag2_t4")      # these runs make the index call; the others reuse their frozen index text
REPAIRS = ("ag2", "ag2_t3", "ag2_t4")
BLOCK_KIND = {"rules_doc2": "doc2", "ag2_flat_det": "flat_det", "ag2_flat": "flat", "ag2": "graph", "ag2_shuf": "shuf", "ag2_guided": "graph",
              "ag2_t3_flat": "t3_flat", "ag2_t3": "t3_graph", "ag2_t3_shuf": "t3_shuf", "ag2_t3_guided": "t3_graph",
              "ag2_t4_flat": "t3_flat", "ag2_t4": "t3_graph", "ag2_t4_shuf": "t3_shuf"}
GUIDED = ("ag2_t3_guided", "ag2_guided")   # guided prompt in place of the rules prompt
NARRATIVE_TASKS = ("task3", "task4")  # input = misconduct description; spine = paragraph.sentence units


def build_graph(task: str, example_id: str, inputs: dict[str, Any], spine_row: dict[str, Any] | None) -> dict[str, Any]:
    g: dict[str, Any] = {"example_id": example_id, "task": task, "input_units": input_units(task, inputs)}
    if task in NARRATIVE_TASKS:
        g.update(context_units=[], facts=[], row_edges=[], checks=[])
        return g
    if spine_row is None or spine_row.get("status") != "ok":
        raise ValueError(f"{example_id}: AG2 doc-track methods need an ok ag2_spine row (scripts/recon/data/build_ag2_spine.py)")
    ctx = R.with_titles(spine_row["units"])
    g.update(context_units=ctx, facts=task1_facts(inputs) if task == "task1" else [], row_edges=row_edges(ctx),
             checks=spine_row.get("checks", []), periods=sorted(set(spine_row.get("input_periods", [])) |
                                                                {p for u in ctx for p in u.get("periods", [])}))
    return g


def extract_prompt(g: dict[str, Any]) -> str:
    if g["task"] in NARRATIVE_TASKS:
        return X.render_t3_extract(g["input_units"])
    return X.render_doc_extract(g["input_units"], g["context_units"], g["facts"], g.get("periods", []))


def parse_index(g: dict[str, Any], text: str | None) -> dict[str, Any]:
    if g["task"] in NARRATIVE_TASKS:
        return X.parse_t3_lines(text, {u["id"] for u in g["input_units"]})
    ctx_ids = {u["id"] for u in g["context_units"]} | {f["id"] for f in g["facts"]}
    utext = {u["id"]: u["text"] for u in g["input_units"]}
    return X.parse_doc_lines(text, {u["id"] for u in g["input_units"]}, ctx_ids, utext, set(g.get("periods", [])))


def decision_prompt(name: str, task: str, inputs: dict[str, Any], g: dict[str, Any]) -> str:
    kind = BLOCK_KIND[name]
    block = R.render_t3_block(g, kind) if task in NARRATIVE_TASKS else R.render_doc_block(g, kind)
    return R.wrap_prompt(task, inputs, block, guided=(name in GUIDED))


def _project(task: str, dec: dict[str, Any] | None, raw: str | None, parse_mode: str) -> str | None:
    """Paper-schema JSON for scoring. In strict mode a decider answer that was not one clean JSON object stays raw
    (and is scored invalid); nothing is silently repaired."""
    if dec is None or (parse_mode == "strict" and not dec["strict_ok"]):
        return raw
    return json.dumps({TASK_LABEL_KEY[task]: dec["label"], "explanation": dec["explanation"]}, ensure_ascii=False)


def run_ag2(name: str, task: str, inputs: dict[str, Any], call: Callable[[str, str, dict[str, Any]], Any], *,
            example_id: str, spine_row: dict[str, Any] | None = None, frozen_index_text: str | None = None,
            parse_mode: str = "lenient", max_repair_rounds: int = 1) -> dict[str, Any]:
    from ..method.pipeline import MethodResult, StepRecord
    if name in DOC_AG2 and task in NARRATIVE_TASKS:
        raise ValueError(f"{name} is a doc-track (Task 1/2) condition; use ag2_t3* / ag2_t4* for Tasks 3 / 4")
    if name in T3_AG2 and task != "task3":
        raise ValueError(f"{name} is a Task 3 condition")
    if name in T4_AG2 and task != "task4":
        raise ValueError(f"{name} is a Task 4 condition")
    g = build_graph(task, example_id, inputs, spine_row)
    res = MethodResult(None, "", "")
    index_text, index_source = None, None
    if name in NEEDS_INDEX:
        if name in EXTRACTORS:
            p_ext = extract_prompt(g)
            res.first_prompt = p_ext
            r = call(f"{task}_ag2_extract", p_ext, {})
            res.steps.append(StepRecord(f"{task}_ag2_extract", p_ext, r))
            index_text, index_source = r.text, "this_run"
        else:
            if frozen_index_text is None:
                raise ValueError(f"{name} reuses a frozen index: set [method].reuse_extraction_run to this model's "
                                 f"{ {'task3': 'ag2_t3', 'task4': 'ag2_t4'}.get(task, 'ag2')} run directory")
            index_text, index_source = frozen_index_text, "reused"
        idx = parse_index(g, index_text)
        g["records"] = {k: idx[k] for k in idx if k in ("claims", "drivers", "edges", "findings", "repeats")}
        g["index_status"], g["index_drops"], g["index_normalized"] = idx["status"], idx["drops"], idx.get("normalized", {})
    dominant = R.t3_dominance(g)["dominant"] if task in NARRATIVE_TASKS else None
    p_dec = decision_prompt(name, task, inputs, g)
    res.decision_prompt = p_dec
    res.first_prompt = res.first_prompt or p_dec
    rd = call(f"{task}_{name}_decide", p_dec, {})
    res.steps.append(StepRecord(f"{task}_{name}_decide", p_dec, rd))
    dec = VF.parse_decision(task, rd.text)
    defects = VF.check_invariants(task, g, inputs, dec, p_dec, dominant) if dec else ["decision did not parse"]
    pre = {"label": dec["label"] if dec else None, "confidence": dec["confidence"] if dec else None,
           "defects": defects, "final_text": _project(task, dec, rd.text, parse_mode)}
    final_dec, final_raw, repair = dec, rd.text, None
    if name in REPAIRS and dec is not None and defects and max_repair_rounds > 0:
        p_rep = VF.render_repair(p_dec, rd.text or "", defects)
        rr = call(f"{task}_{name}_repair", p_rep, {})
        res.steps.append(StepRecord(f"{task}_{name}_repair", p_rep, rr))
        rdec = VF.parse_decision(task, rr.text)
        rdef = VF.check_invariants(task, g, inputs, rdec, p_dec, dominant) if rdec else None
        accepted = rdec is not None and rdef is not None and len(rdef) < len(defects)
        repair = {"defects_before": defects, "defects_after": rdef, "accepted": accepted,
                  "label_before": dec["label"], "label_after": rdec["label"] if rdec else None}
        if accepted:
            final_dec, final_raw, defects = rdec, rr.text, rdef
    res.final_text = _project(task, final_dec, final_raw, parse_mode)
    pos = VF.POSITIVE.get(task)
    conf = final_dec["confidence"] if final_dec else None
    conf_pos = None
    if conf is not None and pos is not None and isinstance(final_dec["label"], bool):
        conf_pos = conf if final_dec["label"] == pos else 1.0 - conf
    res.verification = {"defects": defects}
    res.revision = repair
    res.graph = {
        "ag2": True, "condition": name, "block_kind": BLOCK_KIND[name], "index_source": index_source,
        "index_status": g.get("index_status"), "index_drops": g.get("index_drops"), "index_normalized": g.get("index_normalized"),
        "index_text": index_text,
        "records": g.get("records"), "n_context_units": len(g.get("context_units", [])), "n_facts": len(g.get("facts", [])),
        "n_row_edges": len(g.get("row_edges", [])), "dominant": dominant,
        "implied_label": (R.implied_label(g) if task == "task3" else R.implied_accounts(g) if task == "task4" else None)
        if g.get("records") else None,
        "pre_repair": pre, "decider_strict_ok": bool(dec and dec["strict_ok"]),
        "confidence": conf, "confidence_positive": conf_pos,
    }
    return {"result": res, "graph": g, "confidence_positive": conf_pos}
