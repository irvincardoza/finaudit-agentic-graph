# Experiments: baselines, ablations, repeats and statistics

Everything here is free to plan (`finaudit run ...` without `--live` prints the worst-case cost and a PLAN ID) and
runs offline in the tests with a scripted model. The only committed accuracy numbers are in `docs/results_all223/` (made
with the afbrecon reconstruction, which is in this repository (`finaudit recon`, `docs/recon.md`), using the same
`passage`, `passage_rules` and `passage_guided` prompts; see its README).

## Methods (`--method`)

| Method | What answers the example | Needs the filing |
|---|---|---|
| `walk` (default) | the full agent pipeline on the graph | yes |
| `react` | one generic tool-using agent: the same tools, no planner, no critic, no code check on notes | yes |
| `passage` | the task prompt as AuditFraudBench gives it, one call, no rules | no |
| `passage_rules` | the same plus the team's decision rules | no |
| `passage_guided` | the paper prompt plus one block before "Task:": a short decision procedure and the annotation rules the auditor labelled with (the "improved prompt" of `docs/results_all223/`) | no |
| `whole` | the rules prompt plus the whole original filing (cut at 700,000 characters; the record says if it was cut) | yes |
| `bm25` | the rules prompt plus the 12 paragraphs / table rows with the best BM25 score for the passage | yes |
| `dense` | the same, ranked by meaning: cosine similarity of local embeddings (Qwen3-Embedding-0.6B by default) | yes |
| `graph` | the same prompt and the same 12 passages, chosen by the graph: the input's own nodes (layer 0), then breadth first over `same_number`, `refers_to`, `next` and `mentions`/`about` edges (BM25 only breaks ties); add `--ablate shuffle_edges` for the shuffled-graph control | yes |

Task 3 has no filing, so it only runs `passage`, `passage_rules` (adds the Task 3 rules) and `passage_guided`.

### Datasets (`--dataset`, `--split`)

`--dataset reviewed_v1` (default) is the auditor-reviewed set. `sourced_batch3` is the 104 cases the auditor sourced and
labelled himself (`review_status = auditor_sourced` in `data/task*/`; passages cut by code, not checked by him), and `all223` is both. Every
record carries `gold_source` (`auditor_reviewed` or `auditor_sourced`) so the two can be reported apart. `--split` keeps
one list from `data/SPLIT.json`: `test_t3` (the frozen Task 3 test, 67 reviewed items), `dev`,
`test_t3_b3`, `test_t1_b3`, `test_t2_b3`. Batch 3 ships no filing texts, so graph and retrieval methods skip its
examples (listed in `skipped.json`) unless they are restored first (`scripts/recon/data/restore_raw_from_sec.py data/task1`, then `extract_text_from_raw.py`).

### The `dense` baseline

`dense` is `bm25` with a different ranking: same prompt, same 12 passages, same scoring, so the two differ only in how
passages are found. The embedding model runs on your own machine (`pip install -e ".[dense]"`, settings in `[dense]` of
`configs/default.toml`); nothing is sent to a provider, and it costs nothing beyond the one answering call the other
baselines also make. Each filing is embedded once and the vectors are kept in `runs/embeddings/`, so a repeat run reads
them from disk. The passage is embedded with the model's query instruction and the filing text without one (`dense.py`).
The record lists the retrieved node ids and the embedding model. The embedding step has only been run in the tests with a
stand-in embedder; run it once on a real filing before relying on it. The model is part of the plan ID, so changing it
changes what `--confirm-plan` expects.

### The `graph` baseline: does structure pick better evidence at a fixed budget?

The agents rarely call `traverse` (in the December runs about 7% of explorer steps, and under 2% of kept notes cite a
node first reached through an edge), so `walk` against `walk --ablate shuffle_edges` mostly tests search, not edges.
`graph` removes the agent: one call, the `bm25` prompt and budget, but the 12 passages are layer 0 and its graph
neighbourhood. Three comparisons on the same examples answer the question directly:

- `graph` vs `graph --ablate shuffle_edges`: the edges, with layer 0 and the budget held fixed;
- `graph` vs `bm25`: graph neighbourhood against lexical retrieval;
- `graph --ablate no_same_number`: the tie-out edge alone.

Each record lists the passages (`retrieved`) and how many the graph chose before any BM25 fill (`from_graph`).

## Ablations (`--ablate`, for `walk` and `react`; `graph` takes `shuffle_edges` and `no_same_number`)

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
finaudit run task2 --method dense --live --confirm-plan <ID>      # after: pip install -e ".[dense]"
finaudit run task2 --ablate shuffle_edges --runs 3 --live --confirm-plan <ID>
finaudit report runs/task2_passage_rules_<ID> runs/task2_bm25_<ID> runs/task2_shuffle_edges_<ID>
```
