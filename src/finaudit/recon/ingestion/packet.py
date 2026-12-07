"""Import a source packet (e.g. the verified SEC packet being collected separately).

EXPECTED LAYOUT (our contract; the real packet's layout is not yet known and may need a mapping):
    HANDOFF.md
    cases.jsonl  sources.jsonl  evidence.jsonl  task_examples.jsonl   (schemas in afbrecon.schemas)
    reviews.jsonl  split_manifests.jsonl                              (optional)
    <files referenced by sources[].raw_path, relative to the packet root>

The importer validates everything and PRESERVES packet IDs and review statuses. It never changes a
review status, never creates reviews, and re-verifies every quote against freshly extracted text.
Nothing is written to the output directory if there are errors (unless ``allow_partial``).
"""
from __future__ import annotations

import json
import shutil
import tempfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from pydantic import ValidationError

from ..datasets.store import TABLES, Dataset, save_dataset
from ..datasets.validate import BLOCKING_CODES, readiness_report, render_readiness_markdown
from ..extraction.quotes import verify_quote
from ..extraction.text import extract_bytes
from ..ingestion.store import apply_extraction, store_raw
from ..schemas import QuoteStatus
from ..util import atomic_write_text, read_jsonl, sha256_bytes, utc_now_iso


@dataclass
class PacketResult:
    ok: bool
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    dataset: Dataset | None = None
    report: dict[str, Any] = field(default_factory=dict)


def import_packet(packet_dir: Path | str, out_dir: Path | str, keep_unknown_fields: bool = False,
                  allow_partial: bool = False) -> PacketResult:
    pk, out = Path(packet_dir), Path(out_dir)
    res = PacketResult(ok=False)
    if not (pk / "HANDOFF.md").is_file():
        res.errors.append(f"{pk}/HANDOFF.md not found: not a packet (read HANDOFF.md first)")
        return res
    stage = Path(tempfile.mkdtemp(prefix="afb_packet_stage_"))
    ds = Dataset(root=stage)

    for name, (fname, model, key) in TABLES.items():
        p = pk / fname
        if not p.is_file():
            if name in ("cases", "sources", "evidence", "examples"):
                res.errors.append(f"missing required file {fname}")
            continue
        try:
            rows = list(read_jsonl(p))
        except ValueError as exc:
            res.errors.append(str(exc))
            continue
        known = set(model.model_fields)
        for n, obj in rows:
            if keep_unknown_fields and "extra" in known:
                unknown = {k: obj.pop(k) for k in list(obj) if k not in known}
                if unknown:
                    obj["extra"] = {**obj.get("extra", {}), "packet_unmapped_fields": unknown}
            if name == "examples":
                obj["packet_review_status"] = obj.get("packet_review_status") or str(obj.get("review_status", ""))
            try:
                rec = model.model_validate(obj)
            except ValidationError as exc:
                e0 = exc.errors()[0]
                res.errors.append(f"{fname}:{n}: {'.'.join(map(str, e0['loc']))}: {e0['msg']}")
                continue
            kid = getattr(rec, key)
            if kid in ds.table(name):
                res.errors.append(f"{fname}:{n}: duplicate id {kid!r}")
            else:
                ds.table(name)[kid] = rec

    # source files: existence, sha, copy raw bytes, extract text
    for sid, src in list(ds.sources.items()):
        if not src.raw_path:
            res.errors.append(f"source {sid}: no raw_path (original bytes are required)")
            continue
        f = pk / src.raw_path
        if not f.is_file():
            res.errors.append(f"source {sid}: file {src.raw_path} missing from packet")
            continue
        data = f.read_bytes()
        if sha256_bytes(data) != src.sha256:
            res.errors.append(f"source {sid}: SHA-256 mismatch for {src.raw_path}")
            continue
        _digest, rel = store_raw(stage, data)
        src = src.model_copy(update={"raw_path": rel})
        ds.sources[sid] = apply_extraction(stage, src, extract_bytes(data, src.media_type, f.name))

    # quotes: re-verify; keep packet's claim for audit
    for eid, ev in list(ds.evidence.items()):
        src = ds.sources.get(ev.source_id)
        if src is None:
            res.errors.append(f"evidence {eid}: unknown source {ev.source_id}")
            continue
        text = ds.text_of(src)
        if text is None:
            continue
        status, a, b = verify_quote(text, ev.quote)
        if status not in (QuoteStatus.verified_exact, QuoteStatus.verified_normalized):
            res.errors.append(f"evidence {eid}: quote {status.value} in extracted text of {ev.source_id}")
        extra = {**ev.extra, "packet_quote_status": ev.quote_status.value, "packet_char_start": ev.char_start,
                 "packet_char_end": ev.char_end, "packet_text_sha256": ev.text_sha256}
        ds.evidence[eid] = ev.model_copy(update={
            "quote_status": status, "char_start": a, "char_end": b, "text_sha256": src.text_sha256, "extra": extra})

    for ex in ds.examples.values():
        if ex.case_id not in ds.cases:
            res.errors.append(f"example {ex.example_id}: unknown case {ex.case_id}")
    res.dataset = ds
    rep = readiness_report(ds)
    rep["packet"] = {"path": str(pk), "handoff_sha256": sha256_bytes((pk / "HANDOFF.md").read_bytes()),
                     "imported_at": utc_now_iso(), "import_errors": res.errors}
    res.report = rep
    res.ok = not res.errors and not [i for i in rep["issues"] if i["severity"] == "error" and i["code"] in BLOCKING_CODES]
    out.mkdir(parents=True, exist_ok=True)
    if res.ok or allow_partial:
        save_dataset(ds)  # tables into the stage dir
        shutil.copy(pk / "HANDOFF.md", stage / "HANDOFF.md")
        shutil.copytree(stage, out, dirs_exist_ok=True)
        ds.root = out
    shutil.rmtree(stage, ignore_errors=True)
    atomic_write_text(out / "packet_validation_report.json", json.dumps(rep, indent=2, default=str))
    atomic_write_text(out / "packet_validation_report.md", render_readiness_markdown(rep))
    return res
