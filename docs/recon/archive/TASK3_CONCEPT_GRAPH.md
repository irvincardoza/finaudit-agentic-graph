# Task 3 concept graph (condition `concepts`)

**Status (updated 2026-11-21):** Implemented, unit-tested, and **evaluated on `dev50` across 11 models** (see
`docs/recon/reports/results/dev50/RESULTS.md` — lenient mean accuracy `0.72` vs. `0.72` baseline, McNemar `p=0.435`). Its
deterministic mechanism/context/boundary rules are also reused as neutral Tier-2 symbolic cues inside
`TNS-AuditGraph` (`src/finaudit/recon/graph/builder.py`, `docs/recon/method/TNS_AUDIT_GRAPH.md`). All `dev50`/`batch_02` labels remain
UNREVIEWED LLM drafts.

## The idea in one paragraph

The paper's five Task 3 categories are defined by lists of accounting mechanisms ("bill-and-hold", "reserve releases",
"delayed impairment", ...), and several definitions overlap (reserves appear in both ACCOUNTING_ESTIMATE and
EARNINGS_SMOOTHING; "fictitious sales" can be revenue or a narrative). Before the model's single call, a small fixed
graph built from those definitions marks which mechanisms the SEC narrative mentions, quotes where, and applies the
guideline's tie-break rules. The model gets the paper's prompt unchanged, plus that short block.

## What the graph is

| Part | What | Count | Source |
|---|---|---|---|
| Mechanism nodes | e.g. `bill_and_hold`, `reserve_change`, `impairment`, `capitalized_costs`, `misleading_disclosure` | 14 | Wording of the paper's five category definitions (Appendix D, Template 3) |
| Context nodes | `earnings_target`, `postponed_loss`, `operational_metric`, `cost_reduction_early` | 4 | Annotation guideline T3-R1, R2, R3, R6 |
| `supports` edges | mechanism → category | 14 | Paper definitions |
| `override` edges | (mechanism + context) → category, e.g. reserve + earnings target → EARNINGS_SMOOTHING | 6 | Guideline T3-R1, R2, R3, R6 |

Matching is plain regular expressions over the narrative the model already sees. Each match keeps a short verbatim
quote. Nothing else is added: no labels, no evidence records, no other documents, so the input is still the paper's input.

## Example (Rollins, AAER-4294): what is added to the prompt

```
Automatically detected accounting concepts (deterministic phrase matching on the narrative above; may be
incomplete or wrong, so verify against the narrative):
- reserve_change -> supports ACCOUNTING_ESTIMATE: "…directed reductions to certain corporate-level accounting reserves…"
- context earnings_target (T3-R2: tied to consensus EPS / targets): "…in line with research analysts’ consensus estimates."
- rule T3-R2: reserve_change together with earnings_target -> EARNINGS_SMOOTHING
```

## Conditions to compare (same examples, same models, 1 call each)

| Condition | Config | What the model sees |
|---|---|---|
| Baseline | `batch02_t3_baseline.toml` | Paper Template 3 |
| Concepts | `batch02_t3_concepts.toml` | + detected concepts, quotes and rule edges |
| Concepts + suggestion | `batch02_t3_concepts_suggest.toml` | + the graph's own category suggestion (ablation: does a pointer help or anchor?) |
| Graph alone (no model) | offline | The suggestion used directly as the answer |

Daksh's `procedure` (LLM analysis + rules, 3+ calls) is the stronger existing comparison; `concepts` is 1 call.

## Offline check so far (no model calls; draft labels, NOT reviewed)

| Set | Graph-alone agrees with draft label | No suggestion | Caveat |
|---|---|---|---|
| v2_draft Task 3 | 5 / 5 | 0 | Two generic false triggers were fixed after reading the Kraft Heinz case, so these 5 are no longer a clean test |
| batch_02 Task 3 | 59 / 98 | 15 | Draft labels were written by the same model family that designed the graph (Claude), so agreement is partly circular |

Read: the graph alone is a weak classifier (about 60% on batch_02); it is meant as evidence for the model, not a replacement.
The usual miss is over-calling ACCOUNTING_ESTIMATE, because SEC orders use estimate/reserve words generically.

## Questions we expect, and our answers

**Why a "graph" and not a keyword list?** Because the paper's errors are about combinations: a reserve change is
ACCOUNTING_ESTIMATE alone but EARNINGS_SMOOTHING when tied to consensus EPS. The override edges encode exactly those
combinations, each traceable to a written rule. A flat keyword list cannot express "A, unless together with B".

**Isn't this just a rule classifier?** We report the rule-only result as its own row. The claim is only that the model
does better *with* the annotated concepts than without, and that it beats the rules alone.

**Did you tune the graph on the test labels?** Triggers come from the paper's definition text and the guideline, not
from examples. Version 1.1 removed two generic false triggers seen on the Kraft Heinz case, so v2_draft is now dev data.
The graph is frozen by `GRAPH_VERSION` and `graph_hash()` (logged in every run). Any further change needs a held-out set.

**Does it leak the answer?** No. It only re-reads the narrative the model is already given, and every quote is copied
from it. No label, evidence record or other document is read.

**Why not just let the model analyse it (Daksh's procedure)?** That takes 3+ calls and its analysis is itself a model
output. This is 1 call, deterministic and inspectable. They can also be combined later.

**Could a wrong hint mislead the model?** Yes. That is why the suggestion is off by default, why the block says "may be
wrong", and why `concepts_suggest` is a separate ablation. We will count flips in both directions (hint fixed a wrong
answer vs hint broke a right one).

**Do the labels support any claim yet?** No. The batch_02 labels are unreviewed drafts. Every number is development-only
until the reviewer's decisions are imported.

## How to run (on the Mac, OpenRouter)

```bash
git fetch && git checkout irvin/task3-concept-graph
uv run afb collect build data/recon/curation/batch_02/spec_task3.json --out data/recon/batch_02 --report-dir docs/recon/reports/collection/batch_02
for c in baseline concepts concepts_suggest; do
  uv run afb plan configs/recon/experiments/archive/batch02_t3_$c.toml --allow-unreviewed-dev --model <id> --live-pricing
  # then afb run ... --live --confirm-plan <PLAN ID> --model <id> --live-pricing
done
```
98 examples × 3 conditions × 1 call per model: a few cents to a few dollars per model.
