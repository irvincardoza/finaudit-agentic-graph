# Live run plan: dev_real_v1, four cheap models (NOT executed; awaiting your explicit approval)

Status (2026-11-15): OPENROUTER_API_KEY is saved in `.env` and **valid** (free `GET /key` and `GET /models/user` both HTTP 200; all four models are accessible to this key). Free preflight passes for all four configs. **No chat request has been made.** The key's account-side credit limit is **$10** (not $5); the client-side budget below is $5 total. Lower the key limit to $5 in the OpenRouter dashboard if you want the real cap to match.

## Models (one explicit provider endpoint each; fallbacks off; `require_parameters=true`; no reasoning/effort/tools/web search sent)
| Model (OpenRouter id) | Why this one | Provider endpoint | $/M tokens in / out | Expected returned id | Plan ID |
|---|---|---|---|---|---|
| `openai/gpt-4o-mini` | cheapest **non-reasoning** OpenAI model (`gpt-oss-20b/120b` are cheaper but reasoning is mandatory) | OpenAI (`openai`) | 0.15 / 0.60 | `openai/gpt-4o-mini` or `…-2024-07-18` | `35fdce53af26d492` |
| `qwen/qwen3-30b-a3b-instruct-2507` | non-thinking Qwen instruct; cheapest instruct that supports `seed` on a named endpoint | Nebius fp8 (`nebius/fp8`) | 0.10 / 0.30 | `qwen/qwen3-30b-a3b-instruct-2507` | `d78270d836f79b88` |
| `moonshotai/kimi-k2` (K2 0711) | cheapest Kimi without default reasoning (K2.5/K2.6 enable reasoning by default) | Novita fp8 (`novita/fp8`, the only endpoint) | 0.57 / 2.30 | `moonshotai/kimi-k2` | `a9a8743682c551ad` |
| `deepseek/deepseek-v3.2` | catalog: reasoning not mandatory and `default_enabled=false`; cheapest endpoint supporting `seed` | GMICloud fp8 (`gmicloud/fp8`) | 0.209 / 0.31 | `deepseek/deepseek-v3.2-20251201` | `9f4ba765bd92aa45` |

A returned model id outside the allow-list aborts that model's run. The smoke test also checks that no reasoning tokens appear in `usage` for Qwen, Kimi and DeepSeek; if they do, I stop and tell you instead of continuing.

## Common settings
* Dataset `v1_draft` (frozen v0 + 2 added cases), selected-examples hash `1d0d3707fbc9c6d6…0750`; 4 examples, all **unreviewed**: `ex_case_sncr_aaer4302_t2` (Task 2), `ex_case_sncr_aaer4302_t3`, `ex_case_cmp_aaer4340_t3`, `ex_case_khc_aaer4248_t3` (Task 3). Task 1: pending (no example). Identical prompts (Appendix D templates) for every model.
* Temperature 0, seed 13, max output 400 tokens/request, strict JSON parsing, invalid answers counted wrong and kept verbatim, no repair, no re-asking. Retries: transport/429/5xx up to 3 with backoff and `Retry-After`; 401/402/403 abort; stop after 3 consecutive API errors.
* Max requests: 4 per model, 16 total, **including** each model's smoke test (its first example; not an extra request).
* Budget: $5 total, configured as $1.25 per model config; each run stops when REPORTED cumulative cost reaches its share (can overshoot by one in-flight request).

## Estimated cost (an estimate, not a cap)
| Model | Expected | Worst case, no retries | Worst case, all retries |
|---|---|---|---|
| gpt-4o-mini | $0.0008 | $0.0015 | $0.0060 |
| qwen3-30b-a3b-instruct | $0.0004 | $0.0008 | $0.0033 |
| kimi-k2 | $0.0029 | $0.0057 | $0.0228 |
| deepseek-v3.2 | $0.0007 | $0.0012 | $0.0050 |
| **Total** | **$0.005** | **$0.009** | **$0.037** |

## Commands (after you approve this plan)
```bash
# 1) smoke test per model: exactly one live request, then stop and inspect
scripts/afb run configs/experiments/dev_real_v1_gpt-4o-mini.toml     --allow-unreviewed-dev --live --limit 1 --confirm-plan 35fdce53af26d492
scripts/afb run configs/experiments/dev_real_v1_qwen3-30b-a3b.toml   --allow-unreviewed-dev --live --limit 1 --confirm-plan d78270d836f79b88
scripts/afb run configs/experiments/dev_real_v1_kimi-k2.toml         --allow-unreviewed-dev --live --limit 1 --confirm-plan a9a8743682c551ad
scripts/afb run configs/experiments/dev_real_v1_deepseek-v3.2.toml   --allow-unreviewed-dev --live --limit 1 --confirm-plan 9f4ba765bd92aa45
# 2) only for models whose smoke test validated transport, identity, raw capture, parsing: continue (the smoke result is reused)
scripts/afb run configs/experiments/dev_real_v1_<model>.toml --allow-unreviewed-dev --live --confirm-plan <that model's plan id>
```
Outputs per model (git-ignored `runs/`): prompts, raw responses, parsed answers, separate gold records (UNREVIEWED proposed labels), metrics, manifest (model/provider, config, code hash), report with the banner REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES.
Scores on four unreviewed items are provisional, say nothing about reasoning quality, and are not comparable with the published paper.
