# Paper Roadmap: Going Beyond AuditFraudBench with `TNS-AuditGraph` (updated 2026-11-21)

Every model score referenced below is on **UNREVIEWED** LLM-drafted development examples (`v2_draft` n=14; `dev50` n=51; AGENTS.md rule 2). Nothing here is a publishable benchmark claim until human review is imported via `afb review-import`.

---

## 0. Empirical Findings That Shape the Paper's Thesis

### 0a. Why AuditFraudBench's Binary Metrics Are Broken (confirmed on `v2_draft` & `dev50`)
* On AuditFraudBench (arXiv:2606.08345v1), Tasks 1 and 2 are **100% positive** by construction (`n=34` T1, `n=294` T2). Therefore a trivial constant answer ("misleading") scores **1.000 accuracy**, and published Task 2 accuracies (`0.041–0.245`) merely measure each model's positive-prediction rate (TPR) with zero measurement of specificity (TNR).
* Our 12-model `dev50` matrix ([docs/recon/reports/results/dev50/RESULTS.md](../reports/results/dev50/RESULTS.md), 53/54 runs, \$4.94) confirmed this directly:
  * One-sided `procedure` (AuditProc) raised Task 2 TPR by **+0.86**, but collapsed TNR on matched clean/corrected controls by **−0.73** (net balanced accuracy only `+0.06`).
  * On Task 3, `procedure`'s 59%-accurate `rule_hint` caused **40/42** regressions (strict McNemar `−21`, $p=0.042$ worse than baseline).
  * Single-call `rules` improved true discrimination on Tasks 1–2 (T1 bal. acc `+0.23`, T2 bal. acc `+0.10`, MCC `+0.27`, McNemar `+14`, $p=0.009$) without collapsing TNR.

### 0b. First Evaluation of `TNS-AuditGraph` Across 11 Models ([docs/recon/reports/results/tns_dev50/RESULTS.md](../reports/results/tns_dev50/RESULTS.md), 52/54 runs, \$2.21)
Implemented in `src/finaudit/recon/graph/` ([docs/recon/method/TNS_AUDIT_GRAPH.md](../method/TNS_AUDIT_GRAPH.md)) and evaluated across 10 open-weight models spanning **7 labs (9B–120B, dense + MoE, reasoning OFF/ON)** plus `gpt-6-luna`:
* **Fixes both `procedure` regressions:** Task 2 TNR restored to **0.964** while significantly beating `baseline` (`+10` to `+13` lenient, $p \le 0.031$); Task 3 beats `baseline` by **`+25` ($p=0.0035$, `graph_hierarchy`)** and **`+20` ($p=0.031$, `audit_graph`)** strict (`+16` lenient) and raises gated ROUGE-L from `0.135` → **`0.154`/`0.150`**.
* **Provenance & anti-hallucination:** Mechanical quote-grounding caught and dropped **265 hallucinated LLM extractions** (`111` entities + `154` stated relations); explicit Tier-3 tagging yielded **0.0% hypothesis laundering** and **100% citation precision**; bounded revision fixed **85.8%** (T3) and **51.5%** (T2) of verifier defects, cutting Task 2 unsupported claims **6× (`0.071 → 0.012`)**.
* **Cross-document `E-C3` (`audit_graph_ext`, isolated table) reveals a capability threshold:** Contemporaneous original-filing context (zero AAER/restatement leakage) yielded large Task 2 gains on **large reasoning models** (`gpt-oss-120b` ROC-AUC `0.53 → 0.73`, MCC `0.24 → 0.37`; `nemotron-3-super-120b` Bal. Acc `0.47 → 0.69`, MCC `-0.08 → 0.37`; `gpt-6-luna` MCC `0.25 → 0.38`; `qwen3-32b-r` ROC-AUC `0.53 → 0.67`) while distracting small/non-reasoning models (`deepseek-v4-flash`, `qwen3-32b` off, `gpt-oss-20b`).
* **Two actionable fixes before the frozen test set:**
  1. **Calibrate binary thresholds:** Mitigating hypotheses pushed `audit_graph` into conservative predictions on Tasks 1–2 (Task 1 ROC-AUC reached **0.69–0.72** despite `0.14` TPR). Calibrating the operating point on dev converts ROC-AUC directly into Balanced Accuracy & MCC gains over 1-call `rules`.
  2. **Prevent fenced-JSON verifier bypass:** 4 open-weight models (`qwen3-32b`, `gemma-4-26b`, `llama-4-scout`, `mistral-small-2603`) wrapped JSON in markdown fences, causing strict Step-2 parsing to exit before verification/revision ran.

