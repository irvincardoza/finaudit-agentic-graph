# Provenance audit of stored dev runs (offline, read-only)

Question: does every stored response map to the exact dataset version, rendered input, request payload, source bytes and quotation offsets that produced it? This audit checks hashes and offsets only; it does **not** make any label correct (all labels are still UNREVIEWED).

Overall: **ALL CHECKS PASS**. Same rendered prompt hash across all models for each example: `ex_case_cmp_aaer4340_x_t2_cap_fy2017 [baseline]`=yes, `ex_case_cmp_aaer4340_x_t2_ctrl_cap_fy2020 [baseline]`=yes, `ex_case_khc_aaer4248_t2 [baseline]`=yes, `ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021 [baseline]`=yes, `ex_case_khc_aaer4248_x_t2_ebitda_fy2017 [baseline]`=yes, `ex_case_mat_aaer4355_t2 [baseline]`=yes, `ex_case_rol_aaer4294_t2 [baseline]`=yes, `ex_case_rol_aaer4294_x_t2_ctrl_q1_2019 [baseline]`=yes, `ex_case_rol_aaer4294_x_t2_q2_2017 [baseline]`=yes, `ex_case_sncr_aaer4302_t2 [baseline]`=yes, `ex_case_sncr_aaer4302_t2_ctrl [baseline]`=yes, `ex_case_sncr_aaer4302_x_t2_ctrl_rev_fy2021 [baseline]`=yes, `ex_case_cmp_aaer4340_x_t2_cap_fy2017 [completeness_t2]`=yes, `ex_case_cmp_aaer4340_x_t2_ctrl_cap_fy2020 [completeness_t2]`=yes, `ex_case_khc_aaer4248_t2 [completeness_t2]`=yes, `ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021 [completeness_t2]`=yes, `ex_case_khc_aaer4248_x_t2_ebitda_fy2017 [completeness_t2]`=yes, `ex_case_mat_aaer4355_t2 [completeness_t2]`=yes, `ex_case_rol_aaer4294_t2 [completeness_t2]`=yes, `ex_case_rol_aaer4294_x_t2_ctrl_q1_2019 [completeness_t2]`=yes, `ex_case_rol_aaer4294_x_t2_q2_2017 [completeness_t2]`=yes, `ex_case_sncr_aaer4302_t2 [completeness_t2]`=yes, `ex_case_sncr_aaer4302_t2_ctrl [completeness_t2]`=yes, `ex_case_sncr_aaer4302_x_t2_ctrl_rev_fy2021 [completeness_t2]`=yes, `ex_case_cmp_aaer4340_x_t2_cap_fy2017 [completeness_control_t2]`=yes, `ex_case_cmp_aaer4340_x_t2_ctrl_cap_fy2020 [completeness_control_t2]`=yes, `ex_case_khc_aaer4248_t2 [completeness_control_t2]`=yes, `ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021 [completeness_control_t2]`=yes, `ex_case_khc_aaer4248_x_t2_ebitda_fy2017 [completeness_control_t2]`=yes, `ex_case_mat_aaer4355_t2 [completeness_control_t2]`=yes, `ex_case_rol_aaer4294_t2 [completeness_control_t2]`=yes, `ex_case_rol_aaer4294_x_t2_ctrl_q1_2019 [completeness_control_t2]`=yes, `ex_case_rol_aaer4294_x_t2_q2_2017 [completeness_control_t2]`=yes, `ex_case_sncr_aaer4302_t2 [completeness_control_t2]`=yes, `ex_case_sncr_aaer4302_t2_ctrl [completeness_control_t2]`=yes, `ex_case_sncr_aaer4302_x_t2_ctrl_rev_fy2021 [completeness_control_t2]`=yes

| run | requested model | dataset | plan | examples audited | result |
|---|---|---|---|---|---|
| t2_completeness_A_baseline_qwen3-30b_qwen-qwen3-30b-a3b-instruct-2507_live_1eb4adc8 | `qwen/qwen3-30b-a3b-instruct-2507` | dev50 | 1eb4adc8cb843844 | 12 | PASS |
| t2_completeness_B_completeness_qwen3-30b_qwen-qwen3-30b-a3b-instruct-2507_live_380d0518 | `qwen/qwen3-30b-a3b-instruct-2507` | dev50 | 380d0518021a5bc4 | 12 | PASS |
| t2_completeness_C_control_qwen3-30b_qwen-qwen3-30b-a3b-instruct-2507_live_9c39ad73 | `qwen/qwen3-30b-a3b-instruct-2507` | dev50 | 9c39ad73ebbc294c | 12 | PASS |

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
