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
| `cases.jsonl` | one row per enforcement case (company, SEC release). `fiscal_periods` is filled for only 5 of the 107 cases (the ones behind Tasks 1-2); the other 102 are empty, not missing by mistake |
| `quality.json` | example ids whose model-visible input has a known extraction defect, with the defect names (`truncated`, `html_residue`, `field_residue`, `heading_tail`); made by `scripts/audit_data_quality.py` from plain rules. The inputs themselves are not edited |
| `text/*.txt` | 13 plain-text files: 10 original filings (the ones the graph agents read) and 3 SEC orders. `sources.jsonl` has 123 rows and most `text_path` values point at files that are NOT shipped (Task 3's SEC orders, and the restated filings, which are left out on purpose so they cannot leak) |

## What is in it

| Task | Reviewed examples (gold present) | Input | Label |
|---|---|---|---|
| 1 | 4 | management's explanation + reported figures + restated figures | `attribution_correct` true/false |
| 2 | 10 | one passage from a filing | `is_misleading` true/false |
| 3 | 99 | an SEC enforcement description | one of 5 fraud categories |

`finaudit data` lists them. Examples the auditor rejected or escalated have no `gold_label` and are not run
(`load_examples(reviewed_only=True)`).

Where a review used `label_override`, the label in `task_examples.jsonl` is already the auditor's final label.

## Batch 3: `auditor_sourced_batch3/` (kept apart)

104 more examples (Task 1: 16, Task 2: 58, Task 3: 30) that the auditor **sourced and labelled himself**: he named the
SEC enforcement record and the filing passage or restatement table, and wrote the label and a note. The model-visible
input was then cut from the filing by code (`input_assembly` in `provenance`) and checked word for word against it. The
auditor did **not** check those cut passages, so these are not reviewed examples and are never pooled silently with
`auditor_reviewed_v1/`:

- `review_status` is `auditor_sourced` and `gold_label` is his label (`proposed_label` keeps it too; `label_note` says
  where it came from). `finaudit run --dataset sourced_batch3` or `--dataset all223` loads them, and every record carries
  `gold_source` (`auditor_reviewed` / `auditor_sourced`).
- `quality.json`: 11 inputs with an automated flag (a PDF page header inside the passage, `page_residue`; or a passage
  that stops mid-sentence, `truncated`).
- `SPLIT.json`: the splits used in `docs/results_all223/`, including `test_t3`, the frozen Task 3 test of 67 items from
  `auditor_reviewed_v1/`.
- No filing texts are in this folder (the source ids do not follow the `_orig` / `_rest` naming the graph's leakage
  guard needs), so `walk`, `react`, `whole`, `bm25` and `dense` skip these examples; only the passage methods run on them.
  The texts are in `recon/batch_03/text/` and `recon/reviewed_v2/text/`, where AG2 reads them.
- Built by `scripts/import_afbrecon_batch3.py` from the afbrecon reconstruction; Task 3 has no `ACCOUNTING_ESTIMATE`
  item and one `REVENUE_TIMING` item here.

## `recon/`: the afbrecon datasets

The datasets, review sheets and curation specs of the afbrecon reconstruction (`docs/recon.md`), in afbrecon's own format
(`data/recon/README.md` lists every version). The one behind `docs/results_all223/` is `recon/reviewed_v2/`: all 223
examples (this folder's reviewed set plus batch 3) with their filing texts, `SPLIT.json`, `doc_context.jsonl` and
`ag2_spine.jsonl` (the AG2 graph input). `recon/review/ba_returns/` holds the auditor's returned sheets, including his
batch 3 sourcing sheet. Raw SEC downloads are not shipped; `scripts/recon/data/restore_raw_from_sec.py` fetches them and
checks each SHA-256. Irvin's own Task 1-2 sets are not copied here.

## Which filing a graph is built from

A graph is built from the **original** filing the input was quoted from, found through the example's `input_source`
evidence. Restated filings, amendments, SEC orders, 8-Ks and company-facts files are refused by the builder (they
would contain the answer). A few clean-control examples were quoted from a *restated* 10-K: they cannot be run with
the graph, and every run lists them in `skipped.json` with the reason.

## Provenance and limits

- Per example the auditor answered: A, is the label supported by the full SEC record? B, can it be answered from the model-visible input alone? C, does it fit the task (`core` / `boundary` / `out_of_scope`)? Plus a decision and, where he disagreed, a `label_override`.
- A label becomes gold only when the auditor accepts or corrects it.
- Known input defects (see `quality.json`): of the 99 accepted Task 3 inputs, 35 end mid-sentence, 7 contain raw HTML or SEC web-page navigation text, and 4 end on a stray `RESPONDENTS` heading; one Task 2 passage carries a `Field: Page; Sequence: 15` marker. `finaudit run ... --skip-flagged` leaves them out, so a result can be reported with and without them.
- The labels and explanations were first drafted by a language model from verbatim quotes (see `provenance` in `task_examples.jsonl`) and then reviewed. The reviewer saw the draft while reviewing, so agreement with the draft is not independent evidence; a blind second reviewer on a subset is still to do. A literal `DRAFT:` prefix was removed from 79 `gold_explanation` values; `proposed_explanation` keeps the original text.
- Task 3's decision rules (R1-R5) and Task 1's rule were written after reading disagreements on these same examples, so a score with the rules is partly in-sample. Report `passage` (no rules) next to `passage_rules`, and split the set before freezing rules.
- The set is small (4 / 10 / 99). Read results as checks that a method works, not as benchmark scores.
- Filing texts are public SEC filings, converted to plain text; tables keep `|` between cells.
- More reviews exist outside this repository and have not been added.
