# all223 results (reviewed_v2: reviewed_v1 + batch 3)

**DEVELOPMENT RESULTS: batch 3 gold = the reviewer's own sourcing labels (BA-1); passages cut by code and verified verbatim against the filing, not passage-checked by the reviewer (PROTOCOL 2026-12-06). Batches 1-2 = reviewed gold.**

Metrics: Task 3 accuracy / macro-recall; Tasks 1-2 balanced accuracy (positive = does not hold up / misleading). Invalid outputs count as wrong. Cells: metric (n scored; invalid). `-` = run missing or not finished.


## Task 3


### test_t3 (frozen test, reviewed gold): 67 items

| condition | deepseek-v4-flash | llama-4-scout | qwen3-32b | gpt-6-luna | claude-haiku-5.5 | mean |
|---|---|---|---|---|---|---|
| paper prompt (`baseline`) | 0.76 / 0.59 (67; 0) | 0.79 / 0.59 (67; 0) | 0.72 / 0.53 (67; 0) | 0.82 / 0.63 (67; 0) | 0.70 / 0.52 (67; 0) | 0.76 |
| rules prompt (`rules`) | 0.78 / 0.61 (67; 0) | 0.78 / 0.58 (67; 0) | 0.75 / 0.56 (67; 0) | 0.81 / 0.63 (67; 0) | 0.75 / 0.58 (67; 0) | 0.77 |
| improved prompt (`t3_guided_v1`) | 0.75 / 0.59 (67; 5) | 0.78 / 0.59 (67; 0) | 0.75 / 0.56 (67; 0) | 0.82 / 0.65 (67; 0) | 0.81 / 0.64 (67; 0) | 0.78 |
| graph (`ag2_t3`) | 0.76 / 0.61 (67; 0) | 0.76 / 0.57 (67; 0) | 0.79 / 0.61 (67; 0) | 0.82 / 0.76 (67; 0) | 0.79 / 0.71 (67; 0) | 0.79 |
| graph + improved (`ag2_t3_guided`) | 0.75 / 0.59 (67; 0) | 0.79 / 0.59 (67; 0) | 0.75 / 0.57 (67; 0) | 0.79 / 0.72 (67; 0) | 0.82 / 0.83 (67; 0) | 0.78 |

`*` = run not finished on every item of this subset.


Paired tests (accuracy, mean over 5 models; sign-flip p, Holm within this table; CI = stratified bootstrap 95%):

| contrast | n | difference | 95% CI | models up / down | p | Holm |
|---|---|---|---|---|---|---|
| rules vs baseline | 67 | +0.012 | [-0.024, +0.048] | 3 / 2 | 0.635 | n.s. |
| t3_guided_v1 vs baseline | 67 | +0.021 | [-0.024, +0.066] | 2 / 2 | 0.434 | n.s. |
| ag2_t3 vs baseline | 67 | +0.027 | [-0.033, +0.090] | 3 / 2 | 0.450 | n.s. |
| ag2_t3_guided vs baseline | 67 | +0.021 | [-0.051, +0.093] | 2 / 2 | 0.629 | n.s. |
| ag2_t3 vs rules | 67 | +0.015 | [-0.027, +0.057] | 3 / 2 | 0.580 | n.s. |
| ag2_t3_guided vs t3_guided_v1 | 67 | +0.000 | [-0.051, +0.051] | 2 / 2 | 1.000 | n.s. |

### test_t3_b3 (batch 3 test, reviewer-sourced labels): 30 items

| condition | deepseek-v4-flash | llama-4-scout | qwen3-32b | gpt-6-luna | claude-haiku-5.5 | mean |
|---|---|---|---|---|---|---|
| paper prompt (`baseline`) | 0.73 / 0.82 (30; 0) | 0.50 / 0.27 (30; 0) | 0.47 / 0.54 (30; 0) | 0.70 / 0.58 (30; 0) | 0.63 / 0.80 (30; 0) | 0.61 |
| rules prompt (`rules`) | 0.73 / 0.46 (30; 1) | 0.50 / 0.41 (30; 0) | 0.50 / 0.34 (30; 0) | 0.77 / 0.57 (30; 0) | 0.83 / 0.62 (30; 0) | 0.67 |
| improved prompt (`t3_guided_v1`) | 0.67 / 0.42 (30; 1) | 0.60 / 0.40 (30; 0) | 0.53 / 0.36 (30; 0) | 0.70 / 0.51 (30; 0) | 0.77 / 0.79 (30; 0) | 0.65 |
| graph (`ag2_t3`) | 0.73 / 0.53 (30; 0) | 0.57 / 0.43 (30; 0) | 0.57 / 0.32 (30; 0) | 0.83 / 0.60 (30; 0) | 0.70 / 0.41 (30; 0) | 0.68 |
| graph + improved (`ag2_t3_guided`) | 0.70 / 0.44 (30; 0) | 0.57 / 0.37 (30; 0) | 0.63 / 0.58 (30; 0) | 0.83 / 0.53 (30; 0) | 0.67 / 0.62 (30; 0) | 0.68 |

`*` = run not finished on every item of this subset.


Paired tests (accuracy, mean over 5 models; sign-flip p, Holm within this table; CI = stratified bootstrap 95%):

