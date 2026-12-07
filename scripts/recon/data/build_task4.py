"""Build data/recon/task4_v1: Task 4 (misstatement localization) examples with deterministic gold CANDIDATES.

LIVE SEC (cached, free): SEC submissions + filing documents through SECClient (declared SEC_USER_AGENT, <=1 req/s, disk
cache, bounded retries). No LLM is used anywhere.

For every Task 3 case in dev50 (BA-reviewed, preferred) and batch_02 that has a CIK:
  1. candidate corrective filings = 10-K/A, 10-Q/A, 10-K, 10-KT filed in [AAER date - 6 years, AAER date + 1 year]
     (amendments first, then annual reports by date; at most MAX_DOCS per case);
  2. the first filing whose text holds restatement tables (task4/restatement.py) is the corrective source;
  3. proposed_label = the compact account set (>= 5% of the case's total adjustment), one direction per account;
     every proposed account carries up to 5 verbatim table rows as label_support evidence (offsets verified);
  4. no table found: the case is kept with an EMPTY label only if its human-reviewed Task 3 gold is
     NARRATIVE_DISTORTION; otherwise it is excluded and listed with the reason.
All examples start UNREVIEWED (annotation_origin = deterministic). They become gold only through `afb review-import`
(the reviewer prunes accounts unrelated to the enforcement finding). Writes docs/recon/reports/collection/task4_v1/collection_report.md.

Run:  PYTHONPATH=src python scripts/recon/data/build_task4.py [--max-cases N] [--out data/recon/task4_v1]
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import urllib.parse
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))
from finaudit.recon.datasets.store import Dataset, load_dataset, save_dataset  # noqa: E402
from finaudit.recon.ingestion.store import register_document  # noqa: E402
from finaudit.recon.schemas import (Evidence, EvidenceRole, QuoteStatus, ReviewStatus, SourceKind,  # noqa: E402
                              TaskExample)
from finaudit.recon.sec.client import SECClient, SECRequestFailed, filing_document_url  # noqa: E402
from finaudit.recon.task4.restatement import affected_accounts, find_tables  # noqa: E402
from finaudit.recon.task4.scoring import keyword_baseline  # noqa: E402
from finaudit.recon.util import load_dotenv, make_id, utc_now_iso  # noqa: E402

FORMS = {"10-K/A": SourceKind.f10ka, "10-Q/A": SourceKind.f10qa, "10-K": SourceKind.f10k, "10-KT": SourceKind.f10k}
MAX_DOCS = 8
SOURCES = ["dev50", "batch_02"]


def _aaer_date(case) -> date | None:
    d = ((case.extra or {}).get("aaer") or {}).get("date")
    try:
        return date.fromisoformat(d) if d else None
    except ValueError:
        return None


_SUFFIX = re.compile(r"\b(inc|incorporated|corp|corporation|co|company|ltd|limited|plc|llc|lp|holdings?|group|the|n\.?v|s\.?a)\b\.?", re.I)


def _norm_name(n: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", _SUFFIX.sub(" ", (n or "").lower())).strip()


def resolve_cik(client: SECClient, name: str) -> str | None:
    """EDGAR entity index lookup; accepted only on an exact normalised-name match (never a fuzzy guess)."""
    try:
        j = client.get_json("https://efts.sec.gov/LATEST/search-index?keysTyped=" + urllib.parse.quote(name))
    except SECRequestFailed:
        return None
    target = _norm_name(name)
    for h in (j.get("hits") or {}).get("hits", []):
        if _norm_name((h.get("_source") or {}).get("entity", "")) == target:
            return str(h.get("_id"))
    return None


def _t3_examples():
    """case_id -> (dataset, T3 example), preferring the BA-reviewed dev50 copy."""
    out = {}
    for name in SOURCES:
        ds = load_dataset(ROOT / "data" / "recon" / name)
        for ex in ds.examples.values():
            if ex.task == "task3" and ex.case_id not in out and ex.review_status != ReviewStatus.rejected:
                out[ex.case_id] = (ds, ex)
    return out


def _copy_case(src_ds: Dataset, ex: TaskExample, out: Dataset) -> list[str]:
    """Copy case, the input-source evidence and their sources (raw + text files) into the new dataset."""
    case = src_ds.cases[ex.case_id]
    out.cases[case.case_id] = case
    ids = []
    for eid in ex.evidence_ids:
        ev = src_ds.evidence.get(eid)
        if ev is None or ev.role != EvidenceRole.input_source:
            continue
        s = src_ds.sources[ev.source_id]
        for rel in (s.raw_path, s.text_path):
            if rel:
                (out.root / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src_ds.root / rel, out.root / rel)
        out.sources[s.source_id] = s
        out.evidence[ev.evidence_id] = ev
        ids.append(ev.evidence_id)
    return ids


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default=str(ROOT / "data" / "recon" / "task4_v1"))
    ap.add_argument("--max-cases", type=int)
    a = ap.parse_args()
    load_dotenv(ROOT / ".env")
    out_root = Path(a.out)
    if out_root.exists() and any(out_root.glob("*.jsonl")):
        raise SystemExit(f"{out_root} already holds a dataset; remove it first (never overwritten silently)")
    out = Dataset(root=out_root)
    out_root.mkdir(parents=True, exist_ok=True)
    client = SECClient(cache_dir=ROOT / ".cache" / "sec")
    print("LIVE SEC ACCESS (submissions + filing documents): declared UA from SEC_USER_AGENT, <=1 req/s, cached.")
    report = ["# Task 4 collection report (generated by scripts/recon/data/build_task4.py)", "",
              "Proposed labels are deterministic CANDIDATES from restatement tables; a human prunes them via afb review-import.", ""]
    kept = excluded = 0
    try:
        cases = sorted(_t3_examples().items())
        if a.max_cases:
            cases = cases[: a.max_cases]
        for case_id, (src_ds, t3) in cases:
            case = src_ds.cases[case_id]
            ad = _aaer_date(case)
            line = f"## {case_id} ({case.issuer_name}; AAER {case.aaer_number} {ad})"
            cik_source = "case_record"
            if not case.cik and ad is not None:
                rc = resolve_cik(client, case.issuer_name)
                if rc:
                    case = case.model_copy(update={"cik": rc, "provenance": {**case.provenance, "cik_source": "efts_exact_name_match"}})
                    src_ds.cases[case_id] = case
                    cik_source = "efts_exact_name_match"
            if not case.cik or ad is None:
                report += [line, f"- excluded: {'no CIK' if not case.cik else 'no AAER date'}", ""]
                excluded += 1
                continue
            try:
                subs = client.get_submissions(case.cik)
            except SECRequestFailed as exc:
                report += [line, f"- excluded: submissions failed ({exc})", ""]
                excluded += 1
                continue
            lo, hi = (ad - timedelta(days=6 * 366)).isoformat(), (ad + timedelta(days=366)).isoformat()
            cands = [f for f in subs["filings"] if f.get("form") in FORMS and lo <= (f.get("filing_date") or "") <= hi and f.get("primary_document")]
            cands.sort(key=lambda f: (not f["form"].endswith("/A"), f["filing_date"]))
            chosen = None
            searched = []
            for f in cands[:MAX_DOCS]:
                try:
                    fr = client.fetch_filing_document(case.cik, f["accession_number"], f["primary_document"])
                except SECRequestFailed as exc:
                    searched.append(f"{f['form']} {f['filing_date']} (fetch failed: {exc})")
                    continue
                from finaudit.recon.extraction.text import extract_bytes
                txt = extract_bytes(fr.body, fr.content_type, f["primary_document"]).text
                tabs = find_tables(txt)
                res = affected_accounts(tabs)
                searched.append(f"{f['form']} {f['filing_date']} {f['accession_number']}: {len(tabs)} restatement tables, {len(res['labels'])} accounts")
                if res["labels"]:
                    chosen = (f, fr, res)
                    break
            t3_gold = t3.gold_label
            t3_nd = t3_gold == "NARRATIVE_DISTORTION" or (t3_gold is None and t3.proposed_label == "NARRATIVE_DISTORTION")
            if chosen is None and not t3_nd:
                report += [line, *[f"- searched: {s}" for s in searched], "- excluded: no restatement table found and the human Task 3 gold is not NARRATIVE_DISTORTION", ""]
                excluded += 1
                continue
            in_ids = _copy_case(src_ds, t3, out)
            ev_ids = list(in_ids)
            if chosen is None:
                basis = "human-reviewed Task 3 gold" if t3_gold == "NARRATIVE_DISTORTION" else "UNREVIEWED Task 3 draft label"
                labels, expl, prov = [], f"No restatement table in the corrective filings searched; {basis} is NARRATIVE_DISTORTION (no booked account).", {"empty_basis": basis}
            else:
                f, fr, res = chosen
                src = register_document(out, fr.body, case_id=case_id, kind=FORMS[f["form"]],
                                        url=filing_document_url(case.cik, f["accession_number"], f["primary_document"]),
                                        accession_number=f["accession_number"], document_date=f["filing_date"],
                                        retrieved_at=utc_now_iso(), retrieval_method="sec_client",
                                        media_type=fr.content_type, filename=f["primary_document"])
                text = out.text_of(src) or ""
                for lab in res["labels"]:
                    acc = lab.split(":")[0]
                    for r in res["rows"].get(acc, []):
                        q = r["row"]
                        i = text.find(q)
                        if i < 0:
                            continue
                        eid = make_id("ev", case_id, "t4", src.source_id, str(i))
                        out.evidence[eid] = Evidence(evidence_id=eid, case_id=case_id, source_id=src.source_id, role=EvidenceRole.label_support,
                                                     quote=q, char_start=i, char_end=i + len(q), text_sha256=src.text_sha256,
                                                     quote_status=QuoteStatus.verified_exact, section="restatement table",
                                                     note=f"{lab}: original {r['original']} -> corrected {r['corrected']}")
                        if eid not in ev_ids:
                            ev_ids.append(eid)
                labels = res["labels"]
                expl = (f"Restatement tables in {f['form']} filed {f['filing_date']} ({f['accession_number']}): adjusted accounts "
                        f"{', '.join(labels)}; minor (<5% of total adjustment, not proposed): {', '.join(res['minor']) or 'none'}.")
                # reviewer aid only (never changes the candidate): the narrative's own account words with the earnings-
                # inflating direction vs the table direction; disagreement = mixed adjustment columns (e.g. gross-net)
                kw = {x.split(":")[0]: x.split(":")[1] for x in keyword_baseline(t3.inputs["misconduct_description"])}
                flags = [f"{lab}: narrative implies {kw[lab.split(':')[0]]}" for lab in labels
                         if lab.split(":")[0] in kw and kw[lab.split(":")[0]] != lab.split(":")[1]]
                prov = {"corrective_filing": {"form": f["form"], "filing_date": f["filing_date"], "accession": f["accession_number"]},
                        "share": res["share"], "minor": res["minor"], "unmapped_rows": res["unmapped"][:30],
                        "review_flags": flags}
            ex = TaskExample(example_id=f"ex_{case_id}_t4", case_id=case_id, task="task4", inputs=dict(t3.inputs),
                             proposed_label=labels, proposed_explanation=expl, evidence_ids=ev_ids,
                             annotation_origin="deterministic", review_status=ReviewStatus.unreviewed,
                             provenance={"built_by": "scripts/recon/data/build_task4.py", "built_at": utc_now_iso(),
                                         "task3_example": t3.example_id, "task3_dataset": src_ds.root.name,
                                         "task3_gold": t3_gold, "task3_proposed": t3.proposed_label, "cik_source": cik_source, **prov})
            out.examples[ex.example_id] = ex
            kept += 1
            report += [line, *[f"- searched: {s}" for s in searched], f"- proposed: {labels or '[] (no booked account)'}",
                       *[f"- REVIEW FLAG: {x}" for x in prov.get("review_flags", [])], ""]
            print(f"{case_id}: {labels or '[]'}")
    finally:
        client.close()
        save_dataset(out)
        rp = ROOT / "docs" / "recon" / "reports" / "collection" / "task4_v1"
        rp.mkdir(parents=True, exist_ok=True)
        (rp / "collection_report.md").write_text("\n".join(report + [f"Kept {kept}, excluded {excluded}."]) + "\n", encoding="utf-8")
    print(f"kept {kept}, excluded {excluded} -> {out_root}")


if __name__ == "__main__":
    main()
