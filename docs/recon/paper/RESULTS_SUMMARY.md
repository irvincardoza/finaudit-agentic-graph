# Results summary: single source of truth (updated 2026-11-29, final AG2 matrix)

**Statistic rule.** The example is the unit of inference. Every comparison uses one of two tests:
- a paired sign-flip permutation test over per-example differences (averaged over models);
- a cluster bootstrap over cases.

Pooled McNemar over (model, example) pairs is **not** used: models share examples, so it is anti-conservative.

**Primary metrics.** Tasks 1-2 use balanced accuracy, with TPR and TNR always shown. Task 3 uses macro-recall. Lenient (fence-tolerant) parsing is primary; strict is reported alongside.

Generated reports: [docs/recon/reports/results/ag2](../reports/results/ag2/RESULTS.md) (final matrix), [docs/recon/reports/results/irvin_t1](../reports/results/irvin_t1/RESULTS.md), [docs/recon/reports/results/dev50](../reports/results/dev50/RESULTS.md), [docs/recon/reports/results/tns_dev50](../reports/results/tns_dev50/RESULTS.md). Paper numbers come only from [docs/recon/reports/paper/experimental_log.md](../reports/paper/experimental_log.md).

## AuditGraph v2 final matrix (2026-11-29; 6 models; known spend ≈ $9.2)

Panel: gpt-6.2-sol, claude-haiku-5.5, deepseek-v4-flash, gpt-oss-120b, llama-4-scout, qwen3-32b. Doc track = T1-X (n = 32) + T2-X (n = 30), bannered evidence-augmented setting. Task 3 = dev50 (DEV split: it informed the design). Holm over P1-P3.

| # | Finding | Evidence |
|---|---|---|
| A1 | **P1 is a significant loss.** ag2 − rules_doc2 = −0.060 balanced accuracy, CI [−0.095, −0.027], p = 0.001, Holm rejects; 1 of 6 models positive (MDE80 0.054). | primary.P1 |
| A2 | **P2 is a non-significant loss.** ag2_t3 − rules = −0.046 macro-recall, CI [−0.092, −0.002], p = 0.094; 0 of 6 models positive (MDE80 0.077). | primary.P2 |
| A3 | **The repair round causes most of the loss.** ag2 − ag2_norepair = −0.051, p = 0.0002 (doc). On the doc track, 116 of 372 model-example pairs were repaired. Repair turned 21 first-right answers wrong and fixed 2; most harms follow V1 challenges ("does not address the evidence") that flip a correct "holds up". The Task 3 counts are 6 vs 1. *Post-hoc diagnostic.* | repair |
| A4 | **Without repair, AG2 ties the comparators.** doc −0.009 (p = 0.54), Task 3 −0.015 (p = 0.44). *Post-hoc; it must not replace the pre-registered method.* | post_hoc |
| A5 | **The structure is not what helps.** Real vs shuffled edges: doc −0.019 (p = 0.12; ag2_shuf is the best doc condition, 0.701); Task 3 +0.026 (p = 0.12). Same strings, claim-centred vs flat: doc +0.001, Task 3 +0.028 (both n.s.). The decomposition fallback (AUDITGRAPH_V2.md §12, item 3) does not hold either: routing +0.013 (p = 0.64) and arithmetic +0.002 (p = 1.0). | secondary |
| A6 | **Guideline rules beat the paper baseline, consistently.** doc +0.117 (p = 0.027) and Task 3 +0.135 (p = 0.011), 6 of 6 models positive on both. *Post-hoc, uncorrected; it replicates 3b and 5 on a new panel.* | post_hoc |
| A7 | **The LLM decision adds value over the index alone on Task 3.** ag2_t3 − ag2_t3_implied (0-call label from the index) = +0.132, p = 0.002. | secondary |
| A8 | **AG2 removes v1's cue amplification, but not at equal accuracy.** On the 10 keyword-wrong Task 3 items, AG2 scores 0.700 against 0.733 for rules (v1: 0.482 vs 0.648 on an older panel). The right-wrong gap is 0.11 for AG2 and 0.12 for rules. | strata (keyword-cue) |
| A9 | **T2-X is at chance for every condition** (balanced accuracy 0.44-0.54, baseline 0.506). All doc-track signal is T1-X, where rules score 0.870 against 0.849 for the non-LLM shortcut. | doc_by_task |
| A10 | **Contamination is model-specific.** gpt-6.2-sol identifies the masked issuer in 32 of 32 Task 3 items and 46 of 50 Task 4 items; qwen3-32b in 0-1. Recognized items score higher on Tasks 3-4 for all conditions. | probe |
| A12 | **P3 (Task 4) is null.** ag2_t4 − rules = +0.011 set F1, CI [−0.014, +0.041], p = 0.49; 4 of 6 models positive (MDE80 0.040). All LLM conditions (0.22-0.27) beat the keyword (0.151) and majority-set (0.200) baselines. **Provisional:** the gold is the unreviewed restatement-table candidate set; the human pruning pass is pending. | primary.P3 |
| A13 | **On Task 4, claim-centred structure hurts.** It scores −0.022 against the flat twin with the same strings (p = 0.0015); ag2_t4_flat is the best Task 4 condition (0.273). Real vs shuffled edges: −0.003 (p = 0.69). | secondary |
| A11 | **Run-to-run variance at T = 0.7 is substantial.** Label-flip rates are 5-23% (doc) and up to 58% (Task 4 sets). Seed scores move ±0.05-0.10 around T = 0. | variance |

