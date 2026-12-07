# Extension design: hierarchical graph + bounded agent (IMPLEMENTED as `TNS-AuditGraph`)

> **Status update (2026-11-21):** This design is now **implemented, offline-tested, and dev-evaluated** as
> **`TNS-AuditGraph`** in `src/finaudit/recon/graph/` (`graph_facts`, `graph_hierarchy`, `audit_graph`, and
> leakage-guarded `audit_graph_ext`). See [`docs/recon/method/TNS_AUDIT_GRAPH.md`](../method/TNS_AUDIT_GRAPH.md) for the implemented
> specification and [`docs/recon/reports/results/tns_dev50/RESULTS.md`](../reports/results/tns_dev50/RESULTS.md) for the
> 11-model `dev50` ablation results. The original architecture specification below is preserved for reference.

Editable diagram: [`extension_architecture.mmd`](extension_architecture.mmd) (Mermaid text; edit in any editor, render
with the Mermaid live editor or GitHub).

## 1. Principle: same task-visible evidence in every primary comparison
| Task | Primary-comparison evidence (unchanged) |
|---|---|
| 1 | reported figures, restated figures, management explanation |
| 2 | the supplied passage only |
| 3 | the misconduct description |

Anything beyond that (other parts of the same filing, other filings, XBRL facts, AAER text) is a **separately labelled
evidence-augmented condition (E)** and is never mixed into the primary result. If only a passage is supplied there is no
document structure to exploit: the hierarchy then has one passage node and C2 degenerates to C1; we do not pretend otherwise.

## 2. Hierarchy and graph
`Document → Section → Subsection → Passage/Table → Fact/Claim`, each node with `node_id`, `source_id`, `char_start/char_end`
(extracted-text offsets, versioned by `text_sha256`), `page`, `section`.

Entity types: `Person`, `Organization`, `Subsidiary`, `Account`, `Transaction`, `Amount`, `Date`, `ReportingPeriod`, `Policy`, `Disclosure`.

Relations carry a **tier** and are never merged across tiers:
| Tier | Meaning | Required fields |
|---|---|---|
| `stated` | directly stated in a quoted span | `evidence_ids` (verified quote) |
| `normalized` | deterministic transform of stated facts (unit scaling, period alignment, arithmetic) | `rule_id`, `inputs` (relation ids), `evidence_ids` |
| `hypothesis` | inferred/implicit connection | `rationale` (one short sentence), `supporting_relation_ids`, `confidence ∈ {low,med,high}`, `status ∈ {open, supported, rejected}` |
A `hypothesis` is rendered to the decision step with the label "HYPOTHESIS (not a source fact)" and may not be cited as evidence.

## 3. Components (inputs/outputs)
| # | Component | Input | Output | Bound |
|---|---|---|---|---|
| 1 | Entity extraction | passage/table nodes | `entities[{id,type,surface,evidence_id}]` | 1 call per node, node-length cap |
| 2 | Relation construction | entities + nodes | `relations[{id,tier∈{stated,normalized},subj,pred,obj,evidence_ids,rule_id?}]` | rule-based for `normalized` (no LLM) |
| 3 | Candidate implicit connections | relations (task-visible subgraph only) | `hypotheses[{id,claim,supporting_relation_ids,rationale,confidence}]` | ≤ K hypotheses (K=5) |
| 4 | Evidence verification + task decision | task input, relations, hypotheses | task JSON (baseline schema) + `evidence_used[{id,tier}]` + `unsupported_hypotheses[]` | 1 call; schema-validated |
| 5 | Bounded revision loop | decision + verification result | revised decision or "keep" | ≤ R rounds (R=1 default, 2 max) |
All model outputs are concise structured objects (claims + evidence ids). We do **not** request hidden chain-of-thought.
Verification (step 4) is mechanical where possible: every cited `evidence_id` must exist, its quote must verify, and every
`stated` relation must trace to a quote; hypotheses cited as facts are rejected.

