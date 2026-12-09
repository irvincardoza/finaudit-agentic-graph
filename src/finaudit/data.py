"""Load examples and the original filing each example's input was quoted from (auditor-reviewed data in data/)."""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from .graph.build import _FORBIDDEN, ALLOWED_SUFFIX

DATA_DIR = Path(__file__).resolve().parents[2] / "data"
DEFAULT_DATASET = DATA_DIR / "auditor_reviewed_v1"
# Batch 3: 104 cases the auditor sourced and labelled himself; the model-visible inputs were cut from the filings by code
# and checked word for word against them, but the auditor did not check those cut passages (data/README.md).
SOURCED_DATASET = DATA_DIR / "auditor_sourced_batch3"
# --dataset names: the reviewed set alone (default), batch 3 alone, or both (the 223 examples of docs/results_all223/)
DATASETS = {"reviewed_v1": (DEFAULT_DATASET,), "sourced_batch3": (SOURCED_DATASET,),
            "all223": (DEFAULT_DATASET, SOURCED_DATASET)}
# review_status values whose gold_label is a label from the auditor: accepted or corrected in review, or his own sourcing label
GOLD_STATUSES = ("accepted", "auditor_sourced")


def quality_flags(dataset_dir: str | Path = DEFAULT_DATASET) -> dict[str, list[str]]:
    """example_id -> defects found in its input by scripts/audit_data_quality.py (truncated, html_residue, ...)."""
    p = Path(dataset_dir) / "quality.json"
    return json.loads(p.read_text()) if p.exists() else {}


def load_examples(dataset_dir: str | Path = DEFAULT_DATASET, task: str | None = None,
                  ids: list[str] | None = None, reviewed_only: bool = True, skip_flagged: bool = False) -> list[dict[str, Any]]:
    """Examples of one task. reviewed_only keeps those the auditor accepted (gold label present). skip_flagged also drops
    examples whose input has a known extraction defect (see quality_flags), so results can be reported with and without them."""
    rows = [json.loads(l) for l in open(Path(dataset_dir) / "task_examples.jsonl")]
    rows = [r for r in rows if (task is None or r["task"] == task) and (not ids or r["example_id"] in ids)]
    if reviewed_only:
        rows = [r for r in rows if r.get("review_status") in GOLD_STATUSES and r.get("gold_label") is not None]
    if skip_flagged:
        bad = quality_flags(dataset_dir)
        rows = [r for r in rows if r["example_id"] not in bad]
    return rows


def gold_source(example: dict[str, Any]) -> str:
    """Where an example's gold label comes from: `auditor_reviewed` (accepted or corrected in review) or `auditor_sourced`
    (batch 3: the auditor's own label; the passage was cut by code and not checked by him). Reports keep the two apart."""
    return "auditor_sourced" if example.get("review_status") == "auditor_sourced" else "auditor_reviewed"


def load_dataset(name: str = "reviewed_v1", task: str | None = None, ids: list[str] | None = None,
                 skip_flagged: bool = False, split: str | None = None) -> list[dict[str, Any]]:
    """Examples with a gold label from one or more dataset folders (DATASETS). Each row gets `_dataset_dir`, the folder
    it came from, so a graph method finds its filing there. `split` keeps the ids listed under that name in the folders'
    SPLIT.json (e.g. test_t3, the frozen Task 3 test of docs/results_all223/)."""
    if name not in DATASETS:
        raise ValueError(f"unknown dataset {name!r}; choose from {sorted(DATASETS)}")
    keep = set(ids or [])
    if split:
        sp = load_split(name, split)
        keep = (keep & sp) if keep else sp
    if (ids or split) and not keep:
        return []
    out = []
    for d in DATASETS[name]:
        for r in load_examples(d, task, sorted(keep) if (ids or split) else None, skip_flagged=skip_flagged):
            out.append({**r, "_dataset_dir": str(d)})
    return out


def load_split(name: str, split: str) -> set[str]:
    """The example ids of one split, from the SPLIT.json of the dataset's folders (only batch 3's folder has one; it also
    lists the frozen Task 3 test ids of the reviewed set)."""
    found: set[str] = set()
    seen = False
    for d in DATASETS[name] + (SOURCED_DATASET,):
        p = Path(d) / "SPLIT.json"
        if p.exists():
            sp = json.loads(p.read_text())
            if isinstance(sp.get(split), list):
                found |= set(sp[split]); seen = True
    if not seen:
        raise ValueError(f"no split {split!r} in SPLIT.json")
    return found


def original_source(dataset_dir: str | Path, case_id: str) -> tuple[str, str]:
    d = Path(dataset_dir)
    for line in open(d / "sources.jsonl"):
        s = json.loads(line)
        if s["case_id"] == case_id and s["source_id"].endswith(ALLOWED_SUFFIX):
            return s["source_id"], (d / s["text_path"]).read_text()
    raise FileNotFoundError(f"no original filing for {case_id}")


def input_source_for(dataset_dir: str | Path, example: dict[str, Any]) -> tuple[str, str]:
    """The filing the example's input was quoted from, found through its `input_source` evidence (datasets such as
    reviewed_v1, whose source ids end in _orig10k, _orig10q or a period). Refuses restated or enforcement sources."""
    d = Path(dataset_dir)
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


def graph_source(dataset_dir: str | Path, example: dict[str, Any]) -> tuple[str, str]:
    """(source_id, text) of the ORIGINAL filing for an example, or FileNotFoundError / ValueError with the reason.
    Examples whose input comes from a restated filing (clean controls) are refused here with a ValueError; callers log
    them as skipped. The case's original filing is used only when the example names no input source at all."""
    try:
        return input_source_for(dataset_dir, example)
    except FileNotFoundError:
        pass  # no input_source evidence (or several): fall back to the case's original filing
    return original_source(dataset_dir, example["case_id"])
