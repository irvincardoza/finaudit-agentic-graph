# AuditFraudBench measurement audit (arithmetic on the paper's own Table 1 / Table 2)

Source: arXiv:2606.08345v1 Table 1 (class counts) and Table 2 (scores), transcribed in `src/finaudit/recon/evaluation/table2_check.py`. No data of the authors is used; these are consequences of the published numbers.

| task | n | gold composition | trivial strategy | its score | best published model | gap |
|---|---|---|---|---|---|---|
| Task 1 | 34 | 100% 'attribution incorrect' | always answer 'incorrect' | **1.000** accuracy | 1.000 | +0.000 |
| Task 2 | 294 | 100% 'misleading' | always answer 'misleading' | **1.000** accuracy | 0.245 | -0.755 |
| Task 3 | 295 | RT 110, AE 107, ED 37, ND 23, ES 18 | always answer REVENUE_TIMING | 0.373 accuracy, 0.109 macro-F1 | 0.522 | +0.149 |

## Consequences

1. **Task 2 accuracy is a bias measurement.** With only positives, the published Task 2 accuracies (0.041-0.245) are each model's rate of answering 'misleading'. They say nothing about whether models can *distinguish* misleading from complete narratives: specificity is never measured. Any prompt that makes a model more suspicious will 'improve' Task 2, including one that flags everything.
2. **Task 1 cannot separate models.** Every model scores 0.971-1.000, which a constant answer also reaches.
3. **Task 3 headroom is modest and accuracy flatters it.** The best model is 14.9 points above the majority class; macro-F1 (0.271-0.484) is well below accuracy for most models.
4. **F1 conventions differ by model family** (see `docs/recon/benchmark/measurement_audit/TABLE2_CONSISTENCY.md`), so printed F1s are not comparable across rows.

## Per-model Task 2 reading

| model | published Task 2 acc | = rate of 'misleading' answers | implied 'not misleading' or invalid answers (of 294) |
|---|---|---|---|
| Deepseek-v4-flash | 0.065 | 0.065 | 275 |
| Deepseek-v4-pro | 0.058 | 0.058 | 277 |
| GPT-5.5 | 0.041 | 0.041 | 282 |
| GPT-4.1 | 0.061 | 0.061 | 276 |
| Qwen3-8b-R | 0.095 | 0.095 | 266 |
| Qwen3-32b-R | 0.245 | 0.245 | 222 |
| Qwen3-8b | 0.041 | 0.041 | 282 |
| Qwen3-32b | 0.058 | 0.058 | 277 |

**Fix (this project):** add matched negatives (same-issuer corrected or clean-period passages, same form) and report balanced accuracy, MCC, TPR and TNR (`evaluation/metrics.detection_metrics`). A constant answer then scores balanced accuracy 0.50 and MCC 0.
