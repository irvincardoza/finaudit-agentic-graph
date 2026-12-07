"""Write the four PROPOSED (not executed) controlled-comparison configs for dataset v3_draft. Same model, provider, examples, limits and metrics; only
the evidence presentation (method) or the output mode differs. Run: PYTHONPATH=src uv run --no-sync python scripts/recon/make_dev_cmp_configs.py"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from finaudit.recon.datasets.store import load_dataset  # noqa: E402

ids = sorted(load_dataset(ROOT / "data/recon/v3_draft").examples)
CONDS = {"A_baseline": ("baseline", "none", "A. Original paper-style prompt (prompt-only JSON). 4 of 15 requests are expected to be identical to the earlier Qwen run and reused from its cache."),
         "B_structured_facts": ("structured_facts", "none", "B. Same task-visible evidence as deterministic structured facts (no extra inference call; longer prompt)."),
         "C_format_control": ("facts_format_control", "none", "C (optional control). Same JSON wrapper and sentence spans as B but WITHOUT annotations: separates 'JSON formatting' from 'annotations'."),
         "D_schema_output": ("baseline", "json_schema", "D (optional, separate approval). Baseline prompt + strict JSON-Schema output mode (endpoint advertises structured_outputs). Reported as its own condition.")}
for tag, (method, rf, note) in CONDS.items():
    ids_toml = ",\n".join(f'  "{i}"' for i in ids)
    text = f'''# PROPOSED controlled-comparison run (NOT EXECUTED; needs explicit approval of the exact plan). UNREVIEWED labels => provisional development results only.
# {note}
[experiment]
name = "dev_cmp_v3_{tag}_qwen3-30b"
dataset_dir = "data/recon/v3_draft"
dataset_version = "v3_draft"
mode = "development"
method = "{method}"
tasks = ["task1", "task2", "task3"]
example_ids = [
{ids_toml}
]
selection_seed = 13
parse_mode = "strict"            # primary; fence-tolerant analysis is a separate offline step
invalid_policy = "count_as_wrong"
class_universe = "declared"
rouge_primary_stemmer = false
output_dir = "runs"
reuse_cache_dirs = ["runs/dev_real_v1_qwen3-30b-a3b_live_d78270d8/cache"]   # read-only; a hit needs a byte-identical request payload

[model]
model = "qwen/qwen3-30b-a3b-instruct-2507"
temperature = 0.0
max_tokens = 400
seed = 13
response_format = "{rf}"
strict_model_match = true
accepted_returned_models = ["qwen/qwen3-30b-a3b-instruct-2507"]
[model.provider]
only = ["nebius/fp8"]
allow_fallbacks = false
require_parameters = true
data_collection = "deny"

[pricing]                       # USD per million tokens, endpoint listing, 2026-11-15 (re-check at approval time)
prompt_per_mtok = 0.1
completion_per_mtok = 0.3
source = "openrouter /models/qwen/qwen3-30b-a3b-instruct-2507/endpoints (tag nebius/fp8)"
retrieved_at = "2026-11-15"

[limits]
max_requests = {len(ids)}
max_cost_usd = 0.25

[repair]
enabled = false
'''
    p = ROOT / "configs/experiments" / f"dev_cmp_v3_{tag}_qwen.toml"
    p.write_text(text)
    print("wrote", p.name)
