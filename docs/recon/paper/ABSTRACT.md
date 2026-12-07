# Abstract (draft v2, 2026-11-28)

Result slots are written as [R#]. They are filled only from `docs/recon/reports/results/ag2/RESULTS.md` after the frozen runs.

## Working title
**Accounts, Not Answers: Auditing LLM Fraud Judgment with Restatement-Grounded Tasks and Account-Hub Evidence Graphs**

## Abstract (≈200 words)
Benchmarks for LLM audit judgment over SEC enforcement cases report that models detect misleading disclosures. We show
that AuditFraudBench, the main such benchmark, cannot measure this: its two binary tasks contain only positive
instances, so a constant answer scores 100% and "accuracy" equals a model's rate of saying "misleading".

We rebuild the evaluation around the object auditors actually reason about, the **account**. The tasks are:
- **attribution under restatement**, with numbers-changed and driver-survival strata;
- **cross-section misleading-narrative detection** over the same filing;
- **fraud-mechanism classification**;
- **misstatement localization**, a new task whose gold comes from issuers' own restatement tables and is checked by a human.

Every binary task is human-verified and has matched controls, and we report shortcut baselines.

We then introduce **AuditGraph**. Code segments a filing into ID-anchored units, links them through account hubs and
computes all arithmetic. An LLM adds only closed-vocabulary, typed evidence edges. The decider reads a claim-centred
audit graph instead of raw text. Ablations hold the information fixed (flat and edge-shuffled twins with identical
strings) to separate the value of structure from that of retrieval.

Across six open and frontier models, [R1: P1 doc-track result], [R2: P2 Task 3], [R3: P3 Task 4], while prompting
gains on the original tasks [R4: shrink to threshold shifts / shortcuts]. We release the tasks, the annotations and the
code.

## Why this framing (self-assessment against an ACL area chair's checklist)
| Axis | What makes it strong | Remaining risk |
|---|---|---|
| Benchmark | Construct-valid two-class tasks; human verification; restatement-grounded Task 4 gold with provenance; shortcut and partial-input baselines; input-sufficiency strata | κ still missing; Task 1 has few numbers-changed holds-up cases |
| Technical | Deterministic spine + closed-vocabulary typed edges + symmetric verifier; example-clustered pre-registered tests; information-matched ablations | Small n per task (30-68); power must be stated |
| Clarity | One concept, **accounts**, ties all four tasks to one representation (account hubs) | Four tasks in 8 pages: Task 4 must earn its page |
| Novelty | First restatement-grounded misstatement-localization task; first information-matched test of graph structure for financial-document judgment | If ag2 ≈ ag2_flat, the novelty claim moves to the tasks and the decomposition (fallback in AUDITGRAPH_V2.md §12) |

## One-sentence contributions (for the introduction)
1. A measurement audit of AuditFraudBench, showing single-class tasks, mixed F1 conventions and a threshold-shift artefact.
2. Four account-centred tasks with human-verified, control-matched data, including a new restatement-grounded localization task.
3. AuditGraph, an account-hub filing graph with an ID-anchored LLM index, and an ablation ladder that separates routing, arithmetic, index information and structure.
4. An honest empirical picture: [R5].
