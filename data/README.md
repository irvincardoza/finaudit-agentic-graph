# Data

Everything here is **reviewed, labeled data from an auditor**: `data/auditor_reviewed_v1/` holds the examples the
auditor checked and accepted, together with the evidence and the filing texts they rest on. Each label was drafted
first and then reviewed against the SEC record: the auditor accepted, corrected or rejected it, and that decision is the
final label. The auditor reviewed individual passages and examples, not whole 10-Ks, and did not tag red flags or
questions.

| File | What it holds |
|---|---|
| `task_examples.jsonl` | one row per example: `task`, `example_id`, `inputs` (exactly what the model sees), `gold_label`, `review_status` |
| `reviews.jsonl` | the auditor's 119 review decisions (`accept` / `revise` / `reject` / `escalate`), with `label_override` and comments |
| `evidence.jsonl` | the quotes the examples are built from, with `role` (`input_source` = where the input text sits in a filing, `label_support` = support for the label) and character offsets |
| `sources.jsonl` | one row per source document (original 10-K/10-Q, restated filing, SEC order, ...) with hashes and `text_path` |
| `cases.jsonl` | one row per enforcement case (company, SEC release, period) |
| `text/*.txt` | the plain text of the 13 filings the graph agents read (`sources.jsonl` → `text_path`) |

## What is in it

| Task | Reviewed examples (gold present) | Input | Label |
|---|---|---|---|
| 1 | 4 | management's explanation + reported figures + restated figures | `attribution_correct` true/false |
| 2 | 10 | one passage from a filing | `is_misleading` true/false |
| 3 | 99 | an SEC enforcement description | one of 5 fraud categories |

`finaudit data` lists them. Examples the auditor rejected or escalated have no `gold_label` and are not run
(`load_examples(reviewed_only=True)`).

Where a review used `label_override`, the label in `task_examples.jsonl` is already the auditor's final label.

## Which filing a graph is built from

A graph is built from the **original** filing the input was quoted from, found through the example's `input_source`
evidence. Restated filings, amendments, SEC orders, 8-Ks and company-facts files are refused by the builder (they
would contain the answer). A few clean-control examples were quoted from a *restated* 10-K: they cannot be run with
the graph, and every run lists them in `skipped.json` with the reason.

## Provenance and limits

- Per example the auditor answered: A, is the label supported by the full SEC record? B, can it be answered from the model-visible input alone? C, does it fit the task (`core` / `boundary` / `out_of_scope`)? Plus a decision and, where he disagreed, a `label_override`.
- A label becomes gold only when the auditor accepts or corrects it.
- The set is small (4 / 10 / 99). Read results as checks that a method works, not as benchmark scores.
- Filing texts are public SEC filings, converted to plain text; tables keep `|` between cells.
- More reviews exist outside this repository and have not been added.
