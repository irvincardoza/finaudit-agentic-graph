# Batch 2 import summary (2026-11-30, offline)

Dataset: `data/versions/reviewed_v1` = dev50 (51, BA batch 1) + the frozen issuer-disjoint Task 3 test split (68, BA batch 2).
Split recorded in `data/versions/reviewed_v1/SPLIT.json` (dev vs test_t3; example records unchanged). Built by `scripts/data/make_reviewed_v1.py`.

| set | accepted | rejected | escalated |
|---|---|---|---|
| dev (T1 4, T2 12, T3 35) | 46 | 3 | 2 |
| test_t3 (68) | 67 | 0 | 1 (`ex_case_gtadvanc_aaer4045_t3`) |

Test gold (67): REVENUE_TIMING 25, ACCOUNTING_ESTIMATE 15, NARRATIVE_DISTORTION 15, EXPENSE_DEFERRAL 10, EARNINGS_SMOOTHING 2 (very few; per-class numbers for it are not meaningful).
The BA changed the category of 10 of the 67 AI drafts (mostly ACCOUNTING_ESTIMATE -> EXPENSE_DEFERRAL) and revised 6 more explanations.

Blind subset (18 items, answered before seeing the AI draft): the reviewer's blind category equals his final adjudicated category on 18/18
(Cohen's kappa 1.00), so on these items the draft did not change his answer. Blind vs the AI draft: 13/18 agree, kappa 0.64.
Both numbers come from ONE reviewer; they are not inter-annotator agreement, which still needs a second person.
