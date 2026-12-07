# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES: tiny sample, no ranking implied

# Offline re-analysis of the four-model smoke test (stored responses only)

No model was called. Original strict results are unchanged (`predictions.jsonl`, `metrics.json`, `report.md` in each run folder). The `fence_tolerant` columns are a **separately named secondary analysis**: exactly one complete outer Markdown fence may be removed; the remainder must still be a single JSON object with exactly the required keys, correct types and allowed values. No other repair (no embedded-object search, no key/label fixing, no second model call).

**Do not read this table as a ranking.** n = 1 (Task 2) and n = 3 (Task 3) per model, labels are UNREVIEWED proposals drafted by an LLM, and DeepSeek completed only 1 of 4 requests.

## task2

| run (alphabetical) | n | strict valid | fence_tolerant valid | fence-wrapped | correct strict | correct fence_tolerant | acc fence_tolerant (invalid=wrong) | macro-F1 fixed | macro-F1 represented |
|---|---|---|---|---|---|---|---|---|---|
| dev_cmp_v3_A_baseline_qwen3-30b_live_b25f2298 | 3 | 3 | 3 | 0 | 0 | 0 | 0.000 | 0.000 | 0.000 |
| dev_cmp_v3_B_structured_facts_qwen3-30b_live_f945c444 | 3 | 3 | 3 | 0 | 0 | 0 | 0.000 | 0.000 | 0.000 |
| dev_cmp_v3_C_format_control_qwen3-30b_live_fff0a977 | 3 | 3 | 3 | 0 | 0 | 0 | 0.000 | 0.000 | 0.000 |

Task 2 has one example with a single gold class (`true`, UNREVIEWED); macro-F1 over such a sample is not informative. Every model answered `false` (not misleading) on the Synchronoss passage; the proposed label depends on evidence that is not inside the passage (see the dataset notes), so this is a test-design finding, not evidence of model weakness.

## task3

| run (alphabetical) | n | strict valid | fence_tolerant valid | fence-wrapped | correct strict | correct fence_tolerant | acc fence_tolerant (invalid=wrong) | macro-F1 fixed | macro-F1 represented |
|---|---|---|---|---|---|---|---|---|---|
| dev_cmp_v3_A_baseline_qwen3-30b_live_b25f2298 | 9 | 9 | 9 | 0 | 6 | 6 | 0.667 | 0.560 | 0.560 |
| dev_cmp_v3_B_structured_facts_qwen3-30b_live_f945c444 | 9 | 9 | 9 | 0 | 6 | 6 | 0.667 | 0.560 | 0.560 |
| dev_cmp_v3_C_format_control_qwen3-30b_live_fff0a977 | 9 | 9 | 9 | 0 | 6 | 6 | 0.667 | 0.560 | 0.560 |

**Why the two F1 columns differ.** Gold support (complete runs): REVENUE_TIMING 1, ACCOUNTING_ESTIMATE 2, EARNINGS_SMOOTHING 1, EXPENSE_DEFERRAL 3, NARRATIVE_DISTORTION 2. Worked example from `dev_cmp_v3_A_baseline_qwen3-30b_live_b25f2298`: fixed = (Σ F1 over all 5 declared classes)/5 = (2.800 + 0.000)/5 = 0.560;  represented = (Σ F1 over the 5 classes with gold support)/5 = 2.800/5 = 0.560.

A declared class with zero gold support can never have a true positive, so its F1 is 0 (recall is undefined; precision is 0 or undefined; both are set to 0 and flagged *_defined=False in the per-class table). The fixed-class macro-F1 averages those 0s in, so fixed = represented-only macro-F1 x (represented classes / declared classes) EXACTLY. The represented-only value removes them from the denominator. Same numerator, different denominator. Neither is 'right': with fewer gold classes than declared, the fixed value mostly reflects sample composition and the represented value mostly reflects which classes were sampled.

The incomplete DeepSeek row has n = 1 (one gold class), so its fixed macro-F1 (0.200 = 1/5) only restates that 4 of 5 classes had no example.

## Format compliance vs substantive accuracy

Format compliance (did the response parse as the required JSON object?) and answer accuracy are different questions. GPT-4o-mini and Kimi K2 put the JSON in a ```json fence, which the strict (paper-style, 'valid JSON') parser rejects; Qwen returned bare JSON. The difference between the strict and fence-tolerant columns is therefore a statement about output formatting, not about forensic ability.