---

## 1. What AuditFraudBench Does and Where It Is Weak (verified against arXiv:2606.08345v1)

* 295 filings, 84 companies, 84 AAERs; T1 = 34, T2 = 294, T3 = 295. T3 imbalance: RT 110, AE 107, ED 37, ND 23, ES 18 (Table 1 counts also disagree with Figure 2 row percentages).
* Labels extracted by DeepSeek with rule + spot checks; **no** inter-annotator agreement, annotator count, temporal split, or contamination analysis.
* T1 and T2 are single-class (100% positive); T1 scores `0.971–1.000` (trivial), T2 `0.041–0.245` (pure bias/TPR), T3 `0.420–0.522` vs. majority baseline `0.373`.
* Printed Table 2 F1s mix two incompatible conventions across model families ([docs/recon/benchmark/measurement_audit/TABLE2_CONSISTENCY.md](../benchmark/measurement_audit/TABLE2_CONSISTENCY.md)).
* Task 3 gold explanations list violated statutes, yielding near-zero ROUGE (`0.00–0.17`) against mechanism explanations.

---

## 2. Prior Art Positioning

| Work | What it is | Gap we fill |
|---|---|---|
| Amin & Aßenmacher, FinNLP@EMNLP 2025 ([pdf](https://aclanthology.org/2025.finnlp-2.10.pdf)) | AAER firm-year labels on 94,922 MD&A sections; temporal split; non-LLM classifiers | Firm-year only, not passage- or mechanism-level; no LLMs. *(Do not claim "first public AAER text dataset".)* |
| EDINET-Bench, ICLR 2026 ([arXiv:2506.08762](https://arxiv.org/pdf/2506.08762)) | Japanese fraud detection (534 fraud / 555 non-fraud), ROC-AUC + MCC | Not SEC/US-GAAP; unverified clean negatives; no mechanism or evidence-span labels |
| FinFraud-Real / AuditAgent, ICAIF 2025 ([arXiv:2510.00156](https://arxiv.org/html/2510.00156v1)) | 1,570 CSRC (China) cases, cross-report evidence localization; no IAA reported | China/CSRC only; no SEC US-GAAP span-grounded benchmark |
| EvasionBench ([arXiv:2601.09142](https://arxiv.org/html/2601.09142v2)) | Multi-LLM drafting + tie-break + separate human gold set | Annotation-pipeline precedent we adopt |

**Surviving novelty claim:** (1) Formal measurement audit of AuditFraudBench; (2) the first **SEC/US-GAAP, control-matched, passage-grounded, mechanism-level** fraud-judgment benchmark with human-verified labels, reported Cohen's κ, temporal/contamination split, and `input_sufficient` annotations; and (3) **`TNS-AuditGraph`**, a reusable 3-tier neuro-symbolic provenance graph with mechanical quote grounding, anti-hypothesis-laundering verification, threshold-free ROC/PR-AUC evaluation, and leakage-safe cross-document (`E-C3`) auditing.

---

## 3. Core Paper Contributions & Ablation Ladder

1. **Measurement audit of AuditFraudBench** (`afb table2-check`, `docs/recon/benchmark/measurement_audit/AFB_MEASUREMENT_AUDIT.md`, threshold-shift proof on matched controls).
2. **Human-verified contrastive SEC benchmark (~250–300 items):**
   * **Task 3 (~130–150 items):** `batch_02` (98 drafts) + ~50 new stratified orders (≥20 per category).
   * **Task 2 (~80–100 items):** ~40–50 misleading passages paired with contrastive controls (same-issuer restated/corrected narratives for the *same period* + matched clean SIC peers) and an `input_evidence_sufficient` split.
   * **Task 1 (~40–50 items):** balanced misleading vs. T1-R3 / T1-R7 controls.
   * **Quality gates:** ~25% double-annotated (~65–75 items) for Cohen's κ, verified verbatim evidence spans, temporal pre/post-cutoff tags, and a memorization probe.
3. **`TNS-AuditGraph` Method & Full Ablation Ladder (same frozen examples):**
   * **Primary (task-visible inputs only):** `C0 baseline` → `rules` (1-call codebook) → `C1 graph_facts` → `C2 graph_hierarchy` → `C3 audit_graph` (+ `concepts` & `procedure` baselines).
   * **Evidence-augmented (reported in its own separate table):** `E-C3 audit_graph_ext` (contemporaneous original-filing context, zero AAER/restatement leakage) quantifying *when* passage-only auditing hits an information ceiling and *which* models can exploit cross-section evidence.
4. **Evaluation beyond ROUGE:** Balanced accuracy (95% bootstrap CI), Gorodkin MCC, TPR/TNR/predicted-positive rate, **ROC-AUC & PR-AUC**, deterministic unsupported-claim rate, quote-grounding rate, citation precision, and hypothesis-laundering before/after revision.

---

## 4. What Is Still Pending Before Submission

1. **Human review (0 reviewed right now — #1 blocker):** Import human decisions for `dev50` + `batch_02` + new T1/T2 pairs via `afb review-import`; double-annotate ~25% and compute per-task Cohen's κ; freeze and hash the test split.
2. **Two targeted `TNS-AuditGraph` fixes:** (a) Calibrate T1/T2 binary thresholds on dev so `audit_graph`'s ROC-AUC gain beats `rules` on Balanced Accuracy & MCC; (b) eliminate markdown-fence verifier bypass on Gemma/Mistral/Llama/Qwen3-32B.
3. **Contamination & temporal split:** Add `aaer_date` cutoff tagging + a lightweight memorization probe ("identify issuer / AAER from passage") and report pre- vs. post-cutoff metrics.
4. **Evidence-span localization metric** (scoring cited `S*` quote offsets against verified AAER/filing spans) & NLI/human-validated explanation faithfulness check on a reviewed subset.
5. **Resolve 1 open lead:** ADM AAER release number (`data/recon/curation/archive/candidates/LEADS_VERIFIED.md`).

---

## 5. Schedule to Mid-December

| Window | Data & Human Review | Method & Evaluation | Writing |
|---|---|---|---|
| **Nov 22–28** | Freeze guideline v1; start human review of `dev50` (51) + `batch_02` (98); collect ~40 new matched T2 pairs (same-period restated + clean SIC peers) & ~30 T1 items | Fix `audit_graph` threshold conservatism & fenced-JSON verifier bypass; verify gain on `dev50` | Related work + AuditFraudBench measurement-audit section |
| **Nov 29–Dec 5** | Complete human review to ~250–300 items; double-annotate ~70 items; compute Cohen's κ; adjudicate; **freeze & hash test split** | Implement temporal cutoff tags, memorization probe, and span-localization F1 | Dataset section, data card, `TNS-AuditGraph` method section |
| **Dec 6–11** | – | Run frozen test-set matrix (~6–8 open-weight + frontier models × `C0`, `rules`, `C1`, `C2`, `C3`, separate `E-C3`); paired McNemar, ROC/PR curves, error analysis | Results, scaling/reasoning analysis, E-C3 capability threshold |
| **Dec 12–15** | Release package (code, frozen data/specs, data card) | Final tables & Mermaid figures (`afb graph-inspect --mermaid`) | Limitations, ethics, ARR Responsible NLP checklist, polish |
