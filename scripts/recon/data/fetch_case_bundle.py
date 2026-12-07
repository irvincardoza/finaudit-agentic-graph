"""Download what is needed to TRIAGE candidate cases before writing a curation spec (LIVE SEC, no LLM).

For each selected AAER from `afb collect discover` output it saves, under --out:
  orders/<AAER>.txt        text of the SEC order / litigation release (extracted, not summarised)
  filings/<CIK>.json       the issuer's 10-K, 10-K/A, 10-Q, 10-Q/A and Item 4.02 8-K filings (date, accession, primary doc)
  index.json               one row per case: AAER, date, url, respondent, CIK (and how it was found), counts, errors

Nothing here is evidence or a label: it is the reading material for choosing periods and filings.
CIKs come from discovery (Item 4.02 match) or from SEC's company_tickers.json by normalised name
(current registrants only; unresolved CIKs are left empty for a person to fill in).

    uv run python scripts/recon/data/fetch_case_bundle.py data/recon/curation/candidates/discovery.json \
        --out data/recon/curation/batch_02 --aaers @data/recon/curation/batch_02/selection.txt   (one AAER per line)
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "src"))

from finaudit.recon.collection.discovery import normalize_name  # noqa: E402
from finaudit.recon.extraction.text import extract_bytes  # noqa: E402
from finaudit.recon.sec.client import SECClient  # noqa: E402
from finaudit.recon.util import atomic_write_text, load_dotenv  # noqa: E402

FORMS = {"10-K", "10-K/A", "10-Q", "10-Q/A", "8-K", "20-F", "20-F/A"}


def ticker_index(client: SECClient) -> dict[str, str]:
    data = client.get_json("https://www.sec.gov/files/company_tickers.json")
    return {normalize_name(v["title"]): str(v["cik_str"]) for v in data.values()}


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, fromfile_prefix_chars="@")
    p.add_argument("discovery")
    p.add_argument("--aaers", nargs="+", required=True)
    p.add_argument("--cik", nargs="*", default=[], help="manual overrides AAER-NNNN=CIK")
    p.add_argument("--out", required=True)
    p.add_argument("--cache", default=".cache/sec")
    a = p.parse_args(argv)

    load_dotenv(".env")
    cands = json.loads(Path(a.discovery).read_text(encoding="utf-8"))["candidates"]
    by_aaer = {}
    for c in cands:
        for x in c.get("aaers", []):
            by_aaer.setdefault(x["aaer"], (c, x))
    manual = dict(kv.split("=", 1) for kv in a.cik)
    out = Path(a.out)
    (out / "orders").mkdir(parents=True, exist_ok=True)
    (out / "filings").mkdir(parents=True, exist_ok=True)
    client = SECClient(cache_dir=a.cache)
    tickers = None
    rows = []
    try:
        for aaer in a.aaers:
            if aaer not in by_aaer:
                rows.append({"aaer": aaer, "error": "not in discovery file"})
                continue
            cand, x = by_aaer[aaer]
            row = {"aaer": aaer, "date": x["date"], "url": x["url"], "respondent": x.get("respondent") or cand.get("name"),
                   "has_restatement_8k": cand.get("has_restatement", False), "cik": None, "cik_source": None}
            try:
                body = client.get(x["url"]).body
                text = extract_bytes(body, None, x["url"].rsplit("/", 1)[-1]).text
                atomic_write_text(out / "orders" / f"{aaer}.txt", text)
                row["order_chars"] = len(text)
            except Exception as exc:  # keep going; record the failure
                row["order_error"] = f"{type(exc).__name__}: {exc}"
            if aaer in manual:
                row["cik"], row["cik_source"] = manual[aaer], "manual"
            elif cand.get("cik"):
                row["cik"], row["cik_source"] = str(cand["cik"]), "discovery (Item 4.02 filer)"
            else:
                if tickers is None:
                    try:
                        tickers = ticker_index(client)
                    except Exception as exc:
                        tickers = {}
                        row["cik_error"] = f"company_tickers.json: {exc}"
                name = normalize_name((row["respondent"] or "").split(" and ")[0].split(",")[0])
                if name in tickers:
                    row["cik"], row["cik_source"] = tickers[name], f"company_tickers.json name match '{name}' (verify)"
            if row["cik"]:
                try:
                    sub = client.get_submissions(row["cik"])
                    keep = [{k: f.get(k) for k in ("form", "filingDate", "reportDate", "accessionNumber", "primaryDocument", "items")}
                            for f in sub["filings"] if f.get("form") in FORMS
                            and (f.get("form") != "8-K" or "4.02" in str(f.get("items") or ""))]
                    keep.sort(key=lambda f: f.get("filingDate") or "")
                    atomic_write_text(out / "filings" / f"{row['cik']}.json",
                                      json.dumps({"cik": row["cik"], "name": sub.get("name"), "filings": keep}, indent=1))
                    row["edgar_name"], row["n_filings"] = sub.get("name"), len(keep)
                except Exception as exc:
                    row["filings_error"] = f"{type(exc).__name__}: {exc}"
            rows.append(row)
            print(aaer, row.get("edgar_name") or row["respondent"], "| cik", row["cik"], "| order chars", row.get("order_chars"),
                  "| filings", row.get("n_filings"), *(f"| {k}: {row[k]}" for k in row if k.endswith("error")))
    finally:
        client.close()
    atomic_write_text(out / "index.json", json.dumps({"status": "TRIAGE MATERIAL ONLY: not evidence, not labels", "cases": rows},
                                                     indent=1, ensure_ascii=False))
    print(f"wrote {out}/index.json ({len(rows)} cases)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
