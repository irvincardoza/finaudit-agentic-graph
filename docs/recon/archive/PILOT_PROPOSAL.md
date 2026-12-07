# Proposed bounded pilot (status: PROPOSED. Nothing here has been run; no paid call has been made)

## Why it is not runnable yet
1. Real data now exists (`data/research`, 3 cases, 7 drafts) but **nothing is human-reviewed**, so a `formal` pilot has no eligible examples yet.
2. **No credentials** are set in this environment (`OPENROUTER_API_KEY`, `OPENROUTER_MODEL`, `SEC_USER_AGENT` all unset), so I could not query the
   OpenRouter catalog; therefore **no model id is proposed** (I will not hard-code an unverified id) and **no prices** are known.
Per the task rules, the deliverable is the review packet path + scaffold; the review packet for real data does not exist yet.
(`data/recon/review/synthetic/` is a packet over SYNTHETIC fixtures, for format demonstration only.)

## Preconditions (in order)
```bash
uv run afb import-packet <path-to-Computer-packet> --out data/research     # validates schemas, files, SHA-256, quotes, task coverage
uv run afb readiness data/research --out docs/recon/reports/archive/v0_reports                      # what is usable, what is excluded and why
uv run afb review-export data/research --out data/recon/review/archive/v0_original_packet                   # humans review review_packet.csv
uv run afb review-import data/research data/recon/review/archive/v0_original_packet/review_packet.csv
uv run afb models-list --live --filter <family>                           # needs OPENROUTER_API_KEY; pick ONE exact inexpensive model id
```
Model choice criteria: fixed (non-router) id; non-reasoning or low-reasoning (so `max_tokens` is not eaten by hidden reasoning); catalog price known;
context ≥ longest prompt; supports plain-text JSON instructions. Put current prices in `[pricing]` (USD per **million** tokens) with date/source.
Set an **account-side credit limit** on a dedicated OpenRouter key before the run.

## Pilot design (`configs/recon/experiments/archive/pilot_proposed.toml`)
* ≤ **10** reviewed examples: up to 3 per task (task availability decides; tasks with no reviewed example are skipped, not invented). Selection is deterministic (hash order, seed 13), not hand-picked.
* One model, `temperature=0`, `max_tokens=400` (hard cap per response), strict JSON parsing, `count_as_wrong` invalid policy, repair off, provider fallback off, strict returned-model match.
* `mode = "formal"`: rejects unreviewed and synthetic examples. Single development split ⇒ **not** a validated held-out study; with ≤ 10 examples no significance claim.
* Metrics: accuracy, macro-F1 (3 universes), binary diagnostics, confusion, invalid rate, ROUGE-1/L conditional+gated (stemmed and unstemmed), constant/majority baselines.

## Usage and cost bounds (to be filled by `afb plan`; formulas here)
* Requests: ≤ 10 planned; ≤ 4 HTTP attempts each (3 retries) ⇒ ≤ 40 attempts worst case; `max_requests = 10` refuses more.
* Completion tokens: hard cap 10 × 400 = **4,000**.
* Prompt tokens: unknown until real passages exist (Task 2 passages can be long); `afb plan` prints expected (chars/4) and conservative (chars/3) counts, not tokenizer counts.
* Cost = (prompt_tokens × prompt_price + completion_tokens × completion_price) / 10⁶. **Currently UNKNOWN (not zero)**; `afb plan` refuses to approve a live run while pricing is unknown (unless `--allow-unknown-cost`, which I do not recommend) or while worst-case cost > `max_cost_usd` (0.25 in the config).
* Estimates are not spending controls; see README "Spending controls".

## Exact commands (after the preconditions; `<…>` filled by you)
```bash
uv run afb plan configs/recon/experiments/archive/pilot_proposed.toml --model <vendor/exact-model-id>
# read the printed limits, estimate, and PLAN ID; approve explicitly, then:
uv run afb run  configs/recon/experiments/archive/pilot_proposed.toml --model <vendor/exact-model-id> --live --confirm-plan <PLAN ID>
uv run afb evaluate runs/<run dir>
```
A live run will not start unless `--confirm-plan` equals the current plan id, limits are set, pricing is known and the worst-case estimate is within `max_cost_usd`.
