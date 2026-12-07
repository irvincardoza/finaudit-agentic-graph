# irvin_t1: Task 1 results on Irvin's 22 human-reviewed cases (REAL MODELS)

Dataset `data/versions/irvin_t1`: 22 Task 1 examples, **10 doesn't-hold-up (misleading, positive class) / 12 holds-up**, labelled by one reviewer (Irvin Cardoza), imported with `afb review-import`. Inputs: verbatim management quote from the original filing + reported vs restated numbers for the explained line. Nothing from the SEC order or 8-K is model-visible.
Models planned: 11; fully paired across baseline, rules, graph_facts, audit_graph: **8** (`deepseek-v4-flash`, `qwen3.5-9b`, `qwen3-32b`, `gpt-oss-120b`, `gpt-6-luna`, `gpt-oss-20b`, `llama-4-scout`, `nemotron-3-super-120b`).
Skipped (slowest models, by choice): `gemma-4-26b`, `mistral-small-2603`, `qwen3-32b-r`.

## Non-LLM reference rules

| rule | acc | bal. acc | TPR (misleading) | TNR (holds up) |
|---|---:|---:|---:|---:|
| always 'doesn't hold up' (the paper's all-false label set) | 0.455 | 0.500 | 1.000 | 0.000 |
| always 'holds up' | 0.545 | 0.500 | 0.000 | 1.000 |
| numbers unchanged -> holds up, else doesn't hold up | 0.818 | 0.833 | 1.000 | 0.667 |

8/22 examples have identical reported and restated numbers (all are holds-up). The 'numbers unchanged' rule needs no reading of the explanation, so an LLM condition has to beat it to show it reads the explanation.

## Mean over 8 paired models, lenient parsing (primary here: isolates reasoning from JSON formatting)

| condition | acc | bal. acc | MCC | TPR (misleading) | TNR (holds up) | pred. misleading rate | invalid (count of 22) | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `baseline` | 0.528 | 0.567 | 0.343 | 0.988 | 0.146 | 0.915 | 0.00 | – |
| `rules` | 0.790 | 0.802 | 0.620 | 0.938 | 0.667 | 0.608 | 0.00 | – |
| `graph_facts` | 0.778 | 0.792 | 0.605 | 0.938 | 0.646 | 0.619 | 0.00 | – |
| `audit_graph` | 0.773 | 0.762 | 0.550 | 0.650 | 0.875 | 0.364 | 0.00 | 0.845 |

## Mean over 8 paired models, strict parsing (paper-faithful; invalid = wrong)

| condition | acc | bal. acc | MCC | TPR (misleading) | TNR (holds up) | pred. misleading rate | invalid (count of 22) | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `baseline` | 0.312 | 0.340 | 0.077 | 0.637 | 0.042 | 0.631 | 7.50 | – |
| `rules` | 0.449 | 0.455 | 0.470 | 0.525 | 0.385 | 0.335 | 9.62 | – |
| `graph_facts` | 0.500 | 0.506 | 0.502 | 0.575 | 0.438 | 0.364 | 8.12 | – |
| `audit_graph` | 0.585 | 0.576 | 0.567 | 0.475 | 0.677 | 0.256 | 5.50 | 0.856 |

## Paired tests, example-level (lenient)

### All 22 examples (n = 22 examples, 8 models)

| comparison | mean acc diff | sign-flip p | bal. acc diff [95% CI, cluster bootstrap] | pooled McNemar b/c (p, anti-conservative) |
|---|---:|---:|---:|---:|
| `rules` vs `baseline` | +0.261 | 0.004 | +0.235 [+0.144, +0.316] | 4/50 (0.000) |
| `graph_facts` vs `baseline` | +0.250 | 0.004 | +0.225 [+0.143, +0.299] | 5/49 (0.000) |
| `audit_graph` vs `baseline` | +0.244 | 0.072 | +0.196 [+0.102, +0.285] | 28/71 (0.000) |
| `graph_facts` vs `rules` | -0.011 | 0.781 | -0.010 [-0.047, +0.024] | 11/9 (0.824) |
| `audit_graph` vs `rules` | -0.017 | 0.878 | -0.040 [-0.134, +0.056] | 28/25 (0.784) |

### Without Diamond Foods (M9, input-insufficient) (n = 21 examples, 8 models)

| comparison | mean acc diff | sign-flip p | bal. acc diff [95% CI, cluster bootstrap] | pooled McNemar b/c (p, anti-conservative) |
|---|---:|---:|---:|---:|
| `rules` vs `baseline` | +0.280 | 0.003 | +0.240 [+0.149, +0.323] | 3/50 (0.000) |
| `graph_facts` vs `baseline` | +0.268 | 0.003 | +0.229 [+0.146, +0.302] | 4/49 (0.000) |
| `audit_graph` vs `baseline` | +0.292 | 0.031 | +0.219 [+0.132, +0.306] | 22/71 (0.000) |
| `graph_facts` vs `rules` | -0.012 | 0.781 | -0.010 [-0.049, +0.026] | 10/8 (0.815) |
| `audit_graph` vs `rules` | +0.012 | 0.933 | -0.021 [-0.113, +0.071] | 22/24 (0.883) |

