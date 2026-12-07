# TNS-AuditGraph 11-Model Ablation Results on dev50 (REAL MODELS / UNREVIEWED DEVELOPMENT DATA)

Planned models (11): `deepseek-v4-flash`, `qwen3.5-9b`, `qwen3-32b`, `qwen3-32b-r`, `gpt-oss-120b`, `gpt-6-luna`, `gpt-oss-20b`, `gemma-4-26b`, `llama-4-scout`, `mistral-small-2603`, `nemotron-3-super-120b`.
Fully paired models across all 5 core primary conditions (`baseline`, `rules`, `graph_facts`, `graph_hierarchy`, `audit_graph`): **11/11** (`deepseek-v4-flash`, `qwen3.5-9b`, `qwen3-32b`, `qwen3-32b-r`, `gpt-oss-120b`, `gpt-6-luna`, `gpt-oss-20b`, `gemma-4-26b`, `llama-4-scout`, `mistral-small-2603`, `nemotron-3-super-120b`).
Dataset: `data/versions/dev50` (51 UNREVIEWED LLM-drafted examples: T1=4 [2/2], T2=12 [7 pos / 5 matched controls], T3=35 [7/class]).
Primary conditions (C0–C3) use ONLY task-visible inputs. Evidence-augmented **E-C3 (`audit_graph_ext`)** is isolated in its own separate table below.

## Strictly Paired 11-Model Ablation Ladder (Lenient Parsing (isolates reasoning from JSON fences))

| condition | task | models | acc | bal. acc | MCC | TPR | TNR | ROC-AUC | PR-AUC | unsup. claim | ROUGE-L g |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `baseline` | task1 | 11 | 0.477 | 0.477 | 0.000 | 0.955 | 0.000 | – | – | 0.071 | 0.096 |
| `baseline` | task2 | 11 | 0.432 | 0.508 | 0.092 | 0.052 | 0.964 | – | – | 0.071 | 0.070 |
| `baseline` | task3 | 11 | 0.683 | 0.683 | 0.620 | – | – | – | – | 0.000 | 0.135 |
| `rules` | task1 | 11 | 0.636 | 0.636 | 0.479 | 0.636 | 0.636 | – | – | 0.000 | 0.147 |
| `rules` | task2 | 11 | 0.523 | 0.578 | 0.238 | 0.247 | 0.909 | – | – | 0.024 | 0.095 |
| `rules` | task3 | 11 | 0.735 | 0.735 | 0.680 | – | – | – | – | 0.004 | 0.133 |
| `graph_facts` | task1 | 10 | 0.550 | 0.550 | 0.261 | 0.750 | 0.350 | – | – | 0.000 | 0.117 |
| `graph_facts` | task2 | 11 | 0.538 | 0.587 | 0.233 | 0.247 | 0.927 | – | – | 0.049 | 0.099 |
| `graph_facts` | task3 | 11 | 0.716 | 0.719 | 0.653 | – | – | – | – | 0.018 | 0.127 |
| `graph_hierarchy` | task1 | 11 | 0.523 | 0.523 | 0.096 | 0.227 | 0.818 | 0.568 | 0.644 | 0.000 | 0.125 |
| `graph_hierarchy` | task2 | 11 | 0.523 | 0.575 | 0.264 | 0.260 | 0.891 | 0.570 | 0.656 | 0.024 | 0.100 |
| `graph_hierarchy` | task3 | 11 | 0.724 | 0.724 | 0.665 | – | – | – | – | 0.004 | 0.154 |
| `audit_graph` | task1 | 11 | 0.477 | 0.477 | 0.059 | 0.136 | 0.818 | 0.688 | 0.750 | 0.048 | 0.116 |
| `audit_graph` | task2 | 11 | 0.508 | 0.573 | 0.257 | 0.182 | 0.964 | 0.520 | 0.650 | 0.012 | 0.098 |
| `audit_graph` | task3 | 11 | 0.725 | 0.725 | 0.665 | – | – | – | – | 0.000 | 0.150 |

## Strictly Paired 11-Model Ablation Ladder (Strict Parsing (paper-faithful; invalid = wrong))

| condition | task | models | acc | bal. acc | MCC | TPR | TNR | ROC-AUC | PR-AUC | unsup. claim | ROUGE-L g |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `baseline` | task1 | 11 | 0.227 | 0.227 | -0.500 | 0.455 | 0.000 | – | – | 0.071 | 0.048 |
| `baseline` | task2 | 11 | 0.265 | 0.313 | 0.076 | 0.026 | 0.600 | – | – | 0.071 | 0.043 |
| `baseline` | task3 | 11 | 0.405 | 0.405 | 0.584 | – | – | – | – | 0.000 | 0.080 |
| `rules` | task1 | 11 | 0.341 | 0.341 | 0.611 | 0.273 | 0.409 | – | – | 0.000 | 0.082 |
| `rules` | task2 | 11 | 0.333 | 0.366 | 0.285 | 0.169 | 0.564 | – | – | 0.024 | 0.064 |
| `rules` | task3 | 11 | 0.413 | 0.413 | 0.608 | – | – | – | – | 0.004 | 0.075 |
| `graph_facts` | task1 | 10 | 0.250 | 0.250 | 0.098 | 0.300 | 0.200 | – | – | 0.000 | 0.054 |
| `graph_facts` | task2 | 11 | 0.295 | 0.319 | 0.212 | 0.130 | 0.509 | – | – | 0.049 | 0.057 |
| `graph_facts` | task3 | 11 | 0.394 | 0.397 | 0.581 | – | – | – | – | 0.018 | 0.068 |
| `graph_hierarchy` | task1 | 11 | 0.318 | 0.318 | 0.000 | 0.091 | 0.545 | 0.536 | 0.631 | 0.000 | 0.078 |
| `graph_hierarchy` | task2 | 11 | 0.341 | 0.373 | 0.291 | 0.182 | 0.564 | 0.637 | 0.693 | 0.024 | 0.065 |
| `graph_hierarchy` | task3 | 11 | 0.470 | 0.470 | 0.680 | – | – | – | – | 0.004 | 0.100 |
| `audit_graph` | task1 | 11 | 0.318 | 0.318 | 0.088 | 0.091 | 0.545 | 0.607 | 0.679 | 0.048 | 0.074 |
| `audit_graph` | task2 | 11 | 0.318 | 0.358 | 0.205 | 0.117 | 0.600 | 0.516 | 0.655 | 0.012 | 0.063 |
| `audit_graph` | task3 | 11 | 0.457 | 0.457 | 0.656 | – | – | – | – | 0.000 | 0.093 |

