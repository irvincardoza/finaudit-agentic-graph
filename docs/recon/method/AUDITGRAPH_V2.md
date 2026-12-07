# AuditGraph v2 (AG2): final implementable spec

Status (2026-11-29): **final matrix run; results in docs/recon/paper/RESULTS_SUMMARY.md (A1-A13) and the log at the end of this file.** Earlier status (2026-11-28): **implemented and offline-tested** in `src/finaudit/recon/graph2/` (tests: `tests/recon/test_ag2.py`, 11 tests). Spines are built for all 62 doc-track cases (`data/recon/irvin_t{1_v2,2}/ag2_spine.jsonl`, 0 leakage-audit failures). The run matrix is in `configs/recon/experiments/ag2/`. **No model run yet.** The design below was produced by a judge panel over three independent designs and checked against the code. User decisions of 2026-11-28: each model builds its own index; edges carry a typed stance with a shuffled placebo; the headline tests are P1 (doc track) and P2 (Task 3).

**Implemented vs this spec:**
- **Done:** vocab; spine with TOC guard, FS fallback, sentence and table-row units, and account-hub routing; T1 DRIVER_SHARE / DRIVER_SURVIVAL; row CHANGE / SIGN_CHANGE; ID-anchored C/D/E and F/R line extraction with per-reason drops; flat / graph / shuf / t3_* renderers with matched content; symmetric V1, V2 grounding, V3 IDs, V4 Task 3 dominance; one repair round (the pre-repair answer is logged, so `ag2_norepair` can be scored from the same run); frozen-index reuse; plan-id hashing of spine, vocab and templates.
- **Not yet built:**
  - XBRL claim-account quantities: VALUE_MATCH / VALUE_CONFLICT / DIRECTION_CONFLICT / PERIOD_MISMATCH. Only doc_context checks are shown, minus the account-agnostic AMOUNTS_IN_STATEMENTS.
  - `rules_doc2_2step`, `ag2_solx` (D7), `ag2_det`.
  - The extraction-quality module and the spot-check CSV.
  - `evaluation/clustered.py` and `scripts/recon/analysis/summarize_ag2.py`.
  - Seed-variance runs.


## 1. Thesis

v1 asked a cheap LLM to rebuild, as open-vocabulary triples with copied quotes, a passage it had already read. On Task 3 it then added keyword cues as "evidence". AG2 changes what the graph is and what each component does:

1. **Code builds the graph's skeleton.** Every filing unit (sentence or table row) gets a stable ID and an account tag. Every number gets an account, period and basis. All arithmetic is computed by code.
2. **The LLM writes only ID-anchored, closed-vocabulary records.** These are the claims, drivers and Task 3 findings, plus local typed links from filing units to those claims and drivers. There are no quotes and no free predicates, so output is about 300 tokens instead of v1's 2,562.
3. **The graph is first an index, then a representation.** Routing walks from the claim, through its account hub, to the same account elsewhere in the filing: notes, tables, neighbouring MD&A paragraphs, XBRL and controls. The decider then reads one claim-centred block with evidence already joined, instead of re-joining flat lists.

The falsifiable claim has two parts, tested separately:
- **(a) Information.** Graph-guided routing beats v1 routing with the same single-shot prompt.
- **(b) Structure.** Given *identical* strings, the claim-centred graph beats the flat twin and an edge-shuffled placebo.

The primary setting is the document track (routed 10-K/10-Q), where there is something to join. Passage-only Task 2 is declared degenerate: mean passage length on irvin_t2 is 393 characters, range 209 to 644. Task 3 is the second primary setting, because its failure mode in v1 (cue amplification) is measured and has a direct fix.

## 2. Verified v1 defects this design fixes

