"""Step B of docs/recon/CONTROL_COLLECTION_PLAN.md: download EXACTLY the 12 approved 10-K main documents (SEC etiquette: declared SEC_USER_AGENT, <=1 req/s,
cached, bounded retries, stops on repeated denials) into data/staging/control_candidates/ and write a hash manifest. Run only after approval:
PYTHONPATH=src uv run --no-sync python scripts/recon/fetch_control_filings.py"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from finaudit.recon.sec.client import SECClient  # noqa: E402
from finaudit.recon.util import load_dotenv  # noqa: E402

load_dotenv(ROOT / ".env")  # sets variable NAMES only; values are never printed

APPROVED = [  # (cik, accession, document, filed)
    ("0000084839", "0001552781-14-000153", "e00043_rol-10k.htm", "2014-02-26"), ("0000084839", "0001552781-15-000273", "e00088-rol_10k.htm", "2015-02-25"),
    ("0000063276", "0001193125-14-069306", "d620872d10k.htm", "2014-02-26"), ("0000063276", "0001193125-15-062193", "d813832d10k.htm", "2015-02-25"),
    ("0000902791", "0001564590-17-003697", "bbsi-10k_20161231.htm", "2017-03-08"), ("0000902791", "0001564590-18-004568", "bbsi-10k_20171231.htm", "2018-03-06"),
    ("0001131554", "0001047469-12-001638", "a2207384z10-k.htm", "2012-02-28"), ("0001131554", "0001047469-13-001391", "a2213010z10-k.htm", "2013-02-21"),
    ("0001227654", "0001140361-14-009227", "form10k.htm", "2014-02-24"), ("0001227654", "0001140361-15-008475", "form10k.htm", "2015-02-23"),
    ("0001637459", "0001637459-21-000009", "khc-20201226.htm", "2021-02-17"), ("0001637459", "0001637459-22-000018", "khc-20211225.htm", "2022-02-17"),
]
out = ROOT / "data" / "staging" / "control_candidates"
out.mkdir(parents=True, exist_ok=True)
client = SECClient(cache_dir=ROOT / "data" / "staging" / "sec_cache")
manifest = []
for cik, acc, doc, filed in APPROVED:
    r = client.fetch_filing_document(cik, acc, doc)
    path = out / f"{cik}_{acc}_{doc}"
    path.write_bytes(r.body)
    manifest.append({"cik": cik, "accession": acc, "document": doc, "filed": filed, "url": r.url, "status": r.status, "bytes": len(r.body),
                     "sha256": r.sha256, "retrieved_at": r.retrieved_at, "from_cache": r.from_cache, "path": str(path.relative_to(ROOT))})
    print(f"{cik} {filed} {doc}: HTTP {r.status}, {len(r.body):,} bytes, cache={r.from_cache}")
(out / "MANIFEST.json").write_text(json.dumps({"approved_step": "B", "files": manifest, "total_bytes": sum(m["bytes"] for m in manifest)}, indent=2))
print("total bytes", sum(m["bytes"] for m in manifest))
