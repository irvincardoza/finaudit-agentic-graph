# Provenance audit of stored dev runs (offline, read-only)

Question: does every stored response map to the exact dataset version, rendered input, request payload, source bytes and quotation offsets that produced it? This audit checks hashes and offsets only; it does **not** make any label correct (all labels are still UNREVIEWED).

Overall: **ALL CHECKS PASS**. Same rendered prompt hash across all models for each example: `ex_case_cmp_aaer4340_t3`=yes, `ex_case_khc_aaer4248_t3`=yes, `ex_case_sncr_aaer4302_t2`=yes, `ex_case_sncr_aaer4302_t3`=yes

| run | requested model | dataset | plan | examples audited | result |
|---|---|---|---|---|---|
| dev_real_v1_deepseek-v3.2_live_9f4ba765 | `deepseek/deepseek-v3.2` | v1_draft | 9f4ba765bd92aa45 | 1 | PASS |
| dev_real_v1_gpt-4o-mini_live_35fdce53 | `openai/gpt-4o-mini` | v1_draft | 35fdce53af26d492 | 4 | PASS |
| dev_real_v1_kimi-k2_live_a9a87436 | `moonshotai/kimi-k2` | v1_draft | a9a8743682c551ad | 4 | PASS |
| dev_real_v1_qwen3-30b-a3b_live_d78270d8 | `qwen/qwen3-30b-a3b-instruct-2507` | v1_draft | d78270d836f79b88 | 4 | PASS |

## Checks performed per run / per example

- all manifest example_ids exist in dataset
- dataset examples unchanged since the run was planned (dataset_selection_sha)
- prompt template unchanged
- every planned example has a stored response
- (per example) rendered prompt == stored prompts.jsonl text
- (per example) sha256(rendered) == prompts.jsonl sha == predictions.prompt_hash
- (per example) request_hash == hash(payload rebuilt from manifest model config + rendered prompt)
- (per example) model_returned == model requested
- (per example) response had no error / was a live call
- (per example) gold record == dataset proposed label; status unreviewed
- (per example) every evidence source: raw bytes hash, text version hash, quote offsets
- (per example) model-visible text == verbatim evidence quotes joined by ' [...] ' (no summary, no other text)

## Focus: The Kraft Heinz Company (AAER-4248), `case_khc_aaer4248`

CIK 0001637459; event group `evt_kraftheinz_procurement_expense_management_2015_2018`; AAER date 2021-09-03; status of order: Findings made pursuant to the respondents' Offers of Settlement, accepted by the Commission; respondents consented to the order without admitting or denying the findings (except jurisdiction). Not binding on any other person.
CIK verification: verified_by_name_and_filing_date (Third-party CIK (HF dataset) matched to EDGAR submissions entity name; AAER-cited June 2019 10-K restatement matched by date to accession 0001637459-19-000049). Third-party (Hugging Face) text was used for discovery only.

### Example `ex_case_khc_aaer4248_t3` (task3): prompt sha256 `ed9b77537401932d…` (identical in every run that contains it)

| evidence | document | date | accession | source sha256 | raw bytes ok | text ver ok | quote == offsets | chars |
|---|---|---|---|---|---|---|---|---|
| ev_case_khc_aaer4248_khc_a | AAER | 2021-09-03 | - | 6a707435b3af | True | True | True | 417 |
| ev_case_khc_aaer4248_khc_b | AAER | 2021-09-03 | - | 6a707435b3af | True | True | True | 675 |
| ev_case_khc_aaer4248_khc_c | AAER | 2021-09-03 | - | 6a707435b3af | True | True | True | 394 |
| ev_case_khc_aaer4248_khc_restate | AAER | 2021-09-03 | - | 6a707435b3af | True | True | True | 590 |
| ev_case_khc_aaer4248_khc_fn_a | 10-K | 2019-06-07 | 0001637459-19-000049 | 2639316a15ec | True | True | True | 220 |

Retrieval URLs and times:
- https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm (retrieved 2026-11-15T11:34:17+00:00)
- https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf (retrieved 2026-11-15T11:33:37+00:00)

## What this does NOT establish
- That the proposed labels are right (UNREVIEWED, LLM-drafted).
- That the SEC order text was reproduced faithfully by the PDF-to-text step beyond exact substring agreement with the stored extraction (a human check against the PDF is part of review).
