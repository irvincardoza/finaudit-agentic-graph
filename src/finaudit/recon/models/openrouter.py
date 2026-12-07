"""OpenRouter chat-completions adapter (controlled evaluation use).

Docs consulted 2026-11-15: openrouter.ai/docs/api-reference/overview (request/response fields),
.../guides/routing/provider-selection (provider object), .../api-reference/list-available-models,
.../api-reference/limits (402/403/429 semantics, per-key credit limit).

Deliberate restrictions for controlled comparisons:
* an explicit, fully-qualified model id is required; routers (``openrouter/*``) and variant
  suffixes (``:online`` adds web search, ``:nitro``/``:floor`` reroute) are rejected;
* the ``models`` fallback array, ``route`` and ``plugins`` request fields are never sent;
* provider fallback is OFF by default (``allow_fallbacks=false``);
* the returned model id is compared with the requested one; a mismatch is recorded and (by
  default) aborts the run, so a substitution is never silent;
* the API key lives only in the Authorization header; it is redacted from every stored string.
"""
from __future__ import annotations

import json
import os
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Protocol

import httpx

from ..util import atomic_write_text, canonical_json, hash_obj, redact, sha256_text, utc_now_iso
from ..sec.client import parse_retry_after

BASE_URL = "https://openrouter.ai/api/v1"
ALLOWED_PROVIDER_KEYS = {"order", "only", "ignore", "allow_fallbacks", "require_parameters", "data_collection",
                         "zdr", "sort", "max_price", "quantizations"}


class OpenRouterError(Exception):
    pass


class FatalAPIError(OpenRouterError):
    """401/402/403: auth, credits, or budget. Never retried; the run must stop."""


class ModelMismatch(OpenRouterError):
    pass


def validate_model_id(model: str | None, allow_variant_suffix: bool = False) -> str:
    m = (model or "").strip()
    if not m or "/" not in m:
        raise OpenRouterError("an explicit model id like '<vendor>/<model>' is required (set OPENROUTER_MODEL or [model].model)")
    if m.lower().startswith("openrouter/"):
        raise OpenRouterError(f"{m!r} is a router, not a fixed model; routers are not allowed for controlled comparisons")
    if ":" in m and not allow_variant_suffix:
        raise OpenRouterError(f"{m!r} has a variant suffix (e.g. :online/:nitro/:floor) that changes routing or adds tools; "
                              "pass allow_variant_suffix=true to override deliberately")
    return m


@dataclass
class ModelConfig:
    model: str
    temperature: float = 0.0
    omit_temperature: bool = False  # reasoning models that reject the parameter (e.g. openai/gpt-5.5): send no temperature
    max_tokens: int = 400
    seed: int | None = None
    omit_seed: bool = False  # endpoints that do not support `seed` (e.g. anthropic/*): never send it (votes then differ by sampling only)
    response_format: str = "none"  # none (paper-faithful: prompt-only JSON) | json_object | json_schema
    provider: dict[str, Any] = field(default_factory=lambda: {"allow_fallbacks": False})
    reasoning: dict[str, Any] | None = None  # passed through verbatim when set
    accepted_returned_models: list[str] = field(default_factory=list)
    allow_variant_suffix: bool = False
    timeout_s: float = 120.0
    max_retries: int = 3
    backoff_base: float = 2.0
    strict_model_match: bool = True

    def __post_init__(self) -> None:
        self.model = validate_model_id(self.model, self.allow_variant_suffix)
        bad = set(self.provider) - ALLOWED_PROVIDER_KEYS
        if bad:
            raise OpenRouterError(f"unknown provider options {sorted(bad)}")
        if self.max_tokens <= 0:
            raise OpenRouterError("max_tokens must be a positive integer (strict output-token limit)")
        if self.response_format not in ("none", "json_object", "json_schema"):
            raise OpenRouterError("response_format must be none|json_object|json_schema")

    def public_dict(self) -> dict[str, Any]:
        d = {k: getattr(self, k) for k in ("model", "temperature", "max_tokens", "seed", "response_format", "provider",
                                           "reasoning", "accepted_returned_models", "strict_model_match")}
        # Both flags only when set, so the hashes (and plan IDs) of configs that do not use them are unchanged. INTEGRATION NOTE: the collaborator
        # branch added omit_temperature unconditionally, which would have re-issued the user-approved dev_cmp_v3 plan IDs for identical payloads;
        # plan IDs of collaborator configs with omit_temperature=false therefore differ from the ones recorded in their PLAN.json (payloads and cache keys do not).
        if self.omit_temperature:
            d["omit_temperature"] = True
        if self.omit_seed:
            d["omit_seed"] = True
        return d

    def config_hash(self) -> str:
        return hash_obj(self.public_dict())


