"""Build Irvin's Task 1 datasets: data/recon/irvin_t1 (batch 1, 22 cases) or irvin_t1_v2 (batches 1+2, 32). LIVE SEC (cached).

  --batches 1      -> data/recon/irvin_t1     (frozen: the irvin_t1 runs were made on this)
  --batches 1,2    -> data/recon/irvin_t1_v2  (default)
Sources record the filing date ('filed YYYY-MM-DD' in the case description) and the accession number (from the
EDGAR URL): the document-grounded track uses them to stay strictly on the original filing.

Every original filing, restated filing and SEC order / restatement 8-K is downloaded through the repo's SECClient
(declared SEC_USER_AGENT from .env, <=1 req/s, disk cache) and registered with SHA-256 + extracted text. The
management quote is stored as `input_source` evidence and verified against the extracted text; restated and SEC-order
quotes are stored as `label_support` evidence.

Model-visible input per example (Task1Input, paper Appendix D):
  * management_attribution: the verbatim sentence(s) from the ORIGINAL filing (cases.jsonl: original_quote)
  * reported_financials / restated_financials: the explained line, as stated in the original vs the restated
    filing (FINANCIALS below; every number comes from the quotes / restatement tables recorded in cases.jsonl)
Nothing from the SEC order or the restatement 8-K is model-visible.

Labels: proposed_label is the drafted proposal shown on the review page (annotation_origin = llm_proposed).
Gold labels are NOT written here; they come from `afb review-import` of review_import.csv (Irvin's decisions).

Run (needs SEC access; e.g. on the Mac):  PYTHONPATH=src python scripts/recon/data/make_irvin_t1_dataset.py
Then it imports Irvin's decisions (afb review-import) and writes the run plans (scripts/recon/experiments/make_irvin_t1_matrix.py).
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts" / "recon" / "data"))
from irvin_common import clean_input, filing_meta, kind_of, norm_sec_url, quote_parts, slug  # noqa: E402
from finaudit.recon.datasets.review import apply_reviews, import_reviews  # noqa: E402
from finaudit.recon.datasets.store import Dataset, save_dataset  # noqa: E402
from finaudit.recon.extraction.quotes import verify_quote  # noqa: E402
from finaudit.recon.ingestion.store import register_document  # noqa: E402
from finaudit.recon.schemas import Case, Evidence, EvidenceRole, QuoteStatus, SourceKind, TaskExample  # noqa: E402
from finaudit.recon.sec.client import SECClient  # noqa: E402
from finaudit.recon.util import load_dotenv  # noqa: E402

SRC_DIR = ROOT / "irvin-labelled-data" / "task1"
SRCS = {1: SRC_DIR / "cases.jsonl", 2: SRC_DIR / "cases_batch2.jsonl"}
OUT_BY_BATCHES = {(1,): ROOT / "data" / "recon" / "irvin_t1", (1, 2): ROOT / "data" / "recon" / "irvin_t1_v2"}
REVIEW_CSV = SRC_DIR / "review_import.csv"  # batch 1 (irvin_t1); other selections write review_import_<dataset>.csv

# (reported, restated) for the explained line. Keys carry unit + period (guideline T1-R5).
FINANCIALS: dict[str, tuple[dict, dict]] = {
    "AAER-3806": ({"effective_tax_rate_pct": {"FY2008": 14.8, "FY2009": 6.5}},
                  {"effective_tax_rate_pct": {"FY2008": 22.4, "FY2009": 30.8}}),
    "AAER-4283": ({"other_income_expense_net_usd_millions_(income_negative)": {"FY2017": 19, "FY2018": -139}},
                  {"other_income_expense_net_usd_millions_(income_negative)": {"FY2017": 133, "FY2018": -78}}),
    "AAER-4247": ({"revenue_usd": {"FY2017": 13547507, "FY2018": 32435736}},
                  {"revenue_usd": {"FY2017": 13547507, "FY2018": 20257605}}),
    "AAER-4510": ({"revenue_usd": {"FY2017": 81283148, "FY2018": 83929270}, "gross_profit_usd": {"FY2017": 18645916, "FY2018": 18164263}},
                  {"revenue_usd": {"FY2018": 70366016}, "gross_profit_usd": {"FY2018": 4210030}}),
    "AAER-4264": ({"total_revenue_usd_thousands": {"H1_2017": 38660, "H1_2018": 46192},
                   "licenses_and_royalties_revenue_usd_thousands": {"H1_2018": 18324}},
                  {"total_revenue_usd_thousands": {"H1_2018": 32918},
                   "licenses_and_royalties_revenue_usd_thousands": {"H1_2018": 7442}}),
    "AAER-4091": ({"revenues_usd_thousands": {"FY2013": 286860, "FY2014": 329151}},
                  {"revenues_usd_thousands": {"FY2014": 304275}}),
    "AAER-4169": ({"net_sales_usd_thousands": {"FY2014": 347995, "FY2015": 389446}},
                  {"net_sales_usd_thousands": {"FY2015": 362387}}),
    "AAER-3932": ({"revenue_usd_millions": {"FY2010": 121.9, "FY2011": 157.3}, "ultracapacitor_revenue_usd_millions": {"FY2010": 68.5, "FY2011": 97.0}},
                  {"revenue_usd_millions": {"FY2010": 121.9, "FY2011": 147.2}, "ultracapacitor_revenue_usd_millions": {"FY2010": 68.5, "FY2011": 86.8}}),
    "AAER-3527": ({"gross_margin_pct": {"FY2010": 23.7, "FY2011": 26.0}},
                  {"gross_margin_pct": {"FY2010": 21.2, "FY2011": 22.4}}),
    "AAER-4161": ({"net_sales_usd_thousands": {"FY2015": 1991155}, "income_from_operations_usd_thousands": {"FY2015": 146746}},
                  {"net_sales_usd_thousands": {"FY2015": 1954353}, "income_from_operations_usd_thousands": {"FY2015": 132646}}),
    "AAER-4452": ({"fuel_delivered_revenue_usd_thousands": {"FY2018": 22469, "FY2019": 29099},
                   "fuel_delivered_cost_of_revenue_usd_thousands": {"FY2018": 27712, "FY2019": 36357}},
                  {"fuel_delivered_revenue_usd_thousands": {"FY2018": 22469, "FY2019": 29099},
                   "fuel_delivered_cost_of_revenue_usd_thousands": {"FY2018": 36037, "FY2019": 45247}}),
    "AAER-3600": ({"net_loss_usd_millions": {"FY2009": 145.5}}, {"net_loss_usd_millions": {"FY2009": 201.5}}),
    "AAER-3593-ctrl": ({"domestic_capital_dredging_revenue_usd_millions": {"Q3_2011": 39.8, "Q3_2012": 45.5}},
                       {"domestic_capital_dredging_revenue_usd_millions": {"Q3_2011": 39.8, "Q3_2012": 45.5}}),
    "AAER-4330-ctrl": ({"energy_segment_revenue_increase_usd_millions": {"FY2017": 817.7}},
                       {"energy_segment_revenue_increase_usd_millions": {"FY2017": 819.0}}),
    "AAER-4417-ctrl": ({"total_revenue_usd_thousands": {"FY2016": 77408, "FY2017": 104093}},
                       {"total_revenue_usd_thousands": {"FY2016": 77572, "FY2017": 101436}}),
    "X-DKNG": ({"revenue_usd_millions": {"FY2019": 323.4, "FY2020": 614.5}}, {"revenue_usd_millions": {"FY2019": 323.4, "FY2020": 614.5}}),
    "X-TWNK": ({"net_revenue_increase_usd_millions": {"FY2020": 108.9}}, {"net_revenue_increase_usd_millions": {"FY2020": 108.9}}),
    "X-BBCP": ({"uk_operations_revenue_usd_millions": {"FY2019": 49.2, "FY2020": 39.1}}, {"uk_operations_revenue_usd_millions": {"FY2019": 49.2, "FY2020": 39.1}}),
    "X-HTCO": ({"fiber_and_data_revenue_increase_usd": {"FY2011": 464000}}, {"fiber_and_data_revenue_increase_usd": {"FY2011": 464000}}),
    "X-LFUS": ({"net_sales_usd_millions": {"Q1_2012": 160.6, "Q1_2013": 170.9}}, {"net_sales_usd_millions": {"Q1_2012": 160.6, "Q1_2013": 170.9}}),
    "X-ALSK": ({"consumer_revenue_usd_millions": {"Q3_2012": 9.7, "Q3_2013": 10.3}}, {"consumer_revenue_usd_millions": {"Q3_2012": 9.7, "Q3_2013": 10.3}}),
    "X-CABO": ({"revenues_change_usd_millions": {"FY2023": -28.0}}, {"revenues_change_usd_millions": {"FY2023": -28.0}}),
    # ---- batch 2 (cases_batch2.jsonl). Only numbers stated in the verified original_quote / restated_evidence /
    # restatement-note quotes; nothing derived except where the key says so (e.g. an adjustment the filing states).
    "T1-RRTS": ({"operating_income_usd_millions": {"FY2014": 95.7, "FY2015": 96.7}},
                {"operating_income_usd_millions": {"FY2014": 66.3, "FY2015": 62.4}}),
    "T1-MED": ({"effective_tax_rate_pct": {"FY2008": 30.8}, "income_tax_expense_usd_millions": {"FY2008": 2.415}},
               {"effective_tax_rate_pct": {"FY2008": 38.4}, "income_tax_expense_usd_millions_(as_stated_rounded)": {"FY2008": 3}}),
    "T1-SNCR": ({"net_revenues_usd_millions": {"FY2016": 476.8}, "net_revenues_increase_usd_millions": {"FY2016": 48.6}},
                {"net_revenues_usd_millions": {"FY2016": 426.3}, "net_revenues_increase_usd_millions": {"FY2016": 53.7}}),
    "T1-MDXG": ({"revenue_usd_millions": {"FY2015": 187.3, "FY2016": 245.0}},
                {"revenue_usd_millions": {"FY2016": 221.7}}),
    "T1-OSIR": ({"product_revenue_usd_millions": {"FY2014": 59.9}},
                {"product_revenue_restatement_adjustment_usd_millions": {"FY2014": -9.0},
                 "ovation_revenue_change_pct": {"FY2014_vs_FY2013": -25.9}}),
    "T1-ALTV": ({"operating_revenues_usd_millions": {"FY2011": 25.9, "FY2012": 27.9}},
                {"operating_revenues_usd_millions": {"FY2011": 25.9, "FY2012": 27.9}}),
    "T1-FUN": ({"net_revenues_usd_millions": {"FY2011": 1028.5, "FY2012": 1068.5}},
               {"net_revenues_usd_millions": {"FY2011": 1028.5, "FY2012": 1068.5}}),
    "T1-PZZA": ({"consolidated_revenues_usd_billions": {"FY2010": 1.13, "FY2011": 1.22}},
                {"consolidated_revenues_usd_billions": {"FY2010": 1.13, "FY2011": 1.22}}),
    "T1-PDM": ({"rental_income_change_usd_millions": {"FY2016": -9.0}}, {"rental_income_change_usd_millions": {"FY2016": -9.0}}),
    "T1-EDR": ({"same_community_revenue_per_available_bed_usd": {"FY2011": 439, "FY2012": 456}},
               {"same_community_revenue_per_available_bed_usd": {"FY2011": 439, "FY2012": 456}}),
}

# Quotes copied from browser text that contain a page break or our own joins are verified piece by piece.
MANUAL_SPLITS = {
    "AAER-4452": ["Gross margin declined to (24.9%) during the year ended December 31, 2019 compared to (23.3%) during the year ended December 31, 2018 primarily due to an increase",
                  "in fuel costs and depreciation on tanks and related fuel equipment due to investments made to improve fuel system efficiency, partially offset by a decrease in provision for common stock warrants."],
}


def is_table_summary(q: str) -> bool:
    return " · " in q  # our own summary of a restatement table row: kept as a note, not as a quote


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--batches", default="1,2", help="comma-separated batch numbers (1 = cases.jsonl, 2 = cases_batch2.jsonl)")
    ap.add_argument("--out", default=None, help="output dataset dir (default: irvin_t1 for batch 1 alone, irvin_t1_v2 otherwise)")
    a = ap.parse_args()
    batches = [int(b) for b in a.batches.split(",")]
    out = Path(a.out) if a.out else OUT_BY_BATCHES.get(tuple(batches), ROOT / "data" / "recon" / f"irvin_t1_b{'_'.join(map(str, batches))}")
    review_csv = REVIEW_CSV if batches == [1] else SRC_DIR / f"review_import_{out.name}.csv"
    load_dotenv(".env")
    rows, spec_sha = [], {}
    for b in batches:
        p = SRCS[b]
        spec_sha[p.name] = hashlib.sha256(p.read_bytes()).hexdigest()
        rows += [dict(json.loads(line), _spec=p.name) for line in p.read_text(encoding="utf-8").splitlines() if line.strip()]
    missing = [r["case_id"] for r in rows if r["case_id"] not in FINANCIALS]
    assert not missing and len({r["case_id"] for r in rows}) == len(rows), ("FINANCIALS missing or duplicate case_id", missing)
    if out.exists():
        shutil.rmtree(out)
    ds = Dataset(root=out)
    client = SECClient(cache_dir=ROOT / ".cache" / "sec")
    review_rows, qreport = [], []
    print(f"LIVE SEC ACCESS: declared UA from SEC_USER_AGENT, <=1 req/s, cached. batches={batches} -> {out}")
    try:
        for r in rows:
            cid = f"case_irv_{slug(r['case_id'])}"
            third_url = r.get("sec_order_url") or r.get("restatement_8k_url") or r.get("restatement_doc_url") or ""
            ds.cases[cid] = Case(case_id=cid, issuer_name=r["company"], aaer_number=r["aaer"] or None, summary=r["explained_line"],
                                 provenance={"source": f"irvin-labelled-data/task1/{r['_spec']}", "card": r["card"], "spec_sha256": spec_sha[r["_spec"]]},
                                 extra={"source_type": r["source_type"], "original_url": r["original_url"], "restated_url": r["restated_url"],
                                        "sec_order_url": r.get("sec_order_url", ""), "restatement_8k_url": r.get("restatement_8k_url", ""),
                                        "restatement_doc_url": r.get("restatement_doc_url", ""), "batch": r.get("batch", 1)})
            docs = [("orig", r["original_url"], kind_of(r["original_filing"], SourceKind.f10k), r["original_filing"]),
                    ("rest", r["restated_url"], kind_of(r["restated_filing"], SourceKind.f10k), r["restated_filing"])]
            if r.get("sec_order_url"):
                docs.append(("order", r["sec_order_url"], SourceKind.aaer, f"SEC order {r['aaer']}"))
            elif r.get("restatement_8k_url"):
                docs.append(("8k", r["restatement_8k_url"], SourceKind.f8k, "Item 4.02 restatement 8-K"))
            elif third_url and norm_sec_url(third_url) != norm_sec_url(r["restated_url"]):
                docs.append(("note", third_url, SourceKind.other, "restatement note"))
            srcs = {}
            for key, url, kind, desc in docs:
                url = norm_sec_url(url)
                res = client.get(url)
                accn, _cik, filed = filing_meta(url, desc) if kind != SourceKind.aaer else (None, None, None)
                src = register_document(ds, res.body, case_id=cid, kind=kind, url=url, retrieved_at=res.retrieved_at,
                                        retrieval_method="sec_client", media_type=res.content_type, filename=url.rsplit("/", 1)[-1],
                                        source_id=f"src_{cid}_{key}", accession_number=accn, document_date=filed)
                ds.sources[src.source_id] = src.model_copy(update={"extra": {"form_description": desc, "from_cache": res.from_cache, "cik": _cik}})
                srcs[key] = ds.sources[src.source_id]
            srcs.setdefault("note", srcs["rest"])  # restatement note inside the restated filing itself
            ev_ids, dropped = [], []
            quotes = [("mgmt", "orig", EvidenceRole.input_source, r["original_quote"], "management explanation (model-visible)")]
            if not is_table_summary(r["restated_evidence"]) and r["restated_evidence"].replace("…", "").strip() not in r["original_quote"]:
                quotes.append(("rest", "rest", EvidenceRole.label_support, r["restated_evidence"], "restated filing"))
            for n, q in enumerate(r.get("sec_order_quotes") or []):
                quotes.append((f"order{n}", "order", EvidenceRole.label_support, q, "SEC order"))
            if r.get("restatement_reason_quote"):
                quotes.append(("reason", "8k" if "8k" in srcs else "note", EvidenceRole.label_support, r["restatement_reason_quote"], "restatement reason"))
            for key, dkey, role, quote, note in quotes:
                src = srcs[dkey]
                text = ds.text_of(src) or ""
                parts = quote_parts(quote, MANUAL_SPLITS.get(r["case_id"]))
                for n, part in enumerate(parts):
                    status, a, b = verify_quote(text, part)
                    pkey = key if len(parts) == 1 else f"{key}_{n + 1}"
                    eid = f"ev_{cid}_{pkey}"
                    qreport.append((cid, pkey, status.value))
                    if status not in (QuoteStatus.verified_exact, QuoteStatus.verified_normalized) and role != EvidenceRole.input_source:
                        dropped.append({"key": pkey, "doc": dkey, "quote": part})  # kept out of the dataset; listed for the record
                        continue
                    ds.evidence[eid] = Evidence(evidence_id=eid, case_id=cid, source_id=src.source_id, role=role, quote=part,
                                                char_start=a, char_end=b, text_sha256=src.text_sha256, quote_status=status,
                                                note=note + ("" if len(parts) == 1 else f" (part {n + 1} of {len(parts)})"))
                    ev_ids.append(eid)
            rep, rest = FINANCIALS[r["case_id"]]
            proposed = r["proposed_label"] == "holds_up"  # attribution_correct
            ex = TaskExample(
                example_id=f"ex_{cid}_t1", case_id=cid, task="task1",
                inputs={"management_attribution": clean_input(r["original_quote"]), "reported_financials": rep, "restated_financials": rest},
                proposed_label=proposed, proposed_explanation=r["analyst_reasoning"], annotation_origin="llm_proposed",
                evidence_ids=ev_ids,
                provenance={"spec": f"irvin-labelled-data/task1/{r['_spec']}", "spec_sha256": spec_sha[r["_spec"]],
                            "input_assembly": "management_attribution = verbatim original-filing quote; financials transcribed from the verified quotes/restatement tables in the spec"},
                extra={"card": r["card"], "batch": r.get("batch", 1), "boundary": r.get("boundary", ""), "source_type": r["source_type"],
                       "input_sufficiency_note": r["reviewer_note"], "caveat": r.get("caveat", ""), "numbers_unchanged": rep == rest,
                       "take_visible_before_deciding": r.get("take_visible_before_deciding", True),
                       "restated_table_note": r["restated_evidence"] if is_table_summary(r["restated_evidence"]) else "",
                       "label_support_quotes_not_found_in_extracted_text": dropped})
            ds.examples[ex.example_id] = ex
            gold = r["label"] == "holds_up"
            review_rows.append({"example_id": ex.example_id, "decision": "accept" if gold == proposed else "revise",
                                "label_override": "" if gold == proposed else str(gold).lower(), "explanation_override": "",
                                "reviewer": r["reviewer"], "reviewed_at": r["reviewed_at"],
                                "notes": ((r["reviewer_note"] or "") + " | card " + r["card"]).strip(" |")})
            print(f"  {r['card']:>4} {r['company'][:34]:34} sources ok; quotes: " + ", ".join(f"{k}={st}" for c, k, st in qreport if c == cid))
    finally:
        client.close()
    save_dataset(ds)
    with open(review_csv, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(review_rows[0]))
        w.writeheader()
        w.writerows(review_rows)
    new, errs = import_reviews(ds, review_csv)
    if errs:
        raise SystemExit("review import errors:\n" + "\n".join(errs))
    apply_reviews(ds, new)
    save_dataset(ds)
    bad = [q for q in qreport if q[2] not in ("verified_exact", "verified_normalized")]
    bad_input = [q for q in bad if q[1].startswith("mgmt")]
    if bad_input:
        print("WARNING: management quotes NOT verified (these examples will be excluded by validation):", bad_input)
    print(f"wrote {len(ds.cases)} cases, {len(ds.sources)} sources, {len(ds.evidence)} evidence, {len(ds.examples)} examples; "
          f"imported {len(new)} reviews (Irvin). quotes not verified: {len(bad)} {bad}")


if __name__ == "__main__":
    main()