| contrast | n | difference | 95% CI | models up / down | p | Holm |
|---|---|---|---|---|---|---|
| rules vs baseline | 30 | +0.060 | [-0.027, +0.147] | 3 / 0 | 0.238 | n.s. |
| t3_guided_v1 vs baseline | 30 | +0.047 | [-0.033, +0.133] | 3 / 1 | 0.367 | n.s. |
| ag2_t3 vs baseline | 30 | +0.073 | [-0.027, +0.180] | 4 / 0 | 0.224 | n.s. |
| ag2_t3_guided vs baseline | 30 | +0.073 | [-0.040, +0.200] | 4 / 1 | 0.305 | n.s. |
| ag2_t3 vs rules | 30 | +0.013 | [-0.053, +0.073] | 3 / 1 | 0.843 | n.s. |
| ag2_t3_guided vs t3_guided_v1 | 30 | +0.027 | [-0.047, +0.093] | 3 / 2 | 0.584 | n.s. |

### dev (reviewed gold): 32 items

| condition | deepseek-v4-flash | llama-4-scout | qwen3-32b | gpt-6-luna | claude-haiku-5.5 | mean |
|---|---|---|---|---|---|---|
| paper prompt (`baseline`) | 0.78 / 0.77 (32; 0) | 0.62 / 0.61 (32; 0) | 0.66 / 0.64 (32; 0) | 0.75 / 0.74 (32; 0) | 0.75 / 0.75 (32; 0) | 0.71 |
| rules prompt (`rules`) | 0.75 / 0.76 (32; 0) | 0.66 / 0.66 (32; 0) | 0.75 / 0.77 (32; 0) | 0.84 / 0.85 (32; 0) | 0.75 / 0.78 (32; 0) | 0.75 |
| improved prompt (`t3_guided_v1`) | 0.75 / 0.76 (32; 3) | 0.72 / 0.72 (32; 0) | 0.72 / 0.74 (32; 0) | 0.84 / 0.84 (32; 0) | 0.78 / 0.80 (32; 0) | 0.76 |
| graph (`ag2_t3`) | 0.78 / 0.78 (32; 0) | 0.78 / 0.79 (32; 0) | 0.66 / 0.66 (32; 0) | 0.81 / 0.80 (32; 0) | 0.78 / 0.80 (32; 0) | 0.76 |
| graph + improved (`ag2_t3_guided`) | 0.78 / 0.78 (32; 0) | 0.66 / 0.64 (32; 0) | 0.66 / 0.65 (32; 0) | 0.84 / 0.83 (32; 0) | 0.78 / 0.80 (32; 0) | 0.74 |

`*` = run not finished on every item of this subset.


Paired tests (accuracy, mean over 5 models; sign-flip p, Holm within this table; CI = stratified bootstrap 95%):

| contrast | n | difference | 95% CI | models up / down | p | Holm |
|---|---|---|---|---|---|---|
| rules vs baseline | 32 | +0.038 | [-0.056, +0.138] | 3 / 1 | 0.563 | n.s. |
| t3_guided_v1 vs baseline | 32 | +0.050 | [-0.056, +0.162] | 4 / 1 | 0.463 | n.s. |
| ag2_t3 vs baseline | 32 | +0.050 | [-0.062, +0.169] | 3 / 0 | 0.488 | n.s. |
| ag2_t3_guided vs baseline | 32 | +0.031 | [-0.087, +0.156] | 3 / 0 | 0.697 | n.s. |
| ag2_t3 vs rules | 32 | +0.012 | [-0.050, +0.081] | 3 / 2 | 0.848 | n.s. |
| ag2_t3_guided vs t3_guided_v1 | 32 | -0.019 | [-0.088, +0.056] | 1 / 2 | 0.748 | n.s. |

### all Task 3 (mixed gold; contains dev items): 129 items

| condition | deepseek-v4-flash | llama-4-scout | qwen3-32b | gpt-6-luna | claude-haiku-5.5 | mean |
|---|---|---|---|---|---|---|
| paper prompt (`baseline`) | 0.76 / 0.73 (129; 0) | 0.68 / 0.66 (129; 0) | 0.64 / 0.61 (129; 0) | 0.78 / 0.76 (129; 0) | 0.70 / 0.70 (129; 0) | 0.71 |
| rules prompt (`rules`) | 0.76 / 0.73 (129; 1) | 0.68 / 0.68 (129; 0) | 0.69 / 0.68 (129; 0) | 0.81 / 0.80 (129; 0) | 0.77 / 0.78 (129; 0) | 0.74 |
| improved prompt (`t3_guided_v1`) | 0.73 / 0.69 (129; 9) | 0.72 / 0.71 (129; 0) | 0.69 / 0.68 (129; 0) | 0.80 / 0.78 (129; 0) | 0.79 / 0.79 (129; 0) | 0.75 |
| graph (`ag2_t3`) | 0.76 / 0.72 (129; 0) | 0.72 / 0.70 (129; 0) | 0.71 / 0.69 (129; 0) | 0.82 / 0.80 (129; 0) | 0.77 / 0.77 (129; 0) | 0.76 |
| graph + improved (`ag2_t3_guided`) | 0.74 / 0.70 (129; 0) | 0.71 / 0.68 (129; 0) | 0.70 / 0.67 (129; 0) | 0.81 / 0.79 (129; 0) | 0.78 / 0.78 (129; 0) | 0.75 |

`*` = run not finished on every item of this subset.


