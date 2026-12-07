# Model panel (analysis of 2026-11-28; prices from OpenRouter endpoints fetched that day, speeds from our runs)

SOURCES AND HOW EACH NUMBER WAS OBTAINED
- [CAT] OpenRouter public catalogue, GET https://openrouter.ai/api/v1/models. 476 models, fetched 2026-11-28 18:57 UTC with no key and a generic User-Agent. Gives id, context length, created date and reasoning config (mandatory, default effort).
- [EP] OpenRouter per-model endpoints, GET /api/v1/models/<id>/endpoints, for 44 candidates, fetched 2026-11-28 about 19:00 UTC. All prices below are the price of the PINNED provider tag, in USD per 1M tokens (input/output).
- Throughput from OpenRouter is not available. latency_last_30m and throughput_last_30m came back null on all 461 endpoint rows, and the provider web page showed no speed figures either. Every speed number below is therefore [RUNS]: our own measured latencies.
- [RUNS] Aggregated from 191 run dirs under <local path> Fields used: response.latency_s, usage.*_tokens, reasoning_tokens, cost_usd and finish_reason. Cache hits and dry runs were excluded. Invalid-output rates come from predictions.jsonl (invalid_reason).
  - These latencies were measured at about 0.8-1.3k prompt tokens, not 3k.
  - The runner is sequential: grep found no ThreadPool, asyncio or concurrency in src/afbrecon. So "hours" means wall-clock per model, and separate models can run as parallel processes.
- [AFB] <local path>, Sec. 3.1 (p.7).
- Related papers were read via arXiv on 2026-11-28 (listed below).

COST FORMULA
- Ceiling run size: 3,600 calls per model (300 examples x 4 conditions x 3 calls).
- Scenario A (your spec): 3k input + 600 output tokens per call, so cost = 10.8M x input price + 2.16M x output price.
- Scenario B (measured): 3k input + that model's MEASURED mean completion tokens, reasoning included. B is lower or higher than A depending on how verbose the model is.

MEASURED BEHAVIOUR [RUNS]
Columns: OK calls; mean / p90 latency (s); mean completion tokens (reasoning tokens); median tokens/s; % finish=length; strict-parse invalid %; $/call measured.
- gpt-6.2-sol: 243 calls; 2.57 / 4.09 s; 135 (18); 44 tok/s; 0% length; 0% invalid; $0.00311.
- gpt-6-luna: 950 calls; 5.86 / 14.1 s; 542 (343); 77 tok/s; 0% length; 0% invalid; $0.00037.
- claude-haiku-5.5: 330 calls; 4.30 / 6.95 s; 791 (479); 192 tok/s; 9.4% length at max_tokens 1500; 68.4% invalid, almost all ```json fences; $0.00053.
- gpt-4.1: 685 calls; 1.39 / 1.78 s; 125 (0); 0% invalid; $0.00252.
- gpt-5.5: 194 calls; 4.92 s; $0.01157/call.
- deepseek-v4-flash (reasoning off): 1,085 calls; 2.81 / 6.14 s; 271 (0); 91 tok/s; 5.8% length; 17.4% not_json.
- deepseek-v4-pro (reasoning on): 382 calls; 36.8 / 83.1 s; 2,469 (2,359); 9.2% length; 7.8% invalid; $0.00664.
- gpt-oss-120b: 988 calls; 3.83 / 6.97 s; 860 (585); 224 tok/s; 0.8% invalid.
- gpt-oss-20b: 9.22 / 25.1 s; 1,620; 9.9% length; 36.8% invalid.
- nemotron-3-super-120b (reasoning on): 4.23 / 9.88 s; 1,687 (1,503); 368 tok/s; 19.6% length at 4500; 0% invalid.
- qwen3-32b (reasoning off): 8.25 / 28.3 s; 265; 89.1% invalid (fences).
- qwen3-32b-R: 21.6 / 38.4 s; 800; 5.2% invalid.
- qwen3.5-9b (reasoning off): 5.01 s; 267; 0.4% invalid.
- qwen3.5-9b-R: 54.8 / 106.6 s; 3,982; 26.9% length; 16.8% API errors (HTTP 429); 19.9% truncated-empty. This confirms why it "took forever".
- gemma-4-26b (reasoning on): 36.6 / 68.8 s; 2,588; 26.7% length; 100% invalid.
- mistral-small-2603 (reasoning on): 12.7 s; 2,471; 28.3% length; 100% invalid.
- llama-4-scout: 6.86 / 13.9 s; 497; 100% invalid (fences).

The 100%/89%/68% invalid rates are not model failures. They are ```json fences rejected by strict parsing (sample raw_text checked; parse.py has a lenient fence mode). See action 1.