## Holds up

| # | Finding | Data | Evidence |
|---|---|---|---|
| 1 | Under AFB's single-class Tasks 1 and 2, a constant answer scores 1.000. AFB's Task 2 "accuracy" (0.041-0.245) is each model's positive-prediction rate. Table 2 mixes macro and binary F1. Task 3 gold explanations are lists of statutes, so ROUGE is mismatched. | AFB Tables 1-2 | [measurement audit](../benchmark/measurement_audit/AFB_MEASUREMENT_AUDIT.md) (arithmetic on the published tables) |
| 2 | The paper prompt is miscalibrated in opposite directions. On Task 1 it answers "doesn't hold up" 91.5% of the time (TPR 0.988, TNR 0.146). On Task 2 it almost never flags (TPR 0.052, TNR 0.964). AFB's design cannot see either bias. | irvin_t1 (human-reviewed, 8 models); tns_dev50 (11 models) | reports above |
| 3 | A one-sided multi-step prompt (`procedure`) is a threshold shift, not detection. **Re-scored with the BA labels:** Task 2 TPR goes from 0.05 (baseline) to 0.87, TNR from 0.97 to 0.20, and balanced accuracy changes by only +0.029 (CI [-0.05, +0.10], p = 0.93; 10 models, n = 10). | dev50, BA-reviewed gold (2026-11-28) | [docs/recon/reports/results/dev50_ba](../reports/results/dev50_ba/RESULTS.md) |
| 3b | With the BA labels, `rules` beats the paper baseline on Task 3: macro-recall +0.133, CI [+0.06, +0.20], p = 0.019 (15 models, n = 32). TNS-AuditGraph v1 ties `rules`: -0.006 (Task 3, p = 0.89) and -0.004 (Task 2, p = 1.0). | dev50, BA-reviewed gold | docs/recon/reports/results/dev50_ba |
| 4 | Strict JSON parsing measures formatting. Fenced JSON makes qwen3-32b, llama-4-scout, mistral-small and gemma-4-26b 100% strict-invalid and claude-haiku-5.5 68% strict-invalid; lenient parsing brings all of them to 0-7%. | all runs | docs/recon/paper/notes/res.txt |
| 5 | `rules` (the 1-call guideline prompt) beats the paper baseline on Task 1: +0.235 balanced accuracy, cluster-bootstrap CI [+0.144, +0.316], sign-flip p = 0.004 (n = 22). | irvin_t1 | docs/recon/reports/results/irvin_t1 |
| 6 | The deterministic filing red flags (ICFR, Beneish ratios, auditor change, regulatory mentions) do not separate the classes on their own. | doc track | [DOC_TRACK.md](../method/DOC_TRACK.md) |

## Caveats that must appear next to these numbers
- **Task 1 shortcut.** The non-LLM rule "numbers unchanged → holds up" scores 0.833 on irvin_t1 and 0.882 on irvin_t1_v2 under the earlier audit's definition (the explained line is unchanged). Under the stricter definition in `scripts/recon/analysis/summarize_ag2.py` (no restated line changed), it scores 0.849 on irvin_t1_v2. Report both, with their definitions. Only 4 of the 17 holds-up cases have changed numbers. Every Task 1 table must report this shortcut and the numbers-changed subset.
- **Input sufficiency.** The BA marked all 12 dev50 Task 2 passages "not answerable from the passage alone". Passage-only Task 2 is largely underdetermined.
- **Single annotator.** Irvin labelled alone, with the LLM draft visible. Nick (the BA) reviewed dev50 alone. No inter-annotator kappa exists yet.

## Withdrawn (do not cite)

| Claim | Why it was withdrawn |
|---|---|
| "TNS-AuditGraph significantly beats baseline": T2 +10 (p = 0.031), T3 +25 (p = 0.0035) | Pooled McNemar. Example-level: T2 audit_graph +0.053 (p = 0.43); vs `rules` -0.015 (T2) and +0.044 (T3). irvin_t1 audit_graph vs rules -0.040, CI [-0.13, +0.06]. The T2 "win" is one KHC example. |
| 0% hypothesis laundering, 100% citation precision | True by construction: the check never fired before revision, and precision only tests that a cited ID exists. |
| E-C3 "capability threshold" (large reasoning models gain from context) | Per-model n = 12, models chosen post hoc; the pooled test gives +6 (p = 0.26). |
| "Calibrating thresholds converts ROC-AUC into accuracy gains" | Never tested; Task 2 AUC is 0.52. |
| Any "beats AuditFraudBench" score comparison | We do not have AFB's data. Only the critique and the new benchmark are valid. |

## Open: results that do not exist yet
- Task 4 (new, `task4_v1`, 50 items). Shortcut baselines on the unreviewed candidates: keyword F1 0.151, majority set 0.200. No model result exists yet. The gold needs the human pruning pass first.
- P2 on the frozen issuer-disjoint Task 3 TEST split (68 items): it needs the BA's batch_02 review imported; then `t3t` configs are generated and need a fresh cost approval.
- The dev50 re-score with the BA labels is now generated by `scripts/recon/analysis/rescore_dev50_ba.py`. Lenient parsing projects the v1 graph deciders' extra keys to the two task keys; strict is reported as well. Under strict, v1's fenced and extra-key answers score 0 for 4 models: that is the known v1 verifier-bypass defect, not judgment.
