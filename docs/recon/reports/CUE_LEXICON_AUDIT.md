# Cue lexicon audit (representation structured_facts_v2)

Lexicon sha256 `1ddc65d0d0ef1cede2fecdf3a2745cb86e7095de223a59ab254ae98410a00c99`. Cue tags are lexical matches shown with their character spans; they are not predictions.

## Provenance
- Written by the coding assistant (an LLM) in sprint 2 as generic financial-reporting vocabulary. **No external resource, no model output, no run result, no gold label** was used.
- It was written AFTER the assistant had seen the draft examples and had read the paper's Task 3 category definitions. That is a risk, not a defence: it is why this audit compares the lexicon with the definitions and removes characterising words.
- Cue types shared by all tasks: `comparison`, `causal`, `hedge_or_forward`, `non_gaap_or_adjusted`, `reporting_period`. Task 3 only: `actor`, `action`, `accounting_object`, `timing`, `purpose`. Type names are neutral descriptions of grammatical role; none is a category name.

## Full lexicon (regex alternatives)

- **comparison** (all tasks): `increas\w*`; `decreas\w*`; `declin\w*`; `improv\w*`; `grew\w*`; `growth`; `higher`; `lower`; `compared (?:to|with)`; `versus`; `year[- ]over[- ]year`; `reduc\w*`; `rose`; `fell`
- **causal** (all tasks): `due to`; `driven by`; `primarily`; `mainly`; `as a result of`; `attributable to`; `because`; `resulting from`; `result of`; `reflect\w*`; `partially offset`
- **hedge_or_forward** (all tasks): `expect\w*`; `believe\w*`; `anticipat\w*`; `may`; `could`; `intend\w*`; `outlook`; `substantially all`; `approximately`
- **non_gaap_or_adjusted** (all tasks): `non-gaap`; `adjusted`; `as adjusted`; `excluding`; `pro forma`
- **reporting_period** (all tasks): `fiscal (?:year )?\d{4}`; `FY ?\d{2,4}`; `Q[1-4] ?\d{0,4}`; `(?:first|second|third|fourth) quarter`; `year ended [A-Z][a-z]+ \d{1,2}, \d{4}`; `quarter ended [A-Z][a-z]+ \d{1,2}, \d{4}`; `\b20\d{2}\b`
- **actor** (Task 3 only): `chief (?:executive|financial|operating|accounting) officer`; `\bCEO\b`; `\bCFO\b`; `\bcontroller\b`; `senior (?:management|executives?)`; `\bexecutives?\b`; `\bofficers?\b`; `\bmanagement\b`; `the company`; `\bemployees?\b`; `\bauditors?\b`; `\bsuppliers?\b`; `\bcustomers?\b`
- **action** (Task 3 only): `recogni[sz]\w*`; `record\w*`; `reduc\w*`; `capitali[sz]\w*`; `defer\w*`; `restat\w*`; `adjust\w*`; `reclassif\w*`; `accru\w*`; `approv\w*`; `direct\w*`; `report\w*`; `disclos\w*`
- **accounting_object** (Task 3 only): `revenues?`; `sales`; `reserves?`; `allowances?`; `expenses?`; `costs?`; `inventor(?:y|ies)`; `impairment`; `liabilit\w+`; `accru\w+`; `earnings`; `net income`; `goodwill`; `receivables?`; `savings`; `rebates?`; `margins?`; `tax\w*`; `disclosures?`; `financial statements?`
- **timing** (Task 3 only): `before`; `after`; `prematurely`; `period[- ]end`; `quarter\w*`; `later periods?`; `prior periods?`; `fiscal \w+`; `in advance`; `until`
- **purpose** (Task 3 only): `to (?:meet|achieve|hit|reach|avoid)`; `targets?`; `earnings per share`; `EPS`; `guidance`; `expectations`; `analysts?`; `in order to`

