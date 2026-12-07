# Integration notes: sprint-2 line (local `main`) + collaborator branches (`daksh/audit-and-method`, which contains `irvin/*`)

Local integration branch `integration/collab-merge`; nothing pushed. The three upstream branches are stacked (`irvin/batch-review-sheets` < `irvin/task3-concept-graph` < `daksh/audit-and-method`) and all forked from the first commit, so one merge of the top branch brings everything.

## What was reconciled
| collision | decision |
|---|---|
| `data/recon/v2_draft` (mine: v1_draft + evidence links; theirs: 14 drafts incl. matched controls and Kraft Heinz Task 1/2) | **theirs keeps the name**; mine moved to `data/recon/v1_draft_with_links` (not used by any frozen run; `v3_draft` is self-contained) |
| `src/finaudit/recon/evaluation/compare.py` (theirs: McNemar/bootstrap `afb compare`, `afb ensemble`; mine: paired dev comparison) | theirs keeps the name; mine is `evaluation/dev_compare.py` (`afb compare-runs`) |
| `cfg.method` (theirs: AuditProc `MethodConfig`; mine: evidence presentation string) | theirs keeps `cfg.method`; mine is `cfg.evidence_method`. The TOML key `[experiment] method = ...` is **unchanged** so my frozen configs and config hashes are unchanged |
| `ModelConfig.public_dict()` added `omit_temperature` unconditionally | now included only when true (like `omit_seed`). This keeps the user-approved dev_cmp_v3 plan IDs (A `b25f2298fb789e74`, B `f945c444d9342ca1`, C `fff0a9775bea0fc1`, D `3576a4037bfcf434`) valid. **Side effect:** 39 of the 54 collaborator `dev50` plan IDs recorded in `configs/recon/experiments/dev50/PLAN.json` are recomputed to different values for the same payloads (with their key layout all 54 reproduce). Re-issue them with `afb plan` before any live run; run directories/caches from their earlier runs keep their old names and remain valid (cache keys are payload hashes) |
| `data/recon/review/v3/` used by both (mine = tiers/queue for `v3_draft`; theirs = audit of their `v2_draft`) | different filenames, kept side by side; they describe different datasets |
| `preflight.py`, `build.py`, `cli.py`, `docs/recon/PROTOCOL.md` | union of both changes |

## Fail-closed visibility now applies to their datasets
Their datasets were built without per-example evidence links, so the guard would have excluded every example. `afb links-derive <dir> --in-place` wrote ONLY `evidence_links.jsonl` into `v2_draft`, `batch_02`, `dev50`, `dev50_t2` (other tables untouched). All four validate with 0 visibility problems: no label, explanation, review note or hidden-evidence text appears in any model-visible input.

## Verified after the merge (offline)
275 tests pass; frozen plan IDs and `audit-runs` on the three dev_cmp_v3 runs unchanged; collaborator baseline and `procedure` configs dry-run (stub backend) through the merged code.

## Open items (need a decision, not made here)
1. **Spend and approval.** Committed collaborator runs record about $3.51 of live spend (1,402 non-cached calls, 31 unknown-cost); their `dev50` plan is $9.46 expected and $49.48 in caps against the $5 project budget. Whose key and who approved is not recorded.
2. **`runs/` is tracked** on their branch although `.gitignore` excludes it (1,705 files). Kept as is; consider un-tracking.
3. **AuditProc / `procedure` and `rules` conditions** were tuned on the same 14 examples they are scored on (the tie-break rules target overlaps those examples show); their 1.00 Task 3 scores are development numbers, not evidence. The 2-3 call pipeline also needs a ruling under AGENTS.md rule 8.
4. **Model IDs** (`gpt-6-luna`, `gpt-6.2-sol`, `claude-haiku-5.5`, ...) were not verified against the catalog here.
5. **Datasets are still separate**: `v3_draft` (mine, 15 examples) and `v2_draft`/`dev50`/`batch_02` (theirs). Examples overlap (Synchronoss, Mattel, Rollins, Compass, Kraft Heinz) but are not deduplicated; HCSG, UPS, Elanco, BBSI exist only in mine.
