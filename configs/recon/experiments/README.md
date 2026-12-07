# Experiment configs

| Directory | Status | What it is |
|---|---|---|
| `ag2/` | **active (final)** | The AuditGraph v2 ladder (6 models), built by `scripts/recon/experiments/make_ag2_matrix.py`. It has `PLAN.json` (plan ids and cost) and `run_all.sh`. 0 runs so far |
| `doc_track/` | superseded by `ag2/` | v1 doc-track matrix (96 configs); never run |
| `irvin_t1/` | reported | v1 runs on irvin_t1 (32 runs) |
| `dev50/`, `tns_dev50/` | reported (dev) | 12-model and 11-model dev50 matrices. They are also the pinned per-model templates that the generators copy |
| `synthetic/` | offline demo | Dry-run configs on `data/recon/fixtures/synthetic` |
| `archive/` | pilot | v2_draft matrix, bench_v2, single-model TNS prototypes, never-run batch02/pilot configs |

A paid run always goes `afb plan <cfg>` (read the estimate), then explicit approval, then `afb run <cfg> --live --confirm-plan <id>`.