## Per-Model Primary Comparison (Lenient Parsing)

### task1

| model | condition | n | acc | bal. acc | MCC | TPR | TNR | ROC-AUC | unsup. | strict inv |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| deepseek-v4-flash | `baseline` | 4 | 0.50 | 0.50 | – | 1.00 | 0.00 | – | 0.00 | 2 |
| deepseek-v4-flash | `rules` | 4 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | – | – | 4 |
| deepseek-v4-flash | `procedure` | 4 | 0.50 | 0.50 | 0.00 | 0.50 | 0.50 | – | 0.00 | 2 |
| deepseek-v4-flash | `graph_facts` | 4 | 0.25 | 0.25 | -0.58 | 0.50 | 0.00 | – | 0.00 | 2 |
| deepseek-v4-flash | `graph_hierarchy` | 4 | 0.50 | 0.50 | – | 0.00 | 1.00 | 0.75 | 0.00 | 0 |
| deepseek-v4-flash | `audit_graph` | 4 | 0.50 | 0.50 | – | 0.00 | 1.00 | 0.75 | 0.00 | 0 |
| qwen3.5-9b | `baseline` | 4 | 0.50 | 0.50 | – | 1.00 | 0.00 | – | 0.00 | 0 |
| qwen3.5-9b | `rules` | 4 | 0.50 | 0.50 | – | 1.00 | 0.00 | – | 0.00 | 0 |
| qwen3.5-9b | `procedure` | 4 | 0.75 | 0.75 | 0.58 | 0.50 | 1.00 | – | 0.00 | 0 |
| qwen3.5-9b | `graph_hierarchy` | 4 | 0.50 | 0.50 | – | 0.00 | 1.00 | 0.75 | 0.00 | 0 |
| qwen3.5-9b | `audit_graph` | 4 | 0.50 | 0.50 | – | 0.00 | 1.00 | 0.38 | 0.00 | 0 |
| qwen3-32b | `baseline` | 4 | 0.50 | 0.50 | – | 1.00 | 0.00 | – | – | 4 |
| qwen3-32b | `rules` | 4 | 0.50 | 0.50 | 0.00 | 0.50 | 0.50 | – | – | 4 |
| qwen3-32b | `procedure` | 4 | 0.75 | 0.75 | 0.58 | 1.00 | 0.50 | – | 0.00 | 2 |
| qwen3-32b | `graph_facts` | 4 | 0.50 | 0.50 | – | 1.00 | 0.00 | – | – | 4 |
| qwen3-32b | `graph_hierarchy` | 4 | 0.50 | 0.50 | – | 0.00 | 1.00 | 0.50 | – | 4 |
| qwen3-32b | `audit_graph` | 4 | 0.50 | 0.50 | – | 0.00 | 1.00 | 1.00 | – | 4 |
| qwen3-32b-r | `baseline` | 4 | 0.50 | 0.50 | – | 1.00 | 0.00 | – | 0.50 | 0 |
| qwen3-32b-r | `rules` | 4 | 0.50 | 0.50 | – | 0.00 | 1.00 | – | 0.00 | 0 |
| qwen3-32b-r | `procedure` | 4 | 0.25 | 0.25 | -0.58 | 0.00 | 0.50 | – | 0.00 | 0 |
| qwen3-32b-r | `graph_facts` | 4 | 0.75 | 0.75 | 0.58 | 0.50 | 1.00 | – | 0.00 | 1 |
| qwen3-32b-r | `graph_hierarchy` | 4 | 0.50 | 0.50 | – | 0.00 | 1.00 | 0.75 | 0.00 | 0 |
| qwen3-32b-r | `audit_graph` | 4 | 0.25 | 0.25 | -0.58 | 0.00 | 0.50 | 0.25 | 0.00 | 0 |
| gpt-oss-120b | `baseline` | 4 | 0.50 | 0.50 | – | 1.00 | 0.00 | – | 0.00 | 0 |
| gpt-oss-120b | `rules` | 4 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | – | 0.00 | 0 |
| gpt-oss-120b | `procedure` | 4 | 0.25 | 0.25 | -0.58 | 0.00 | 0.50 | – | 0.00 | 0 |
| gpt-oss-120b | `graph_facts` | 4 | 0.75 | 0.75 | 0.58 | 1.00 | 0.50 | – | 0.00 | 0 |
| gpt-oss-120b | `graph_hierarchy` | 4 | 0.50 | 0.50 | 0.00 | 0.50 | 0.50 | 0.38 | 0.00 | 0 |
| gpt-oss-120b | `audit_graph` | 4 | 0.75 | 0.75 | 0.58 | 0.50 | 1.00 | 0.62 | 0.00 | 0 |
| gpt-6-luna | `baseline` | 4 | 0.50 | 0.50 | – | 1.00 | 0.00 | – | 0.00 | 0 |
| gpt-6-luna | `rules` | 4 | 0.75 | 0.75 | 0.58 | 0.50 | 1.00 | – | 0.00 | 0 |
| gpt-6-luna | `procedure` | 4 | 0.50 | 0.50 | – | 0.00 | 1.00 | – | 0.00 | 0 |
| gpt-6-luna | `graph_facts` | 4 | 0.50 | 0.50 | 0.00 | 0.50 | 0.50 | – | 0.00 | 0 |
| gpt-6-luna | `graph_hierarchy` | 4 | 0.50 | 0.50 | – | 0.00 | 1.00 | 0.25 | 0.00 | 0 |
| gpt-6-luna | `audit_graph` | 4 | 0.50 | 0.50 | – | 0.00 | 1.00 | 0.75 | 0.00 | 0 |
| gpt-oss-20b | `baseline` | 4 | 0.50 | 0.50 | – | 1.00 | 0.00 | – | 0.00 | 2 |
| gpt-oss-20b | `rules` | 4 | 0.75 | 0.75 | 0.58 | 1.00 | 0.50 | – | 0.00 | 3 |
| gpt-oss-20b | `graph_facts` | 4 | 0.50 | 0.50 | – | 1.00 | 0.00 | – | 0.00 | 3 |
| gpt-oss-20b | `graph_hierarchy` | 4 | 0.25 | 0.25 | -0.58 | 0.00 | 0.50 | 0.38 | 0.00 | 0 |
| gpt-oss-20b | `audit_graph` | 4 | 0.25 | 0.25 | -0.22 | 0.00 | 0.50 | 0.50 | 0.33 | 1 |
| gemma-4-26b | `baseline` | 4 | 0.50 | 0.50 | 0.29 | 1.00 | 0.00 | – | – | 4 |
| gemma-4-26b | `rules` | 4 | 0.50 | 0.50 | 0.45 | 0.50 | 0.50 | – | – | 4 |
| gemma-4-26b | `graph_facts` | 4 | 0.75 | 0.75 | 0.67 | 1.00 | 0.50 | – | – | 4 |
| gemma-4-26b | `graph_hierarchy` | 4 | 0.75 | 0.75 | 0.58 | 0.50 | 1.00 | 0.75 | – | 4 |
| gemma-4-26b | `audit_graph` | 4 | 0.50 | 0.50 | – | 0.00 | 1.00 | 1.00 | – | 4 |
| llama-4-scout | `baseline` | 4 | 0.50 | 0.50 | – | 1.00 | 0.00 | – | – | 4 |
| llama-4-scout | `rules` | 4 | 0.75 | 0.75 | 0.58 | 1.00 | 0.50 | – | – | 4 |
| llama-4-scout | `graph_facts` | 4 | 0.50 | 0.50 | – | 1.00 | 0.00 | – | – | 4 |
| llama-4-scout | `graph_hierarchy` | 4 | 0.25 | 0.25 | -0.58 | 0.50 | 0.00 | 0.25 | – | 4 |
| llama-4-scout | `audit_graph` | 4 | 0.50 | 0.50 | 0.00 | 0.50 | 0.50 | 0.62 | – | 4 |
| mistral-small-2603 | `baseline` | 4 | 0.25 | 0.25 | -0.29 | 0.50 | 0.00 | – | – | 4 |
| mistral-small-2603 | `rules` | 4 | 0.00 | 0.00 | -0.45 | 0.00 | 0.00 | – | – | 4 |
| mistral-small-2603 | `graph_facts` | 4 | 0.25 | 0.25 | 0.00 | 0.00 | 0.50 | – | – | 4 |
| mistral-small-2603 | `graph_hierarchy` | 4 | 0.75 | 0.75 | 0.58 | 0.50 | 1.00 | 1.00 | – | 4 |
| mistral-small-2603 | `audit_graph` | 4 | 0.25 | 0.25 | 0.00 | 0.00 | 0.50 | – | – | 4 |
| nemotron-3-super-120b | `baseline` | 4 | 0.50 | 0.50 | – | 1.00 | 0.00 | – | 0.00 | 0 |
| nemotron-3-super-120b | `rules` | 4 | 0.75 | 0.75 | 0.58 | 0.50 | 1.00 | – | 0.00 | 0 |
| nemotron-3-super-120b | `graph_facts` | 4 | 0.75 | 0.75 | 0.58 | 1.00 | 0.50 | – | 0.00 | 0 |
| nemotron-3-super-120b | `graph_hierarchy` | 4 | 0.75 | 0.75 | 0.58 | 0.50 | 1.00 | 0.50 | 0.00 | 0 |
| nemotron-3-super-120b | `audit_graph` | 4 | 0.75 | 0.75 | 0.58 | 0.50 | 1.00 | 1.00 | 0.00 | 0 |

