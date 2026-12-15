# Data

One folder per task: `task1/`, `task2/`, `task3/`. Each folder holds every example of that task, with the evidence, sources,
cases and filing texts it needs. Two kinds of gold label sit side by side and are told apart by `review_status` (every
run record carries it as `gold_source`); they are never pooled silently:

- `accepted` (`gold_source = auditor_reviewed`): drafted first, then reviewed by the auditor against the SEC record, who
  accepted, corrected or rejected it; that decision is the final label. `rejected` / `escalated` rows have no
  `gold_label` and are never run.
- `auditor_sourced` (batch 3): the auditor found the case, named the filing passage or restatement table and wrote the
  label himself. The model-visible input was then cut from the filing by code and checked word for word against it; the
  auditor did **not** check those cut passages. `label_note` says where the label came from.
- `author_labelled` (Task 1 only, `scripts/import_irvin_t1.py`): Irvin's own 30 Task 1 cases and labels, not checked by
  the auditor.
- `auditor_sourced_b4` (Task 1 only, batch 4, `scripts/import_afbrecon_batch4.py`): 50 new cases the auditor sourced and
  labelled on 2026-12-11 (28 attribution does not hold, 22 holds), built the same way as batch 3 and likewise not checked
  by him after cutting. Their original filings ship in `task1/text/`. Flags in `extra` (from afbrecon): 21 are
  `pre2011`; 4 are `multi_column_adjustment` (the restated figure also carries other adjustments); one
  (`nt1_hrbs_2009_...`) is `same_issuer_period_as_irvin` (same company and year as Irvin's `ex_case_irv_aaer3600_t1`).
  12 of these filings are old EDGAR plain-text files: their tables are in the text (and searchable) but are not split
  into TABLE/ROW nodes by the graph builder, so no `same_number` edges come from their tables. Report them apart.
  Three examples (Weatherford FY2010 and FY2011, Xerox FY2000) are skipped by the filing-reading methods: their original
  filing also restated earlier years and says so, which the leakage guard refuses.

Datasets (`--dataset`): `reviewed_v1`, `sourced_batch3`, `all223` (both), `irvin_t1`, `task1_all` (those three for Task
1: 50), `sourced_batch4` (50) and `task1_100` (all four Task 1 sources: 100).

| Folder | Reviewed (`accepted`) | Batch 3 (`auditor_sourced`) | No gold (rejected / escalated) | Input | Label |
|---|---|---|---|---|---|
| `task1/` | 4 | 16 (+30 `author_labelled`, +50 `auditor_sourced_b4`) | 0 | management's explanation + reported figures + restated figures | `attribution_correct` true/false |
| `task2/` | 10 | 58 | 2 | one passage from a filing | `is_misleading` true/false |
| `task3/` | 99 | 30 | 4 | an SEC enforcement description | one of 5 fraud categories |

Each folder has the same files:

| File | What it holds |
|---|---|
| `task_examples.jsonl` | one row per example: `task`, `example_id`, `inputs` (exactly what the model sees), `gold_label`, `review_status` |
| `reviews.jsonl` | the auditor's review decisions (`accept` / `revise` / `reject` / `escalate`) for the reviewed examples, with `label_override` and comments (119 in all; batch 3 has none) |
| `evidence.jsonl` | the quotes the examples are built from, with `role` (`input_source` = where the input text sits in a filing, `label_support` = support for the label) and character offsets |
| `sources.jsonl` | one row per source document (original 10-K/10-Q, restated filing, SEC order, ...) with hashes, `url`, `raw_path` and `text_path` |
| `cases.jsonl` | one row per enforcement case (company, SEC release) used by the folder's examples. `fiscal_periods` is filled only for the 5 cases behind the reviewed Task 1-2 examples |
| `quality.json` | example ids whose model-visible input has a known extraction defect (`truncated`, `html_residue`, `field_residue`, `heading_tail`, `page_residue`). The inputs themselves are not edited |
| `text/*.txt` | the shipped plain-text filings: the original filings of the reviewed Task 1-2 cases, of Irvin's 30 and of batch 4 (the ones the graph agents read) and 3 SEC orders. Restated filings are not shipped. Batch 3 filings are not shipped either: `scripts/recon/data/restore_raw_from_sec.py data/task1` fetches them from the SEC (checking each SHA-256) and `scripts/recon/data/extract_text_from_raw.py data/task1` writes their text, as the CI workflows do |

`SPLIT.json` (here, not per task) lists the splits used in `docs/results_all223/`, including `test_t3`, the frozen Task 3
test of 67 reviewed items, and `test_t1_b3` / `test_t2_b3` / `test_t3_b3` for batch 3.

`finaudit data` lists the examples. `--dataset reviewed_v1` (default) loads the reviewed examples, `--dataset
sourced_batch3` batch 3, `--dataset all223` both. Where a review used `label_override`, the label in
`task_examples.jsonl` is already the auditor's final label.

The folders were made from the former `auditor_reviewed_v1/` and `auditor_sourced_batch3/` by
`scripts/merge_data_by_task.py`; no example, label, input or quote was changed (every example, review and quality flag
landed in exactly one task folder, and the loader returns the same examples and filings as before for every dataset, task
and split).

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
