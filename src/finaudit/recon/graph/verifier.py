"""Mechanical verification of TNS-AuditGraph decisions (anti-hypothesis-laundering & grounding).

Zero LLM calls. Checks every decision object against the verified three-tier AuditGraph:
  1. Strict/lenient JSON & schema parsing (never silently repairs invalid JSON under strict mode).
  2. Anti-hypothesis-laundering: citing a Tier-3 hypothesis (H*) or declaring tier='hypothesis' in
     ``evidence_used`` is a concrete defect.
  3. Citation existence & tier integrity: every ``evidence_used`` ID must exist in Tier-1 verified
     ``stated`` or Tier-2 ``normalized`` and match its declared tier.
  4. Numeric, period, and label-explanation consistency via ``method.verify.check_explanation``.
  5. Symbolic arithmetic consistency for Task 1 (e.g. flagging all-zero restatement controls).
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from typing import Any

from ..method.verify import check_explanation
from ..models.parse import _FENCE_RE, _first_balanced_object
from ..models.prompts import TASK3_LABELS, TASK_LABEL_KEY
from .schema import AuditGraph


@dataclass
class ParsedGraphDecision:
    ok: bool
    label: Any = None
    explanation: str | None = None
    evidence_used: list[dict[str, Any]] | None = None
    unsupported_hypotheses: list[str] | None = None
    confidence: float | None = None
    raw_obj: dict[str, Any] | None = None
    invalid_reason: str | None = None

    def to_paper_json(self, task: str) -> str:
        """Project a valid decision into the paper's exact two-key JSON schema."""
        return json.dumps({TASK_LABEL_KEY[task]: self.label, "explanation": self.explanation}, ensure_ascii=False)

    def confidence_positive(self, task: str) -> float | None:
        """Score in [0, 1] for the binary positive class (T1: attribution_correct False, T2: is_misleading True).
        The prompts define ``confidence`` as exactly that probability, so it is returned unchanged (None if absent or out of range)."""
        return self.confidence


def parse_graph_decision(task: str, text: str | None, parse_mode: str = "strict") -> ParsedGraphDecision:
    """Parse a TNS-AuditGraph decision JSON while honoring strict vs. lenient parse fairness."""
    if text is None or not str(text).strip():
        return ParsedGraphDecision(False, invalid_reason="empty_output")
    raw = text.strip()
    if parse_mode == "lenient":
        m = _FENCE_RE.match(raw)
        if m:
            raw = m.group(1).strip()
    obj = None
    try:
        obj = json.loads(raw)
    except json.JSONDecodeError:
        if parse_mode == "lenient":
            cand = _first_balanced_object(raw)
            if cand:
                try:
                    obj = json.loads(cand)
                except json.JSONDecodeError:
                    obj = None
    if not isinstance(obj, dict):
        return ParsedGraphDecision(False, invalid_reason="not_json_object")

    label_key = TASK_LABEL_KEY[task]
    if label_key not in obj or "explanation" not in obj:
        return ParsedGraphDecision(False, invalid_reason="missing_required_keys")

    label = obj[label_key]
    expl = obj["explanation"]
    if task in ("task1", "task2"):
        if not isinstance(label, bool):
            return ParsedGraphDecision(False, invalid_reason=f"wrong_label_type:{type(label).__name__}")
    else:
        if not isinstance(label, str) or label not in TASK3_LABELS:
            return ParsedGraphDecision(False, invalid_reason=f"invalid_category:{label!r}")
    if not isinstance(expl, str) or not expl.strip():
        return ParsedGraphDecision(False, invalid_reason="empty_explanation")

    ev_used = obj.get("evidence_used")
    if ev_used is None:
        ev_list: list[dict[str, Any]] = []
    elif isinstance(ev_used, list):
        ev_list = [x if isinstance(x, dict) else {"id": str(x), "tier": "unknown"} for x in ev_used]
    else:
        return ParsedGraphDecision(False, invalid_reason="invalid_evidence_used_type")

    unsup_h = obj.get("unsupported_hypotheses")
    if unsup_h is None:
        unsup_list: list[str] = []
    elif isinstance(unsup_h, list):
        unsup_list = [str(x).strip() for x in unsup_h if str(x).strip()]
    else:
        unsup_list = []

    conf_val = obj.get("confidence")
    conf: float | None = None
    if isinstance(conf_val, (int, float)) and not isinstance(conf_val, bool):
        if 0.0 <= float(conf_val) <= 1.0:
            conf = float(conf_val)

    return ParsedGraphDecision(
        ok=True, label=label, explanation=expl.strip(), evidence_used=ev_list,
        unsupported_hypotheses=unsup_list, confidence=conf, raw_obj=obj,
    )


