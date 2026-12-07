# Task 3 frozen TEST split: results (67 BA-accepted items, 67 issuers)

Gold distribution: {'NARRATIVE_DISTORTION': 15, 'REVENUE_TIMING': 25, 'EARNINGS_SMOOTHING': 2, 'EXPENSE_DEFERRAL': 10, 'ACCOUNTING_ESTIMATE': 15}. Always predicting the majority class (REVENUE_TIMING) scores accuracy 0.37, macro-F1 0.11. Lenient parse; invalid = wrong. Intervals: 95% issuer-clustered bootstrap.

| model | condition | accuracy [95% CI] | macro-F1 [95% CI] | invalid |
|---|---|---|---|---|
| deepseek-v4-flash | baseline | 0.78 [0.67, 0.88] | 0.59 [0.49, 0.68] | 0 |
| deepseek-v4-flash | rules | 0.75 [0.64, 0.85] | 0.58 [0.48, 0.66] | 1 |
| deepseek-v4-flash | ag2_t3 | 0.78 [0.67, 0.87] | 0.61 [0.51, 0.69] | 0 |
| deepseek-v4-flash | ag2_t3_flat | 0.79 [0.69, 0.88] | 0.61 [0.52, 0.69] | 0 |
| deepseek-v4-flash | ag2_t3_shuf | 0.81 [0.70, 0.90] | 0.63 [0.54, 0.71] | 0 |
| deepseek-v4-flash | t3_guided_v1 | 0.81 [0.72, 0.90] | 0.65 [0.56, 0.72] | 2 |
| llama-4-scout | baseline | 0.70 [0.58, 0.81] | 0.51 [0.42, 0.59] | 0 |
| llama-4-scout | rules | 0.75 [0.64, 0.84] | 0.54 [0.45, 0.63] | 0 |
| llama-4-scout | ag2_t3 | 0.78 [0.67, 0.87] | 0.58 [0.47, 0.67] | 0 |
| llama-4-scout | ag2_t3_flat | 0.78 [0.67, 0.87] | 0.58 [0.47, 0.67] | 0 |
| llama-4-scout | ag2_t3_shuf | 0.76 [0.66, 0.85] | 0.57 [0.46, 0.66] | 0 |
| llama-4-scout | t3_guided_v1 | 0.75 [0.64, 0.84] | 0.56 [0.46, 0.64] | 0 |
| qwen3-32b | baseline | 0.72 [0.60, 0.82] | 0.54 [0.42, 0.63] | 0 |
| qwen3-32b | rules | 0.75 [0.64, 0.85] | 0.56 [0.44, 0.65] | 0 |
| qwen3-32b | ag2_t3 | 0.70 [0.58, 0.81] | 0.52 [0.40, 0.61] | 0 |
| qwen3-32b | ag2_t3_flat | 0.70 [0.58, 0.81] | 0.52 [0.40, 0.61] | 0 |
| qwen3-32b | ag2_t3_shuf | 0.72 [0.60, 0.82] | 0.54 [0.43, 0.63] | 0 |
| qwen3-32b | t3_guided_v1 | 0.75 [0.64, 0.84] | 0.56 [0.45, 0.65] | 0 |

## Mean over the three models

| condition | accuracy | macro-F1 |
|---|---|---|
| baseline | 0.731 | 0.548 |
| rules | 0.746 | 0.561 |
| ag2_t3 | 0.751 | 0.569 |
| ag2_t3_flat | 0.756 | 0.571 |
| ag2_t3_shuf | 0.761 | 0.584 |
| t3_guided_v1 | 0.766 | 0.589 |

## Per-class recall, mean over models

