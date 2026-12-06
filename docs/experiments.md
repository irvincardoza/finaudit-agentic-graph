# Experiments: baselines, ablations, repeats and statistics

Everything here is free to plan (`finaudit run ...` without `--live` prints the worst-case cost and a PLAN ID) and
runs offline in the tests with a scripted model. This repository commits no accuracy numbers.

## Methods (`--method`)

| Method | What answers the example | Needs the filing |
|---|---|---|
| `walk` (default) | the full agent pipeline on the graph | yes |
| `react` | one generic tool-using agent: the same tools, no planner, no critic, no code check on notes | yes |
| `passage` | the task prompt as AuditFraudBench gives it, one call, no rules | no |
| `passage_rules` | the same plus the team's decision rules | no |
| `whole` | the rules prompt plus the whole original filing (cut at 700,000 characters; the record says if it was cut) | yes |
| `bm25` | the rules prompt plus the 12 paragraphs / table rows with the best BM25 score for the passage | yes |

Task 3 has no filing, so it only runs `passage` (and `passage_rules`, which adds the Task 3 rules).
Dense retrieval is not included: it needs an embedding model, and no embedding provider is wired in.

## Ablations (`--ablate`, for `walk` and `react`)

| Name | What changes |
|---|---|
| `shuffle_edges` | `same_number`, `mentions`, `about` and `refers_to` edges are re-paired at random. Every node keeps its degree and every edge type its count (`graph/ablate.py`). If the agents do as well on this graph, the real edges are not what helps them. Seeded by `--seed`. |
| `no_same_number` | the narrative-to-table edges are removed |
| `no_planner` | one sub-question starting at the input's own nodes instead of a plan |
| `no_critic` | no critic and no follow-up explorers; the draft is the final answer |
| `no_codecheck` | notes are saved without checking that their numbers are in the cited text |

## Independent repeats and temperature

`finaudit run task2 --runs 3 --live --confirm-plan ID` makes three runs. Each run has its own cache namespace, so a repeat
is a new sample and not a replay of the first run (an earlier version shared one cache, so every repeat returned the same
text). The cost cap counts only calls that really went to the API; cache replays are reported separately.
Temperature comes from `[run] temperature` in the config (default 0.0) or `--temperature`. At 0.0 repeats of the same prompt
mostly agree; for a variance estimate use `--temperature 0.7` on the extra runs.

## Statistics (`finaudit report DIR [DIR ...]`)

The first folder is the reference. For each method the report gives accuracy with a Wilson interval, balanced accuracy with a
bootstrap interval that resamples whole issuers, TPR, TNR, MCC (two-class tasks), the share of answers that parsed, latency,
money per example, and the Brier score and expected calibration error of the confidence the model states. Later methods are
compared with the first one by an exact paired sign test on the examples (the exact McNemar test when there is one run each),
Holm-adjusted across all comparisons, with the balanced-accuracy difference and its issuer-clustered interval.
Repeats are averaged inside an example first and never pooled as if they were new examples.

### How small the data is

The reviewed set has 4 Task 1 and 10 Task 2 examples (9 runnable on the graph). With n = 13 pooled, the exact test needs 8
examples where only one method is right and none where the other is, to reach p < .05 after Holm correction over six
comparisons (8-0: adjusted p = 0.047; 7-0: 0.094; both are checked in `tests/test_stats.py`). A single example moves Task 1
balanced accuracy by 0.5. Treat results as a check that a method works, and extend the data before drawing conclusions.
Examples from one company are not independent, which is why the intervals resample issuers.

## Run it

```bash
finaudit run task2 --method passage_rules                    # free plan
finaudit run task2 --method bm25 --live --confirm-plan <ID>
finaudit run task2 --ablate shuffle_edges --runs 3 --live --confirm-plan <ID>
finaudit report runs/task2_passage_rules_<ID> runs/task2_bm25_<ID> runs/task2_shuffle_edges_<ID>
```
