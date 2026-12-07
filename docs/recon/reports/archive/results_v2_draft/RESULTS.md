# Results on v2_draft (REAL MODELS / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL)

14 examples (Task 1: 4, Task 2: 5, Task 3: 5), labels are LLM-drafted and NOT human-reviewed. n is far too small for significance claims; differences of one example move accuracy by 20-25 points. Published Table 2 numbers are on a different, larger dataset and are shown only for orientation.

Primary = strict JSON parsing (paper-faithful; invalid counted wrong). Secondary = the same stored answers re-scored leniently.

## Accuracy by model and condition (strict)

| model | task | paper acc (their data) | baseline | facts | procedure | procedure+vote5 |
|---|---|---|---|---|---|---|
| gpt-5.5 | task1 | 1.000 | 0.50 (0 inv) | 0.50 (0 inv) | 0.75 (0 inv) | 0.75 (0 inv) |
| gpt-5.5 | task2 | 0.041 | 0.20 (0 inv) | 0.20 (0 inv) | 0.80 (0 inv) | 0.80 (0 inv) |
| gpt-5.5 | task3 | 0.522 | 0.80 (0 inv) | 0.80 (0 inv) | 1.00 (0 inv) | 1.00 (0 inv) |
| gpt-4.1 | task1 | 1.000 | 0.50 (0 inv) | 0.50 (0 inv) | 0.50 (0 inv) | 0.50 (0 inv) |
| gpt-4.1 | task2 | 0.061 | 0.20 (0 inv) | 0.20 (0 inv) | 0.80 (0 inv) | 0.80 (0 inv) |
| gpt-4.1 | task3 | 0.478 | 0.80 (0 inv) | 0.80 (0 inv) | 1.00 (0 inv) | 1.00 (0 inv) |
| deepseek-v4-pro | task1 | 0.971 | 0.50 (0 inv) | 0.50 (0 inv) | 0.50 (1 inv) | 0.50 (0 inv) |
| deepseek-v4-pro | task2 | 0.058 | 0.20 (0 inv) | 0.20 (0 inv) | 0.80 (0 inv) | 0.80 (0 inv) |
| deepseek-v4-pro | task3 | 0.495 | 0.80 (0 inv) | 0.80 (0 inv) | 1.00 (0 inv) | 1.00 (0 inv) |
| deepseek-v4-flash | task1 | 1.000 | 0.00 (2 inv) | 0.25 (1 inv) | 0.00 (4 inv) | 0.50 (0 inv) |
| deepseek-v4-flash | task2 | 0.065 | 0.20 (0 inv) | 0.20 (0 inv) | 0.20 (4 inv) | 0.40 (1 inv) |
| deepseek-v4-flash | task3 | 0.420 | 0.80 (0 inv) | 0.80 (0 inv) | 1.00 (0 inv) | 1.00 (0 inv) |
| qwen3-32b | task1 | 1.000 | 0.00 (4 inv) | 0.00 (4 inv) | 0.00 (4 inv) | 0.75 (1 inv) |
| qwen3-32b | task2 | 0.058 | 0.00 (5 inv) | 0.00 (5 inv) | 0.40 (3 inv) | 0.80 (0 inv) |
| qwen3-32b | task3 | 0.434 | 0.00 (5 inv) | 0.00 (5 inv) | 0.00 (5 inv) | 0.60 (2 inv) |
| qwen3-32b-r | task1 | 0.971 | 0.50 (0 inv) | 0.25 (0 inv) | 0.25 (0 inv) | 0.25 (0 inv) |
| qwen3-32b-r | task2 | 0.245 | 0.00 (1 inv) | 0.00 (0 inv) | 0.80 (0 inv) | 0.80 (0 inv) |
| qwen3-32b-r | task3 | 0.505 | 0.60 (0 inv) | 0.40 (2 inv) | 1.00 (0 inv) | 1.00 (0 inv) |
| qwen3.5-9b | task1 | 1.000 | 0.50 (0 inv) | 0.50 (0 inv) | 0.75 (0 inv) | 0.75 (0 inv) |
| qwen3.5-9b | task2 | 0.041 | 0.20 (0 inv) | 0.20 (0 inv) | 0.60 (0 inv) | 0.60 (0 inv) |
| qwen3.5-9b | task3 | 0.505 | 0.80 (0 inv) | 0.80 (0 inv) | 1.00 (0 inv) | 1.00 (0 inv) |
| qwen3.5-9b-r | task1 | 0.971 | 0.50 (1 inv) | 0.50 (1 inv) | 0.00 (4 inv) | 0.00 (3 inv) |
| qwen3.5-9b-r | task2 | 0.095 | 0.20 (0 inv) | 0.20 (0 inv) | 0.40 (0 inv) | 0.20 (0 inv) |
| qwen3.5-9b-r | task3 | 0.512 | 0.80 (0 inv) | 0.80 (0 inv) | 0.80 (1 inv) | 1.00 (0 inv) |

