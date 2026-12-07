#!/usr/bin/env bash
# AI-built Claim-Check graph (method t1s_ccg_ai) on the 22 human-reviewed Task 1 cases (data/recon/irvin_t1 ids).
# Builder AI: deepseek-v4-flash, 4 calls per case = 88 calls. Judges: deepseek-v4-flash, llama-4-scout, qwen3-32b = 66 calls.
# Estimated total about $0.03 (each config capped at $0.03). Compare with docs/recon/reports/results/irvin_t1/RESULTS.md (same 22 cases).
#   bash configs/recon/experiments/ccg_t1/run_ccg22.sh plan   # free: estimates + plan ids
#   bash configs/recon/experiments/ccg_t1/run_ccg22.sh run    # PAID: asks you to type "yes"
set -u
export PYTHONPATH=src
PY="${PY:-uv run --no-sync python}"
MODE="${1:-plan}"
D=configs/recon/experiments/ccg_t1
# fill the git-ignored raw SEC files (SEC, cached, uses SEC_USER_AGENT from .env; every file checked against its recorded sha256)
$PY scripts/recon/data/fill_irvin_raw.py data/recon/irvin_t1_v2_refetch || { echo "raw files could not be filled"; exit 1; }
BUILD_CFG=$D/ccg22__builder__deepseek-v4-flash.toml
bout=$($PY scripts/recon/experiments/ccg_ai_build.py "$BUILD_CFG" 2>&1); bid=$(printf '%s\n' "$bout" | sed -n 's/^PLAN ID: //p')
printf '%s\n' "$bout" | grep -E "builder|estimated|PLAN"
if [ "$MODE" = "run" ]; then
  read -r -p "This makes PAID OpenRouter calls (about \$0.03 total). Type yes to continue: " OK
  [ "$OK" = "yes" ] || { echo "stopped"; exit 1; }
  $PY scripts/recon/experiments/ccg_ai_build.py "$BUILD_CFG" --live --confirm-plan "$bid" || { echo "BUILD FAILED"; exit 1; }
fi
RUNS=()
for c in $D/ccg22__*__t1s_ccg_ai.toml; do
  if [ ! -f docs/recon/reports/results/ccg_ai/graphs.jsonl ]; then echo "judge $c: plan after the graphs are built (run mode)"; continue; fi
  out=$($PY -m afbrecon plan "$c" 2>&1); id=$(printf '%s\n' "$out" | sed -n 's/^PLAN ID: //p' | tail -1)
  if [ -z "$id" ]; then echo "PLAN FAILED $c"; printf '%s\n' "$out" | tail -5; continue; fi
  echo "$c  plan $id"
  if [ "$MODE" = "run" ]; then
    $PY -m afbrecon run "$c" --live --confirm-plan "$id" | tee /tmp/ccg22_run.log || echo "RUN FAILED $c"
    rd=$(sed -n 's/^run dir: \([^ ]*\).*/\1/p' /tmp/ccg22_run.log | tail -1); [ -n "$rd" ] && RUNS+=("$rd")
  fi
done
if [ "$MODE" = "run" ] && [ ${#RUNS[@]} -gt 0 ]; then
  $PY -m afbrecon eval-report --task task1 "${RUNS[@]}" --out docs/recon/reports/results/ccg_ai/RESULTS_22.md --force
  echo "results: docs/recon/reports/results/ccg_ai/RESULTS_22.md   (push the branch, or tell Claude, to compare with the earlier 22-case results)"
fi