### task2

| model | condition | n | acc | bal. acc | MCC | TPR | TNR | ROC-AUC | unsup. | strict inv |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| deepseek-v4-flash | `baseline` | 12 | 0.42 | 0.50 | – | 0.00 | 1.00 | – | 0.08 | 0 |
| deepseek-v4-flash | `rules` | 12 | 0.50 | 0.57 | 0.25 | 0.14 | 1.00 | – | 0.00 | 2 |
| deepseek-v4-flash | `procedure` | 12 | 0.50 | 0.46 | -0.10 | 0.71 | 0.20 | – | 0.00 | 11 |
| deepseek-v4-flash | `graph_facts` | 12 | 0.67 | 0.69 | 0.37 | 0.57 | 0.80 | – | 0.00 | 7 |
| deepseek-v4-flash | `graph_hierarchy` | 12 | 0.50 | 0.57 | 0.25 | 0.14 | 1.00 | 0.79 | 0.00 | 1 |
| deepseek-v4-flash | `audit_graph` | 12 | 0.50 | 0.57 | 0.25 | 0.14 | 1.00 | 0.37 | 0.00 | 0 |
| qwen3.5-9b | `baseline` | 12 | 0.42 | 0.50 | – | 0.00 | 1.00 | – | 0.00 | 0 |
| qwen3.5-9b | `rules` | 12 | 0.50 | 0.57 | 0.25 | 0.14 | 1.00 | – | 0.00 | 0 |
| qwen3.5-9b | `procedure` | 12 | 0.58 | 0.53 | 0.08 | 0.86 | 0.20 | – | 0.00 | 0 |
| qwen3.5-9b | `graph_facts` | 2 | 0.50 | 0.50 | – | 0.00 | 1.00 | – | 0.00 | 0 |
| qwen3.5-9b | `graph_hierarchy` | 12 | 0.42 | 0.50 | – | 0.00 | 1.00 | 0.50 | 0.00 | 0 |
| qwen3.5-9b | `audit_graph` | 12 | 0.50 | 0.57 | 0.25 | 0.14 | 1.00 | 0.36 | 0.00 | 0 |
| qwen3-32b | `baseline` | 12 | 0.42 | 0.50 | – | 0.00 | 1.00 | – | – | 12 |
| qwen3-32b | `rules` | 12 | 0.42 | 0.50 | – | 0.00 | 1.00 | – | – | 12 |
| qwen3-32b | `procedure` | 12 | 0.67 | 0.60 | 0.36 | 1.00 | 0.20 | – | 0.00 | 8 |
| qwen3-32b | `graph_facts` | 12 | 0.58 | 0.64 | 0.38 | 0.29 | 1.00 | – | – | 12 |
| qwen3-32b | `graph_hierarchy` | 12 | 0.50 | 0.57 | 0.25 | 0.14 | 1.00 | 0.43 | – | 12 |
| qwen3-32b | `audit_graph` | 12 | 0.58 | 0.64 | 0.38 | 0.29 | 1.00 | 0.50 | – | 12 |
| qwen3-32b-r | `baseline` | 12 | 0.42 | 0.47 | -0.08 | 0.14 | 0.80 | – | 0.17 | 0 |
| qwen3-32b-r | `rules` | 12 | 0.58 | 0.61 | 0.24 | 0.43 | 0.80 | – | 0.00 | 0 |
| qwen3-32b-r | `procedure` | 12 | 0.58 | 0.50 | – | 1.00 | 0.00 | – | 0.17 | 0 |
| qwen3-32b-r | `graph_facts` | 12 | 0.50 | 0.54 | 0.10 | 0.29 | 0.80 | – | 0.09 | 1 |
| qwen3-32b-r | `graph_hierarchy` | 12 | 0.58 | 0.61 | 0.24 | 0.43 | 0.80 | 0.59 | 0.08 | 0 |
| qwen3-32b-r | `audit_graph` | 12 | 0.50 | 0.57 | 0.25 | 0.14 | 1.00 | 0.53 | 0.00 | 0 |
| gpt-oss-120b | `baseline` | 12 | 0.42 | 0.50 | – | 0.00 | 1.00 | – | 0.00 | 0 |
| gpt-oss-120b | `rules` | 12 | 0.67 | 0.71 | 0.49 | 0.43 | 1.00 | – | 0.08 | 0 |
| gpt-oss-120b | `procedure` | 12 | 0.58 | 0.50 | – | 1.00 | 0.00 | – | 0.00 | 0 |
| gpt-oss-120b | `graph_facts` | 12 | 0.67 | 0.71 | 0.49 | 0.43 | 1.00 | – | 0.08 | 0 |
| gpt-oss-120b | `graph_hierarchy` | 12 | 0.50 | 0.51 | 0.03 | 0.43 | 0.60 | 0.56 | 0.00 | 0 |
| gpt-oss-120b | `audit_graph` | 12 | 0.58 | 0.61 | 0.24 | 0.43 | 0.80 | 0.53 | 0.00 | 0 |
| gpt-6-luna | `baseline` | 12 | 0.42 | 0.50 | – | 0.00 | 1.00 | – | 0.08 | 0 |
| gpt-6-luna | `rules` | 12 | 0.67 | 0.71 | 0.49 | 0.43 | 1.00 | – | 0.00 | 0 |
| gpt-6-luna | `procedure` | 12 | 0.75 | 0.73 | 0.48 | 0.86 | 0.60 | – | 0.00 | 0 |
| gpt-6-luna | `graph_facts` | 12 | 0.50 | 0.57 | 0.25 | 0.14 | 1.00 | – | 0.08 | 0 |
| gpt-6-luna | `graph_hierarchy` | 12 | 0.42 | 0.50 | – | 0.00 | 1.00 | 0.59 | 0.00 | 0 |
| gpt-6-luna | `audit_graph` | 12 | 0.50 | 0.57 | 0.25 | 0.14 | 1.00 | 0.74 | 0.00 | 0 |
| gpt-oss-20b | `baseline` | 12 | 0.42 | 0.50 | – | 0.00 | 1.00 | – | 0.00 | 3 |
| gpt-oss-20b | `rules` | 12 | 0.50 | 0.57 | 0.25 | 0.14 | 1.00 | – | 0.00 | 5 |
| gpt-oss-20b | `graph_facts` | 12 | 0.33 | 0.40 | -0.36 | 0.00 | 0.80 | – | 0.00 | 4 |
| gpt-oss-20b | `graph_hierarchy` | 12 | 0.50 | 0.57 | 0.25 | 0.14 | 1.00 | 0.57 | 0.00 | 0 |
| gpt-oss-20b | `audit_graph` | 12 | 0.50 | 0.57 | 0.25 | 0.14 | 1.00 | 0.44 | 0.08 | 0 |
| gemma-4-26b | `baseline` | 12 | 0.42 | 0.50 | – | 0.00 | 1.00 | – | – | 12 |
| gemma-4-26b | `rules` | 12 | 0.50 | 0.57 | 0.25 | 0.14 | 1.00 | – | – | 12 |
| gemma-4-26b | `graph_facts` | 12 | 0.50 | 0.57 | 0.25 | 0.14 | 1.00 | – | – | 12 |
| gemma-4-26b | `graph_hierarchy` | 12 | 0.42 | 0.50 | – | 0.00 | 1.00 | 0.21 | – | 12 |
| gemma-4-26b | `audit_graph` | 12 | 0.42 | 0.50 | – | 0.00 | 1.00 | 0.56 | – | 12 |
| llama-4-scout | `baseline` | 12 | 0.42 | 0.50 | – | 0.00 | 1.00 | – | – | 12 |
| llama-4-scout | `rules` | 12 | 0.42 | 0.47 | -0.08 | 0.14 | 0.80 | – | – | 12 |
| llama-4-scout | `graph_facts` | 12 | 0.50 | 0.57 | 0.25 | 0.14 | 1.00 | – | – | 12 |
| llama-4-scout | `graph_hierarchy` | 12 | 0.50 | 0.57 | 0.25 | 0.14 | 1.00 | 0.64 | – | 12 |
| llama-4-scout | `audit_graph` | 12 | 0.42 | 0.50 | – | 0.00 | 1.00 | 0.50 | – | 12 |
| mistral-small-2603 | `baseline` | 12 | 0.50 | 0.54 | 0.10 | 0.29 | 0.80 | – | – | 12 |
| mistral-small-2603 | `rules` | 12 | 0.50 | 0.49 | -0.03 | 0.57 | 0.40 | – | – | 12 |
| mistral-small-2603 | `graph_facts` | 12 | 0.50 | 0.54 | 0.10 | 0.29 | 0.80 | – | – | 12 |
| mistral-small-2603 | `graph_hierarchy` | 12 | 0.58 | 0.59 | 0.17 | 0.57 | 0.60 | 0.57 | – | 12 |
| mistral-small-2603 | `audit_graph` | 12 | 0.67 | 0.71 | 0.50 | 0.43 | 1.00 | 0.55 | – | 12 |
| nemotron-3-super-120b | `baseline` | 12 | 0.50 | 0.57 | 0.25 | 0.14 | 1.00 | – | 0.17 | 0 |
| nemotron-3-super-120b | `rules` | 12 | 0.50 | 0.57 | 0.25 | 0.14 | 1.00 | – | 0.08 | 0 |
| nemotron-3-super-120b | `graph_facts` | 12 | 0.67 | 0.71 | 0.49 | 0.43 | 1.00 | – | 0.08 | 0 |
| nemotron-3-super-120b | `graph_hierarchy` | 12 | 0.83 | 0.83 | 0.66 | 0.86 | 0.80 | 0.83 | 0.08 | 0 |
| nemotron-3-super-120b | `audit_graph` | 12 | 0.42 | 0.47 | -0.08 | 0.14 | 0.80 | 0.64 | 0.00 | 0 |

