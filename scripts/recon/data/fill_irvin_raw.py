"""Fill the git-ignored raw/ files of an existing irvin_* dataset from SEC (through SECClient: declared UA, rate limit, cache).

Every downloaded file must match the sha256 already recorded in sources.jsonl; on any mismatch it stops and writes nothing
for that source. Nothing else in the dataset is changed.
Run: PYTHONPATH=src uv run --no-sync python scripts/recon/data/fill_irvin_raw.py data/recon/irvin_t1_v2_refetch
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))
from finaudit.recon.datasets.store import load_dataset  # noqa: E402
from finaudit.recon.sec.client import SECClient  # noqa: E402
from finaudit.recon.util import load_dotenv, sha256_bytes  # noqa: E402


def main(path: str) -> int:
    load_dotenv(ROOT / ".env")
    d = Path(path)
    ds = load_dataset(d)
    client = SECClient(cache_dir=ROOT / "data" / "staging" / "sec_cache")
    have = fetched = 0
    for s in sorted(ds.sources.values(), key=lambda s: s.source_id):
        if not s.raw_path:
            continue
        p = d / s.raw_path
        if p.is_file() and sha256_bytes(p.read_bytes()) == s.sha256:
            have += 1
            continue
        if not s.url:
            print(f"{s.source_id}: no URL recorded; cannot fetch")
            return 1
        body = client.get(s.url).body
        if sha256_bytes(body) != s.sha256:
            print(f"{s.source_id}: downloaded bytes do not match the recorded sha256; stopping (nothing written for it)")
            return 1
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(body)
        fetched += 1
    print(f"raw files: {have} already present, {fetched} downloaded and verified")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "data/recon/irvin_t1_v2_refetch"))
