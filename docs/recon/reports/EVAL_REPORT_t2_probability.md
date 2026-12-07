# Standard evaluation report: task2

**PROVISIONAL: labels are UNREVIEWED unless a run says otherwise; small n; no ranking or significance claim**

Positive class: `is_misleading=true`. Invalid output counts as wrong. Intervals: Wilson 95% (proportions), bootstrap 95% (balanced accuracy).

| run | parse | n (pos/neg) | valid | always-pos / always-neg acc | accuracy | TPR | TNR | balanced acc | MCC | AUC (n scored) |
|---|---|---|---|---|---|---|---|---|---|---|
| D | strict | 12 (7/5) | 12/12 | 0.58 / 0.42 | 0.42 [0.19, 0.68] | 0.00 [0.00, 0.35] | 1.00 [0.57, 1.00] | 0.50 [0.50, 0.50] | n/a | 0.50 (12) |
| &nbsp;&nbsp;D / case_cmp_aaer4340_x | strict | 2 (1/1) | 2/2 | 0.50 / 0.50 | 0.50 [0.09, 0.91] | 0.00 [0.00, 0.79] | 1.00 [0.21, 1.00] | 0.50 [0.50, 0.50] | n/a | 0.50 (2) |
| &nbsp;&nbsp;D / case_khc_aaer4248 | strict | 1 (1/0) | 1/1 | 1.00 / 0.00 | 0.00 [0.00, 0.79] | 0.00 [0.00, 0.79] | n/a | n/a | n/a | n/a (1) |
| &nbsp;&nbsp;D / case_khc_aaer4248_x | strict | 2 (1/1) | 2/2 | 0.50 / 0.50 | 0.50 [0.09, 0.91] | 0.00 [0.00, 0.79] | 1.00 [0.21, 1.00] | 0.50 [0.50, 0.50] | n/a | 0.50 (2) |
| &nbsp;&nbsp;D / case_mat_aaer4355 | strict | 1 (1/0) | 1/1 | 1.00 / 0.00 | 0.00 [0.00, 0.79] | 0.00 [0.00, 0.79] | n/a | n/a | n/a | n/a (1) |
| &nbsp;&nbsp;D / case_rol_aaer4294 | strict | 1 (1/0) | 1/1 | 1.00 / 0.00 | 0.00 [0.00, 0.79] | 0.00 [0.00, 0.79] | n/a | n/a | n/a | n/a (1) |
| &nbsp;&nbsp;D / case_rol_aaer4294_x | strict | 2 (1/1) | 2/2 | 0.50 / 0.50 | 0.50 [0.09, 0.91] | 0.00 [0.00, 0.79] | 1.00 [0.21, 1.00] | 0.50 [0.50, 0.50] | n/a | 0.50 (2) |
| &nbsp;&nbsp;D / case_sncr_aaer4302 | strict | 2 (1/1) | 2/2 | 0.50 / 0.50 | 0.50 [0.09, 0.91] | 0.00 [0.00, 0.79] | 1.00 [0.21, 1.00] | 0.50 [0.50, 0.50] | n/a | 0.50 (2) |
| &nbsp;&nbsp;D / case_sncr_aaer4302_x | strict | 1 (0/1) | 1/1 | 0.00 / 1.00 | 1.00 [0.21, 1.00] | n/a | 1.00 [0.21, 1.00] | n/a | n/a | n/a (1) |
| D | fence_tolerant | 12 (7/5) | 12/12 | 0.58 / 0.42 | 0.42 [0.19, 0.68] | 0.00 [0.00, 0.35] | 1.00 [0.57, 1.00] | 0.50 [0.50, 0.50] | n/a | 0.50 (12) |
| &nbsp;&nbsp;D / case_cmp_aaer4340_x | fence_tolerant | 2 (1/1) | 2/2 | 0.50 / 0.50 | 0.50 [0.09, 0.91] | 0.00 [0.00, 0.79] | 1.00 [0.21, 1.00] | 0.50 [0.50, 0.50] | n/a | 0.50 (2) |
| &nbsp;&nbsp;D / case_khc_aaer4248 | fence_tolerant | 1 (1/0) | 1/1 | 1.00 / 0.00 | 0.00 [0.00, 0.79] | 0.00 [0.00, 0.79] | n/a | n/a | n/a | n/a (1) |
| &nbsp;&nbsp;D / case_khc_aaer4248_x | fence_tolerant | 2 (1/1) | 2/2 | 0.50 / 0.50 | 0.50 [0.09, 0.91] | 0.00 [0.00, 0.79] | 1.00 [0.21, 1.00] | 0.50 [0.50, 0.50] | n/a | 0.50 (2) |
| &nbsp;&nbsp;D / case_mat_aaer4355 | fence_tolerant | 1 (1/0) | 1/1 | 1.00 / 0.00 | 0.00 [0.00, 0.79] | 0.00 [0.00, 0.79] | n/a | n/a | n/a | n/a (1) |
| &nbsp;&nbsp;D / case_rol_aaer4294 | fence_tolerant | 1 (1/0) | 1/1 | 1.00 / 0.00 | 0.00 [0.00, 0.79] | 0.00 [0.00, 0.79] | n/a | n/a | n/a | n/a (1) |
| &nbsp;&nbsp;D / case_rol_aaer4294_x | fence_tolerant | 2 (1/1) | 2/2 | 0.50 / 0.50 | 0.50 [0.09, 0.91] | 0.00 [0.00, 0.79] | 1.00 [0.21, 1.00] | 0.50 [0.50, 0.50] | n/a | 0.50 (2) |
| &nbsp;&nbsp;D / case_sncr_aaer4302 | fence_tolerant | 2 (1/1) | 2/2 | 0.50 / 0.50 | 0.50 [0.09, 0.91] | 0.00 [0.00, 0.79] | 1.00 [0.21, 1.00] | 0.50 [0.50, 0.50] | n/a | 0.50 (2) |
| &nbsp;&nbsp;D / case_sncr_aaer4302_x | fence_tolerant | 1 (0/1) | 1/1 | 0.00 / 1.00 | 1.00 [0.21, 1.00] | n/a | 1.00 [0.21, 1.00] | n/a | n/a | n/a (1) |

Read with care: at these sample sizes the intervals are wide; a balanced accuracy near 0.5 means the answers carry no usable signal for this class pair, and a high accuracy next to a high always-positive baseline shows nothing.
