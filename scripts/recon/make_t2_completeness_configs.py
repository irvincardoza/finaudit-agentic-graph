"""Write the three PROPOSED (not executed) Task 2 configs on dev50: A baseline, B' completeness, C' length-matched control.
Same model, provider, decoding, examples and limits; only the instruction differs. Run:
PYTHONPATH=src uv run --no-sync python scripts/recon/make_t2_completeness_configs.py"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from finaudit.recon.datasets.store import load_dataset  # noqa: E402

ds = load_dataset(ROOT / "data/recon/dev50")
ids = sorted(i for i, e in ds.examples.items() if e.task == "task2")
CONDS = {"A_baseline": ("baseline", "A. Original paper prompt (Template 2)."),
         "B_completeness": ("completeness_t2", "B'. Template 2 with the completeness question (instruction only, passage only, 1 call)."),
         "C_control": ("completeness_control_t2", "C'. Length-matched neutral instruction (no completeness question)."),
         "D_probability": ("probability_t2", "D. Template 2 plus one extra output key probability_misleading in [0,1] (for AUC and a dev-fitted threshold).")}
out = ROOT / "configs/recon/experiments/t2_completeness"
out.mkdir(parents=True, exist_ok=True)
for tag, (method, note) in CONDS.items():
    ids_toml = ",\n".join(f'  "{i}"' for i in ids)
    (out / f"{tag}_qwen.toml").write_text(f'''# PROPOSED (NOT EXECUTED; needs explicit approval of the exact plan ID). UNREVIEWED labels => provisional development result only.
# {note}
[experiment]
name = "t2_completeness_{tag}_qwen3-30b"
dataset_dir = "data/recon/dev50"
dataset_version = "dev50"
mode = "development"
method = "{method}"
tasks = ["task2"]
example_ids = [
{ids_toml}
]
selection_seed = 13
parse_mode = "strict"
invalid_policy = "count_as_wrong"
class_universe = "declared"
rouge_primary_stemmer = false
output_dir = "runs"

[model]
model = "qwen/qwen3-30b-a3b-instruct-2507"
temperature = 0.0
max_tokens = 400
seed = 13
response_format = "none"
strict_model_match = true
accepted_returned_models = ["qwen/qwen3-30b-a3b-instruct-2507"]
[model.provider]
only = ["nebius/fp8"]
allow_fallbacks = false
require_parameters = true
data_collection = "deny"

[pricing]
prompt_per_mtok = 0.1
completion_per_mtok = 0.3
source = "openrouter /models/qwen/qwen3-30b-a3b-instruct-2507/endpoints (tag nebius/fp8); re-check at approval time"
retrieved_at = "2026-11-15"

[limits]
max_requests = {len(ids)}
max_cost_usd = 0.25

[repair]
enabled = false
''')
print(len(ids), "task2 examples ->", out)