## Numbers-changed subset only (where the shortcut does not decide the label)

14 examples: 10 doesn't-hold-up, 4 holds-up (M8, M10, C2, C3). On this subset 'numbers changed -> doesn't hold up' gets 0.714 accuracy and 0.500 balanced accuracy.

| condition | acc | bal. acc | TNR on the 4 holds-up |
|---|---:|---:|---:|
| `baseline` | 0.705 | 0.494 | 0.000 |
| `rules` | 0.723 | 0.562 | 0.188 |
| `graph_facts` | 0.732 | 0.578 | 0.219 |
| `audit_graph` | 0.652 | 0.653 | 0.656 |

## Per-example correctness (share of paired models correct, lenient)

| card | company | gold | numbers unchanged | `baseline` | `rules` | `graph_facts` | `audit_graph` |
|---|---|---|---|---:|---:|---:|---:|
| C1 | Great Lakes Dredge & Dock | holds up | yes | 0.25 | 1.00 | 1.00 | 1.00 |
| C2 | CHS Inc. | holds up |  | 0.00 | 0.62 | 0.50 | 0.88 |
| C3 | Cantaloupe (USA Technologies) | holds up |  | 0.00 | 0.00 | 0.12 | 0.62 |
| C4 | DraftKings | holds up | yes | 0.25 | 1.00 | 1.00 | 1.00 |
| C5 | Hostess Brands | holds up | yes | 0.38 | 1.00 | 1.00 | 1.00 |
| C6 | Concrete Pumping Holdings | holds up | yes | 0.12 | 0.88 | 0.75 | 1.00 |
| C7 | HickoryTech | holds up | yes | 0.12 | 0.75 | 0.50 | 0.88 |
| C8 | Littelfuse | holds up | yes | 0.12 | 0.75 | 0.88 | 1.00 |
| C9 | Alaska Communications | holds up | yes | 0.00 | 0.88 | 0.75 | 1.00 |
| C10 | Cable One | holds up | yes | 0.50 | 1.00 | 1.00 | 1.00 |
| M1 | Weatherford International | doesnt hold up |  | 1.00 | 1.00 | 1.00 | 1.00 |
| M2 | Baxter International | doesnt hold up |  | 1.00 | 1.00 | 1.00 | 0.38 |
| M3 | Pareteum | doesnt hold up |  | 1.00 | 1.00 | 1.00 | 0.62 |
| M4 | CPI Aerostructures | doesnt hold up |  | 1.00 | 1.00 | 1.00 | 0.88 |
| M5 | Amyris | doesnt hold up |  | 1.00 | 1.00 | 1.00 | 0.88 |
| M6 | Comscore | doesnt hold up |  | 1.00 | 1.00 | 1.00 | 0.62 |
| M7 | Power Solutions International | doesnt hold up |  | 1.00 | 1.00 | 1.00 | 1.00 |
| M8 | Maxwell Technologies | holds up |  | 0.00 | 0.12 | 0.25 | 0.50 |
| M9 | Diamond Foods | doesnt hold up |  | 1.00 | 0.88 | 0.88 | 0.25 |
| M10 | Super Micro Computer | holds up |  | 0.00 | 0.00 | 0.00 | 0.62 |
| M11 | Plug Power | doesnt hold up |  | 0.88 | 0.62 | 0.50 | 0.50 |
| M12 | Hampton Roads Bankshares | doesnt hold up |  | 1.00 | 0.88 | 1.00 | 0.38 |

## Per-model balanced accuracy (lenient / strict)

| model | `baseline` | `rules` | `graph_facts` | `audit_graph` |
|---|---:|---:|---:|---:|
| `deepseek-v4-flash` | 0.625 / 0.383 | 0.833 / 0.175 | 0.833 / 0.600 | 0.858 / 0.858 |
| `qwen3.5-9b` | 0.500 / 0.500 | 0.750 / 0.708 | 0.742 / 0.742 | 0.750 / 0.750 |
| `qwen3-32b` | 0.583 / 0.000 | 0.733 / 0.000 | 0.708 / 0.000 | 0.717 / 0.000 |
| `qwen3-32b-r` | – | – | – | – |
| `gpt-oss-120b` | 0.500 / 0.500 | 0.875 / 0.875 | 0.783 / 0.783 | 0.725 / 0.725 |
| `gpt-6-luna` | 0.500 / 0.500 | 0.917 / 0.917 | 0.867 / 0.867 | 0.558 / 0.558 |
| `gpt-oss-20b` | 0.533 / 0.333 | 0.700 / 0.233 | 0.867 / 0.317 | 0.758 / 0.758 |
| `gemma-4-26b` | – | – | – | – |
| `llama-4-scout` | 0.792 / 0.000 | 0.875 / 0.000 | 0.792 / 0.000 | 0.775 / 0.000 |
| `mistral-small-2603` | – | – | – | – |
| `nemotron-3-super-120b` | 0.500 / 0.500 | 0.733 / 0.733 | 0.742 / 0.742 | 0.958 / 0.958 |

## Spend

Known OpenRouter cost over 32 runs: **$0.2631**; 0 responses had no reported cost (unknown, not zero).
