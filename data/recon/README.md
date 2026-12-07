# Dataset registry (`data/recon/`)

> Moved from the afbrecon repository's `data/versions/` (see `docs/recon.md`). Not copied: the raw SEC downloads
> (`<version>/raw/`; restore them with `scripts/recon/data/restore_raw_from_sec.py <version folder>`) and Irvin's own sets
> (`irvin_t1`, `irvin_t1_v2`, `irvin_t1_v2_refetch`, `irvin_t2`), which the table below still lists as they were.

Never move these directories: tests, configs and run manifests pin their paths. Review status comes only from
`afb review-import` (AGENTS.md rule 1). Counts were read from `task_examples.jsonl` on 2026-11-28.

| Dataset | Tasks (n) | Labels | Review status | Extra artifacts | Status / used by |
|---|---|---|---|---|---|
| `reviewed_v2` | T1 20, T2 70, T3 133 (223) | reviewed_v1 + batch_03 | 113 accepted, 3 rejected, 3 escalated; batch 3 (104) carries BA-1's own sourcing labels, not passage-checked by him | `SPLIT.json`, `doc_context.jsonl`, `ag2_spine.jsonl` | **active**: the all223 results (`configs/recon/experiments/all223`, `docs/results_all223/`) |
| `batch_03` | T1 16, T2 58, T3 30 | BA-1 (human), from his batch 3 sourcing sheet | unreviewed in afbrecon terms (passages cut by code, verified verbatim; PROTOCOL 2026-12-06) | `collection_report.json`, `evidence_links.jsonl` | built by `scripts/recon/data/make_batch3_spec.py`; merged into reviewed_v2 |
| `reviewed_v1` | T1 4, T2 12, T3 103 | LLM drafts, adjudicated by BA-1 | 113 accepted, 3 rejected, 3 escalated | `reviews.jsonl`, `SPLIT.json` | dev set + frozen Task 3 test; the same examples as `data/auditor_reviewed_v1/` |
| `irvin_t1_v2` | T1 32 (15 doesn't-hold-up / 17 holds-up) | Irvin (human) | 32 accepted | `doc_context.jsonl`, `ag2_spine.jsonl` | **active**: doc track, configs/recon/experiments/ag2 (t1) |
| `irvin_t2` | T2 30 (15 misleading / 15 matched-peer controls) | Irvin (human) | 30 accepted | `doc_context.jsonl`, `ag2_spine.jsonl` | **active**: doc track, configs/recon/experiments/ag2 (t2) |
| `dev50` | T1 4, T2 12, T3 35 | LLM drafts, adjudicated by the BA (BA-1) | 46 accepted, 3 rejected, 2 escalated (imported 2026-11-28) | `reviews.jsonl` | **active**: DEV set; configs/recon/experiments/ag2 (t3), dev50, tns_dev50 |
| `task4_v1` | T4 50 (10 empty sets) | deterministic candidates from restatement tables | **unreviewed** (human pruning pending; docs/recon/annotation/TASK4_REVIEW.md) | raw/text of the 40 corrective filings | **active**: configs/recon/experiments/ag2 (t4, development mode until reviewed); [data card](../../docs/recon/benchmark/datacards/task4_v1.md) |
| `irvin_t1` | T1 22 | Irvin (human) | 22 accepted | — | **frozen**: subset of irvin_t1_v2 behind the reported irvin_t1 runs |
| `batch_02` | T3 98 | LLM drafts | unreviewed (68 issuer-disjoint cases in BA review) | — | **active**: source of the Task 3 test pool |
| `v0`, `v1_draft`, `v2_draft`, `additions_v1`, `dev50_t2` | small | LLM drafts | unreviewed | — | **pilot lineage**: needed to rebuild dev50 (`data/recon/curation/make_dev50.py`) and by tests |

Rebuild: `scripts/recon/data/make_irvin_t1_dataset.py` and `make_irvin_t2_dataset.py` (raw/ is git-ignored; text/ is tracked);
`scripts/recon/data/build_doc_context.py` (SEC cache); `scripts/recon/data/build_ag2_spine.py` (offline).
