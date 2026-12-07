# dev50 results (REAL MODELS / UNREVIEWED LLM-DRAFTED LABELS / DEVELOPMENT ONLY)

51 examples: Task 1 = 4 (2 misleading / 2 not), Task 2 = 12 (7 misleading / 5 matched controls), Task 3 = 35 (7 per category). Labels are LLM drafts, not human-reviewed. With n = 12 (Task 2) one example moves accuracy by 8 points; Task 1 (n = 4) is anecdotal. Strict parsing; invalid outputs count as wrong.

**How to read Tasks 1-2.** AuditFraudBench's binary test sets contain only positives, so its 'accuracy' equals our **TPR** column. A method that simply answers 'misleading' more often raises TPR and lowers TNR; balanced accuracy and MCC do not reward that.

## task1

| model | condition | n | acc | bal. acc [95% CI] | MCC | macro-F1 | TPR (paper-style) | TNR (controls) | pred.-pos. rate | invalid | paper acc |
|---|---|---|---|---|---|---|---|---|---|---|---|
| gpt-5.5 | baseline | 4 | 0.50 | 0.50 [0.00, 1.00] | – | 0.33 | 1.00 | 0.00 | 1.00 | 0 | 1.000 |
| gpt-4.1 | baseline | 4 | 0.50 | 0.50 [0.00, 1.00] | – | 0.33 | 1.00 | 0.00 | 1.00 | 0 | 1.000 |
| gpt-4.1 | rules | 4 | 0.75 | 0.75 [0.50, 1.00] | 0.58 | 0.73 | 1.00 | 0.50 | 0.75 | 0 |  |
| gpt-4.1 | procedure | 4 | 0.50 | 0.50 [0.00, 1.00] | – | 0.33 | 0.00 | 1.00 | 0.00 | 0 |  |
| gpt-4.1 | procedure_vote5 | 4 | 0.50 | 0.50 [0.00, 1.00] | – | 0.33 | 0.00 | 1.00 | 0.00 | 0 |  |
| deepseek-v4-pro | baseline | 4 | 0.50 | 0.50 [0.00, 1.00] | – | 0.33 | 1.00 | 0.00 | 1.00 | 0 | 0.971 |
| deepseek-v4-pro | rules | 4 | 0.75 | 0.75 [0.50, 1.00] | 0.67 | 0.83 | 1.00 | 0.50 | 0.50 | 1 |  |
| deepseek-v4-pro | procedure | 4 | 0.50 | 0.50 [0.00, 1.00] | 0.50 | 0.50 | 0.00 | 1.00 | 0.00 | 2 |  |
| deepseek-v4-flash | baseline | 4 | 0.00 | 0.00 [0.00, 0.00] | -0.50 | 0.00 | 0.00 | 0.00 | 0.50 | 2 | 1.000 |
| deepseek-v4-flash | rules | 4 | 0.00 | 0.00 [0.00, 0.00] | – | 0.00 | 0.00 | 0.00 | 0.00 | 4 |  |
| deepseek-v4-flash | procedure | 4 | 0.25 | 0.25 [0.00, 0.50] | 0.00 | 0.25 | 0.00 | 0.50 | 0.00 | 2 |  |
| deepseek-v4-flash | procedure_vote5 | 4 | 0.50 | 0.50 [0.00, 1.00] | 0.00 | 0.50 | 0.50 | 0.50 | 0.50 | 0 |  |
| qwen3-32b | baseline | 4 | 0.00 | 0.00 [0.00, 0.00] | – | 0.00 | 0.00 | 0.00 | 0.00 | 4 | 1.000 |
| qwen3-32b | rules | 4 | 0.00 | 0.00 [0.00, 0.00] | – | 0.00 | 0.00 | 0.00 | 0.00 | 4 |  |
| qwen3-32b | procedure | 4 | 0.50 | 0.50 [0.00, 1.00] | 0.45 | 0.67 | 0.50 | 0.50 | 0.25 | 2 |  |
| qwen3-32b | procedure_vote5 | 4 | 0.75 | 0.75 [0.50, 1.00] | 0.58 | 0.73 | 0.50 | 1.00 | 0.25 | 0 |  |
| qwen3-32b-r | baseline | 4 | 0.50 | 0.50 [0.00, 1.00] | – | 0.33 | 1.00 | 0.00 | 1.00 | 0 | 0.971 |
| qwen3-32b-r | rules | 4 | 0.50 | 0.50 [0.00, 1.00] | – | 0.33 | 0.00 | 1.00 | 0.00 | 0 |  |
| qwen3-32b-r | procedure | 4 | 0.25 | 0.25 [0.00, 0.50] | -0.58 | 0.20 | 0.00 | 0.50 | 0.25 | 0 |  |
| qwen3-32b-r | procedure_vote5 | 4 | 0.25 | 0.25 [0.00, 0.50] | -0.58 | 0.20 | 0.00 | 0.50 | 0.25 | 0 |  |
| qwen3.5-9b | baseline | 4 | 0.50 | 0.50 [0.00, 1.00] | – | 0.33 | 1.00 | 0.00 | 1.00 | 0 | 1.000 |
| qwen3.5-9b | rules | 4 | 0.50 | 0.50 [0.00, 1.00] | – | 0.33 | 1.00 | 0.00 | 1.00 | 0 |  |
| qwen3.5-9b | procedure | 4 | 0.75 | 0.75 [0.50, 1.00] | 0.58 | 0.73 | 0.50 | 1.00 | 0.25 | 0 |  |
| qwen3.5-9b | procedure_vote5 | 4 | 0.75 | 0.75 [0.50, 1.00] | 0.58 | 0.73 | 0.50 | 1.00 | 0.25 | 0 |  |
| qwen3.5-9b-r | baseline | 4 | 0.25 | 0.25 [0.00, 0.50] | 0.00 | 0.25 | 0.50 | 0.00 | 0.50 | 2 | 0.971 |
| qwen3.5-9b-r | procedure | missing |  |  |  |  |  |  |  |  |  |
| gpt-6.2-sol | baseline | 4 | 0.50 | 0.50 [0.00, 1.00] | – | 0.33 | 1.00 | 0.00 | 1.00 | 0 |  |
| gpt-6.2-sol | rules | 4 | 0.75 | 0.75 [0.50, 1.00] | 0.58 | 0.73 | 0.50 | 1.00 | 0.25 | 0 |  |
| gpt-6.2-sol | procedure | 4 | 0.50 | 0.50 [0.00, 1.00] | – | 0.33 | 0.00 | 1.00 | 0.00 | 0 |  |
| gpt-oss-120b | baseline | 4 | 0.50 | 0.50 [0.00, 1.00] | – | 0.33 | 1.00 | 0.00 | 1.00 | 0 |  |
| gpt-oss-120b | rules | 4 | 1.00 | 1.00 [1.00, 1.00] | 1.00 | 1.00 | 1.00 | 1.00 | 0.50 | 0 |  |
| gpt-oss-120b | procedure | 4 | 0.25 | 0.25 [0.00, 0.50] | -0.58 | 0.20 | 0.00 | 0.50 | 0.25 | 0 |  |
| gpt-oss-120b | procedure_vote5 | 4 | 0.25 | 0.25 [0.00, 0.50] | -0.58 | 0.20 | 0.00 | 0.50 | 0.25 | 0 |  |
| gpt-6-luna | baseline | 4 | 0.50 | 0.50 [0.00, 1.00] | – | 0.33 | 1.00 | 0.00 | 1.00 | 0 |  |
| gpt-6-luna | rules | 4 | 0.75 | 0.75 [0.50, 1.00] | 0.58 | 0.73 | 0.50 | 1.00 | 0.25 | 0 |  |
| gpt-6-luna | procedure | 4 | 0.50 | 0.50 [0.00, 1.00] | – | 0.33 | 0.00 | 1.00 | 0.00 | 0 |  |
| gpt-6-luna | procedure_vote5 | 4 | 0.75 | 0.75 [0.50, 1.00] | 0.58 | 0.73 | 0.50 | 1.00 | 0.25 | 0 |  |
| claude-haiku-5.5 | baseline | 4 | 0.25 | 0.25 [0.00, 0.50] | 0.00 | 0.25 | 0.50 | 0.00 | 0.50 | 2 |  |
| claude-haiku-5.5 | rules | 4 | 0.75 | 0.75 [0.50, 1.00] | 0.67 | 0.83 | 1.00 | 0.50 | 0.50 | 1 |  |
| claude-haiku-5.5 | procedure | 4 | 1.00 | 1.00 [1.00, 1.00] | 1.00 | 1.00 | 1.00 | 1.00 | 0.50 | 0 |  |
| claude-haiku-5.5 | procedure_vote5 | 4 | 0.75 | 0.75 [0.50, 1.00] | 0.58 | 0.73 | 1.00 | 0.50 | 0.75 | 0 |  |
| **cheap_panel** (5 models, majority) | baseline | 4 | 0.50 | 0.50 | – | 0.33 | 1.00 | 0.00 | 1.00 | 0 |  |
| **cheap_panel** (5 models, majority) | rules | 4 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.50 | 0 |  |
| **cheap_panel** (5 models, majority) | procedure | 4 | 0.50 | 0.50 | – | 0.33 | 0.00 | 1.00 | 0.00 | 0 |  |
| **cheap_panel** (5 models, majority) | procedure_vote5 | 4 | 0.75 | 0.75 | 0.58 | 0.73 | 0.50 | 1.00 | 0.25 | 0 |  |

