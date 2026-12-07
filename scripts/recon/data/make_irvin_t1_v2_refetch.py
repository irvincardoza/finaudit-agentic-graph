"""Build data/recon/irvin_t1_v2_refetch: irvin_t1_v2 with its git-ignored raw SEC files re-fetched (approved 2026-11-30).

Why a new version: 75 of the 91 raw files, re-fetched from their recorded SEC URLs, are now 4-7 bytes longer than the
bytes recorded on 2026-11-23, so their SHA-256 no longer matches. For EVERY one of them the extracted text (the only
thing a model sees) is byte-identical to the stored text (`text_sha256` equal), which this script re-checks and refuses
to continue otherwise. irvin_t1_v2 itself is never modified.

Changes versus irvin_t1_v2, and nothing else:
* sources whose raw bytes changed: new `sha256`, `byte_length`, `raw_path` (content-addressed), `retrieved_at`, plus
  `extra.refetch` recording the old hash/length and the reason;
* raw files present for all 91 sources. Examples, evidence, links, reviews and text files are copied unchanged.

Run: PYTHONPATH=src uv run --no-sync python scripts/recon/data/make_irvin_t1_v2_refetch.py
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))
from finaudit.recon.datasets.store import load_dataset, save_dataset  # noqa: E402
from finaudit.recon.extraction.text import extract_bytes  # noqa: E402
from finaudit.recon.sec.client import SECClient  # noqa: E402
from finaudit.recon.util import load_dotenv, sha256_bytes, utc_now_iso  # noqa: E402

SRC = ROOT / "data" / "recon" / "irvin_t1_v2"
OUT = ROOT / "data" / "recon" / "irvin_t1_v2_refetch"


def main() -> None:
    if OUT.exists() and any(OUT.iterdir()):
        raise SystemExit(f"{OUT} exists and is not empty; refusing to overwrite")
    load_dotenv(ROOT / ".env")
    ds = load_dataset(SRC)
    client = SECClient(cache_dir=ROOT / "data" / "staging" / "sec_cache")
    OUT.mkdir(parents=True)
    shutil.copytree(SRC / "text", OUT / "text")
    for extra in ("doc_context.jsonl", "ag2_spine.jsonl"):
        if (SRC / extra).exists():
            shutil.copy2(SRC / extra, OUT / extra)
    changed = same = 0
    now = utc_now_iso()
    for s in sorted(ds.sources.values(), key=lambda s: s.source_id):
        local = SRC / s.raw_path if s.raw_path else None
        body = local.read_bytes() if local and local.exists() else client.get(s.url).body
        if sha256_bytes(body) == s.sha256:
            same += 1
        else:
            ex = extract_bytes(body, s.media_type, s.raw_path)
            if ex.text_sha256 != s.text_sha256:
                raise SystemExit(f"{s.source_id}: re-fetched text differs from the stored text; refusing (no partial version kept)")
            new_sha = sha256_bytes(body)
            s.extra = {**(s.extra or {}), "refetch": {"old_sha256": s.sha256, "old_byte_length": s.byte_length, "refetched_at": now,
                                                       "reason": "SEC now serves 4-7 extra bytes; extracted text verified identical (text_sha256 unchanged)"}}
            s.sha256, s.byte_length, s.retrieved_at = new_sha, len(body), now
            s.raw_path = f"raw/{new_sha[:2]}/{new_sha}"
            changed += 1
        p = OUT / s.raw_path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(body)
    ds.root = OUT
    save_dataset(ds)
    print(f"sources: {len(ds.sources)} | raw unchanged {same} | raw re-fetched with new hash {changed} (text identical for all)")


if __name__ == "__main__":
    main()