def verify_graph_decision(
    task: str,
    inputs: dict[str, Any],
    graph: AuditGraph,
    decision: ParsedGraphDecision,
) -> dict[str, Any]:
    """Run all mechanical verification checks against the verified three-tier AuditGraph."""
    defects: list[str] = []
    valid_map = graph.valid_evidence_ids()
    hyp_map = graph.hypothesis_by_id()
    stated_map = graph.stated_by_id()

    laundered_ids: list[str] = []
    unknown_ids: list[str] = []
    tier_mismatches: list[str] = []
    valid_citations: list[dict[str, str]] = []

    ev_used = decision.evidence_used or []
    for item in ev_used:
        eid = str(item.get("id", "")).strip()
        declared_tier = str(item.get("tier", "")).strip().lower()
        if not eid:
            continue
        # 1. Anti-hypothesis-laundering check (Tier 3 may NEVER be cited as factual evidence)
        if declared_tier == "hypothesis" or eid in hyp_map or re.fullmatch(r"H\d+", eid):
            laundered_ids.append(eid)
            continue
        # 2. Existence & grounding check
        if eid not in valid_map:
            if eid in stated_map and not stated_map[eid].verified:
                unknown_ids.append(f"{eid}(unverified)")
            else:
                unknown_ids.append(eid)
            continue
        actual_tier = valid_map[eid]
        if declared_tier and declared_tier not in ("unknown", actual_tier):
            tier_mismatches.append(f"{eid}: declared {declared_tier}, actual {actual_tier}")
        valid_citations.append({"id": eid, "tier": actual_tier})

    if laundered_ids:
        defects.append(
            f"hypothesis_laundering: cited Tier-3 hypothesis ID(s) {laundered_ids} in evidence_used; "
            "hypotheses are unverified inferences and must NOT be cited as factual evidence (move to unsupported_hypotheses)"
        )
    if unknown_ids:
        defects.append(f"unknown_or_unverified_evidence_id: {unknown_ids} do not match any verified Tier-1 (S*) or Tier-2 (N*) node")
    if tier_mismatches:
        defects.append(f"tier_mismatch: {tier_mismatches}")
    if valid_map and not valid_citations:
        defects.append("missing_evidence_citation: evidence_used must cite at least one verified S* or N* node from the graph")

    # 3. Explanation numeric, period & label-consistency grounding (augmented inputs included if E-mode)
    check_inputs = dict(inputs)
    if graph.evidence_augmented:
        aug_txt = "\n".join(p.text for p in graph.passages if p.is_augmented)
        if aug_txt:
            check_inputs["_augmented_context"] = aug_txt
    expl_check = check_explanation(task, check_inputs, decision.label, decision.explanation)
    defects.extend(expl_check["defects"])

    # 4. Task 1 symbolic consistency check: all visible items unadjusted (T1-R7 control)
    if task == "task1" and decision.label is False:
        if any(n.rule_id == "arith_all_items_unadjusted" for n in graph.normalized):
            defects.append(
                "arith_zero_adjustment_contradiction: Tier-2 normalized check shows ALL aligned financial items have zero "
                "restatement delta (reported == restated), yet attribution_correct was set to false; verify whether the "
                "explained lines were unaffected (T1-R7)"
            )

    n_cited = len(ev_used)
    return {
        "defects": defects,
        "n_defects": len(defects),
        "laundering_detected": bool(laundered_ids),
        "laundered_ids": laundered_ids,
        "unknown_ids": unknown_ids,
        "tier_mismatches": tier_mismatches,
        "valid_citations": valid_citations,
        "citation_precision": (len(valid_citations) / n_cited) if n_cited else None,
        "cited_tiers": sorted({c["tier"] for c in valid_citations}),
        "explanation_check": expl_check,
    }
