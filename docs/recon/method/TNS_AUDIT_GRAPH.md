# Tiered Neuro-Symbolic Audit Graph (TNS-AuditGraph)

Status: **AuditGraph v1, frozen** (it reproduces the reported tns_dev50 and irvin_t1 runs). It is superseded by [AuditGraph v2](AUDITGRAPH_V2.md). Under example-clustered tests v1 ties the 1-call `rules` prompt; the earlier pooled-McNemar significance claims are withdrawn (see [RESULTS_SUMMARY](../paper/RESULTS_SUMMARY.md)).

Package: `src/finaudit/recon/graph/` (`schema.py`, `builder.py`, `prompts.py`, `verifier.py`, `pipeline.py`).

## 1. Motivation: Why TNS-AuditGraph?

Empirical diagnostics on the 41 completed `dev50` runs of our earlier branch (`daksh/audit-and-method`) revealed three concrete failure modes in standard prompting and multi-step LLM pipelines:

1. **Confirmation-bias threshold shift on Task 2:** One-sided "skeptical auditor" analysis (`procedure`) inflated TPR (`0.02 -> 0.79`) by collapsing specificity on matched clean/corrected controls (`TNR 1.00 -> 0.35`, lowering MCC below 1-call `rules`).
2. **Rule-hint anchoring on Task 3:** Feeding a 59.1%-accurate deterministic label override (`suggest_category`) into the Task 3 decision step caused **40 of 42** regressions where `procedure` broke baseline-correct predictions (net `-19`, strict McNemar $p = 0.032$).
3. **Hypothesis laundering & ungrounded claims:** Standard prompts blend directly quoted source facts, arithmetic derivations, and speculative inferences into one prose rationale; baseline Task 2 explanations stated ungrounded amounts/periods on **20.2%** of examples.

**TNS-AuditGraph** addresses all three with a reusable, domain-auditable neuro-symbolic architecture built directly from `docs/recon/archive/EXTENSION_DESIGN.md`.

## 2. Formal Three-Tier Provenance Model

Every example is represented as a typed `AuditGraph` (`Document -> Section -> Passage/Table`) whose claims are **strictly partitioned into three non-mergeable tiers**:

| Tier | Name | Origin | Grounding / Verification Invariant | Eligible in `evidence_used`? |
|---|---|---|---|---|
| **Tier 1** | `stated` (`S*`) | Deterministic table facts + LLM-extracted triples | Must match a verbatim span in a source passage via `verify_quote()`; unverified LLM proposals are **dropped and counted**. | **Yes** (only if `verified = True`) |
| **Tier 2** | `normalized` (`N*`) | **100% deterministic symbolic rules (zero LLM)** | Exact arithmetic deltas, YoY changes, zero-adjustment control detection (T1-R7), balanced quantification/framing/caveat profiles (T2), mechanism cues + overlap-conflict edges without forced label overrides (T3), and cross-passage anchor links (E-mode). | **Yes** |
| **Tier 3** | `hypothesis` (`H*`) | LLM-inferred candidate connections (`<= K`, default `K = 6`) | **Balanced two-sided generation** for binary Tasks 1–2 (`challenge` AND `mitigating` hypotheses); must cite valid `S*`/`N*` IDs (never dangling IDs or other `H*` nodes, else `status = "rejected"`). Rendered with explicit tag `HYPOTHESIS — NOT A SOURCE FACT`. | **NEVER** (citing `H*` triggers `hypothesis_laundering` defect) |

### Honest Hierarchy Degeneracy
When a task input is a single isolated paragraph (e.g., primary Task 2), `graph.hierarchy_degenerate` is recorded as `True` and surfaced in diagnostics—never pretending a single passage possesses multi-section document structure.

### Mechanical Anti-Hypothesis-Laundering Verifier (`graph/verifier.py`)
After the adjudication step outputs `{<task_label_key>, explanation, evidence_used, unsupported_hypotheses, confidence}`, the deterministic verifier mechanically checks:
1. **`hypothesis_laundering`:** rejects any `evidence_used` entry naming a `H*` ID or declaring `tier = "hypothesis"`.
2. **`unknown_or_unverified_evidence_id` & `tier_mismatch`:** enforces exact ID and tier integrity against `graph`.
3. **`check_explanation` grounding:** flags any amount or period in the explanation absent from (and not arithmetically derivable from) the source inputs + deterministic numeric pool, plus label-explanation contradictions.
4. **Symbolic arithmetic consistency (Task 1):** flags `attribution_correct = false` when every aligned financial item has exact zero restatement adjustment (`arith_all_items_unadjusted`, T1-R7).

Only when concrete mechanical defects exist does TNS-AuditGraph invoke a **bounded revision loop** (`<= R` rounds, default `R = 1`, max `2`), accepting a revision **strictly iff** it parses validly and lowers the defect count. Strict parsing fairness is preserved: unparseable Step 2 JSON is passed through raw and counted as invalid, never silently repaired.

## 3. Clean Ablation Ladder (Same Frozen Examples & Metrics)

