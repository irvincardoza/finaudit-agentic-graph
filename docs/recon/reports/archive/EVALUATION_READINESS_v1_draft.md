# Evaluation readiness and task-fit (dataset v1_draft = frozen v0 + 2 added cases)

## Stage A: real review state (inspected files, not assumed)
* Human approval records: **none.** `reviews.jsonl` is absent/empty in v0, additions and v1_draft; `review/v1` and `review/v2` sheets have no reviewer, date, or decision filled in. The prompt's hypothetical "labels are approved" was NOT treated as approval.
* Review statuses: all 10 examples `unreviewed`; no gold labels set. Mattel Task 1 is flagged **DISPUTED** (rule-dependent label).
* Core / boundary / out-of-scope: these are the assistant's PRELIMINARY classifications in the audit notes, not reviewer decisions. None was judged out_of_scope by the assistant; reviewers may.
* Evidence visibility: defined **per example** in the packets (`visibility()` from the actual input text). The stored evidence `role` is per evidence record (an AAER excerpt that is Task 3 input is `input_source` but hidden for Task 2 of the same case); the runner's leakage check does not cover that case. No leak exists in v0/v1_draft (verified by tests for v0); schema fix recommended later.
* Formal gate: no example is formal-eligible, so `mode = formal` selects nothing. A real-model **development** run on unreviewed drafts is the only possible kind, and it needs `--allow-unreviewed-dev`.

## Stage B: task-fit audit (preliminary; sources verified against SEC originals; no evidence rewritten)
| # | Example | Task | Verified inputs/evidence (SEC originals) | Decisive evidence in model input? | Dominant mechanism / true driver supported? | Depends on unresolved reading? | Preliminary fit | In dev run? |
|---|---|---|---|---|---|---|---|---|
| 1 | Synchronoss T1 | 1 | mgmt MD&A explanation ✓; same issuer/periods FY2016/15 ✓; original vs restated revenue ✓ comparable | partly (totals only) | **weak**: restated growth still positive; later restated MD&A (Openwave acquisition) not in v0 evidence | **yes** (R1 vs R2) | boundary | no |
| 2 | Synchronoss T2 | 2 | exact MD&A paragraph ✓; separate evidence (AAER, restatement) ✓ | **no** | misleading impression partly inferential | no | core (paper design) with evidence limit | **yes** |
| 3 | Synchronoss T3 | 3 | AAER excerpts ✓ | yes | revenue recognition limbs coherent; REVENUE_TIMING; alt NARRATIVE_DISTORTION | no | core | **yes** |
| 4 | Compass T3 | 3 | AAER excerpts ✓ (single mechanism F1) | yes | NARRATIVE_DISTORTION; other findings recorded | no | core | **yes** |
| 5 | Mattel T1 | 1 | mgmt explanation ✓; Q3 2017 orig vs restated ✓ (+unrelated immaterial corrections) | yes | driver (allowance) supported; amount wrong | **yes** + proposed rule unapproved | boundary, DISPUTED | no |
| 6 | Mattel T2 | 2 | exact passage ✓ | no | numeric misstatement only; no fraud found by audit committee | no | boundary | no |
| 7 | Mattel T3 | 3 | AAER excerpt ✓ | yes | ACCOUNTING_ESTIMATE not clean (calculation error, no manipulation) | no | boundary | no |
| 8 | Kraft Heinz T3 | 3 | AAER excerpts ✓ (new) | yes | premature recognition of cost savings → EXPENSE_DEFERRAL (closest); alt NARRATIVE_DISTORTION | no | core (preliminary) | **yes** |
| 9 | Rollins T2 | 2 | exact 10-Q paragraph ✓ (new); order ¶2/¶18 | **no** | misstated EPS/improvement impression; net-income streak not shown false | no | boundary | no |
| 10 | Rollins T3 | 3 | AAER ¶1 ✓ (new) | yes | cookie-jar reserve reductions; EARNINGS_SMOOTHING vs ACCOUNTING_ESTIMATE genuine overlap | no | boundary | no |

**Task 1: PENDING.** No example is suitable: Synchronoss and Mattel depend on the unresolved Task 1 reading (and on an unapproved rule / missing evidence); Kraft Heinz's comparison is confounded. No suitable Task 1 example was manufactured. This does not delay the Task 2/3 development run.

## Development-run subset (clearly identified)
`ex_case_sncr_aaer4302_t2` (Task 2), `ex_case_sncr_aaer4302_t3`, `ex_case_cmp_aaer4340_t3`, `ex_case_khc_aaer4248_t3` (Task 3). Review status of all four: **unreviewed**. Outputs will be labelled **REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES**. Class balance is degenerate (one Task 2 item, `true`; three different Task 3 labels), so accuracy/F1 on this subset describe four provisional items only.