### task3

| model | condition | n | acc | bal. acc | MCC | TPR | TNR | ROC-AUC | unsup. | strict inv |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| deepseek-v4-flash | `baseline` | 35 | 0.77 | 0.77 | 0.72 | – | – | – | 0.00 | 1 |
| deepseek-v4-flash | `rules` | 35 | 0.74 | 0.74 | 0.69 | – | – | – | 0.00 | 0 |
| deepseek-v4-flash | `procedure` | 35 | 0.69 | 0.69 | 0.61 | – | – | – | 0.00 | 9 |
| deepseek-v4-flash | `concepts` | 35 | 0.83 | 0.83 | 0.79 | – | – | – | 0.00 | 2 |
| deepseek-v4-flash | `graph_facts` | 35 | 0.77 | 0.77 | 0.72 | – | – | – | 0.06 | 0 |
| deepseek-v4-flash | `graph_hierarchy` | 35 | 0.80 | 0.80 | 0.76 | – | – | – | 0.00 | 0 |
| deepseek-v4-flash | `audit_graph` | 35 | 0.74 | 0.74 | 0.68 | – | – | – | 0.00 | 1 |
| qwen3.5-9b | `baseline` | 35 | 0.66 | 0.66 | 0.58 | – | – | – | 0.00 | 0 |
| qwen3.5-9b | `rules` | 35 | 0.69 | 0.69 | 0.61 | – | – | – | 0.00 | 0 |
| qwen3.5-9b | `procedure` | 35 | 0.69 | 0.69 | 0.61 | – | – | – | 0.00 | 0 |
| qwen3.5-9b | `concepts` | 35 | 0.66 | 0.66 | 0.57 | – | – | – | 0.00 | 0 |
| qwen3.5-9b | `graph_facts` | 10 | 0.70 | 0.73 | 0.64 | – | – | – | 0.00 | 0 |
| qwen3.5-9b | `graph_hierarchy` | 34 | 0.76 | 0.77 | 0.71 | – | – | – | 0.00 | 0 |
| qwen3.5-9b | `audit_graph` | 35 | 0.71 | 0.71 | 0.65 | – | – | – | 0.00 | 0 |
| qwen3-32b | `baseline` | 35 | 0.63 | 0.63 | 0.56 | – | – | – | – | 35 |
| qwen3-32b | `rules` | 35 | 0.66 | 0.66 | 0.58 | – | – | – | – | 35 |
| qwen3-32b | `procedure` | 35 | 0.69 | 0.69 | 0.62 | – | – | – | – | 35 |
| qwen3-32b | `concepts` | 35 | 0.66 | 0.66 | 0.58 | – | – | – | – | 35 |
| qwen3-32b | `graph_facts` | 35 | 0.63 | 0.63 | 0.55 | – | – | – | – | 35 |
| qwen3-32b | `graph_hierarchy` | 35 | 0.66 | 0.66 | 0.58 | – | – | – | – | 35 |
| qwen3-32b | `audit_graph` | 35 | 0.69 | 0.69 | 0.62 | – | – | – | – | 35 |
| qwen3-32b-r | `baseline` | 35 | 0.63 | 0.63 | 0.56 | – | – | – | 0.00 | 5 |
| qwen3-32b-r | `rules` | 35 | 0.77 | 0.77 | 0.73 | – | – | – | 0.00 | 1 |
| qwen3-32b-r | `procedure` | 35 | 0.63 | 0.63 | 0.55 | – | – | – | 0.00 | 2 |
| qwen3-32b-r | `concepts` | 35 | 0.69 | 0.69 | 0.63 | – | – | – | 0.00 | 6 |
| qwen3-32b-r | `graph_facts` | 35 | 0.74 | 0.74 | 0.69 | – | – | – | 0.07 | 5 |
| qwen3-32b-r | `graph_hierarchy` | 35 | 0.69 | 0.69 | 0.62 | – | – | – | 0.03 | 0 |
| qwen3-32b-r | `audit_graph` | 35 | 0.74 | 0.74 | 0.69 | – | – | – | 0.00 | 0 |
| gpt-oss-120b | `baseline` | 35 | 0.71 | 0.71 | 0.66 | – | – | – | 0.00 | 0 |
| gpt-oss-120b | `rules` | 35 | 0.74 | 0.74 | 0.69 | – | – | – | 0.00 | 0 |
| gpt-oss-120b | `procedure` | 35 | 0.71 | 0.71 | 0.66 | – | – | – | 0.00 | 0 |
| gpt-oss-120b | `concepts` | 35 | 0.63 | 0.63 | 0.55 | – | – | – | 0.00 | 0 |
| gpt-oss-120b | `graph_facts` | 35 | 0.66 | 0.66 | 0.58 | – | – | – | 0.00 | 0 |
| gpt-oss-120b | `graph_hierarchy` | 35 | 0.74 | 0.74 | 0.69 | – | – | – | 0.00 | 0 |
| gpt-oss-120b | `audit_graph` | 35 | 0.69 | 0.69 | 0.63 | – | – | – | 0.00 | 4 |
| gpt-6-luna | `baseline` | 35 | 0.77 | 0.77 | 0.73 | – | – | – | 0.00 | 0 |
| gpt-6-luna | `rules` | 35 | 0.74 | 0.74 | 0.68 | – | – | – | 0.00 | 0 |
| gpt-6-luna | `procedure` | 35 | 0.63 | 0.63 | 0.54 | – | – | – | 0.00 | 0 |
| gpt-6-luna | `concepts` | 35 | 0.80 | 0.80 | 0.76 | – | – | – | 0.00 | 0 |
| gpt-6-luna | `graph_facts` | 35 | 0.77 | 0.77 | 0.72 | – | – | – | 0.00 | 0 |
| gpt-6-luna | `graph_hierarchy` | 35 | 0.71 | 0.71 | 0.65 | – | – | – | 0.00 | 0 |
| gpt-6-luna | `audit_graph` | 35 | 0.77 | 0.77 | 0.72 | – | – | – | 0.00 | 0 |
| gpt-oss-20b | `baseline` | 35 | 0.63 | 0.63 | 0.56 | – | – | – | 0.00 | 18 |
| gpt-oss-20b | `rules` | 35 | 0.80 | 0.80 | 0.76 | – | – | – | 0.00 | 27 |
| gpt-oss-20b | `graph_facts` | 35 | 0.74 | 0.74 | 0.69 | – | – | – | 0.00 | 31 |
| gpt-oss-20b | `graph_hierarchy` | 35 | 0.80 | 0.80 | 0.76 | – | – | – | 0.00 | 0 |
| gpt-oss-20b | `audit_graph` | 35 | 0.74 | 0.74 | 0.68 | – | – | – | 0.00 | 0 |
| gemma-4-26b | `baseline` | 35 | 0.71 | 0.71 | 0.66 | – | – | – | – | 35 |
| gemma-4-26b | `rules` | 35 | 0.71 | 0.71 | 0.66 | – | – | – | – | 35 |
| gemma-4-26b | `graph_facts` | 35 | 0.77 | 0.77 | 0.72 | – | – | – | – | 35 |
| gemma-4-26b | `graph_hierarchy` | 35 | 0.66 | 0.66 | 0.60 | – | – | – | – | 35 |
| gemma-4-26b | `audit_graph` | 35 | 0.77 | 0.77 | 0.73 | – | – | – | – | 35 |
| llama-4-scout | `baseline` | 35 | 0.60 | 0.60 | 0.53 | – | – | – | – | 35 |
| llama-4-scout | `rules` | 35 | 0.71 | 0.71 | 0.66 | – | – | – | – | 35 |
| llama-4-scout | `graph_facts` | 35 | 0.74 | 0.74 | 0.69 | – | – | – | – | 35 |
| llama-4-scout | `graph_hierarchy` | 35 | 0.63 | 0.63 | 0.55 | – | – | – | – | 35 |
| llama-4-scout | `audit_graph` | 35 | 0.69 | 0.69 | 0.62 | – | – | – | – | 35 |
| mistral-small-2603 | `baseline` | 35 | 0.69 | 0.69 | 0.62 | – | – | – | – | 35 |
| mistral-small-2603 | `rules` | 35 | 0.80 | 0.80 | 0.75 | – | – | – | – | 35 |
| mistral-small-2603 | `graph_facts` | 35 | 0.66 | 0.66 | 0.58 | – | – | – | – | 35 |
| mistral-small-2603 | `graph_hierarchy` | 35 | 0.86 | 0.86 | 0.83 | – | – | – | – | 35 |
| mistral-small-2603 | `audit_graph` | 35 | 0.77 | 0.77 | 0.72 | – | – | – | – | 35 |
| nemotron-3-super-120b | `baseline` | 35 | 0.71 | 0.71 | 0.66 | – | – | – | 0.00 | 0 |
| nemotron-3-super-120b | `rules` | 35 | 0.71 | 0.71 | 0.66 | – | – | – | 0.03 | 0 |
| nemotron-3-super-120b | `graph_facts` | 35 | 0.69 | 0.69 | 0.61 | – | – | – | 0.00 | 0 |
| nemotron-3-super-120b | `graph_hierarchy` | 35 | 0.66 | 0.66 | 0.58 | – | – | – | 0.00 | 0 |
| nemotron-3-super-120b | `audit_graph` | 35 | 0.66 | 0.66 | 0.58 | – | – | – | 0.00 | 0 |

