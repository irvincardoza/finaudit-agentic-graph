import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from finaudit.recon.datasets.fixtures import write_synthetic_fixture  # noqa: E402
from finaudit.recon.datasets.store import load_dataset  # noqa: E402
from finaudit.recon.models.openrouter import ModelConfig, ModelResponse  # noqa: E402


@pytest.fixture
def syn_dir(tmp_path):
    """SYNTHETIC fixture dataset (software tests only)."""
    write_synthetic_fixture(tmp_path / "syn")
    return tmp_path / "syn"


@pytest.fixture
def syn_ds(syn_dir):
    return load_dataset(syn_dir)


def make_response(text, cfg=None, cost=0.001, finish="stop", returned=None, error=None):
    cfg = cfg or ModelConfig(model="test/model")
    return ModelResponse(
        text=text, finish_reason=finish, model_requested=cfg.model, model_returned=returned or cfg.model, provider="test",
        usage={"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15, "cost": cost}, cost_usd=cost, latency_s=0.0,
        request_hash="h", attempts=1, retry_log=[], http_status=200, error=error, response_id=None, raw={"content": text},
    )


class ScriptedBackend:
    """Test double: returns scripted texts in order (or a function of the prompt). No network."""

    def __init__(self, script):
        self.script, self.calls = script, []

    def complete(self, prompt, cfg, task=None):
        self.calls.append(prompt)
        out = self.script(prompt, len(self.calls)) if callable(self.script) else self.script[len(self.calls) - 1]
        if isinstance(out, tuple):
            return make_response(out[0], cfg, **out[1])
        return make_response(out, cfg)


def gold_echo(prompt, n):
    """Return a valid answer for any task (always the same label)."""
    if "fraud_category" in prompt:
        return json.dumps({"fraud_category": "REVENUE_TIMING", "explanation": "stub"})
    if "attribution_correct" in prompt:
        return json.dumps({"attribution_correct": False, "explanation": "stub"})
    return json.dumps({"is_misleading": True, "explanation": "stub"})


# ---------------------------------------------------------------------------------------------------------------- data not shipped
# Two kinds of input were left out when afbrecon moved into this repository (docs/recon/README.md, "What was left out"):
# Irvin's own Task 1 set (data/recon/irvin_t1_v2; his data lives in his own folders) and the raw SEC downloads (data/recon/*/raw,
# about 545 MB; restore them with scripts/recon/data/restore_raw_from_sec.py, which checks every SHA-256). The tests below need
# one of them, so they are skipped, with the reason, only while it is missing; restore the files and they run again.
_ROOT = Path(__file__).resolve().parents[2]
_NEEDS = {
    "data/recon/irvin_t1_v2": ("Irvin's Task 1 set is not copied into data/recon", [
        "test_docgraph.py::test_amyris_graph_finds_the_related_party_link", "test_docgraph.py::test_loop_validates_ids_and_stops_when_confident", "test_docgraph.py::test_failure_analyst_is_constrained", "test_docgraph.py::test_judge_cannot_stop_on_layer_zero", "test_docgraph.py::test_no_graph_control_has_no_evidence", "test_docgraph.py::test_council_routes_validates_and_requires_answering_the_critic", "test_docgraph.py::test_menu_reports_the_edge_and_the_council_records_it", "test_docgraph.py::test_keyword_control_has_no_graph_edges", "test_docgraph.py::test_full_filing_control_sends_the_whole_filing_once", "test_docgraph.py::test_checklist_routes_unknown_checks_and_blocks_stopping", "test_docgraph.py::test_council_records_layers",
        "test_docgraph_build.py::test_real_10k_builds", "test_docgraph_build.py::test_tools_search_traverse_read_and_layers",
        "test_docgraph_build.py::test_notes_are_checked_by_code", "test_docgraph_build.py::test_full_walk_with_a_scripted_model"]),
    "data/recon/v0/raw": ("raw SEC downloads are not shipped (scripts/recon/data/restore_raw_from_sec.py)", [
        "test_review_v1.py::test_v0_snapshot_is_frozen_and_untouched"]),
    "data/recon/v2_draft/raw": ("raw SEC downloads are not shipped (scripts/recon/data/restore_raw_from_sec.py)", [
        "test_audit.py::test_v2_draft_is_valid_unreviewed_and_has_matched_controls"]),
    "data/recon/v3_draft/raw": ("raw SEC downloads are not shipped (scripts/recon/data/restore_raw_from_sec.py)", [
        "test_visibility.py::test_formal_research_mode_still_rejects_every_unreviewed_v3_example"]),
}


def pytest_collection_modifyitems(config, items):
    for item in items:
        node = item.nodeid.split("tests/recon/", 1)[-1]
        for path, (why, tests) in _NEEDS.items():
            if not (_ROOT / path).exists() and any(node.startswith(t) for t in tests):
                item.add_marker(pytest.mark.skip(reason=f"needs {path}: {why}"))