Paired tests (accuracy, mean over 5 models; sign-flip p, Holm within this table; CI = stratified bootstrap 95%):

| contrast | n | difference | 95% CI | models up / down | p | Holm |
|---|---|---|---|---|---|---|
| rules vs baseline | 129 | +0.029 | [-0.008, +0.068] | 3 / 0 | 0.140 | n.s. |
| t3_guided_v1 vs baseline | 129 | +0.034 | [-0.005, +0.076] | 4 / 1 | 0.118 | n.s. |
| ag2_t3 vs baseline | 129 | +0.043 | [-0.006, +0.095] | 4 / 0 | 0.099 | n.s. |
| ag2_t3_guided vs baseline | 129 | +0.036 | [-0.020, +0.093] | 4 / 1 | 0.230 | n.s. |
| ag2_t3 vs rules | 129 | +0.014 | [-0.016, +0.043] | 3 / 0 | 0.423 | n.s. |
| ag2_t3_guided vs t3_guided_v1 | 129 | +0.002 | [-0.037, +0.037] | 3 / 2 | 1.000 | n.s. |

### all Task 3 without pre2011: 123 items

| condition | deepseek-v4-flash | llama-4-scout | qwen3-32b | gpt-6-luna | claude-haiku-5.5 | mean |
|---|---|---|---|---|---|---|
| paper prompt (`baseline`) | 0.76 / 0.71 (123; 0) | 0.68 / 0.63 (123; 0) | 0.65 / 0.59 (123; 0) | 0.78 / 0.74 (123; 0) | 0.69 / 0.67 (123; 0) | 0.71 |
| rules prompt (`rules`) | 0.76 / 0.73 (123; 1) | 0.68 / 0.65 (123; 0) | 0.69 / 0.68 (123; 0) | 0.81 / 0.82 (123; 0) | 0.76 / 0.76 (123; 0) | 0.74 |
| improved prompt (`t3_guided_v1`) | 0.73 / 0.68 (123; 9) | 0.72 / 0.70 (123; 0) | 0.69 / 0.66 (123; 0) | 0.80 / 0.77 (123; 0) | 0.80 / 0.80 (123; 0) | 0.75 |
| graph (`ag2_t3`) | 0.76 / 0.72 (123; 0) | 0.72 / 0.69 (123; 0) | 0.71 / 0.67 (123; 0) | 0.82 / 0.79 (123; 0) | 0.76 / 0.78 (123; 0) | 0.76 |
| graph + improved (`ag2_t3_guided`) | 0.75 / 0.70 (123; 0) | 0.71 / 0.66 (123; 0) | 0.70 / 0.66 (123; 0) | 0.81 / 0.78 (123; 0) | 0.77 / 0.78 (123; 0) | 0.75 |

`*` = run not finished on every item of this subset.


Paired tests (accuracy, mean over 5 models; sign-flip p, Holm within this table; CI = stratified bootstrap 95%):

| contrast | n | difference | 95% CI | models up / down | p | Holm |
|---|---|---|---|---|---|---|
| rules vs baseline | 123 | +0.028 | [-0.010, +0.065] | 3 / 0 | 0.191 | n.s. |
| t3_guided_v1 vs baseline | 123 | +0.036 | [-0.007, +0.078] | 4 / 1 | 0.117 | n.s. |
| ag2_t3 vs baseline | 123 | +0.042 | [-0.010, +0.094] | 5 / 0 | 0.128 | n.s. |
| ag2_t3_guided vs baseline | 123 | +0.034 | [-0.024, +0.093] | 4 / 1 | 0.279 | n.s. |
| ag2_t3 vs rules | 123 | +0.015 | [-0.016, +0.046] | 5 / 0 | 0.415 | n.s. |
| ag2_t3_guided vs t3_guided_v1 | 123 | -0.002 | [-0.042, +0.034] | 3 / 2 | 1.000 | n.s. |

### Confusion matrices, test_t3 (frozen test, reviewed gold), pooled over the 5 models (rows = gold, columns = predicted)


paper prompt (`baseline`), n = 335

| gold \ pred | REVENUE_TIMING | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | EARNINGS_SMOOTHING | NARRATIVE_DISTORTION | INVALID |
|---|---|---|---|---|---|---|
| REVENUE_TIMING | 116 | 0 | 2 | 0 | 7 | 0 |
| EXPENSE_DEFERRAL | 10 | 12 | 23 | 0 | 5 | 0 |
| ACCOUNTING_ESTIMATE | 9 | 4 | 55 | 2 | 5 | 0 |
| EARNINGS_SMOOTHING | 0 | 1 | 9 | 0 | 0 | 0 |
| NARRATIVE_DISTORTION | 4 | 0 | 0 | 0 | 71 | 0 |

rules prompt (`rules`), n = 335

| gold \ pred | REVENUE_TIMING | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | EARNINGS_SMOOTHING | NARRATIVE_DISTORTION | INVALID |
|---|---|---|---|---|---|---|
| REVENUE_TIMING | 115 | 0 | 2 | 0 | 8 | 0 |
| EXPENSE_DEFERRAL | 10 | 21 | 15 | 0 | 4 | 0 |
| ACCOUNTING_ESTIMATE | 8 | 8 | 55 | 0 | 4 | 0 |
| EARNINGS_SMOOTHING | 0 | 0 | 10 | 0 | 0 | 0 |
| NARRATIVE_DISTORTION | 8 | 0 | 0 | 0 | 67 | 0 |

