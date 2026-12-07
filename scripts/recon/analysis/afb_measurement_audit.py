"""What do trivial strategies score on AuditFraudBench's PUBLISHED test sets? (offline arithmetic; no data of the authors)

    .venv/Scripts/python -X utf8 scripts/recon/analysis/afb_measurement_audit.py     # -> docs/recon/benchmark/measurement_audit/AFB_MEASUREMENT_AUDIT.md

Inputs are only the paper's own Table 1 counts and Table 2 scores (transcribed in evaluation/table2_check.py).
Because Task 1 and Task 2 gold labels are all "misleading", accuracy there equals the rate at which a model answers
"misleading" (its TPR); specificity is unmeasured, and balanced accuracy / MCC are undefined (no negatives).
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))

from finaudit.recon.evaluation.table2_check import N, TABLE1_CLASS_COUNTS, TABLE2  # noqa: E402


def main() -> None:
    t3 = TABLE1_CLASS_COUNTS
    n3 = sum(t3.values())
    maj = max(t3.values())
    maj_acc = maj / n3
    maj_f1 = (2 * maj_acc / (1 + maj_acc)) / 5  # one class has P = maj_acc, R = 1; four classes have F1 = 0
    best = {t: max(v[t][0] for v in TABLE2.values()) for t in ("task1", "task2", "task3")}
    L = ["# AuditFraudBench measurement audit (arithmetic on the paper's own Table 1 / Table 2)", "",
         "Source: arXiv:2606.08345v1 Table 1 (class counts) and Table 2 (scores), transcribed in `src/finaudit/recon/evaluation/table2_check.py`. "
         "No data of the authors is used; these are consequences of the published numbers.", "",
         "| task | n | gold composition | trivial strategy | its score | best published model | gap |", "|---|---|---|---|---|---|---|",
         f"| Task 1 | {N['task1']} | 100% 'attribution incorrect' | always answer 'incorrect' | **1.000** accuracy | {best['task1']:.3f} | {best['task1'] - 1:+.3f} |",
         f"| Task 2 | {N['task2']} | 100% 'misleading' | always answer 'misleading' | **1.000** accuracy | {best['task2']:.3f} | {best['task2'] - 1:+.3f} |",
         f"| Task 3 | {n3} | RT {t3['REVENUE_TIMING']}, AE {t3['ACCOUNTING_ESTIMATE']}, ED {t3['EXPENSE_DEFERRAL']}, ND {t3['NARRATIVE_DISTORTION']}, ES {t3['EARNINGS_SMOOTHING']} | "
         f"always answer REVENUE_TIMING | {maj_acc:.3f} accuracy, {maj_f1:.3f} macro-F1 | {best['task3']:.3f} | {best['task3'] - maj_acc:+.3f} |", "",
         "## Consequences", "",
         "1. **Task 2 accuracy is a bias measurement.** With only positives, the published Task 2 accuracies (0.041-0.245) are each model's "
         "rate of answering 'misleading'. They say nothing about whether models can *distinguish* misleading from complete narratives: "
         "specificity is never measured. Any prompt that makes a model more suspicious will 'improve' Task 2, including one that flags everything.",
         "2. **Task 1 cannot separate models.** Every model scores 0.971-1.000, which a constant answer also reaches.",
         "3. **Task 3 headroom is modest and accuracy flatters it.** The best model is "
         f"{(best['task3'] - maj_acc) * 100:.1f} points above the majority class; macro-F1 (0.271-0.484) is well below accuracy for most models.",
         "4. **F1 conventions differ by model family** (see `docs/recon/benchmark/measurement_audit/TABLE2_CONSISTENCY.md`), so printed F1s are not comparable across rows.", "",
         "## Per-model Task 2 reading", "", "| model | published Task 2 acc | = rate of 'misleading' answers | implied 'not misleading' or invalid answers (of 294) |", "|---|---|---|---|"]
    for m, v in TABLE2.items():
        a = v["task2"][0]
        L.append(f"| {m} | {a:.3f} | {a:.3f} | {round((1 - a) * N['task2'])} |")
    L += ["", "**Fix (this project):** add matched negatives (same-issuer corrected or clean-period passages, same form) and report balanced accuracy, "
          "MCC, TPR and TNR (`evaluation/metrics.detection_metrics`). A constant answer then scores balanced accuracy 0.50 and MCC 0."]
    out = ROOT / "docs" / "recon" / "benchmark" / "measurement_audit" / "AFB_MEASUREMENT_AUDIT.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
