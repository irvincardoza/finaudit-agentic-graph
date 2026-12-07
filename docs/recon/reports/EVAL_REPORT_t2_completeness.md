# Standard evaluation report: task2

**PROVISIONAL: labels are UNREVIEWED unless a run says otherwise; small n; no ranking or significance claim**

Positive class: `is_misleading=true`. Invalid output counts as wrong. Intervals: Wilson 95% (proportions, treats items as independent), bootstrap 95% for balanced accuracy resampling issuer (cluster).

| run | parse | n (pos/neg) | valid | always-pos / always-neg acc | accuracy | TPR | TNR | balanced acc | MCC | AUC (n scored) |
|---|---|---|---|---|---|---|---|---|---|---|
| A | strict | 12 (7/5) | 12/12 | 0.58 / 0.42 | 0.42 [0.19, 0.68] | 0.00 [0.00, 0.35] | 1.00 [0.57, 1.00] | 0.50 [0.50, 0.50] | n/a | n/a (0) |
| A | fence_tolerant | 12 (7/5) | 12/12 | 0.58 / 0.42 | 0.42 [0.19, 0.68] | 0.00 [0.00, 0.35] | 1.00 [0.57, 1.00] | 0.50 [0.50, 0.50] | n/a | n/a (0) |
| B | strict | 12 (7/5) | 12/12 | 0.58 / 0.42 | 0.58 [0.32, 0.81] | 0.86 [0.49, 0.97] | 0.20 [0.04, 0.62] | 0.53 [0.31, 0.80] | 0.08 | n/a (0) |
| B | fence_tolerant | 12 (7/5) | 12/12 | 0.58 / 0.42 | 0.58 [0.32, 0.81] | 0.86 [0.49, 0.97] | 0.20 [0.04, 0.62] | 0.53 [0.31, 0.80] | 0.08 | n/a (0) |
| C | strict | 12 (7/5) | 12/12 | 0.58 / 0.42 | 0.42 [0.19, 0.68] | 0.00 [0.00, 0.35] | 1.00 [0.57, 1.00] | 0.50 [0.50, 0.50] | n/a | n/a (0) |
| C | fence_tolerant | 12 (7/5) | 12/12 | 0.58 / 0.42 | 0.42 [0.19, 0.68] | 0.00 [0.00, 0.35] | 1.00 [0.57, 1.00] | 0.50 [0.50, 0.50] | n/a | n/a (0) |

Read with care: at these sample sizes the intervals are wide; a balanced accuracy near 0.5 means the answers carry no usable signal for this class pair, and a high accuracy next to a high always-positive baseline shows nothing.