@dataclass
class ModelResponse:
    text: str | None
    finish_reason: str | None
    model_requested: str
    model_returned: str | None
    provider: Any
    usage: dict[str, Any]
    cost_usd: float | None  # None = unknown (NEVER treated as zero)
    latency_s: float
    request_hash: str
    attempts: int
    retry_log: list[dict[str, Any]]
    http_status: int | None
    error: str | None
    response_id: str | None
    from_cache: bool = False
    dry_run: bool = False
    model_mismatch: bool = False
    raw: dict[str, Any] | None = None  # full raw response JSON, retained

    def to_dict(self) -> dict[str, Any]:
        return dict(self.__dict__)


class Backend(Protocol):
    def complete(self, prompt: str, cfg: ModelConfig) -> ModelResponse: ...


def json_schema_for(task: str) -> dict[str, Any]:
    from .prompts import TASK3_LABELS, TASK_LABEL_KEY

    key = TASK_LABEL_KEY[task]
    label = {"type": "string", "enum": list(TASK3_LABELS)} if task == "task3" else {"type": "boolean"}
    return {"name": f"afb_{task}", "strict": True,
            "schema": {"type": "object", "properties": {key: label, "explanation": {"type": "string"}},
                       "required": [key, "explanation"], "additionalProperties": False}}


def build_payload(prompt: str, cfg: ModelConfig, task: str | None = None) -> dict[str, Any]:
    p: dict[str, Any] = {
        "model": cfg.model,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": cfg.max_tokens,
        "stream": False,
    }
    if not cfg.omit_temperature:
        p["temperature"] = cfg.temperature
    if cfg.seed is not None and not cfg.omit_seed:
        p["seed"] = cfg.seed
    if cfg.provider:
        p["provider"] = dict(cfg.provider)
    if cfg.reasoning is not None:
        p["reasoning"] = cfg.reasoning
    if cfg.response_format == "json_object":
        p["response_format"] = {"type": "json_object"}
    elif cfg.response_format == "json_schema":
        if task is None:
            raise OpenRouterError("json_schema response_format needs a task")
        p["response_format"] = {"type": "json_schema", "json_schema": json_schema_for(task)}
    for forbidden in ("models", "route", "plugins"):
        assert forbidden not in p
    return p


