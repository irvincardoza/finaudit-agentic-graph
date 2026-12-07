# Progress Checklist

Legend: **I** implemented · **T** offline-tested (executed) · **L** live-source-verified · **M** model-executed · **H** human-reviewed · **P** proposed

| Phase | Item | I | T | L | M | H | P |
|---|---|---|---|---|---|---|---|
| 1 | Paper protocol, Appendix D prompt fixes, ambiguities (`docs/recon/benchmark/PROTOCOL.md`) | x | n/a | | | | |
| 1 | Table 1–2 measurement audit: single-class constant baselines, F1-convention split, Figure 2 check (`docs/recon/benchmark/measurement_audit/AFB_MEASUREMENT_AUDIT.md`, `docs/recon/benchmark/measurement_audit/TABLE2_CONSISTENCY.md`) | x | x | | | | |
| 2 | Package, CLI, typed schemas, TOML configs, `uv.lock`, `.env.example`, `.gitignore` | x | x | | | | |
| 3 | Source packet importer, SEC client (declared UA, ≤1 req/s, cache, retries, denial stop), XBRL comparability checks | x | x | x | | | |
| 4 | HTML/PDF extraction, offsets, quote verification, leakage checks, group-aware splits, review export/import + formal gating | x | x | x | | **no** | |
| 5 | OpenRouter adapter, strict model matching, cost/request plan gates, resumable budget runner (`scripts/recon/experiments/run_budget.py`) | x | x | | x | | |
| 6 | Metrics: strict/lenient parse, 3-universe macro-F1, balanced accuracy + bootstrap CI, Gorodkin MCC, TPR/TNR, **ROC-AUC & PR-AUC**, ROUGE cond/gated, unsupported-claim rate | x | x | | x | | |
| 7 | Data collection: `v0` (3 cases) → `v2_draft` (14 drafts) → `batch_02` (98 Task 3 SEC orders, 126/126 quotes verified) → `dev50` (51 drafts: T1=4 [2/2], T2=12 [7 pos / 5 matched controls], T3=35 [7/class]); `afb audit` + [docs/recon/annotation/GUIDELINE.md](../annotation/GUIDELINE.md) | x | x | x | | **no (0 human-reviewed)** | x (guideline) |
| 8 | Baseline & AuditProc conditions (`baseline`, `facts`, `rules`, `concepts`, `procedure`, `procedure_vote5`), `afb compare`, `afb ensemble` | x | x | | x (`v2_draft` 32/32 + `dev50` 53/54) | no | |
| 9 | **Tiered Neuro-Symbolic Audit Graph (`TNS-AuditGraph`, `src/finaudit/recon/graph/`)**: 3-tier provenance (`stated` / `normalized` / `hypothesis`), quote-grounding filter, two-sided hypotheses, mechanical anti-laundering verifier, bounded revision, leakage-guarded `E-C3`, `afb graph-inspect` (`docs/recon/method/TNS_AUDIT_GRAPH.md`) | x | x (216/216 pytest) | x (E-mode SEC excerpts) | x (`tns_dev50` 11 models, 52/54 runs) | no | |
| 10 | **PENDING — Formal Gold Set (~250–300 items):** human review via `afb review-import`, 25% double-annotation (Cohen's κ), `input_evidence_sufficient` tags, temporal/contamination probe, frozen test split | | | | | **no (BLOCKER)** | x |
| 11 | **PENDING — Pre-test calibration:** tune T1/T2 `audit_graph` decision threshold & prevent markdown-fence verifier bypass on Gemma/Mistral/Llama/Qwen3-32B, then run final frozen test matrix | | | | | | x |
