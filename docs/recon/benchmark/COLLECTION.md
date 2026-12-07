# Pilot v0 collection (3 real cases): how it was done and how to reproduce

Status: **real public SEC documents downloaded and quotations verified; all labels/explanations are UNREVIEWED LLM-drafted proposals.**
No OpenRouter or other LLM/API call was made; the "drafting agent" is the coding assistant that read the documents, and its drafts carry
`annotation_origin = llm_proposed`. A successful download or quote match is not a verified label.

## What is where
| Deliverable | Path |
|---|---|
| Real source files (original bytes, content-addressed) | `data/research/raw/<sha[:2]>/<sha256>` (manifest: `data/research/sources.jsonl`) |
| Extracted-text versions (offsets index these) | `data/research/text/<text_sha256>.txt` |
| Source / evidence manifests | `data/research/sources.jsonl`, `data/research/evidence.jsonl` (31+ quotations with offsets, status, page/section) |
| Cases (AAER metadata, CIK verification, unsupported-task reasons, XBRL checks) | `data/research/cases.jsonl` |
| Draft task examples (UNREVIEWED) | `data/research/task_examples.jsonl` |
| Case-by-task availability, downloads, quote verification, candidate/rejection log, HTTP notes | `docs/recon/reports/archive/v0_reports/collection_report.md` (+ `data/research/collection_report.json`) |
| Readiness / exclusion report | `docs/recon/reports/archive/v0_reports/readiness.md` |
| Review packet | `data/recon/review/archive/v0_original_packet/review_packet.csv` (+ readable `review_packet.md`) |
| Curation spec (cases, quotes, drafts, candidate log) and its generator | `data/recon/curation/archive/pilot_v0.json`, `data/recon/curation/archive/make_pilot_spec.py` |
| New code | `src/finaudit/recon/collection/{aaer_index,build}.py`; tests `tests/recon/test_collection.py` |

## Reproduce (needs `SEC_USER_AGENT` in `.env`; live SEC access at <= 1 request/second; everything is cached in `.cache/sec`)
```bash
uv sync
scripts/recon/afb collect aaer-index --year 2022 --entities-only          # discovery from the official AAER index
PYTHONPATH=src uv run --no-sync python data/recon/curation/archive/make_pilot_spec.py   # cut quotes from the downloaded documents -> data/recon/curation/archive/pilot_v0.json
scripts/recon/afb collect build data/recon/curation/archive/pilot_v0.json --out data/research --report-dir docs/recon/reports/archive/v0_reports --force
scripts/recon/afb validate data/research                                   # SHA-256, text versions, fresh quote verification, leakage, splits
scripts/recon/afb readiness data/research --out docs/recon/reports/archive/v0_reports
scripts/recon/afb review-export data/research --out data/recon/review/archive/v0_original_packet
uv run pytest                                                        # offline tests (mock HTTP; no SEC access)
```
After human review: `scripts/recon/afb review-import data/research data/recon/review/archive/v0_original_packet/review_packet.csv`.

## Rules the collector follows
* Task inputs are assembled **only** from verbatim evidence quotes (excerpts joined with ` [...] `); no summaries were needed. Task 1 numbers must
  appear in the cited table-row quotations or the build fails.
* Evidence that establishes a proposed gold answer (AAER, restatement) has role `label_support`/`explanation_support` and is never part of a model input
  (leakage checks run in `afb validate`).
* Tasks without supported inputs are recorded in `cases.extra.unsupported_tasks` with reasons rather than invented.
* An amendment is never assumed to be a restatement; XBRL pairs are only `comparable_candidate` and always need a human check.