class OpenRouterClient:
    def __init__(self, api_key: str | None = None, cache_dir: Path | str | None = None,
                 base_url: str = BASE_URL, transport: httpx.BaseTransport | None = None,
                 sleep: Callable[[float], None] = time.sleep, task_hint: str | None = None,
                 readonly_cache_dirs: list[Path | str] | None = None) -> None:
        self._key = api_key or os.environ.get("OPENROUTER_API_KEY")
        if not self._key:
            raise OpenRouterError("OPENROUTER_API_KEY is not set")
        self.base_url = base_url.rstrip("/")
        self.cache_dir = Path(cache_dir) if cache_dir else None
        if self.cache_dir:
            self.cache_dir.mkdir(parents=True, exist_ok=True)
        self._sleep = sleep
        self.task_hint = task_hint
        self.readonly_cache_dirs = [Path(d) for d in (readonly_cache_dirs or [])]  # earlier runs' caches: a hit needs the IDENTICAL request payload hash
        self._http = httpx.Client(transport=transport, timeout=120.0)

    def __repr__(self) -> str:
        return "OpenRouterClient(api_key=***)"

    def close(self) -> None:
        self._http.close()

    def _headers(self) -> dict[str, str]:
        return {"Authorization": f"Bearer {self._key}", "Content-Type": "application/json", "X-Title": "afbrecon"}

    def _scrub(self, text: str) -> str:
        return redact(text, [self._key or ""])

    def complete(self, prompt: str, cfg: ModelConfig, task: str | None = None) -> ModelResponse:
        if self._key and self._key in prompt:
            raise OpenRouterError("API key found inside a prompt; refusing to send")
        payload = build_payload(prompt, cfg, task or self.task_hint)
        req_hash = hash_obj(payload)
        cache_p = (self.cache_dir / f"{req_hash}.json") if self.cache_dir else None
        if cache_p and cache_p.is_file():
            d = json.loads(cache_p.read_text(encoding="utf-8"))
            d["from_cache"] = True
            return ModelResponse(**d)
        for ro in self.readonly_cache_dirs:  # reuse only when the full request (model, provider controls, prompt, params) is byte-identical
            if (ro / f"{req_hash}.json").is_file():
                d = json.loads((ro / f"{req_hash}.json").read_text(encoding="utf-8"))
                d["from_cache"] = True
                return ModelResponse(**d)

        retry_log: list[dict[str, Any]] = []
        t0 = time.monotonic()
        last_err = "unknown"
        for attempt in range(cfg.max_retries + 1):
            try:
                resp = self._http.post(f"{self.base_url}/chat/completions", headers=self._headers(),
                                       content=json.dumps(payload).encode("utf-8"), timeout=cfg.timeout_s)
            except httpx.TransportError as exc:
                last_err = f"transport:{type(exc).__name__}"
                self._retry_wait(cfg, attempt, last_err, None, retry_log)
                continue
            code = resp.status_code
            if code in (401, 402, 403):
                raise FatalAPIError(f"HTTP {code}: {self._scrub(resp.text[:500])}")
            if code in (408, 429) or code >= 500:
                last_err = f"http_{code}"
                self._retry_wait(cfg, attempt, last_err, parse_retry_after(resp.headers.get("retry-after")), retry_log)
                continue
            if code != 200:
                return self._finish(None, cfg, req_hash, attempt + 1, retry_log, code, f"http_{code}:{self._scrub(resp.text[:300])}", t0, cache_p)
            try:
                data = resp.json()
            except ValueError:
                return self._finish(None, cfg, req_hash, attempt + 1, retry_log, code, "non_json_response_body", t0, cache_p)
            err = data.get("error") or (data.get("choices") or [{}])[0].get("error")
            if err:  # OpenRouter can return an error object with HTTP 200
                ecode = err.get("code") if isinstance(err, dict) else None
                if ecode in (401, 402, 403):
                    raise FatalAPIError(f"error {ecode}: {self._scrub(str(err)[:500])}")
                if ecode in (408, 429) or (isinstance(ecode, int) and ecode >= 500):
                    last_err = f"body_error_{ecode}"
                    self._retry_wait(cfg, attempt, last_err, None, retry_log)
                    continue
                return self._finish(data, cfg, req_hash, attempt + 1, retry_log, code, f"body_error:{self._scrub(str(err)[:300])}", t0, cache_p)
            return self._finish(data, cfg, req_hash, attempt + 1, retry_log, code, None, t0, cache_p)
        return self._finish(None, cfg, req_hash, cfg.max_retries + 1, retry_log, None, f"gave_up:{last_err}", t0, cache_p)

    def _retry_wait(self, cfg: ModelConfig, attempt: int, reason: str, retry_after: float | None, log: list) -> None:
        if attempt >= cfg.max_retries:
            return
        delay = min(120.0, retry_after if retry_after is not None else cfg.backoff_base * (2 ** attempt))
        log.append({"attempt": attempt, "reason": reason, "retry_after": retry_after, "sleep_s": delay, "at": utc_now_iso()})
        self._sleep(delay)

    def _finish(self, data: dict | None, cfg: ModelConfig, req_hash: str, attempts: int, retry_log: list,
                status: int | None, error: str | None, t0: float, cache_p: Path | None) -> ModelResponse:
        text = finish = returned = rid = provider = None
        usage: dict[str, Any] = {}
        if data:
            ch = (data.get("choices") or [{}])[0]
            text = (ch.get("message") or {}).get("content")
            finish = ch.get("finish_reason")
            returned, rid, provider = data.get("model"), data.get("id"), data.get("provider")
            usage = data.get("usage") or {}
        cost = usage.get("cost")
        accepted = {cfg.model, *cfg.accepted_returned_models}
        mismatch = bool(returned) and returned not in accepted
        out = ModelResponse(
            text=text, finish_reason=finish, model_requested=cfg.model, model_returned=returned, provider=provider,
            usage=usage, cost_usd=float(cost) if isinstance(cost, (int, float)) else None,
            latency_s=round(time.monotonic() - t0, 3), request_hash=req_hash, attempts=attempts, retry_log=retry_log,
            http_status=status, error=error, response_id=rid, model_mismatch=mismatch, raw=data,
        )
        if cache_p and error is None and not mismatch:  # never cache failures or substitutions
            atomic_write_text(cache_p, json.dumps({**out.to_dict(), "from_cache": False}, ensure_ascii=False))
        return out

    # -- catalog (free call; explicit CLI only) -------------------------------------------------
    def fetch_models(self) -> list[dict[str, Any]]:
        r = self._http.get(f"{self.base_url}/models", headers=self._headers(), timeout=60)
        r.raise_for_status()
        return r.json().get("data", [])

    def key_info(self) -> dict[str, Any]:
        """GET /key: reports the key's credit limit / remaining (account-side spending control)."""
        r = self._http.get(f"{self.base_url}/key", headers=self._headers(), timeout=30)
        r.raise_for_status()
        return r.json().get("data", r.json())


def pricing_from_catalog_entry(entry: dict[str, Any]) -> dict[str, Any] | None:
    """OpenRouter list pricing is USD per TOKEN (strings). Convert to USD per million tokens."""
    pr = entry.get("pricing") or {}
    try:
        p, c = float(pr["prompt"]), float(pr["completion"])
    except (KeyError, TypeError, ValueError):
        return None
    if p < 0 or c < 0:  # "-1" marks dynamic routers
        return None
    return {"prompt_per_mtok": p * 1e6, "completion_per_mtok": c * 1e6, "source": "openrouter /models",
            "model_id": entry.get("id")}
