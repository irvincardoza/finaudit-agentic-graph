# Controlled development comparison A + B + C: payloads REVISED after pre-run checks; NOT EXECUTED

**Status: you approved A, B and C (not D) on the condition that the pre-run checks leave the approved payloads unchanged. They did not: B and C changed, so no paid request has been made and the run waits for your approval of the replacement plan IDs below (A is unchanged).** Details of the changes: `reports/DERIVED_FACTS_AUDIT.md`, `reports/CUE_LEXICON_AUDIT.md`. D is not approved and not run.

| cond | previously approved plan ID | replacement plan ID | why |
|---|---|---|---|
| A | `b25f2298fb789e74` | `b25f2298fb789e74` (unchanged) | - |
| B | `2d6d26c57b4e8312` | **`f945c444d9342ca1`** | derived-delta rules (kind, period/unit checks, no percent on negative bases), textual leaves moved out of the figure table, corrected figure-mention tags, `unstated` wording scoped to the input, characterising cue words removed (`structured_facts_v2`) |
| C | `e751d215625f53cd` | **`fff0a9775bea0fc1`** | control no longer carries derived deltas (it is now format-only) and textual leaves moved out of the figure table |
All labels are **UNREVIEWED, assistant-drafted proposals**; every result would carry the banner `REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES`. This is a development set, **not** a held-out test.

## 1. Question
Does presenting the *same task-visible evidence* as deterministic structured facts (B) change a fixed model's answers compared with the original paper-style prompt (A)? Two optional controls separate formatting from content (C) and output compliance from accuracy (D).

| | condition | what changes vs A | extra inference calls | config |
|---|---|---|---|---|
| **A** | original prompt (prompt-only JSON, paper Templates 1-3) | nothing (reference) | 0 | `configs/experiments/dev_cmp_v3_A_baseline_qwen.toml` |
| **B** | structured facts | evidence block replaced by `structured_facts_v2` JSON (verbatim sentences + spans + numbers + cue matches + derived deltas + `unstated` flags); instructions and output contract byte-identical | **0** (deterministic) | `..._B_structured_facts_qwen.toml` |
| C (optional) | format control | same JSON wrapper and spans as B, **no annotations** | 0 | `..._C_format_control_qwen.toml` |
| D (optional, separate approval) | schema-constrained output | baseline prompt + strict JSON Schema `response_format` | 0 | `..._D_schema_output_qwen.toml` |

