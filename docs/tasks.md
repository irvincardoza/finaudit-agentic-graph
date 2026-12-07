# Tasks

Tasks 1–3 are the three tasks of **AuditFraudBench** (arXiv:2606.08345). Tasks 4 and 5 are this project's own additions.
The five tasks are independent of each other: separate inputs, outputs and evaluations, and no task uses another's labels. They share only the filing graph.
All five run on a filing graph or on the task's own text; none uses a restated filing or an SEC order as model input.

| # | Task | Input | Output | Uses the graph? | Command |
|---|---|---|---|---|---|
| 1 | Profit-source attribution (AuditFraudBench) | management's explanation, reported and restated figures | `attribution_correct` true/false | yes: starts at the explanation's paragraph and the reported-figure rows in the **original** 10-K | `finaudit run task1` |
| 2 | Misleading narrative (AuditFraudBench) | one passage from a filing | `is_misleading` true/false | yes: starts at the passage's node in the full 10-K | `finaudit run task2` |
| 3 | Fraud pattern (AuditFraudBench) | SEC enforcement description | one of 5 categories | no: the input is not in any filing; one plain call | `finaudit run task3` |
| 4 | Red-flag localization (ours) | a full filing | ranked places that do not add up, each with a rule, a published source and a reason | yes | `finaudit redflags FILE` |
| 5 | Queryable 10-K (ours) | a full filing + an auditor's question | answer + cited nodes + the path taken | yes | `finaudit query` / `finaudit ask` |

Tasks 1–3 follow the paper's prompts (Appendix D, only interpolation placeholders fixed): `tasks/prompts.py`.

## Tasks 1 and 2: expand from the input

Instead of putting the whole 10-K in the prompt, the agents locate the input inside the filing graph (layer 0), then
expand outward along `same_number`, `refers_to`, `about`, `mentions`, `same_table` and `next` edges to collect clues,
and decide from cited notes. See [agents.md](agents.md). Examples run are the ones the auditor accepted (`finaudit data`).

```bash
finaudit run task2                                      # free plan: example count, worst-case cost, PLAN ID
finaudit run task2 --live --confirm-plan <PLAN ID>      # paid run; stops at the cost cap
```

Baselines, ablations, repeats and statistics are in [experiments.md](experiments.md):
`finaudit run task2 --method bm25`, `--ablate shuffle_edges`, `--runs 3`, `finaudit report DIR ...`.

Output: `runs/task2_<plan>/records.jsonl` (the plan, every step with its thought, the notebook, dropped notes, objections,
draft and final answer, tokens and cost), `RESULTS.md`, and `skipped.json` (examples that could not be run, with the reason).

## Task 3: no graph

The input is an SEC enforcement description, not a filing, so there is nothing to start from. `finaudit run task3` makes
one call per example with the paper's prompt and scores the label.

## Task 4: red-flag localization

**Goal:** show an auditor *where to look* in a long filing: threads and places that do not add up.

**How:** step 1 is code. Sixteen rules (7 numeric, 9 text), each from published work, scan the whole graph
([red-flags.md](red-flags.md)). A numeric flag points at its table rows **and** at the paragraphs joined to those rows by
`same_number` edges, so the sentence that discusses the figure is part of the flag. Step 2 is optional: one model call
ranks the flags and writes a one-sentence reason each; code rejects reasons with numbers that are not in the flag's
text and never lets the model delete a flag.

```bash
finaudit redflags example:ex_case_sncr_aaer4302_t2 --top 10      # code only, no key needed
finaudit redflags my_filing.txt --triage --live --confirm-plan <ID>   # + model ranking and reasons
finaudit redflags summary                                          # flags per rule per filing, no key
```

**Independent of Tasks 1-3:** Task 4 does not use their labels or examples as an answer key. The auditor's reviews cover
single passages, not whole filings, and a detector that misses his passage may simply have found something else worth a
look. So no accuracy is claimed for Task 4 yet.

- `finaudit redflags summary` is descriptive: how many flags each rule raises per filing (the workload an auditor faces).
- `finaudit redflags score --key KEY.jsonl` scores the top-k flags against a human key you provide, one line per located
  problem: `{"source_id": "...", "node_ids": ["P123"], "note": "..."}`. The intended source is a reviewer tagging places
  that do not add up in the full filings (blind to the detector's output first). No such key exists yet.

## Task 5: queryable 10-K

**Goal:** let an auditor ask a filing questions and get answers with sources, without sending the whole filing.

**Without a model** (`finaudit query`): structured questions answered by code over the tables, e.g. rows that rose more than 50%:

```bash
finaudit query example:ex_case_sncr_aaer4302_t2 --min-pct 50 --direction up --min-abs 50000000
```

Only rows whose table header names two different years are compared, so "cost / gains / losses / fair value" columns are not mistaken for years.

**With a model** (`finaudit ask`): a query agent uses `find_change`, `find_rows`, `search`, `traverse` and `read`, then
`answer`s with cited node IDs. Code checks the answer: cited nodes must exist and have been read or returned by a tool,
and every 3+-digit number in the answer must appear in the cited text or a tool result. An answer that fails is returned
as `valid: false` with the reason, never repaired. The run prints the tokens sent against the size of the whole filing.

```bash
finaudit ask example:ex_case_sncr_aaer4302_t2 "Which line items grew more than 50%?" --live --confirm-plan <ID>
```

**Evaluation:** `finaudit questions FILE out.jsonl` writes a starter question set. Its gold node IDs are computed by code
from the filing's own tables, so they test whether an agent can *use* the graph; they are **not independent truth**.
Two kinds (`change_up`, `change_down`) use the same `find_change` tool the agent has, so they are a partly circular check that
the tool is used. Three more kinds (`lookup_revenue`, `lookup_net_income`, `lookup_total_assets`) and `margin_change` use the
red-flag row finder, a different code path: the agent has to find and read the right rows itself, and `gold_values` lets the
scorer check the numbers it states. All share the table parser, and a person must check or replace the gold before any score
is reported. A real benchmark needs human-written multi-hop questions; they use the same JSONL format
(`qid, source_id, question, gold_ids`, optional `gold_values`). `query.questions.score_answer` gives precision and recall of the
cited nodes and the share of gold values the answer states.

**Answer check:** every cited node must exist and have been read or returned by a tool. Every number the check covers
(3+ digits, decimals, percentages; see `finaudit/verify.py`) must come from the cited nodes or from numbers the tools computed
for them; rescaling by 1,000 / 1,000,000 and simple arithmetic on cited numbers (sum, difference, ratio, % change) are accepted.
A numeric answer that cites no node fails. It does **not** verify signs, which column a number came from, or numbers
with fewer than 3 digits and no decimal point or % sign.

## Honest status

- Tasks 1–3: the pipeline runs end to end. The only committed accuracy numbers are the passage-level results in `docs/results_all223/` (made with the afbrecon reconstruction in `src/finaudit/recon/`, same prompts; see its README and `docs/recon.md`); run `finaudit run` to produce your own.
  In earlier internal runs the graph matched whole-filing accuracy at about 40% of the tokens but did not raise accuracy.
  The remaining Task 1 errors came from ambiguity in the decision rule, and many Task 2 misleading cases hide the facts from the filing.
- Tasks 4 and 5 are new designs awaiting supervisor and team approval, and the Task 5 gold needs human checking.
