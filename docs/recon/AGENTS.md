# AGENTS.md: rules for coding agents working in this repository

Project: `afbrecon`, an **independent reconstruction inspired by AuditFraudBench** (arXiv:2606.08345v1).
It does **not** contain the authors' dataset or code and does not claim to reproduce their scores.
The paper is the source of truth for the three tasks; `docs/recon/benchmark/PROTOCOL.md` records every decision.

## Hard rules
1. **Never fabricate** data, labels, citations, quotes, review decisions or results. Review decisions come only from
   `afb review-import` of a file a human filled in (`reviewer` + `reviewed_at` required).
2. **Synthetic fixtures stay separate**: `data/recon/fixtures/synthetic/` only, `data_origin = synthetic_fixture`, bannered in every
   output, never formal-eligible. Research datasets live in `data/recon/<name>/` (see `data/recon/README.md`). Its examples are LLM-drafted and UNREVIEWED until `afb review-import` records human decisions.
3. **Do not change the task definitions**: Task 1 (profit source attribution, bool), Task 2 (misleading narrative, bool),
   Task 3 (exactly FIVE categories). No sixth/"unknown"/"insufficient evidence" label. No retrieval, graph or debate in the baseline.
   Task 2 input is the passage only (no hidden enforcement/restatement evidence).
   On 2026-11-28 the supervising professor allowed *slight* task changes. Any change must first be recorded under the
   dated "Task changes" heading in `docs/recon/benchmark/PROTOCOL.md`, before code changes. Evidence-augmented conditions
   (`rules_doc*`, `ag2*` on Tasks 1-2) are a separate, bannered track and are never pooled with the passage-only track.
4. **No paid or live network calls** in tests or by default. Live calls need `--live` and, for OpenRouter, `--confirm-plan <id>`
   from `afb plan`, plus explicit user approval of the estimate. Never print, log, commit or prompt-embed credentials.
5. **SEC etiquette**: declared `SEC_USER_AGENT`, <=1 req/s default (SEC maximum is 10), cache, bounded retries, stop on repeated
   403s. No bypassing. Read current SEC guidance before live downloads.
6. Do not report a test as passing unless you ran it. Do not interpret a missing cost as zero cost.
7. Never silently drop invalid model outputs; never silently pick the metric convention that gives the highest score.
8. Preserve user files; inspect before modifying. No dashboards, cloud resources, graph DBs or agent frameworks yet.

## Commands
```bash
uv sync                                   # install pinned deps (uv.lock)
PYTHONPATH=src uv run --no-sync pytest    # unit tests, offline
uv run afb --help
```
macOS note: if `import afbrecon` fails inside the venv, the editable `.pth` got the `hidden` flag
(`ls -lO .venv/lib/python*/site-packages/*.pth`); run `chflags nohidden` on it or use `PYTHONPATH=src`.

## Layout
- `src/finaudit/recon/`: `cli.py`, `schemas.py`, `util.py`.
  - `sec/`, `extraction/`, `ingestion/`, `collection/`: SEC access and source building.
  - `datasets/`: store, validate, leakage, splits, review import/export.
  - `audit/`: review-aid checks, Task 1 arithmetic.
  - `models/`: prompts, parse, openrouter, estimate.
  - `method/`: baseline/rules/procedure/concepts and the method registry.
  - `graph/`: TNS-AuditGraph v1 and doc_context. Frozen: reported runs depend on it.
  - `graph2/`: AuditGraph v2.
  - `evaluation/`, `experiments/`: metrics and runners.
- `scripts/recon/{data,experiments,analysis,review,archive}`: builders, matrix generators and `run_budget.py`, summarizers, BA export, legacy.
- `configs/recon/experiments/{dev50,tns_dev50,irvin_t1,doc_track,ag2,synthetic,archive}`.
- `data/recon/`: datasets (see its README; never move, tests pin paths).
- `docs/recon/{benchmark,method,annotation,running,paper,archive}`: start at `docs/recon/README.md`.
- `docs/recon/reports/{results,collection,archive}`: generated.
- `data/recon/review/{ba_handoff,ba_returns,archive}`.
  - `methods/`: evidence-presentation and instruction conditions (structured_facts, completeness_t2, probability_t2); `datasets/visibility.py`: per-example evidence links and the guarded prompt renderer.
