# The afbrecon reconstruction (`finaudit recon`)

afbrecon is the team's independent reconstruction of AuditFraudBench (arXiv:2606.08345): its own data collection from SEC
records, the auditor's review workflow, the five prompting conditions and the AG2 filing graph that produced
`docs/results_all223/`. It was built in a separate repository and now lives here in full, so the numbers in the results
can be checked and re-run from this repository alone. It does not contain the paper authors' dataset or code.

The code was moved without changing what it does: only its import paths and the file paths it reads were updated
(`data/versions/` became `data/recon/`, and so on). `scripts/recon/analysis/replay_all223.py` proves it: it feeds the
recorded model replies of all 75 runs back through this code and checks that every prompt comes out the same. All 6,142
prompts do, byte for byte, including the AG2 index, decision and repair steps.

## Install and run

```bash
pip install -e ".[recon]"         # pydantic, httpx, beautifulsoup4, pypdf, rouge-score; the core finaudit needs none of them
finaudit recon --help             # the afbrecon command; `afb ...` is the same command
pytest tests/recon                # its own tests (skipped automatically when the recon packages are not installed)
```

Everything in `docs/recon/` that says `afb ...` runs as `finaudit recon ...` or `afb ...`. The rules for working on it
(never fabricate review decisions, no paid calls without an approved plan, SEC fair-access limits) are in
`docs/recon/AGENTS.md` and still apply.

## Where everything is

| What | Where | Was (afbrecon) |
|---|---|---|
| Code: data collection, review import, prompts, AG2 graph (`graph2/`), the v1 graph, runners, metrics | `src/finaudit/recon/` | `src/afbrecon/` |
| Datasets: all 223 examples (`reviewed_v2`), batch 3, the reviewed set, Task 4 candidates, the pilot lineage | `data/recon/<version>/` | `data/versions/` |
| The auditor's review sheets, hand-offs and returns; curation specs; synthetic test fixtures | `data/recon/review/`, `data/recon/curation/`, `data/recon/fixtures/` | `review/`, `curation/`, `fixtures/` |
| Experiment configs (the 75 all223 runs: `configs/recon/experiments/all223/` with `PLAN.json`) | `configs/recon/experiments/` | `configs/experiments/` |
| Builders, matrix generators, budgeted runner, summaries, review export | `scripts/recon/{data,experiments,analysis,review,archive}/` | `scripts/` |
| Protocol (every decision, dated), method specs, annotation guideline, paper notes, earlier reports | `docs/recon/` (start at `docs/recon/README.md`; the decisions are in `docs/recon/benchmark/PROTOCOL.md`) | `docs/`, `reports/` |
| The all223 results and the 75 run records (every prompt, reply, prediction, cost) | `docs/results_all223/` | `reports/results/all223/`, `runs/` |
| Tests | `tests/recon/` | `tests/` |

## Re-make the all223 results

| Step | Command | Needs |
|---|---|---|
| Rebuild the tables, LaTeX and confusion matrices from the run records | `python scripts/recon/analysis/summarize_all223.py` | nothing (offline) |
| Check the code against the runs | `python scripts/recon/analysis/replay_all223.py` | nothing (offline) |
| Restore the original SEC files | `python scripts/recon/data/restore_raw_from_sec.py data/recon/reviewed_v2` | `SEC_USER_AGENT` in `.env`; about 545 MB at one request a second |
| Plan a run (free) and run it | `finaudit recon plan CONFIG` then `finaudit recon run CONFIG --live --confirm-plan ID` | the restored files (the dataset check refuses a dataset whose raw files are missing) and `OPENROUTER_API_KEY` |

A new run writes to `runs/` (git-ignored), like every other run in this repository. The configs of the reuse conditions
(`ag2_guided`, `ag2_t3_guided`) point at `runs/<extractor run>`, so run `ag2` / `ag2_t3` first, as the matrix script does
(`scripts/recon/experiments/run_budget.py`). The plan IDs recorded in `PLAN.json` were computed in the afbrecon layout; a
new plan here prints its own.

## The two graphs

`walk` (`src/finaudit/agents/`, the AuditWalk agents) and AG2 (`src/finaudit/recon/graph2/`) are different systems.
AG2 cuts the filing around the input into sentence and table-row units, asks a model once to index them (claims, drivers,
links between them), and gives a second call that index next to the task prompt. The "Graph" rows of the all223 results
are AG2, not `walk`; the method is described in `docs/recon/method/AUDITGRAPH_V2.md`.

## What was left out, and why

| Left out | Why | How to get it |
|---|---|---|
| Raw SEC downloads (`data/recon/*/raw/`, about 545 MB) | size; every one has its SEC URL and SHA-256 in `sources.jsonl` | `scripts/recon/data/restore_raw_from_sec.py` (writes a file only if its SHA-256 matches) |
| Irvin's own Task 1 and Task 2 sets (`irvin_t1*`, `irvin_t2`) and their source sheets | they are his data, kept in his own folders | ask Irvin; 18 tests that need them or the raw files are skipped with that reason |
| Run records of experiments before all223 (dev50, Task 3 test, model matrix) | superseded by all223; their summaries are in `docs/recon/reports/` | not needed for the paper's numbers |
| Response caches of the 75 runs (`cache/`) | duplicates of `raw_responses.jsonl` | none needed |
| Finder copies (`* 2.*`) and private notes | not part of the work | none needed |
