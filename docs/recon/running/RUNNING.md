# Running the benchmark: baseline vs proposed methods (step by step)

> **Note (2026-11-21):** For the newer **Tiered Neuro-Symbolic Audit Graph (`TNS-AuditGraph`)** ablation ladder
> (`graph_facts`, `graph_hierarchy`, `audit_graph`, `audit_graph_ext`), see [`docs/recon/method/TNS_AUDIT_GRAPH.md`](../method/TNS_AUDIT_GRAPH.md),
> `configs/recon/experiments/archive/tns_graph/`, and `scripts/recon/experiments/make_tns_dev50_matrix.py` / `scripts/recon/experiments/run_budget.py` /
> `scripts/recon/analysis/summarize_tns_dev50.py`.

The repository holds four earlier **conditions** that differ ONLY in `[method]`. They all run on the same dataset and the same
model-visible inputs:

| Config | Condition | Calls / example | What changes |
|---|---|---|---|
| `configs/recon/experiments/archive/bench_v2_baseline.toml` | C0 paper baseline | 1 | Appendix D prompts verbatim |
| `configs/recon/experiments/archive/bench_v2_facts.toml` | C1 computed facts | 1 | Task 1 prompt gets a deterministic facts block (deltas, YoY on both bases, growth-survives flag); Tasks 2–3 = C0 |
| `configs/recon/experiments/archive/bench_v2_procedure.toml` | C3 **AuditProc** (proposed) | 2–3 | analysis step → decision in the paper's exact JSON → deterministic verification (amounts, periods, label/explanation consistency) → ≤1 revision only on a concrete defect. Task 3 also gets the guideline's boundary rules and a rule-based suggestion |
| `configs/recon/experiments/archive/bench_v2_procedure_vote5.toml` | C3 + 5-sample voting | up to 7 | self-consistency on the decision step (temperature 0.7, distinct seeds); ties go to the rule suggestion |
| `afb ensemble …` (no config) | multi-model panel | 0 new | majority vote of stored runs, e.g. C3 on three models |

Why these target the paper's failure modes (App. C):
* **Task 1:** arithmetic and period confusion are removed by computed facts. The decision rule fixes the R1/R2 ambiguity (guideline T1-R1).
* **Task 2:** the analysis step forces *completeness*-checking (omissions, framing), the paper's diagnosed "assertion-checking" blind spot.
* **Task 3:** mechanism-first extraction plus explicit rules for the three definition overlaps (Tribune-type, reserves, impairments).
* **Explanations:** unsupported numbers and periods are checked and revised. Every run reports an "unsupported-claim rate".

## 0. One-time setup (Windows PowerShell; on macOS/Linux the same commands work in bash)

```powershell
uv sync
$env:PYTHONPATH = "src"
.venv\Scripts\python -m pytest -q          # expect: all passed (no network)
```
If `pytest.exe` / `afb.exe` are blocked by Windows Application Control (seen on this machine), call them through Python:
`.venv\Scripts\python -m pytest` and `.venv\Scripts\python -m afbrecon <command>` (same as `afb <command>`).

## 1. Offline check of every condition (free, stub outputs, bannered DRY RUN)

```powershell
foreach ($c in "baseline","facts","procedure","procedure_vote5") {
  .venv\Scripts\python -m afbrecon run "configs/recon/experiments/archive/bench_v2_$c.toml" --dry-run --allow-unreviewed-dev
}
```

## 2. Credentials and model choice (you, not the agent)

1. Create a dedicated OpenRouter key with a small **account-side credit limit**. Put it in `.env` as `OPENROUTER_API_KEY=...`. Never paste it in chat.
2. Choose models. The paper used GPT, DeepSeek and Qwen families. List exact ids and prices with
   `.venv\Scripts\python -m afbrecon models-list --live --filter qwen` (free). Use fixed ids, never `openrouter/*` routers.

## 3. Plan, approve, run (PAID; needs `--confirm-plan` from the plan you approved)

