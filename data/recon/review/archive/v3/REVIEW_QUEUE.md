# Review queue: resolve these labels (dataset v3_draft)

**Status: assistant's proposals. 0 of 15 examples are human-reviewed; nothing is approved; `gold_label` is empty everywhere.** Full per-example fields: `validity_records.csv` (15 rows). Full packets: `REVIEW_PACKET_blind.html` (do this first) then `REVIEW_PACKET_adjudication.html`.

## A. Tier counts under the fixed rule

| tier | n | examples |
|---|---|---|
| core_preliminary | 4 | Synchronoss Technologies task3; Compass Minerals International task3; The Kraft Heinz Company task3; Healthcare Services Group task3 |
| boundary | 5 | Mattel task3; Rollins task3; United Parcel Service task3; Elanco Animal Health task3; Barrett Business Services task3 |
| evidence_limited | 4 | Synchronoss Technologies task1; Synchronoss Technologies task2; Mattel task2; Rollins task2 |
| disputed | 2 | Mattel task1; Barrett Business Services task1 |
| out_of_scope | 0 |  |

Task coverage of the core tier: task1=0, task2=0, task3=4. **Tasks 1 and 2 have no core-preliminary example**, so any Task 1/2 development result is exploratory and must say so.

## B. Four quick confirmations (answer yes / no / escalate; each unlocks a core item)

- `ex_case_sncr_aaer4302_t3`: is the dominant mechanism in the description best labelled **REVENUE_TIMING**? (alternatives the assistant saw: NARRATIVE_DISTORTION)
- `ex_case_cmp_aaer4340_t3`: is the dominant mechanism in the description best labelled **NARRATIVE_DISTORTION**? (alternatives the assistant saw: ACCOUNTING_ESTIMATE, EXPENSE_DEFERRAL)
- `ex_case_khc_aaer4248_t3`: is the dominant mechanism in the description best labelled **EXPENSE_DEFERRAL**? (alternatives the assistant saw: NARRATIVE_DISTORTION)
- `ex_case_hcsg_aaer4244_t3`: is the dominant mechanism in the description best labelled **EXPENSE_DEFERRAL**? (alternatives the assistant saw: ACCOUNTING_ESTIMATE, EARNINGS_SMOOTHING)

## C. Four rule decisions that unlock the rest (one decision each, not one per example)

1. **Task 1 reading and driver-vs-amount rule.** Compare the narrative with the original change (R1) or with the true driver of the restated performance (R2)? If the driver is right and the amount is wrong, is it `true`? Unlocks: `sncr_aaer4302_t1`, `mat_aaer4355_t1`, `bbsi_aaer3977_t1`.
2. **Task 2 scope.** Are passage-only items acceptable when the decisive evidence is outside the passage, and are numeric-only errors in scope? Unlocks: `sncr_aaer4302_t2`, `mat_aaer4355_t2`, `rol_aaer4294_t2`.
3. **Task 3 overlap policy.** When two definitions both fit (e.g. impairment, reserve releases, channel stuffing vs nondisclosure) is the item out of scope, double-labelled, or decided by the dominant mechanism? Unlocks: `mat_aaer4355_t3`, `rol_aaer4294_t3`, `ups_aaer4542_t3`, `elan_aaer4537_t3`, `bbsi_aaer3977_t3`.
4. **Reviewer standard.** Who may approve an example, and how many independent reviewers? (No agreement has been measured; a single LLM-drafted label with a single reviewer is the current ceiling.)

## D. How to record answers
Fill `review_sheet_adjudication.csv` (reviewer name + date required), then `afb review-import <copy of dataset> review/v3/review_sheet_adjudication.csv`. Blind sheets are never imported as approvals. Until an import happens every example stays `unreviewed` and formal runs reject it.