COMPARABILITY EVIDENCE
- [AFB] §3.1 lists the reasoning models GPT-5.5, DeepSeek-V4-Pro and "Qwen3.5" 8B-R/32B-R, and the non-reasoning models GPT-4.1, DeepSeek-V4-flash and Qwen 8B/32B. Temperature was 0 with other settings at default, and open models ran locally on 2x L40S. The tables label the Qwen models "Qwen3-8b/32b", which conflicts with the "Qwen3.5" wording in §3.1. This needs a footnote in our paper.
- EDINET-Bench (ICLR 2026, arXiv 2506.08762): GPT-4o, o4-mini, GPT-5, Claude 3.5 Haiku, 3.5 Sonnet and 3.7 Sonnet, Kimi-K2, DeepSeek-V3 and R1, Llama 3.3 70B, and a Llama-3.2-1B SFT model. Temperature 0, max 4096 tokens.
- Fin-RATE (KDD'26, arXiv 2602.07294): GPT-4.1, GPT-5 with web search, MiMo-V2-Flash, DeepSeek V3/V3.2/R1, GPT-OSS-20B, Llama-3.3-70B, Qwen3-8B/14B/30B-A3B/235B, and four finance-specific models.
- FinVerBench (arXiv 2605.29586, SEC 10-K XBRL): Claude Sonnet 4/4.6, Opus 4.6, GPT-4.1, GPT-5.5/5.4/5.2, DeepSeek V3.2/R1, Qwen3-235B, Llama 4 Maverick and Scout, Gemma 3 27B, MiniMax M2.5. Temperature 0. A Gemini 2.5 Pro run via OpenRouter was dropped because 40 of 108 calls failed.
- AuditAgent (ICAIF 2025, arXiv 2510.00156): Qwen2.5-32B, DeepSeek-V3, DianJin-R1-32B, QwQ-32B, DeepSeek-R1.
- The common pattern: 1-3 closed frontier models plus several open families (Qwen and DeepSeek in every paper, Llama in 3 of 4), reasoning/non-reasoning pairs, temperature 0, and GPT-4.1 as a recurring anchor.

(a) BUDGET PANEL (6 models, mixed), ranked
Prices are [EP] 2026-11-28; speeds [RUNS]; cost shown as A / B.
1. openai/gpt-6.2-sol
   - Pin `openai`; $2 / $10. Do not use openai/fast ($4/$20) or ultrafast ($6/$30). The Google and Azure endpoints also exist, so the pin matters.
   - Reasoning is mandatory, default effort medium [CAT]. Measured mean is only 18 reasoning tokens per call, so it is effectively light. Keep the default and record effort=medium explicitly.
   - Speed: 2.57 s mean, about 2.6 h for the ceiling run. 0% invalid.
   - Cost: $43.20 / $26.46. This is the panel's main cost.
   - Why: the cheap frontier tier and the successor of AFB's GPT-5.5 line, at 1/2.5 of GPT-5.5's $5/$30 [CAT].
2. anthropic/claude-haiku-5.5
   - Pin `anthropic`; $0.1 / $0.5 (created 2026-10-07 [CAT]).
   - Reasoning is optional (efforts none to max, default medium). Measured default: 479 reasoning tokens per call. Pin effort=none, or low, explicitly.
   - Speed: 4.30 s, about 4.3 h. Cost: $2.16 / $2.50.
   - Must use response_format/structured outputs (endpoint supports it) or the lenient parse, because of the 68% fence invalids. Raise max_tokens from 1500 to 4000 or more (9.4% were truncated).
   - Why: second closed lab at open-weight prices.
3. deepseek/deepseek-v4-flash
   - Pin `deepinfra/fp8`; $0.09 / $0.18; seed supported.
   - Reasoning {enabled:false}. That matches AFB, which treats it as non-reasoning; the catalogue default is effort high.
   - Speed: 2.81 s, about 2.8 h. Cost: $1.36 / $1.15.
   - Why: the exact model AFB evaluated.
4. openai/gpt-oss-120b
   - Pin `crusoe/bf16` (measured); $0.05 / $0.25. deepinfra/bf16 is $0.037/$0.17 but was not measured by us.
   - Reasoning is mandatory, effort medium (default).
   - Speed: 3.83 s, about 3.8 h. 0.8% invalid. Cost: $1.08 / $1.31.
   - Why: open-weight reasoning model with the largest E-C3 gains in docs/recon/reports/results_tns_dev50.
5. nvidia/nemotron-3-super-120b-a12b
   - Pin `deepinfra/bf16` (the only endpoint); $0.075 / $0.4.
   - Reasoning on, effort medium. Its catalogue default temperature is 1, so send temperature 0 explicitly. Raise max_tokens to 8000 or use effort low (19.6% were truncated at 4500).
   - Speed: 4.23 s, about 4.2 h; 368 tok/s, the fastest we measured. 0% invalid. Cost: $1.67 / $3.24.
   - Why: a different lab (NVIDIA), hybrid MoE.
6. qwen/qwen3-32b, reasoning OFF
   - Pin `deepinfra/fp8`; $0.08 / $0.28.
   - Speed: 8.25 s, about 8.2 h. Cost: $1.47 / $1.13.
   - Why: AFB anchor model. 89% strict-invalid from fences, so it needs the lenient parse; deepinfra rf=True, so structured outputs are possible.
   - Optional reasoning-ON twin for an AFB-style reasoning ablation: +$1.47 / $1.67, but 21.6 s mean, about 21.6 h at the ceiling. Run it only on the 1-call conditions (C0 plus the final method), about 600 calls and about 3.6 h.

Panel (a) total: A ≈ $50.94, B ≈ $35.79. Adding qwen3-32b-R on the full ceiling gives about $52.4 / $37.5. About 70% of the cost is gpt-6.2-sol; without it the other five cost under $10.

Optional 7th, chosen for lab diversity (unmeasured, needs a 20-call smoke test for speed):
- google/gemini-3.5-flash-lite: pin `google-ai-studio`, $0.3 / $2.5, A $8.64. The /flex tier is $0.15/$1.25 but slower. Reasoning is mandatory with default effort minimal.
- Measured fallback instead: openai/gpt-6-luna, pin `openai`, $0.1/$0.5, A $2.16 / B $2.06, 5.9 h, 0% invalid. It is the same lab as Sol, though.

Optional AFB anchor: openai/gpt-4.1 ($2 / $8 [CAT], 1.39 s, 0% invalid) on C0 only. That is 300 calls, about $3.24 under the A token budget.

(b) OPEN-WEIGHT-ONLY PANEL, ranked
Six labs, 9B to 120B, dense and MoE, reasoning on and off.
1. gpt-oss-120b: crusoe/bf16, reasoning medium. $1.08 / $1.31; 3.8 h.
2. deepseek-v4-flash: deepinfra/fp8, reasoning off. $1.36 / $1.15; 2.8 h. AFB-exact.
3. nemotron-3-super-120b-a12b: deepinfra/bf16, reasoning on. $1.67 / $3.24; 4.2 h.
4. qwen3-32b: deepinfra/fp8, reasoning off. $1.47 / $1.13; 8.2 h. AFB-exact. Optional R-on twin on the subset described above.
5. meta-llama/llama-4-scout
   - Pin deepinfra/fp8; $0.1 / $0.3; no reasoning.
   - Speed: 6.86 s, about 6.9 h. Cost: $1.73 / $1.62.
   - deepinfra does not support response_format for this model (rf=False [EP]), so the lenient parse is required.
   - Why: Meta family, used in FinVerBench. llama-4-maverick on parasail/fp8 ($0.35 / $1, rf=True, A $5.94) is the unmeasured upgrade.
6. qwen/qwen3.5-9b, reasoning OFF
   - Pin deepinfra/bf16; $0.1 / $0.15.
   - Speed: 5.01 s, about 5.0 h; 0.4% invalid. Cost: $1.40 / $1.22.
   - Why: the small-model point, analogous to AFB's 8B. Do NOT enable reasoning.

Panel (b) total: A ≈ $8.71, B ≈ $9.67; about $10.2 / $11.3 with the qwen3-32b-R twin.

Optional frontier-scale open 7th (all unmeasured; smoke-test speed first):
- qwen/qwen3.5-397b-a17b: alibaba, $0.39 / $2.34, A $9.27, reasoning configurable.
- deepseek/deepseek-v4.1-flash: deepinfra/fp8, $0.14 / $0.42, A $2.42. Its default effort is high, so set none or low.
- xiaomi/mimo-v2.6-flash: xiaomi/fp8, $0.14 / $0.28, A $2.12. Fin-RATE used MiMo-V2-Flash.

EXCLUDED, WITH REASONS
- deepseek-v4-pro: 36.8 s mean, about 37 h and B $37 at the ceiling. The GMICloud endpoint used in the dev50 runs is no longer listed [EP]. Novita is $1.28/$2.56 and deepinfra $1.3/$2.6.
- qwen3.5-9b-R: 54.8 s mean, HTTP 429s, truncation.
- gemma-4-26b and mistral-small-2603 with reasoning on: 12.7-36.6 s, 27-28% truncated. If kept, run them with reasoning off.
- gpt-5.5: $5 / $30.
- GLM-5.3-flash and MiniMax-M3.1-flash: reasoning is mandatory with default effort "max" [CAT], so they are a slowness risk unless effort is set to low.
- kimi-k2.6 (A $18.9), grok-4.3 (A $18.9), gemini-3.8-flash (A $16.2): too costly for the diversity they add.
- Opus and Fable tiers: excluded, as you asked.

ACTIONS THAT CHANGE RESULTS MORE THAN MODEL CHOICE
1. The strict parser rejects ```json fences, so the "invalid" columns measure formatting. Pre-register one parse convention: structured outputs where the pinned endpoint has rf=True, plus lenient fence-stripping as primary, with strict reported as secondary. Doing this openly keeps us within AGENTS.md rule 7 (no silent pick of the highest-scoring convention).
2. Pin the reasoning effort explicitly for every model, including "default" ones. reasoning:null on gpt-6-luna still produced 343 reasoning tokens on average.
3. Raise max_tokens for the non-reasoning configs from 1200 to about 2000; 5.8-8.7% currently hit finish=length.
4. Pin providers with allow_fallbacks=false and data_collection=deny, as the existing configs already do. Re-read [EP] prices on run day, because they drift: v4-pro's catalogue headline price is $0.89/$1.51 while its listed endpoints run $0.21 to $1.65.

Panel used by configs/recon/experiments/ag2 (scripts/recon/experiments/make_ag2_matrix.py): the budget panel (a) above; reasoning settings as pinned in each model's dev50/tns_dev50 config; max_tokens floor 3000 for every condition of a model.

Sources: https://openrouter.ai/api/v1/models ; https://openrouter.ai/api/v1/models/<id>/endpoints ; https://arxiv.org/abs/2506.08762 ; https://arxiv.org/html/2602.07294 ; https://arxiv.org/html/2605.29586 ; https://arxiv.org/html/2510.00156v1 ; local <local path>
KEY:
 - Budget panel, ranked: gpt-6.2-sol (pin openai, $2/$10, mandatory reasoning at default medium but only 18 reasoning tokens per call measured, 2.6 s); claude-haiku-5.5 (anthropic, $0.1/$0.5); deepseek-v4-flash (deepinfra/fp8, reasoning off, AFB-exact); gpt-oss-120b (crusoe/bf16); nemotron-3-super-120b (deepinfra/bf16, reasoning on); qwen3-32b (deepinfra/fp8, reasoning off, AFB-exact, optional reasoning-on twin). Ceiling cost about $51 (your 3k/600 token spec) or $36 (measured output lengths); about 70% of that is gpt-6.2-sol.

**Panel change (2026-11-29, during the final run).** nemotron-3-super-120b was replaced by **llama-4-scout** (deepinfra/fp8, $0.10/$0.30, about 6.9 s per call measured, open-weight, Meta), at the user's request. Nemotron's reasoning made extraction calls take 25-95 s, which made it the critical path. The panel keeps six models from five labs: OpenAI ×2, Anthropic, DeepSeek, Meta, Qwen. Llama fences its JSON, so it is 100% strict-invalid; lenient parsing is the primary convention. Nemotron's partial runs stay under `runs/` but are not in PLAN.json or any result.