Constant baselines (accuracy): constant_true=0.50, constant_false=0.50 (balanced accuracy of any constant = 0.50, MCC = 0).

## task2

| model | condition | n | acc | bal. acc [95% CI] | MCC | macro-F1 | TPR (paper-style) | TNR (controls) | pred.-pos. rate | invalid | paper acc |
|---|---|---|---|---|---|---|---|---|---|---|---|
| gpt-5.5 | baseline | 12 | 0.42 | 0.50 [0.50, 0.50] | – | 0.29 | 0.00 | 1.00 | 0.00 | 0 | 0.041 |
| gpt-4.1 | baseline | 12 | 0.42 | 0.50 [0.50, 0.50] | – | 0.29 | 0.00 | 1.00 | 0.00 | 0 | 0.061 |
| gpt-4.1 | rules | 12 | 0.50 | 0.54 [0.25, 0.79] | 0.10 | 0.49 | 0.29 | 0.80 | 0.25 | 0 |  |
| gpt-4.1 | procedure | 12 | 0.58 | 0.50 [0.50, 0.50] | – | 0.37 | 1.00 | 0.00 | 1.00 | 0 |  |
| gpt-4.1 | procedure_vote5 | 12 | 0.50 | 0.43 [0.25, 0.50] | -0.25 | 0.33 | 0.86 | 0.00 | 0.92 | 0 |  |
| deepseek-v4-pro | baseline | 12 | 0.42 | 0.50 [0.50, 0.50] | – | 0.29 | 0.00 | 1.00 | 0.00 | 0 | 0.058 |
| deepseek-v4-pro | rules | 12 | 0.50 | 0.54 [0.25, 0.79] | 0.20 | 0.51 | 0.29 | 0.80 | 0.17 | 1 |  |
| deepseek-v4-pro | procedure | 12 | 0.67 | 0.63 [0.37, 0.92] | 0.36 | 0.65 | 0.86 | 0.40 | 0.67 | 1 |  |
| deepseek-v4-flash | baseline | 12 | 0.42 | 0.50 [0.50, 0.50] | – | 0.29 | 0.00 | 1.00 | 0.00 | 0 | 0.065 |
| deepseek-v4-flash | rules | 12 | 0.42 | 0.47 [0.20, 0.68] | 0.13 | 0.41 | 0.14 | 0.80 | 0.08 | 2 |  |
| deepseek-v4-flash | procedure | 12 | 0.08 | 0.07 [0.00, 0.21] | 0.13 | 0.12 | 0.14 | 0.00 | 0.08 | 11 |  |
| deepseek-v4-flash | procedure_vote5 | 12 | 0.33 | 0.29 [0.08, 0.50] | -0.08 | 0.29 | 0.57 | 0.00 | 0.58 | 4 |  |
| qwen3-32b | baseline | 12 | 0.00 | 0.00 [0.00, 0.00] | – | 0.00 | 0.00 | 0.00 | 0.00 | 12 | 0.058 |
| qwen3-32b | rules | 12 | 0.00 | 0.00 [0.00, 0.00] | – | 0.00 | 0.00 | 0.00 | 0.00 | 12 |  |
| qwen3-32b | procedure | 12 | 0.25 | 0.21 [0.05, 0.40] | 0.12 | 0.27 | 0.43 | 0.00 | 0.33 | 8 |  |
| qwen3-32b | procedure_vote5 | 12 | 0.58 | 0.50 [0.50, 0.50] | 0.18 | 0.39 | 1.00 | 0.00 | 0.92 | 1 |  |
| qwen3-32b-r | baseline | 12 | 0.42 | 0.47 [0.21, 0.69] | -0.08 | 0.38 | 0.14 | 0.80 | 0.17 | 0 | 0.245 |
| qwen3-32b-r | rules | 12 | 0.58 | 0.61 [0.33, 0.88] | 0.24 | 0.58 | 0.43 | 0.80 | 0.33 | 0 |  |
| qwen3-32b-r | procedure | 12 | 0.58 | 0.50 [0.50, 0.50] | – | 0.37 | 1.00 | 0.00 | 1.00 | 0 |  |
| qwen3-32b-r | procedure_vote5 | 12 | 0.58 | 0.50 [0.50, 0.50] | – | 0.37 | 1.00 | 0.00 | 1.00 | 0 |  |
| qwen3.5-9b | baseline | 12 | 0.42 | 0.50 [0.50, 0.50] | – | 0.29 | 0.00 | 1.00 | 0.00 | 0 | 0.041 |
| qwen3.5-9b | rules | 12 | 0.50 | 0.57 [0.50, 0.71] | 0.25 | 0.44 | 0.14 | 1.00 | 0.08 | 0 |  |
| qwen3.5-9b | procedure | 12 | 0.58 | 0.53 [0.31, 0.75] | 0.08 | 0.50 | 0.86 | 0.20 | 0.83 | 0 |  |
| qwen3.5-9b | procedure_vote5 | 12 | 0.50 | 0.46 [0.21, 0.71] | -0.10 | 0.44 | 0.71 | 0.20 | 0.75 | 0 |  |
| qwen3.5-9b-r | baseline | 12 | 0.42 | 0.50 [0.50, 0.50] | – | 0.29 | 0.00 | 1.00 | 0.00 | 0 | 0.095 |
| qwen3.5-9b-r | rules | 2 | 0.50 | 0.50 [0.00, 1.00] | – | 0.33 | 0.00 | 1.00 | 0.00 | 0 |  |
| qwen3.5-9b-r | procedure | missing |  |  |  |  |  |  |  |  |  |
| gpt-6.2-sol | baseline | 12 | 0.50 | 0.57 [0.50, 0.75] | 0.25 | 0.44 | 0.14 | 1.00 | 0.08 | 0 |  |
| gpt-6.2-sol | rules | 12 | 0.58 | 0.64 [0.50, 0.83] | 0.38 | 0.56 | 0.29 | 1.00 | 0.17 | 0 |  |
| gpt-6.2-sol | procedure | 12 | 0.67 | 0.66 [0.33, 0.92] | 0.31 | 0.66 | 0.71 | 0.60 | 0.58 | 0 |  |
| gpt-oss-120b | baseline | 12 | 0.42 | 0.50 [0.50, 0.50] | – | 0.29 | 0.00 | 1.00 | 0.00 | 0 |  |
| gpt-oss-120b | rules | 12 | 0.67 | 0.71 [0.50, 0.92] | 0.49 | 0.66 | 0.43 | 1.00 | 0.25 | 0 |  |
| gpt-oss-120b | procedure | 12 | 0.58 | 0.50 [0.50, 0.50] | – | 0.37 | 1.00 | 0.00 | 1.00 | 0 |  |
| gpt-oss-120b | procedure_vote5 | 12 | 0.50 | 0.43 [0.25, 0.50] | -0.25 | 0.33 | 0.86 | 0.00 | 0.92 | 0 |  |
| gpt-6-luna | baseline | 12 | 0.42 | 0.50 [0.50, 0.50] | – | 0.29 | 0.00 | 1.00 | 0.00 | 0 |  |
| gpt-6-luna | rules | 12 | 0.67 | 0.71 [0.50, 0.92] | 0.49 | 0.66 | 0.43 | 1.00 | 0.25 | 0 |  |
| gpt-6-luna | procedure | 12 | 0.75 | 0.73 [0.44, 1.00] | 0.48 | 0.73 | 0.86 | 0.60 | 0.67 | 0 |  |
| gpt-6-luna | procedure_vote5 | 12 | 0.58 | 0.56 [0.27, 0.83] | 0.12 | 0.56 | 0.71 | 0.40 | 0.67 | 0 |  |
| claude-haiku-5.5 | baseline | 12 | 0.08 | 0.10 [0.00, 0.30] | 0.04 | 0.14 | 0.00 | 0.20 | 0.00 | 10 |  |
| claude-haiku-5.5 | rules | 12 | 0.25 | 0.27 [0.00, 0.55] | 0.12 | 0.35 | 0.14 | 0.40 | 0.08 | 7 |  |
| claude-haiku-5.5 | procedure | 12 | 0.33 | 0.37 [0.09, 0.63] | 0.21 | 0.42 | 0.14 | 0.60 | 0.08 | 6 |  |
| claude-haiku-5.5 | procedure_vote5 | 12 | 0.17 | 0.17 [0.00, 0.44] | 0.11 | 0.27 | 0.14 | 0.20 | 0.08 | 9 |  |
| **cheap_panel** (5 models, majority) | baseline | 12 | 0.42 | 0.50 | – | 0.29 | 0.00 | 1.00 | 0.00 | 0 |  |
| **cheap_panel** (5 models, majority) | rules | 12 | 0.67 | 0.71 | 0.49 | 0.66 | 0.43 | 1.00 | 0.25 | 0 |  |
| **cheap_panel** (5 models, majority) | procedure | 12 | 0.58 | 0.53 | 0.33 | 0.57 | 0.86 | 0.20 | 0.67 | 3 |  |
| **cheap_panel** (5 models, majority) | procedure_vote5 | 12 | 0.42 | 0.36 | -0.38 | 0.29 | 0.71 | 0.00 | 0.83 | 0 |  |

