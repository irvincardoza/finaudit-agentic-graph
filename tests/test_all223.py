"""passage_guided, the batch 3 examples (review_status auditor_sourced, inside data/task*) and --dataset / --split. Offline."""
import json

import pytest

from finaudit import data as Dm
from finaudit.baselines import METHODS, build_prompt
from finaudit.runner import run_task, worst_case_usd
from finaudit.tasks.prompts import GUIDED_BLOCKS, render_guided, render_prompt


def _ex(task):
    return next(r for r in Dm.load_dataset("all223", task))


@pytest.mark.parametrize("task", ["task1", "task2", "task3"])
def test_guided_is_paper_prompt_plus_one_block(task):
    ex = _ex(task)
    paper, guided = render_prompt(task, ex["inputs"]), render_guided(task, ex["inputs"])
    assert guided.replace(GUIDED_BLOCKS[task] + "\n", "", 1) == paper     # paper template kept word for word
    assert guided.index(GUIDED_BLOCKS[task]) < guided.index("Task:\n")
    assert build_prompt("passage_guided", task, ex["inputs"])[0] == guided
    assert "passage_guided" in METHODS


def test_dataset_counts_and_frozen_test():
    n = {ds: {t: len(Dm.load_dataset(ds, t)) for t in ("task1", "task2", "task3")} for ds in Dm.DATASETS}
    assert n["reviewed_v1"] == {"task1": 4, "task2": 10, "task3": 99}
    assert n["sourced_batch3"] == {"task1": 16, "task2": 58, "task3": 30}
    assert n["all223"] == {"task1": 20, "task2": 68, "task3": 129}
    test = Dm.load_dataset("all223", "task3", split="test_t3")
    assert len(test) == 67 and all(Dm.gold_source(r) == "auditor_reviewed" for r in test)
    assert Dm.load_dataset("all223", "task1", split="test_t3") == []
    with pytest.raises(ValueError):
        Dm.load_split("all223", "no_such_split")


def test_batch3_is_marked_and_never_called_reviewed():
    rows = Dm.load_dataset("sourced_batch3")
    assert rows and all(r["review_status"] == "auditor_sourced" and Dm.gold_source(r) == "auditor_sourced" for r in rows)
    assert all(r["gold_label"] == r["proposed_label"] and r["annotation_origin"] == "human" for r in rows)
    assert not any(r["review_status"] == "accepted" for r in rows)
    # the reviewed set alone is unchanged by the new folder
    assert all(Dm.gold_source(r) == "auditor_reviewed" for r in Dm.load_dataset("reviewed_v1"))


@pytest.mark.parametrize("task", ["task1", "task2"])
def test_batch3_has_no_filing_for_graph_methods(task):
    ex = next(r for r in Dm.load_dataset("sourced_batch3", task))
    with pytest.raises((FileNotFoundError, ValueError)):
        Dm.graph_source(ex["_dataset_dir"], ex)


class _Scripted:
    """A stand-in client: answers every call with the same JSON and records the prompts."""
    spent = replayed = 0.0

    def __init__(self, answer):
        self.answer, self.prompts = answer, []

    def reset_usage(self):
        pass

    def snapshot(self):
        return {}

    def ask(self, role, prompt):
        self.prompts.append(prompt)
        return json.dumps(self.answer)


def test_run_records_gold_source_and_guided_prompt(tmp_path):
    ex = Dm.load_dataset("all223", "task3")
    ex = [next(r for r in ex if Dm.gold_source(r) == s) for s in ("auditor_reviewed", "auditor_sourced")]
    client = _Scripted({"fraud_category": "EXPENSE_DEFERRAL", "explanation": "x"})
    out = run_task("task3", ex, client, tmp_path, method="passage_guided")
    assert [r["gold_source"] for r in out["records"]] == ["auditor_reviewed", "auditor_sourced"]
    assert all(r["method"] == "passage_guided" for r in out["records"])
    assert client.prompts == [render_guided("task3", e["inputs"]) for e in ex]


def test_task3_guided_cost_is_not_the_plain_passage_estimate():
    cfg = {"models": {"judge": {"prompt_per_mtok": 1.0, "completion_per_mtok": 1.0}}}
    assert worst_case_usd(cfg, "task3", 10, "passage_guided") > worst_case_usd(cfg, "task3", 10, "passage")


def test_batch3_input_source_uses_the_original_10k_and_refuses_the_restated_filing(tmp_path):
    """Batch 3 source ids end in _d0.._d2. A Task 1 example cites input evidence in the original 10-K (d1) and in the
    restated filing (d2): only d1 may be used, and an example whose inputs come only from restated filings is refused."""
    import json
    import pytest
    from finaudit.data import input_source_for
    (tmp_path / "text").mkdir()
    (tmp_path / "text" / "d1.txt").write_text("original 10-K text")
    (tmp_path / "text" / "d2.txt").write_text("restated text")
    srcs = [{"source_id": "src_c_b3_d1", "kind": "10-K", "text_path": "text/d1.txt", "extra": {"form_description": "10-K filed 2015-03-16"}},
            {"source_id": "src_c_b3_d2", "kind": "other", "text_path": "text/d2.txt", "extra": {"form_description": "restated filing"}}]
    evs = [{"evidence_id": "e1", "source_id": "src_c_b3_d1", "role": "input_source"},
           {"evidence_id": "e2", "source_id": "src_c_b3_d2", "role": "input_source"}]
    (tmp_path / "sources.jsonl").write_text("\n".join(json.dumps(s) for s in srcs))
    (tmp_path / "evidence.jsonl").write_text("\n".join(json.dumps(e) for e in evs))
    sid, text = input_source_for(tmp_path, {"example_id": "x", "evidence_ids": ["e1", "e2"]})
    assert (sid, text) == ("src_c_b3_d1", "original 10-K text")
    with pytest.raises(ValueError, match="leakage guard"):
        input_source_for(tmp_path, {"example_id": "y", "evidence_ids": ["e2"]})


def test_batch3_example_that_also_quotes_a_control_filing_reads_the_filing_under_test(tmp_path):
    import json
    from finaudit.data import input_source_for
    (tmp_path / "text").mkdir()
    (tmp_path / "text" / "d0.txt").write_text("filing under test")
    (tmp_path / "text" / "d1.txt").write_text("control")
    srcs = [{"source_id": "src_c_b3_d0", "kind": "10-K", "text_path": "text/d0.txt", "extra": {"form_description": "10-K filed 2019-04-01 (FY2018, original)"}},
            {"source_id": "src_c_b3_d1", "kind": "other", "text_path": "text/d1.txt", "extra": {"form_description": "control filing"}}]
    evs = [{"evidence_id": "e0", "source_id": "src_c_b3_d0", "role": "input_source"},
           {"evidence_id": "e1", "source_id": "src_c_b3_d1", "role": "input_source"}]
    (tmp_path / "sources.jsonl").write_text("\n".join(json.dumps(s) for s in srcs))
    (tmp_path / "evidence.jsonl").write_text("\n".join(json.dumps(e) for e in evs))
    assert input_source_for(tmp_path, {"example_id": "x", "evidence_ids": ["e0", "e1"]}) == ("src_c_b3_d0", "filing under test")
