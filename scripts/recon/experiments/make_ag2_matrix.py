"""Generate configs/recon/experiments/ag2/*.toml: the AuditGraph v2 ablation ladder on human-reviewed data.

Doc track (bannered, evidence-augmented; irvin_t1_v2 Task 1 n=32 + irvin_t2 Task 2 n=30):
  baseline, rules                   passage-only anchors (paper prompt / + guideline rules)
  rules_doc                         v1 routed context (legacy anchor)
  rules_doc2                        AG2 graph-guided routed units, document order        (information: routing)
  ag2_flat_det                      + code-computed facts, flat                          (information: arithmetic)
  ag2                               + LLM index (1 call), claim-centred, verifier+repair  (STRUCTURE; extractor run)
  ag2_flat                          same strings as ag2 (frozen index), flat             (structure control)
  ag2_shuf                          ag2 with index edges permuted within relation        (placebo)
Task 3 (input only; dev50 BA-reviewed Task 3 as DEV until the issuer-disjoint test pool is imported):
  baseline, rules, ag2_t3 (extractor run), ag2_t3_flat, ag2_t3_shuf
Every config copies the pinned dev50 / tns_dev50 config of its model (same id, endpoint, pricing, decoding) and changes
only dataset, task, method, limits and a max_tokens floor applied to ALL conditions of that model. ZERO network calls.
Run:  PYTHONPATH=src python scripts/recon/experiments/make_ag2_matrix.py  ->  PLAN.json + run_all.sh (PAID; needs approval)
"""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))
from finaudit.recon.datasets.store import load_dataset  # noqa: E402
from finaudit.recon.experiments.config import load_config  # noqa: E402
from finaudit.recon.experiments import runner as _runner  # noqa: E402
from finaudit.recon.experiments.method_runner import build_method_plan  # noqa: E402

# build_plan re-validates the whole dataset for every config (slow on dev50). Within one generator run the dataset objects
# are not modified, so the validation result is memoized per dataset object (identical result, ~150x fewer passes).
_VALID: dict[str, object] = {}
_orig_validate = _runner.validate_dataset


def _memo_validate(ds):  # type: ignore[no-untyped-def]
    if str(ds.root) not in _VALID:
        _VALID[str(ds.root)] = _orig_validate(ds)
    return _VALID[str(ds.root)]


_runner.validate_dataset = _memo_validate

# the cheap/fast panel chosen 2026-11-28 (docs/recon/paper/MODEL_PANEL.md)
# 2026-11-29: nemotron-3-super-120b replaced by llama-4-scout at the user's request (Nemotron: 25-95 s per extraction call)
MODELS = ["gpt-6.2-sol", "claude-haiku-5.5", "deepseek-v4-flash", "gpt-oss-120b", "llama-4-scout", "qwen3-32b"]
MAX_TOKENS_FLOOR = 3000
MODE: dict[str, str] = {}
# per-profile floor: nemotron (reasoning on) truncated Task 3 extraction at 4500 tokens in the 2026-11-28 smoke test
MAX_TOKENS_PROFILE = {"nemotron-3-super-120b": 8000}
CAP_X_EXPECTED = 3.0
# condition -> (template condition, calls per example, reuses-index-of)
DOC = {"baseline": ("baseline", 1, None), "rules": ("rules", 1, None), "rules_doc": ("rules", 1, None),
       "rules_doc2": ("rules", 1, None), "ag2_flat_det": ("rules", 1, None), "ag2": ("rules", 3, None),
       "ag2_flat": ("rules", 1, "ag2"), "ag2_shuf": ("rules", 1, "ag2")}
T3 = {"baseline": ("baseline", 1, None), "rules": ("rules", 1, None), "ag2_t3": ("rules", 3, None),
      "ag2_t3_flat": ("rules", 1, "ag2_t3"), "ag2_t3_shuf": ("rules", 1, "ag2_t3")}
T4 = {"baseline": ("baseline", 1, None), "rules": ("rules", 1, None), "ag2_t4": ("rules", 3, None),
      "ag2_t4_flat": ("rules", 1, "ag2_t4"), "ag2_t4_shuf": ("rules", 1, "ag2_t4")}
TRACKS = {"t1": ("irvin_t1_v2", "task1", DOC), "t2": ("irvin_t2", "task2", DOC), "t3": ("dev50", "task3", T3),
          "t4": ("task4_v1", "task4", T4), "t3t": ("batch_02", "task3", T3)}
