"""Arithmetic consistency check of the PUBLISHED Table 2 (context only, not a target).

Table 1 says all 34 Task 1 and all 294 Task 2 gold labels are single-class (all "misleading").
With single-class gold and a model that only ever errs by predicting the other label,
precision of the gold class is 1, so with accuracy a:
    B: binary positive-class F1 (= macro over gold-present labels only) = 2a/(1+a)
    A: macro-F1 over labels present in gold U predictions (sklearn default) = a/(1+a) for a<1, 1 for a=1
Comparing these with the printed F1 shows which convention each row is consistent with.
This is an inference from published numbers, not a statement by the authors.

TABLE2 below was transcribed from the PDF text layer (pdftotext) of arXiv:2606.08345v1, page 8.
"""
from __future__ import annotations

from typing import Any

# model -> task -> (acc, f1, r1c, rLc, r1g, rLg)
TABLE2: dict[str, dict[str, tuple[float, ...]]] = {
    "Deepseek-v4-flash": {"task1": (1.000, 1.000, .235, .171, .235, .171), "task2": (.065, .061, .285, .205, .018, .013), "task3": (.420, .355, .138, .114, .058, .048)},
    "Deepseek-v4-pro": {"task1": (.971, .493, .209, .148, .203, .144), "task2": (.058, .055, .254, .192, .015, .011), "task3": (.495, .319, .129, .112, .064, .055)},
    "GPT-5.5": {"task1": (1.000, 1.000, .249, .172, .249, .172), "task2": (.041, .039, .281, .195, .011, .008), "task3": (.522, .484, .102, .093, .053, .049)},
    "GPT-4.1": {"task1": (1.000, 1.000, .233, .159, .233, .159), "task2": (.061, .058, .274, .190, .017, .012), "task3": (.478, .320, .127, .105, .061, .050)},
    "Qwen3-8b-R": {"task1": (.971, .985, .190, .133, .184, .129), "task2": (.095, .174, .248, .186, .024, .018), "task3": (.512, .338, .109, .093, .056, .048)},
    "Qwen3-32b-R": {"task1": (.971, .985, .203, .144, .197, .140), "task2": (.245, .393, .258, .199, .063, .049), "task3": (.505, .334, .137, .120, .069, .061)},
    "Qwen3-8b": {"task1": (1.000, 1.000, .208, .148, .208, .148), "task2": (.041, .078, .304, .215, .012, .009), "task3": (.505, .362, .105, .097, .053, .049)},
    "Qwen3-32b": {"task1": (1.000, 1.000, .219, .149, .219, .149), "task2": (.058, .109, .272, .197, .016, .011), "task3": (.434, .271, .122, .103, .053, .045)},
}
N = {"task1": 34, "task2": 294, "task3": 295}
# Table 1 class counts vs the counts implied by Figure 2 row percentages (checked by hand,
# see docs/recon/benchmark/PROTOCOL.md section 7): same total, different composition.
TABLE1_CLASS_COUNTS = {"REVENUE_TIMING": 110, "ACCOUNTING_ESTIMATE": 107, "EXPENSE_DEFERRAL": 37,
                       "NARRATIVE_DISTORTION": 23, "EARNINGS_SMOOTHING": 18}
FIGURE2_IMPLIED_COUNTS = {"REVENUE_TIMING": 113, "ACCOUNTING_ESTIMATE": 106, "EXPENSE_DEFERRAL": 31,
                          "NARRATIVE_DISTORTION": 23, "EARNINGS_SMOOTHING": 22}


def analyze(tol: float = 0.0016) -> list[dict[str, Any]]:
    rows = []
    for model, tasks in TABLE2.items():
        for task in ("task1", "task2"):
            acc, f1, r1c, _, r1g, _ = tasks[task]
            n = N[task]
            k = round(acc * n)
            a = k / n
            # A: macro over labels present in gold U predictions (sklearn default labels=None);
            #    for a < 1 this equals macro over both declared labels.   B: binary / gold-only.
            macro = 1.0 if a == 1.0 else a / (1 + a)
            binary = 2 * a / (1 + a)
            matches = [
                name for name, val in (("A_macro_union_of_labels", macro), ("B_binary_or_gold_only", binary))
                if abs(val - f1) <= tol
            ]
            if len(matches) == 2:
                matches = ["indistinguishable (accuracy = 1.0)"]
            rows.append({
                "model": model, "task": task, "n": n, "implied_correct": k,
                "acc_integer_consistent": abs(a - acc) <= 0.0006,
                "printed_f1": f1, "expected_A": round(macro, 4), "expected_B": round(binary, 4),
                "f1_consistent_with": matches or ["neither"],
                "gated_equals_cond_x_acc": abs(r1c * a - r1g) <= 0.0015,
            })
    return rows


def render_markdown() -> str:
    lines = ["| model | task | n | k=acc*n | printed F1 | A: macro(gold∪pred labels) | B: binary / gold-only | consistent with | gated=cond*acc |",
             "|---|---|---|---|---|---|---|---|---|"]
    for r in analyze():
        lines.append(f"| {r['model']} | {r['task']} | {r['n']} | {r['implied_correct']} | {r['printed_f1']:.3f} | "
                     f"{r['expected_A']:.3f} | {r['expected_B']:.3f} | {', '.join(r['f1_consistent_with'])} | "
                     f"{r['gated_equals_cond_x_acc']} |")
    return "\n".join(lines)
