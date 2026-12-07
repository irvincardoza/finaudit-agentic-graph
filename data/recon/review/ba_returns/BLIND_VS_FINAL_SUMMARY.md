# Blind first pass vs final adjudication, BA batches 1 and 2 (one reviewer; computed 2026-11-30, offline)

The reviewer answered a subset blind (without the AI draft), then adjudicated every item with the draft visible.

| batch | blind items | usable (final label exists) | blind = own final | blind = AI draft |
|---|---|---|---|---|
| 1 (dev50: T1 4, T2 6, T3 10) | 20 | 18 (2 Task 2 items were rejected, so no final label) | 18 / 18 | 16 / 18 |
| 2 (Task 3 test) | 18 | 18 | 18 / 18 (kappa 1.00) | 13 / 18 (kappa 0.64) |

Reading: on 36 of 36 usable items the AI draft did not change the reviewer's own answer, so anchoring on the draft was not visible.
The AI drafts were right on 29 of 36 of those blind items. This is ONE reviewer; it is not inter-annotator agreement (still needs a second person).
Escalated (excluded from gold): batch 1 Baxter (AAER-4283) and Taronis (AAER-4328), both Task 3 boundary cases (T3-R4 vs T3-R5); batch 2 GT Advanced (AAER-4045).