improved prompt (`t3_guided_v1`), n = 335

| gold \ pred | REVENUE_TIMING | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | EARNINGS_SMOOTHING | NARRATIVE_DISTORTION | INVALID |
|---|---|---|---|---|---|---|
| REVENUE_TIMING | 115 | 0 | 3 | 0 | 6 | 1 |
| EXPENSE_DEFERRAL | 7 | 24 | 17 | 0 | 2 | 0 |
| ACCOUNTING_ESTIMATE | 9 | 5 | 57 | 1 | 0 | 3 |
| EARNINGS_SMOOTHING | 0 | 0 | 10 | 0 | 0 | 0 |
| NARRATIVE_DISTORTION | 9 | 0 | 0 | 0 | 65 | 1 |

graph (`ag2_t3`), n = 335

| gold \ pred | REVENUE_TIMING | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | EARNINGS_SMOOTHING | NARRATIVE_DISTORTION | INVALID |
|---|---|---|---|---|---|---|
| REVENUE_TIMING | 117 | 0 | 2 | 0 | 6 | 0 |
| EXPENSE_DEFERRAL | 9 | 29 | 11 | 0 | 1 | 0 |
| ACCOUNTING_ESTIMATE | 10 | 13 | 50 | 0 | 2 | 0 |
| EARNINGS_SMOOTHING | 0 | 1 | 7 | 2 | 0 | 0 |
| NARRATIVE_DISTORTION | 8 | 2 | 0 | 0 | 65 | 0 |

graph + improved (`ag2_t3_guided`), n = 335

| gold \ pred | REVENUE_TIMING | EXPENSE_DEFERRAL | ACCOUNTING_ESTIMATE | EARNINGS_SMOOTHING | NARRATIVE_DISTORTION | INVALID |
|---|---|---|---|---|---|---|
| REVENUE_TIMING | 121 | 0 | 0 | 0 | 4 | 0 |
| EXPENSE_DEFERRAL | 9 | 30 | 11 | 0 | 0 | 0 |
| ACCOUNTING_ESTIMATE | 13 | 12 | 47 | 3 | 0 | 0 |
| EARNINGS_SMOOTHING | 0 | 1 | 6 | 3 | 0 | 0 |
| NARRATIVE_DISTORTION | 11 | 4 | 0 | 0 | 60 | 0 |

## Task 1


### all Task 1 (mixed gold): 20 items

Passage-only track. The graph conditions are in the 'graph items' table below (cross-section track).

| condition | deepseek-v4-flash | llama-4-scout | qwen3-32b | gpt-6-luna | claude-haiku-5.5 | mean |
|---|---|---|---|---|---|---|
| paper prompt (`baseline`) | 0.58 (20; 0) | 0.62 (20; 0) | 0.50 (20; 0) | 0.54 (20; 0) | 0.50 (20; 1) | 0.55 |
| rules prompt (`rules`) | 0.88 (20; 0) | 0.83 (20; 0) | 0.69 (20; 0) | 0.85 (20; 0) | 0.79 (20; 0) | 0.81 |
| improved prompt (`t1_guided_v1`) | 0.83 (20; 0) | 0.75 (20; 3) | 0.62 (20; 0) | 0.92 (20; 0) | 0.90 (20; 0) | 0.80 |

`*` = run not finished on every item of this subset.


Paired tests (balanced accuracy, mean over 5 models; sign-flip p, Holm within this table; CI = stratified bootstrap 95%):

| contrast | n | difference | 95% CI | models up / down | p | Holm |
|---|---|---|---|---|---|---|
| rules vs baseline | 20 | +0.258 | [+0.183, +0.325] | 5 / 0 | 0.003 | significant |
| t1_guided_v1 vs baseline | 20 | +0.254 | [+0.167, +0.333] | 5 / 0 | 0.006 | significant |

### batch 3 (reviewer-sourced labels): 16 items

Passage-only track. The graph conditions are in the 'graph items' table below (cross-section track).

| condition | deepseek-v4-flash | llama-4-scout | qwen3-32b | gpt-6-luna | claude-haiku-5.5 | mean |
|---|---|---|---|---|---|---|
| paper prompt (`baseline`) | 0.61 (16; 0) | 0.67 (16; 0) | 0.50 (16; 0) | 0.56 (16; 0) | 0.50 (16; 1) | 0.57 |
| rules prompt (`rules`) | 0.94 (16; 0) | 0.83 (16; 0) | 0.60 (16; 0) | 0.94 (16; 0) | 0.89 (16; 0) | 0.84 |
| improved prompt (`t1_guided_v1`) | 0.80 (16; 0) | 0.78 (16; 3) | 0.67 (16; 0) | 0.94 (16; 0) | 0.87 (16; 0) | 0.81 |

`*` = run not finished on every item of this subset.


Paired tests (balanced accuracy, mean over 5 models; sign-flip p, Holm within this table; CI = stratified bootstrap 95%):

| contrast | n | difference | 95% CI | models up / down | p | Holm |
|---|---|---|---|---|---|---|
| rules vs baseline | 16 | +0.275 | [+0.186, +0.344] | 5 / 0 | 0.008 | significant |
| t1_guided_v1 vs baseline | 16 | +0.246 | [+0.140, +0.338] | 5 / 0 | 0.021 | significant |