# t3t = the frozen issuer-disjoint Task 3 TEST split (T3_TEST_SPLIT.json); emitted only once every test item is
# human-reviewed (BA batches 2A/2B imported). Until then P2 runs on dev50 and is reported as DEV.
REQUIRE_REVIEWED = {"t3t"}
PROBE = {"probe_identity": ("rules", 1, None)}  # contamination probe, one call per example and model (all tracks)
# run-to-run variance: 2 extra samples at temperature 0.7 for the primary rungs on two cheap models
VARIANCE_MODELS = ["deepseek-v4-flash", "gpt-oss-120b"]
VARIANCE_CONDS = {"t1": ("rules_doc2", "ag2"), "t2": ("rules_doc2", "ag2"), "t3": ("rules", "ag2_t3"),
                  "t4": ("rules", "ag2_t4"), "t3t": ("rules", "ag2_t3")}
VARIANCE_SEEDS = (1, 2)
VARIANCE_TEMPERATURE = 0.7
SPLIT_FILE = "T3_TEST_SPLIT.json"
SPLIT_SHEETS = ["data/recon/review/ba_handoff/batch_2a_test_t3_part1/review_sheet_adjudication.csv",
                "data/recon/review/ba_handoff/batch_2b_test_t3_part2/review_sheet_adjudication.csv"]


def frozen_t3_test_ids() -> list[str]:
    """The 68 issuer-disjoint test ids from the BA handoff sheets, frozen with a sha256 on first use; any later
    change of the id set aborts the generator (the split is never silently redefined)."""
    import csv
    import hashlib
    ids = sorted({r["example_id"] for f in SPLIT_SHEETS for r in csv.DictReader(open(ROOT / f, encoding="utf-8-sig"))})
    sha = hashlib.sha256(json.dumps(ids).encode()).hexdigest()
    p = ROOT / "configs" / "recon" / "experiments" / SPLIT_FILE
    if p.exists():
        frozen = json.loads(p.read_text(encoding="utf-8"))
        if frozen["sha256"] != sha:
            raise SystemExit(f"{p}: the test id set changed since it was frozen ({frozen['frozen_at']}); refusing to continue")
        return frozen["example_ids"]
    p.write_text(json.dumps({"split": "t3_test_issuer_disjoint", "frozen_at": "2026-11-29", "source_sheets": SPLIT_SHEETS,
                             "n": len(ids), "sha256": sha, "issuer_disjoint_from": "data/recon/dev50", "example_ids": ids},
                            indent=2), encoding="utf-8")
    return ids
# Task 4 gold candidates are deterministic and need a human review before formal use: until `afb review-import` of
# that review, the t4 configs are development-mode (bannered UNREVIEWED); regenerate this matrix afterwards.
def _mode(ds) -> str:
    t4 = [e for e in ds.examples.values() if e.task == "task4"]
    return "formal" if (not t4 or all(e.review_status.value == "accepted" for e in t4)) else "development"
OUT = ROOT / "configs" / "recon" / "experiments" / "ag2"


def source_cfg(slug: str, cond: str) -> Path:
    for d in ("tns_dev50", "dev50"):
        p = ROOT / "configs" / "recon" / "experiments" / d / f"{slug}__{cond}.toml"
        if p.is_file():
            return p
    raise FileNotFoundError(f"{slug}__{cond}")


def run_dir_of(cfg_path: Path, plan_id: str) -> str:
    cfg = load_config(cfg_path)
    slug = "" if cfg.model is None else "_" + cfg.model.model.replace("/", "-").replace(":", "-")
    return f"{cfg.output_dir}/{cfg.name}{slug}_live_{plan_id[:8]}"