Constant baselines (accuracy): constant_true=0.58, constant_false=0.42 (balanced accuracy of any constant = 0.50, MCC = 0).

## task3

| model | condition | n | acc | bal. acc [95% CI] | MCC | macro-F1 | TPR (paper-style) | TNR (controls) | pred.-pos. rate | invalid | paper acc |
|---|---|---|---|---|---|---|---|---|---|---|---|
| gpt-5.5 | baseline | 35 | 0.83 | 0.83 [0.69, 0.93] | 0.80 | 0.82 | – | – | – | 0 | 0.522 |
| gpt-4.1 | baseline | 35 | 0.71 | 0.71 [0.57, 0.84] | 0.66 | 0.70 | – | – | – | 0 | 0.478 |
| gpt-4.1 | rules | 35 | 0.74 | 0.74 [0.60, 0.87] | 0.69 | 0.73 | – | – | – | 0 |  |
| gpt-4.1 | procedure | 35 | 0.69 | 0.69 [0.56, 0.80] | 0.62 | 0.65 | – | – | – | 0 |  |
| gpt-4.1 | procedure_vote5 | 35 | 0.69 | 0.69 [0.56, 0.80] | 0.62 | 0.65 | – | – | – | 0 |  |
| gpt-4.1 | concepts | 35 | 0.77 | 0.77 [0.63, 0.90] | 0.73 | 0.76 | – | – | – | 0 |  |
| deepseek-v4-pro | baseline | 35 | 0.80 | 0.80 [0.67, 0.92] | 0.76 | 0.79 | – | – | – | 0 | 0.495 |
| deepseek-v4-pro | rules | 35 | 0.66 | 0.66 [0.49, 0.81] | 0.61 | 0.71 | – | – | – | 6 |  |
| deepseek-v4-pro | procedure | 35 | 0.69 | 0.69 [0.52, 0.82] | 0.62 | 0.71 | – | – | – | 3 |  |
| deepseek-v4-pro | concepts | 35 | 0.74 | 0.74 [0.58, 0.88] | 0.70 | 0.78 | – | – | – | 4 |  |
| deepseek-v4-flash | baseline | 35 | 0.74 | 0.74 [0.60, 0.87] | 0.69 | 0.73 | – | – | – | 1 | 0.420 |
| deepseek-v4-flash | rules | 35 | 0.74 | 0.74 [0.58, 0.89] | 0.69 | 0.74 | – | – | – | 0 |  |
| deepseek-v4-flash | procedure | 35 | 0.54 | 0.54 [0.37, 0.72] | 0.49 | 0.62 | – | – | – | 9 |  |
| deepseek-v4-flash | procedure_vote5 | 35 | 0.71 | 0.71 [0.56, 0.86] | 0.65 | 0.73 | – | – | – | 2 |  |
| deepseek-v4-flash | concepts | 35 | 0.83 | 0.83 [0.70, 0.94] | 0.80 | 0.85 | – | – | – | 2 |  |
| qwen3-32b | baseline | 35 | 0.00 | 0.00 [0.00, 0.00] | – | 0.00 | – | – | – | 35 | 0.434 |
| qwen3-32b | rules | 35 | 0.00 | 0.00 [0.00, 0.00] | – | 0.00 | – | – | – | 35 |  |
| qwen3-32b | procedure | 35 | 0.00 | 0.00 [0.00, 0.00] | – | 0.00 | – | – | – | 35 |  |
| qwen3-32b | procedure_vote5 | 35 | 0.49 | 0.49 [0.34, 0.64] | 0.42 | 0.53 | – | – | – | 9 |  |
| qwen3-32b | concepts | 35 | 0.00 | 0.00 [0.00, 0.00] | – | 0.00 | – | – | – | 35 |  |
| qwen3-32b-r | baseline | 35 | 0.54 | 0.54 [0.41, 0.69] | 0.47 | 0.54 | – | – | – | 5 | 0.505 |
| qwen3-32b-r | rules | 35 | 0.74 | 0.74 [0.59, 0.88] | 0.69 | 0.75 | – | – | – | 1 |  |
| qwen3-32b-r | procedure | 35 | 0.60 | 0.60 [0.46, 0.74] | 0.52 | 0.58 | – | – | – | 2 |  |
| qwen3-32b-r | procedure_vote5 | 35 | 0.71 | 0.71 [0.57, 0.86] | 0.65 | 0.71 | – | – | – | 0 |  |
| qwen3-32b-r | concepts | 35 | 0.60 | 0.60 [0.45, 0.74] | 0.55 | 0.63 | – | – | – | 6 |  |
| qwen3.5-9b | baseline | 35 | 0.66 | 0.66 [0.51, 0.81] | 0.58 | 0.64 | – | – | – | 0 | 0.505 |
| qwen3.5-9b | rules | 35 | 0.69 | 0.69 [0.52, 0.84] | 0.61 | 0.68 | – | – | – | 0 |  |
| qwen3.5-9b | procedure | 35 | 0.69 | 0.69 [0.52, 0.83] | 0.61 | 0.68 | – | – | – | 0 |  |
| qwen3.5-9b | procedure_vote5 | 35 | 0.74 | 0.74 [0.62, 0.84] | 0.70 | 0.70 | – | – | – | 0 |  |
| qwen3.5-9b | concepts | 35 | 0.66 | 0.66 [0.48, 0.82] | 0.57 | 0.66 | – | – | – | 0 |  |
| qwen3.5-9b-r | baseline | 35 | 0.63 | 0.63 [0.47, 0.78] | 0.59 | 0.69 | – | – | – | 8 | 0.512 |
| qwen3.5-9b-r | rules | 13 | 0.46 | 0.53 [0.23, 0.79] | 0.43 | 0.54 | – | – | – | 4 |  |
| qwen3.5-9b-r | procedure | missing |  |  |  |  |  |  |  |  |  |
| qwen3.5-9b-r | procedure_vote5 | 4 | 0.75 | 0.83 [0.25, 1.00] | 0.73 | 0.53 | – | – | – | 0 |  |
| qwen3.5-9b-r | concepts | 35 | 0.60 | 0.60 [0.44, 0.75] | 0.55 | 0.67 | – | – | – | 8 |  |
| gpt-6.2-sol | baseline | 35 | 0.83 | 0.83 [0.69, 0.95] | 0.79 | 0.83 | – | – | – | 0 |  |
| gpt-6.2-sol | rules | 35 | 0.80 | 0.80 [0.65, 0.93] | 0.75 | 0.80 | – | – | – | 0 |  |
| gpt-6.2-sol | procedure | 35 | 0.71 | 0.71 [0.56, 0.86] | 0.64 | 0.71 | – | – | – | 0 |  |
| gpt-6.2-sol | concepts | 35 | 0.80 | 0.80 [0.66, 0.92] | 0.75 | 0.79 | – | – | – | 0 |  |
| gpt-oss-120b | baseline | 35 | 0.71 | 0.71 [0.58, 0.85] | 0.66 | 0.69 | – | – | – | 0 |  |
| gpt-oss-120b | rules | 35 | 0.74 | 0.74 [0.59, 0.88] | 0.69 | 0.74 | – | – | – | 0 |  |
| gpt-oss-120b | procedure | 35 | 0.71 | 0.71 [0.56, 0.85] | 0.66 | 0.70 | – | – | – | 0 |  |
| gpt-oss-120b | procedure_vote5 | 35 | 0.63 | 0.63 [0.44, 0.79] | 0.54 | 0.63 | – | – | – | 0 |  |
| gpt-oss-120b | concepts | 35 | 0.63 | 0.63 [0.48, 0.79] | 0.55 | 0.61 | – | – | – | 0 |  |
| gpt-6-luna | baseline | 35 | 0.77 | 0.77 [0.63, 0.90] | 0.73 | 0.76 | – | – | – | 0 |  |
| gpt-6-luna | rules | 35 | 0.74 | 0.74 [0.59, 0.87] | 0.68 | 0.74 | – | – | – | 0 |  |
| gpt-6-luna | procedure | 35 | 0.63 | 0.63 [0.46, 0.77] | 0.54 | 0.62 | – | – | – | 0 |  |
| gpt-6-luna | procedure_vote5 | 35 | 0.66 | 0.66 [0.49, 0.80] | 0.57 | 0.65 | – | – | – | 0 |  |
| gpt-6-luna | concepts | 35 | 0.80 | 0.80 [0.67, 0.92] | 0.76 | 0.79 | – | – | – | 0 |  |
| claude-haiku-5.5 | baseline | 35 | 0.34 | 0.34 [0.19, 0.49] | 0.40 | 0.47 | – | – | – | 22 |  |
| claude-haiku-5.5 | rules | 35 | 0.17 | 0.17 [0.05, 0.31] | 0.28 | 0.27 | – | – | – | 29 |  |
| claude-haiku-5.5 | procedure | 30 | 0.20 | 0.23 [0.07, 0.39] | 0.21 | 0.32 | – | – | – | 20 |  |
| claude-haiku-5.5 | procedure_vote5 | 32 | 0.31 | 0.35 [0.23, 0.49] | 0.38 | 0.43 | – | – | – | 21 |  |
| claude-haiku-5.5 | concepts | 35 | 0.11 | 0.11 [0.02, 0.24] | 0.22 | 0.19 | – | – | – | 31 |  |
| **cheap_panel** (5 models, majority) | baseline | 35 | 0.74 | 0.74 | 0.69 | 0.74 | – | – | – | 1 |  |
| **cheap_panel** (5 models, majority) | rules | 35 | 0.74 | 0.74 | 0.69 | 0.74 | – | – | – | 0 |  |
| **cheap_panel** (5 models, majority) | procedure | 30 | 0.63 | 0.67 | 0.55 | 0.67 | – | – | – | 2 |  |
| **cheap_panel** (5 models, majority) | procedure_vote5 | 32 | 0.62 | 0.65 | 0.54 | 0.65 | – | – | – | 2 |  |

