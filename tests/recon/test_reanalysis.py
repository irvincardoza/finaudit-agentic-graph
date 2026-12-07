"""fence_tolerant parsing and offline re-analysis (no model call, original results untouched). SYNTHETIC data only."""
import json

import pytest

from finaudit.recon.datasets.store import load_dataset
from finaudit.recon.evaluation.reanalysis import explain_f1_gap, reanalyze_run, write_reanalysis
from finaudit.recon.experiments.runner import build_plan, execute
from finaudit.recon.models.parse import parse_output, strip_one_outer_fence
from finaudit.recon.util import read_jsonl

from .conftest import ScriptedBackend
from .test_runner import cfg_for

GOOD = '{"fraud_category": "REVENUE_TIMING", "explanation": "x"}'


@pytest.mark.parametrize("text,ok", [
    ("```json\n" + GOOD + "\n```", True),
    ("```\n" + GOOD + "\n```", True),
    ("  ```JSON\n" + GOOD + "\n```  \n", True),
    (GOOD, True),
    ("Here you go:\n```json\n" + GOOD + "\n```", False),          # prose outside the fence
    ("```json\n" + GOOD + "\n```\nHope this helps!", False),      # trailing prose
    ("```json\n" + GOOD + "\n```\n```json\n" + GOOD + "\n```", False),  # two fences
    ("```json\n" + GOOD, False),                                   # unterminated
    ("```json\n```json\n" + GOOD + "\n```\n```", False),           # nested
    ("```json\n[1,2]\n```", False),                                # not an object
    ("```json\n" + GOOD.replace("REVENUE_TIMING", "FRAUD") + "\n```", False),  # still validated: bad label
    ("```json\n" + GOOD.replace('"explanation": "x"', '"why": "x"') + "\n```", False),  # still validated: keys
    ("```json{" + GOOD[1:] + "```", False),                        # no newline after opening fence: not repaired
])
def test_fence_tolerant_removes_exactly_one_outer_fence_and_nothing_else(text, ok):
    p = parse_output("task3", text, "fence_tolerant")
    assert p.ok is ok
    assert parse_output("task3", text, "strict").ok is (text.strip() == GOOD)


def test_fence_removed_flag_and_unknown_mode():
    assert parse_output("task3", "```json\n" + GOOD + "\n```", "fence_tolerant").fence_removed
    assert not parse_output("task3", GOOD, "fence_tolerant").fence_removed
    with pytest.raises(ValueError):
        parse_output("task3", GOOD, "yolo")
    assert strip_one_outer_fence("no fence") is None


def test_lenient_still_differs_from_fence_tolerant():
    t = 'Sure! ' + GOOD
    assert parse_output("task3", t, "lenient").ok and not parse_output("task3", t, "fence_tolerant").ok


def fenced(prompt, n):
    if "fraud_category" in prompt:
        return "```json\n" + GOOD + "\n```"
    if "attribution_correct" in prompt:
        return "```json\n{\"attribution_correct\": false, \"explanation\": \"s\"}\n```"
    return "```json\n{\"is_misleading\": true, \"explanation\": \"s\"}\n```"


def test_reanalysis_is_offline_preserves_original_and_reports_separately(tmp_path, syn_dir):
    ds = load_dataset(syn_dir)
    cfg = cfg_for(tmp_path, syn_dir)
    be = ScriptedBackend(fenced)
    execute(cfg, ds, build_plan(cfg, ds, True, False), be, tmp_path / "run", dry_run=False)
    n_calls = len(be.calls)
    before = {f: (tmp_path / "run" / f).read_bytes() for f in ("predictions.jsonl", "metrics.json", "report.md", "raw_responses.jsonl")}
    a = write_reanalysis(tmp_path / "run", "fence_tolerant")
    assert len(be.calls) == n_calls                               # no model call
    assert before == {f: (tmp_path / "run" / f).read_bytes() for f in before}  # original files byte-identical
    assert (tmp_path / "run" / "analysis_fence_tolerant.json").is_file()
    fc = a["format_compliance_overall"]
    assert fc["strict_valid"] == 0 and fc["alt_valid"] == fc["n"] > 0 and fc["fence_wrapped_but_otherwise_valid"] == fc["n"]
    t3 = a["tasks"]["task3"]
    assert t3["strict"]["answer"]["accuracy_all_invalid_wrong"] == 0.0  # strict result preserved: invalid counts as wrong
    assert t3["fence_tolerant"]["answer"]["n_valid"] == t3["fence_tolerant"]["answer"]["n"]
    assert "gold_support" in t3["fence_tolerant"]["answer"]


def test_f1_gap_is_exactly_the_class_count_ratio():
    per = {c: {"f1": 1.0 if c in ("A", "B", "C") else 0.0} for c in "ABCDE"}
    cls = {"per_class": per, "class_universes": {"gold_present": ["A", "B", "C"], "declared": list("ABCDE")},
           "macro_f1_by_universe": {"declared": 0.6, "gold_present": 1.0}}
    g = explain_f1_gap("task3", cls)
    assert g["unrepresented_classes"] == ["D", "E"] and g["sum_f1_unrepresented"] == 0
    assert abs(g["macro_f1_fixed_declared"] - g["macro_f1_represented_only"] * 3 / 5) < 1e-12