| v1 defect (verified) | AG2 fix |
|---|---|
| graph_extract truncated. In the tns_d50 audit_graph runs, 263 of 563 calls ended with finish=length (T3 198/387, T2 42/132, T1 23/44). Mean 2,562 completion tokens at max_tokens=1000 (`archive/tns_graph/dev50_c3_audit_graph.toml`). | Line format with END, IDs only, about 300 tokens. Truncation keeps every earlier valid line. |
| Silent fallback. `ground_llm_graph` only appends a note when extraction does not parse (builder.py:510-512). | Per-example `llm_layer_status ∈ {ok, partial, empty}`, reported per model. Intention-to-treat (ITT) is primary. |
| Generic types (Person, Organization, Date, Amount ...), open predicates, copied quotes (`ENTITY_TYPES`, `GRAPH_EXTRACT_TEMPLATE`). | Closed accounting vocabulary (§4). Units are referenced by ID only. |
| Flat tier lists the decider must re-join (`render_tiered_context`). Hierarchy is degenerate on a single passage (builder.py:413). | Claim-centred blocks. The hierarchy lives in ID prefixes and is shown only when there are 2 or more sections. |
| Task 3 keyword cues injected as Tier-2 `mechanism_cue … supports_category` (builder.py:280-336). On BA dev50 Task 3 (n=32), keyword-wrong items (10): audit_graph 0.482 vs rules 0.648. Keyword-right items (22): 0.913 vs 0.859. Overall this is the observed tie. | No heuristic cue nodes anywhere. Findings are anchored to sentence IDs, with REPEATS contraction and deterministic DOMINATES (T3-R4/R5). No category suggestion is shown. |
| Task 1 verifier nudge `arith_zero_adjustment_contradiction` (verifier.py, in the `task == "task1" and decision.label is False` block) builds in the shortcut. 'Numbers unchanged → holds up' scores bacc 0.882 on irvin_t1_v2 (15/15 doesn't-hold-up changed; 13/17 holds-up unchanged). | Deleted. Symmetric invariants (§7). The shortcut is reported as a baseline in every Task 1 table. |
| Tautological metrics: laundering is 0 by construction; citation precision is about 1.0, because it only checks that the ID exists. | Retired. Every invariant can fire for every ID-bearing condition, flat ones included. |
| Doc routing misses evidence. 18 of 62 doc contexts have no usable FS span: 9 are TOC-sized (Hertz [2634,3292], Ocwen 289, Cable One 299, FedEx 676, ...) and 9 are absent. MD&A gets 1 passage. Table rows are excluded (`par.count('\|')>3`). | `section_spans_v2` with a TOC guard and a whole-text 'Note N' / statement-heading fallback. Neighbour paragraphs of the target. Table rows kept as units. |
| Account-agnostic amount matching: Maxwell "$97.0 million" (ultracapacitor revenue) → AssetsCurrent (`narrative_consistency`). The 'Revenues by product' heading routed a goodwill paragraph. The CONTROLS passage was auditing-standards boilerplate. | Account-typed VALUE_MATCH (same account family + period + rounding). Heading hits are re-checked against the paragraph's own account tag. |
| E-C3 bag-of-words retrieval (overlap ≥ 3 tokens). | Replaced by account-hub routing (shared by rules_doc2, so it is credited as information). |

## 3. Formal definition

For one example:

G = (U, A, Q, K, C, D, F, E, ω)

- **U, units [D].** Sentences and table rows of (i) the model-visible input and (ii) routed same-filing context. Each has an ID, section, char span (a verbatim slice, re-checked), text, `acct` tags, period tags, amounts and flags {table_row, truncated, boilerplate, statute, web_residue}.
- **A, account hubs [D].** Closed vocabulary ACCOUNTS (about 18 codes).
- **Q, quantities [D].** (account, period, basis, value, unit, source). basis ∈ {reported, restated, xbrl_same_accession, stated_in_text, table_aligned}.
- **K, checks [D].** The existing doc_context checks (ICFR, AUDITOR_CHANGE, REGULATORY_MENTIONS, SGI/DSRI/GMI/TATA, OCF_VS_NI, EFFECTIVE_TAX_RATE), each attached to an account.
- **C, claims [L, with D prefill], Tasks 1-2.**
- **D, drivers [L].**
- **F, findings [L], Task 3.**
- **E ⊆ V×V, typed edges**, each with origin ω(e) ∈ {det, llm}.

v1's three tiers become the `origin` attribute: text and table units are det, derived values are det, records are llm. Nothing else is tiered. LLM records can never create a unit or a quantity.

## 4. Vocabularies (graph2/vocab.py, frozen and hashed before any eval run)

**ACCOUNTS** (aliases regex; us-gaap concepts extend `doc_context.CONCEPTS`; a family relation is used for matching):

REVENUE, SEGMENT_OR_PRODUCT_REVENUE (family REVENUE), RECEIVABLES, DEFERRED_REVENUE_BACKLOG, COST_OF_REVENUE_GROSS_MARGIN, OPEX_SGA, DEPRECIATION_AMORTIZATION (rows such as "adjustment of depreciation upon disposal" and "gain/loss on disposal" map here), RESERVES_ALLOWANCES (loan-loss, rebates, returns), INVENTORY, GOODWILL_IMPAIRMENT_INTANGIBLES, CAPITALIZED_COSTS, LIABILITIES_ACCRUALS, TAX, OTHER_INCOME, NET_INCOME_EPS, CASH_FLOW, OPERATIONAL_METRIC (users, units, capacity, per-unit costs), CONTROLS, LEGAL_REGULATORY, OTHER.

**DRIVER_KINDS → TESTABLE_BY** (the accounts whose units can test the driver; used by routing):

| Driver kind | Testable by |
|---|---|
| volume_or_demand | REVENUE, OPERATIONAL_METRIC, RECEIVABLES |
| price_or_mix | REVENUE, COST_OF_REVENUE_GROSS_MARGIN |
| acquisition_or_divestiture | SEGMENT_OR_PRODUCT_REVENUE, GOODWILL_IMPAIRMENT_INTANGIBLES |
| new_contracts_or_customers | REVENUE, DEFERRED_REVENUE_BACKLOG, RECEIVABLES |
| cost_savings_or_synergies | COST_OF_REVENUE_GROSS_MARGIN, OPEX_SGA, LIABILITIES_ACCRUALS |
| residual_value_or_estimate_change | DEPRECIATION_AMORTIZATION, RESERVES_ALLOWANCES |
| reserve_or_allowance_change | RESERVES_ALLOWANCES |
| tax_item | TAX |
| one_time_item | OTHER_INCOME, GOODWILL_IMPAIRMENT_INTANGIBLES |
| fx | REVENUE |
| asset_or_fleet_mix | DEPRECIATION_AMORTIZATION, OPERATIONAL_METRIC |
| other | none |

**RELATIONS** (LLM, local, symmetric; source = a context unit, target = a claim or driver):
- SUPPORTS: a fact consistent with the claim or driver for the same account and period.
- CONTRADICTS: a fact inconsistent with it.
- QUALIFIES: a caveat, offset, estimate change or limitation.
- OTHER_FACTOR: a different cause of the same account change in the same period that the claim does not state.
- REPEATS: the same management claim restated, so not independent.

No line means NONE.

**Task 3 enums:**
- acct: REVENUE, COST_OF_REVENUE, OPEX, RESERVES_ALLOWANCES, ASSET_CAPITALISATION_IMPAIRMENT, LIABILITIES_ACCRUALS, TAX, DISCLOSURE_OR_OPERATIONAL_METRIC.
- act: recognized_early, fictitious_or_unsupported_booking, reserve_reduced_or_released, reserve_built_for_later_release, estimate_input_manipulated, cost_capitalized, loss_or_impairment_postponed, expense_or_liability_unrecorded, cost_reduction_recognized_early, unsupported_adjustment, metric_falsified, statement_or_omission, control_failure_only.
- effect: revenue_overstated, revenue_shifted, expense_understated, expense_shifted, earnings_smoothed, none.

## 5. Node and edge schema per task

**Deterministic edges (all tasks where applicable):**
- IN_SECTION, NEXT (adjacent units in the same subsection).
- TOPIC_OF (unit → account), MENTIONS_QTY.
- RESTATED_AS (reported → restated quantity; delta and %).
- YOY (per basis).
- SIGN_SURVIVES.
- DRIVER_SHARE: driver line Δ / total Δ, per basis.
- DRIVER_SURVIVAL: restated Δdriver / reported Δdriver.
- DRIVER_VS_RESTATED_CHANGE: stated driver amount / restated total Δ.
- VALUE_MATCH / VALUE_CONFLICT: claim quantity vs same-family quantity, within the `numbers.supported` rounding.
- DIRECTION_CONFLICT: claim direction vs restated or XBRL direction.
- PERIOD_MISMATCH: unit period ≠ claim period.
- SIGN_CHANGE: an aligned table row whose value changes sign between the claim's periods.
- FLAGS: check → account.
- TESTABLE_BY: driver → account.
- Task 3 only: CONTRACT (a statement finding with REPEATS is merged into its entry) and DOMINATES. DOMINATES picks the entry finding with the largest stated amount, else the first listed; if no entry finding exists, the statement finding dominates.

**Per task:**
- **Task 1, passage.** Units: the attribution sentences (a*) and table rows (T.r*) from `flatten`. Quantities and deterministic edges come from `analyze_task1`. Claims and drivers come from the LLM. There are no E edges.
- **Task 1, doc.** Adds routed units, XBRL quantities, checks and E edges.
- **Task 2, doc.** The claim is anchored on target sentences t*, located in the filing with `verify_quote` on the input-source evidence. Units: routed context. No restated quantities.
- **Task 2, passage.** Claims and QUALIFIES only. Pre-registered as structurally degenerate; it is not a headline condition.
- **Task 3.** A paragraph.sentence spine (p.s IDs from the '1.', '2.' paragraph markers), boilerplate, statute and web-residue flags, findings, REPEATS, CONTRACT and DOMINATES. Truncated inputs are flagged: GTT ex_case_gttcommu_aaer4459_t3 ends with "GTT also made material".

## 6. Extraction algorithm

### A. Spine and routing (offline, zero LLM, frozen)

`scripts/recon/data/build_ag2_spine.py <dataset>` writes `<dataset>/ag2_spine.jsonl` and `ag2_spine_summary.md`. Their SHA-256 goes into the plan ID, as doc_context.jsonl does today.

```
for ex in dataset:
  src = input_source filing (ALLOWED_KINDS only)          # reuse doc_context.input_sources
  text = ds.text_of(src); spans = section_spans_v2(text, src.sections, src.kind)
     # v1 section_spans, then: reject span < max(8000 chars, 2% of doc) or inside first TOC block;
     # FS fallback: first match of (NOTES TO (CONDENSED )?CONSOLIDATED|CONSOLIDATED (BALANCE SHEETS|STATEMENTS OF OPERATIONS))
     # after the TOC, ending at the MD&A start (10-Q) or the next ITEM heading
  units = segment(text, spans)        # _split_paragraphs + _SENT_RE; pipe rows -> one unit each, prefixed by the
                                      # nearest header line ("Six Months Ended June 30, / 2013 | 2012") and caption
  dedupe units by normalized-text hash (a note paragraph repeated in MD&A is kept once, both spans recorded)
  tag acct for each unit (ACCOUNTS aliases + doc_context TOPICS)
  target = locate(ex.inputs.passage or management_attribution)   # quotes.verify_quote; may be None for Task 1
  claim_accts = acct tags of the input; driver_accts = TESTABLE_BY over driver-kind keyword prefill (regex only)
  routed = [ ±2 paragraphs around target in the same subsection (target itself excluded, it is the input)
           , note paragraphs + their table rows under headings matching claim_accts ∪ driver_accts
           , MD&A sentences tagged claim_accts with a period tag equal to the input's period
           , CONTROLS weakness sentences (v1 rule) ]
  filters (v1 contract, unchanged): same accession; no AAER/10-K/A/8-K; _HINDSIGHT_RE; no 8-shingle with
           label/explanation evidence or gold/proposed explanation (doc_context._forbidden)
  caps: 40 sentences + 15 rows, ordered by (rule rank, document position)
  quantities = task1 facts (analyze_task1/flatten) + same-accession XBRL facts for claim_accts (_facts_for)
             + aligned rows only (numeric cells == header periods, else raw text, aligned=false)
  det_edges = compute §5 deterministic edges; checks = text_checks + xbrl_checks (reused)
  assert audit_ag2_spine(ds, ex, row) == []      # verbatim slices, accession, shingles; refuse to write otherwise
```

Task 3: `t3_spine(desc)` splits on paragraph markers and sentences, sets flags and attaches amounts. There is no routing.

### B. LLM extraction (1 call per model × example; frozen and shared by every decide condition of that model)

The prompt contains no task question, no label words ('misleading', 'correct') and no category names; a unit test enforces this. Sketch:

```
You index part of a filing for an auditor. Do not judge it. Refer to text ONLY by the IDs shown.
INPUT UNITS: t1 "..." | CONTEXT UNITS (by section): [MD&A > Car Rental] m27 "...", ... [Note 7] x44 "Adjustment of ... | 10.0 | (80.6 |)"
MENUS: ACCOUNTS ... | DRIVER KINDS ... | PERIODS found: 6M-2013-06-30, 6M-2012-06-30, Q2-2013 ... | RELATIONS (one-line definitions)
Write one record per line, then END:
C|<cid>|<input unit ids>|<ACCOUNT>|<up|down|flat|na>|<period from menu or ->
D|<cid>.<k>|<input unit id>|<phrase of at most 8 words copied from that unit>|<DRIVER KIND>
E|<context unit id>|<RELATION>|<cid or cid.k>
Caps: <=4 C, <=3 D per C, <=12 E. Emit an E line only if a relation applies.
```

For Task 3 the record lines are:

```
F|<fid>|<sentence ids>|<acct>|<act>|<effect>|<entry y/n>|<sentence id stating improper or ->|<sentence id naming a target or ->
R|<statement fid>|<entry fid>
```

Caps: at most 5 F lines.

Settings:
- temperature 0, seed 13.
- max_tokens 600 for non-reasoning models. Reasoning models get effort pinned (nemotron low; gpt-oss-120b default) and max_tokens 2,500.
- Expected output is 150-400 tokens.

### C. Validation (deterministic, per line, never silent)

A line is dropped with a reason code when any of these holds:
- `unknown_id`;
- `bad_enum`;
- `phrase_not_in_unit` (normalized substring check);
- `wrong_section` (C/D must cite input units; E sources must be context units);
- `bad_period`;
- `cap_exceeded`;
- `duplicate`.

A missing END marks the layer `partial`; all earlier valid lines are kept. An empty or HTTP-error response gives `empty`. That example is then decided over the deterministic-only graph, labelled as such in the prompt, and counted. Status, per-reason drop counts, cost and latency are logged like any run.

### D. Extraction quality without LLM gold

1. Automatic, on 100% of examples: valid-line rate, truncation, empty rate, drops by reason, 'other'/OTHER rate, cross-model agreement (Jaccard of claim unit-sets; Cohen's κ on E relations over unit-claim pairs proposed by at least one model), and the deterministic rates (FS-span sanity, row-vs-XBRL agreement on aligned rows, VALUE_CONFLICT rate).
2. Human spot-check by Daksh, about 1.5 h, after extraction. It is blind to gold and to condition and goes through a CSV with `reviewer` and `reviewed_at` required, stored apart from task reviews (it is never task gold). It covers 100 E edges, stratified so CONTRADICTS, OTHER_FACTOR and QUALIFIES are oversampled; 20 *unlinked* context units, to estimate misses; and 30 claim, driver or finding records. Precision is reported per relation with Wilson CIs.
3. Clue location, about 1 h, before runs, on the 30 doc-track positives, blind to model outputs. The tag is one of {in_input, in_routed_context, in_filing_not_routed, not_in_filing}. It gives routing recall and the stratum for the analysis.

## 7. Serialization, decision, verifier, calibration

**One wrapper, one swapped block.** Every doc-track condition D2-D6 uses the same wrapper:
1. the paper prompt head plus the verbatim input plus the same rule text as `rules` (T1_RULE / T2_RULE / T3_RULES);
2. a CONTEXT BLOCK, the only part that differs between conditions;
3. the question restated;
4. the output schema.

Unit texts appear exactly once in every block.

**Claim-centred block (ag2).**
- One block per claim, the primary claim first.
- Inside a block: the claim line; the NUMBERS table (deterministic edges on the claim account, units and periods explicit, no % when the base is ≤ 0 or crosses zero, derived lines prefixed `=> computed:`); then per driver, its linked units in *document order* with their relation tag. Nothing is sorted by relation, so CONTRADICTS lines are not primed first.
- Then OTHER_FACTOR units, checks on the claim's account, filing-level checks marked "background", and OTHER ROUTED CONTEXT (unlinked units) last.
- There are no 'none found' lines: they are a one-sided absence cue.

**Flat twin (ag2_flat).** The same unit strings in document order, the same NUMBERS lines as a bullet list, and the records and edges as `x44 CONTRADICTS C1.D1` triples sorted by ID. A unit test asserts that the multisets of unit strings, number strings and edge triples are equal between ag2 and ag2_flat.

**Shuffled placebo (ag2_shuf).** LLM edge targets are permuted within relation type, with a seeded, degree-preserving shuffle. Deterministic edges are unchanged.

**Worked example (doc track, ex_case_irv_t2htz_t2; Hertz 10-Q filed 2013-08-02, accession 0001364479-13-000006; gold is_misleading=true).**

The texts, offsets and numbers were checked in `irvin_t2/text/da54deb7….txt`: target at 128,228; holding-period paragraph ending about 128,220; rate-change paragraph at 128,502, which is duplicated in the Notes at about 40,400; Note 7 table at about 38,600. None shares an 8-shingle with the label evidence (0 overlaps, computed with `_shingles`). The relation tags are illustrative.

```
CLAIM C1 [t1 | 10-Q Q2-2013 | MD&A > Car Rental]  DEPRECIATION_AMORTIZATION | down | 6M-2013 vs 6M-2012
"In the six months ended June 30, 2013, our monthly per vehicle depreciation costs decreased ... due to improved
 residual values in the U.S., a continued move towards a greater proportion of non-program vehicles, mix optimization
 and improved procurement and remarketing efforts."
 drivers: C1.D1 residual_value_or_estimate_change "improved residual values in the U.S." | C1.D2 asset_or_fleet_mix
          "greater proportion of non-program vehicles" | C1.D3 price_or_mix "mix optimization" | C1.D4 other
 NUMBERS (USD millions; from this filing)
  x44 Note 7: Adjustment of depreciation upon disposal of revenue earning equipment  6M-2013 10.0 | 6M-2012 (80.6)
      => computed: sign change between periods (SIGN_CHANGE); change +90.6
  x46 Note 7: Total depreciation of revenue earning equipment and lease charges  6M-2013 1,228.1 | 6M-2012 1,034.9
      => computed: +193.2 (+18.7%)
 C1.D1 residual_value_or_estimate_change   (testable by DEPRECIATION_AMORTIZATION, RESERVES_ALLOWANCES)
  x44 [Note 7 table] (row above)                                   CONTRADICTS
  m31 [MD&A > Car Rental, next paragraph] "...depreciation rates ... were adjusted on certain vehicles ... to reflect
      changes in the estimated residual values ... These depreciation rate changes resulted in net decreases of $14.8
      million and $15.5 million in depreciation expense for the three-month and six-month periods ended June 30, 2013,
      respectively." (also in Notes)                               QUALIFIES
 C1.D2 asset_or_fleet_mix
  m29 [MD&A > Car Rental, previous paragraph] "...it is expected that the average age of our fleet will increase since
      the average holding period for non-program vehicles is longer than program vehicles."   OTHER_FACTOR
 CHECKS on DEPRECIATION_AMORTIZATION: none
BACKGROUND (filing-level): ICFR effective [no flag]; SGI 1.231 [no flag]; OCF 1,458.6M vs NI 139.4M [no flag]; TATA -0.051 (interim, no threshold)
OTHER ROUTED CONTEXT: m102 [MD&A > Equipment Rental] "Depreciation of revenue earning equipment ... in our equipment rental segment of $146.7 million ..."
```

What v1 gave the model here: the FS span was the TOC entry, there was one MD&A passage (the m102 equipment-rental paragraph), and no rows. None of m29, m31 or x44 reached `rules_doc` or `audit_graph_doc`.

**Task 1 numbers block (ex_case_irv_aaer3932_t1, Maxwell; gold true, T1-R3; exact arithmetic on the input):**
- ultracapacitor revenue reported 68.5 → 97.0 (+28.5) and restated 68.5 → 86.8 (+18.3);
- total revenue reported +35.4 and restated +25.3;
- `=> computed: DRIVER_SHARE 80.5% reported / 72.3% restated; DRIVER_SURVIVAL 64% (18.3 of 28.5); SIGN_SURVIVES yes`.

No v1 condition computes DRIVER_SHARE.

**Decision.** One call. Output: `{label_key, explanation, cited: [ids], confidence ∈ [0,1]}`. It is projected to the paper's two-key schema for scoring. Lenient (fence-tolerant) parsing is primary and strict is secondary, pre-registered. An invalid output counts as wrong.

**Verifier invariants.** All are deterministic and computed for every ID-bearing condition (D2-D6), so they compare faithfulness across conditions rather than holding by construction. Each invariant has a planted-defect test that fires and a clean case that stays silent.

Polarity sets used by V1:
- AGAINST = {CONTRADICTS, OTHER_FACTOR, VALUE_CONFLICT, DIRECTION_CONFLICT, SIGN_CHANGE on the claim account, restated DRIVER_SHARE < 0.5}.
- FOR = {SUPPORTS, VALUE_MATCH on the claim account, RESTATED_AS delta = 0 on the explained line, DRIVER_SHARE ≥ 0.5 on both bases}.
- NEUTRAL = everything else.

The invariants:
- **V1 symmetric acknowledgement.**
  - (a) If the label is positive (T1 false, T2 true) and the graph contains a FOR item on the primary claim, the explanation must cite one.
  - (b) If the label is negative and the graph contains an AGAINST item, the explanation must cite one.
  - The check never says which label to choose. Fire rates by label and the direction of repair flips are reported.
- **V2 numeric grounding.** Every amount or % in the explanation must be in pool = values shown in that prompt ∪ every deterministic derived value for the example (the same pool for all conditions), within `supported()` rounding. There are no pairwise sums (v1's ±1,560 extra values made the check unfalsifiable).
- **V3 period.** Period tokens in the explanation must be the claim period pair or a cited quantity's period; 3M and 6M must not be mixed.
- **V4 account.** A cited quantity must be in the claim's account family, unless it is cited as OTHER_FACTOR.
- **V5 Task 3.**
  - If the explanation's basis finding is not the DOMINATES-top finding, the explanation must reference the dominant finding's ID.
  - The existing label-explanation regexes also apply.
- **V6.** Cited IDs must exist.

**Repair.** One round, only when V1-V6 report defects. It is accepted iff it parses and strictly reduces the defect count. The pre-repair answer is always logged, so `ag2_norepair` comes from the same run at no cost. The repair label-flip rate is reported, split into flip-to-correct and flip-to-wrong.

**Calibration.** Confidence is used only for ROC-AUC and PR-AUC (example-clustered bootstrap) and for appendix risk-coverage curves. There is no abstention label, no sixth Task 3 class, and no conformal or LTT claim at n ≈ 30-100.

## 8. Ablation ladder (condition IDs = new METHODS names)

**Doc track (irvin_t1_v2 32 + irvin_t2 30 = 62; positive = T1 false or T2 true).** Each rung adds one thing.

| ID | method | calls | adds |
|---|---|---|---|
| B0 | baseline | 1 | paper prompt, passage only |
| R1 | rules | 1 | guideline rules |
| D1 | rules_doc (v1, unchanged) | 1 | v1 routed context (legacy anchor) |
| D2 | rules_doc2 | 1 | AG2 graph-guided routed units with IDs + checks, document order (information) |
| D2c | rules_doc2_2step | 2 | free notes ≤ 250 tokens, then decide (compute-matched control) |
| D3 | ag2_flat_det | 1 | + deterministic quantities and edges, flat (arithmetic) |
| D4 | ag2_flat | 1* | + validated LLM records, flat (LLM information) |
| D5 | **ag2** | 1+1*+0.3 | same strings, claim-centred (**structure**) |
| D6 | ag2_shuf | 1* | LLM edges permuted (placebo) |
| D5n | ag2_norepair | 0 | read from D5's logs |
| D7 | ag2_solx (optional) | 1 | D5 rendering over gpt-6.2-sol's extraction (separates link quality from reasoning) |

\* reuses the extraction frozen by D5's run (`[method].reuse_extraction_run`; its SHA is in the plan ID).

**Task 3** (dev50 BA-reviewed n=32 as DEV; the 68-case issuer-disjoint test pool once BA review is imported): baseline, rules, ag2_t3_flat, **ag2_t3**, ag2_t3_shuf, and ag2_t3_implied (0 calls: deterministic mapping of the dominant finding's attributes to a label, analogous to `suggest_category` and never shown to the decider). If ag2_t3 ≈ ag2_t3_implied, the paper says "structured extraction", not "graph reasoning". The cue-amplification result is an analysis of the *existing* tns_d50 runs; no new runs are needed for it.

**Not run:** passage-only Task 2 graph (declared degenerate). Optional negative control: ag2 on the Task 1 passage track.

**Non-LLM baselines, in every table:**
- majority class;
- 'numbers unchanged → holds up' (Task 1);
- each deterministic edge feature used as a fixed-threshold rule (DIRECTION_CONFLICT, restated DRIVER_SHARE < 0.5, any doc FLAG; thresholds fixed at 0.5 and never tuned);
- the Task 3 keyword annotator (0.6875 on BA dev50).

An LLM gain is claimed only over the best of these.

## 9. Metrics and statistics (pre-registered in docs/recon/method/PREREG_AG2.md, hashed before plan approval)

**Metrics:**
- Tasks 1-2: balanced accuracy is primary. MCC, TPR and TNR are always shown, so threshold shifts are visible.
- Task 3: macro-recall is primary, with macro-F1 over the declared class universe.
- Lenient parsing is primary; strict is secondary.
- Fallback rate and validity are reported per model.
- Strata: Task 1 numbers_changed (19) vs unchanged (13); Task 3 keyword-wrong vs keyword-right; clue location; input_truncated.

**Unit of inference: the example.**
- Per example and condition, average correctness over the 6 models.
- Test: a paired sign-flip permutation on per-example differences weighted by 1/(2·n_class), so the statistic equals the bacc difference; 20k draws.
- CIs: cluster bootstrap over cases/issuers, 10k draws.
- Port the helpers from scripts/recon/analysis/summarize_irvin_t1.py into evaluation/clustered.py.
- No pooled McNemar test anywhere.

**Primary contrasts (Holm, α = 0.05):**
- P1: D5 ag2 vs D2 rules_doc2, doc track, n = 62. Same raw filing text; AG2 adds computation and structure.
- P2: ag2_t3 vs rules, macro-recall, on the Task 3 test pool. If the pool is not imported by Dec 6, P2 runs on dev50 and is labelled DEV, because dev50 informed the design.

Secondary: D2 vs D1 (graph-guided routing), D5 vs D4 (structure, same information), D5 vs D6 (placebo), D5 vs D2c (compute).

MDE at 80% power with the v1 per-example SD of differences (about 0.21): about 0.075 at n = 62, 0.07 at n = 68 and 0.10 at n = 32. These go in the paper.

**Claim rule.** "The graph formulation helps" requires P1 or P2 significant, AND D5 > D4 and D5 > D6 in the same direction, AND the sign holding in at least 4 of 6 models. "Information helps, structure does not" applies if D2 > D1 but D5 ≈ D4.

**Variance.** On gpt-oss-120b and deepseek-v4-flash, D2 and D5 get 2 extra samples at T = 0.7, and the label-flip rate is reported.

## 10. File-by-file implementation

v1 stays byte-identical: `graph/`, `doc_context.py`, existing method names and template hashes, and doc_context.jsonl. New package `src/finaudit/recon/graph2/` with `AG2_VERSION` and a vocabulary hash in public_dict. Estimate: about 1,500 LOC plus 350 LOC of tests.

- **vocab.py** (~180 LOC): `ACCOUNTS`, `account_of(text)`, `DRIVER_KINDS`, `TESTABLE_BY`, `T3_ACCT/ACT/EFFECT`, `RELATIONS`, `canon_period(text)` ("six months ended June 30, 2013" → 6M-2013-06-30; FY keys; Q3-2012), `vocab_hash()`.
- **spine.py** (~260 LOC):
  - `section_spans_v2`, which wraps `doc_context.section_spans` and adds the TOC guard and FS fallback;
  - `segment(text, spans) -> list[Unit]` (reuses `builder._split_paragraphs` and `doc_context._SENT_RE`; table rows get header and caption prefixes);
  - `dedupe_units`, `locate_target` (`quotes.verify_quote`), `t3_spine`, `flag_units`.
- **route.py** (~150 LOC): `route(units, target, claim_accts, driver_accts, forbidden, caps)` and `audit_ag2_spine(ds, ex, row)`, which reuses `_forbidden`, `_shingles`, `_HINDSIGHT_RE`, `filing_ids` and `_facts_for`.
- **facts.py** (~220 LOC):
  - `task1_quantities` and `det_edges_task1` (via `analyze_task1` / `flatten` / `unit_of`; DRIVER_SHARE, DRIVER_SURVIVAL, DRIVER_VS_RESTATED_CHANGE);
  - `xbrl_quantities(cf, accn, accts)`, `value_match` (via `numbers.supported`), `direction_conflict`, `sign_change_rows`, `t3_contract_and_dominate`.
- **extract.py** (~200 LOC): `render_extract_prompt(task, spine)`, `parse_lines(text, spine) -> (records, rejects, status)`.
- **graph.py** (~150 LOC): `AG2Graph` (units, accounts, quantities, checks, claims, drivers, findings, edges with origin); `build(task, inputs, spine_row, records)`; `content_multiset()`; `to_dict()`; `diagnostics()`.
- **render.py** (~220 LOC): `render_block(graph, kind)` with kind ∈ {doc2, flat_det, flat, graph, shuf, t3_flat, t3_graph}; `wrap_prompt(task, inputs, block)`; `render_number()`.
- **verify.py** (~160 LOC): `parse_ag2_decision` (reuses `models.parse._FENCE_RE` and `_first_balanced_object`), `check_invariants(task, graph, decision, prompt_pool) -> defects`, `render_repair`.
- **pipeline.py** (~130 LOC): `run_ag2(cond, task, inputs, call, spine_row, frozen_records=None)`, returning `MethodResult` with StepRecords and `ag2_records` written to the run directory.
- **quality.py** (~120 LOC): automatic extraction metrics; spot-check CSV export and import (reviewer and reviewed_at required).
- **method/pipeline.py** (+~80 LOC): METHODS gains rules_doc2, rules_doc2_2step, ag2_flat_det, ag2_flat, ag2, ag2_shuf, ag2_solx, ag2_t3_flat, ag2_t3 and ag2_t3_shuf. Also `max_calls_per_example`, `public_dict` (AG2_VERSION, vocab hash, render hash, spine SHA) and dispatch.
- **experiments/method_runner.py** (+~40 LOC): load ag2_spine.jsonl and the reuse-extraction file like `doc_contexts()`, with both SHAs in the plan ID.
- **Scripts:**
  - `scripts/recon/data/build_ag2_spine.py` (~100 LOC; offline, aborts on any cache miss; SEC only via SECClient);
  - `scripts/recon/experiments/make_ag2_matrix.py` (reuses make_doc_track_matrix helpers; pins provider, effort, max_tokens and max_cost_usd);
  - `scripts/recon/analysis/summarize_ag2.py`;
  - `src/finaudit/recon/evaluation/clustered.py` (~150 LOC).

**Tests** (offline, small hand-written strings; no research text in fixtures):
- `test_ag2_periods`
- `test_ag2_spans`: a TOC-sized FS span is rejected and the fallback is found.
- `test_ag2_tables`: "(80.6 | )" is negative; a header/cell mismatch gives aligned=false.
- `test_ag2_value_match`: a revenue amount never matches AssetsCurrent.
- `test_ag2_task1_edges`: share 0.805 / 0.723 and survival 0.642 on a Maxwell-shaped synthetic.
- `test_ag2_parse_lines`: bad ID, enum and phrase are dropped with a reason; lines before a truncation are kept; empty → status.
- `test_ag2_render`: flat and graph multisets are equal; the shuffle preserves relation counts and degrees; output is deterministic.
- `test_ag2_verify`: each invariant fires on a planted defect and stays silent on a clean one; V1 is symmetric.
- `test_ag2_prompt_hygiene`: the extractor prompt has no label words; no gold or evidence field reaches any prompt.
- `test_no_network`; a dry-run end-to-end on data/recon/fixtures/synthetic.
- Run with `PYTHONPATH=src uv run --no-sync pytest`, and report only what was actually run.

**Schedule:**
- Day 1 AM: vocab, spine, route, build script. Build irvin_t1_v2, irvin_t2 and dev50 Task 3, and inspect Hertz, Maxwell and Pareteum by hand.
- Day 1 PM: facts, render (doc2, flat_det), tests. Daksh tags clue location.
- Day 2 AM: extract, graph, render (graph, flat, shuf, t3), verify, pipeline, method wiring, then a dry run. Smoke test after user approval: 5 examples × 6 models, about $0.10, format only. One wording fix is allowed before the freeze, never after.
- Day 2 PM: freeze hashes and the prereg; `afb plan --live-pricing`; user approval; launch with models in parallel processes. Daksh does the edge spot-check during the runs.
- **Cut line:**
  - (a) spine + routing + det: D2, D3, plus `ag2_det`, a 1-call claim-centred det-only render;
  - (b) the LLM layer for doc Tasks 1-2;
  - (c) Task 3 findings.

  D7, the seeds and D2c are cut first.

## 11. Run matrix, cost and runtime

Calls per model:
- doc track: 62 × (B0 1 + R1 1 + D1 1 + D2 1 + D2c 2 + D3 1 + D5 2.3 + D4 1 + D6 1) ≈ 700;
- Task 3: 100 × (baseline 1 + rules 1 + ag2_t3 2.3 + flat 1 + shuf 1) ≈ 630;
- total about 1,330 calls per model and about 8,000 overall.

Extras: D7 (5 × 62 = 310 calls) and seeds (2 models × 2 samples × 2 conditions × 62 ≈ 500).

Cost at about 2.5-3k input and 300-400 output tokens per call (the res.txt per-100-call costs roughly doubled for longer prompts):

| Model | Expected cost |
|---|---|
| gpt-6.2-sol | ≈ $8-12 |
| claude-haiku-5.5 (effort none) | ≈ $1.4 |
| deepseek-v4-flash | ≈ $0.4 |
| gpt-oss-120b | ≈ $0.7 |
| nemotron-3-super-120b | ≈ $2 |
| qwen3-32b | ≈ $0.5 |
| Extras (D7, seeds) | ≈ $2 |

Total ≈ $15-19, or about $28 with a 1.5× margin, under the $50 budget. These are estimates. `afb plan --live-pricing` and explicit user approval are the gate, each config carries max_cost_usd, and a missing cost is never treated as zero.

Runtime: the spine build takes minutes and runs offline. At the measured median-to-mean latencies of 2.0-8.3 s per call, 1,330 calls take about 1-3 h per model. With parallel processes, wall time is about 3-3.5 h; qwen3-32b is the critical path.

## 12. Risks and fallback

1. **No doc-track headroom.** Clue location is measured first. A null on not_in_filing is a property of the benchmark.
2. **Stance edges become a disguised verdict, or over-call CONTRADICTS** (as in procedure, where TPR rose 0.86 and TNR fell 0.73). Mitigations: symmetric relations, implicit NONE, symmetric V1, and TPR/TNR in every table. D6 shows whether the labels matter; D7 separates link quality.
3. **Task 3 attributes sit close to the labels.** ag2_t3_implied is reported next to the graph condition, and no suggestion is ever shown.
4. **Table rows misread.** Only aligned rows produce quantities; misaligned rows stay as text. Precision is measured against XBRL.
5. **Leakage from a wider window.** The v1 contract applies per unit, and the build refuses to write on any audit failure. The shingle-filter firing rate is reported.
6. **Format failures in small models.** The line format keeps failures local; validity is reported per model; ITT is primary.
7. **Label weakness.** Irvin labelled alone with the LLM draft visible, and there is no κ yet. Daksh's blind second pass on 20 doc items is listed as a limitation if not done.
8. **Schedule.** Follow the cut line. The comparator rungs D2, D3 and D4 and the clustered statistics are never cut.

**Fallback paper, if D5 ≈ D4:**
1. the AFB measurement audit;
2. the human-verified benchmark with shortcut baselines and input-sufficiency strata;
3. a decomposition showing the gain lives in graph-guided routing and arithmetic (D2 > D1, D3 > D2), not in the serialization;
4. the cue-amplification finding: v1 graphs that encode heuristic cues score 0.913 where the keywords are right and 0.482 where they mislead, against 0.859 and 0.648 for rules. If AG2 closes that gap at equal accuracy, that is its contribution.

## 13. The one figure

Panels run left to right:
- **Left:** a strip of a 10-Q (MD&A > Car Rental, Note 7 table, Item 4, XBRL) with highlighted units m29, t1, m31 and x44.
- **Middle:** the AG2 graph. The account hub DEPRECIATION_AMORTIZATION sits at the centre, with grey deterministic edges to units, quantities and the SIGN_CHANGE derived node, and dashed orange LLM edges (CONTRADICTS, QUALIFIES, OTHER_FACTOR) from units to the claim C1 and its drivers D1 and D2. A legend marks origin det vs llm.
- **Right:** the claim-centred dossier excerpt, then the decider, then the symmetric verifier, then the label.
- **Bottom ribbon:** the ladder D1 → D2 → D3 → D4 → D5 (plus D6), each arrow labelled with the single thing it adds: routing, arithmetic, LLM records, structure, placebo.

## Change log (pre-freeze; disclose in the paper)
- **2026-11-28, after the format-only smoke test.** The test covered deepseek-v4-flash on 3 examples per track; the other models were blocked by the cost gate and made no calls. The extraction prompts gained a worked format example and the line "write ids without brackets". The parser gained counted, deterministic normalizations, each recorded per example in `index_normalized`:
  - display brackets around IDs are stripped;
  - a missing claim ID becomes the next `C<k>`;
  - a non-`C<k>` claim ID, or the claim's single unit ID, is aliased to its `C<k>`;
  - a bare `k.j` driver ID refers to the k-th claim;
  - a bare year becomes `FY<year>` when that period is in the menu; otherwise the period (an optional attribute) is cleared instead of dropping the claim.

  The trigger was DeepSeek writing `[a1]` for `a1` and using unit IDs as claim IDs: 0 records on 5 of 6 doc examples before the fix, 6 of 6 recovered when the same outputs were re-parsed offline. The change was driven by format errors only; it was not tuned on labels or scores.
- The cost guard is split in two. The config `max_cost_usd` stays at the worst case (the start gate of `afb run`). `run_all.sh` passes `--stop-at-usd = min(worst, 3 × expected)`, which bounds real spend.
- **2026-11-28, smoke test round 2** (all 6 models; 3 examples per track, 1 for gpt-6.2-sol; format only; total smoke spend $0.101).
  - Decisions were valid under lenient parsing on 51 of 51 examples. API errors: 0.
  - Index status was `ok` on 49 of 51. Nemotron truncated its Task 3 extraction at 4,500 tokens on 2 examples.
  - Changes made in response:
    - added `OTHER` to the extractor's account menu (Qwen invented `REPUTATION` for a data-security risk factor);
    - a driver phrase that is verbatim in a different input unit is re-attributed to that unit (counted as `driver_unit_corrected`);
    - a near-verbatim phrase, with at least 80% of its content words in the unit, is accepted (counted as `phrase_near_verbatim`);
    - Nemotron's max_tokens raised to 8,000 for all of its conditions.
  - Re-parsing the 47 smoke extractions offline gives 45 `ok` (the 2 `empty` are the truncations) and 3 `phrase_not_in_unit` drops. Nothing was tuned on labels.
  - The smoke runs were archived under `runs/_smoke_*`. Their plan ids no longer match the code, so they are not part of the final matrix.

## Task 4 extension (2026-11-28; PROTOCOL task change 8)
Task 4 (misstatement localization) reads the same misconduct description as Task 3 and runs on the same AG2 finding index. Each `F` record already carries account, act, effect, booked-vs-disclosure, and pointers to the impropriety and target sentences.

Conditions:
- `ag2_t4`: extract, then decide, then at most one repair.
- `ag2_t4_flat` and `ag2_t4_shuf`: reuse the frozen index of `ag2_t4`.
- `ag2_t4_implied`: a 0-call deterministic mapping from entry findings to accounts (`render.implied_accounts`). It is analysis only and never shown to a model.

The decider sees the Task 4 prompt (`task4/prompts.py`) plus the double-entry rules R1-R8 and the claim-centred finding block. It is scored by per-example direction-aware set F1 (`task4/scoring.py`) against human-pruned restatement-table gold (`scripts/recon/data/build_task4.py`).

Non-LLM baselines:
- keyword: accounts named in the text, with the earnings-inflating direction;
- majority set.

P3 = `ag2_t4` vs `rules`, with Holm correction across P1-P3.

## Final pre-run additions (2026-11-29)
- **Frozen Task 3 test split** (`configs/recon/experiments/T3_TEST_SPLIT.json`).
  - It holds the 68 issuer-disjoint ids from BA batches 2A/2B, with their sha256.
  - The generator aborts if the set ever changes.
  - The `t3t` track is emitted only once all 68 are human-reviewed. Until then P2 is reported on dev50 as DEV.
- **Contamination probe** (`src/finaudit/recon/probe/identity.py`, method `probe_identity`, one call per example and model).
  - The issuer name, its distinctive first word, defined short names and ticker-like abbreviations are masked.
  - The model is asked to name the company, and recognition is scored deterministically.
  - Results are stratified into recognized vs not recognized. The probe is never scored as a task condition.
- **Variance.** deepseek-v4-flash and gpt-oss-120b get two extra samples at T = 0.7 for the primary rungs (`*__s1`, `*__s2` configs). The summarizer reports the score per seed and the label-flip rate against T = 0.
- **Input-defect strata.** Task 3/4 results are split by truncated or web-residue inputs (AG2 spine flags). The inputs are not changed, because the BA reviews them as they are.
- **Paper artifacts** come from `scripts/recon/analysis/make_paper_artifacts.py`: `docs/recon/reports/paper/experimental_log.md`, `tables/*.tex` and `figures/*.tex` (pgfplots). Every number has a source pointer, and none is typed by hand.

## Run and analysis log (2026-11-29; disclose in the paper)
- **Run.** The final matrix ran in development mode on 2026-11-29 over 6 models. Known spend was about $9.2, with 0 calls of unknown cost.
  - nemotron-3-super-120b was replaced mid-run by llama-4-scout, at the user's request, for speed. Nemotron's 3 runs are kept in `runs/` and not analysed.
  - The Haiku Task 4 baseline stopped at 40/50 on its runtime stop. Haiku cost about 4× the estimate. It was resumed to 50/50 under its approved config cap.
  - Llama hit HTTP 429 rate limits. Examples with transport failures are retried by re-running the same command; they are never scored as invalid.
- **Analysis fixes, found by reading the first summary. Each fix changes no pre-registered definition.**
  - *Variance loader.* The doc track's separate T1-X and T2-X variance runs overwrote each other, and now merge. Before the fix, seed scores were computed on one task only.
  - *`_norepair`.* It now re-parses the first decision text with the final parser (lenient, same validity rules). This reproduces the final label on all 1,000 records without a repair. Before, it used the raw decider parse, which kept duplicates, case typos and out-of-vocabulary accounts. Only Task 4 changes.
  - *Keyword-cue stratum.* It was pre-registered in §9 but missing from the summarizer, and is now implemented. The definition is `concept_graph.annotate(...).suggestion == gold`, which reproduces the 22/10 split above.
- **Added after the first look at P1-P3, and labelled as such:**
  - post-hoc contrasts: rules vs baseline, and *_norepair vs the P1-P3 comparators;
  - the repair-transition diagnostic;
  - doc-by-task balanced accuracy;
  - a spend table.
- **Outcome.** See `docs/recon/paper/RESULTS_SUMMARY.md` (A1-A13). P1 is a significant loss, P2 a non-significant loss, P3 null (Task 4 gold provisional). The repair round causes most of the gap. Structure ≈ flat ≈ shuffled. The §12 fallback items 3-4 hold only partly (item 4: cue de-amplification without equal accuracy).
