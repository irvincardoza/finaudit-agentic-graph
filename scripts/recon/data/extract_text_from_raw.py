"""Write the plain-text file of every restored raw SEC file, the same way the dataset was built.

For each source whose raw file is on disk and whose `text_path` file is missing: run the dataset's extractor on the raw
bytes and write the result to `source.text_path` ONLY if its SHA-256 equals the recorded `source.text_sha256`. Anything
else is reported and nothing is written for it. Offline; changes no dataset record.

Run: PYTHONPATH=src python scripts/recon/data/extract_text_from_raw.py data/auditor_sourced_batch3
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))
from finaudit.recon.datasets.store import load_dataset  # noqa: E402
from finaudit.recon.extraction.text import extract_bytes  # noqa: E402


def main(ds_dir: str) -> None:
    ds = load_dataset(ROOT / ds_dir)
    ok, bad, skipped = 0, [], 0
    for s in sorted(ds.sources.values(), key=lambda s: s.source_id):
        if not (s.raw_path and s.text_path and s.text_sha256):
            continue
        raw, out = ds.root / s.raw_path, ds.root / s.text_path
        if out.exists() or not raw.exists():
            skipped += 1
            continue
        e = extract_bytes(raw.read_bytes(), s.media_type)
        if e.text_sha256 != s.text_sha256:
            bad.append((s.source_id, "extracted text differs from the recorded text_sha256"))
            continue
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(e.text, encoding="utf-8")
        ok += 1
    print(f"wrote {ok} text file(s); skipped {skipped} (text already there or raw missing); refused {len(bad)}")
    for sid, why in bad:
        print("  ", sid, why)


if __name__ == "__main__":
    main(sys.argv[1])
