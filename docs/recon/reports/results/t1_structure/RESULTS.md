# Task 1 structure ablation (same prompt; 19 human-reviewed, quote-traceable cases)

Positive class = explanation does not hold. Lenient parse; invalid = wrong. Models: deepseek-v4-flash, llama-4-scout, qwen3-32b.

| condition | deepseek-v4-flash | llama-4-scout | qwen3-32b | mean BA |
|---|---|---|---|---|
| no-AI rule: numbers unchanged -> holds | 1.00 (1.00/1.00) | 1.00 (1.00/1.00) | 1.00 (1.00/1.00) | 1.00 |
| baseline (paper prompt) | 0.82 (1.00/0.64) | 0.82 (1.00/0.64) | 0.59 (1.00/0.18) | 0.74 |
| rules (AG2 run) | 1.00 (1.00/1.00) | 0.82 (1.00/0.64) | 0.85 (0.88/0.82) | 0.89 |
| + numbers | 0.77 (1.00/0.55) | 0.91 (1.00/0.82) | 0.59 (1.00/0.18) | 0.76 |
| + numbers, no shortcut line | 0.73 (1.00/0.45) | 0.82 (1.00/0.64) | 0.59 (1.00/0.18) | 0.71 |
| + graph | 0.77 (1.00/0.55) | 0.86 (1.00/0.73) | 0.50 (1.00/0.00) | 0.71 |
| + shuffled graph | 0.91 (1.00/0.82) | 0.91 (1.00/0.82) | 0.50 (1.00/0.00) | 0.77 |

Cells: balanced accuracy (TPR / TNR). On these cases the no-AI rule is perfect, so the table measures how strongly
each evidence format leads the model to that shortcut, not whether it reads management's explanation.

## Reading (2026-11-30)
- Same prompt, different evidence format: mean balanced accuracy 0.71-0.77 against 0.74 for the plain paper prompt. Adding the
  computed numbers or the graph does not help on average; the shuffled graph scores highest (0.77), so the graph's structure is not what helps.
- Removing the explicit "numbers unchanged" lines changes little (0.76 -> 0.71).
- Every condition catches every misleading case (TPR 1.00); all errors are false alarms on clean cases. Qwen3-32B calls almost everything misleading.
- The rules prompt (different INSTRUCTIONS, same data) reaches 0.89. On this data the earlier "graph gain" is explained by the prompt
  instructions, not by the evidence structure, which answers the advisor's validity question.
- Limits: 19 cases, 3 models, one reviewer's labels, and a dataset where the no-AI rule is perfect. 12 runs, reported cost $0.0224.
