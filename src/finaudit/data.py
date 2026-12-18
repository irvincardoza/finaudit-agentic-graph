"""Load examples and the original filing each example's input was quoted from (data/task1, data/task2, data/task3)."""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from .graph.build import _FORBIDDEN, ALLOWED_SUFFIX

DATA_DIR = Path(__file__).resolve().parents[2] / "data"
# One folder per task (data/README.md). Each holds both gold sources, told apart by `review_status`:
# `accepted` = reviewed by the auditor (accepted or corrected), `auditor_sourced` = batch 3, which the auditor sourced and
# labelled himself; the model-visible inputs were cut from the filings by code and checked word for word against them,
# but the auditor did not check those cut passages.
TASKS = ("task1", "task2", "task3")
TASK_DIRS = {t: DATA_DIR / t for t in TASKS}
SPLIT_FILE = DATA_DIR / "SPLIT.json"
# --dataset names: which gold sources to load. The reviewed set alone (default), batch 3 alone, or both (the 223 examples
# of docs/results_all223/)
# `irvin_t1` = Irvin's own Task 1 labels (author_labelled, not checked by the auditor); `task1_all` = every Task 1 label source.
DATASETS = {"reviewed_v1": ("auditor_reviewed",), "sourced_batch3": ("auditor_sourced",),
            "all223": ("auditor_reviewed", "auditor_sourced"), "irvin_t1": ("author_labelled",),
            "task1_all": ("auditor_reviewed", "auditor_sourced", "author_labelled"),
            "sourced_batch4": ("auditor_sourced_b4",),
            "task1_100": ("auditor_reviewed", "auditor_sourced", "author_labelled", "auditor_sourced_b4")}
# review_status values whose gold_label is a label from the auditor: accepted or corrected in review, or his own sourcing label
GOLD_STATUSES = ("accepted", "auditor_sourced", "author_labelled", "auditor_sourced_b4")


def task_dir(task: str) -> Path:
    if task not in TASK_DIRS:
        raise ValueError(f"unknown task {task!r}; choose from {list(TASKS)}")
    return TASK_DIRS[task]


def _dirs(dataset_dir: str | Path | None, task: str | None) -> list[Path]:
    if dataset_dir is not None:
        return [Path(dataset_dir)]
    return [task_dir(task)] if task else list(TASK_DIRS.values())


def quality_flags(dataset_dir: str | Path | None = None) -> dict[str, list[str]]:
    """example_id -> defects found in its input by scripts/audit_data_quality.py (truncated, html_residue, ...).
    No folder = all task folders."""
    out: dict[str, list[str]] = {}
    for d in _dirs(dataset_dir, None):
        p = d / "quality.json"
        if p.exists():
            out.update(json.loads(p.read_text()))
    return out


def load_examples(dataset_dir: str | Path | None = None, task: str | None = None,
                  ids: list[str] | None = None, reviewed_only: bool = True, skip_flagged: bool = False) -> list[dict[str, Any]]:
    """Examples of one task (or all tasks). No folder = the task's folder under data/ (all three when task is None).
    reviewed_only keeps those with an auditor's gold label. skip_flagged also drops examples whose input has a known
    extraction defect (see quality_flags), so results can be reported with and without them. Each row gets
    `_dataset_dir`, the folder it came from, so a graph method finds its filing there."""
    rows = []
    for d in _dirs(dataset_dir, task):
        rows += [{**json.loads(l), "_dataset_dir": str(d)} for l in open(d / "task_examples.jsonl")]
    rows = [r for r in rows if (task is None or r["task"] == task) and (not ids or r["example_id"] in ids)]
    if reviewed_only:
        rows = [r for r in rows if r.get("review_status") in GOLD_STATUSES and r.get("gold_label") is not None]
    if skip_flagged:
        bad = quality_flags(dataset_dir)
        rows = [r for r in rows if r["example_id"] not in bad]
    return rows


def gold_source(example: dict[str, Any]) -> str:
    """Where an example's gold label comes from: `auditor_reviewed` (accepted or corrected in review) or `auditor_sourced`
    (batch 3: the auditor's own label; the passage was cut by code and not checked by him) or `author_labelled` (Irvin's
    own Task 1 cases, scripts/import_irvin_t1.py; not checked by the auditor) or `auditor_sourced_b4` (batch 4: 50 new
    Task 1 cases, the auditor's own label, input cut by code; scripts/import_afbrecon_batch4.py). Reports keep them apart."""
    status = example.get("review_status")
    return status if status in ("auditor_sourced", "author_labelled", "auditor_sourced_b4") else "auditor_reviewed"