## EVIDENCE-AUGMENTED CONDITION (E-C3: `audit_graph_ext`) — Separate Table, NEVER Pooled with Primary

Uses contemporaneous original-filing context (same filing date or earlier; zero AAER/restatement leakage). Compared directly against each model's own primary `audit_graph` (C3) on identical Tasks 1–2 examples (Lenient Parsing):

| model | task | C3 bal. acc | E-C3 bal. acc | C3 MCC | E-C3 MCC | C3 TPR/TNR | E-C3 TPR/TNR | C3 ROC-AUC | E-C3 ROC-AUC |
|---|---|---:|---:|---:|---:|---|---|---:|---:|
| deepseek-v4-flash | task1 | 0.50 | 0.50 | – | – | 0.00/1.00 | 0.00/1.00 | 0.75 | 0.75 |
| qwen3.5-9b | task1 | 0.50 | 0.50 | – | – | 0.00/1.00 | 0.00/1.00 | 0.38 | 1.00 |
| qwen3-32b | task1 | 0.50 | 0.50 | – | – | 0.00/1.00 | 0.00/1.00 | 1.00 | 0.50 |
| qwen3-32b-r | task1 | 0.25 | 0.50 | -0.58 | – | 0.00/0.50 | 0.00/1.00 | 0.25 | 0.75 |
| gpt-oss-120b | task1 | 0.75 | 0.50 | 0.58 | – | 0.50/1.00 | 0.00/1.00 | 0.62 | 0.50 |
| gpt-6-luna | task1 | 0.50 | 0.50 | – | – | 0.00/1.00 | 0.00/1.00 | 0.75 | 0.88 |
| gpt-oss-20b | task1 | 0.25 | 0.50 | -0.22 | – | 0.00/0.50 | 0.00/1.00 | 0.50 | 0.75 |
| gemma-4-26b | task1 | 0.50 | 0.50 | – | – | 0.00/1.00 | 0.00/1.00 | 1.00 | 1.00 |
| llama-4-scout | task1 | 0.50 | 0.75 | 0.00 | 0.58 | 0.50/0.50 | 0.50/1.00 | 0.62 | 0.75 |
| mistral-small-2603 | task1 | 0.25 | 0.50 | 0.00 | – | 0.00/0.50 | 0.00/1.00 | – | 0.25 |
| nemotron-3-super-120b | task1 | 0.75 | 0.50 | 0.58 | – | 0.50/1.00 | 0.00/1.00 | 1.00 | 1.00 |
| deepseek-v4-flash | task2 | 0.57 | 0.40 | 0.25 | -0.36 | 0.14/1.00 | 0.00/0.80 | 0.37 | 0.33 |
| qwen3.5-9b | task2 | 0.57 | 0.50 | 0.25 | – | 0.14/1.00 | 0.00/1.00 | 0.36 | 0.50 |
| qwen3-32b | task2 | 0.64 | 0.44 | 0.38 | -0.12 | 0.29/1.00 | 0.29/0.60 | 0.50 | 0.53 |
| qwen3-32b-r | task2 | 0.57 | 0.50 | 0.25 | – | 0.14/1.00 | 0.00/1.00 | 0.53 | 0.67 |
| gpt-oss-120b | task2 | 0.61 | 0.69 | 0.24 | 0.37 | 0.43/0.80 | 0.57/0.80 | 0.53 | 0.73 |
| gpt-6-luna | task2 | 0.57 | 0.64 | 0.25 | 0.38 | 0.14/1.00 | 0.29/1.00 | 0.74 | 0.69 |
| gpt-oss-20b | task2 | 0.57 | 0.50 | 0.25 | – | 0.14/1.00 | 0.00/1.00 | 0.44 | 0.46 |
| gemma-4-26b | task2 | 0.50 | 0.50 | – | 0.19 | 0.00/1.00 | 0.00/1.00 | 0.56 | 0.46 |
| llama-4-scout | task2 | 0.50 | 0.50 | – | – | 0.00/1.00 | 0.00/1.00 | 0.50 | 0.66 |
| mistral-small-2603 | task2 | 0.71 | 0.54 | 0.50 | 0.16 | 0.43/1.00 | 0.29/0.80 | 0.55 | 0.55 |
| nemotron-3-super-120b | task2 | 0.47 | 0.69 | -0.08 | 0.37 | 0.14/0.80 | 0.57/0.80 | 0.64 | 0.37 |

