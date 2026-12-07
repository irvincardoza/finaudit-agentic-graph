# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES
Run 2026-11-15, dataset `v1_draft`, 4 examples (Task 2 x1, Task 3 x3), all labels UNREVIEWED drafts written by the same kind of LLM being tested. Raw runs are in git-ignored `runs/`.

| Model (provider) | Completed | Returned model | Strict-parse valid | Tokens in/out | Cost USD | Mean latency |
|---|---|---|---|---|---|---|
| openai/gpt-4o-mini (OpenAI) | 4/4 | as requested | 0/4 (all wrapped in ```json fences) | 2061 / 298 | 0.00049 | 1.45 s |
| qwen/qwen3-30b-a3b-instruct-2507 (Nebius) | 4/4 | as requested | 4/4 | 2129 / 505 | 0.00036 | 1.79 s |
| moonshotai/kimi-k2 (Novita) | 4/4 | as requested | 0/4 (fences) | 2086 / 628 | 0.00263 | 5.18 s |
| deepseek/deepseek-v3.2 (GMICloud) | **1/4, HELD** | as requested | 1/1 | 623 / 183 | 0.00019 | 4.39 s |

DeepSeek held: the smoke response contained a `reasoning` field and 111 reasoning tokens although the catalog listed reasoning as default-disabled. The plan said to stop in that case.

Answers vs the UNREVIEWED proposed label (strict = primary policy; lenient = secondary, fences stripped, computed offline from stored raw text):
| Example | Proposed (unreviewed) | gpt-4o-mini | qwen3-30b | kimi-k2 |
|---|---|---|---|---|
| Synchronoss T2 | is_misleading=true | false | false | false |
| Synchronoss T3 | REVENUE_TIMING | REVENUE_TIMING (lenient) | REVENUE_TIMING | REVENUE_TIMING (lenient) |
| Compass T3 | NARRATIVE_DISTORTION | same (lenient) | same | same (lenient) |
| Kraft Heinz T3 | EXPENSE_DEFERRAL | same (lenient) | same | same (lenient) |

Strict accuracy: gpt-4o-mini 0/4, kimi-k2 0/4 (all invalid), qwen 3/4. Lenient accuracy: 3/4 for each model; Task 2 is 0/1 for all. Task 3 macro-F1 over the five declared labels is 0.6 whenever the three items are right (three of five classes have support); with n=3 and n=1 these numbers are descriptive only. ROUGE is computed against my UNREVIEWED draft explanations, not reviewed gold, and is not meaningful yet.

Caveats: four unreviewed items; the proposed labels were drafted by an LLM, so agreement does not validate them; Task 3 inputs share vocabulary with the category definitions; the Task 2 passage does not contain the decisive evidence, so a 'not misleading' answer shows missing information, not a reasoning failure; nothing here is comparable with the published paper.
