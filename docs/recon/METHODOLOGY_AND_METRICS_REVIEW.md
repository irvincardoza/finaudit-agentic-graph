# Methodology and metrics review (prepared for the advisor discussion)

Status: written 2026-11-23 from the paper PDF (arXiv:2606.08345v1), the merged repository, and the team chat. **No model was run for this
document.** Everything below marked *proposal* is untested. All labels in the repo are still UNREVIEWED under AGENTS.md rule 1.

## 1. What the paper chose to measure (and why that is a problem)

| Choice in the paper | What the paper says | What it means in practice |
|---|---|---|
| Accuracy, Precision, Recall, macro-F1 (§3.2) | "misinformation detection" metrics for all three tasks | Table 1: Task 1 has 34 items, Task 2 has 294, **all positive** ("all Task 1 instances involve attribution errors, and all Task 2 narratives are misleading"). Accuracy therefore equals recall. A model that always answers "misleading" scores 1.000 on both tasks. |
| Task 1 results near 1.000 | "should be interpreted carefully" | They concede the ceiling, but offer no negative controls to fix it. |
| Task 2 accuracy 0.04 to 0.245 | "all models perform poorly" | This is a recall figure on an all-positive set, so it measures how often the model says "misleading", not whether it can detect anything. No specificity can be computed. |
| macro-F1 in Table 2 | not defined | Values match two different formulas: F1 = a/(1+a) for the GPT and DeepSeek rows and 2a/(1+a) for the Qwen rows (for example 0.065 -> 0.061 and 0.041 -> 0.078). See `docs/recon/TABLE2_CONSISTENCY.md`. |
| ROUGE-1/L, "conditional" and "gated" | explanation quality | Conditional: scored only where the label is right (selection effect, no common base across models). Gated: zero for wrong labels. Their own error analysis (App. C) shows ROUGE penalises correct mechanisms because the Task 3 gold explanation lists **statutes** (§§ 13(b)(2)(A), Rule 12b-20), while models describe the accounting mechanism. ROUGE-1 is 0.00 for a correct diagnosis. |
| One run, temperature 0, no CIs, no significance tests | n/a | With n = 34 on Task 1 a single item is 2.9 points. Differences such as 0.971 vs 1.000 are one example. |
| No inter-annotator agreement; labels extracted by DeepSeek with spot checks | §2.2 | The "gold" is LLM-derived, then used to score LLMs. No Cohen's kappa. |

Their own appendix (C.3.4) names three failure patterns that matter for method design:
1. **Surface reasoning over mechanism** (Task 1, 3): right label by keyword match, thin rationale.
2. **Omission blindness** (Task 2): the model checks whether any sentence is false, not whether the passage is complete. Candid or self-critical language is read as a sign of honesty.
3. **Category-boundary confusion** (Task 3): Narrative Distortion is routed to Revenue Timing when the text says "fictitious sales", because that phrase is in the Revenue Timing definition.

## 2. What we measure instead, and where it is still weak

| Our practice | Reason | Remaining weakness |
|---|---|---|
| Balanced accuracy, MCC, TPR/TNR, constant-answer baselines, ROC-AUC/PR-AUC (Daksh) | fixes the all-positive ceiling; AUC separates threshold from discrimination | AUC needs a confidence score. Only graph conditions emit one, so baselines have none. |
| Strict parse is primary (invalid = wrong); fence-tolerant and lenient are separately named | separates format compliance from judgment | Strict rates still dominate Daksh's tables (for example baseline Task 1: 0.227 strict vs 0.477 lenient). Report both, never pick one silently. |
| Macro-F1 under both conventions (fixed vs represented classes) | the paper's mixed convention is unresolved | Fine for Task 3; irrelevant for binary tasks. |
| Unsupported-claim rate, claim-level audit, provenance audit | explanation faithfulness without ROUGE | Rules R1-R9 are deterministic and partly derived from the task definitions; they check input faithfulness, not external truth. |
| Matched negative controls (same issuer, corrected period) in `dev50` | gives Tasks 1 and 2 a negative class | `dev50` Task 1 has only 4 examples; Task 2 has 12 (7 positive, 5 controls). Far too few for any ranking. |

## 3. Reading the team's latest results honestly

**Irvin's 22 Task 1 cases (10 misleading, 12 holds-up) and the 83% (18/22) figure.**
- The majority-class baseline is 12/22 = 54.5%. Balanced accuracy and the two class rates were not reported.
- A 95% Wilson interval for 18/22 is roughly 0.61 to 0.93, so "83%" is compatible with a 61% model.
- One model, one prompt, one run. It cannot support "the prompt works well".

**Source confound in the new reviewed data (checked in `irvin-labelled-data/`).**
- Task 1, 32 cases: all 15 "doesn't hold up" come from AAER fraud cases; of the 17 "holds up", 12 are non-AAER honest restatements and 5 are AAER companies whose explained line was untouched (counts from the `aaer` field in the JSONL files). Label correlates with source type, so a model can score above chance from style and company-level knowledge rather than from reading the numbers.
- Task 2, 30 cases: **every misleading case is an AAER company and every not-misleading case is a non-AAER company** (15 vs 15). Strong models know many of these fraud cases (Hertz, Weatherford) from training data. A high score would not show passage-level detection.
- Fix (see §4): matched negatives from the same issuers (clean periods or corrected passages of the same filing type), which `dev50` already does for 5 items.

