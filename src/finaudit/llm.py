"""Model access: one small interface, two providers (Anthropic, OpenRouter), a disk cache and a cost meter.

Standard library only. Nothing here runs unless you pass --live; tests use `ScriptedClient`.

    client = make_client(models_cfg)           # models_cfg = the [models.*] tables of configs/default.toml
    text = client.ask("planner", prompt)       # the same signature the agents use: ask(role, prompt) -> text
    client.usage                               # {role: {calls, prompt_tokens, completion_tokens, cost_usd}}

Cost is tokens x the prices written in the config. A reply without token counts stops the run: a missing cost is
never treated as zero.

Repeated runs: the disk cache is keyed on (model settings, prompt, cache_salt). Two runs with the same salt get the same
cached replies, so they are NOT independent samples. Give every repeat its own `cache_salt` (the CLI does: --runs N) or turn the
cache off (use_cache=False). Only calls that really went to the API count against the cost cap (`spent`); a cache replay is
free and is counted separately (`replayed`).

Sampling: `temperature` is sent whenever the model settings contain it (`[run] temperature` in the config is copied into
every model). Leave it out to use the provider's default, which for the Anthropic API is 1.0.
"""
from __future__ import annotations

import hashlib
import json
import os
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Callable

ANTHROPIC_URL = "https://api.anthropic.com/v1/messages"
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


class CostCapReached(RuntimeError):
    pass


def load_env(path: str = ".env") -> None:
    """Read KEY=VALUE lines from .env into os.environ (existing variables win). Never prints values."""
    p = Path(path)
    if not p.exists():
        return
    for line in p.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


class Client:
    """Base class: caching, usage and cost accounting. Subclasses implement `_call`."""

    def __init__(self, models: dict[str, dict[str, Any]], max_cost_usd: float, cache_dir: str | None = "runs/cache",
                 cache_salt: str = "", use_cache: bool = True):
        self.models, self.max_cost_usd = models, max_cost_usd
        self.cache_dir = Path(cache_dir) if cache_dir and use_cache else None
        self.cache_salt = cache_salt
        self.usage: dict[str, dict[str, float]] = {}
        self.spent = 0.0      # USD of calls that really went to the API (this is what the cost cap watches)
        self.replayed = 0.0   # USD the cache replays would have cost; never charged

    def _call(self, cfg: dict[str, Any], prompt: str) -> tuple[str, int, int]:  # text, prompt tokens, completion tokens
        raise NotImplementedError

    def ask(self, role: str, prompt: str) -> str:
        cfg = self.models[role]
        key = hashlib.sha256(json.dumps([cfg, prompt, self.cache_salt], sort_keys=True).encode()).hexdigest()
        cached = None
        if self.cache_dir and (self.cache_dir / key).exists():
            cached = json.loads((self.cache_dir / key).read_text())
        replay = cached is not None
        if cached is None:
            text, p_in, p_out = self._call(cfg, prompt)
            cached = {"text": text, "prompt_tokens": p_in, "completion_tokens": p_out}
            if self.cache_dir:
                self.cache_dir.mkdir(parents=True, exist_ok=True)
                (self.cache_dir / key).write_text(json.dumps(cached))
        cost = (cached["prompt_tokens"] * cfg["prompt_per_mtok"] + cached["completion_tokens"] * cfg["completion_per_mtok"]) / 1e6
        u = self.usage.setdefault(role, {"calls": 0, "replayed_calls": 0, "prompt_tokens": 0, "completion_tokens": 0, "cost_usd": 0.0})
        u["calls"] += 1
        u["replayed_calls"] = u.get("replayed_calls", 0) + int(replay)
        u["prompt_tokens"] += cached["prompt_tokens"]
        u["completion_tokens"] += cached["completion_tokens"]
        u["cost_usd"] += cost  # what the call is worth, replayed or not, so per-example costs stay comparable
        if replay:
            self.replayed += cost
            return cached["text"]
        self.spent += cost
        if self.spent > self.max_cost_usd:
            raise CostCapReached(f"cost cap reached: ${self.spent:.4f} > ${self.max_cost_usd}")
        return cached["text"]

    def snapshot(self) -> dict[str, dict[str, float]]:
        return {k: dict(v) for k, v in self.usage.items()}

    def reset_usage(self) -> None:
        self.usage = {}


