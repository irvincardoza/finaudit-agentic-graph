# Task 2 completeness experiment: results (REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL)

Approved plans: A `1eb4adc8cb843844`, B' `380d0518021a5bc4`, C' `9c39ad73ebbc294c`. Qwen3-30B-A3B-Instruct-2507 via nebius/fp8, temperature 0, 12 `dev50` Task 2 items
(7 passages from SEC cases, 5 matched controls; labels UNREVIEWED). 36 live calls, 0 invalid outputs, stop_reason None in all three runs. Reported cost about $0.0026 (sum of per-call usage.cost).
The provenance audit (`afb audit-runs`, 3 runs) passed: see `reports/PROVENANCE_AUDIT_t2_completeness.md`. No smoke-test-first step was done (A ran in one go; the automatic stop rules were active).

| cond | TPR | TNR | balanced acc | accuracy | prompt / completion tokens |
|---|---|---|---|---|---|
| A paper prompt | 0/7 | 5/5 | 0.50 | 0.42 | 3267 / 1283 |
| B' completeness | 6/7 | 1/5 | 0.53 | 0.58 | 4203 / 2125 |
| C' neutral control | 0/7 | 5/5 | 0.50 | 0.42 | 3855 / 1418 |

Reading: the neutral control reproduced the baseline answer for answer (12/12 unchanged), so prompt length alone changed nothing. The completeness question flipped 9 of 12
answers to "misleading", including 4 of 5 matched controls. Balanced accuracy moved from 0.50 to 0.53, which is one item and well inside noise at n = 12. This is a
**threshold shift** (more "misleading" answers for everything), not shown discrimination. It does not support "improves detection". Explanations were not adjudicated.
Next step if pursued: a larger matched set, probability or confidence output, and a threshold fixed on a separate development split.

## Re-score on the BA-reviewed dev50 labels (added 2026-11-30, offline, no new calls)
`main` now carries a single business-analyst review of dev50 (imported 2026-11-28). Of the 12 Task 2 items, 10 were accepted (6 misleading, 4 clean) and 2 rejected.
On those 10 reviewed items: A baseline TPR 0/6, TNR 4/4, balanced accuracy 0.50; B' completeness TPR 5/6, TNR 0/4, **balanced accuracy 0.42**; C' control 0.50; D probability 0.50.
With human-reviewed labels the completeness prompt is slightly worse than the baseline: it flags every clean passage. One reviewer, 10 items; still a development check.
