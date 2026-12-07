# Document-grounded track (E-DOC): passage-only vs cross-section 10-K verification

Status: implemented 2026-11-23 (`src/finaudit/recon/graph/doc_context.py`, conditions `rules_doc` and `audit_graph_doc`).
No results yet: the first runs on Irvin's reviewed sets are planned in `configs/recon/experiments/doc_track/PLAN.json`.

## Question

The paper's Task 2 shows a model one passage; Task 1 shows one management sentence plus two small tables. Forensic
auditors never judge a sentence alone: they cross-check it against the rest of the same filing. **How much of each
misstatement becomes detectable from the contemporaneous original filing alone, and which cases stay undetectable
even then?** The passage-only track stays untouched (paper-comparable, AGENTS.md rule 3). The document-grounded
track is reported separately, bannered `EVIDENCE-AUGMENTED`, and never pooled.

## What the model sees in each condition

| condition | calls | model-visible input |
|---|---:|---|
| `baseline` | 1 | paper prompt, task input only |
| `rules` | 1 | + guideline decision rules |
| `audit_graph` | 2–3 | TNS-AuditGraph over the task input |
| `audit_graph_ext` (E-C3) | 2–3 | + top-3 bag-of-words paragraphs from the same filing (existing, naive) |
| **`rules_doc`** (E-DOC) | 1 | `rules` + section-routed context + deterministic checks |
| **`audit_graph_doc`** (E-DOC) | 2–3 | `audit_graph` + the same context as Tier-2-citable passages |

The 2×2 {`rules`, `audit_graph`} × {passage-only, doc} separates the value of the extra evidence from the value of
the graph method. `audit_graph_ext` against `audit_graph_doc` isolates the routing.

## The context (built once, frozen, audited)

`scripts/recon/data/build_doc_context.py <dataset>` writes `<dataset>/doc_context.jsonl` and a human-readable
`doc_context_summary.md`. Runs read only that file, with no network at run time. Its SHA-256 is part of the plan ID,
so approving a plan approves the exact context.

1. **Section routing.** Item headings of the original 10-K / 10-Q are mapped to logical sections. Table-of-contents
   entries and running page headers are discarded: the longest merged span per item wins, and 10-Q items are keyed
   by part. Sections: MD&A (10-K Item 7 / 10-Q I-2), financial statements and notes (Item 8 / I-1), controls
   (Item 9A / I-4), risk factors (Item 1A / II-1A), legal proceedings (Item 3 / II-1), changes in accountants
   (Item 9). A filing whose headings cannot be found (e.g. an Exhibit 13 annual report) falls back to the whole
   document, labelled "item not identified".
2. **Topic routing.** The input's topics (revenue, backlog, margin, tax, depreciation, goodwill, liquidity, credit,
   related party, reserves, security, compliance, other income, income) pick the financial-statement notes whose
   heading matches. Each remaining section contributes its best-scoring prose paragraph (topic hits + lexical overlap),
   windowed to the most relevant sentence. Budget: at most 6 passages of up to 700 characters each. Table rows,
   table captions and the target passage itself are excluded.
3. **Deterministic checks** (no LLM; shown with their numbers and periods, citable as Tier-2 evidence):
   * `ICFR`: controls conclusion. `not_effective`, `material_weakness_disclosed` (negations and auditor boilerplate
     excluded), `prior_weakness_remediation_described` or `effective`.
   * `AUDITOR_CHANGE` (Item 9) and `REGULATORY_MENTIONS` (sentences naming the SEC, DOJ, subpoenas, class or
     derivative actions in Legal proceedings / Risk factors).
   * XBRL ratios from the SEC companyfacts API, **restricted to facts whose accession equals the filing's own**:
     SGI, DSRI, GMI and TATA, flagged against the Beneish (1999) manipulator means (1.607 / 1.465 / 1.193 / 0.031;
     TATA only for annual periods). Also reported without a flag: OCF vs net income, inventory growth minus revenue
     growth, and the effective tax rate.
   * Narrative-vs-statement consistency: whether the input's dollar amounts match a value tagged in this filing's
     statements, and whether the input's revenue direction words agree with the XBRL revenue change.

## Anti-leakage contract (re-checked by `audit_doc_context`; the build refuses to write on any failure)

1. Text only from the example's `input_source` filing, and only if it is an original 10-K / 10-Q / 20-F. Never
   10-K/A, 10-Q/A, 8-K, AAER, SEC orders or later filings.
2. XBRL facts only from the filing's own accession, never filed after its date.
3. No passage may share an 8-word shingle with any label-support or explanation-support quote, the gold or proposed
   explanation, or the input itself.
4. Paragraphs matching the hindsight regex (AAER, "restatement of previously issued", Item 4.02, ...) are dropped.
5. Every passage is a verbatim slice of the filing's extracted text (offsets re-checked).

## First build (2026-11-23)

| dataset | contexts | XBRL ok | passages | flags |
|---|---:|---:|---:|---:|
| irvin_t1_v2 (Task 1, 32) | 32 | 27 | 115 | 32 |
| irvin_t2 (Task 2, 30) | 30 | 26 | 82 | 7 |

A free sanity check, not a result: on its own, no deterministic flag separates the classes well. On Task 1, ICFR
problems appear in both fraud and honest-error original filings. Any gain must come from the model reading the
routed passages against the claim, not from a flag. That is the honest framing for the paper.

## Known limits and next steps

* Governance (Items 10–13) is usually incorporated by reference from the proxy (DEF 14A). It is cross-document and
  not routed yet.
* Banks have no standard revenue tag, so SGI/DSRI/GMI are missing for them (status `partial`). OCF, TATA and the
  tax rate are still computed.
* Pre-XBRL filings (before about 2009–2011) get text routing only (status `unavailable`).
* Next cross-document sources, all dated on or before the original filing: the prior period's 10-Q/10-K for the same
  topic (language drift), the earnings-release 8-K (Item 2.02) of the same period, and XBRL trends across earlier
  accessions.
* Report per case where the clue is: in the passage / elsewhere in the same filing / nowhere before the SEC stepped
  in. That is Irvin's "where is the clue?" tag (README next step 3), and it is what makes the track's headroom
  measurable.