## TNS-AuditGraph Provenance & Anti-Hypothesis-Laundering Diagnostics (Strict)

| condition | task | models | entity ground. | stated ground. | cite prec. | launder before | launder after | rev. trigger | rev. accept |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `graph_hierarchy` | task1 | 11 | 0.993 | 0.957 | 1.000 | 0.000 | 0.000 | 0.000 | – |
| `graph_hierarchy` | task2 | 11 | 0.929 | 0.973 | 1.000 | 0.000 | 0.000 | 0.000 | – |
| `graph_hierarchy` | task3 | 11 | 0.963 | 0.909 | 1.000 | 0.000 | 0.000 | 0.000 | – |
| `audit_graph` | task1 | 11 | 0.991 | 0.911 | 1.000 | 0.000 | 0.000 | 0.068 | 0.000 |
| `audit_graph` | task2 | 11 | 0.929 | 0.976 | 1.000 | 0.000 | 0.000 | 0.227 | 0.515 |
| `audit_graph` | task3 | 11 | 0.958 | 0.867 | 1.000 | 0.000 | 0.000 | 0.177 | 0.858 |
| `audit_graph_ext` | task1 | 11 | 0.975 | 0.950 | 1.000 | 0.000 | 0.000 | 0.068 | 0.667 |
| `audit_graph_ext` | task2 | 11 | 0.950 | 0.945 | 1.000 | 0.000 | 0.000 | 0.235 | 0.537 |

