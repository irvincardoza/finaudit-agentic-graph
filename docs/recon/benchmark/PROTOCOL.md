# Protocol: independent reconstruction of the AuditFraudBench three-task evaluation

Status legend used throughout: **implemented** (code exists) · **offline-tested** (a unit test was executed) ·
**live-source-verified** (checked against real SEC data) · **model-executed** (a real model produced outputs) ·
**human-reviewed** · **proposed**. Current status (2026-11-28): human-reviewed sets are `irvin_t1_v2` (32 Task 1),
`irvin_t2` (30 Task 2) and `dev50` (51 BA-adjudicated: 46 accepted, 3 rejected, 2 escalated). The 68-case issuer-disjoint
Task 3 test pool is in BA review. No inter-annotator kappa yet. All earlier `dev50` model runs were scored against LLM
drafts; re-score them with the imported labels before citing them.

## Task changes (dated decisions; required before any code change, AGENTS.md rule 3)
- **2026-11-28: the professor allows slight task changes.** The decisions recorded on that date are:
  1. **Tasks 1-2 are two-class.** They have matched negative controls (T1-R7 holds-up cases; T2-R4 corrected-narrative,
     clean-period and matched-peer passages). The task definitions and output schema are unchanged. AFB's sets are
     single-class.
  2. **An evidence-augmented track for Tasks 1-2 (separate, bannered, never pooled).** The model sees the original
     input plus context routed from the SAME original filing: sections, table rows and code-computed checks. It never
     sees later filings, SEC orders or restatement text. The conditions are `rules_doc`, `rules_doc2` and `ag2*`. The
     passage-only track stays paper-comparable.
  3. **Task 3 keeps exactly five categories.** Annotators may record `secondary_category=<LABEL>` in comments for
     multi-mechanism orders. This is for analysis only and is never a label.
  4. **`input_evidence_sufficient` is reported as a stratum, never as a label.** Its definition for negatives is open
     (see data/recon/review/ba_returns/batch_1_dev50/AUDIT.md).
- **2026-11-28 (second set), decided by Daksh under the professor's permission:**
  5. **Task 1, attribution under restatement.** The task and output are unchanged. Pre-registered strata:
     - *numbers-changed* (any restated line differs) is the primary Task 1 stratum. The "numbers unchanged → holds up"
       shortcut solves the unchanged stratum by construction.
     - *driver survival*, computed by code from the input tables: restated driver-line change / reported change, binned
       as holds ≥ 0.9, reduced 0.5-0.9, contradicted < 0.5 or sign flip, n/a when no driver line exists.
     It is a stratum only. It is NOT a scored output, because the tables are model-visible and the arithmetic is
     trivial. More numbers-changed holds-up cases are an open data request.
  6. **Tasks 1-2 cross-section ("T1-X", "T2-X") is a named setting.** The original input plus same-filing context:
     MD&A neighbours, notes and table rows on the claim's account hubs, controls, and code-computed checks. Never later
     filings, SEC orders or restatement text. It is the formal name of the evidence-augmented track (`rules_doc2`,
     `ag2*`). The passage-only setting stays AFB-comparable.
  7. **Task 3 keeps exactly five classes and the same output.** For multi-mechanism orders, the annotator's
     `secondary_category` (recorded in review comments) defines an analysis stratum: accuracy on single- vs
     multi-mechanism orders, and the share of errors that equal the human runner-up. There is no prompt or schema change.
  8. **New Task 4, misstatement localization.**
     - **Input:** the same misconduct description as Task 3.
     - **Output:** `affected_accounts`, the set of `ACCOUNT:direction` pairs. The accounts come from a closed 18-account
       statement-line vocabulary (`src/finaudit/recon/task4/accounts.py`); the direction is `overstated` or `understated` in
       the originally reported statements.
     - **Gold:** candidates are generated deterministically from the issuer's own restatement tables ("As previously
       reported | adjustment | As restated/revised") in its corrective 10-K/A or next 10-K. Totals and subtotals are
       excluded, and so are standards-adoption tables. A human reviewer then prunes the accounts unrelated to the
       enforcement finding via `afb review-import`. No LLM-made gold.
     - **Empty set:** used only when the human-reviewed Task 3 label is NARRATIVE_DISTORTION and no restatement table
       exists.
     - **Metrics:** primary is per-example direction-aware set F1, averaged over examples. Also direction-agnostic F1
       and exact match.
     - **Shortcut baselines:** accounts named in the text with the earnings-inflating direction, and the majority set.