### reviewed_v1 (reviewed gold): 4 items

Passage-only track. The graph conditions are in the 'graph items' table below (cross-section track).

| condition | deepseek-v4-flash | llama-4-scout | qwen3-32b | gpt-6-luna | claude-haiku-5.5 | mean |
|---|---|---|---|---|---|---|
| paper prompt (`baseline`) | 0.50 (4; 0) | 0.50 (4; 0) | 0.50 (4; 0) | 0.50 (4; 0) | 0.50 (4; 0) | 0.50 |
| rules prompt (`rules`) | 0.67 (4; 0) | 0.83 (4; 0) | 1.00 (4; 0) | 0.33 (4; 0) | 0.50 (4; 0) | 0.67 |
| improved prompt (`t1_guided_v1`) | 1.00 (4; 0) | 0.67 (4; 0) | 0.50 (4; 0) | 0.83 (4; 0) | 1.00 (4; 0) | 0.80 |

`*` = run not finished on every item of this subset.


### graph items (all 5 conditions on the same items; graph = cross-section track): 20 items

**EVIDENCE-AUGMENTED (T1-X / T2-X): graph rows use the original filing; never pooled with the passage-only rows above.** All five conditions scored on the same items.

| condition | deepseek-v4-flash | llama-4-scout | qwen3-32b | gpt-6-luna | claude-haiku-5.5 | mean |
|---|---|---|---|---|---|---|
| paper prompt (`baseline`) | 0.58 (20; 0) | 0.62 (20; 0) | 0.50 (20; 0) | 0.54 (20; 0) | 0.50 (20; 1) | 0.55 |
| rules prompt (`rules`) | 0.88 (20; 0) | 0.83 (20; 0) | 0.69 (20; 0) | 0.85 (20; 0) | 0.79 (20; 0) | 0.81 |
| improved prompt (`t1_guided_v1`) | 0.83 (20; 0) | 0.75 (20; 3) | 0.62 (20; 0) | 0.92 (20; 0) | 0.90 (20; 0) | 0.80 |
| graph (`ag2`) | 0.77 (20; 0) | 0.81 (20; 0) | 0.71 (20; 0) | 0.79 (20; 0) | 0.88 (20; 0) | 0.79 |
| graph + improved (`ag2_guided`) | 0.92 (20; 0) | 0.75 (20; 0) | 0.67 (20; 0) | 0.81 (20; 0) | 0.77 (20; 0) | 0.78 |

`*` = run not finished on every item of this subset.


Paired tests (balanced accuracy, mean over 5 models; sign-flip p, Holm within this table; CI = stratified bootstrap 95%):

| contrast | n | difference | 95% CI | models up / down | p | Holm |
|---|---|---|---|---|---|---|
| rules vs baseline | 20 | +0.258 | [+0.183, +0.325] | 5 / 0 | 0.003 | significant |
| t1_guided_v1 vs baseline | 20 | +0.254 | [+0.167, +0.333] | 5 / 0 | 0.006 | significant |
| ag2 vs baseline | 20 | +0.242 | [+0.137, +0.333] | 5 / 0 | 0.016 | significant |
| ag2_guided vs baseline | 20 | +0.233 | [+0.146, +0.312] | 5 / 0 | 0.012 | significant |
| ag2 vs rules | 20 | -0.017 | [-0.092, +0.054] | 2 / 3 | 0.772 | n.s. |
| ag2_guided vs t1_guided_v1 | 20 | -0.021 | [-0.083, +0.046] | 2 / 3 | 0.632 | n.s. |

### Confusion matrices, all Task 1 (mixed gold), pooled over the 5 models (rows = gold, columns = predicted)


paper prompt (`baseline`), n = 100

| gold \ pred | holds up | does not hold up | INVALID |
|---|---|---|---|
| holds up | 6 | 53 | 1 |
| does not hold up | 0 | 40 | 0 |

rules prompt (`rules`), n = 100

| gold \ pred | holds up | does not hold up | INVALID |
|---|---|---|---|
| holds up | 40 | 20 | 0 |
| does not hold up | 2 | 38 | 0 |

improved prompt (`t1_guided_v1`), n = 100

| gold \ pred | holds up | does not hold up | INVALID |
|---|---|---|---|
| holds up | 41 | 16 | 3 |
| does not hold up | 3 | 37 | 0 |

## Task 2


### all Task 2 (mixed gold): 68 items

Passage-only track. The graph conditions are in the 'graph items' table below (cross-section track).

| condition | deepseek-v4-flash | llama-4-scout | qwen3-32b | gpt-6-luna | claude-haiku-5.5 | mean |
|---|---|---|---|---|---|---|
| paper prompt (`baseline`) | 0.55 (68; 1) | 0.50 (68; 2) | 0.53 (68; 0) | 0.48 (68; 0) | 0.50 (68; 0) | 0.51 |
| rules prompt (`rules`) | 0.54 (68; 1) | 0.57 (68; 0) | 0.53 (68; 0) | 0.57 (68; 0) | 0.54 (68; 0) | 0.55 |
| improved prompt (`t2_guided_v1`) | 0.57 (68; 1) | 0.52 (68; 0) | 0.55 (68; 0) | 0.65 (68; 0) | 0.54 (68; 0) | 0.57 |