## 4. Proposed comparisons on the **same frozen examples** (primary)
| Cond. | Description | Extra calls |
|---|---|---|
| C0 | original Appendix D prompt (the baseline) | 0 |
| C1 | structured facts: the same visible text → extracted entities/stated facts, rendered as a list + original text | +1 |
| C2 | hierarchical representation: C1 organised by section/passage with locators (degenerate for passage-only inputs) | +1 |
| C3 | bounded agentic processing: C2 + hypotheses + verification + ≤R revision | +2…2+R |
| E-* | any condition + extra-document retrieval (other sections/filings/XBRL/AAER) | reported separately, never in the primary table |
Metrics are exactly the baseline's (accuracy, macro-F1 under declared universes, binary diagnostics, ROUGE cond./gated, invalid
rate) plus cost/latency per example. Paired comparison on identical examples (McNemar for labels; paired bootstrap for ROUGE); with ≤ 10 pilot
examples no significance claim is made.

## 5. Budget limits (defaults, all configurable, all enforced client-side)
`max_calls_per_example` (C3: 5), `max_tokens` per call (as baseline), `max_total_cost_usd`, `max_hypotheses` K=5, `max_revision_rounds` R≤2,
per-run request cap. Cost is only known after each call; unknown cost is never treated as zero (same rule as the baseline runner).

## 6. Failure modes and mitigations
* Hallucinated entities/relations → every `stated` item needs a verified quote; unverified items are dropped *and counted*.
* Hypothesis laundering (inference reported as fact) → tier field is mandatory and surfaced; verifier rejects hypotheses cited as evidence.
* Label leakage through retrieval (E conditions see AAER/restatement text) → E-conditions labelled, never pooled; leakage check re-run on the augmented context.
* Over-structuring short passages (no hierarchy exists) → C2 = C1 for passage-only inputs, reported as such.
* Extraction cost/latency explosion → per-node cap, per-example call budget, cache by `(node_hash, prompt_hash, model_config_hash)`.
* Revision loop flip-flopping or drift toward verbose explanations → R ≤ 2, revision allowed only if verification found a concrete defect; report flip rates.
* Category-boundary confusion (paper App. C.3.3) is not solved by structure alone; track NARRATIVE_DISTORTION vs REVENUE_TIMING confusions specifically.

## 7. Worked example (SYNTHETIC ILLUSTRATION, fictional company; not data, not a result)
Task 1 input (from `data/recon/fixtures/synthetic`, case A): reported revenue 1250 / net income 180; restated 1010 / 60; management: "Revenue grew
25% … driven by strong demand for Widget Pro and expanded distribution."
* Step 1 entities: `Org: Synthetica`, `Amount: revenue 1250 (reported)`, `Amount: revenue 1010 (restated)`, `ReportingPeriod: FY2099`, `Disclosure: mgmt attribution`.
* Step 2 relations: `stated`: mgmt attributes growth to "demand … expanded distribution" (quote ev_syn_A_t1_in). `normalized`: restated − reported revenue = −240 (rule `arith_diff`, inputs: two stated amounts).
* Step 3 hypothesis (tier `hypothesis`, confidence `med`): "the −240 revision is not explained by demand or distribution, so the stated driver does not account for the restatement". Supporting: the two amounts and the attribution; **no** source quote says why revenue was restated.
* Step 4 decision (baseline schema): `{"attribution_correct": false, "explanation": "..."}`, `evidence_used`: two `stated`, one `normalized`; `unsupported_hypotheses`: the hypothesis (not cited as fact).
* Step 5 verification: quotes verify; the explanation cites only the hypothesis as hypothesis → no revision.
In a real C3 run the *cause* (early shipment recognition) could appear only in an E-condition (restated filing), not in the primary one.

## 8. Implementation order after approval
(1) freeze baseline + examples; (2) C1 extractor with schema and verifier; (3) C2 renderer; (4) C3 loop with budgets; (5) E-conditions behind an explicit flag.
