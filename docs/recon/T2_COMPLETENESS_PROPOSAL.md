# Task 2 completeness experiment (PROPOSED, NOT EXECUTED)

Question: does asking the model the paper's own omission question ("what would a reader need that the passage does not give?") change Task 2
answers, compared with the paper prompt (A) and with a length-matched neutral instruction (C')? Motivation: paper App. C.3.4 "omission blindness".

| cond | method | what changes | plan ID | requests | expected / worst-case cost |
|---|---|---|---|---|---|
| A | `baseline` | nothing (paper Template 2) | `1eb4adc8cb843844` | 12 | $0.0009 / $0.0019 |
| B' | `completeness_t2` | instruction adds the completeness question | `380d0518021a5bc4` | 12 | $0.0010 / $0.0021 |
| C' | `completeness_control_t2` | neutral instruction, similar length | `9c39ad73ebbc294c` | 12 | $0.0010 / $0.0020 |

Fixed: `qwen/qwen3-30b-a3b-instruct-2507` via `nebius/fp8` only, temperature 0, max_tokens 400, seed 13, strict parse primary, no repair, same 12
`dev50` Task 2 items (7 AAER passages, 5 matched controls; UNREVIEWED labels). Same passage and byte-identical output contract; 1 call each, 0 extra calls.
Total about 36 calls, expected about $0.003, worst case about $0.006 (heuristic estimates; unknown cost is never counted as zero).

Reported: TPR, TNR, balanced accuracy, MCC, constant baselines, format validity, paired per-example answers, tokens. Cannot show: improvement, ranking,
generalisation (n = 12, one model, one seed, unreviewed gold). Offline checks done: tests, dry run, plans. Code: `src/finaudit/recon/methods/completeness.py`,
`scripts/recon/make_t2_completeness_configs.py`, `tests/recon/test_completeness.py`.