`*` = run not finished on every item of this subset.


Paired tests (balanced accuracy, mean over 5 models; sign-flip p, Holm within this table; CI = stratified bootstrap 95%):

| contrast | n | difference | 95% CI | models up / down | p | Holm |
|---|---|---|---|---|---|---|
| rules vs baseline | 68 | +0.035 | [-0.012, +0.086] | 3 / 2 | 0.227 | n.s. |
| t2_guided_v1 vs baseline | 68 | +0.054 | [-0.004, +0.113] | 5 / 0 | 0.132 | n.s. |

### batch 3 (reviewer-sourced labels): 58 items

Passage-only track. The graph conditions are in the 'graph items' table below (cross-section track).

| condition | deepseek-v4-flash | llama-4-scout | qwen3-32b | gpt-6-luna | claude-haiku-5.5 | mean |
|---|---|---|---|---|---|---|
| paper prompt (`baseline`) | 0.57 (58; 1) | 0.50 (58; 2) | 0.53 (58; 0) | 0.48 (58; 0) | 0.50 (58; 0) | 0.52 |
| rules prompt (`rules`) | 0.53 (58; 1) | 0.59 (58; 0) | 0.53 (58; 0) | 0.57 (58; 0) | 0.55 (58; 0) | 0.56 |
| improved prompt (`t2_guided_v1`) | 0.59 (58; 1) | 0.53 (58; 0) | 0.55 (58; 0) | 0.64 (58; 0) | 0.57 (58; 0) | 0.58 |

`*` = run not finished on every item of this subset.


Paired tests (balanced accuracy, mean over 5 models; sign-flip p, Holm within this table; CI = stratified bootstrap 95%):

| contrast | n | difference | 95% CI | models up / down | p | Holm |
|---|---|---|---|---|---|---|
| rules vs baseline | 58 | +0.038 | [-0.017, +0.097] | 3 / 1 | 0.286 | n.s. |
| t2_guided_v1 vs baseline | 58 | +0.059 | [-0.004, +0.121] | 5 / 0 | 0.161 | n.s. |

### reviewed_v1 (reviewed gold): 10 items

Passage-only track. The graph conditions are in the 'graph items' table below (cross-section track).

| condition | deepseek-v4-flash | llama-4-scout | qwen3-32b | gpt-6-luna | claude-haiku-5.5 | mean |
|---|---|---|---|---|---|---|
| paper prompt (`baseline`) | 0.50 (10; 0) | 0.50 (10; 0) | 0.50 (10; 0) | 0.50 (10; 0) | 0.50 (10; 0) | 0.50 |
| rules prompt (`rules`) | 0.58 (10; 0) | 0.46 (10; 0) | 0.50 (10; 0) | 0.54 (10; 0) | 0.50 (10; 0) | 0.52 |
| improved prompt (`t2_guided_v1`) | 0.46 (10; 0) | 0.46 (10; 0) | 0.58 (10; 0) | 0.71 (10; 0) | 0.38 (10; 0) | 0.52 |

`*` = run not finished on every item of this subset.


Paired tests (balanced accuracy, mean over 5 models; sign-flip p, Holm within this table; CI = stratified bootstrap 95%):

| contrast | n | difference | 95% CI | models up / down | p | Holm |
|---|---|---|---|---|---|---|
| rules vs baseline | 10 | +0.017 | [-0.075, +0.125] | 2 / 1 | 1.000 | n.s. |
| t2_guided_v1 vs baseline | 10 | +0.017 | [-0.142, +0.175] | 2 / 3 | 0.904 | n.s. |

### graph items (all 5 conditions on the same items; graph = cross-section track): 30 items

**EVIDENCE-AUGMENTED (T1-X / T2-X): graph rows use the original filing; never pooled with the passage-only rows above.** All five conditions scored on the same items.

| condition | deepseek-v4-flash | llama-4-scout | qwen3-32b | gpt-6-luna | claude-haiku-5.5 | mean |
|---|---|---|---|---|---|---|
| paper prompt (`baseline`) | 0.60 (30; 0) | 0.52 (30; 1) | 0.52 (30; 0) | 0.50 (30; 0) | 0.52 (30; 0) | 0.53 |
| rules prompt (`rules`) | 0.56 (30; 1) | 0.45 (30; 0) | 0.52 (30; 0) | 0.51 (30; 0) | 0.52 (30; 0) | 0.51 |
| improved prompt (`t2_guided_v1`) | 0.49 (30; 1) | 0.47 (30; 0) | 0.58 (30; 0) | 0.53 (30; 0) | 0.39 (30; 0) | 0.49 |
| graph (`ag2`) | 0.62 (30; 0) | 0.61 (30; 0) | 0.46 (30; 0) | 0.55 (30; 0) | 0.50 (30; 0) | 0.55 |
| graph + improved (`ag2_guided`) | 0.49 (30; 0) | 0.71 (30; 0) | 0.58 (30; 0) | 0.49 (30; 0) | 0.44 (30; 0) | 0.54 |

`*` = run not finished on every item of this subset.


Paired tests (balanced accuracy, mean over 5 models; sign-flip p, Holm within this table; CI = stratified bootstrap 95%):