- **2026-12-04: professor's feedback on the graph approach, recorded by Irvin.**
  9. **Agentic full-filing graph (conditions `t1x_agent*`, `t2x_agent*`), inside the T1-X / T2-X cross-section track.**
     - **Context:** the WHOLE original filing the input came from (the `_orig` source of the case), turned into a
       document graph by code: sections, paragraphs, sentences, tables, rows, numbers, accounts, periods and
       cross-references. Never the restated filing (`_rest`), SEC orders (`_order`) or anything filed later. The
       model-visible input is unchanged (Task 1: quote + both tables; Task 2: passage), and the passage-only and
       paper-comparable settings stay as they are.
     - **Loop:** layer 0 is the task input. A judge model answers with a verdict, a confidence and the questions it
       still has. While confidence is below a fixed threshold and fewer than a fixed number of rounds (default 10)
       have run, an extractor model chooses which graph neighbours to add next (layer 1, 2, …), quoting node IDs;
       code checks every ID and quote. The judge may challenge the extractor's evidence and the extractor may answer
       "not in the filing". The final answer uses the same output JSON as the task.
     - **Failure analysis:** for wrong final answers, a separate model explains the likely cause (for example missing
       context, wrong evidence, misread numbers). This is an analysis artifact only, never a label or a score.
     - Results are bannered and never pooled with the passage-only track. Labels are unchanged.
     - **Pilot, 2026-12-04 (5 Task 1 cases, $0.0007, plan 95f2c141a1f8f8ef; a design check, not a result):** the judge
       read the paper's wording literally ("explain the change from reported to restated") and answered false on 5/5,
       and it reported 0.95 confidence on layer 0 in 5/5, so the extractor never ran. Changes made before any scored
       run: the judge prompt adds the existing Task 1 / Task 2 decision rule (`RULES`, the same text as the `rules` and
       `rules_doc*` conditions), and the judge cannot stop before one extractor layer (`min_rounds = 2`). Threshold 0.8
       and the 10-round limit are unchanged. The pilot cases are reported as pilot, not pooled with the scored run.
     - **Control (`mode = "no_graph"`):** the same judge prompt, decision rule and output keys with no filing evidence
       and no extractor, one call per case. Every agentic result is reported next to this control on the same cases.
       The failure analyst now sees each round's judge reasoning, not only the verdicts.
     - **Council variant (`mode = "council"`, 2026-12-04, Irvin):** the same document graph, with more agents:
       three section extractors that each search only their part of the filing (MD&A; financial statements and notes;
       the rest: business, risk factors, controls, legal), a critic that argues for the opposite answer and raises
       challenges, and a judge that must accept or rebut each open challenge before it may stop. Stop rule: judge
       confidence >= threshold AND no open challenge AND at least `min_rounds`; or the round limit; or no agent adds
       anything new. Code still validates every node ID and keeps the original-filing-only rule. Models are fixed in the
       config before running (Claude Opus 5.5 judge and critic, Claude Haiku 5.5 extractors). Its control is the
       no-graph judge with the SAME judge model.
       Pilot 2026-12-04 (Task 1, 5 cases, $0.52, plan 888c4fce5b8174e2) found a bug, fixed before any scored run: many
       critic and analyst replies were cut off by their token limits and discarded, so challenges and evidence were
       lost and some cases stopped early. Fix: higher limits (judge 3000, critic 2500, analysts 2000), shorter replies
       requested, complete items salvaged from a cut-off reply, and a failed critic reply no longer counts as "no new
       challenge".
       Scored run 2026-12-04 (Task 1, 5 cases, $3.52, plan edfe8f25ae5e8f15, graph v1): 2/5, balanced accuracy 0.5,
       the same verdict as the Opus no-graph control ($0.14, plan 59a17ba3cb5b70ad) on all 5. The failure analyst gave
       `task_or_label_ambiguity` for the 3 misses (the two clauses of the Task 1 rule; raised with the team).
  10. **The graph as a navigation aid, and graph v2 (2026-12-04, Irvin).**
     - **Aim, stated before the runs below:** the graph lets agents read a small, justified part of the filing instead
       of the whole document. The claim being tested has two parts. (a) The graph council matches or beats a judge that
       gets the WHOLE original filing, while using far fewer input tokens. (b) It beats agents that navigate by
       keyword search alone with the same evidence budget. Both parts are reported, whichever way they come out.
     - **Conditions (same cases, same judge model, same decision rule and output keys):** `council` (graph v2),
       `council_keyword` (the same council, but each analyst menu holds keyword matches only, no graph edges; layer 0 is
       the same seeds), `full_filing` (one judge call with the entire original filing text in the prompt, nothing else;
       never truncated: a filing that does not fit is reported as invalid), and `no_graph`.
     - **Metrics:** accuracy and balanced accuracy, plus the reported input tokens, output tokens and cost per case,
       per role. Small samples (5 cases) are design checks, reported as such.
     - **Provenance:** every node an agent adds is stored with the edge it was reached by (edge type and the evidence
       node it came from, or "keyword"), the agent, its stance and its stated reason.
     - **Graph v2 (fixes from an audit of the v1 graphs of the 5 Task 1 cases; v1 runs stay reported as v1):**
       `same_number` now needs the row label to share a content word with the sentence holding the amount, unless the
       amount has 5 or more significant digits (in a spot check of 15 v1 links, about 11 were coincidences, such as an
       R&D amount linked to a product-revenue row); all-capital note headings ("5. FINANCE RECEIVABLES") are detected
       after Item 8 when the note numbers run in order (one v1 filing had 1 note section instead of about 15);
       `mentions` to an ACCOUNT hub now needs the term in a row label, a section title or a paragraph's first
       sentence, and a section whose title names an account gets an `about` edge to it (v1 "revenue" hubs linked
       100-156 nodes, so 54% of analyst additions came through them).
  11. **Red-flag checklist for the council (`mode = "council_checklist"`, 2026-12-04, Irvin), recorded before any run.**
     - **Why:** in the first Task 2 council run (plan a68b546ff90255ca), the agents found warning signs in the filing,
       but the judge did not test the passage's claims against them. The checklist gives the agents a fixed set of
       questions taken from published sources, not from our cases. The questions cover half-truths (Macquarie v. Moab,
       2024), known trends and uncertainties (Reg. S-K Item 303), earnings-manipulation indices (Beneish: receivables,
       margins, depreciation, accruals) and goodwill impairment indicators (ASC 350-20-35-3C). The exact list is
       `CHECKS` in `src/finaudit/recon/docgraph/council.py`.
     - **How it works:** the judge must mark every check `flag`, `clear`, `not_applicable` or `unknown`, citing node IDs.
       Code routes each `unknown` check to the section analyst named for it. The judge cannot stop while a check is still
       `unknown`, unless the round limit is reached. For Task 1, code adds exact computed facts from the task input:
       reported and restated change per line, the share removed, any sign flip, and each line's share of the first
       line's change. The decision rules (`RULES`) are unchanged.
     - **Task 2 reading note (needs team confirmation):** the judge is told that the rule's "balancing context" means
       what the passage itself discloses, and that facts found elsewhere in the filing are used to test the passage's
       claims. This line comes from the Hertz case above and the half-truth standard, so it is disclosed as such.
     - **No tuning on reported cases:** the checklist was written after seeing 3 of the 5 Task 2 pilot cases (Hertz,
       UPS, HP). It is therefore tested only on 10 Task 2 cases not looked at before. They are the first 5 true and the
       first 5 false in file order, after excluding the 5 pilot cases: t2vmw, t2gtat, t2ocn, t2elan, t2ua, t2ctxs,
       t2asys, t2zts, t2lulu, t2chd. The Task 1 set is chosen the same way: aaer3593ctrl, aaer4330ctrl, xdkng, xtwnk,
       xbbcp, aaer3806, aaer4283, aaer4247, aaer4510, aaer4091. On each set, the comparison is `council` vs
       `council_checklist` with the same settings, which are cheaper than item 9: at most 4 rounds and a Claude Haiku 5.5
       critic. No prompt is changed after these runs; a later change means a new set of unseen cases.
     - Result (2026-12-04): the checklist gave the same verdict as the plain council on all 10 Task 2 cases (6/10, 1 of 5
       misleading caught, plans 6680b58b0740956b and 2ec65189e20ec3aa). It is kept as a tested condition, not the main method.
  12. **Final graph-track runs (2026-12-04, Irvin), recorded before running.** Main method = the item 9 council on graph v2 with
       the item 11 cheaper settings (at most 4 rounds, Claude Haiku 5.5 critic and analysts, Claude Opus 5.5 judge), no
       checklist. It runs on ALL reviewed cases: `irvin_t1_v2` (32) and `irvin_t2` (30), configs `t1x_final32__claude`,
       `t2x_final30__claude`. Controls on the same cases: `*_final*_nograph__claude-opus` (no filing) and, optionally,
       `*_final*_full__claude-opus` (whole filing; a filing too large for the model is reported invalid, never cut).
       `scripts/recon/analysis/agent_summary.py` makes the table from the saved records and reports it twice: all cases, and
       without the 20 design cases used while building the method (items 9-11). Bannered T1-X/T2-X track, never pooled
       with the passage-only results.