| Condition | `[method].name` | Calls / ex | What is active | Evidence scope |
|---|---|---:|---|---|
| **C0** | `baseline` | 1 | Paper Appendix D prompts verbatim | Task-visible only |
| **C1** | `graph_facts` | 1 | Paper prompt + deterministic Tier 1 & Tier 2 symbolic graph + concise rules | Task-visible only |
| **C2** | `graph_hierarchy` | 2 | Hierarchy + LLM quote-grounded `stated` extraction + Tier 2 `normalized` -> decision | Task-visible only |
| **C3** | `audit_graph` | `2..2+R` | Full 3-tier graph (`stated` + `normalized` + balanced `challenge`/`mitigating` `hypotheses <= K`) + mechanical anti-laundering verifier + bounded revision (`<= R`) + calibrated `confidence` | Task-visible only |
| **E-C3** | `audit_graph_ext` | `2..2+R` | Same as C3 + retrieved **contemporaneous original-filing passages** (same filing date or earlier; AAERs, 10-K/A, 10-Q/A, and `label_support` sources strictly refused) | **Evidence-augmented (E); explicitly bannered, NEVER pooled in primary table** |

## 4. Evaluation Metrics Added on This Branch

In addition to strict/lenient accuracy, 3-universe macro-F1, balanced accuracy with 95% bootstrap CIs, Gorodkin MCC, TPR/TNR/predicted-positive rate, and ROUGE-1/L (conditional & gated):
* **Threshold-free discrimination (`evaluation/metrics.py`):** exact **`roc_auc`** and **`pr_auc`** (average precision) computed from continuous `confidence_positive` scores (decoupling decision threshold calibration from true discriminative power).
* **Graph provenance & faithfulness diagnostics (`experiments/evaluate_run.py`):**
  * `mean_entity_grounding_rate` & `mean_stated_grounding_rate` (verified / proposed LLM items),
  * `laundering_rate_before` vs. `laundering_rate_after` revision,
  * `mean_citation_precision`,
  * `revision_trigger_rate`, `revision_accept_rate`, `revision_flip_rate`,
  * `any_unsupported_rate` (hallucinated amounts/periods).

## 5. Standalone Usage (CLI & Python API)

### Inspect any example's deterministic graph (offline, zero API calls)
```bash
PYTHONPATH=src uv run --no-sync afb graph-inspect data/recon/dev50 ex_case_sncr_aaer4302_t1
PYTHONPATH=src uv run --no-sync afb graph-inspect data/recon/dev50 ex_case_rol_aaer4294_t2 --mermaid
PYTHONPATH=src uv run --no-sync afb graph-inspect data/recon/dev50 ex_case_sncr_aaer4302_t2 --evidence-augmented
```

### Offline dry-run end-to-end (synthetic fixture)
```bash
PYTHONPATH=src uv run --no-sync afb make-fixture --out data/recon/fixtures/synthetic
PYTHONPATH=src uv run --no-sync afb run configs/recon/experiments/synthetic/synthetic_audit_graph.toml --dry-run --allow-unreviewed-dev
```

### Plan a real run (cost estimate only; live calls require `--live --confirm-plan <ID>` + explicit approval)
```bash
PYTHONPATH=src uv run --no-sync afb plan configs/recon/experiments/archive/tns_graph/dev50_c3_audit_graph.toml --allow-unreviewed-dev --model openai/gpt-4.1 --live-pricing
```

### Standalone Python API (for external financial auditing workflows)
```python
from afbrecon.graph import build_deterministic_graph, ground_llm_graph, verify_graph_decision, run_audit_graph

g = build_deterministic_graph("task2", {"passage": "Revenue increased 12% due to strong demand..."})
print(g.render_tiered_context())
print(g.to_mermaid())
```

## 6. Path to a Mid-December ACL Submission (~250–300 Human-Verified Items)

1. **Pilot validation on `dev50` (with explicit budget approval):** Run `C1` (`graph_facts`), `C2` (`graph_hierarchy`), `C3` (`audit_graph`), and `E-C3` (`audit_graph_ext`) across 4–6 models on `dev50` and verify empirically that balanced `audit_graph` fixes both the Task 2 TNR collapse and the Task 3 anchoring regression while improving ROC-AUC, MCC, and citation/faithfulness metrics.
2. **Human-verified benchmark (~250–300 items):**
   * Review `batch_02` + new stratified Task 3 orders (~130–150 items, ≥20 per class).
   * Build ~80–100 matched Task 2 pairs (same-issuer *restated/corrected* narratives for the same period + matched clean SIC peers) with an `input_sufficient` flag to quantify the primary vs. `E-C3` information ceiling.
   * Build ~40–50 balanced Task 1 items (misleading + T1-R3/T1-R7 controls).
   * Double-annotate ~25% (~65–75 items) via `afb review-export` / `afb review-import` to report per-task **Cohen's $\kappa$**, then freeze and hash the test split.
3. **Contamination & temporal robustness:** Tag AAER dates relative to model training cutoffs and run a lightweight entity/AAER recognition probe to separate audit reasoning from memorization.
