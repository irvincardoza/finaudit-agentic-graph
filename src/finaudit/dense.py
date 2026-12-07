"""Dense retrieval for the `dense` baseline: the paragraphs and table rows whose meaning is closest to the passage.

It is the same job as BM25 (baselines.bm25_top) with a different ranking, so the two baselines differ in nothing else.
The embedding model runs on your own machine through the optional `sentence-transformers` package
(`pip install -e .[dense]`); the core stays standard library. No model is called to build the graph or to rank
anything but the retrieval for this one baseline, and nothing is sent to a provider.

    [dense] in configs/default.toml     model, max_length, batch_size, device, k

Vectors are stored per filing in runs/embeddings/ (float32, keyed on the model, its settings and the exact texts), so a
filing is embedded once and every later run reads the file. Tests pass a fake `embedder`; `get_embedder` is the only place
that imports the real model.
"""
from __future__ import annotations

import hashlib
import math
from array import array
from pathlib import Path
from typing import Any, Callable

from .graph.build import DocGraph

DEFAULTS: dict[str, Any] = {"model": "Qwen/Qwen3-Embedding-0.6B", "max_length": 512, "batch_size": 16, "device": "", "k": 12,
                            "cache_dir": "runs/embeddings"}
# Qwen3-Embedding is trained with an instruction on the query side only; documents are embedded as they are.
QUERY_INSTRUCTION = "Given the text of a filing passage, retrieve the filing's paragraphs and table rows that support or contradict it"

# An embedder turns a list of texts into unit-length vectors. `is_query` is True for the passage, False for filing text.
Embedder = Callable[[list[str], bool], list[list[float]]]


def settings(cfg: dict[str, Any] | None) -> dict[str, Any]:
    return {**DEFAULTS, **(cfg or {})}


def get_embedder(cfg: dict[str, Any] | None = None) -> Embedder:
    """The real embedding model (loaded once per process). Raises a clear error if the optional package is missing."""
    s = settings(cfg)
    try:
        from sentence_transformers import SentenceTransformer
    except ImportError as e:
        raise RuntimeError("the dense baseline needs the optional package sentence-transformers: pip install -e '.[dense]'") from e
    model = SentenceTransformer(s["model"], device=s["device"] or None)
    model.max_seq_length = int(s["max_length"])

    def embed(texts: list[str], is_query: bool) -> list[list[float]]:
        if is_query:
            texts = [f"Instruct: {QUERY_INSTRUCTION}\nQuery:{t}" for t in texts]
        vecs = model.encode(texts, batch_size=int(s["batch_size"]), normalize_embeddings=True, show_progress_bar=False)
        return [[float(x) for x in v] for v in vecs]

    return embed


def _chunks(g: DocGraph) -> list[tuple[str, str]]:
    return [(n.id, n.text) for n in g.nodes.values() if n.type in ("PARAGRAPH", "ROW") and n.text.strip()]


def _cache_path(s: dict[str, Any], chunks: list[tuple[str, str]]) -> Path:
    h = hashlib.sha256()
    h.update(f"{s['model']}|{s['max_length']}".encode())
    for nid, text in chunks:
        h.update(b"\0" + nid.encode() + b"\0" + text.encode())
    return Path(s["cache_dir"]) / f"{h.hexdigest()[:32]}.f32"


def filing_vectors(g: DocGraph, embedder: Embedder, cfg: dict[str, Any] | None = None) -> dict[str, list[float]]:
    """Unit vector of every paragraph and table row, read from disk when this filing was embedded before."""
    s = settings(cfg)
    chunks = _chunks(g)
    if not chunks:
        return {}
    path = _cache_path(s, chunks)
    if path.exists():
        flat = array("f")
        flat.frombytes(path.read_bytes())
        dim = len(flat) // len(chunks)
        if dim and dim * len(chunks) == len(flat):
            return {nid: list(flat[i * dim:(i + 1) * dim]) for i, (nid, _) in enumerate(chunks)}
    vecs = embedder([t for _, t in chunks], False)
    if len(vecs) != len(chunks):
        raise RuntimeError(f"embedder returned {len(vecs)} vectors for {len(chunks)} texts")
    path.parent.mkdir(parents=True, exist_ok=True)
    flat = array("f")
    for v in vecs:
        flat.extend(v)
    path.write_bytes(flat.tobytes())
    return {nid: list(v) for (nid, _), v in zip(chunks, vecs)}


def dense_top(g: DocGraph, query: str, embedder: Embedder, k: int | None = None, cfg: dict[str, Any] | None = None) -> list[str]:
    """Node ids of the k paragraphs / table rows closest to the query (cosine similarity; ties broken by node id)."""
    s = settings(cfg)
    k = int(k if k is not None else s["k"])
    if not query.strip():
        return []
    docs = filing_vectors(g, embedder, s)
    if not docs:
        return []
    q = embedder([query], True)[0]
    scored = sorted(((-sum(a * b for a, b in zip(q, v)), nid) for nid, v in docs.items()), key=lambda x: (x[0], x[1]))
    return [nid for score, nid in scored[:k] if math.isfinite(score)]
