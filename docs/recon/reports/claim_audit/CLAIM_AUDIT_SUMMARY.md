# Claim-audit packet: summary (deterministic; NO model call; every row `unreviewed`)

REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES

45 stored responses (A, B, C x 15 examples) -> 167 sentence-level claims. Fields: `response_id, example_id, condition, exact_output_claim, claim_type, model_visible_support_span, candidate_issue, review_status` (+ support class and basis). Rows are sorted priority 1 (the examples already identified as problematic: BBSI/Mattel/Synchronoss Task 1, Synchronoss and Rollins Task 2, UPS/Elanco/Mattel Task 3) then the rest.

**Support classes** (input faithfulness only; the model-visible input = case text, Task 1 figures, for Task 3 the five category definitions): `exact_source_statement` (verbatim or near-verbatim, or every number equals an input figure); `deterministic_derivation` (every number is an arithmetic difference/ratio of input figures, formula in `support_basis`); `model_inference` (partly supported by overlap, or flagged: paraphrase or inference, unverified); `no_identified_support` (no support found: NOT proof of falsity). Claim types: numeric, temporal, causal, accounting_mechanism, intent, other (one primary type per sentence by the priority intent > numeric > temporal > causal > mechanism > other; all matched types in `claim_types_all`).

| condition | responses | claims | by type | by support class | claims with a candidate issue |
|---|---|---|---|---|---|
| A | 15 | 53 | {'numeric': 13, 'causal': 7, 'temporal': 1, 'accounting_mechanism': 8, 'other': 9, 'intent': 15} | {'model_inference': 31, 'no_identified_support': 12, 'exact_source_statement': 7, 'deterministic_derivation': 3} | 15 |
| B | 15 | 60 | {'temporal': 3, 'numeric': 13, 'other': 10, 'causal': 10, 'intent': 14, 'accounting_mechanism': 10} | {'model_inference': 31, 'no_identified_support': 16, 'exact_source_statement': 11, 'deterministic_derivation': 2} | 15 |
| C | 15 | 54 | {'numeric': 12, 'other': 6, 'temporal': 2, 'causal': 8, 'intent': 19, 'accounting_mechanism': 7} | {'exact_source_statement': 14, 'deterministic_derivation': 3, 'no_identified_support': 11, 'model_inference': 26} | 12 |

Numeric tokens by support status (units normalised): A: exact=28, derived=7, none=2; B: exact=23, derived=6, none=0; C: exact=30, derived=5, none=0

**Do not read the per-condition counts as quality scores.** n = 15 per condition, the rules were written once and their precision against human judgement is unknown, several rules flag vocabulary that the task definitions themselves use, and explanation quality has not been adjudicated.

## Rules (automation reliability)

| rule | reliability | what it checks |
|---|---|---|
| R1_number_without_identified_support | reliable, automatic | A number (after unit normalisation: thousands/millions/billions -> USD, percent kept separate, one unit of the last displayed digit allowed for rounding or truncation) equals no figure stated in the input and is not an arithmetic difference or ratio of input figures. |
| R2_stated_comparison_is_arithmetically_false | reliable only for the verb 'exceeds'; other comparators abstain | 'X exceeds Y' with both numbers normalised to the same kind and X <= Y. 'X higher than Y' is a difference expression and is deliberately not checked. |
| R3_same_period_restatement_adjustment_used_as_period_change | pattern is mechanical; whether it is an error needs a reading of the labels | A reported/restated pair for ONE item and period is described with change wording and contradiction wording against the narrative (same or next sentence), or the narrative's own stated change is said to be contradicted by the restated figures. |
| R4_intent_term_absent_from_case_input | term check reliable; whether intent is implied needs domain review | An intent/manipulation word in the explanation (not negated) does not occur in the case input; says whether it occurs in the task definitions or task instructions. |
| R5_named_mechanism_not_stated_in_case_input | term check reliable; mechanism inference needs domain review | A named accounting mechanism (e.g. 'channel stuffing', 'revenue recognition') whose content words never co-occur in one case-input sentence. |
| R6_period_not_in_input | reliable, automatic | A year in the explanation appears nowhere in the input. |
| R7_cites_representation_annotations_as_support | term check reliable; condition B only | The explanation cites 'cues' or 'flags' (B's annotations) as support. |
| R8_absence_assertion_from_the_input_alone | flag only; never a finding | The explanation asserts absence of something ('no evidence of...'); the input alone cannot establish absence elsewhere. Not proof of falsity either way. |
| R9_intent_wording_while_input_uses_error_wording | term check reliable; interpretation needs domain review | An intent word is used while the input itself uses error wording ('erroneously', 'error', ...). |

## Review
Open `claim_audit_packet.csv`; fill `reviewer`, `reviewer_decision` (e.g. supported / unsupported / needs_evidence / not_a_claim) and `review_status`. Nothing here is adjudicated; no human decision is invented.