## Accuracy by model and condition (lenient)

| model | task | paper acc (their data) | baseline | facts | procedure | procedure+vote5 |
|---|---|---|---|---|---|---|
| gpt-5.5 | task1 | 1.000 | 0.50 (0 inv) | 0.50 (0 inv) | 0.75 (0 inv) | 0.75 (0 inv) |
| gpt-5.5 | task2 | 0.041 | 0.20 (0 inv) | 0.20 (0 inv) | 0.80 (0 inv) | 0.80 (0 inv) |
| gpt-5.5 | task3 | 0.522 | 0.80 (0 inv) | 0.80 (0 inv) | 1.00 (0 inv) | 1.00 (0 inv) |
| gpt-4.1 | task1 | 1.000 | 0.50 (0 inv) | 0.50 (0 inv) | 0.50 (0 inv) | 0.50 (0 inv) |
| gpt-4.1 | task2 | 0.061 | 0.20 (0 inv) | 0.20 (0 inv) | 0.80 (0 inv) | 0.80 (0 inv) |
| gpt-4.1 | task3 | 0.478 | 0.80 (0 inv) | 0.80 (0 inv) | 1.00 (0 inv) | 1.00 (0 inv) |
| deepseek-v4-pro | task1 | 0.971 | 0.50 (0 inv) | 0.50 (0 inv) | 0.50 (1 inv) | 0.50 (0 inv) |
| deepseek-v4-pro | task2 | 0.058 | 0.20 (0 inv) | 0.20 (0 inv) | 0.80 (0 inv) | 0.80 (0 inv) |
| deepseek-v4-pro | task3 | 0.495 | 0.80 (0 inv) | 0.80 (0 inv) | 1.00 (0 inv) | 1.00 (0 inv) |
| deepseek-v4-flash | task1 | 1.000 | 0.50 (0 inv) | 0.50 (0 inv) | 0.50 (0 inv) | 0.50 (0 inv) |
| deepseek-v4-flash | task2 | 0.065 | 0.20 (0 inv) | 0.20 (0 inv) | 0.60 (0 inv) | 0.40 (0 inv) |
| deepseek-v4-flash | task3 | 0.420 | 0.80 (0 inv) | 0.80 (0 inv) | 1.00 (0 inv) | 1.00 (0 inv) |
| qwen3-32b | task1 | 1.000 | 0.50 (0 inv) | 0.50 (0 inv) | 0.75 (0 inv) | 0.75 (0 inv) |
| qwen3-32b | task2 | 0.058 | 0.20 (0 inv) | 0.20 (0 inv) | 0.80 (0 inv) | 0.80 (0 inv) |
| qwen3-32b | task3 | 0.434 | 0.80 (0 inv) | 0.80 (0 inv) | 0.80 (0 inv) | 0.80 (0 inv) |
| qwen3-32b-r | task1 | 0.971 | 0.50 (0 inv) | 0.25 (0 inv) | 0.25 (0 inv) | 0.25 (0 inv) |
| qwen3-32b-r | task2 | 0.245 | 0.00 (0 inv) | 0.00 (0 inv) | 0.80 (0 inv) | 0.80 (0 inv) |
| qwen3-32b-r | task3 | 0.505 | 0.60 (0 inv) | 0.80 (0 inv) | 1.00 (0 inv) | 1.00 (0 inv) |
| qwen3.5-9b | task1 | 1.000 | 0.50 (0 inv) | 0.50 (0 inv) | 0.75 (0 inv) | 0.75 (0 inv) |
| qwen3.5-9b | task2 | 0.041 | 0.20 (0 inv) | 0.20 (0 inv) | 0.60 (0 inv) | 0.60 (0 inv) |
| qwen3.5-9b | task3 | 0.505 | 0.80 (0 inv) | 0.80 (0 inv) | 1.00 (0 inv) | 1.00 (0 inv) |
| qwen3.5-9b-r | task1 | 0.971 | 0.50 (1 inv) | 0.50 (1 inv) | 0.00 (4 inv) | 0.00 (3 inv) |
| qwen3.5-9b-r | task2 | 0.095 | 0.20 (0 inv) | 0.20 (0 inv) | 0.40 (0 inv) | 0.20 (0 inv) |
| qwen3.5-9b-r | task3 | 0.512 | 0.80 (0 inv) | 0.80 (0 inv) | 0.80 (1 inv) | 1.00 (0 inv) |

