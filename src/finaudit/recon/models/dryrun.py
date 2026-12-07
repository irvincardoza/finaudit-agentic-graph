"""Offline stub backend. Output is a deterministic function of the prompt hash. It is NOT a
model: every result produced with it is stamped ``dry_run`` and bannered as such."""
from __future__ import annotations

import json

from ..util import hash_obj, sha256_text
from .openrouter import ModelConfig, ModelResponse
from .prompts import TASK3_LABELS

AREAS = ("revenue", "expense_or_cost", "reserve_allowance_or_estimate", "asset_capitalisation_or_impairment",
         "disclosure_or_statement_only", "other")


def _stub_for_step(step: str, h: int) -> dict | None:
    """Schema-valid stub outputs for the method's intermediate (analysis / graph) steps."""
    if step.endswith("_graph_extract"):
        pols = ("challenge", "mitigating") if not step.startswith("task3") else ("mechanism", "mechanism")
        return {
            "entities": [],
            "stated_relations": [],
            "hypotheses": [
                {"polarity": pols[0], "claim": "DRY-RUN challenge/mechanism hypothesis.", "supporting_ids": ["N1"], "rationale": "DRY-RUN stub.", "confidence": "med"},
                {"polarity": pols[1], "claim": "DRY-RUN mitigating/alt hypothesis.", "supporting_ids": ["N1"], "rationale": "DRY-RUN stub.", "confidence": "low"},
            ],
        }
    if step.endswith("_graph_decide") or "_graph_revise_r" in step:
        conf = round(((h % 9) + 1) / 10.0, 2)
        if step.startswith("task3"):
            return {"fraud_category": TASK3_LABELS[h % 5], "explanation": "DRY-RUN stub graph explanation.",
                    "evidence_used": [{"id": "N1", "tier": "normalized"}], "unsupported_hypotheses": ["H1"], "confidence": conf}
        if step.startswith("task1"):
            return {"attribution_correct": bool(h % 2), "explanation": "DRY-RUN stub graph explanation.",
                    "evidence_used": [{"id": "N1", "tier": "normalized"}], "unsupported_hypotheses": ["H1"], "confidence": conf}
        return {"is_misleading": bool(h % 2), "explanation": "DRY-RUN stub graph explanation.",
                "evidence_used": [{"id": "N1", "tier": "normalized"}], "unsupported_hypotheses": ["H1"], "confidence": conf}
    if step.endswith("_analyze"):
        if step.startswith("task1"):
            return {"explained_change": "DRY-RUN", "stated_drivers": ["DRY-RUN"], "restatement_effect": "DRY-RUN F1",
                    "drivers_after_restatement": ("supported", "partly_contradicted", "contradicted", "unaffected")[h % 4],
                    "true_driver": "DRY-RUN", "reasoning": "DRY-RUN stub analysis."}
        if step.startswith("task2"):
            return {"performance_claims": [{"claim": "DRY-RUN", "kind": "growth_or_improvement", "driver_specific_and_quantified": bool(h % 2)}],
                    "red_flags": [], "balancing_context": [], "material_omissions": []}
        return {"dominant_finding": "DRY-RUN", "what_was_falsified": "DRY-RUN", "falsified_item_is_recognised_gaap_amount": bool(h % 2),
                "accounting_area": AREAS[h % len(AREAS)], "timing_shift_between_periods": bool(h % 3 == 0),
                "driven_by_earnings_target": bool(h % 5 == 0), "estimate_or_judgment_manipulated": bool(h % 7 == 0),
                "expense_or_loss_understated_or_deferred": bool(h % 2 == 0), "revenue_recognised_improperly": bool(h % 4 == 0)}
    return None


class DryRunBackend:
    def __init__(self, task_by_prompt: dict[str, str] | None = None) -> None:
        self.task_by_prompt = task_by_prompt or {}

    def complete(self, prompt: str, cfg: ModelConfig, task: str | None = None, step: str | None = None) -> ModelResponse:
        h = int(sha256_text(prompt + f"|t={cfg.temperature}|s={cfg.seed}")[:8], 16) if step else int(sha256_text(prompt)[:8], 16)
        stub = _stub_for_step(step or "", h)
        if stub is not None:
            body = stub
        elif "fraud_category" in prompt:
            body = {"fraud_category": TASK3_LABELS[h % 5], "explanation": "DRY-RUN stub explanation."}
        elif "attribution_correct" in prompt:
            body = {"attribution_correct": bool(h % 2), "explanation": "DRY-RUN stub explanation."}
        elif "probability_misleading" in prompt:
            body = {"is_misleading": bool(h % 2), "probability_misleading": round(((h % 9) + 1) / 10.0, 2), "explanation": "DRY-RUN stub explanation."}
        else:
            body = {"is_misleading": bool(h % 2), "explanation": "DRY-RUN stub explanation."}
        text = json.dumps(body)
        return ModelResponse(
            text=text, finish_reason="stop", model_requested=cfg.model, model_returned="dry-run/stub", provider="dry-run",
            usage={"prompt_tokens": len(prompt) // 4, "completion_tokens": len(text) // 4,
                   "total_tokens": (len(prompt) + len(text)) // 4},
            cost_usd=0.0, latency_s=0.0, request_hash=hash_obj([prompt, cfg.public_dict()]), attempts=1, retry_log=[],
            http_status=200, error=None, response_id=None, dry_run=True, model_mismatch=False,
            raw={"dry_run": True, "content": text},
        )