## Pooled Paired McNemar vs. Own Baseline (Lenient)

| condition | task | models | pairs | ref-only | cond-only | net | exact McNemar p |
|---|---|---:|---:|---:|---:|---:|---:|
| `audit_graph_ext` | task1 | 11 | 44 | 20 | 22 | +2 | 0.878 |
| `audit_graph_ext` | task2 | 11 | 132 | 7 | 13 | +6 | 0.263 |
| `audit_graph` | task1 | 11 | 44 | 18 | 18 | +0 | 1 |
| `audit_graph` | task2 | 11 | 132 | 4 | 14 | +10 | 0.0309 |
| `audit_graph` | task3 | 11 | 385 | 42 | 58 | +16 | 0.133 |
| `concepts` | task3 | 6 | 210 | 15 | 18 | +3 | 0.728 |
| `graph_facts` | task1 | 10 | 40 | 4 | 7 | +3 | 0.549 |
| `graph_facts` | task2 | 11 | 122 | 5 | 18 | +13 | 0.0106 |
| `graph_facts` | task3 | 11 | 360 | 37 | 49 | +12 | 0.235 |
| `graph_hierarchy` | task1 | 11 | 44 | 17 | 19 | +2 | 0.868 |
| `graph_hierarchy` | task2 | 11 | 132 | 7 | 19 | +12 | 0.029 |
| `graph_hierarchy` | task3 | 11 | 384 | 35 | 51 | +16 | 0.105 |
| `procedure` | task1 | 6 | 24 | 8 | 8 | +0 | 1 |
| `procedure` | task2 | 6 | 72 | 23 | 37 | +14 | 0.0925 |
| `procedure` | task3 | 6 | 210 | 31 | 26 | -5 | 0.597 |
| `rules` | task1 | 11 | 44 | 7 | 14 | +7 | 0.189 |
| `rules` | task2 | 11 | 132 | 6 | 18 | +12 | 0.0227 |
| `rules` | task3 | 11 | 385 | 25 | 45 | +20 | 0.0225 |

## Pooled Paired McNemar vs. Own Baseline (Strict)

