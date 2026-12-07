"""The code in src/finaudit/recon rebuilds the prompts the all223 runs sent (docs/results_all223/run_records). Offline."""
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def _replay():
    spec = importlib.util.spec_from_file_location("replay_all223", ROOT / "scripts" / "recon" / "analysis" / "replay_all223.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_one_run_per_condition_rebuilds_every_prompt(monkeypatch, capsys):
    mod = _replay()
    monkeypatch.setattr(sys, "argv", ["replay_all223.py", "--runs", "1"])
    assert mod.main() == 0
    out = capsys.readouterr().out
    assert "15 runs:" in out and " 0 not" in out


def test_plan_points_at_committed_run_records():
    plan = json.loads((ROOT / "configs" / "recon" / "experiments" / "all223" / "PLAN.json").read_text())["runs"]
    assert len(plan) == 75
    assert all((ROOT / r["run_dir"] / "predictions.jsonl").exists() and (ROOT / r["config"]).exists() for r in plan)