def load_dataset(name: str = "reviewed_v1", task: str | None = None, ids: list[str] | None = None,
                 skip_flagged: bool = False, split: str | None = None) -> list[dict[str, Any]]:
    """Examples with a gold label from the gold sources of `name` (DATASETS), from the task folders. `split` keeps the
    ids listed under that name in data/SPLIT.json (e.g. test_t3, the frozen Task 3 test of docs/results_all223/)."""
    if name not in DATASETS:
        raise ValueError(f"unknown dataset {name!r}; choose from {sorted(DATASETS)}")
    keep = set(ids or [])
    if split:
        sp = load_split(name, split)
        keep = (keep & sp) if keep else sp
    if (ids or split) and not keep:
        return []
    rows = load_examples(None, task, sorted(keep) if (ids or split) else None, skip_flagged=skip_flagged)
    return [r for r in rows if gold_source(r) in DATASETS[name]]


def load_split(name: str, split: str) -> set[str]:
    """The example ids of one split, from data/SPLIT.json (it also lists the frozen Task 3 test ids of the reviewed set)."""
    if name not in DATASETS:
        raise ValueError(f"unknown dataset {name!r}; choose from {sorted(DATASETS)}")
    sp = json.loads(SPLIT_FILE.read_text()) if SPLIT_FILE.exists() else {}
    if not isinstance(sp.get(split), list):
        raise ValueError(f"no split {split!r} in SPLIT.json")
    return set(sp[split])


def original_source(dataset_dir: str | Path, case_id: str) -> tuple[str, str]:
    d = Path(dataset_dir)
    for line in open(d / "sources.jsonl"):
        s = json.loads(line)
        if s["case_id"] == case_id and s["source_id"].endswith(ALLOWED_SUFFIX):
            return s["source_id"], (d / s["text_path"]).read_text()
    raise FileNotFoundError(f"no original filing for {case_id}")


def input_source_for(dataset_dir: str | Path | None, example: dict[str, Any]) -> tuple[str, str]:
    """The filing the example's input was quoted from, found through its `input_source` evidence (datasets such as
    reviewed_v1, whose source ids end in _orig10k, _orig10q or a period). Refuses restated or enforcement sources.
    No folder = the example's own folder (`_dataset_dir`, else its task's folder)."""
    d = _example_dir(dataset_dir, example)
    ev = {json.loads(l)["evidence_id"]: json.loads(l) for l in open(d / "evidence.jsonl")}
    src = {json.loads(l)["source_id"]: json.loads(l) for l in open(d / "sources.jsonl")}
    all_ids = {ev[e]["source_id"] for e in example.get("evidence_ids") or [] if e in ev and ev[e].get("role") == "input_source"}

    def _restated(i: str) -> bool:  # batch 3 ids carry no _rest/_amend suffix: its sources record "restated filing" instead
        s = src.get(i, {})
        return bool(re.search(r"restat|amend", f"{s.get('extra', {}).get('form_description', '')} {s.get('kind', '')}", re.I))

    ids = {i for i in all_ids if not _FORBIDDEN.search(i) and not _restated(i)}  # the SEC order or a restated filing can carry input evidence too
    if len(ids) > 1:  # batch 3 examples can also quote a "control filing" (another year's 10-K): read the filing under test
        own = {i for i in ids if "control filing" not in src.get(i, {}).get("extra", {}).get("form_description", "").lower()}
        ids = own or ids
    if all_ids and not ids:  # every source the input came from is a restated filing, order, 8-K ...: never pair it with the original
        raise ValueError(f"{example['example_id']}: input comes only from forbidden sources {sorted(all_ids)} (leakage guard)")
    if len(ids) != 1:
        raise FileNotFoundError(f"{example['example_id']}: expected one input_source filing, found {sorted(ids)}")
    sid = ids.pop()
    if _FORBIDDEN.search(sid) or _restated(sid) or not src.get(sid, {}).get("text_path"):
        raise ValueError(f"{sid}: input comes from a restated/enforcement source or has no text (leakage guard)")
    return sid, (d / src[sid]["text_path"]).read_text()


def _example_dir(dataset_dir: str | Path | None, example: dict[str, Any]) -> Path:
    if dataset_dir is not None:
        return Path(dataset_dir)
    return Path(example["_dataset_dir"]) if example.get("_dataset_dir") else task_dir(example["task"])


def graph_source(dataset_dir: str | Path | None, example: dict[str, Any]) -> tuple[str, str]:
    """(source_id, text) of the ORIGINAL filing for an example, or FileNotFoundError / ValueError with the reason.
    Examples whose input comes from a restated filing (clean controls) are refused here with a ValueError; callers log
    them as skipped. The case's original filing is used only when the example names no input source at all."""
    try:
        return input_source_for(dataset_dir, example)
    except FileNotFoundError:
        pass  # no input_source evidence (or several): fall back to the case's original filing
    return original_source(_example_dir(dataset_dir, example), example["case_id"])