Constant baselines (accuracy): majority_class=0.20 (balanced accuracy of any constant = 0.20, MCC = 0).

## Paired condition effect vs each model's own baseline (strict parse; only models with a complete run of both)

Mean over models of (condition - baseline). MCC undefined (constant answers) is treated as 0 here. Strict = paper-faithful; invalid (e.g. a ```json fence) counts as wrong.

| condition | task | models | base bal. acc | cond. bal. acc | Δ bal. acc | Δ MCC | Δ TPR | Δ TNR | Δ pred.-pos. | Δ invalid |
|---|---|---|---|---|---|---|---|---|---|---|
| rules | task1 | 10 | 0.38 | 0.57 | +0.20 | +0.46 | -0.15 | +0.55 | -0.42 | +0.2 |
| rules | task2 | 10 | 0.41 | 0.51 | +0.09 | +0.22 | +0.23 | -0.04 | +0.14 | +0.0 |
| rules | task3 | 10 | 0.61 | 0.60 | -0.01 | -0.00 | – | – | – | +0.8 |
| procedure | task1 | 9 | 0.39 | 0.44 | +0.06 | +0.10 | -0.67 | +0.78 | -0.72 | +0.0 |
| procedure | task2 | 9 | 0.45 | 0.48 | +0.03 | +0.14 | +0.73 | -0.67 | +0.66 | +0.9 |
| procedure | task3 | 9 | 0.64 | 0.58 | -0.06 | -0.07 | – | – | – | +0.9 |
| procedure_vote5 | task1 | 7 | 0.36 | 0.54 | +0.18 | +0.15 | -0.43 | +0.79 | -0.54 | -0.9 |
| procedure_vote5 | task2 | 7 | 0.42 | 0.45 | +0.03 | -0.04 | +0.80 | -0.74 | +0.80 | -1.0 |
| procedure_vote5 | task3 | 7 | 0.59 | 0.66 | +0.07 | +0.05 | – | – | – | -4.3 |
| concepts | task3 | 11 | 0.61 | 0.59 | -0.02 | -0.01 | – | – | – | +1.4 |

## Paired condition effect vs each model's own baseline (lenient parse; only models with a complete run of both)

Mean over models of (condition - baseline). MCC undefined (constant answers) is treated as 0 here. Lenient re-scores the SAME stored answers, accepting a ```json fence; secondary.

| condition | task | models | base bal. acc | cond. bal. acc | Δ bal. acc | Δ MCC | Δ TPR | Δ TNR | Δ pred.-pos. | Δ invalid |
|---|---|---|---|---|---|---|---|---|---|---|
| rules | task1 | 10 | 0.50 | 0.72 | +0.23 | +0.50 | -0.25 | +0.70 | -0.50 | +0.1 |
| rules | task2 | 10 | 0.50 | 0.61 | +0.10 | +0.27 | +0.23 | -0.02 | +0.14 | +0.0 |
| rules | task3 | 10 | 0.73 | 0.74 | +0.01 | +0.01 | – | – | – | +0.7 |
| procedure | task1 | 9 | 0.50 | 0.50 | +0.00 | +0.06 | -0.78 | +0.78 | -0.78 | +0.2 |
| procedure | task2 | 9 | 0.50 | 0.57 | +0.06 | +0.15 | +0.86 | -0.73 | +0.80 | +0.1 |
| procedure | task3 | 9 | 0.72 | 0.68 | -0.04 | -0.06 | – | – | – | +0.3 |
| procedure_vote5 | task1 | 7 | 0.50 | 0.54 | +0.04 | +0.08 | -0.71 | +0.79 | -0.75 | +0.0 |
| procedure_vote5 | task2 | 7 | 0.50 | 0.49 | -0.01 | -0.05 | +0.84 | -0.86 | +0.85 | +0.0 |
| procedure_vote5 | task3 | 7 | 0.70 | 0.69 | -0.00 | -0.01 | – | – | – | +0.0 |
| concepts | task3 | 11 | 0.72 | 0.72 | +0.00 | +0.00 | – | – | – | +0.4 |


## Pooled paired comparison vs each model's own baseline (descriptive; models share examples)

| condition | task | models | pairs | only baseline correct | only condition correct | net | exact McNemar p |
|---|---|---|---|---|---|---|---|
| concepts | task3 | 11 | 385 | 33 | 26 | -7 | 0.435 |
| procedure_vote5 | task1 | 8 | 32 | 8 | 15 | +7 | 0.21 |
| procedure_vote5 | task2 | 8 | 96 | 27 | 41 | +14 | 0.114 |
| procedure_vote5 | task3 | 9 | 281 | 39 | 56 | +17 | 0.1 |
| procedure | task1 | 10 | 40 | 13 | 18 | +5 | 0.473 |
| procedure | task2 | 10 | 120 | 30 | 49 | +19 | 0.0422 |
| procedure | task3 | 10 | 345 | 59 | 38 | -21 | 0.0417 |
| rules | task1 | 10 | 40 | 4 | 12 | +8 | 0.0768 |
| rules | task2 | 11 | 122 | 6 | 20 | +14 | 0.00936 |
| rules | task3 | 11 | 363 | 38 | 34 | -4 | 0.724 |

## Cost (OpenRouter-reported, USD)

| model | baseline | rules | procedure | procedure_vote5 | concepts | total |
|---|---|---|---|---|---|---|
| gpt-5.5 | 0.245 |  |  |  |  | 0.245 |
| gpt-4.1 | 0.101 | 0.124 | 0.300 | 0.765 | 0.090 | 1.381 |
| deepseek-v4-pro | 0.219 | 0.332 | 0.910 |  | 0.230 | 1.691 |
| deepseek-v4-flash | 0.004 | 0.004 | 0.011 | 0.020 | 0.003 | 0.040 |
| qwen3-32b | 0.004 | 0.005 | 0.012 | 0.036 | 0.004 | 0.061 |
| qwen3-32b-r | 0.011 | 0.013 | 0.029 | 0.080 | 0.007 | 0.140 |
| qwen3.5-9b | 0.004 | 0.005 | 0.012 | 0.039 | 0.004 | 0.064 |
| qwen3.5-9b-r | 0.030 | 0.010 | missing | 0.018 | 0.024 | 0.083 |
| gpt-6.2-sol | 0.109 | 0.137 | 0.413 |  | 0.096 | 0.755 |
| gpt-oss-120b | 0.005 | 0.007 | 0.020 | 0.051 | 0.004 | 0.088 |
| gpt-6-luna | 0.007 | 0.010 | 0.034 | 0.061 | 0.006 | 0.119 |
| claude-haiku-5.5 | 0.020 | 0.025 | 0.056 | 0.160 | 0.015 | 0.276 |

Total reported spend: $4.941. Unknown costs are listed, never counted as zero.

Incomplete runs: qwen3.5-9b-r|rules (15/51, stop: 3 consecutive examples with API failures; last: gave_up:http_429 (re-run to retry)), qwen3.5-9b-r|procedure_vote5 (4/51, stop: 3 consecutive examples with API failures; last: gave_up:http_429 (re-run to retry)), claude-haiku-5.5|procedure (46/51, stop: cumulative reported cost $0.0559 >= max_cost_usd), claude-haiku-5.5|procedure_vote5 (48/51, stop: cumulative reported cost $0.1602 >= max_cost_usd)
