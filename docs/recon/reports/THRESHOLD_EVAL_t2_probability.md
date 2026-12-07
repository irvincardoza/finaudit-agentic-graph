# Threshold evaluation (leave-one-case-out)

**PROVISIONAL: labels UNREVIEWED unless stated; tiny n; the fitted thresholds come only from the other groups.**

Run: `runs/t2_completeness_D_probability_qwen3-30b_qwen-qwen3-30b-a3b-instruct-2507_live_1adf7cb8`; task task2; scored items 12 (7 positive / 5 negative); groups 8.

| decision rule | TPR | TNR | balanced accuracy | ROC-AUC (threshold-free) |
|---|---|---|---|---|
| fixed threshold 0.5 | 0.00 | 1.00 | 0.50 | 0.50 |
| threshold fitted on other groups | 0.00 | 1.00 | 0.50 | 0.50 |

Folds that fell back to 0.5 (training part lacked a class): none.
Fitted threshold per held-out group: case_cmp_aaer4340_x: 0.10, case_khc_aaer4248: 0.10, case_khc_aaer4248_x: 0.10, case_mat_aaer4355: 0.10, case_rol_aaer4294: 0.10, case_rol_aaer4294_x: 0.10, case_sncr_aaer4302: 0.10, case_sncr_aaer4302_x: 0.10.

If AUC is near 0.5 no threshold can help: the scores do not rank misleading above non-misleading passages.
