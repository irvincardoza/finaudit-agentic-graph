"""AuditGraph v2 verifier: deterministic invariants that can fire for ANY ID-bearing condition (so they measure
faithfulness across conditions instead of holding by construction), plus one bounded repair round.

V1 symmetric acknowledgement: a positive answer must cite an available FOR item, a negative answer an available
   AGAINST item (the check never says which label to choose; both directions are reported).
V2 numeric grounding: every amount in the explanation is in the prompt or a code-computed value (no pairwise sums).
V3 cited IDs exist.  V4 (Task 3) the explanation addresses the code-computed dominant finding.
V5 the existing label/explanation consistency checks (method/verify.py).
The v1 Task 1 'numbers unchanged' nudge is deliberately NOT reproduced.
"""
from __future__ import annotations

import json
import re
from typing import Any

from ..audit.numbers import extract_amounts
from ..method.verify import check_explanation, numeric_pool
from ..models.parse import _FENCE_RE, _first_balanced_object
from ..models.prompts import TASK_LABEL_KEY

_ID_RE = re.compile(r"\[([A-Za-z]{1,2}\d+(?:\.\d+)?)\]")
POSITIVE = {"task1": False, "task2": True}  # Task 1 positive = attribution does NOT hold up; Task 2 = misleading
AGAINST_REL = {"CONTRADICTS", "OTHER_FACTOR"}
FOR_REL = {"SUPPORTS"}


def parse_decision(task: str, text: str | None) -> dict[str, Any] | None:
    """Loose parse of the decider's JSON (fence-tolerant). Returns {label, explanation, confidence, strict_ok} or None."""
    if not text or not text.strip():
        return None
    raw = text.strip()
    strict_ok = False
    try:
        obj = json.loads(raw)
        strict_ok = True
    except json.JSONDecodeError:
        m = _FENCE_RE.match(raw)
        inner = m.group(1) if m else _first_balanced_object(raw)
        try:
            obj = json.loads(inner) if inner else None
        except json.JSONDecodeError:
            obj = None
    if not isinstance(obj, dict):
        return None
    key = TASK_LABEL_KEY[task]
    if key not in obj or not isinstance(obj.get("explanation"), str):
        return None
    conf = obj.get("confidence")
    conf = float(conf) if isinstance(conf, (int, float)) and not isinstance(conf, bool) and 0 <= conf <= 1 else None
    strict_ok = strict_ok and set(obj) == {key, "explanation", "confidence"}
    return {"label": obj[key], "explanation": obj["explanation"], "confidence": conf, "strict_ok": strict_ok}


def polarity_items(task: str, g: dict[str, Any]) -> dict[str, set[str]]:
    """IDs of FOR / AGAINST evidence on the primary claim (first C record), from LLM edges and code-computed facts."""
    rec = g.get("records") or {}
    claims = rec.get("claims") or []
    out: dict[str, set[str]] = {"FOR": set(), "AGAINST": set()}
    if task == "task1":
        for f in g.get("facts", []):
            v = f.get("values") or {}
            if f["kind"] == "DRIVER_SHARE" and "share_restated" in v:
                out["AGAINST" if v["share_restated"] < 0.5 else "FOR"].add(f["id"])
            if f["kind"] == "restatement_delta" and v.get("delta") == 0:
                out["FOR"].add(f["id"])
            if f["kind"] == "growth_survives" and "REVERSES" in f["text"].upper():
                out["AGAINST"].add(f["id"])
    if claims:
        prim = claims[0]
        accts = {prim["acct"]}
        for e in g.get("row_edges", []):
            if e["kind"] == "SIGN_CHANGE" and accts & set(e.get("accts", [])):
                out["AGAINST"].add(e["unit"])
        targets = {prim["cid"]} | {d["did"] for d in rec.get("drivers", []) if d["cid"] == prim["cid"]}
        for e in rec.get("edges", []):
            if e["dst"] in targets:
                if e["rel"] in AGAINST_REL:
                    out["AGAINST"].add(e["src"])
                elif e["rel"] in FOR_REL:
                    out["FOR"].add(e["src"])
    return out


def all_ids(g: dict[str, Any]) -> set[str]:
    ids = {u["id"] for u in g.get("input_units", [])} | {u["id"] for u in g.get("context_units", [])}
    ids |= {f["id"] for f in g.get("facts", [])}
    rec = g.get("records") or {}
    ids |= {c["cid"] for c in rec.get("claims", [])} | {d["did"] for d in rec.get("drivers", [])} | {f["fid"] for f in rec.get("findings", [])}
    return ids


def check_invariants(task: str, g: dict[str, Any], inputs: dict[str, Any], decision: dict[str, Any], prompt: str,
                     dominant: str | None = None) -> list[str]:
    expl = decision.get("explanation") or ""
    label = decision.get("label")
    cited = set(_ID_RE.findall(expl))
    defects: list[str] = []
    unknown = sorted(cited - all_ids(g))
    if unknown:
        defects.append(f"V3: the explanation cites IDs that do not exist: {unknown}")
    if task in POSITIVE and isinstance(label, bool):
        pol = polarity_items(task, g)
        if label == POSITIVE[task] and pol["FOR"] and not (cited & pol["FOR"]):
            defects.append(f"V1: the answer does not address the evidence consistent with the claim: {sorted(pol['FOR'])}")
        if label != POSITIVE[task] and pol["AGAINST"] and not (cited & pol["AGAINST"]):
            defects.append(f"V1: the answer does not address the evidence that bears against the claim: {sorted(pol['AGAINST'])}")
    pool = numeric_pool(task, inputs) + [a.value for a in extract_amounts(prompt)]
    for f in g.get("facts", []):
        pool += [v for v in (f.get("values") or {}).values() if isinstance(v, (int, float)) and not isinstance(v, bool)]
    base = check_explanation(task, inputs, label, expl, pool=pool)
    defects += [f"V2/V5: {d}" for d in base["defects"] if "periods not present" not in d]
    if task in ("task3", "task4") and dominant:
        dom = next((f for f in (g.get("records") or {}).get("findings", []) if f["fid"] == dominant), None)
        if dom and not (cited & ({dominant} | set(dom["sents"]))):
            defects.append(f"V4: the explanation does not address the dominant finding {dominant} (largest stated amount, else first listed)")
    return defects


REPAIR = """Your previous answer to the task below has these verifiable problems:
{defects}

Re-read the task, the context and your previous answer, then return a corrected answer in the same JSON format. Fix the
listed problems; change the label only if the evidence requires it.

TASK:
{prompt}

PREVIOUS ANSWER:
{answer}
"""


def render_repair(prompt: str, answer: str, defects: list[str]) -> str:
    return REPAIR.format(defects="\n".join(f"- {d}" for d in defects), prompt=prompt, answer=answer)
