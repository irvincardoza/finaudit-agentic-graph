# Code and data review of the merged collaborator work (2026-11-23)

Scope: merged `origin/irvin-data` (includes Daksh's `tns-audit-graph` and the main cleanup). Offline checks only; no model calls. 288 tests collected, all pass.
Method: read the code paths that matter for the three tasks, re-derived metrics independently, inspected the data files. Findings are ordered by importance.

## Findings that change how results may be used
1. **Irvin's "reviewed" labels are not evidence of independent human review.**
   - `reviewed_at` gaps: Task 1 batch 2 (10 cases) spans 105 s (median 2 s between cases); Task 2 batch 2 (10 cases) spans 51 s; Task 2 batch 1 (20) spans 21 min.
     Reading an SEC order for each case takes far longer, so these timestamps look stamped at import, not at review time. Commits are authored "Claude".
   - The reviewer agreed with the drafted label in 60 of 62 cases.
   - `scripts/recon/make_irvin_t1_dataset.py` writes `review_import.csv` itself from those JSON fields and imports it via `afb review-import`. That bypasses
     AGENTS.md rule 1 (decisions only from a file a human filled in). Result: the built dataset would be marked reviewed. Treat as UNREVIEWED until a blind
     second annotator labels the same items.
   - Source confound: Task 2 positives are all enforcement-case passages and all negatives come from other companies; Task 1 negatives are mostly honest restatements.
2. **Daksh's stored runs can no longer be provenance-audited.** The main cleanup removed `raw_responses.jsonl`, `prompts.jsonl` and the cache from tracked runs
   (only `manifest`, `metrics`, `predictions`, `report` remain). The `tns_dev50` and `dev50` numbers are reproducible only from the summaries, not re-checkable from the repo.
3. **Plan IDs of the `dev50` configs drifted.** Recorded `7e1151e6309dd3ef` for `deepseek-v4-flash__baseline`; the merged code computes `4cfa2a8d48f761a2` (39 of 54 differ).
   Cause: `omit_temperature` was hashed unconditionally on his branch and conditionally on mine, which was needed to keep the already-approved `dev_cmp_v3` IDs.
   Effect fails closed (an old ID is refused), so no run can happen on a stale approval; new runs need new `afb plan` IDs and approval.
4. **Evidence-leak guard (E-C3) read in full:** it excludes label-only sources, filings dated after the input, hindsight text and the gold explanation. No defect found,
   but it is lexical (regex), so a paraphrased hindsight sentence would pass; E results stay unpooled.

## Verified correct
- `roc_auc` (Mann-Whitney with midranks) agrees with a brute-force pair count on 200 random tie-heavy cases.
- `pr_auc` uses tie-grouped average precision; AUC and PR-AUC are computed only over rows that carry a score and report `n_scored` / `n_total` (unscored rows are dropped from AUC, not counted as wrong; read `n_scored`).
- The anti-laundering verifier: hypothesis IDs, unknown IDs, tier mismatches and the all-zero-adjustment check behave as documented. `confidence_positive` had a redundant branch (identity for every task); simplified, no behaviour change.

## Fixed in this branch
- `afb audit-runs` overwrote `docs/recon/reports/PROVENANCE_AUDIT_dev_real_v1.md` by default (restored from git); it now writes a per-run file and needs `--force` to overwrite.
- `afb compare-runs` and `afb claim-audit` defaulted to `v3_draft` and crashed on other datasets; they now read the dataset from the run manifest.
- README: install section merged, stale status rows updated, test count corrected (288), graph row corrected.

## Still open
- Decide whether to keep Irvin's data as development material only (recommended) and send the same items through the blind second-annotator process.
- Daksh to restore raw responses for the runs behind any number cited in a paper (a separate archive, not the git tree).
- `afb compare-runs` still writes `docs/recon/reports/DEV_COMPARISON.md` by default; pass `--out`.
