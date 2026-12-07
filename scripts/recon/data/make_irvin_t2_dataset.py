"""Build data/recon/irvin_t2 (Irvin's 30 reviewed Task 2 passages, batches 1+2). LIVE SEC (cached).

Each filing and each SEC order / complaint / litigation release is downloaded through SECClient (declared
SEC_USER_AGENT, <=1 req/s, disk cache) and registered with SHA-256 + extracted text, the filing date
('filed YYYY-MM-DD' in the case description) and the accession number (from the EDGAR URL).

Model-visible input (Task2Input, paper Appendix D): the passage ONLY, verbatim from the filing (AGENTS.md rule 3).
It is stored as `input_source` evidence and verified against the filing text piece by piece. SEC quotes are
`label_support` evidence and are never model-visible.

Labels: proposed_label = the drafted proposal shown on the review page (annotation_origin = llm_proposed). Gold labels
come only from review import of Irvin's recorded decisions (reviewer + reviewed_at), written to
irvin-labelled-data/task2/review_import_irvin_t2.csv.

Run:  PYTHONPATH=src python scripts/recon/data/make_irvin_t2_dataset.py [--batches 1,2] [--out data/recon/irvin_t2]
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
from irvin_common import clean_input, filing_meta, kind_of, norm_sec_url, slug, verify_passage  # noqa: E402

from finaudit.recon.datasets.review import apply_reviews, import_reviews  # noqa: E402
from finaudit.recon.datasets.store import Dataset, save_dataset  # noqa: E402
from finaudit.recon.ingestion.store import register_document  # noqa: E402
from finaudit.recon.schemas import Case, Evidence, EvidenceRole, QuoteStatus, SourceKind, TaskExample  # noqa: E402
from finaudit.recon.sec.client import SECClient  # noqa: E402
from finaudit.recon.util import load_dotenv  # noqa: E402

SRC_DIR = ROOT / "irvin-labelled-data" / "task2"
SRCS = {1: SRC_DIR / "cases.jsonl", 2: SRC_DIR / "cases_batch2.jsonl"}
OK = (QuoteStatus.verified_exact, QuoteStatus.verified_normalized)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--batches", default="1,2")
    ap.add_argument("--out", default=str(ROOT / "data" / "recon" / "irvin_t2"))
    a = ap.parse_args()
    batches = [int(b) for b in a.batches.split(",")]
    out = Path(a.out)
    review_csv = SRC_DIR / f"review_import_{out.name}.csv"
    load_dotenv(".env")
    rows, spec_sha = [], {}
    for b in batches:
        p = SRCS[b]
        spec_sha[p.name] = hashlib.sha256(p.read_bytes()).hexdigest()
        rows += [dict(json.loads(line), _spec=p.name) for line in p.read_text(encoding="utf-8").splitlines() if line.strip()]
    assert len({r["case_id"] for r in rows}) == len(rows), "duplicate case_id"
    if out.exists():
        shutil.rmtree(out)
    ds = Dataset(root=out)
    client = SECClient(cache_dir=ROOT / ".cache" / "sec")
    review_rows, qreport = [], []
    print(f"LIVE SEC ACCESS: declared UA from SEC_USER_AGENT, <=1 req/s, cached. batches={batches} -> {out}")
    try:
        for r in rows:
            cid = f"case_irv_{slug(r['case_id'])}"
            ds.cases[cid] = Case(case_id=cid, issuer_name=r["company"], aaer_number=(r.get("aaer") or None), summary=r["filing"],
                                 provenance={"source": f"irvin-labelled-data/task2/{r['_spec']}", "card": r["card"], "spec_sha256": spec_sha[r["_spec"]]},
                                 extra={"filing_url": r["filing_url"], "sec_order_url": r.get("sec_order_url", ""), "peer_of": r.get("peer_of", ""),
                                        "batch": r.get("batch", 1)})
            docs = [("filing", r["filing_url"], kind_of(r["filing"], SourceKind.f10k), r["filing"])]
            if r.get("sec_order_url"):
                docs.append(("order", r["sec_order_url"], SourceKind.aaer, f"SEC enforcement document ({r.get('aaer') or 'no AAER number'})"))
            srcs = {}
            for key, url, kind, desc in docs:
                url = norm_sec_url(url)
                res = client.get(url)
                accn, cik, filed = filing_meta(url, desc) if key == "filing" else (None, None, None)
                src = register_document(ds, res.body, case_id=cid, kind=kind, url=url, retrieved_at=res.retrieved_at,
                                        retrieval_method="sec_client", media_type=res.content_type, filename=url.rsplit("/", 1)[-1],
                                        source_id=f"src_{cid}_{key}", accession_number=accn, document_date=filed)
                ds.sources[src.source_id] = src.model_copy(update={"extra": {"form_description": desc, "from_cache": res.from_cache, "cik": cik}})
                srcs[key] = ds.sources[src.source_id]
            ev_ids, dropped = [], []
            quotes = [("passage", "filing", EvidenceRole.input_source, r["passage"], "Task 2 passage (model-visible)")]
            for n, q in enumerate(r.get("sec_order_quotes") or []):
                quotes.append((f"order{n}", "order", EvidenceRole.label_support, q, "SEC enforcement document"))
            for key, dkey, role, quote, note in quotes:
                src = srcs[dkey]
                text = ds.text_of(src) or ""
                pieces = verify_passage(text, quote)
                for n, (part, status, s0, s1, how) in enumerate(pieces):
                    pkey = key if len(pieces) == 1 else f"{key}_{n + 1}"
                    qreport.append((cid, pkey, status.value))
                    if status not in OK and role != EvidenceRole.input_source:
                        dropped.append({"key": pkey, "doc": dkey, "quote": part})
                        continue
                    eid = f"ev_{cid}_{pkey}"
                    ds.evidence[eid] = Evidence(evidence_id=eid, case_id=cid, source_id=src.source_id, role=role, quote=part,
                                                char_start=s0, char_end=s1, text_sha256=src.text_sha256, quote_status=status,
                                                note=note + ("" if len(pieces) == 1 else f" (part {n + 1} of {len(pieces)})") + f"; match={how}")
                    ev_ids.append(eid)
            proposed = r["proposed_label"] == "misleading"
            ex = TaskExample(
                example_id=f"ex_{cid}_t2", case_id=cid, task="task2",
                inputs={"passage": clean_input(r["passage"])},
                proposed_label=proposed, proposed_explanation=r.get("analyst_reasoning"), annotation_origin="llm_proposed",
                evidence_ids=ev_ids,
                provenance={"spec": f"irvin-labelled-data/task2/{r['_spec']}", "spec_sha256": spec_sha[r["_spec"]],
                            "input_assembly": "passage = verbatim filing text (pieces joined with '…' verified one by one); nothing else is model-visible"},
                extra={"card": r["card"], "batch": r.get("batch", 1), "filing": r["filing"], "peer_of": r.get("peer_of", ""),
                       "label_source": r.get("label_source", ""), "evidence_strength": r.get("evidence_strength", ""),
                       "verification": r.get("verification", ""), "take_visible_before_deciding": r.get("take_visible_before_deciding", True),
                       "label_support_quotes_not_found_in_extracted_text": dropped})
            ds.examples[ex.example_id] = ex
            gold = r["label"] == "misleading"
            review_rows.append({"example_id": ex.example_id, "decision": "accept" if gold == proposed else "revise",
                                "label_override": "" if gold == proposed else str(gold).lower(), "explanation_override": "",
                                "reviewer": r["reviewer"], "reviewed_at": r["reviewed_at"], "notes": f"card {r['card']}"})
            print(f"  {r['card']:>4} {r['company'][:34]:34} quotes: " + ", ".join(f"{k}={st}" for c, k, st in qreport if c == cid))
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
    bad_input = [q for q in bad if q[1].startswith("passage")]
    if bad_input:
        print("WARNING: passages NOT verified (validation excludes these examples):", bad_input)
    print(f"wrote {len(ds.cases)} cases, {len(ds.sources)} sources, {len(ds.evidence)} evidence, {len(ds.examples)} examples; "
          f"imported {len(new)} reviews. quotes not verified: {len(bad)} {bad}")


if __name__ == "__main__":
    main()