| contrast | n | difference | 95% CI | models up / down | p | Holm |
|---|---|---|---|---|---|---|
| rules vs baseline | 30 | -0.019 | [-0.077, +0.037] | 1 / 2 | 0.612 | n.s. |
| t2_guided_v1 vs baseline | 30 | -0.038 | [-0.171, +0.069] | 2 / 3 | 0.841 | n.s. |
| ag2 vs baseline | 30 | +0.015 | [-0.162, +0.173] | 3 / 2 | 0.942 | n.s. |
| ag2_guided vs baseline | 30 | +0.012 | [-0.150, +0.173] | 2 / 3 | 0.944 | n.s. |
| ag2 vs rules | 30 | +0.035 | [-0.129, +0.196] | 3 / 2 | 0.767 | n.s. |
| ag2_guided vs t2_guided_v1 | 30 | +0.050 | [-0.094, +0.169] | 2 / 1 | 0.699 | n.s. |

### Confusion matrices, all Task 2 (mixed gold), pooled over the 5 models (rows = gold, columns = predicted)


paper prompt (`baseline`), n = 340

| gold \ pred | not misleading | misleading | INVALID |
|---|---|---|---|
| not misleading | 157 | 6 | 2 |
| misleading | 161 | 13 | 1 |

rules prompt (`rules`), n = 340

| gold \ pred | not misleading | misleading | INVALID |
|---|---|---|---|
| not misleading | 147 | 18 | 0 |
| misleading | 138 | 36 | 1 |

improved prompt (`t2_guided_v1`), n = 340

| gold \ pred | not misleading | misleading | INVALID |
|---|---|---|---|
| not misleading | 139 | 26 | 0 |
| misleading | 123 | 51 | 1 |

## Run status and cost

