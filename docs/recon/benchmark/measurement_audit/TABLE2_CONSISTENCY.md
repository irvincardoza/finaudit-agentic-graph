| model | task | n | k=acc*n | printed F1 | A: macro(gold∪pred labels) | B: binary / gold-only | consistent with | gated=cond*acc |
|---|---|---|---|---|---|---|---|---|
| Deepseek-v4-flash | task1 | 34 | 34 | 1.000 | 1.000 | 1.000 | indistinguishable (accuracy = 1.0) | True |
| Deepseek-v4-flash | task2 | 294 | 19 | 0.061 | 0.061 | 0.121 | A_macro_union_of_labels | True |
| Deepseek-v4-pro | task1 | 34 | 33 | 0.493 | 0.492 | 0.985 | A_macro_union_of_labels | True |
| Deepseek-v4-pro | task2 | 294 | 17 | 0.055 | 0.055 | 0.109 | A_macro_union_of_labels | True |
| GPT-5.5 | task1 | 34 | 34 | 1.000 | 1.000 | 1.000 | indistinguishable (accuracy = 1.0) | True |
| GPT-5.5 | task2 | 294 | 12 | 0.039 | 0.039 | 0.078 | A_macro_union_of_labels | True |
| GPT-4.1 | task1 | 34 | 34 | 1.000 | 1.000 | 1.000 | indistinguishable (accuracy = 1.0) | True |
| GPT-4.1 | task2 | 294 | 18 | 0.058 | 0.058 | 0.115 | A_macro_union_of_labels | True |
| Qwen3-8b-R | task1 | 34 | 33 | 0.985 | 0.492 | 0.985 | B_binary_or_gold_only | True |
| Qwen3-8b-R | task2 | 294 | 28 | 0.174 | 0.087 | 0.174 | B_binary_or_gold_only | True |
| Qwen3-32b-R | task1 | 34 | 33 | 0.985 | 0.492 | 0.985 | B_binary_or_gold_only | True |
| Qwen3-32b-R | task2 | 294 | 72 | 0.393 | 0.197 | 0.393 | B_binary_or_gold_only | True |
| Qwen3-8b | task1 | 34 | 34 | 1.000 | 1.000 | 1.000 | indistinguishable (accuracy = 1.0) | True |
| Qwen3-8b | task2 | 294 | 12 | 0.078 | 0.039 | 0.078 | B_binary_or_gold_only | True |
| Qwen3-32b | task1 | 34 | 34 | 1.000 | 1.000 | 1.000 | indistinguishable (accuracy = 1.0) | True |
| Qwen3-32b | task2 | 294 | 17 | 0.109 | 0.055 | 0.109 | B_binary_or_gold_only | True |