- **2026-12-04, Irvin (branch `irvin/doc-graph`): document graph and graph-walking agents, inside the T1-X / T2-X
  setting (item 6).** Recorded before any run.
  - **Graph:** code-only graph of the ORIGINAL filing (`src/finaudit/recon/docgraph/build.py`, `DOCGRAPH_README.md`). Never
    the restated filing, SEC orders or 8-Ks: the builder refuses them.
  - **Agents** (`src/finaudit/recon/docgraph/walk.py`): a planner breaks the question into sub-questions. One explorer per
    sub-question walks the graph with three tools: `search` (keywords), `traverse` (edges from given nodes) and `read`
    (full text of given nodes). Each step records a short visible rationale and adds cited notes to a shared notebook.
    Code checks every note: cited IDs must exist and have been read, and every number in the note must appear in the
    cited text; failing notes are dropped and logged. A critic raises one round of challenges, each followed up by one
    more explorer. The judge answers from the verified notebook only, in the task's own output JSON.
  - **Sources of the design:** LocAgent (search / traverse / retrieve tools over a code graph), GraphReader (rational
    plan, notebook, capped function calls per path) and our item 9-11 runs (a critic changed one verdict, GT Advanced).
  - Task definitions, labels and the passage-only setting are unchanged. Results are bannered and never pooled with the
    passage-only track. How the method enters the paper is not decided.
  - **Data:** `irvin_t1_v2`, `irvin_t2`, and the Task 1/2 cases of `reviewed_v1` (reviewer BA-1; task files and the original
    filings' text copied unchanged from `manish/integration-2026-11-30`). For `reviewed_v1` the filing is the one the input
    was quoted from (its `input_source` evidence); a case whose input comes from a restated filing is refused.
  - **Pilot, 2026-12-04 (Task 1, reviewed_v1, plan 3b3b53a428ffe026; a design check, not a result):** two bugs, fixed
    before any scored run. Explorers put findings in their sub-question answers, which did not reach the judge (one case
    ended with an empty notebook), and node IDs such as "P204" were read as numbers, so good notes were dropped. Fix:
    each sub-question answer enters the notebook, checked like a note; node IDs are ignored by the number check; reading a
    section lists what it starts with.
- **2026-12-05, Irvin: two graph-track tasks and a standalone repository (recorded before any code, per AGENTS.md rule 3;
  needs professor and team approval).** The graph is not expected to raise Task 1-3 accuracy, so it is also used for two
  tasks of its own. Names here are **G4** and **G5** because this repo's `src/finaudit/recon/task4` already means misstatement
  localization; in the standalone repo they are called Task 4 and Task 5.
  - **G4, red-flag localization:** input a full original filing; output ranked places (nodes) that do not add up, each
    with a rule and its published source. Rules are code (16: Beneish 1999, Dechow et al. 2011, Sloan 1996, PCAOB AS 2110,
    SEC 33-8350 and others), thresholds are arguments. An optional model call may rank flags and explain them but may not
    delete one, and numbers in its reasons are checked against the flagged text. G4 is independent of Tasks 1-3 (decided 2026-12-05):
    their labels are not its answer key. It is described by flags per rule per filing, and scored only against a human key of
    located problems in full filings, which does not exist yet.
  - **G5, queryable filing:** input a full original filing and an auditor's question; output an answer, the cited nodes and
    the steps. Structured questions ("rows that rose more than X%") are answered by code over table rows whose header names
    two years; free questions by a tool-using agent whose answer is code-checked (cited nodes read, numbers in the text).
    Starter gold is computed by code and is **unverified** until the auditor checks it. Measures: cited-node precision/recall and
    tokens sent vs whole-filing size.
  - **Standalone repository:** all graph-track code, only auditor-reviewed data and these two tasks live in
    `irvincardoza/finaudit-agentic-graph` (package `finaudit`), which is the intended final submission. This branch keeps the
    graph builder and walking agents; new work goes to that repository to avoid two diverging copies.
  - **Bug found while building it (fixed in both places):** table values written `-15,000` were read as positive; only
    `(15,000)` was negative.
- **2026-12-06, Manish: Task 3 condition `ag2_t3_guided` (graph + improved prompt), recorded before any code or run.**
  - **What:** the decision call of `ag2_t3` with the prompt of `t3_guided_v1` in place of the `rules` prompt: paper Template 3,
    then the frozen guided block (decision procedure + overlap rules), then the same AG2 note and Task 3 graph block
    (`t3_graph`), the same output keys plus confidence. One decision call per example. It reuses the index frozen by the SAME
    model's `ag2_t3` run (`reuse_extraction_run`), so the extracted findings are identical to `ag2_t3` and the only change is
    the instructions around them. No repair round (the repair round lowered accuracy, RESULTS_SUMMARY A3), so the direct
    comparisons are `ag2_t3` before repair (`pre_repair.label`, same index) and `t3_guided_v1` (same instructions, no graph).
  - Task definitions, labels and the five categories are unchanged; Task 3 stays input-only (no filing, no augmentation).
  - **Caveat to report:** the guided block states the same guideline rules the reviewer labelled with, as for `rules`,
    `t3_guided_v1` and `ag2_t3`.
- **2026-12-06, Manish: batch 3 data (BA-1's 104 sourced leads), recorded before any download or build.**
  - **What it is:** new data, not a task change.
    - Source: `data/recon/review/ba_returns/batch_3/`.
    - Contents: 30 Task 3 leads, 29 Task 2 matched pairs and 16 Task 1 leads.
    - Each lead points to SEC documents. Model-visible text is cut verbatim from those documents with
      `afb collect build`. A passage that cannot be located is recorded as unsupported, never paraphrased.
  - **Labels:**
    - BA-1's sourcing labels enter as proposed labels only.
    - They become gold only through `afb review-import` of a sheet BA-1 fills in for the cut inputs.
  - **Dataset:** `data/recon/reviewed_v2` = `reviewed_v1` copied unchanged + batch 3.
    - `dev` and the frozen `test_t3` (68) are untouched.
    - The 30 new Task 3 items have no issuer in `reviewed_v1`. They become a second frozen Task 3 test split,
      `test_t3_b3`, fixed before any run, because no prompt or rule was written after seeing them.
    - Task 1 and Task 2 splits are grouped by issuer: 23 batch 3 issuers also appear in `test_t3`, and 10 appear in
      Irvin's sets.
  - **Flags:** six Task 3 leads are flagged `pre2011` (orders from 1999-2010, higher contamination risk).
    Every Task 3 table is also reported without them.
  - **Reporting:** Task 3 is reported in three tables, never pooled into one headline number: `test_t3` alone,
    `test_t3_b3` alone, and all of Task 3 combined, marked as containing dev items.
- **2026-12-06, Manish: improved prompts for Tasks 1 and 2 (`t1_guided_v1`, `t2_guided_v1`) and graph + improved prompt
  (`ag2_guided`), recorded before any code or run.** Purpose: the same five conditions for all three tasks
  (paper, rules, improved, graph, graph + improved).
  - **`t1_guided_v1` / `t2_guided_v1`:** built the same way as `t3_guided_v1`.
    - The paper's Template 1 / Template 2 is kept word for word.
    - ONE block is inserted immediately before "Task:". It holds a short decision procedure plus the guideline rules the
      reviewer labelled with that a model can apply to the visible input.
    - Task 1 rules: T1-R2 (direction is not the driver), T1-R3 (right driver, wrong amount), T1-R5 (comparable figures),
      T1-R6 (adjustment signs) and T1-R7b (the explained line was not adjusted).
    - Task 2: the existing `rules` sentence plus T2-R5 (name the misleading element). T2-R1, T2-R2 and T2-R4 need the
      enforcement record or the restating filing and are left out: Task 2 input stays the passage only.
    - The block adds no evidence, no examples, no code-computed hints and nothing from any item.
    - One call per example; the output keys are the paper's.
    - Frozen when this code is written, before any run on any data. They were written after earlier Task 1/2 results had been
      seen (dev and Irvin's sets), so they are not blind to those; no Task 1/2 prompt is tuned on the all-223 results.
  - **`ag2_guided` (Tasks 1-2):** the decision call of `ag2` with the matching guided prompt in place of the `rules` prompt.
    - The AG2 note, the graph block (`graph`), the output keys plus confidence are unchanged.
    - One decision call per example. It reuses the index frozen by the same model's `ag2` run (`reuse_extraction_run`). There
      is no repair round, as for `ag2_t3_guided`.
    - It belongs to the T1-X / T2-X cross-section track (evidence-augmented): bannered, never pooled with passage-only results.
    - It only covers items whose input was cut from an original 10-K / 10-Q / 20-F; others have no filing to build the graph from.
  - Task definitions, labels and output contracts are unchanged.
  - **Caveat to report:** as for `t3_guided_v1`, the blocks state rules the reviewer labelled with. Compare each guided
    condition with the paper prompt and with `rules`.
- **2026-12-06, Manish: batch 3 is confirmed by a quick check, not the full 104-row sheet (decided before any import).**
  - BA-1's labels are the reviewer's own, so they are not re-checked. What BA-1 has not seen is the passage our code cut
    from each document. BA-1 checks only the 25 cuts most likely to be off:
    - every Task 1 row (16), because the reported and restated figures were picked from the restatement table by code;
    - every row with an automated flag (11: 10 `page_residue`, 1 `no_sentence_end`). Two rows are in both groups.
    Sheet: `data/recon/review/ba_handoff/batch_3_quick_check/` (built by `scripts/recon/review/make_batch3_quick_check.py`).
  - Only rows BA-1 fills in become reviewed gold, through `afb review-import`, as for every batch.
  - The other 79 rows are reported as a separate gold stratum: "reviewer labels; passages cut by code and verified verbatim
    against the filing; passage not checked by the reviewer". They are never described as reviewed.
  - After the import, the stored model outputs are re-scored; no model is re-run.
  - **Withdrawn the same day (Manish), before the sheet was sent:** no further review round with BA-1. All 104 batch 3
    items are reported as "reviewer labels (BA-1's own sourcing); passages cut by code and verified verbatim against the
    filing; passage not checked by the reviewer". They stay unreviewed in the dataset (no `afb review-import`) and are never
    described as reviewed. The 25-row sheet stays in `data/recon/review/ba_handoff/batch_3_quick_check/`, unused.
- **2026-12-06, Manish: the combined run is the 223 examples of `reviewed_v2` only.** Irvin's 62 cases are not added.

## 0. Identity
This is an **independent reconstruction inspired by** *AuditFraudBench: Benchmarking Audit Judgment in Detecting
Fraudulent Misstatements* (Liu et al., arXiv:2606.08345v1, 6 Jun 2026). It does not contain the authors' dataset, labels,
code or evaluation scripts and does **not** reproduce their scores. Published Table 2 scores are context only. The
meaningful comparison is *baseline vs proposed method on the same frozen reconstructed examples*. A higher score on our
different dataset does not show we beat the published benchmark. "FinAudit" in meeting notes means AuditFraudBench.

## 1. The three tasks (paper §2.1, §2.3, Eq. 1-4, Appendix D)
Each instance has original filing evidence `F_orig`, restated evidence `F_rest`, a disclosure narrative `D` and an
enforcement-grounded misconduct description `M`.

| Task | Model-visible input | Required output JSON (exactly these keys) | Gold |
|---|---|---|---|
| 1 Profit Source Attribution | `reported_financials`, `restated_financials`, `management_attribution` | `{"attribution_correct": bool, "explanation": str}` | bool + true-driver explanation |
| 2 Misleading Narrative Detection | original disclosure `passage` **only** | `{"is_misleading": bool, "explanation": str}` | bool + explanation (misleading cases) |
| 3 Fraud Pattern Classification | `misconduct_description` | `{"fraud_category": <one of 5>, "explanation": str}` | category + explanation |

Task 3 categories, exactly five: `REVENUE_TIMING`, `ACCOUNTING_ESTIMATE`, `EARNINGS_SMOOTHING`, `EXPENSE_DEFERRAL`,
`NARRATIVE_DISTORTION`, with the Appendix D definitions. There is no sixth label; "missing data" and review statuses
are never prediction labels. Not replaced by any supported/contradicted/insufficient-evidence scheme. The baseline has no
retrieval, graph enrichment or debate, and Task 2 receives no hidden enforcement/restatement evidence.
Booleans: paper text names the Task 1 labels {Correct, Misleading} and Task 2 {Misleading, Not Misleading}; the
Appendix D prompts ask for booleans. We store booleans; Task 1 `attribution_correct=false` ≡ "Misleading".

## 2. Prompts (`src/finaudit/recon/models/prompts.py`)
Copied from Appendix D Templates 1-3. Fixes (only obvious interpolation placeholders), also printed by `afb prompts --show-fixes`:
1. T1 `{compact_json(reported_financials)}` / `{compact_json(restated_financials)}` are function calls inside a format string →
   `{reported_financials_json}` / `{restated_financials_json}`; `compact_json` is undefined in the paper, so we define it as
   `json.dumps(obj, separators=(",",":"), ensure_ascii=False)`, key order preserved.
2. T2 bare `passage` → `{passage}`. 3. T3 bare `input_text` → `{input_text}`.
4. PDF line-wrap hyphenation rejoined; original line breaks inside the boxes are unrecoverable from the PDF, so lines are
   rebuilt at sentence boundaries; typographic apostrophes → ASCII; surrounding `"""` delimiters dropped; `{{ }}` rendered as
   literal braces (the paper's `str.format` escapes).
5. No system message is specified; the prompt is sent as one user message. Temperature 0 (paper §3.1); other settings default.
Rendered prompts are checked for label leakage (`datasets/leakage.py`): hidden-evidence quotes or gold/proposed
explanations inside model-visible text, label identifiers in Task 3 input, output-key names in Task 1/2 input, enforcement
language in Task 1/2 text (warning).

## 3. Metrics (`src/finaudit/recon/evaluation/`)
* Accuracy; per-class precision/recall/F1 (zero denominators → 0.0 **and** flagged `*_defined=false`); confusion matrices
  with an explicit invalid column; invalid-output rate with reasons.
* **Macro-F1 is reported under all three class universes** so none is chosen silently: `declared` (the task's full label
  set; default primary), `gold_present`, `gold_or_pred_present`.
* **Binary positive-class F1 diagnostic** for Tasks 1-2 (positive: T1 `attribution_correct=false`, T2 `is_misleading=true`).
* **Invalid outputs**: default `count_as_wrong` (stay in all denominators, count as a miss for the gold class, never a false
  positive). `exclude` exists but is flagged in the output. Original invalid responses are always retained verbatim.
  Optional repair (off by default) makes extra calls whose cost/usage are reported separately; primary metrics ignore repair.
  Strict parsing: the whole response must be one JSON object with exactly the two keys and the right types (`lenient` mode strips
  a code fence / extracts one embedded object; both are recorded).
* **ROUGE-1/ROUGE-L** with the Google `rouge-score` 0.1.2 library: lowercase, non-alphanumerics → space, ASCII tokens, optional
  Porter stemming. F-measure primary, P and R also stored. The paper states none of this. Primary run: no stemming; the stemmed
  variant is always computed beside it. Averaging: mean over examples.
  *Conditional* = mean over examples with the correct, valid label; *gated* = same numerator over **all scorable examples**
  (wrong/invalid = 0). Hence `gated = conditional × n_conditional / n_scorable` (tested). Examples without a gold explanation
  (e.g. Task 2 non-misleading) are excluded from both and counted. Zero correct → conditional is `null` (undefined), gated is 0.
* **Diagnostic baselines**: constant True / constant False (Tasks 1-2); majority class (Task 3), from training gold if supplied,
  else from the evaluation gold and flagged `oracle_on_eval_set`.

## 4. Reconstruction procedure
1. Ingest a verified source packet (`afb import-packet`) or add documents with the SEC client / manual import.
   Preserve original bytes, URL, retrieval time, SHA-256, accession, document date, parser version.
2. Extract text (HTML/PDF), flag failures and scanned PDFs, verify every evidence quote against versioned extracted text.
3. Annotations (proposed label/explanation) arrive **unreviewed**; export `afb review-export`; a human fills `decision`,
   `reviewer`, `reviewed_at`; `afb review-import` records them. Formal runs accept only `accepted` examples that have a
   human review record and `research` data origin. Development runs need `--allow-unreviewed-dev` and are bannered
   **UNREVIEWED DEVELOPMENT RESULTS**; synthetic data is bannered **SYNTHETIC FIXTURE…**.
4. Group-aware splits (union-find over CIK, `event_group_id`, AAER number); validation fails if a related group crosses splits.
   A single-split run is labelled `development_pilot_not_heldout`.
5. Run the baseline prompts, evaluate, report with `afb run` / `afb evaluate`.
6. Do not assume every case supports every task; unsupported task examples are excluded with explicit reasons (readiness report).

SEC financial comparisons (`sec/xbrl.py`) check taxonomy, concept, unit, start/end dates, accession and filing order. Pairs are only
*candidates* needing review; an amendment is not assumed to be a restatement, the latest fact is not assumed to be the corrected
fact, and missing XBRL does not make a narrative case unusable.

## 5. SEC access (guidance read 2026-11-15)
data.sec.gov/EDGAR APIs need no key. SEC fair-access guidance: declare a user agent (company/project name + contact email);
stated maximum 10 requests/second (we default to 1 rps and refuse >10); "Undeclared Automated Tool" means fix the user agent;
"Access Denied" → contact webmaster@sec.gov with the IP and error text. The client stops after repeated 403s and leaves a lock
file. data.sec.gov has no CORS; bulk `submissions.zip`/`companyfacts.zip` exist and are preferable for large pulls.
Submissions `filings.files[]` lists older history files; the client merges them.

## 6. OpenRouter notes (docs read 2026-11-15)
Chat Completions `POST /api/v1/chat/completions`; response carries `model`, `usage` (tokens, `cost` in credits) and
`finish_reason`; provider routing via the `provider` object (`order`, `only`, `ignore`, `allow_fallbacks`, `require_parameters`,
`data_collection`, `zdr`, `sort`, `max_price`, `quantizations`); `models`/`route` enable fallbacks (never sent); `GET /api/v1/models`
lists models with per-token string prices; `GET /api/v1/key` shows per-key credit `limit`/`limit_remaining`; 402 = credits/key limit,
403 = budget guardrail, 429 = rate limit. The docs page I read did not list a `provider` field in the response schema, so the
adapter records it only if present. Requested vs returned model id are both stored; a mismatch aborts a strict run.
No model id is hard-coded. Choose one with `afb models-list --live` (needs a key) or from openrouter.ai/models.

## 7. Known ambiguities, inconsistencies, and our defaults
| # | Issue (evidence) | Default / handling |
|---|---|---|
| 1 | **Model naming.** §3.1 says Qwen3.5 reasoning "8B-R and 32B-R" and non-reasoning "Qwen3.5 8B and 32B"; Table 2/text use "Qwen3-8b/-32b(-R)". Also "Deepseek-v4-flash", "DeepSeek-V4-flash", "DeepSeek-V4-Pro/Deepseek-v4-pro", and "Deepseek" used for case classification in §2.2.2. No checkpoints/versions/providers are given. Qwen3 vs Qwen3.5 are different families. | We cannot map names to exact checkpoints. We pin one explicit OpenRouter id per run and record requested + returned ids. No reproduction claim. |
| 2 | **F1 convention differs across Table 2 rows (PROVISIONAL inference)** (`afb table2-check`, test `test_table2.py`). With single-class gold (Table 1: all 34 T1 and 294 T2 gold are "misleading") the printed F1 of every GPT/DeepSeek row equals macro-F1 over labels present in gold∪predictions (`a/(1+a)`), whereas every Qwen row equals the binary positive-class F1 (`2a/(1+a)`) with the same accuracy (e.g. GPT-5.5 T2 acc .041→F1 .039 vs Qwen3-8b acc .041→F1 .078). Rows with accuracy 1.000 cannot discriminate. This is *our inference from published numbers*, not an author statement; a likely cause is two scoring scripts or different invalid handling. | We report macro-F1 under three declared universes and the binary diagnostic; never one "best" number. Published F1s are not comparable across families. |
| 3 | **Single-class Tasks 1 and 2** (Table 1; "all Task 1 instances involve attribution errors, all Task 2 narratives are misleading"). Accuracy = recall of the one class; constant-True/False baselines are trivial; macro-F1 includes an unsupported class (max 0.5 under `declared`). | Constant baselines always reported; single-class gold is flagged in every report. Our pilot may contain both classes only if the packet provides them; we never invent negatives. |
| 4 | **Table 1 vs Figure 2 class counts** (PROVISIONAL analysis; figure values read from the rendered page and not re-verified at full resolution; not investigated further). Table 1 lists RT 110, AE 107, ED 37, ND 23, ES 18 (=295). One set of counts consistent with the Figure 2 row percentages at 1 dp is RT 113, AE 106, ED 31, ES 22, ND 23 (=295); it also reproduces the printed accuracies 42.0% / 52.2%, whereas Table 1's counts fail 13 cells per matrix. Uniqueness of that reconstruction was not proven. | Context only; we compute counts from our data. |
| 5 | **ROUGE unspecified**: library, tokenizer, stemming, P/R/F, per-example vs corpus averaging. Appendix C quotes per-example ROUGE-1 (0.14-0.43) without saying which measure. | Defaults in §3; both stemming settings reported. |
| 6 | **Gold explanation format.** Task 1 gold = true accounting driver (Eq. 1 `r_a`); Task 3 gold explanations in Appendix C are lists of violated legal standards ("Standards violated: GAAP …; Exchange Act §§ …"), which the paper itself says mismatch model mechanism explanations (ROUGE 0.00-0.17). Task 2 gold = AAER-grounded reason. Non-misleading Task 2 items have no stated gold explanation. | Gold explanation comes from the packet/reviewer; ROUGE on Task 3 is treated as a weak signal. Missing gold explanations are excluded and counted. |
| 7 | **Missing/placeholder evidence.** §2.2.2: when only the original filing is found, "Task 2 is populated with a structured placeholder", yet also says such records contribute to Tasks 1 and 3 although Task 1 has only 34 instances (XBRL-limited) vs 295 filings. Task 2 N=294 vs Task 3 N=295. | Placeholders/empty inputs are excluded with `placeholder_input`; missing evidence with `no_input_source_evidence`. |
| 8 | **Invalid responses** are not mentioned. | Default `count_as_wrong`, rates and reasons reported, repair optional/separate. |
| 9 | **Decoding**: "temperature 0, other settings default"; reasoning models (GPT-5.5, `-R` variants) may ignore or reject temperature; max tokens and reasoning budgets unspecified. | `temperature=0`, explicit `max_tokens`, optional `reasoning` pass-through recorded in the run manifest. |
| 10 | **Category boundary ambiguity** (Appendix C.3.3): "fictitious sales" appears in `REVENUE_TIMING`'s definition but the gold for a circulation-fraud case is `NARRATIVE_DISTORTION`. "Dominant mechanism" selection rules for multi-mechanism cases are not operationalised. | Definitions copied unchanged; reviewers record the dominant mechanism in notes. |
| 11 | Counts: 84 companies / 84 AAERs / 85 fiscal periods; 143 10-K + 136 10-Q + 16 20-F = 295 filings. | Not reproduced; for orientation only. |

## 7b. Method conditions and annotation choices (added on branch daksh/audit-and-method)
* Conditions C0 (baseline), C1 (`facts`), C3 (`procedure`, optional `votes`) and offline ensembles are implemented
  (`src/finaudit/recon/method/`, `experiments/method_runner.py`, `docs/recon/running/RUNNING.md`). They all use only the task's
  model-visible inputs. No retrieval, no extra evidence, no sixth label. The final answer uses the paper's exact JSON schema and the
  same strict parser. The method's decision prompts state the guideline's decision rules. This is a disclosed part of the method,
  and the baseline prompt stays verbatim.
* Gold-label conventions that the paper leaves open are fixed in `docs/recon/annotation/GUIDELINE.md` (proposed). Most important:
  **Task 1 reading R2** (T1-R1), right-driver-wrong-amount = `true` (T1-R3), and matched negatives for Tasks 1–2 (T1-R7, T2-R4).
* New diagnostic for every run: *unsupported-claim rate*, the share of valid explanations stating an amount or period that is
  neither in nor arithmetically derivable from the model input (`method/verify.py`).

## 7c. dev50 additions (2026-11-21)
* **Dataset `data/recon/dev50`** (`data/recon/curation/make_dev50.py`, card: `docs/recon/benchmark/datacards/dev50.md`): 51 UNREVIEWED drafts. It contains v2_draft (14),
  7 new Task 2 passages that pair each misleading passage with a same-issuer, same-form control (T2-R4), and a seeded,
  class-stratified sample of 30 batch_02 Task 3 orders (6 per category). Every quote is re-verified by the builder.
* **Condition `rules`**: the paper prompt plus the procedure's own decision-rule sentences, in one call with no analysis step
  (`method/prompts.rules_prompt`). It isolates "guideline rules" from "multi-step structure" in the ablation. The procedure's
  template hash is unchanged.
* **Threshold-honest metrics** (`evaluation/metrics.detection_metrics`, added to every classification report):
  * balanced accuracy over gold-present classes;
  * K-class MCC (Gorodkin);
  * for binary tasks, TPR, TNR and the predicted-positive rate.
  An invalid output is its own predicted column, so it is always wrong and never credited. A constant answer scores balanced
  accuracy 1/K and MCC 0 (or undefined). On AuditFraudBench's all-positive Tasks 1–2, the paper's "accuracy" equals our TPR.
* **`omit_seed`** model option for endpoints that reject `seed` (Anthropic). Votes then differ by provider-default sampling only.
* **`afb run --stop-at-usd X`** is a runtime-only lower cost stop. **`scripts/recon/experiments/run_budget.py`** applies one global budget: a run starts only if
  spent + in-flight reserves + its reserve ≤ budget.

## 8. Out of scope until approved
Paid inference, cloud resources, dashboards, graph databases, multi-agent frameworks, the hierarchical graph and the
evidence-augmented (E) conditions (design only: `docs/recon/EXTENSION_DESIGN.md`). The bounded `procedure` condition (§7b) is implemented,
but running it live is still a paid run that needs explicit approval.

## 9. Sprint 2 decisions (2026-11-15)
* **Parse modes** (`models/parse.py`): `strict` (primary, paper-style), `fence_tolerant` (separately named secondary: exactly ONE complete outer Markdown fence may be removed; JSON, required keys, types and allowed values still enforced; no embedded-object search, no repair), `lenient` (older secondary). Original strict results are never overwritten; `afb reanalyze` writes `analysis_<mode>.*` next to them from STORED text.
* **Macro-F1 conventions** stay reported together: fixed declared classes vs represented (gold-present) classes. They differ only in the denominator (an unrepresented class has F1 = 0), so fixed = represented x (represented/declared) exactly; neither is chosen silently.
* **Evidence roles are per example**: `evidence_links.jsonl` (`EvidenceLink`) names, for each (example, evidence), the role and visibility (visible / partial / hidden). Prompt rendering rebuilds the model-visible text from visible links only and refuses (`VisibilityError`) when a link is missing, a visible quote is absent from the input, hidden text appears in the input, or labels / explanations / review notes / drafting notes / case metadata / hidden evidence appear in the input.
* **Evaluation tiers** (`data/recon/review/v3/make_validity.py`, fixed rule, assistant-proposed): out_of_scope > disputed > evidence_limited (input not sufficient) > boundary > core_preliminary. Tiers are not human decisions.
* **Structured facts** (`methods/structured_facts.py`): deterministic, 0 extra inference calls, verbatim sentences with spans, numbers, generic cue matches, arithmetic deltas, `unstated` flags; no category, no verdict. Conditions `structured_facts` and `facts_format_control`; lexicon hash recorded in every manifest. Representation quality, answer quality and extra compute are reported separately.
* **Schema-constrained output** is a separately named output mode (`response_format = "json_schema"`, strict, same prompt text). Preflight requires the endpoint to advertise `structured_outputs`. No plugins / response healing. Compliance is reported apart from accuracy.
* **Cache reuse** only when the entire request payload hash matches (`reuse_cache_dirs`, read-only).

## 7d. TNS-AuditGraph additions (2026-11-21, merged to `main`)
* **Package `src/finaudit/recon/graph/`** (card: `docs/recon/method/TNS_AUDIT_GRAPH.md`): implements the hierarchical, three-tier
  provenance graph (`stated` verified verbatim quotes, `normalized` deterministic symbolic derivations, `hypothesis`
  bounded inferences `<= K`) and mechanical anti-hypothesis-laundering verifier + bounded revision (`<= R` rounds).
* **Conditions:** `graph_facts` (C1, 1 call), `graph_hierarchy` (C2, 2 calls), `audit_graph` (C3, 2–3 calls) use ONLY
  task-visible inputs. **`audit_graph_ext` (E-C3)** retrieves contemporaneous original-filing passages (same filing date
  or earlier; AAERs, 10-K/A, 10-Q/A, and `label_support` sources strictly refused), carries a mandatory
  `EVIDENCE-AUGMENTED CONDITION (E)` banner, and is NEVER pooled into primary tables.
* **Threshold-free & provenance metrics (`evaluation/metrics.py`, `experiments/evaluate_run.py`):** exact binary
  `roc_auc` and `pr_auc` from calibrated `confidence_positive`, plus `entity_grounding_rate`, `stated_grounding_rate`,
  `citation_precision`, `laundering_rate_before`/`after`, and revision trigger/accept/flip rates.
* **CLI:** `afb graph-inspect <data> <example_id> [--mermaid] [--json] [--evidence-augmented]`.

## 7e. Irvin's reviewed sets and the document-grounded track (2026-11-23)
* **Datasets:** `irvin_t1` (22, frozen; the irvin_t1 runs), `irvin_t1_v2` (32 Task 1 cases = batches 1+2) and
  `irvin_t2` (30 Task 2 passages, 15/15 with matched-peer controls). All are built through `SECClient` by
  `scripts/recon/data/make_irvin_t{1,2}_dataset.py`. Gold labels come from `review-import` of Irvin's recorded decisions (one
  reviewer, drafted reasoning visible: a blind second review is still required). Sources record the filing date and
  accession number.
* **Quote matching:** `extraction.quotes.verify_quote_tolerant` also accepts inline-markup spacing, page-break
  headers/numbers and table bullets between tokens. Every quote token must appear in order. The validator re-checks
  with it only evidence that records `match=tolerant`. Passages Irvin joined across a table without marking the gap
  are verified sentence by sentence (`:sentence_split`).
* **Document-grounded track (E-DOC):** conditions `rules_doc` and `audit_graph_doc` read the frozen, leakage-audited
  `<dataset>/doc_context.jsonl` (card: `docs/recon/method/DOC_TRACK.md`). Like `audit_graph_ext`, they are evidence-augmented,
  bannered and never pooled with the passage-only track, which is unchanged (AGENTS.md rule 3). The doc-context SHA-256
  is part of the plan ID.

## 8. Out of scope / remaining gates
Cloud infrastructure, dashboards, graph databases, and external agent frameworks remain out of scope. All paid live
inference requires `afb plan` + `--confirm-plan <id>` + explicit user approval. Formal benchmark claims remain blocked
until human reviews are imported via `afb review-import` (`mode = "formal"`).
