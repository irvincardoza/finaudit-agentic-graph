# Project history: what was tried, and what each pivot taught

The sources are the project's Claude Code sessions (Oct-Nov 2026) and the git history. Dates are 2026.

| When | Line of work | Outcome | Lesson |
|---|---|---|---|
| Aug-Oct | Synthetic audit benchmark (IntelliAudit / ASC citations) | A TA review found it trivial, guessable and leaky | Synthetic fraud data does not convince reviewers |
| Oct-mid Nov | **PreState** (sibling repo `prestate-bench`): account-level localization of misstatements in pre-discovery 10-Ks, using deterministic XBRL-diff labels and a PreState-Agent | No LLM beat the label prior (B0 11/22, best model 7/22). Human adjudication and Gold annotation never started | Human labelling hours, not code, are the critical path. Build only what the available labels can support |
| Nov 15 | Pivot to an **independent reconstruction of AuditFraudBench** (professor's direction) | Exact replication is impossible (no data or code released). The measurement audit showed Tasks 1-2 are single-class | Do not try to beat AFB on its own metrics. Measure discrimination (balanced accuracy, MCC, AUC) on matched controls |
| Nov 15-16 | `facts` (structured financials) | Gave answers identical to baseline | Pre-computed facts alone do not change judgments |
| Nov 16-21 | `procedure` / AuditProc (analyse, decide, verify, revise) and 5-vote voting | The Task 2 "gain" was a threshold shift (TPR +0.86, TNR -0.73). Task 3 regressed | Every binary result needs TPR and TNR shown together |
| Nov 20 | `concepts` (Irvin's Task 3 concept graph) | No gain | Keyword cues anchor models onto wrong labels |
| Nov 21-22 | **TNS-AuditGraph v1** (3-tier provenance graph + verifier + revision), 11 models | Pooled McNemar looked significant. Under example-clustered tests it ties the 1-call `rules` prompt. ~40% of extraction calls truncated | Use example-level statistics. Never report "true by design" metrics as results |
| Nov 22-23 | Irvin's human-reviewed irvin_t1 / irvin_t1_v2 / irvin_t2 | `rules` beats the paper baseline, but the "numbers unchanged" shortcut explains most of it | Always report shortcut baselines and the numbers-changed subset |
| Nov 23 | Document-grounded track (E-DOC: routed 10-K sections + deterministic checks) | Built, 0 runs. The red flags alone do not separate the classes | A graph needs something to join: the multi-section filing is the right setting |
| Nov 23-27 | BA (BA-1) handoff; dev50 returned and imported Nov 28 | 46 accepted / 3 rejected / 2 escalated; all 12 dev50 T2 passages marked not answerable from the passage alone | Passage-only Task 2 is underdetermined; stratify by input sufficiency |
| Nov 28 | **AuditGraph v2** (graph2/): account-hub routing, ID-anchored closed-vocabulary index, claim-centred serialization, information/structure ladder | Implemented and offline-tested; spines built for all 62 doc-track cases | Separate information from structure, or a reviewer cannot attribute the gain |

**What carried over from PreState:**
- the SEC client etiquette;
- the clustered statistics;
- the memorization/contamination probe design;
- the lesson to freeze before opening the test set.
