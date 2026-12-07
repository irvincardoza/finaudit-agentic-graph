"""Register raw documents (SEC downloads, manual imports, packet files) and extract text."""
from __future__ import annotations

from pathlib import Path

from ..datasets.store import Dataset
from ..extraction.text import ExtractedText, extract_bytes
from ..schemas import DataOrigin, Source, SourceKind
from ..util import atomic_write_bytes, atomic_write_text, make_id, sha256_bytes, utc_now_iso


def store_raw(root: Path, data: bytes) -> tuple[str, str]:
    """Write original bytes to raw/<sha[:2]>/<sha>. Returns (sha256, relative path)."""
    digest = sha256_bytes(data)
    rel = f"raw/{digest[:2]}/{digest}"
    p = root / rel
    if not p.exists():
        atomic_write_bytes(p, data)
    return digest, rel


def store_text(root: Path, ext: ExtractedText) -> str:
    rel = f"text/{ext.text_sha256}.txt"
    p = root / rel
    if not p.exists():
        atomic_write_text(p, ext.text)
    return rel


def apply_extraction(root: Path, src: Source, ext: ExtractedText) -> Source:
    rel = store_text(root, ext)
    return src.model_copy(update={
        "extraction_status": ext.status, "extraction_flags": ext.flags, "text_path": rel,
        "text_sha256": ext.text_sha256, "parser_name": ext.parser_name, "parser_version": ext.parser_version,
        "num_pages": ext.num_pages, "page_offsets": ext.page_offsets, "sections": ext.sections,
        "normalization": ext.normalization,
    })


def register_document(
    ds: Dataset,
    data: bytes,
    *,
    case_id: str,
    kind: SourceKind = SourceKind.other,
    url: str | None = None,
    accession_number: str | None = None,
    document_date: str | None = None,
    retrieved_at: str | None = None,
    retrieval_method: str = "manual_import",
    media_type: str | None = None,
    filename: str | None = None,
    source_id: str | None = None,
    data_origin: DataOrigin = DataOrigin.research,
) -> Source:
    """Preserve original bytes + URL + retrieval time + SHA-256 + accession + document date +
    parser version. Manual imports record the import time as ``retrieved_at`` (the time WE obtained
    the file) and keep ``url`` None unless the user states the true origin."""
    digest, rel = store_raw(ds.root, data)
    src = Source(
        source_id=source_id or make_id("src", case_id, digest),
        case_id=case_id, kind=kind, url=url, accession_number=accession_number,
        document_date=document_date, retrieved_at=retrieved_at or utc_now_iso(),
        retrieval_method=retrieval_method,  # type: ignore[arg-type]
        sha256=digest, byte_length=len(data), media_type=media_type, raw_path=rel, data_origin=data_origin,
    )
    src = apply_extraction(ds.root, src, extract_bytes(data, media_type, filename))
    ds.sources[src.source_id] = src
    return src


def reextract_source(ds: Dataset, source_id: str) -> Source:
    src = ds.sources[source_id]
    raw = ds.raw_file(src)
    if raw is None or not raw.is_file():
        raise FileNotFoundError(f"raw bytes missing for {source_id}")
    src2 = apply_extraction(ds.root, src, extract_bytes(raw.read_bytes(), src.media_type, raw.name))
    ds.sources[source_id] = src2
    return src2
