#!/usr/bin/env bash
# Claim-Check graph test: 10 Task 1 examples x 3 models x {baseline, t1s_graph (old graph), t1s_ccg (new graph)} = 90 calls,
# plus the AI-built graph (t1s_ccg_ai): builder makes 40 calls, 3 judges make 30 more. Total estimate about $0.06.
#   bash configs/recon/experiments/ccg_t1/run_ccg10.sh plan   # free: rebuilds raw files if missing, prints estimates + plan ids
#   bash configs/recon/experiments/ccg_t1/run_ccg10.sh run    # PAID: asks you to type "yes", then runs each config with its plan id
set -u
export PYTHONPATH=src
PY="${PY:-uv run --no-sync python}"
MODE="${1:-plan}"
# fill the git-ignored raw SEC files (SEC, cached, uses SEC_USER_AGENT from .env; every file checked against its recorded sha256)
$PY scripts/recon/data/fill_irvin_raw.py data/recon/irvin_t1_v2_refetch || { echo "raw files could not be filled"; exit 1; }
# Agent 1 (builder): AI builds the graphs once (deepseek-v4-flash, 40 small calls, about $0.007), saved for the judges.
BUILD_CFG=configs/recon/experiments/ccg_t1/ccg10__deepseek-v4-flash__baseline.toml
bout=$($PY scripts/recon/experiments/ccg_ai_build.py "$BUILD_CFG" 2>&1); bid=$(printf '%s\n' "$bout" | sed -n 's/^PLAN ID: //p')
printf '%s\n' "$bout" | grep -E "builder|estimated|PLAN"
CFGS=(configs/recon/experiments/ccg_t1/ccg10__*.toml)
if [ "$MODE" = "run" ]; then
  read -r -p "This makes PAID OpenRouter calls (about \$0.06 total). Type yes to continue: " OK
  [ "$OK" = "yes" ] || { echo "stopped"; exit 1; }
fi
[ "$MODE" = "run" ] && { $PY scripts/recon/experiments/ccg_ai_build.py "$BUILD_CFG" --live --confirm-plan "$bid" || { echo "BUILD FAILED"; exit 1; }; }
for c in "${CFGS[@]}"; do
  case "$c" in *t1s_ccg_ai*) [ -f docs/recon/reports/results/ccg_ai/graphs.jsonl ] || { echo "skip $c (graphs not built yet; run with 'run')"; continue; };; esac
  out=$($PY -m afbrecon plan "$c" 2>&1); id=$(printf '%s\n' "$out" | sed -n 's/^PLAN ID: //p' | tail -1)
  if [ -z "$id" ]; then echo "PLAN FAILED $c"; printf '%s\n' "$out" | tail -5; continue; fi
  echo "$c  plan $id  $(printf '%s\n' "$out" | grep -m1 -i 'expected_cost\|est.*usd' | tr -s ' ')"
  [ "$MODE" = "run" ] && { $PY -m afbrecon run "$c" --live --confirm-plan "$id" || echo "RUN FAILED $c"; }
done
[ "$MODE" = "run" ] && echo "done. Send Claude the runs/ccg10_* folders (or push them) to score."
