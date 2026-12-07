"""Write one review folder per batch (AUDIT.md + review_packet.csv) from a built dataset.

    uv run python scripts/recon/archive/make_review_batches.py data/recon/batch_02 data/recon/curation/batch_02/review_batches.json --out review

Each batch folder gets AUDIT.md, audit_checks.json, review_packet.csv and review_packet.md (afb audit --review-sheet).
Decision columns stay blank; nothing is labelled here.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "src"))

from finaudit.recon.audit.report import write_audit  # noqa: E402


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("data")
    p.add_argument("batches")
    p.add_argument("--out", default="review")
    p.add_argument("--findings")
    a = p.parse_args(argv)
    batches = json.loads(Path(a.batches).read_text(encoding="utf-8"))["batches"]
    for name, case_ids in batches.items():
        paths = write_audit(a.data, a.findings, Path(a.out) / name, review_sheet=True, case_ids=case_ids)
        print(f"{name}: {len(case_ids)} cases -> {paths['csv']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
