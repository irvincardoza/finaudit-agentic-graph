# all223 results: 5 models x 5 conditions on Tasks 1-3

**Development results.** Two kinds of gold are pooled here and every table says which items it uses:

- `auditor_reviewed`: the 119 examples of `data/auditor_reviewed_v1/` (113 with gold), reviewed by the auditor.
- `auditor_sourced`: the 104 examples of `data/auditor_sourced_batch3/`. The auditor found the cases and wrote the labels
  himself; the model-visible passages were cut from the filings by code and checked word for word against them, but the
  auditor did not check the cut passages. Never describe these as reviewed.

## Where the numbers come from

These runs were made with the team's afbrecon reconstruction (a separate repository; branch `manish/all223-results`,
commit `3b5e405`), not with `finaudit run`. They are in this repository because the three
passage conditions use **exactly** the prompts `finaudit` builds:

| Condition in the tables | afbrecon name | `finaudit run --method` | Prompts checked identical |
|---|---|---|---|
| Paper prompt | `baseline` | `passage` | 1,343 / 1,343 |
| Rules | `rules` | `passage_rules` | 1,097 / 1,097 |
| Improved prompt | `t1_guided_v1`, `t2_guided_v1`, `t3_guided_v1` | `passage_guided` | 1,085 / 1,085 |
| Graph, Graph + improved | `ag2`, `ag2_guided`, `ag2_t3`, `ag2_t3_guided` | none | afbrecon's AG2 graph, **not** the AuditWalk graph |

"Prompts checked identical" compares, byte for byte, the prompt each run recorded with the prompt `finaudit` renders for
the same example (the check also covers runs stopped early, so its counts are higher than the plan's). The Graph rows
come from a different graph system and say nothing about `walk`; Tasks 1-2 Graph rows use only the 20 / 30 items whose
filing could be indexed and are reported on their own.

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

## How to read them

- Task 3: accuracy and macro-recall; the frozen test is `test_t3` (67 reviewed items). Tasks 1-2: balanced accuracy,
  positive = the explanation does not hold up / the passage is misleading. Invalid outputs count as wrong.
- Paired sign-flip test over examples, averaged over the 5 models, Holm-adjusted within each table.
- The rules and the improved prompt state the rules the labels were made under, so they align a model with the annotation;
  report them next to the paper prompt, never alone.

## Re-run a passage condition with finaudit

```bash
finaudit run task3 --dataset all223 --split test_t3 --method passage_guided              # free plan
finaudit run task2 --dataset all223 --method passage_rules --config my.toml --live --confirm-plan <ID>
```

A `finaudit` re-run uses its own client and settings, so expect numbers close to, not equal to, these.