**Compute is not matched.** B and C add no inference call, but both lengthen the input (B about 2.0x, C about 1.2x the baseline's expected prompt tokens), so their token budget, cost and latency differ from A. C is a *format control* (same JSON wrapper and spans, no annotations); it is **not** an exact length or compute control, and no padding condition or extra condition is added in this pilot. Measured input tokens, output tokens and latency are reported for every condition.

## 2. Fixed across conditions
- **Model/provider:** `qwen/qwen3-30b-a3b-instruct-2507` via OpenRouter provider `nebius/fp8` only, `allow_fallbacks=false`, `require_parameters=true`, `data_collection=deny`. Chosen because it was exercised successfully in the pilot (4/4 strict-valid JSON, no reasoning field, strict model-match passed) and is cheap; **not** because of its accuracy. Endpoint metadata (checked 2026-11-15, free endpoint): supports `temperature`, `max_tokens`, `seed`, `response_format`, `structured_outputs`; pricing $0.10 / $0.30 per million tokens (re-check at approval).
- **Decoding:** temperature 0, `max_tokens` 400, seed 13, no reasoning/effort setting, no tools, no web search, no plugins or response-healing, no repair call, no second attempt.
- **Examples:** the 15 examples of frozen `data/versions/v3_draft` (hash manifest verified), identical in every condition. Tiers (assistant-proposed, fixed rule, `review/v3/validity_records.csv`): **core_preliminary 4** (all Task 3), boundary 5, evidence_limited 4, disputed 2. **Tasks 1 and 2 have no core-preliminary example**, so their results are exploratory.
- **Output policy:** strict parser is primary (the paper's "valid JSON"); a separately named `fence_tolerant` analysis (one outer fence only) is computed offline; invalid outputs count as wrong; no answer repair.
- **Metrics:** accuracy (invalid = wrong), per-class support, represented-class and fixed-class macro-F1 (both reported, difference explained), format compliance, paired per-example answers, tokens, reported cost. ROUGE is not interpretable against assistant-drafted explanations and is not a decision metric.
- **Reserved for a later final evaluation (not used here, not to be tuned on):** Newell Brands (AAER-4469), Power Solutions International (AAER-4169), and the other unscreened inventory issuers.

## 3. Exact plans (offline `afb plan` output)

| cond | plan ID | requests planned | reused from cache | **new calls** | prompt tokens expected / conservative | completion cap (hard) | est. new cost expected / worst-case | `max_cost_usd` cap |
|---|---|---|---|---|---|---|---|---|
| A | `b25f2298fb789e74` | 15 | **4** (byte-identical payloads in the earlier Qwen run's cache) | **11** | 9,795 / 13,018 | 6,000 | $0.0012 / $0.0023 | $0.25 |
| B | `f945c444d9342ca1` | 15 | 0 | **15** | 20,083 / 26,734 | 6,000 | $0.0027 / $0.0045 | $0.25 |
| C | `fff0a9775bea0fc1` | 15 | 0 | **15** | 11,981 / 15,930 | 6,000 | $0.0019 / $0.0034 | $0.25 |
| D (NOT approved, not to be run) | `3576a4037bfcf434` | 15 | 0 | **15** | 9,795 / 13,018 | 6,000 | $0.0017 / $0.0031 | $0.25 |

- **Requested approval (A + B + C): 41 new calls, expected about $0.006, worst-case about $0.010**, each condition capped at $0.25 (existing limits, unchanged). The $5 cumulative project budget is unchanged: the project's recorded spend is about $0.004, and the OpenRouter key itself reports $0.031 total usage (the $0.027 difference is not explained by the project's run records; both are far below $5).
- Estimates use a chars/token heuristic (not a tokenizer) and the listed price; they are not spending guarantees. The client enforces `max_tokens`, the request cap and a stop once reported cumulative cost reaches the cap; it cannot enforce account-side limits (use the dashboard key limit). Unknown cost is never treated as zero.
- Reuse is automatic only when the **entire** request payload hash matches (model, provider controls, prompt, parameters). The four reused examples prove that the new visibility-checked renderer reproduces the historical prompts byte for byte.

## 4. How it would be executed (after approval)
Free preflight first (key present, model/provider/params, context fit, pricing); then a 1-request smoke test per condition; then the rest.
```bash
scripts/afb preflight configs/experiments/dev_cmp_v3_A_baseline_qwen.toml --allow-unreviewed-dev
scripts/afb run configs/experiments/dev_cmp_v3_A_baseline_qwen.toml --allow-unreviewed-dev --live --confirm-plan b25f2298fb789e74 --limit 1
# B: --confirm-plan f945c444d9342ca1     C: --confirm-plan fff0a9775bea0fc1
```
Stop rules (all automatic in the runner for live runs: returned-model mismatch, 401/402/403, 3 consecutive API errors, reasoning output or reasoning tokens in a response (HOLD), 3 consecutive format-invalid responses, request cap, cost cap; a hit halts the run, keeps the response and is reported, not worked around): returned model differs from the request; a `reasoning` field or reasoning tokens appear; any HTTP 401/402/403; strict-invalid on the first 3 responses of a condition; reported cost reaches the cap. After the runs: `afb reanalyze`, `afb audit-runs`, `afb compare-runs A=... B=... [C=... D=...]`.

## 5. What the result could and could not show
- **Could show:** whether B changes answers or format compliance on these 15 items; whether any difference survives the format control C; whether schema mode fixes format problems without changing answers.
- **Cannot show:** that B "improves" anything (n = 15, one model, one seed, unreviewed gold); anything about other models; any comparison with the paper's Table 2.
- **Known threats:** gold is assistant-drafted (agreement with it is circular); tiers are assistant-assigned; the cue lexicon was written after the draft examples were seen (hash recorded, not tuned on results); Task 3 inputs share vocabulary with the definitions; for Task 3 the new examples contain few numbers so B adds mostly sentence segmentation and cue tags; Task 2 items whose decisive evidence is outside the passage cannot be settled by any presentation of the passage.

## 6. Not requested
No D, no new model, no DeepSeek resume (still held), no repair, no multi-agent or retrieval step, no live SEC download, no representation tuning.