## Macro-F1 (declared labels) and explanation quality, strict

| model | condition | T1 F1 | T2 F1 | T3 F1 | T3 ROUGE-L gated | unsupported-claim rate T1/T2/T3 | cost USD |
|---|---|---|---|---|---|---|---|
| gpt-5.5 | baseline | 0.333 | 0.167 | 0.733 | 0.231 | 0.000/0.000/0.000 | 0.1166 |
| gpt-5.5 | facts | 0.333 | 0.167 | 0.733 | 0.231 | 0.000/0.000/0.000 | 0.1078 |
| gpt-5.5 | procedure | 0.733 | 0.762 | 1.000 | 0.258 | 0.000/0.000/0.000 | 0.5710 |
| gpt-5.5 | procedure_vote5 | 0.733 | 0.762 | 1.000 | 0.238 | 0.000/0.000/0.000 | 1.2045 |
| gpt-4.1 | baseline | 0.333 | 0.167 | 0.733 | 0.229 | 0.000/0.000/0.000 | 0.0220 |
| gpt-4.1 | facts | 0.333 | 0.167 | 0.733 | 0.217 | 0.000/0.000/0.000 | 0.0227 |
| gpt-4.1 | procedure | 0.333 | 0.444 | 1.000 | 0.259 | 0.000/0.000/0.000 | 0.0811 |
| gpt-4.1 | procedure_vote5 | 0.333 | 0.444 | 1.000 | 0.247 | 0.000/0.000/0.000 | 0.2216 |
| deepseek-v4-pro | baseline | 0.333 | 0.167 | 0.733 | 0.276 | 0.000/0.200/0.000 | 0.0390 |
| deepseek-v4-pro | facts | 0.333 | 0.167 | 0.733 | 0.292 | 0.000/0.000/0.000 | 0.0310 |
| deepseek-v4-pro | procedure | 0.583 | 0.762 | 1.000 | 0.275 | 0.000/0.000/0.000 | 0.2189 |
| deepseek-v4-pro | procedure_vote5 | 0.500 | 0.444 | 1.000 | 0.248 | 0.000/0.000/0.000 | 0.5565 |
| deepseek-v4-flash | baseline | 0.000 | 0.167 | 0.733 | 0.235 | 0.000/0.000/0.000 | 0.0007 |
| deepseek-v4-flash | facts | 0.200 | 0.167 | 0.733 | 0.223 | 0.000/0.200/0.000 | 0.0005 |
| deepseek-v4-flash | procedure | 0.000 | 0.200 | 1.000 | 0.263 | –/0.000/0.000 | 0.0028 |
| deepseek-v4-flash | procedure_vote5 | 0.500 | 0.286 | 1.000 | 0.283 | 0.000/0.000/0.000 | 0.0051 |
| qwen3-32b | baseline | 0.000 | 0.000 | 0.000 | 0.000 | –/–/– | 0.0009 |
| qwen3-32b | facts | 0.000 | 0.000 | 0.000 | 0.000 | –/–/– | 0.0009 |
| qwen3-32b | procedure | 0.000 | 0.333 | 0.000 | 0.000 | –/0.000/– | 0.0031 |
| qwen3-32b | procedure_vote5 | 0.833 | 0.444 | 0.600 | 0.139 | 0.000/0.000/0.000 | 0.0088 |
| qwen3-32b-r | baseline | 0.333 | 0.000 | 0.533 | 0.156 | 0.250/0.500/0.000 | 0.0032 |
| qwen3-32b-r | facts | 0.200 | 0.000 | 0.333 | 0.114 | 0.000/0.400/0.000 | 0.0031 |
| qwen3-32b-r | procedure | 0.200 | 0.444 | 1.000 | 0.196 | 0.250/0.200/0.000 | 0.0099 |
| qwen3-32b-r | procedure_vote5 | 0.200 | 0.444 | 1.000 | 0.236 | 0.000/0.000/0.200 | 0.0189 |
| qwen3.5-9b | baseline | 0.333 | 0.167 | 0.733 | 0.195 | 0.000/0.000/0.000 | 0.0009 |
| qwen3.5-9b | facts | 0.333 | 0.167 | 0.733 | 0.195 | 0.000/0.000/0.000 | 0.0010 |
| qwen3.5-9b | procedure | 0.733 | 0.375 | 1.000 | 0.240 | 0.000/0.000/0.000 | 0.0036 |
| qwen3.5-9b | procedure_vote5 | 0.733 | 0.375 | 1.000 | 0.240 | 0.000/0.000/0.000 | 0.0101 |
| qwen3.5-9b-r | baseline | 0.400 | 0.167 | 0.733 | 0.212 | 0.000/0.000/0.000 | 0.0116 |
| qwen3.5-9b-r | facts | 0.400 | 0.167 | 0.733 | 0.208 | 0.333/0.200/0.000 | 0.0119 |
| qwen3.5-9b-r | procedure | 0.000 | 0.286 | 0.800 | 0.185 | –/0.000/0.000 | 0.0350 |
| qwen3.5-9b-r | procedure_vote5 | 0.000 | 0.167 | 1.000 | 0.209 | 0.000/0.000/0.000 | 0.0945 |