| condition | REVENUE_TIMING | ACCOUNTING_ESTIMATE | EARNINGS_SMOOTHING | EXPENSE_DEFERRAL | NARRATIVE_DISTORTION |
|---|---|---|---|---|---|
| baseline | 0.92 (n=25) | 0.64 (n=15) | 0.00 (n=2) | 0.30 (n=10) | 0.89 (n=15) |
| rules | 0.93 (n=25) | 0.69 (n=15) | 0.00 (n=2) | 0.37 (n=10) | 0.84 (n=15) |
| ag2_t3 | 0.96 (n=25) | 0.60 (n=15) | 0.00 (n=2) | 0.47 (n=10) | 0.84 (n=15) |
| ag2_t3_flat | 0.97 (n=25) | 0.58 (n=15) | 0.00 (n=2) | 0.47 (n=10) | 0.87 (n=15) |
| ag2_t3_shuf | 0.95 (n=25) | 0.62 (n=15) | 0.00 (n=2) | 0.50 (n=10) | 0.87 (n=15) |
| t3_guided_v1 | 0.96 (n=25) | 0.71 (n=15) | 0.00 (n=2) | 0.43 (n=10) | 0.82 (n=15) |

## Identity probe (company masked; did the model name it?)

- deepseek-v4-flash: recognized 14/67. Baseline accuracy recognized 0.93 vs not 0.74.
- llama-4-scout: recognized 6/67. Baseline accuracy recognized 0.83 vs not 0.69.
- qwen3-32b: recognized 3/67. Baseline accuracy recognized 1.00 vs not 0.70.

## Paired comparisons (exact McNemar, per model; counts are items only one condition got right)

| model | baseline vs rules | baseline vs ag2_t3 | ag2_t3 vs ag2_t3_shuf |
|---|---|---|---|
| deepseek-v4-flash | 5 vs 3, p=0.73 | 8 vs 8, p=1.00 | 0 vs 2, p=0.50 |
| llama-4-scout | 0 vs 3, p=0.25 | 0 vs 5, p=0.06 | 1 vs 0, p=1.00 |
| qwen3-32b | 1 vs 3, p=0.62 | 3 vs 2, p=1.00 | 0 vs 1, p=1.00 |

## Reading (2026-11-30)
- 18 approved runs (3 models x 6 conditions), 67/67 each, no stop rule triggered, reported cost $0.248. Provenance audit passes for the
  single-call baseline runs; the audit tool does not cover the multi-step method runs.
- All conditions score 0.73-0.76 mean accuracy against 0.37 for always answering the majority class. No condition differs from the
  paper prompt significantly for any model; the shuffled graph again scores at least as well as the real graph.
- The largest gain is on EXPENSE_DEFERRAL recall (0.30 -> 0.47-0.50 with the graph variants), the class the AI drafts also missed most.
  EARNINGS_SMOOTHING has only 2 test items and no condition gets either right.
- The identity probe recognized 3-14 of 67 issuers; recognized cases score higher (e.g. DeepSeek 0.93 vs 0.74), so memorization may help
  on a minority of items. Report results split by recognition.
- One reviewer's labels; 67 items, one issuer each.

## Improved prompt `t3_guided_v1` (frozen before running; added 2026-11-30)
3 approved runs, 67/67 each, reported cost $0.041. Paper Template 3 unchanged plus a decision procedure and the annotation guideline's overlap rules.
- Mean accuracy 0.766 and macro-F1 0.589: the highest of all conditions, but not significantly better than the paper prompt for any model
  (paired counts guided-only vs baseline-only right: DeepSeek 7 vs 5, p=0.77; Llama 4 vs 1, p=0.38; Qwen 4 vs 2, p=0.69) or than `rules` (p>=0.29).
- Per-class recall: ACCOUNTING_ESTIMATE 0.71 (best of all conditions, baseline 0.64); EXPENSE_DEFERRAL 0.43 (baseline 0.30, graph versions 0.47-0.50);
  NARRATIVE_DISTORTION 0.82 (baseline 0.89). EARNINGS_SMOOTHING still 0 of 2.
- DeepSeek produced 2 malformed answers (counted wrong) under this longer prompt.
- Caveat: the labels were made under the same guideline rules the prompt states.
