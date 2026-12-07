# dev50: a 51-example development set with matched Task 2 controls (DATA CARD, status: UNREVIEWED)

**Purpose.** A small, fast set to check whether method conditions improve *discrimination* (not just recall) before scaling.
Every label is an LLM-drafted proposal (`annotation_origin = llm_proposed`, `review_status = unreviewed`). Nothing here is gold
until a human records decisions with `afb review-import`. The review sheet is `data/recon/review/archive/dev50_single_sheet/review_packet.csv` (+ `.md`), and the
deterministic audit is `data/recon/review/archive/dev50_single_sheet/AUDIT.md`.

Build: `PYTHONPATH=src python -X utf8 data/recon/curation/make_dev50.py`. It makes live SEC requests (declared UA, ≤1 req/s, cached in
`.cache/sec`) and needs `data/recon/v2_draft` and `data/recon/batch_02`, which are built with
`afb collect build data/recon/curation/batch_02/spec_task3.json --out data/recon/batch_02`. Validation:
`afb validate data/recon/dev50` reports 0 errors.

## Composition

| task | n | labels | sources |
|---|---|---|---|
| Task 1 profit-source attribution | 4 | 2 `false` (misleading) / 2 `true` | v2_draft (Synchronoss, Mattel ×2, Kraft Heinz) |
| Task 2 misleading narrative | 12 | 7 `true` / 5 `false` (matched controls) | v2_draft (5) + `data/recon/curation/dev50/spec_t2_pairs.json` (7) |
| Task 3 fraud mechanism | 35 | 7 per category | v2_draft (5) + batch_02 stratified sample (30; seed 20261121, core-fit first) |

### Task 2 pairs (passage only is model-visible; label evidence is the SEC order)

| issuer | misleading passage (`true`) | matched control (`false`) | control type (T2-R4) |
|---|---|---|---|
| Rollins | Q1 2016 10-Q "40th consecutive quarter…" (v2_draft); Q2 2017 10-Q "45th consecutive quarter…" (order quotes it) | Q1 2019 10-Q MD&A overview (same section; discloses lower net income) | clean period |
| Compass Minerals | FY2017 10-K capacity table: Goderich 8,000,000 tons (order ¶31–32: materially false) | FY2020 10-K capacity table: same 8.0M figure, design-capacity definition with caveats | corrected narrative (**hard / boundary**) |
| Kraft Heinz | FY2017 10-K US segment and consolidated Adjusted EBITDA credited to Integration Program savings | FY2021 10-K US segment Adjusted EBITDA (decline with quantified drivers) | clean period |
| Synchronoss | FY2016 10-K revenue growth credited to new licences (v2_draft) | FY2016 restated MD&A (v2_draft); FY2021 10-K revenue bridge | corrected narrative; clean period |
| Mattel | Q3 2017 valuation-allowance paragraph (numeric-only error; T2-R3 boundary) | none | none |

Known limitations (state these in any write-up):
1. Some positives are not detectable from the passage alone. The Compass capacity table is false only given internal mining
   facts, and AuditFraudBench's design has the same property. Report an `input_sufficient` split once reviewers record it.
2. The controls come from the same issuers as the positives. That controls for style and topic, but a model that memorised the
   enforcement record could still separate them by period. Contamination is a separate probe.
3. The Task 3 labels were drafted by a Claude model, so Claude-family results (claude-haiku-5.5) carry a self-preference caveat.
4. n is tiny: Task 2 n = 12 and Task 1 n = 4. Use these numbers to choose what to scale, not to make claims.
