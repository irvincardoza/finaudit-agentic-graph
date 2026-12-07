# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

# dev_cmp_v3 (A/B/C): completed experiment, frozen as a negative development result

- No predicted label changed between A and B, A and C, or B and C (0 of 15 each).
- No accuracy improvement was demonstrated: draft-label agreement was 8 of 15 in every condition, on UNREVIEWED draft labels (agreement with a draft is not correctness).
- All 15 labels remain unreviewed; no human approval exists; formal mode rejects all of them.
- B (structured_facts_v2) increased input size: mean prompt tokens per call A 540, B 1,505, C 735 (all 15 calls each; A includes 4 cached originals); B/A about 2.8x, C/A about 1.4x. Compute is not matched.
- Explanation quality has NOT been comprehensively adjudicated. Selected examples showed problems in several conditions; no conclusion that B's explanations are worse (or better) overall is drawn.

## What is preserved (hashes in `reports/EXPERIMENT_dev_cmp_v3_FROZEN.json`)
- All files of the three run directories (prompts, raw responses, predictions, metrics, manifests, analyses) and the request caches; configs; dataset manifest; the pre-run freeze record and the approval record; the reports listed in the JSON.
- Code at run time: git commit `9986750b32`, representation file hash unchanged since the freeze: **True**.
- Nothing in `runs/` was modified by this task. Subsequent work (claim audit, specification, proposals) only READS these files.

No further paid requests and no tuning of `structured_facts_v2` follow from this result.