**Reviewer agreement is not independent evidence.** The reviewer agreed with the proposed label in 60 of 62 cases (97%) and the commits are authored "Claude". That pattern is what anchoring on an AI draft looks like. These labels should be treated as a single, anchored review until a second blind annotator labels the same items and kappa is computed.

**Daksh's `tns_dev50` table (n = 4 / 12 / 35 for Tasks 1 / 2 / 3, 11 models).** Balanced accuracy for Tasks 1 and 2 stays near 0.48 to 0.64 under every condition, and ROC-AUC is 0.52 to 0.69. The graph conditions change TPR and TNR in opposite directions (for example Task 1 TPR 0.955 -> 0.136, TNR 0 -> 0.818) at roughly constant balanced accuracy. That is a **threshold shift**, not better discrimination. "The graph helps" is not supported by these numbers; Daksh's own reply ("sort of but still missing some pieces") is the accurate reading. I could not open the claude.ai artifact linked in the chat (it returned only a title), so I have not seen the 22-case results he refers to.

## 4. Improved methodology (proposal, not run)

Principle: change one thing at a time, keep inference budget matched, and score on data where a constant answer fails.

### 4.1 Evaluation protocol v2 (no model calls needed to adopt)
1. **Primary metrics:** balanced accuracy, MCC and AUC with bootstrap or Wilson intervals; per-class TPR/TNR; accuracy only next to the constant baseline. Task 3: macro-F1 under both conventions plus the confusion matrix.
2. **Paired comparisons:** exact McNemar on the same items (`afb compare`), with an explicit statement of n and the minimum detectable effect. No ranking at n < ~100.
3. **Stratify by source type** (AAER-derived vs honest restatement; AAER company vs non-AAER company) and report the stratified score. A score that disappears inside a stratum is a confound.
4. **Replace ROUGE** with (a) claim-level support rate from `afb claim-audit` and (b) a 30-item human rubric (mechanism named: yes/no; correct mechanism: yes/no). Keep ROUGE only as a secondary column for comparison with the paper.
5. **Report format failures separately** from judgment errors (strict vs fence-tolerant), plus tokens and cost per condition.

### 4.2 Data design that makes the metrics meaningful
- Task 2: for every misleading passage, add a matched control from the same issuer and filing type (the clean period or the corrected passage), so AAER status stops predicting the label. `peer_of` already exists in Irvin's schema; use it consistently.
- Task 1: balance the "holds up" side across AAER and non-AAER sources, or stratify as above.
- Reviewer protocol: blind first pass without the AI proposal, a second independent annotator, adjudication, kappa (target 0.70). This is what the BA reviewer session is for.
- Split by company, not by example, so no issuer appears in both development and final test.

### 4.3 Method conditions worth testing (each targets a failure the paper itself reports)
| Failure (paper App. C.3.4) | Candidate condition | Calls | Control it must beat |
|---|---|---|---|
| Omission blindness, Task 2 | Replace "is any statement false?" with a completeness question: *what material information would a reader need about this performance claim that the passage does not give?* then decide. Task 2 input stays passage-only (AGENTS.md rule 3). | 1 | Same prompt length with a neutral instruction (format control) |
| Threshold shift without discrimination (our data) | Elicit a calibrated probability, fix the decision threshold on development data only, report AUC and balanced accuracy at that threshold | 1 | Baseline at its default threshold |
| Keyword anchoring, Task 3 | The documented tie-break rules (GAAP line item vs operational metric; non-GAAP; target-driven reserves), no category hints from rules, because `suggest_category` caused 40 of 42 regressions in Daksh's `procedure` run | 1 | Baseline and `rules` |
| Unsupported numbers in explanations | Targeted verification extension: extract claims, run deterministic checks R1-R9, at most one evidence-constrained revision (`docs/recon/VERIFICATION_EXTENSION_SPEC.md` is still to be written) | 1 + 1 | Matched-call self-review |

Each condition is compared with the original baseline and with a call-matched control, on frozen unreviewed development data first, then once on the reviewed split.

### 4.4 What we should not claim
No improvement over the baseline, no model ranking, and no comparison to the paper's Table 2 (different data, labels and size). All current scores are on UNREVIEWED or single-reviewer data.

## 5. Questions to settle with the advisor
1. Is a single-reviewer label set (Irvin's) acceptable for development use, with the BA reviewer and a second annotator required before any formal number?
2. Do we keep the paper's all-positive Task 1/2 definition for comparability, or report both (paper-style and matched-control)?
3. Which explanation metric will the paper use in place of ROUGE?
4. Budget: which of the §4.3 conditions to run first (the recommendation is the Task 2 completeness prompt plus its format control, about one call per example).