def rewrite(text: str, key: str, slug: str, cond: str, tmpl: str, ds_name: str, task: str, max_req: int, max_cost: float,
            reuse: str | None, example_ids: list[str] | None = None, seed: int | None = None) -> str:
    sfx = f"__s{seed}" if seed else ""
    text = re.sub(r"^# GENERATED.*$", f"# GENERATED by scripts/recon/experiments/make_ag2_matrix.py: {slug} x {cond}{sfx} on {ds_name} ({task}).", text, count=1, flags=re.M)
    text = re.sub(r'^name = ".*"$', f'name = "ag2_{key}_{slug}__{cond}{sfx}"', text, count=1, flags=re.M)
    if example_ids:
        line = "example_ids = " + json.dumps(example_ids)
        text = re.sub(r"^(tasks = \[.*\])$", lambda m: m.group(1) + "\n" + line, text, count=1, flags=re.M)
    if seed:
        text = re.sub(r"^seed = \d+$", f"seed = {13 + seed}", text, count=1, flags=re.M)
        text = re.sub(r"^temperature = .*$", f"temperature = {VARIANCE_TEMPERATURE}", text, count=1, flags=re.M)
    text = re.sub(r'^dataset_dir = ".*"$', f'dataset_dir = "data/recon/{ds_name}"', text, count=1, flags=re.M)
    text = re.sub(r'^dataset_version = ".*"$', f'dataset_version = "{ds_name}"', text, count=1, flags=re.M)
    text = re.sub(r"^tasks = \[.*\]$", f'tasks = ["{task}"]', text, count=1, flags=re.M)
    text = re.sub(r'^mode = ".*"$', f'mode = "{MODE.get(ds_name, "formal")}"', text, count=1, flags=re.M)  # formal = human-reviewed gold only
    text = re.sub(r'^parse_mode = ".*"$', 'parse_mode = "lenient"', text, count=1, flags=re.M)  # pre-registered primary
    text = re.sub(r"^max_requests = .*$", f"max_requests = {max_req}", text, count=1, flags=re.M)
    text = re.sub(r"^max_cost_usd = .*$", f"max_cost_usd = {max_cost}", text, count=1, flags=re.M)
    floor = MAX_TOKENS_PROFILE.get(slug, MAX_TOKENS_FLOOR)
    text = re.sub(r"^max_tokens = (\d+)$", lambda m: f"max_tokens = {max(int(m.group(1)), floor)}", text, count=1, flags=re.M)
    if cond != tmpl:
        text, n = re.subn(r'(^\[method\]\nname = )"[a-z_0-9]+"', rf'\1"{cond}"', text, count=1, flags=re.M)
        assert n == 1, (slug, cond)
        if reuse:
            text = re.sub(r'(^\[method\]\nname = "[a-z_0-9]+")', rf'\1\nreuse_extraction_run = "{reuse}"', text, count=1, flags=re.M)
    return text


