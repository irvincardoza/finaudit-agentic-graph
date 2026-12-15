# all223 results: 5 models x 5 conditions on Tasks 1-3

**Development results.** Two kinds of gold are pooled here and every table says which items it uses:

- `auditor_reviewed`: the 119 examples with `review_status` `accepted` / `rejected` / `escalated` in `data/task*/` (113 with gold; until the per-task merge this was `data/auditor_reviewed_v1/`), reviewed by the auditor.
- `auditor_sourced`: the 104 examples with `review_status = auditor_sourced` in `data/task*/` (formerly `data/auditor_sourced_batch3/`). The auditor found the cases and wrote the labels
  himself; the model-visible passages were cut from the filings by code and checked word for word against them, but the
  auditor did not check the cut passages. Never describe these as reviewed.

## Where the numbers come from

The runs were made with the afbrecon reconstruction, which is in this repository: code in `src/finaudit/recon/`, the
dataset in `data/recon/reviewed_v2/`, the 75 configs in `configs/recon/experiments/all223/` (see `docs/recon.md`).
Two offline checks tie the numbers to that code:

- `python scripts/recon/analysis/replay_all223.py` feeds each run's recorded replies back through the code and compares
  every prompt it builds with the prompt the run sent: **6,142 / 6,142 identical**, in all 75 runs and all five conditions,
  including the AG2 index, decision and repair steps.
- `python scripts/recon/analysis/summarize_all223.py` rebuilds `RESULTS.md`, `results.json` and every confusion matrix from
  `run_records/`; the output is identical to the committed files.

The three passage conditions are also `finaudit run` methods, and `finaudit` builds exactly the same prompts:

| Condition in the tables | afbrecon name | `finaudit run --method` | Prompts identical to the recorded ones |
|---|---|---|---|
| Paper prompt | `baseline` | `passage` | 1,343 / 1,343 |
| Rules | `rules` | `passage_rules` | 1,097 / 1,097 |
| Improved prompt | `t1_guided_v1`, `t2_guided_v1`, `t3_guided_v1` | `passage_guided` | 1,085 / 1,085 |
| Graph, Graph + improved | `ag2`, `ag2_guided`, `ag2_t3`, `ag2_t3_guided` | none (`finaudit recon`) | AG2, **not** the AuditWalk graph |

(That comparison also covered runs stopped early, so its counts are higher than the plan's.) The Graph rows come from AG2
(`src/finaudit/recon/graph2/`, `docs/recon/method/AUDITGRAPH_V2.md`) and say nothing about `walk`; Tasks 1-2 Graph rows
use only the 20 / 30 items whose filing could be indexed and are reported on their own.

Models (OpenRouter): deepseek-v4-flash, llama-4-scout, qwen3-32b at temperature 0; gpt-6-luna and claude-haiku-5.5
with reasoning switched off and no temperature sent (provider default). 75 runs, $1.39 in all, no reasoning tokens.

## Files

| File | What it holds |
|---|---|
| `RESULTS.md` | all tables with n, invalid counts and paired tests |
| `results.json` | the same numbers, machine-readable |
| `predictions.jsonl` | one row per (model, condition, example): gold, `gold_source`, prediction, validity, `finaudit_method` |
| `tables/*.tex` | booktabs tables for the paper |
| `figures/*.tex` | pgfplots bar charts |
| `confusion/*.csv` | confusion matrices per model, condition and item set |
| `run_records/<run>/` | the 75 runs as they were made: `manifest.json` (model, settings, plan ID, cost), `prompts.jsonl` and `method_prompts.jsonl` (every prompt sent), `raw_responses.jsonl` (every reply), `predictions.jsonl`, `metrics.json`, `report.md` |

## How to read them

- Task 3: accuracy and macro-recall; the frozen test is `test_t3` (67 reviewed items). Tasks 1-2: balanced accuracy,
  positive = the explanation does not hold up / the passage is misleading. Invalid outputs count as wrong.
- Paired sign-flip test over examples, averaged over the 5 models, Holm-adjusted within each table.
- The rules and the improved prompt state the rules the labels were made under, so they align a model with the annotation;
  report them next to the paper prompt, never alone.

## Re-run

The AG2 conditions and the exact afbrecon runs: `docs/recon.md` ("Re-make the all223 results"). A passage condition with
`finaudit`:

```bash
finaudit run task3 --dataset all223 --split test_t3 --method passage_guided              # free plan
finaudit run task2 --dataset all223 --method passage_rules --config my.toml --live --confirm-plan <ID>
```

A `finaudit` re-run uses its own client and settings, so expect numbers close to, not equal to, these.
