# Paper plan (ACL 2027 via ARR)

## Hard constraints (checked 2026-11-28; confirm on the official ACL 2027 call)
- **Length.** A long paper has **8 content pages**; camera-ready gets 9. References and appendices are unlimited. Reviewers are not required to read the appendix, and moving essential material there can be desk-rejected. So "8-15 pages of main text" is not possible: the main text is 8 pages.
- **Limitations.** A "Limitations" section is **mandatory**. It goes after the conclusion and before the references, does not count toward the 8 pages, and may not add new results. An Ethics statement is optional and recommended here, because we name real firms.
- **Format.** Use the official unmodified ACL style (`acl-org/acl-style-files`, `\usepackage[review]{acl}`). Review is anonymous: no author, BA or annotator names, repo name or GitHub URLs.
- **Deadline.** The ARR deadline for ACL 2027 is **2027-01-04** (from the LINGUIST List announcement). The internal deadline is 2026-12-15.
- **AI assistance.** AI use must be disclosed in Responsible NLP checklist item E1 and in the acknowledgements. Every citation must be verifiable: "hallucitations" are a desk-reject reason.

## Thesis
AuditFraudBench measures the positive-prediction rate, not fraud judgment. We rebuild the three tasks with matched controls and human verification. We then ask whether an LLM judges a filing better when the filing is given to it as an **account-hub evidence graph** (AuditGraph) than when the same text is given in one shot. The test separates *information* from *structure*.

## Contributions (the method claim is conditional on results; draft abstract: [ABSTRACT.md](ABSTRACT.md))
One unifying concept: **accounts**. Every task asks about accounts, and AuditGraph's account hubs are the shared
representation.
1. A measurement audit of AFB (single-class tasks, mixed F1 conventions, ROUGE mismatch, threshold-shift demonstration).
2. Four account-centred tasks (PROTOCOL task changes 5-8):
   - T1 attribution under restatement, with numbers-changed and driver-survival strata;
   - T2-X cross-section narrative detection (passage-only kept as the AFB-comparable setting);
   - T3 mechanism classification, with a multi-mechanism analysis;
   - **T4 misstatement localization** (new): restatement-table gold, human-pruned.
3. AuditGraph v2: deterministic account-hub routing and arithmetic, an ID-anchored closed-vocabulary LLM index, claim-centred
   serialization and symmetric verifier invariants. One finding index serves T3 and T4.
4. A ladder that attributes any gain separately to routing, arithmetic, index information and structure:
   - doc track: `rules_doc2` → `ag2_flat_det` → `ag2_flat` → `ag2`, with `ag2_shuf` as placebo;
   - Tasks 3-4: `ag2_t*_flat` → `ag2_t*`, with `ag2_t*_shuf` as placebo and a 0-call implied baseline.

   Primary tests are P1-P3 with Holm correction.

## 8-page outline (page budget)
| § | Content | Pages |
|---|---|---|
| 1 | Introduction: problem, AFB gap, contributions, Figure 1 (AuditGraph) | 1.0 |
| 2 | Related work: fraud/AAER NLP, SEC benchmarks, misleading disclosure, verification and graphs, construct validity | 0.7 |
| 3 | Measuring AFB: what its metrics measure; the threshold-shift demonstration | 1.0 |
| 4 | Benchmark: four account-centred tasks (dated changes), sources, controls, Task 4 restatement-grounded gold, annotation, agreement, strata | 1.6 |
| 5 | AuditGraph: spine, index, serialization, verifier (formal spec + Figure 2) | 1.2 |
| 6 | Experiments: models, conditions, statistics (example-level), one main table over T1-X/T2-X/T3/T4 | 1.6 |
| 7 | Analysis: ladder decomposition, shortcut strata, multi-mechanism errors, Task 4 per-account recall | 0.7 |
| 8 | Conclusion | 0.2 |
| — | Limitations + Ethics (outside the page count) | — |

**Appendix:**
- all prompts (paper, rules, AG2 extract, decide and repair);
- the annotation guideline and BA protocol;
- the agreement details;
- full per-model tables with cost and latency;
- the spine/routing details and leakage audit;
- case studies (Hertz, Maxwell);
- the datasheet and the Responsible NLP checklist answers.

## Schedule
| Dates | Work |
|---|---|
| Nov 28-29 | AG2 code (done offline). Smoke test, then approve and launch the AG2 matrix. Daksh does the blind second pass on batch_2's 18-item blind subset. |
| Nov 30-Dec 3 | BA batches 2A/2B are imported and the Task 3 test split is frozen and hashed. Run the Task 3 rungs on the test pool. Compute kappa. |
| Dec 4-6 | Summaries by script (`scripts/recon/analysis/`) with clustered statistics. Freeze `experimental_log.md`, generated from results.json. |
| Dec 6-12 | Draft (PaperOrchestra v0, then human rewrite), figures, appendix. |
| Dec 12-15 | Audits: numbers, citations, anonymity, page count. Internal freeze Dec 15; ARR Jan 4. |

## PaperOrchestra (google-research/paper-orchestra; arXiv 2604.05018): how to use it safely
- **What it does.** It is a multi-agent LaTeX drafter: outline, then literature, then sections, then refinement scored by simulated reviewers.
- **Requirements.** It is effectively **Gemini-only**: only the section writer accepts OpenAI. It needs a **paid** Gemini key, because search grounding has a free-tier quota of 0. It ships **no ACL template**.
- **Install outside this repo** (AGENTS.md rule 8), pinned to commit `d9bae99`. Apply three local patches first:
  1. Remove the prints of the Semantic Scholar key, which leak to logs (issue #54).
  2. Write `figures/info.json` by hand, or figures silently disappear (issue #55).
  3. Replace the refinement instruction "Never explicitly state a limitation" with "keep the Limitations and Ethics sections verbatim".
- **Inputs:**
  - `idea_dense.md`, written by a human (~1,000 words, anonymized);
  - `experimental_log.md`: use `docs/recon/reports/paper/experimental_log.md` exactly as generated by `scripts/recon/analysis/make_paper_artifacts.py` (every line has a source pointer; it includes the negative and withdrawn findings);
  - our own matplotlib PDFs (plotting off: `--use_plotting false`);
  - an ACL `template.tex` with human-written Limitations and Ethics pre-filled;
  - our curated bib, which it will overwrite. Treat its `citation_map.json` as candidates only.
- **Gates before any human polish:**
  1. Numeric audit: every number in the .tex must appear in `experimental_log.md`.
  2. Citation audit: resolve each entry by DOI, ACL Anthology or arXiv, and confirm the cited claim in the paper itself.
  3. Overclaim audit: check "significant" and "state-of-the-art" against the clustered tests.
  4. Format audit: 8 pages, Limitations placement.
  5. Anonymity grep.
- **Cost.** The paper reports about 60-70 LLM calls and about 40 minutes per draft, but no dollar figure. Do a dry run to count tokens, then get approval before spending.
