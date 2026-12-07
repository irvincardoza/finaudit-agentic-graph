"""Write docs/recon/reports/FREEZE_dev_cmp_v3.json: hashes that pin the experiment BEFORE any comparison result exists.
Run after the checkpoint commit: PYTHONPATH=src uv run --no-sync python scripts/recon/freeze_dev_cmp.py"""
import hashlib, json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from finaudit.recon.datasets.store import load_dataset  # noqa: E402
from finaudit.recon.experiments.config import load_config  # noqa: E402
from finaudit.recon.experiments.runner import build_plan, code_hash  # noqa: E402
from finaudit.recon.methods import structured_facts as sf  # noqa: E402
from finaudit.recon.models.parse import PARSE_MODES  # noqa: E402
from finaudit.recon.models.prompts import prompt_template_hash  # noqa: E402

sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
git = lambda *a: subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout.strip()
conds = {}
for tag in ("A_baseline", "B_structured_facts", "C_format_control", "D_schema_output"):
    path = ROOT / f"configs/recon/experiments/dev_cmp_v3_{tag}_qwen.toml"
    cfg = load_config(path)
    plan = build_plan(cfg, load_dataset(cfg.dataset_dir), True, False)
    conds[tag] = {"config": str(path.relative_to(ROOT)), "config_file_sha256": sha(path), "config_hash": cfg.config_hash(), "plan_id": plan.plan_id, "method": cfg.evidence_method, "response_format": cfg.model.response_format,
                  "approved_for_this_run": tag != "D_schema_output", "n_examples": len(plan.examples), "prompt_set_sha256": hashlib.sha256("".join(sorted(plan.prompts.values())).encode()).hexdigest()}
out = {"status": "FROZEN before any comparison result exists. Any change to the representation, lexicon, templates, configs or parser policy is a new version and a new plan ID.",
       "dataset": {"path": "data/recon/v3_draft", "manifest_sha256": sha(ROOT / "data/recon/v3_draft/MANIFEST.sha256"), "n_examples": 15, "all_unreviewed": True},
       "representation": {"version": sf.METHOD_VERSION, "control_version": sf.CONTROL_VERSION, "lexicon_sha256": sf.LEXICON_SHA256, "method_template_hash": sf.method_template_hash(),
                          "code_file_sha256": sha(ROOT / "src/finaudit/recon/methods/structured_facts.py"), "extra_inference_calls": sf.EXTRA_INFERENCE_CALLS},
       "baseline_prompt_template_hash": prompt_template_hash(),
       "parser_policy": {"primary": "strict", "secondary_offline": "fence_tolerant (one outer fence only)", "available_modes": list(PARSE_MODES), "invalid_policy": "count_as_wrong", "repair": "off"},
       "model": {"id": "qwen/qwen3-30b-a3b-instruct-2507", "provider_only": "nebius/fp8", "decoding": "temperature 0, max_tokens 400, seed 13, no reasoning setting, no tools/plugins/web"},
       "code": {"code_sha256": code_hash(), "git_commit_at_freeze": git("rev-parse", "HEAD"), "git_tracked_code_dirty": bool(git("status", "--porcelain", "--", "src", "configs", "uv.lock", "data/recon/v3_draft"))},
       "conditions": conds}
(ROOT / "docs/recon/reports/FREEZE_dev_cmp_v3.json").write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps({k: v for k, v in out.items() if k in ("code", "representation")}, indent=1)[:900])
print({k: v["plan_id"] for k, v in conds.items()})