def _post(url: str, headers: dict[str, str], body: dict[str, Any], timeout: float = 600.0, retries: int = 4) -> dict[str, Any]:
    import http.client, time
    data = json.dumps(body).encode()
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, data=data, headers={"content-type": "application/json", **headers})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 529) and attempt < retries:
                time.sleep(4 * 2 ** attempt)
                continue
            raise RuntimeError(f"{url} returned HTTP {e.code}: {e.read()[:300]!r}") from None
        except (urllib.error.URLError, TimeoutError, ConnectionError, http.client.HTTPException):  # e.g. IncompleteRead: a reply cut off mid-stream
            if attempt < retries:
                time.sleep(4 * 2 ** attempt)
                continue
            raise
    raise RuntimeError("unreachable")


def _body(cfg: dict[str, Any], prompt: str) -> dict[str, Any]:
    body = {"model": cfg["model"], "max_tokens": cfg.get("max_tokens", 2000), "messages": [{"role": "user", "content": prompt}]}
    if cfg.get("temperature") is not None:  # only when set: otherwise the provider's default applies
        body["temperature"] = float(cfg["temperature"])
    return body


class AnthropicClient(Client):
    def _call(self, cfg, prompt):
        key = os.environ.get("ANTHROPIC_API_KEY")
        if not key:
            raise SystemExit("ANTHROPIC_API_KEY is not set (copy .env.example to .env)")
        r = _post(ANTHROPIC_URL, {"x-api-key": key, "anthropic-version": "2023-06-01"},
                  _body(cfg, prompt))
        u = r.get("usage") or {}
        if "input_tokens" not in u or "output_tokens" not in u:
            raise SystemExit("reply had no token counts; stopping (a missing cost is never treated as zero)")
        return "".join(b.get("text", "") for b in r.get("content", [])), int(u["input_tokens"]), int(u["output_tokens"])


class OpenRouterClient(Client):
    def _call(self, cfg, prompt):
        key = os.environ.get("OPENROUTER_API_KEY")
        if not key:
            raise SystemExit("OPENROUTER_API_KEY is not set (copy .env.example to .env)")
        r = _post(OPENROUTER_URL, {"authorization": f"Bearer {key}"},
                  _body(cfg, prompt))
        u = r.get("usage") or {}
        if "prompt_tokens" not in u or "completion_tokens" not in u:
            raise SystemExit("reply had no token counts; stopping (a missing cost is never treated as zero)")
        return r["choices"][0]["message"]["content"] or "", int(u["prompt_tokens"]), int(u["completion_tokens"])


class ScriptedClient(Client):
    """Offline stand-in for tests and demos: `script(role, prompt) -> text`. Costs nothing."""

    def __init__(self, script: Callable[[str, str], str]):
        zero = {"prompt_per_mtok": 0, "completion_per_mtok": 0}
        super().__init__({r: dict(zero) for r in ("planner", "explorer", "judge", "critic", "triage", "query")}, 1e9, None)
        self.script = script

    def _call(self, cfg, prompt):
        return self.script("", prompt), len(prompt) // 4, 50

    def ask(self, role: str, prompt: str) -> str:
        text = self.script(role, prompt)
        u = self.usage.setdefault(role, {"calls": 0, "prompt_tokens": 0, "completion_tokens": 0, "cost_usd": 0.0})
        u["calls"] += 1
        u["prompt_tokens"] += len(prompt) // 4
        u["completion_tokens"] += len(text) // 4
        return text


def make_client(cfg: dict[str, Any], cache_dir: str | None = "runs/cache", cache_salt: str = "", use_cache: bool = True,
                temperature: float | None = None) -> Client:
    """`temperature` (or `[run] temperature` in the config) is copied into every model that does not set its own."""
    run = cfg.get("run", {})
    provider = run.get("provider", "anthropic")
    cls = {"anthropic": AnthropicClient, "openrouter": OpenRouterClient}[provider]
    load_env()
    t = temperature if temperature is not None else run.get("temperature")
    models = {r: ({"temperature": t, **m} if t is not None else dict(m)) for r, m in cfg["models"].items()}
    if temperature is not None:
        models = {r: {**m, "temperature": temperature} for r, m in models.items()}
    return cls(models, float(run["max_cost_usd"]), cache_dir, cache_salt, use_cache)
