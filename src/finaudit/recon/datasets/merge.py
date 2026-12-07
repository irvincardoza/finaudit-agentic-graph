"""Merge two dataset directories into a NEW directory (never modifies the inputs). Fails on id collisions."""
from __future__ import annotations

import shutil
from pathlib import Path

from .store import TABLES, load_dataset, save_dataset


def merge_datasets(a_dir: Path | str, b_dir: Path | str, out_dir: Path | str) -> dict[str, int]:
    a, b, out = Path(a_dir), Path(b_dir), Path(out_dir)
    if out.exists() and any(out.iterdir()):
        raise FileExistsError(f"{out} is not empty")
    A, B = load_dataset(a), load_dataset(b)
    if A.load_errors or B.load_errors:
        raise ValueError(f"load errors: {A.load_errors + B.load_errors}")
    for name in TABLES:
        dup = set(A.table(name)) & set(B.table(name))
        if dup:
            raise ValueError(f"id collision in {name}: {sorted(dup)[:3]}")
    out.mkdir(parents=True, exist_ok=True)
    for sub in ("raw", "text"):
        for src_root in (a, b):
            if (src_root / sub).is_dir():
                shutil.copytree(src_root / sub, out / sub, dirs_exist_ok=True)
    A.root = out
    for name in TABLES:
        A.table(name).update(B.table(name))
    save_dataset(A)
    return {n: len(A.table(n)) for n in TABLES}


def copy_with_links(src_dir: Path | str, out_dir: Path | str) -> dict[str, int]:
    """Copy a dataset to a NEW directory and add deterministically derived per-example evidence links (the source is never modified)."""
    from .visibility import derive_links
    src, out = Path(src_dir), Path(out_dir)
    if out.exists() and any(out.iterdir()):
        raise FileExistsError(f"{out} is not empty")
    ds = load_dataset(src)
    if ds.load_errors:
        raise ValueError(f"load errors: {ds.load_errors}")
    out.mkdir(parents=True, exist_ok=True)
    for sub in ("raw", "text"):
        if (src / sub).is_dir():
            shutil.copytree(src / sub, out / sub)
    ds.root = out
    ds.links = derive_links(ds)
    save_dataset(ds)
    return {n: len(ds.table(n)) for n in TABLES}


def add_links_in_place(root: Path | str) -> int:
    """Write ONLY evidence_links.jsonl next to an existing dataset (other tables untouched byte for byte); links are derived deterministically
    and then re-verified by the visibility guard (``afb validate``). Used to bring datasets built without links under the fail-closed rule."""
    from ..util import write_jsonl
    from .visibility import derive_links
    root = Path(root)
    ds = load_dataset(root)
    if ds.load_errors:
        raise ValueError(f"load errors: {ds.load_errors}")
    if (root / "evidence_links.jsonl").exists():
        raise FileExistsError(f"{root}/evidence_links.jsonl already exists")
    links = derive_links(ds)
    write_jsonl(root / "evidence_links.jsonl", (l.model_dump(mode="json") for l in links.values()))
    return len(links)
