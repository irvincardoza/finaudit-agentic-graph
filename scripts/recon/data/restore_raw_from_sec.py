"""Restore git-ignored raw SEC files of an existing dataset version, byte-for-byte, from their recorded URLs.

For every source whose raw file is missing: fetch `source.url` with the project's SEC client (declared SEC_USER_AGENT,
<=1 request/second, cache, bounded retries, stops on repeated denials), and write it to `source.raw_path` ONLY if its
SHA-256 equals the recorded `source.sha256`. Mismatches are reported and nothing is written for them. No dataset record
is changed. LIVE SEC access: run only after approval.

Run: PYTHONPATH=src uv run --no-sync python scripts/recon/data/restore_raw_from_sec.py data/recon/irvin_t1_v2
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))
from finaudit.recon.datasets.store import load_dataset  # noqa: E402
from finaudit.recon.sec.client import SECClient  # noqa: E402
from finaudit.recon.util import load_dotenv, sha256_bytes  # noqa: E402


def main(ds_dir: str) -> None:
    load_dotenv(ROOT / ".env")
    ds = load_dataset(ROOT / ds_dir)
    todo = [s for s in ds.sources.values() if s.raw_path and not (ds.root / s.raw_path).exists()]
    print(f"{len(todo)} raw file(s) missing in {ds_dir}")
    client = SECClient(cache_dir=ROOT / "data" / "staging" / "sec_cache")
    ok, bad = 0, []
    for s in sorted(todo, key=lambda s: s.source_id):
        if not s.url:
            bad.append((s.source_id, "no url recorded"))
            continue
        r = client.get(s.url)
        if sha256_bytes(r.body) != s.sha256:
            bad.append((s.source_id, f"sha256 mismatch (HTTP {r.status}, {len(r.body)} bytes)"))
            continue
        p = ds.root / s.raw_path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(r.body)
        ok += 1
    print(f"restored {ok}/{len(todo)}; not restored: {len(bad)}")
    for sid, why in bad:
        print("  ", sid, why)


if __name__ == "__main__":
    main(sys.argv[1])
