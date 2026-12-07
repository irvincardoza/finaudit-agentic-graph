# Provenance audit of stored dev runs (offline, read-only)

Question: does every stored response map to the exact dataset version, rendered input, request payload, source bytes and quotation offsets that produced it? This audit checks hashes and offsets only; it does **not** make any label correct (all labels are still UNREVIEWED).

Overall: **ALL CHECKS PASS**. Same rendered prompt hash across all models for each example: `ex_case_bbsi_aaer3977_t1 [baseline]`=yes, `ex_case_bbsi_aaer3977_t3 [baseline]`=yes, `ex_case_cmp_aaer4340_t3 [baseline]`=yes, `ex_case_elan_aaer4537_t3 [baseline]`=yes, `ex_case_hcsg_aaer4244_t3 [baseline]`=yes, `ex_case_khc_aaer4248_t3 [baseline]`=yes, `ex_case_mat_aaer4355_t1 [baseline]`=yes, `ex_case_mat_aaer4355_t2 [baseline]`=yes, `ex_case_mat_aaer4355_t3 [baseline]`=yes, `ex_case_rol_aaer4294_t2 [baseline]`=yes, `ex_case_rol_aaer4294_t3 [baseline]`=yes, `ex_case_sncr_aaer4302_t1 [baseline]`=yes, `ex_case_sncr_aaer4302_t2 [baseline]`=yes, `ex_case_sncr_aaer4302_t3 [baseline]`=yes, `ex_case_ups_aaer4542_t3 [baseline]`=yes, `ex_case_bbsi_aaer3977_t1 [structured_facts]`=yes, `ex_case_bbsi_aaer3977_t3 [structured_facts]`=yes, `ex_case_cmp_aaer4340_t3 [structured_facts]`=yes, `ex_case_elan_aaer4537_t3 [structured_facts]`=yes, `ex_case_hcsg_aaer4244_t3 [structured_facts]`=yes, `ex_case_khc_aaer4248_t3 [structured_facts]`=yes, `ex_case_mat_aaer4355_t1 [structured_facts]`=yes, `ex_case_mat_aaer4355_t2 [structured_facts]`=yes, `ex_case_mat_aaer4355_t3 [structured_facts]`=yes, `ex_case_rol_aaer4294_t2 [structured_facts]`=yes, `ex_case_rol_aaer4294_t3 [structured_facts]`=yes, `ex_case_sncr_aaer4302_t1 [structured_facts]`=yes, `ex_case_sncr_aaer4302_t2 [structured_facts]`=yes, `ex_case_sncr_aaer4302_t3 [structured_facts]`=yes, `ex_case_ups_aaer4542_t3 [structured_facts]`=yes, `ex_case_bbsi_aaer3977_t1 [facts_format_control]`=yes, `ex_case_bbsi_aaer3977_t3 [facts_format_control]`=yes, `ex_case_cmp_aaer4340_t3 [facts_format_control]`=yes, `ex_case_elan_aaer4537_t3 [facts_format_control]`=yes, `ex_case_hcsg_aaer4244_t3 [facts_format_control]`=yes, `ex_case_khc_aaer4248_t3 [facts_format_control]`=yes, `ex_case_mat_aaer4355_t1 [facts_format_control]`=yes, `ex_case_mat_aaer4355_t2 [facts_format_control]`=yes, `ex_case_mat_aaer4355_t3 [facts_format_control]`=yes, `ex_case_rol_aaer4294_t2 [facts_format_control]`=yes, `ex_case_rol_aaer4294_t3 [facts_format_control]`=yes, `ex_case_sncr_aaer4302_t1 [facts_format_control]`=yes, `ex_case_sncr_aaer4302_t2 [facts_format_control]`=yes, `ex_case_sncr_aaer4302_t3 [facts_format_control]`=yes, `ex_case_ups_aaer4542_t3 [facts_format_control]`=yes

| run | requested model | dataset | plan | examples audited | result |
|---|---|---|---|---|---|
| dev_cmp_v3_A_baseline_qwen3-30b_live_b25f2298 | `qwen/qwen3-30b-a3b-instruct-2507` | v3_draft | b25f2298fb789e74 | 15 | PASS |
| dev_cmp_v3_B_structured_facts_qwen3-30b_live_f945c444 | `qwen/qwen3-30b-a3b-instruct-2507` | v3_draft | f945c444d9342ca1 | 15 | PASS |
| dev_cmp_v3_C_format_control_qwen3-30b_live_fff0a977 | `qwen/qwen3-30b-a3b-instruct-2507` | v3_draft | fff0a9775bea0fc1 | 15 | PASS |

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
## What this does NOT establish
- That the proposed labels are right (UNREVIEWED, LLM-drafted).
- That the SEC order text was reproduced faithfully by the PDF-to-text step beyond exact substring agreement with the stored extraction (a human check against the PDF is part of review).
