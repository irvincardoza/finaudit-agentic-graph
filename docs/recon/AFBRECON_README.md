> This was the README of the afbrecon repository, which now lives in this repository (`docs/recon.md`). Paths are
> updated; `afb ...` runs as `afb ...` or `finaudit recon ...` after `pip install -e ".[recon]"`.

# afbrecon: auditing AuditFraudBench, and AuditGraph for verifiable fraud judgment on SEC filings

Research code and data for an ACL 2027 submission. The project has three parts:
1. **A measurement audit** of AuditFraudBench (AFB; Liu et al., arXiv:2606.08345). Its Tasks 1-2 are single-class, so a constant answer scores 1.000.
2. **A human-verified, control-matched SEC benchmark** for the same three tasks.
3. **AuditGraph**, a method that turns a filing into an account-hub evidence graph before an LLM judges it.

All four tasks are about **accounts**: T1 attribution under restatement, T2-X cross-section narrative detection, T3 mechanism classification, and the new T4 misstatement localization. See [docs/recon/paper/ABSTRACT.md](paper/ABSTRACT.md).

This is an *independent reconstruction*: it contains none of the AFB authors' data or code and does not reproduce their scores.

## Status (2026-11-28)

| Item | State |
|---|---|
| Human-reviewed data | `irvin_t1_v2`: 32 Task 1 cases (15 doesn't-hold-up / 17 holds-up). `irvin_t2`: 30 Task 2 passages (15 / 15 matched peers). `dev50`: 51 items adjudicated by the BA (46 accepted, 3 rejected, 2 escalated), imported 2026-11-28 |
| In BA review | 68-case issuer-disjoint Task 3 test pool (`batch_02`), plus an 18-item blind subset |
| Inter-annotator kappa | Not yet. One annotator per item so far; a second blind pass is planned |
| AuditGraph v2 | Implemented and offline-tested (`src/finaudit/recon/graph2/`). Spines built for all 62 doc-track cases. Smoke test done (format only, $0.10). **Full matrix not run yet** |
| Task 4 (new) | Misstatement localization: gold candidates from issuers' restatement tables (`src/finaudit/recon/task4/`, `scripts/recon/data/build_task4.py`), **awaiting human pruning** before formal use |
| Tests | `PYTHONPATH=src .venv/Scripts/python -m pytest -o addopts="" -q` gives 240 passed (run 2026-11-28) |

**What holds up so far, and what was withdrawn.** Full detail with the statistics used is in [docs/recon/paper/RESULTS_SUMMARY.md](paper/RESULTS_SUMMARY.md).

Holds up:
- The AFB measurement audit.
- The paper prompt is miscalibrated in opposite directions on Task 1 and Task 2.
- A one-sided multi-step prompt only shifts the threshold.
- Strict JSON parsing rewrites model rankings.

Withdrawn:
- The earlier "TNS-AuditGraph significantly beats baseline" claim. It used pooled McNemar tests; under example-clustered tests, v1 ties a 1-call `rules` prompt.
- Most of the Task 1 gain. It equals the shortcut "numbers unchanged → holds up".

## Repository map

```text
src/finaudit/recon/        package (CLI: python -m afbrecon / uv run afb)
  graph2/            AuditGraph v2: vocab, spine (routing), facts, extract (ID-anchored index), render, verify, pipeline
  graph/             TNS-AuditGraph v1 and doc_context (frozen: already-reported runs depend on it)
  method/            baseline, rules, procedure, concepts, and the method registry/dispatcher
  datasets/ sec/ extraction/ ingestion/ collection/ audit/ models/ evaluation/ experiments/
configs/recon/experiments/ ag2/ (final AG2 matrix), doc_track/, irvin_t1/, dev50/, tns_dev50/, synthetic/, archive/
data/recon/       datasets with registry: data/recon/README.md
docs/recon/                start at docs/recon/README.md
docs/recon/reports/             results/ (generated results), collection/ (build reports), archive/ (pilot era)
data/recon/review/              ba_handoff/ (sent to the BA), ba_returns/ (returned sheets, provenance, audit), archive/
scripts/recon/             data/, experiments/ (matrix generators, run_budget.py), analysis/, data/recon/review/, archive/
tests/recon/               offline tests (no network, no cost)
```

## Quickstart (offline)

```powershell
uv sync
$env:PYTHONPATH = "src"
.venv\Scripts\python -m pytest -o addopts="" -q
.venv\Scripts\python scripts\data\build_ag2_spine.py data\versions\irvin_t2 data\versions\irvin_t1_v2   # AG2 spines (offline)
.venv\Scripts\python scripts\experiments\make_ag2_matrix.py                                           # AG2 configs + cost plan
.venv\Scripts\python -m afbrecon run configs\experiments\synthetic\synthetic_dryrun.toml --dry-run --allow-unreviewed-dev
```

Paid runs always go plan → human approval of the estimate → `--live --confirm-plan <PLAN_ID>` (AGENTS.md rule 4).
Human labels enter only through `afb review-import` of a sheet a human filled in (AGENTS.md rule 1).

## Documentation

- [docs/recon/README.md](README.md): index (must-read, reference, archive).
- [docs/recon/method/AUDITGRAPH_V2.md](method/AUDITGRAPH_V2.md): the method spec.
- [docs/recon/benchmark/PROTOCOL.md](benchmark/PROTOCOL.md): task definitions, dated task changes, metric conventions.
- [docs/recon/annotation/GUIDELINE.md](annotation/GUIDELINE.md): annotation decision rules.
- [docs/recon/paper/PAPER_PLAN.md](paper/PAPER_PLAN.md): ACL constraints, outline, drafting plan.
- [AGENTS.md](AGENTS.md): hard rules for coding agents.

## Additions from the `feature/t2-completeness-and-review` line (merged 2026-11-30)
- `afb eval-report`: one binary evaluation table (constant baselines, balanced accuracy, MCC, AUC, Wilson intervals, issuer-clustered bootstrap, strict and fence-tolerant, optional strata).
- `afb threshold-eval`: leave-one-issuer-out decision threshold for runs that output a probability.
- Task 2 conditions `completeness_t2`, `completeness_control_t2`, `probability_t2` (instruction-only, passage-only, 1 call) and their dev results: `docs/recon/reports/T2_COMPLETENESS_RESULTS.md`, `docs/recon/reports/T2_PROBABILITY_RESULTS.md` (negative development results on 12 UNREVIEWED items).
- Matched-control collection: `docs/recon/CONTROL_COLLECTION_PLAN.md`, `scripts/recon/fetch_control_filings.py`, `scripts/recon/make_control_candidates.py`, blind review sheet `data/recon/review/controls/`.
- Reviews and briefs: `docs/recon/CODE_REVIEW_2026-11-23.md`, `docs/recon/METHODOLOGY_AND_METRICS_REVIEW.md`, `docs/recon/PROFESSOR_BRIEF.pdf`.