## Pooled paired comparison vs each model's own baseline (all models summed; descriptive)

| condition | parse | task | pairs | only baseline correct | only condition correct | net | exact McNemar p |
|---|---|---|---|---|---|---|---|
| facts | lenient | task1 | 32 | 1 | 0 | -1 | 1 |
| facts | lenient | task2 | 40 | 0 | 0 | +0 | 1 |
| facts | lenient | task3 | 40 | 0 | 1 | +1 | 1 |
| facts | strict | task1 | 32 | 1 | 1 | +0 | 1 |
| facts | strict | task2 | 40 | 0 | 0 | +0 | 1 |
| facts | strict | task3 | 40 | 1 | 0 | -1 | 1 |
| procedure_vote5 | lenient | task1 | 32 | 10 | 10 | +0 | 1 |
| procedure_vote5 | lenient | task2 | 40 | 6 | 25 | +19 | 0.000878 |
| procedure_vote5 | lenient | task3 | 40 | 1 | 9 | +8 | 0.0215 |
| procedure_vote5 | strict | task1 | 32 | 9 | 13 | +4 | 0.523 |
| procedure_vote5 | strict | task2 | 40 | 5 | 25 | +20 | 0.000325 |
| procedure_vote5 | strict | task3 | 40 | 0 | 11 | +11 | 0.000977 |
| procedure | lenient | task1 | 32 | 9 | 9 | +0 | 1 |
| procedure | lenient | task2 | 40 | 5 | 26 | +21 | 0.000192 |
| procedure | lenient | task3 | 40 | 2 | 9 | +7 | 0.0654 |
| procedure | strict | task1 | 32 | 8 | 7 | -1 | 1 |
| procedure | strict | task2 | 40 | 4 | 22 | +18 | 0.000534 |
| procedure | strict | task3 | 40 | 1 | 8 | +7 | 0.0391 |

Constant baselines on this data (strict): task1: constant_true=0.50, constant_false=0.50; task2: constant_true=0.80, constant_false=0.20; task3: majority_class=0.20
