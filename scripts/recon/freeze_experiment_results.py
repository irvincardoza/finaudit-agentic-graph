"""Hash-manifest + statement for the COMPLETED dev_cmp_v3 experiment (A/B/C). Read-only: nothing in runs/ is modified.
Run: PYTHONPATH=src uv run --no-sync python scripts/recon/freeze_experiment_results.py"""
import glob, hashlib, json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from finaudit.recon.experiments.runner import code_hash  # noqa: E402

sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
git = lambda *a: subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout.strip()
runs = {"A": "runs/dev_cmp_v3_A_baseline_qwen3-30b_live_b25f2298", "B": "runs/dev_cmp_v3_B_structured_facts_qwen3-30b_live_f945c444", "C": "runs/dev_cmp_v3_C_format_control_qwen3-30b_live_fff0a977"}
out = {"status": "COMPLETED EXPERIMENT, FROZEN. Preserved as a NEGATIVE DEVELOPMENT RESULT: no predicted label changed across conditions.", "banner": "REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES",
       "statements": ["No predicted label changed between A and B, A and C, or B and C (0 of 15 each).",
                      "No accuracy improvement was demonstrated: draft-label agreement was 8 of 15 in every condition, on UNREVIEWED draft labels (agreement with a draft is not correctness).",
                      "All 15 labels remain unreviewed; no human approval exists; formal mode rejects all of them.",
                      "B (structured_facts_v2) increased input size: mean prompt tokens per call A 540, B 1,505, C 735 (all 15 calls each; A includes 4 cached originals); B/A about 2.8x, C/A about 1.4x. Compute is not matched.",
                      "Explanation quality has NOT been comprehensively adjudicated. Selected examples showed problems in several conditions; no conclusion that B's explanations are worse (or better) overall is drawn."],
       "runs": {}, "configs": {}, "dataset": {"path": "data/recon/v3_draft", "manifest_sha256": sha(ROOT / "data/recon/v3_draft/MANIFEST.sha256")},
       "freeze_record_before_run": {"file": "docs/recon/reports/FREEZE_dev_cmp_v3.json", "sha256": sha(ROOT / "docs/recon/reports/FREEZE_dev_cmp_v3.json")},
       "approval_record": {"file": "docs/recon/reports/APPROVAL_dev_cmp_v3.json", "sha256": sha(ROOT / "docs/recon/reports/APPROVAL_dev_cmp_v3.json")},
       "code": {"run_time_git_commit": json.loads((ROOT / runs["A"] / "manifest.json").read_text())["git"]["commit"], "head_now": git("rev-parse", "HEAD"),
                "code_sha256_at_run_time": json.loads((ROOT / runs["A"] / "manifest.json").read_text())["code_sha256"], "code_sha256_now": code_hash(),
                "note": "code_sha256 differs now because the provenance audit was made method-aware and claim_audit.py was added AFTER the run; neither touches prompts, payloads or the structured-facts representation (representation file hash below is unchanged)",
                "representation_file_sha256_now": sha(ROOT / "src/finaudit/recon/methods/structured_facts.py"),
                "representation_file_sha256_at_freeze": json.load(open(ROOT / "docs/recon/reports/FREEZE_dev_cmp_v3.json"))["representation"]["code_file_sha256"],
                "uncommitted_paths_now": git("status", "--porcelain").splitlines()},
       "reports": {str(p.relative_to(ROOT)): sha(p) for p in sorted((ROOT / "docs" / "recon" / "reports").glob("DEV_CMP_v3_*")) + [ROOT / "docs/recon/reports/PROVENANCE_AUDIT_dev_cmp_v3.md"]}}
for k, d in runs.items():
    files = {str(p.relative_to(ROOT / d)): sha(p) for p in sorted((ROOT / d).iterdir()) if p.is_file()}
    cache = sorted((ROOT / d / "cache").glob("*.json")) if (ROOT / d / "cache").is_dir() else []
    m = json.loads((ROOT / d / "manifest.json").read_text())
    out["runs"][k] = {"dir": d, "plan_id": m["plan_id"], "n_files": len(files), "files_sha256": files, "cache_files": len(cache), "cache_sha256_of_sorted_hashes": hashlib.sha256("".join(sha(p) for p in cache).encode()).hexdigest()}
    out["configs"][k] = {"file": f"configs/recon/experiments/dev_cmp_v3_{ {'A':'A_baseline','B':'B_structured_facts','C':'C_format_control'}[k] }_qwen.toml"}
    out["configs"][k]["sha256"] = sha(ROOT / out["configs"][k]["file"])
(ROOT / "docs/recon/reports/EXPERIMENT_dev_cmp_v3_FROZEN.json").write_text(json.dumps(out, indent=2) + "\n")
L = ["# " + out["banner"], "", "# dev_cmp_v3 (A/B/C): completed experiment, frozen as a negative development result", ""] + [f"- {s}" for s in out["statements"]] + \
    ["", "## What is preserved (hashes in `docs/recon/reports/EXPERIMENT_dev_cmp_v3_FROZEN.json`)", "- All files of the three run directories (prompts, raw responses, predictions, metrics, manifests, analyses) and the request caches; configs; dataset manifest; the pre-run freeze record and the approval record; the reports listed in the JSON.",
     f"- Code at run time: git commit `{out['code']['run_time_git_commit'][:10]}`, representation file hash unchanged since the freeze: **{out['code']['representation_file_sha256_now'] == out['code']['representation_file_sha256_at_freeze']}**.",
     "- Nothing in `runs/` was modified by this task. Subsequent work (claim audit, specification, proposals) only READS these files.", "",
     "No further paid requests and no tuning of `structured_facts_v2` follow from this result.", ""]
(ROOT / "docs/recon/reports/EXPERIMENT_dev_cmp_v3_FROZEN.md").write_text("\n".join(L))
print(out["code"]["representation_file_sha256_now"] == out["code"]["representation_file_sha256_at_freeze"], len(out["code"]["uncommitted_paths_now"]))
