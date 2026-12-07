"""OpenRouter live preflight (read-only, FREE endpoints only: /models, /models/{id}/endpoints, /key, /models/user). No chat completions.

Without OPENROUTER_API_KEY only the public catalog checks run and key-dependent checks are reported NOT_VERIFIED (never PASS).
The key is read from the environment/.env, sent only as an Authorization header, and never printed.
"""
from __future__ import annotations

import os
from typing import Any

import httpx

from .estimate import CHARS_PER_TOKEN_CONSERVATIVE
from .openrouter import BASE_URL, ModelConfig

PASS, FAIL, NOTV = "PASS", "FAIL", "NOT_VERIFIED"


def _get(path: str, key: str | None, timeout: float = 30.0) -> tuple[int, Any]:
    h = {"User-Agent": "afbrecon-preflight"}
    if key:
        h["Authorization"] = f"Bearer {key}"
    r = httpx.get(f"{BASE_URL}{path}", headers=h, timeout=timeout)
    try:
        return r.status_code, r.json()
    except ValueError:
        return r.status_code, None


def preflight(cfg: ModelConfig, prompts: list[str], transport: Any = None) -> dict[str, Any]:
    key = os.environ.get("OPENROUTER_API_KEY") or None
    checks: list[dict[str, Any]] = []

    def add(name: str, status: str, detail: str) -> None:
        checks.append({"check": name, "status": status, "detail": detail})

    add("API key present in environment", PASS if key else FAIL,
        "OPENROUTER_API_KEY is set (value not shown)" if key else "OPENROUTER_API_KEY is not set: set it locally (see README / .env.example); it is never requested in chat")

    # --- public endpoint metadata
    code, ep = _get(f"/models/{cfg.model}/endpoints", None)
    data = (ep or {}).get("data") if code == 200 else None
    if not data:
        add("model exists in public catalog", FAIL, f"GET /models/{cfg.model}/endpoints -> HTTP {code}")
        return {"model": cfg.model, "checks": checks, "ok": False, "key_present": bool(key)}
    add("model exists in public catalog", PASS, f"{data['id']} ({data.get('name')})")
    only = [str(x).lower() for x in cfg.provider.get("only", [])]
    eps = [e for e in data["endpoints"] if not only or e.get("tag", "").lower() in only or e.get("provider_name", "").lower() in only]
    add("one explicit provider endpoint", PASS if len(eps) >= 1 and only else FAIL,
        f"provider.only={only}; matching endpoints: " + "; ".join(f"{e['provider_name']}[{e['tag']}]" for e in eps) if eps else f"no endpoint matches provider.only={only}")
    need = ({"max_tokens"} | (set() if cfg.omit_temperature else {"temperature"})) | ({"seed"} if cfg.seed is not None and not cfg.omit_seed else set()) | ({"response_format"} if cfg.response_format != "none" else set()) | ({"structured_outputs"} if cfg.response_format == "json_schema" else set())
    longest = max((len(p) for p in prompts), default=0)
    need_ctx = int(longest / CHARS_PER_TOKEN_CONSERVATIVE) + cfg.max_tokens + 50
    summary: list[dict[str, Any]] = []
    for e in eps:
        sp = set(e.get("supported_parameters") or [])
        miss = sorted(need - sp)
        add(f"endpoint {e['tag']}: required parameters", PASS if not miss else FAIL, f"needs {sorted(need)}; missing {miss}; supports {sorted(sp)}")
        add(f"endpoint {e['tag']}: context fits longest prompt", PASS if (e.get("context_length") or 0) >= need_ctx else FAIL,
            f"context {e.get('context_length')} vs ~{need_ctx} tokens needed (conservative estimate)")
        add(f"endpoint {e['tag']}: max_tokens within endpoint limit", PASS if (e.get("max_completion_tokens") or 0) >= cfg.max_tokens else FAIL,
            f"endpoint max_completion_tokens={e.get('max_completion_tokens')} vs requested {cfg.max_tokens}")
        pr = e.get("pricing") or {}
        try:
            pp, cc = float(pr["prompt"]) * 1e6, float(pr["completion"]) * 1e6
            add(f"endpoint {e['tag']}: pricing known", PASS, f"prompt ${pp:.4f}/M tokens, completion ${cc:.4f}/M tokens (public endpoint listing)")
        except (KeyError, TypeError, ValueError):
            pp = cc = None
            add(f"endpoint {e['tag']}: pricing known", FAIL, "pricing missing")
        summary.append({"tag": e["tag"], "provider": e["provider_name"], "prompt_per_mtok": pp, "completion_per_mtok": cc, "context_length": e.get("context_length"),
                        "max_completion_tokens": e.get("max_completion_tokens"), "supported_parameters": sorted(e.get("supported_parameters") or []),
                        "quantization": e.get("quantization"), "uptime_last_30m": e.get("uptime_last_30m"), "canonical_model": e.get("name")})
    # --- model identity
    canon = {s["canonical_model"].split(" | ")[-1] for s in summary}
    add("returned-model identity declared", PASS if canon <= set(cfg.accepted_returned_models) | {cfg.model} else FAIL,
        f"endpoint model name(s) {sorted(canon)}; accepted_returned_models={cfg.accepted_returned_models} (anything else aborts the run)")
    # --- key-dependent checks
    if key:
        c1, k = _get("/key", key)
        info = (k or {}).get("data", k) if c1 == 200 else None
        add("key valid; account-side limit visible", PASS if info is not None else FAIL,
            f"HTTP {c1}; limit={info.get('limit') if info else 'n/a'}; limit_remaining={info.get('limit_remaining') if info else 'n/a'}; usage={info.get('usage') if info else 'n/a'}" if info else f"GET /key -> HTTP {c1}")
        c2, u = _get("/models/user", key)
        ids = {m["id"] for m in (u or {}).get("data", [])} if c2 == 200 else set()
        add("model accessible to THIS key", PASS if cfg.model in ids else FAIL, f"GET /models/user -> HTTP {c2}; {len(ids)} models accessible; contains {cfg.model}: {cfg.model in ids}")
    else:
        add("key valid; account-side limit visible", NOTV, "no key available")
        add("model accessible to THIS key", NOTV, "no key available; the public catalog does not prove access under your account's provider/privacy settings")
    ok = all(c["status"] == PASS for c in checks)
    return {"model": cfg.model, "checks": checks, "ok": ok, "key_present": bool(key), "endpoints": summary, "longest_prompt_chars": longest}