def main() -> None:
    import argparse
    ap = argparse.ArgumentParser(description="AG2 matrix generator")
    ap.add_argument("--only-models", nargs="+", help="generate ONLY these profiles: no config is deleted, PLAN.json is merged "
                    "(rows of these and of profiles no longer in MODELS are replaced), and run_<profile>.sh is written instead of "
                    "run_all.sh (safe while other profiles are running)")
    a = ap.parse_args()
    only = a.only_models
    models = only or MODELS
    OUT.mkdir(parents=True, exist_ok=True)
    if not only:
        for old in OUT.glob("*.toml"):
            old.unlink()
    rows = []
    test_ids = frozen_t3_test_ids()

    def emit(key: str, ds, ds_name: str, task: str, slug: str, cond: str, tmpl: str, calls: int, reuse: str | None,
             ids: list[str] | None, seed: int | None, kind: str) -> dict:
        src = source_cfg(slug, tmpl).read_text(encoding="utf-8")
        out = OUT / f"{key}__{slug}__{cond}{f'__s{seed}' if seed else ''}.toml"
        n = len(ids) if ids else sum(1 for e in ds.examples.values() if e.task == task)
        dev = MODE[ds_name] == "development"
        out.write_text(rewrite(src, key, slug, cond, tmpl, ds_name, task, n * calls, 1000.0, reuse, ids, seed), encoding="utf-8", newline="\n")
        est0 = build_method_plan(load_config(out), ds, dev, dry_run=False).estimate
        worst = float(est0.get("cost_usd_worst_case_no_retries") or 0)
        expected = float(est0.get("cost_usd_expected") or 0)
        # config cap = worst case (so `afb run`'s start gate holds); the runtime --stop-at-usd in run_all.sh is
        # min(cap, CAP_X_EXPECTED x expected): a run that reaches it stops and is reported incomplete
        cap = max(0.03, math.ceil(worst * 1.05 * 100) / 100)
        stop = max(0.03, math.ceil(min(worst * 1.05, CAP_X_EXPECTED * expected) * 100) / 100)
        out.write_text(rewrite(src, key, slug, cond, tmpl, ds_name, task, n * calls, cap, reuse, ids, seed), encoding="utf-8", newline="\n")
        cfg = load_config(out)
        plan = build_method_plan(cfg, ds, dev, dry_run=False)
        e = plan.estimate
        row = {"track": key, "dataset": ds_name, "task": task, "profile": slug, "condition": cond, "seed": seed, "kind": kind,
               "config": out.relative_to(ROOT).as_posix(), "model": cfg.model.model, "n_examples": len(plan.examples),
               "max_requests": cfg.max_requests, "cost_expected": e.get("cost_usd_expected"),
               "cost_worst": e.get("cost_usd_worst_case_no_retries"), "max_cost_usd": cfg.max_cost_usd, "stop_at_usd": stop,
               "plan_id": plan.plan_id, "mode": cfg.mode, "reuse_extraction_run": reuse, "ag2_spine_sha256": e.get("ag2_spine_sha256"),
               "run_dir": run_dir_of(out, plan.plan_id)}
        rows.append(row)
        return row

    for key, (ds_name, task, conds) in TRACKS.items():
        ds = load_dataset(ROOT / "data" / "recon" / ds_name)
        if not ds.examples:
            print(f"  track {key}: dataset {ds_name} has no examples yet; skipped")
            continue
        ids = test_ids if key == "t3t" else None
        if key in REQUIRE_REVIEWED:
            pending = [i for i in ids if ds.examples[i].review_status.value != "accepted"]
            if pending:
                print(f"  track {key}: {len(pending)}/{len(ids)} test items not yet human-reviewed (BA batches 2A/2B); skipped, P2 stays DEV")
                continue
        MODE[ds_name] = _mode(ds)
        for slug in models:
            extractor_dirs: dict[str, str] = {}
            for cond, (tmpl, calls, reuse_of) in conds.items():
                r = emit(key, ds, ds_name, task, slug, cond, tmpl, calls, extractor_dirs.get(reuse_of) if reuse_of else None, ids, None, "ladder")
                if cond in ("ag2", "ag2_t3", "ag2_t4"):
                    extractor_dirs[cond] = r["run_dir"]
            for cond, (tmpl, calls, _r) in PROBE.items():
                emit(key, ds, ds_name, task, slug, cond, tmpl, calls, None, ids, None, "probe")
            if slug in VARIANCE_MODELS:
                for cond in VARIANCE_CONDS.get(key, ()):
                    tmpl, calls, _r = conds[cond]
                    for sd in VARIANCE_SEEDS:
                        emit(key, ds, ds_name, task, slug, cond, tmpl, calls, None, ids, sd, "variance")
    if only:
        old = json.loads((OUT / "PLAN.json").read_text(encoding="utf-8")) if (OUT / "PLAN.json").exists() else []
        dropped = sorted({r["profile"] for r in old if r["profile"] not in MODELS})
        for r in old:
            if r["profile"] not in MODELS:
                p_cfg = ROOT / r["config"]
                if p_cfg.exists():
                    p_cfg.unlink()  # configs of a profile removed from the panel (its run dirs stay, unused)
        rows = [r for r in old if r["profile"] in MODELS and r["profile"] not in only] + rows
        print(f"  merged: {len(rows)} rows; dropped profiles {dropped}")
    (OUT / "PLAN.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
    lines = ["#!/usr/bin/env bash", "# PAID: runs every AG2 config live with its approved plan id. Needs OPENROUTER_API_KEY in .env.",
             "# Order matters: the ag2 / ag2_t3 / ag2_t4 extractor run of a model must finish before its *_flat / *_shuf runs.",
             "# Pass a profile name to run one model only (models can run in parallel shells).",
             "set -u", "export PYTHONPATH=src", 'PY="${PY:-$([ -x .venv/Scripts/python.exe ] && echo .venv/Scripts/python.exe || echo .venv/bin/python)}"',
             'ONLY="${1:-}"']
    for r in (rows if not only else [r for r in rows if r["profile"] in only]):
        lines.append(f'[ -z "$ONLY" ] || [ "$ONLY" = "{r["profile"]}" ] && {{ $PY -m afbrecon run {r["config"]}{" --allow-unreviewed-dev" if r["mode"] == "development" else ""} --live --confirm-plan {r["plan_id"]} '
                     f'--stop-at-usd {r["stop_at_usd"]} || echo "FAILED {r["config"]}"; }}')
    script = "run_all.sh" if not only else "run_" + "_".join(only) + ".sh"
    (OUT / script).write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"  wrote {script}")
    tot = lambda k, f=lambda r: True: sum((r[k] or 0) for r in rows if f(r))  # noqa: E731
    print(f"{len(rows)} configs | expected ${tot('cost_expected'):.2f} | worst ${tot('cost_worst'):.2f} | runtime stops ${tot('stop_at_usd'):.2f}")
    for kind in ("ladder", "probe", "variance"):
        print(f"  {kind:9} {sum(1 for r in rows if r['kind'] == kind):4d} configs  expected ${tot('cost_expected', lambda r, k=kind: r['kind'] == k):.3f}")
    for m in models:
        print(f"  {m:24} expected ${tot('cost_expected', lambda r, m=m: r['profile'] == m):.3f}  worst ${tot('cost_worst', lambda r, m=m: r['profile'] == m):.3f}")
    for key in TRACKS:
        print(f"  track {key}: n_examples per run = {sorted({r['n_examples'] for r in rows if r['track'] == key})}")


if __name__ == "__main__":
    main()
