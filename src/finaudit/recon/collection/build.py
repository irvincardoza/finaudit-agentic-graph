"""Build the dataset (existing schemas / on-disk format) from a curation spec.

The spec (see data/recon/curation/archive/pilot_v0.json) lists, per case: AAER metadata, documents to download
through the shared SECClient, evidence quotations (cut from the documents), and DRAFT task examples
whose model-visible text is assembled ONLY from verbatim evidence quotes. The builder
* downloads every document (rate-limited, cached) and keeps the original bytes + SHA-256 + timestamps,
* extracts text and verifies every quotation (exact or normalized) with offsets,
* checks that every number in a structured Task 1 input appears in a cited quotation,
* records unsupported tasks with reasons instead of inventing inputs,
* optionally runs XBRL comparability checks on companyfacts (candidates only),
* never sets a gold label: everything is ``unreviewed`` / ``llm_proposed``.
No LLM or paid API is used.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from ..datasets.store import Dataset, save_dataset
from ..extraction.quotes import verify_quote
from ..extraction.text import page_of_offset
from ..ingestion.store import register_document, store_raw
from ..schemas import (Case, DataOrigin, Evidence, EvidenceLink, EvidenceRole, ExampleEvidenceRole, ExampleVisibility, QuoteStatus, Source,
                       SourceKind, TaskExample)
from ..sec.client import SECClient, filing_document_url
from ..sec.xbrl import candidate_pairs, compare_facts, extract_facts
from ..util import atomic_write_text, make_id, sha256_bytes, utc_now_iso

JOIN = " [...] "
KIND = {"AAER": SourceKind.aaer, "10-K": SourceKind.f10k, "10-K/A": SourceKind.f10ka, "10-Q": SourceKind.f10q,
        "10-Q/A": SourceKind.f10qa, "8-K": SourceKind.f8k, "20-F": SourceKind.f20f}


class BuildError(Exception):
    pass


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def _doc_url(d: dict[str, Any]) -> str:
    return d["url"] if d.get("url") else filing_document_url(d["cik"], d["accession"], d["document"])


def _leaves(obj: Any):
    if isinstance(obj, dict):
        for v in obj.values():
            yield from _leaves(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from _leaves(v)
    elif isinstance(obj, (int, float)) and not isinstance(obj, bool):
        yield obj


def _section_of(src: Source, offset: int) -> str | None:
    label = None
    for s in src.sections:
        if s["char_start"] <= offset < s["char_end"]:
            label = s["label"]
    return label


def build_from_spec(spec_path: Path | str, out_dir: Path | str, client: SECClient, force: bool = False) -> dict[str, Any]:
    spec_path = Path(spec_path)
    raw_spec = spec_path.read_bytes()
    spec = json.loads(raw_spec)
    out = Path(out_dir)
    if (out / "task_examples.jsonl").exists() and not force:
        raise BuildError(f"{out} already contains a dataset; pass --force to rebuild (existing tables are overwritten)")
    ds = Dataset(root=out)
    report: dict[str, Any] = {"spec": str(spec_path), "spec_sha256": sha256_bytes(raw_spec), "built_at": utc_now_iso(),
                              "documents": [], "quotes": [], "examples": [], "unsupported": [], "xbrl_checks": [], "errors": [],
                              "candidate_log": spec.get("candidate_log", []), "discovery_http_notes": spec.get("discovery_http_notes", []), "not_reviewed_listed_only": spec.get("not_reviewed_listed_only", [])}

    for c in spec["cases"]:
        cid = c["case_id"]
        ds.cases[cid] = Case(
            case_id=cid, issuer_name=c["issuer_name"], cik=c["cik"], event_group_id=c.get("event_group_id"),
            aaer_number=c["aaer"]["number"], fiscal_periods=c.get("affected_periods", []),
            summary=f"{c['aaer']['number']} ({c['aaer']['date']}): {c['aaer']['document_type']}",
            data_origin=DataOrigin.research,
            provenance={"created_by": "afbrecon.collection.build", "spec": spec["name"], "spec_sha256": report["spec_sha256"]},
            extra={"aaer": c["aaer"], "cik_verification": c.get("cik_verification"), "unsupported_tasks": c.get("unsupported", {})},
        )
        # ---- documents
        keymap: dict[str, Source] = {}
        for d in c["documents"]:
            url = _doc_url(d)
            r = client.get(url)
            src = register_document(
                ds, r.body, case_id=cid, kind=KIND.get(d["kind"], SourceKind.other), url=url, accession_number=d.get("accession"),
                document_date=d.get("document_date"), retrieved_at=r.retrieved_at, retrieval_method="sec_client",
                media_type=r.content_type, filename=url.rsplit("/", 1)[-1], source_id=f"src_{cid}_{d['key']}")
            src = src.model_copy(update={"extra": {"form_description": d.get("form"), "doc_key": d["key"], "from_cache": r.from_cache}})
            ds.sources[src.source_id] = src
            keymap[d["key"]] = src
            report["documents"].append({
                "case_id": cid, "source_id": src.source_id, "kind": d["kind"], "form": d.get("form"), "url": url,
                "accession": d.get("accession"), "document_date": d.get("document_date"), "bytes": src.byte_length, "sha256": src.sha256,
                "retrieved_at": src.retrieved_at, "http_status": r.status, "from_cache": r.from_cache, "raw_path": src.raw_path,
                "extraction_status": src.extraction_status.value, "extraction_flags": src.extraction_flags,
                "parser": f"{src.parser_name} {src.parser_version}", "text_sha256": src.text_sha256})
        # ---- evidence
        evq: dict[str, str] = {}
        evid_of: dict[str, str] = {}
        for e in c["evidence"]:
            src = keymap[e["doc"]]
            text = ds.text_of(src) or ""
            status, a, b = verify_quote(text, e["quote"])
            eid = f"ev_{cid}_{e['key']}"
            page = page_of_offset(src.page_offsets, a) if (a is not None and src.page_offsets) else None
            ds.evidence[eid] = Evidence(
                evidence_id=eid, case_id=cid, source_id=src.source_id, role=EvidenceRole(e["role"]), quote=e["quote"], page=page,
                section=e.get("section") or (_section_of(src, a) if a is not None else None), char_start=a, char_end=b,
                text_sha256=src.text_sha256, quote_status=status, note=e.get("note", ""))
            evq[e["key"]], evid_of[e["key"]] = e["quote"], eid
            report["quotes"].append({"evidence_id": eid, "source_id": src.source_id, "role": e["role"], "status": status.value,
                                     "page": page, "char_start": a, "char_end": b, "chars": len(e["quote"])})
            if status not in (QuoteStatus.verified_exact, QuoteStatus.verified_normalized):
                report["errors"].append(f"quote {eid} not verified ({status.value})")
        # ---- examples
        for x in c["examples"]:
            eid = f"ex_{cid}_{x['key']}"
            task, inp = x["task"], x["inputs"]
            try:
                if task == "task2":
                    inputs = {"passage": JOIN.join(_norm(evq[k]) for k in inp["passage_from"])}
                elif task == "task3":
                    inputs = {"misconduct_description": JOIN.join(_norm(evq[k]) for k in inp["misconduct_from"])}
                elif task == "task1":
                    fin = inp["financials_from"]
                    for side in ("reported", "restated"):
                        quotes = " ".join(evq[k] for k in x["value_evidence"][side])
                        for v in _leaves(fin[side]):
                            if f"{abs(int(v)):,}" not in quotes:
                                raise BuildError(f"{eid}: {side} value {v} not found in cited evidence quotes")
                    inputs = {"reported_financials": fin["reported"], "restated_financials": fin["restated"],
                              "management_attribution": JOIN.join(_norm(evq[k]) for k in inp["management_attribution_from"])}
                else:
                    raise BuildError(f"unknown task {task}")
            except BuildError as exc:
                report["errors"].append(str(exc))
                continue
            ds.examples[eid] = TaskExample(
                example_id=eid, case_id=cid, task=task, data_origin=DataOrigin.research, inputs=inputs,
                proposed_label=x["proposed_label"], proposed_explanation=x["proposed_explanation"],
                evidence_ids=[evid_of[k] for k in x["evidence"]],
                # A spec may name a human source for the PROPOSED label (e.g. a reviewer's sourcing sheet); it stays a
                # proposal until `afb review-import`. Default: an LLM draft.
                annotation_origin=x.get("annotation_origin", "llm_proposed"),
                provenance={"created_by": x.get("created_by", "claude-code-draft (LLM, no API call; drafted from verbatim quotes)"),
                            "spec": spec["name"],
                            "spec_sha256": report["spec_sha256"], "input_assembly": "verbatim evidence quotes joined with ' [...] '; no summaries"},
                extra={"drafting_notes": x["notes"], "review_status_note": "UNREVIEWED draft; label and explanation are proposals only",
                       **({"control": x["control"], "paired_with": x.get("paired_with")} if x.get("control") else {})})
            ds.links.update(_links_from_spec(eid, x, evid_of, ds))
            report["examples"].append({"example_id": eid, "case_id": cid, "task": task, "proposed_label": x["proposed_label"],
                                       "alternatives": x["notes"].get("alternatives", []), "is_summary": x["notes"].get("is_summary", False)})
        for t, why in c.get("unsupported", {}).items():
            report["unsupported"].append({"case_id": cid, "task": t, "reason": why})

    # ---- XBRL comparability checks (candidates only)
    for chk in spec.get("xbrl_checks", []):
        res = _xbrl_check(ds, client, chk)
        report["xbrl_checks"].append(res)
        case = ds.cases[chk["case_id"]]
        ds.cases[chk["case_id"]] = case.model_copy(update={"extra": {**case.extra, "xbrl_checks": [*case.extra.get("xbrl_checks", []), res]}})

    if report["errors"]:
        raise BuildError("build produced errors (nothing written):\n  " + "\n  ".join(report["errors"]))
    save_dataset(ds)
    report["counts"] = {"cases": len(ds.cases), "sources": len(ds.sources), "evidence": len(ds.evidence), "examples": len(ds.examples)}
    report["http_events"] = client.events
    atomic_write_text(out / "collection_report.json", json.dumps(report, indent=2, default=str))
    return report


def _links_from_spec(example_id: str, x: dict[str, Any], evid_of: dict[str, str], ds: Dataset) -> dict[str, EvidenceLink]:
    """EXPLICIT per-example evidence links straight from the spec: only evidence named in an input recipe is visible/partial."""
    inp, task, links = x["inputs"], x["task"], {}
    feeds: dict[str, tuple[str, str]] = {}  # evidence key -> (field, visibility)
    recipe = {"task2": ("passage", inp.get("passage_from")), "task3": ("misconduct_description", inp.get("misconduct_from")),
              "task1": ("management_attribution", inp.get("management_attribution_from"))}[task]
    for pos, k in enumerate(recipe[1] or []):
        feeds[k] = (recipe[0], "visible", pos)
    if task == "task1":
        for side in ("reported", "restated"):
            for k in x["value_evidence"][side]:
                feeds.setdefault(k, ("financials", "partial", 0))
    for pos, k in enumerate(x["evidence"]):
        eid = evid_of[k]
        if k in feeds:
            fld, vis, p = feeds[k]
            role = ExampleEvidenceRole.model_input
        else:
            fld, vis, p, role = None, "hidden", pos, (ExampleEvidenceRole.explanation_support if ds.evidence[eid].role == EvidenceRole.explanation_support
                                                      else ExampleEvidenceRole.label_support)
        lid = f"lnk_{example_id}__{eid}"
        links[lid] = EvidenceLink(link_id=lid, example_id=example_id, evidence_id=eid, example_role=role, visibility=ExampleVisibility(vis), field=fld, position=p,
                                  derived_by="explicit: collection spec input recipe")
    return links


def _xbrl_check(ds: Dataset, client: SECClient, chk: dict[str, Any]) -> dict[str, Any]:
    url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{int(chk['cik']):010d}.json"
    r = client.get(url)
    # keep the original companyfacts bytes (hash + provenance); raw only, no text extraction
    digest, rel = store_raw(ds.root, r.body)
    src = Source(source_id=f"src_{chk['case_id']}_companyfacts", case_id=chk["case_id"], kind=SourceKind.other, url=url,
                 retrieved_at=r.retrieved_at, retrieval_method="sec_client", sha256=digest, byte_length=len(r.body),
                 media_type="application/json", raw_path=rel, extra={"form_description": "XBRL companyfacts (used only for comparability checks)",
                                                                   "from_cache": r.from_cache})
    ds.sources[src.source_id] = src
    facts = extract_facts(json.loads(r.body), chk["taxonomy"], chk["concept"])
    def pick(accn: str):
        return [f for f in facts if f.accn == accn and f.end == chk["end"] and (f.start == chk["start"] or f.start is None)]
    a, b = pick(chk["original_accession"]), pick(chk["later_accession"])
    out: dict[str, Any] = {"case_id": chk["case_id"], "concept": f"{chk['taxonomy']}:{chk['concept']}", "period": f"{chk['start']}..{chk['end']}",
                           "companyfacts_source_id": src.source_id, "companyfacts_sha256": digest, "n_facts_for_concept": len(facts)}
    if not a or not b:
        have = lambda acc: sorted({(f.start, f.end, f.val) for f in facts if f.accn == acc})[:6]
        out.update(status="unresolved", reasons=[f"fact missing for original accession: {not a}", f"fact missing for later accession: {not b}"],
                   available_original=have(chk["original_accession"]), available_later=have(chk["later_accession"]),
                   note="No XBRL comparison made; narrative/table evidence from the filings is used instead.")
    else:
        cmp = compare_facts(a[0], b[0])
        out.update(status=cmp["status"], reasons=cmp["reasons"], notes=cmp["notes"], value_changed=cmp["value_changed"],
                   original_value=a[0].val, later_value=b[0].val, unit=a[0].unit, requires_human_review=True)
    return out


def render_collection_markdown(rep: dict[str, Any], ds: Dataset) -> str:
    from collections import Counter
    L = ["# Collection and live-source validation report", "",
         "> Real public SEC documents, downloaded through the rate-limited, cached SEC client. **All labels/explanations are UNREVIEWED drafts "
         "(LLM-proposed). A successful download or quote match is not a verified label.**", "",
         f"Spec `{rep['spec']}` sha256 `{rep['spec_sha256'][:16]}…`; built {rep['built_at']}.", "", "## 1. Real documents downloaded", "",
         "| source_id | kind | form | accession | doc date | bytes | sha256 (first 16) | retrieved_at (UTC) | text extraction |", "|---|---|---|---|---|---|---|---|---|"]
    for d in rep["documents"]:
        L.append(f"| {d['source_id']} | {d['kind']} | {d['form']} | {d['accession'] or '-'} | {d['document_date']} | {d['bytes']:,} | {d['sha256'][:16]} | {d['retrieved_at']} | {d['extraction_status']} |")
    for x in rep["xbrl_checks"]:
        L.append(f"| {x['companyfacts_source_id']} | companyfacts | XBRL JSON (comparability only) | - | - | - | {x['companyfacts_sha256'][:16]} | - | not extracted |")
    L += ["", "URLs:"] + [f"- `{d['source_id']}`: {d['url']}" for d in rep["documents"]]
    qs = Counter(q["status"] for q in rep["quotes"])
    L += ["", "## 2. Quotations verified against extracted text", "", f"{len(rep['quotes'])} quotations: " + ", ".join(f"{k}={v}" for k, v in qs.items()),
          "(verified_exact = identical substring; verified_normalized = equal after Unicode/whitespace normalization; offsets index the versioned extracted text, not raw bytes.)", ""]
    L += ["## 3. Draft examples per task (all UNREVIEWED)", ""]
    ec = Counter(e["task"] for e in rep["examples"])
    L += [f"task1={ec['task1']}, task2={ec['task2']}, task3={ec['task3']} (total {len(rep['examples'])})", "",
          "## 4. Case x task availability", "", "| case | AAER | task1 | task2 | task3 |", "|---|---|---|---|---|"]
    for cid, case in ds.cases.items():
        cells = []
        for t in ("task1", "task2", "task3"):
            ex = [e for e in rep["examples"] if e["case_id"] == cid and e["task"] == t]
            un = [u for u in rep["unsupported"] if u["case_id"] == cid and u["task"] == t]
            cells.append(f"draft: `{ex[0]['proposed_label']}`" if ex else ("NOT CONSTRUCTED (see §5)" if un else "no example"))
        L.append(f"| {cid} | {case.aaer_number} | " + " | ".join(cells) + " |")
    L += ["", "## 5. Missing inputs / unsupported tasks (not invented)", ""]
    L += [f"- **{u['case_id']} / {u['task']}**: {u['reason']}" for u in rep["unsupported"]] or ["- none"]
    L += ["", "## 6. XBRL comparability checks (candidates only; never auto-treated as corrections)", ""]
    for x in rep["xbrl_checks"]:
        L.append(f"- `{x['case_id']}` {x['concept']} {x['period']}: **{x['status']}**; " + (
            f"original={x['original_value']} later={x['later_value']} unit={x['unit']}; " if 'original_value' in x else f"{x['reasons']}; ")
            + f"available_original={x.get('available_original')} available_later={x.get('available_later')}")
    L += ["", "## 7. Candidate log (≤10 reviewed; ≤3 accepted)", "", "| AAER | issuer | decision | reason |", "|---|---|---|---|"]
    for c in rep["candidate_log"]:
        L.append(f"| {c.get('aaer')} | {c.get('issuer') or c.get('respondent')} | **{c.get('decision', 'rejected')}** | {c.get('reason')} |")
    L += ["", "Listed in AAER index screening but not opened: " + "; ".join(rep["not_reviewed_listed_only"]), "",
          "## 8. HTTP events (retries / denials)", "", f"This build run: {rep.get('http_events') or 'none (no retries, no denials)'}", "",
          "Discovery-phase notes:", *[f"- {n}" for n in rep.get("discovery_http_notes", [])], "",
          "## 9. Human-review requirements", "",
          "Every example needs a reviewer to: (a) confirm each quote in the real document (not only the extracted text); (b) decide accept/reject/revise for the proposed label; "
          "(c) read `drafting_notes` (ambiguities, alternative Task 3 categories); (d) for Task 2 confirm that the passage itself, not only the issuer's enforcement history, supports 'misleading'; "
          "(e) for Task 1 confirm comparability of reported vs restated figures (periods, units, basis). Use the `review_packet.csv` written by `afb review-export`, then `afb review-import`."]
    return "\n".join(L) + "\n"