| task | condition | model | done / planned | calls | cost (USD) | reasoning tokens | stop |
|---|---|---|---|---|---|---|---|
| task1 | baseline | deepseek-v4-flash | 20 / 20 | 20 | 0.0011 | 0 |  |
| task1 | baseline | llama-4-scout | 20 / 20 | 20 | 0.0015 | 0 |  |
| task1 | baseline | qwen3-32b | 20 / 20 | 20 | 0.0014 | 0 |  |
| task1 | baseline | gpt-6-luna | 20 / 20 | 20 | 0.0016 | 0 |  |
| task1 | baseline | claude-haiku-5.5 | 20 / 20 | 20 | 0.0046 | 0 |  |
| task1 | rules | deepseek-v4-flash | 20 / 20 | 20 | 0.0010 | 0 |  |
| task1 | rules | llama-4-scout | 20 / 20 | 20 | 0.0036 | 0 |  |
| task1 | rules | qwen3-32b | 20 / 20 | 20 | 0.0016 | 0 |  |
| task1 | rules | gpt-6-luna | 20 / 20 | 20 | 0.0019 | 0 |  |
| task1 | rules | claude-haiku-5.5 | 20 / 20 | 20 | 0.0053 | 0 |  |
| task1 | t1_guided_v1 | deepseek-v4-flash | 20 / 20 | 20 | 0.0016 | 0 |  |
| task1 | t1_guided_v1 | llama-4-scout | 20 / 20 | 20 | 0.0045 | 0 |  |
| task1 | t1_guided_v1 | qwen3-32b | 20 / 20 | 20 | 0.0021 | 0 |  |
| task1 | t1_guided_v1 | gpt-6-luna | 20 / 20 | 20 | 0.0027 | 0 |  |
| task1 | t1_guided_v1 | claude-haiku-5.5 | 20 / 20 | 20 | 0.0056 | 0 |  |
| task1 | ag2 | deepseek-v4-flash | 20 / 20 | 47 | 0.0133 | 0 |  |
| task1 | ag2 | llama-4-scout | 20 / 20 | 43 | 0.0164 | 0 |  |
| task1 | ag2 | qwen3-32b | 20 / 20 | 43 | 0.0134 | 0 |  |
| task1 | ag2 | gpt-6-luna | 20 / 20 | 44 | 0.0189 | 0 |  |
| task1 | ag2 | claude-haiku-5.5 | 20 / 20 | 43 | 0.0273 | 0 |  |
| task1 | ag2_guided | deepseek-v4-flash | 20 / 20 | 20 | 0.0057 | 0 |  |
| task1 | ag2_guided | llama-4-scout | 20 / 20 | 20 | 0.0089 | 0 |  |
| task1 | ag2_guided | qwen3-32b | 20 / 20 | 20 | 0.0069 | 0 |  |
| task1 | ag2_guided | gpt-6-luna | 20 / 20 | 20 | 0.0097 | 0 |  |
| task1 | ag2_guided | claude-haiku-5.5 | 20 / 20 | 20 | 0.0145 | 0 |  |
| task2 | baseline | deepseek-v4-flash | 68 / 68 | 68 | 0.0027 | 0 |  |
| task2 | baseline | llama-4-scout | 68 / 68 | 68 | 0.0049 | 0 |  |
| task2 | baseline | qwen3-32b | 68 / 68 | 68 | 0.0033 | 0 |  |
| task2 | baseline | gpt-6-luna | 68 / 68 | 68 | 0.0043 | 0 |  |
| task2 | baseline | claude-haiku-5.5 | 68 / 68 | 68 | 0.0136 | 0 |  |
| task2 | rules | deepseek-v4-flash | 68 / 68 | 68 | 0.0032 | 0 |  |
| task2 | rules | llama-4-scout | 68 / 68 | 68 | 0.0064 | 0 |  |
| task2 | rules | qwen3-32b | 68 / 68 | 68 | 0.0042 | 0 |  |
| task2 | rules | gpt-6-luna | 68 / 68 | 68 | 0.0054 | 0 |  |
| task2 | rules | claude-haiku-5.5 | 68 / 68 | 68 | 0.0153 | 0 |  |
| task2 | t2_guided_v1 | deepseek-v4-flash | 68 / 68 | 68 | 0.0046 | 0 |  |
| task2 | t2_guided_v1 | llama-4-scout | 68 / 68 | 68 | 0.0118 | 0 |  |
| task2 | t2_guided_v1 | qwen3-32b | 68 / 68 | 68 | 0.0055 | 0 |  |
| task2 | t2_guided_v1 | gpt-6-luna | 68 / 68 | 68 | 0.0068 | 0 |  |
| task2 | t2_guided_v1 | claude-haiku-5.5 | 68 / 68 | 68 | 0.0171 | 0 |  |
| task2 | ag2 | deepseek-v4-flash | 30 / 30 | 65 | 0.0174 | 0 |  |
| task2 | ag2 | llama-4-scout | 30 / 30 | 65 | 0.0235 | 0 |  |
| task2 | ag2 | qwen3-32b | 30 / 30 | 73 | 0.0226 | 0 |  |
| task2 | ag2 | gpt-6-luna | 30 / 30 | 66 | 0.0247 | 0 |  |
| task2 | ag2 | claude-haiku-5.5 | 30 / 30 | 65 | 0.0388 | 0 |  |
| task2 | ag2_guided | deepseek-v4-flash | 30 / 30 | 30 | 0.0084 | 0 |  |
| task2 | ag2_guided | llama-4-scout | 30 / 30 | 30 | 0.0125 | 0 |  |
| task2 | ag2_guided | qwen3-32b | 30 / 30 | 30 | 0.0094 | 0 |  |
| task2 | ag2_guided | gpt-6-luna | 30 / 30 | 30 | 0.0127 | 0 |  |
| task2 | ag2_guided | claude-haiku-5.5 | 30 / 30 | 30 | 0.0192 | 0 |  |
| task3 | baseline | deepseek-v4-flash | 129 / 129 | 129 | 0.0122 | 0 |  |
| task3 | baseline | llama-4-scout | 129 / 129 | 129 | 0.0175 | 0 |  |
| task3 | baseline | qwen3-32b | 129 / 129 | 129 | 0.0125 | 0 |  |
| task3 | baseline | gpt-6-luna | 129 / 129 | 129 | 0.0155 | 0 |  |
| task3 | baseline | claude-haiku-5.5 | 129 / 129 | 129 | 0.0373 | 0 |  |
| task3 | rules | deepseek-v4-flash | 129 / 129 | 129 | 0.0109 | 0 |  |
| task3 | rules | llama-4-scout | 129 / 129 | 129 | 0.0225 | 0 |  |
| task3 | rules | qwen3-32b | 129 / 129 | 129 | 0.0152 | 0 |  |
| task3 | rules | gpt-6-luna | 129 / 129 | 129 | 0.0198 | 0 |  |
| task3 | rules | claude-haiku-5.5 | 129 / 129 | 129 | 0.0460 | 0 |  |
| task3 | t3_guided_v1 | deepseek-v4-flash | 129 / 129 | 129 | 0.0147 | 0 |  |
| task3 | t3_guided_v1 | llama-4-scout | 129 / 129 | 129 | 0.0378 | 0 |  |
| task3 | t3_guided_v1 | qwen3-32b | 129 / 129 | 129 | 0.0180 | 0 |  |
| task3 | t3_guided_v1 | gpt-6-luna | 129 / 129 | 129 | 0.0263 | 0 |  |
| task3 | t3_guided_v1 | claude-haiku-5.5 | 129 / 129 | 129 | 0.0566 | 0 |  |
| task3 | ag2_t3 | deepseek-v4-flash | 129 / 129 | 269 | 0.0386 | 0 |  |
| task3 | ag2_t3 | llama-4-scout | 129 / 129 | 330 | 0.0824 | 0 |  |
| task3 | ag2_t3 | qwen3-32b | 129 / 129 | 300 | 0.0534 | 0 |  |
| task3 | ag2_t3 | gpt-6-luna | 129 / 129 | 265 | 0.0607 | 0 |  |
| task3 | ag2_t3 | claude-haiku-5.5 | 129 / 129 | 274 | 0.1170 | 0 |  |
| task3 | ag2_t3_guided | deepseek-v4-flash | 129 / 129 | 129 | 0.0203 | 0 |  |
| task3 | ag2_t3_guided | llama-4-scout | 129 / 129 | 129 | 0.0427 | 0 |  |
| task3 | ag2_t3_guided | qwen3-32b | 129 / 129 | 129 | 0.0291 | 0 |  |
| task3 | ag2_t3_guided | gpt-6-luna | 129 / 129 | 129 | 0.0406 | 0 |  |
| task3 | ag2_t3_guided | claude-haiku-5.5 | 129 / 129 | 129 | 0.0729 | 0 |  |

Total cost of the plan's runs: $1.3942 (aborted runs before the reasoning pin are not in PLAN.json and not counted).