```powershell
$m = "openai/gpt-4.1-mini"          # or e.g. a deepseek / qwen id from models-list
foreach ($c in "baseline","facts","procedure") {
  .venv\Scripts\python -m afbrecon plan "configs/recon/experiments/archive/bench_v2_$c.toml" --allow-unreviewed-dev --model $m --live-pricing
}
# read each estimate + PLAN ID, approve the spend, then for each condition:
.venv\Scripts\python -m afbrecon run configs/recon/experiments/archive/bench_v2_baseline.toml --allow-unreviewed-dev --model $m --live-pricing --live --limit 1 --confirm-plan <PLAN_ID>   # smoke test
.venv\Scripts\python -m afbrecon run configs/recon/experiments/archive/bench_v2_baseline.toml --allow-unreviewed-dev --model $m --live-pricing --live --confirm-plan <PLAN_ID>
```
Notes:
* `--live-pricing` reads the model's price from the catalog (free). Without it the price in the config, gpt-4.1-mini's, is used, and the CLI warns when `--model` differs.
* A `--model` override drops the config's `accepted_returned_models`. If OpenRouter answers with a dated snapshot id, the strict
  identity check stops after the first call. Inspect it, then copy the config and add that id.
* For method runs `--limit N` means N examples. Request and cost limits are worst-case estimates. Raise `[limits]` for bigger datasets.
* Runs are cached and resumable: re-running the same command continues where it stopped.

## 4. Compare on identical examples

```powershell
.venv\Scripts\python -m afbrecon compare runs/<baseline run dir> runs/<procedure run dir> --out docs/recon/reports/compare/c0_vs_c3_<model>.md
.venv\Scripts\python -m afbrecon ensemble runs/<procedure model A> runs/<procedure model B> runs/<procedure model C> --out runs/panel_c3
.venv\Scripts\python -m afbrecon compare runs/<baseline model A> runs/panel_c3 --out docs/recon/reports/compare/c0_vs_panel.md
```
The comparison reports, per task:
* accuracy and macro-F1 of both runs, with paired-bootstrap 95% CIs;
* the exact McNemar p-value;
* ROUGE-L gated;
* the unsupported-claim rate;
* cost per example.

It refuses to mix dry runs with live runs, or runs whose gold labels differ.

## 5. What you can and cannot claim

* `v2_draft` has **14 UNREVIEWED** examples. Every score is bannered *PROVISIONAL*. With n ≤ 20 per task the report says "too few
  examples for any significance claim".
* Real results need, in order:
  1. BA review via `afb review-export` / `afb review-import`;
  2. more examples (`data/recon/curation/archive/candidates/CANDIDATES_v3.md`, `afb collect discover`);
  3. a held-out split, `afb splits <data> --fractions dev=0.3,test=0.7` with `[experiment].split`. Tune prompts on dev only, run test once.
* Report Tasks 1–2 with macro-F1 and the constant baselines, not accuracy alone. On the paper's single-class data, "always misleading" scores 100%.
* A higher score on this reconstructed dataset does not show a higher score on the published benchmark. Compare conditions on the same examples.

## AuditGraph v2 matrix (final; `configs/recon/experiments/ag2/`)
1. Build the inputs offline: `scripts/recon/data/build_ag2_spine.py data/recon/irvin_t2 data/recon/irvin_t1_v2`. It refuses to write if the leakage audit fails.
2. Generate the configs and plan: `scripts/recon/experiments/make_ag2_matrix.py`. This writes `PLAN.json`, with a plan id, expected cost and spend cap per config, plus `run_all.sh`.
3. Read the plan and get approval for the total. Each cap is min(worst case, 3 × expected). A run that reaches its cap stops and is reported as incomplete.
4. Smoke test first, then run: `bash configs/recon/experiments/ag2/run_all.sh <profile>`. Run one profile per shell, so models run in parallel.
   - Within a profile the order matters: the `ag2` / `ag2_t3` extractor run must finish before its `*_flat` / `*_shuf` runs, which reuse its frozen index.
5. Summarize: `scripts/recon/analysis/summarize_ag2.py` writes `docs/recon/reports/results/ag2/`. It reports the example-clustered statistics, P1/P2 with Holm correction, the secondary ladder and index quality.
6. Re-score the earlier dev50 runs with the BA labels: `scripts/recon/analysis/rescore_dev50_ba.py` (offline; writes `docs/recon/reports/results/dev50_ba/`).
7. Generate the paper numbers: `scripts/recon/analysis/make_paper_artifacts.py`, which writes `docs/recon/reports/paper/experimental_log.md`, `tables/*.tex` and `figures/*.tex`. This is the only source of numbers for the paper and for PaperOrchestra.
8. After BA batches 2A/2B are imported into `data/recon/batch_02`, re-run step 2. The `t3t` (frozen test) track then appears, and P2 switches from DEV to TEST. Get a fresh cost approval before running it.
