"""Pre-run usage / cost ESTIMATE. Estimates are not spending controls (see ``controls``)."""
from __future__ import annotations

import math
from typing import Any, Sequence

from ..util import hash_obj
from .openrouter import ModelConfig

CHARS_PER_TOKEN_EXPECTED = 4.0  # rough English heuristic
CHARS_PER_TOKEN_CONSERVATIVE = 3.0
MESSAGE_OVERHEAD_TOKENS = 8
ASSUMED_COMPLETION_TOKENS = 150  # typical short JSON answer; non-reasoning model assumption


def estimate_run(prompts: Sequence[str], cfg: ModelConfig, pricing: dict[str, Any] | None,
                 max_requests: int | None, max_cost_usd: float | None, repair_enabled: bool = False) -> dict[str, Any]:
    n = len(prompts)
    p_exp = sum(math.ceil(len(p) / CHARS_PER_TOKEN_EXPECTED) + MESSAGE_OVERHEAD_TOKENS for p in prompts)
    p_cons = sum(math.ceil(len(p) / CHARS_PER_TOKEN_CONSERVATIVE) + MESSAGE_OVERHEAD_TOKENS for p in prompts)
    c_exp = n * min(cfg.max_tokens, ASSUMED_COMPLETION_TOKENS)
    c_worst = n * cfg.max_tokens  # hard cap: max_tokens is sent with every request
    cost_exp = cost_worst = None
    if pricing and pricing.get("prompt_per_mtok") is not None and pricing.get("completion_per_mtok") is not None:
        pp, cp = pricing["prompt_per_mtok"], pricing["completion_per_mtok"]
        cost_exp = (p_exp * pp + c_exp * cp) / 1e6
        cost_worst = (p_cons * pp + c_worst * cp) / 1e6
    est = {
        "model": cfg.model,
        "n_requests_planned": n,
        "n_requests_worst_case_with_retries": n * (cfg.max_retries + 1) * (2 if repair_enabled else 1),
        "prompt_tokens_expected": p_exp,
        "prompt_tokens_conservative": p_cons,
        "completion_tokens_expected": c_exp,
        "completion_tokens_hard_cap": c_worst,
        "token_estimation_method": f"chars/{CHARS_PER_TOKEN_EXPECTED:g} (expected), chars/{CHARS_PER_TOKEN_CONSERVATIVE:g} "
                                   "(conservative) + overhead; NOT a tokenizer count",
        "pricing": pricing,
        "cost_usd_expected": cost_exp,
        "cost_usd_worst_case_no_retries": cost_worst,
        "cost_status": "estimated" if cost_exp is not None else "UNKNOWN (no pricing supplied; NOT zero)",
        "limits": {"max_requests": max_requests, "max_cost_usd": max_cost_usd, "max_tokens_per_request": cfg.max_tokens},
        "controls": {
            "enforced_by_this_client": [
                f"max_tokens={cfg.max_tokens} sent with every request (strict per-response completion cap)",
                f"refuses to start if planned requests > max_requests ({max_requests})" if max_requests else "NO max_requests set",
                "refuses to start if worst-case cost estimate > max_cost_usd, or if pricing is unknown",
                "stops after a response whose reported cost pushes cumulative spend >= max_cost_usd "
                "(can overshoot by the in-flight request; cost is only known after the call)",
                f"bounded retries (max_retries={cfg.max_retries}); 401/402/403 abort the run",
            ],
            "NOT_enforceable_client_side": [
                "provider price changes between estimate and call",
                "hidden reasoning tokens (counted inside max_tokens by OpenRouter, but billing details vary by provider)",
                "responses with missing usage.cost (cost then unknown, never assumed zero)",
            ],
            "recommended_account_side": [
                "set a per-key credit limit in the OpenRouter dashboard BEFORE the run (GET /api/v1/key shows limit/limit_remaining)",
                "use a dedicated, revocable key for the pilot and fund only the amount you accept to lose",
            ],
        },
    }
    est["estimate_id"] = hash_obj({"p": [hash_obj(p) for p in prompts], "cfg": cfg.public_dict(), "pricing": pricing,
                                   "limits": est["limits"]})[:16]
    return est


def check_start_allowed(est: dict[str, Any], allow_unknown_cost: bool = False) -> list[str]:
    """Return a list of blocking reasons (empty = allowed to start)."""
    why = []
    lim = est["limits"]
    if lim["max_requests"] is None:
        why.append("max_requests is not set")
    elif est["n_requests_planned"] > lim["max_requests"]:
        why.append(f"planned requests {est['n_requests_planned']} > max_requests {lim['max_requests']}")
    if lim["max_cost_usd"] is None:
        why.append("max_cost_usd is not set")
    elif est["cost_usd_worst_case_no_retries"] is None:
        if not allow_unknown_cost:
            why.append("pricing unknown, so cost cannot be bounded (supply [pricing] or pass --allow-unknown-cost)")
    elif est["cost_usd_worst_case_no_retries"] > lim["max_cost_usd"]:
        why.append(f"worst-case cost ${est['cost_usd_worst_case_no_retries']:.4f} > max_cost_usd ${lim['max_cost_usd']}")
    return why