| condition | task | models | pairs | ref-only | cond-only | net | exact McNemar p |
|---|---|---:|---:|---:|---:|---:|---:|
| `audit_graph_ext` | task1 | 11 | 44 | 10 | 13 | +3 | 0.678 |
| `audit_graph_ext` | task2 | 11 | 132 | 4 | 11 | +7 | 0.118 |
| `audit_graph` | task1 | 11 | 44 | 8 | 12 | +4 | 0.503 |
| `audit_graph` | task2 | 11 | 132 | 4 | 11 | +7 | 0.118 |
| `audit_graph` | task3 | 11 | 385 | 29 | 49 | +20 | 0.0308 |
| `concepts` | task3 | 6 | 210 | 13 | 16 | +3 | 0.711 |
| `graph_facts` | task1 | 10 | 40 | 2 | 4 | +2 | 0.688 |
| `graph_facts` | task2 | 11 | 122 | 7 | 10 | +3 | 0.629 |
| `graph_facts` | task3 | 11 | 360 | 32 | 27 | -5 | 0.603 |
| `graph_hierarchy` | task1 | 11 | 44 | 8 | 12 | +4 | 0.503 |
| `graph_hierarchy` | task2 | 11 | 132 | 5 | 15 | +10 | 0.0414 |
| `graph_hierarchy` | task3 | 11 | 384 | 22 | 47 | +25 | 0.00354 |
| `procedure` | task1 | 6 | 24 | 7 | 9 | +2 | 0.804 |
| `procedure` | task2 | 6 | 72 | 20 | 29 | +9 | 0.253 |
| `procedure` | task3 | 6 | 210 | 31 | 22 | -9 | 0.272 |
| `rules` | task1 | 11 | 44 | 4 | 9 | +5 | 0.267 |
| `rules` | task2 | 11 | 132 | 6 | 15 | +9 | 0.0784 |
| `rules` | task3 | 11 | 385 | 24 | 27 | +3 | 0.78 |

## Pooled Paired McNemar vs. Own `rules` (Lenient)

| condition | task | models | pairs | ref-only | cond-only | net | exact McNemar p |
|---|---|---:|---:|---:|---:|---:|---:|
| `audit_graph_ext` | task1 | 11 | 44 | 13 | 8 | -5 | 0.383 |
| `audit_graph_ext` | task2 | 11 | 132 | 17 | 11 | -6 | 0.345 |
| `audit_graph` | task1 | 11 | 44 | 13 | 6 | -7 | 0.167 |
| `audit_graph` | task2 | 11 | 132 | 11 | 9 | -2 | 0.824 |
| `audit_graph` | task3 | 11 | 385 | 35 | 31 | -4 | 0.712 |
| `baseline` | task1 | 11 | 44 | 14 | 7 | -7 | 0.189 |
| `baseline` | task2 | 11 | 132 | 18 | 6 | -12 | 0.0227 |
| `baseline` | task3 | 11 | 385 | 45 | 25 | -20 | 0.0225 |
| `concepts` | task3 | 6 | 210 | 13 | 10 | -3 | 0.678 |
| `graph_facts` | task1 | 10 | 40 | 10 | 6 | -4 | 0.454 |
| `graph_facts` | task2 | 11 | 122 | 8 | 10 | +2 | 0.815 |
| `graph_facts` | task3 | 11 | 360 | 28 | 21 | -7 | 0.392 |
| `graph_hierarchy` | task1 | 11 | 44 | 14 | 9 | -5 | 0.405 |
| `graph_hierarchy` | task2 | 11 | 132 | 10 | 10 | +0 | 1 |
| `graph_hierarchy` | task3 | 11 | 384 | 29 | 25 | -4 | 0.683 |
| `procedure` | task1 | 6 | 24 | 8 | 3 | -5 | 0.227 |
| `procedure` | task2 | 6 | 72 | 23 | 27 | +4 | 0.672 |
| `procedure` | task3 | 6 | 210 | 25 | 14 | -11 | 0.108 |

## New Runs OpenRouter Cost (USD)

| model | baseline | rules | graph_facts | graph_hierarchy | audit_graph | audit_graph_ext | total |
|---|---:|---:|---:|---:|---:|---:|---:|
| deepseek-v4-flash | *(existing)* | *(existing)* | $0.0060 | $0.0213 | $0.0228 | $0.0086 | $0.0587 |
| qwen3.5-9b | *(existing)* | *(existing)* | $0.0016 | $0.0208 | $0.0269 | $0.0105 | $0.0598 |
| qwen3-32b | *(existing)* | *(existing)* | $0.0059 | $0.0270 | $0.0289 | $0.0107 | $0.0726 |
| qwen3-32b-r | *(existing)* | *(existing)* | $0.0140 | $0.0486 | $0.0471 | $0.0159 | $0.1257 |
| gpt-oss-120b | *(existing)* | *(existing)* | $0.0078 | $0.0487 | $0.0659 | $0.0236 | $0.1460 |
| gpt-6-luna | *(existing)* | *(existing)* | $0.0118 | $0.0596 | $0.0791 | $0.0275 | $0.1779 |
| gpt-oss-20b | $0.0037 | $0.0051 | $0.0052 | $0.0339 | $0.0415 | $0.0139 | $0.1034 |
| gemma-4-26b | $0.0220 | $0.0324 | $0.0281 | $0.1232 | $0.1246 | $0.0434 | $0.3736 |
| llama-4-scout | $0.0055 | $0.0078 | $0.0096 | $0.0298 | $0.0365 | $0.0131 | $0.1024 |
| mistral-small-2603 | $0.0478 | $0.0488 | $0.0522 | $0.2077 | $0.2104 | $0.0768 | $0.6438 |
| nemotron-3-super-120b | $0.0100 | $0.0167 | $0.0169 | $0.1190 | $0.1376 | $0.0480 | $0.3481 |

Total reported spend for new runs: **$2.2120**. Unknown costs are listed, never counted as zero.

Incomplete runs: qwen3.5-9b|graph_facts (12/51, stop: 3 consecutive examples with API failures; last: gave_up:http_429 (re-run to retry)); qwen3.5-9b|graph_hierarchy (50/51, stop: None)
