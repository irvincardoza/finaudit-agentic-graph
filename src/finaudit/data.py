"""Load examples and the original filing each example's input was quoted from (auditor-reviewed data in data/)."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .graph.build import _FORBIDDEN, ALLOWED_SUFFIX

DEFAULT_DATASET = Path(__file__).resolve().parents[2] / "data" / "auditor_reviewed_v1"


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
        rows = [r for r in rows if r.get("review_status") == "accepted" and r.get("gold_label") is not None]
    if skip_flagged:
        bad = quality_flags(dataset_dir)
        rows = [r for r in rows if r["example_id"] not in bad]
    return rows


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
    ids = {i for i in all_ids if not _FORBIDDEN.search(i)}  # the SEC order or a restated filing can carry input evidence too
    if all_ids and not ids:  # every source the input came from is a restated filing, order, 8-K ...: never pair it with the original
        raise ValueError(f"{example['example_id']}: input comes only from forbidden sources {sorted(all_ids)} (leakage guard)")
    if len(ids) != 1:
        raise FileNotFoundError(f"{example['example_id']}: expected one input_source filing, found {sorted(ids)}")
    sid = ids.pop()
    if _FORBIDDEN.search(sid) or not src.get(sid, {}).get("text_path"):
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