## Check 1: target labels and label paraphrases used as verdicts
- Label identifiers (REVENUE_TIMING, ACCOUNTING_ESTIMATE, EARNINGS_SMOOTHING, EXPENSE_DEFERRAL, NARRATIVE_DISTORTION) and their word forms appear in **no** pattern, no cue-type name and no generated field: True (also asserted by `tests/test_structured_facts.py` on every example).
- No cue type or field name expresses a verdict (no field such as 'premature_recognition', 'misleading', 'fraud', 'category'). Cues say only that a listed word occurs at a span.
- **Removed in v2 as characterising words** (they carry the enforcement order's judgement rather than a neutral act): action: fail\w* to, mislead\w*, false\w*, inflat\w*, overstat\w*, understat\w*, misstat\w*, omit\w*, conceal\w*, improperly, without (?:support|basis|documentation). The neutral verbs `accru*, approv*, direct*, report*, disclos*` were added so `action` is not left thin.
- Gold-derived annotations: none. The lexicon and extraction code never read `proposed_label`, `gold_label`, explanations, review notes or hidden evidence (the extractor receives `TaskExample.inputs` only; tested).

## Check 2: overlap with the paper's Task 3 category-definition wording (already in every prompt)

- `comparison`: reduce
- `causal`: primarily
- `hedge_or_forward`: intended
- `action`: capitalization, capitalizing, deferral, disclosures, recognizing, record, reduce, reported
- `accounting_object`: allowance, costs, disclosures, earnings, expense, expenses, impairment, liabilities, reserve, reserves, revenue, sales
- `timing`: before
- `purpose`: targets

These words occur in the category definitions because the definitions describe accounting practices in ordinary vocabulary; matching them in a case narrative is not a verdict, but a model could treat a tag as a hint toward the definition containing the same word. Kept (neutral nouns and verbs), disclosed here; the format-control condition C has no cue tags, so any effect of tags is separable from the JSON format.

## Check 3: what `unstated` means

Each entry begins `Not explicitly stated in this input:` and the facts object carries `unstated_meaning`: *not explicitly stated in the model-visible input above (found by the cue lexicon or figure scan); it does not mean the company left it out of its disclosures and it is not a finding that anything was omitted or misleading.*
Revised v2 wording (v1 had e.g. 'the passage alone gives no corroborating or contradicting data from other filings', which referred to material outside the input and fired on every Task 2 item; it is removed). Flags that can fire:
- Task 1: no figure in the management explanation; whether the named drivers account for the reported-versus-restated differences (fires on every Task 1 item because the input never states it).
- Task 2: comparison wording with fewer than two figures.
- Task 3: no purpose-cue wording matched; no figure.

## Per-example cue counts (all 15 examples; sanity view, no labels used)

| example | task | sentences | cue hits by type |
|---|---|---|---|
| bbsi_aaer3977_t1 | task1 | 4 | causal=6, comparison=7, hedge_or_forward=1, reporting_period=7 |
| bbsi_aaer3977_t3 | task3 | 3 | accounting_object=10, action=5, actor=2, causal=1, comparison=1, reporting_period=2 |
| cmp_aaer4340_t3 | task3 | 7 | accounting_object=5, action=3, actor=3, comparison=4, reporting_period=7 |
| elan_aaer4537_t3 | task3 | 8 | accounting_object=19, action=2, actor=2, comparison=5, hedge_or_forward=2, purpose=3, reporting_period=5, timing=10 |
| hcsg_aaer4244_t3 | task3 | 7 | accounting_object=10, action=13, actor=6, causal=1, comparison=1, purpose=6, reporting_period=2, timing=3 |
| khc_aaer4248_t3 | task3 | 6 | accounting_object=13, action=6, actor=4, causal=1, comparison=2, hedge_or_forward=2, purpose=2, timing=2 |
| mat_aaer4355_t1 | task1 | 2 | causal=3, reporting_period=7 |
| mat_aaer4355_t2 | task2 | 9 | comparison=1, reporting_period=3 |
| mat_aaer4355_t3 | task3 | 2 | accounting_object=6, causal=1, reporting_period=3 |
| rol_aaer4294_t2 | task2 | 5 | comparison=8, reporting_period=10 |
| rol_aaer4294_t3 | task3 | 5 | accounting_object=9, action=9, actor=5, comparison=6, purpose=5, reporting_period=4, timing=6 |
| sncr_aaer4302_t1 | task1 | 6 | causal=5, comparison=6, reporting_period=6 |
| sncr_aaer4302_t2 | task2 | 6 | causal=5, comparison=6, reporting_period=6 |
| sncr_aaer4302_t3 | task3 | 4 | accounting_object=8, action=9, actor=2, causal=2, hedge_or_forward=1, reporting_period=5, timing=2 |
| ups_aaer4542_t3 | task3 | 12 | accounting_object=13, action=4, actor=3, causal=2, comparison=1, hedge_or_forward=1, reporting_period=3, timing=1 |

## Freeze
The representation code (`src/afbrecon/methods/structured_facts.py`), lexicon hash and prompt-template hash are recorded in `reports/FREEZE_dev_cmp_v3.json` BEFORE any comparison result exists. Any later change is a new representation version and a new plan ID.
