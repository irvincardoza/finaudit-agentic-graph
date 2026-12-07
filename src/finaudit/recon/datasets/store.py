"""On-disk dataset: six JSONL tables + content-addressed raw bytes + extracted-text versions.

<root>/cases.jsonl sources.jsonl evidence.jsonl task_examples.jsonl reviews.jsonl split_manifests.jsonl
<root>/raw/<sha[:2]>/<sha256>      original bytes (never modified)
<root>/text/<text_sha256>.txt      extracted text versions (offsets in evidence refer to these)
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from pydantic import BaseModel, ValidationError

from ..schemas import Case, Evidence, EvidenceLink, Review, Source, SplitManifest, TaskExample
from ..util import read_jsonl, write_jsonl

TABLES: dict[str, tuple[str, type[BaseModel], str]] = {
    "cases": ("cases.jsonl", Case, "case_id"),
    "sources": ("sources.jsonl", Source, "source_id"),
    "evidence": ("evidence.jsonl", Evidence, "evidence_id"),
    "examples": ("task_examples.jsonl", TaskExample, "example_id"),
    "links": ("evidence_links.jsonl", EvidenceLink, "link_id"),
    "reviews": ("reviews.jsonl", Review, "review_id"),
    "splits": ("split_manifests.jsonl", SplitManifest, "split_id"),
}


@dataclass
class Dataset:
    root: Path
    cases: dict[str, Case] = field(default_factory=dict)
    sources: dict[str, Source] = field(default_factory=dict)
    evidence: dict[str, Evidence] = field(default_factory=dict)
    examples: dict[str, TaskExample] = field(default_factory=dict)
    links: dict[str, EvidenceLink] = field(default_factory=dict)
    reviews: dict[str, Review] = field(default_factory=dict)
    splits: dict[str, SplitManifest] = field(default_factory=dict)
    load_errors: list[str] = field(default_factory=list)

    def table(self, name: str) -> dict[str, Any]:
        return getattr(self, name)

    def raw_file(self, src: Source) -> Path | None:
        return self.root / src.raw_path if src.raw_path else None

    def text_of(self, src: Source) -> str | None:
        if not src.text_path:
            return None
        p = self.root / src.text_path
        return p.read_text(encoding="utf-8") if p.is_file() else None

    def links_for(self, example_id: str) -> list[EvidenceLink]:
        return sorted((l for l in self.links.values() if l.example_id == example_id), key=lambda l: (l.field or "", l.position, l.evidence_id))

    def reviews_for(self, example_id: str) -> list[Review]:
        return sorted((r for r in self.reviews.values() if r.example_id == example_id), key=lambda r: r.reviewed_at)


def load_dataset(root: Path | str) -> Dataset:
    root = Path(root)
    ds = Dataset(root=root)
    for name, (fname, model, key) in TABLES.items():
        p = root / fname
        if not p.is_file():
            continue
        try:
            rows = list(read_jsonl(p))
        except ValueError as exc:
            ds.load_errors.append(str(exc))
            continue
        for n, obj in rows:
            try:
                rec = model.model_validate(obj)
            except ValidationError as exc:
                first = exc.errors()[0]
                ds.load_errors.append(f"{fname}:{n}: {'.'.join(map(str, first['loc']))}: {first['msg']}")
                continue
            kid = getattr(rec, key)
            if kid in ds.table(name):
                ds.load_errors.append(f"{fname}:{n}: duplicate id {kid!r}")
                continue
            ds.table(name)[kid] = rec
    return ds


def save_dataset(ds: Dataset) -> None:
    ds.root.mkdir(parents=True, exist_ok=True)
    for name, (fname, _model, _key) in TABLES.items():
        recs = ds.table(name)
        if recs or (ds.root / fname).exists():
            write_jsonl(ds.root / fname, (r.model_dump(mode="json") for r in recs.values()))
