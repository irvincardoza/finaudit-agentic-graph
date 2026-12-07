"""Schema / provenance / evidence validation, per-example exclusion reasons, readiness report."""
from __future__ import annotations

from collections import Counter, defaultdict
from typing import Any

from ..extraction.quotes import verify_quote, verify_quote_tolerant
from ..extraction.text import page_of_offset
from ..schemas import (TASK_IDS, DataOrigin, EvidenceRole, ExtractionStatus, QuoteStatus, ReviewStatus, TaskExample,
                       is_placeholder_text)
from ..util import sha256_bytes, sha256_text
from .issues import Issue, errors
from .leakage import check_leakage
from .splits import validate_splits
from .visibility import check_visibility
from .store import Dataset

# Errors that make the dataset unusable as a whole. Everything else (bad quote, placeholder,
# leakage...) is an exclusion reason attached to individual examples.
BLOCKING_CODES = {"load_error", "raw_missing", "raw_sha_mismatch", "text_missing", "text_sha_mismatch", "dangling_case",
                  "dangling_source", "mixed_data_origin", "split_group_leakage", "split_unknown_example", "stale_offsets",
                  "stored_status_contradicted", "review_unknown_example", "page_mismatch", "dangling_evidence"}
BAD_EXTRACTION = {ExtractionStatus.failed, ExtractionStatus.scanned_suspected, ExtractionStatus.empty}
VERIFIED = {QuoteStatus.verified_exact, QuoteStatus.verified_normalized}


def _leaf_strings(obj: Any, path: str = "") -> list[tuple[str, str]]:
    if isinstance(obj, str):
        return [(path, obj)]
    if isinstance(obj, dict):
        return [x for k, v in obj.items() for x in _leaf_strings(v, f"{path}.{k}" if path else k)]
    if isinstance(obj, list):
        return [x for i, v in enumerate(obj) for x in _leaf_strings(v, f"{path}[{i}]")]
    return []


def validate_dataset(ds: Dataset) -> tuple[list[Issue], dict[str, list[str]]]:
    """Returns (issues, quality_exclusions[example_id] -> reason codes)."""
    issues: list[Issue] = [Issue("error", "load_error", "-", m) for m in ds.load_errors]
    origins = {r.data_origin for r in [*ds.cases.values(), *ds.examples.values()]}
    if len(origins) > 1:
        issues.append(Issue("error", "mixed_data_origin", "-", "synthetic fixtures and research data are mixed"))

    # sources: raw bytes + text versions
    for s in ds.sources.values():
        if s.case_id not in ds.cases:
            issues.append(Issue("error", "dangling_case", s.source_id, f"unknown case {s.case_id}"))
        raw = ds.raw_file(s)
        if raw is None or not raw.is_file():
            issues.append(Issue("error", "raw_missing", s.source_id, "raw bytes not found"))
        elif sha256_bytes(raw.read_bytes()) != s.sha256:
            issues.append(Issue("error", "raw_sha_mismatch", s.source_id, "raw bytes do not match recorded SHA-256"))
        if s.extraction_status in BAD_EXTRACTION:
            issues.append(Issue("warning", f"extraction_{s.extraction_status.value}", s.source_id,
                                f"flags={s.extraction_flags}"))
        if s.text_path:
            t = ds.text_of(s)
            if t is None:
                issues.append(Issue("error", "text_missing", s.source_id, "extracted text file not found"))
            elif sha256_text(t) != s.text_sha256:
                issues.append(Issue("error", "text_sha_mismatch", s.source_id, "extracted text != recorded text_sha256"))

    # evidence: fresh quote verification + offset version check
    fresh: dict[str, QuoteStatus] = {}
    for ev in ds.evidence.values():
        src = ds.sources.get(ev.source_id)
        if ev.case_id not in ds.cases:
            issues.append(Issue("error", "dangling_case", ev.evidence_id, f"unknown case {ev.case_id}"))
        if src is None:
            issues.append(Issue("error", "dangling_source", ev.evidence_id, f"unknown source {ev.source_id}"))
            fresh[ev.evidence_id] = QuoteStatus.not_found
            continue
        text = ds.text_of(src)
        if text is None:
            fresh[ev.evidence_id] = QuoteStatus.unchecked
            issues.append(Issue("error", "no_text_for_evidence", ev.evidence_id, "source has no extracted text"))
            continue
        status, a, b = verify_quote(text, ev.quote)
        if status == QuoteStatus.not_found and "match=tolerant" in (ev.note or ""):
            # only evidence that RECORDS the tolerant matcher is re-checked with it (page-break / markup-spacing artifacts)
            status, a, b, _how = verify_quote_tolerant(text, ev.quote)
        fresh[ev.evidence_id] = status
        if status == QuoteStatus.placeholder:
            issues.append(Issue("error", "placeholder_evidence", ev.evidence_id, "quote is empty/placeholder"))
        elif status == QuoteStatus.not_found:
            issues.append(Issue("error", "quote_not_found", ev.evidence_id, "quote not found in extracted text"))
        if ev.quote_status in VERIFIED and status not in VERIFIED:
            issues.append(Issue("error", "stored_status_contradicted", ev.evidence_id,
                                f"stored {ev.quote_status.value}, fresh check {status.value}"))
        if ev.char_start is not None:
            if ev.text_sha256 != src.text_sha256:
                issues.append(Issue("error", "stale_offsets", ev.evidence_id,
                                    "offsets refer to a different extracted-text version than the source's current one"))
            elif status in VERIFIED and (ev.char_start, ev.char_end) != (a, b):
                issues.append(Issue("warning", "offset_differs", ev.evidence_id,
                                    f"stored {ev.char_start}:{ev.char_end} vs found {a}:{b} (quote may repeat)"))
        if ev.page is not None and src.page_offsets and ev.char_start is not None:
            if page_of_offset(src.page_offsets, ev.char_start) != ev.page:
                issues.append(Issue("error", "page_mismatch", ev.evidence_id, "page does not contain char_start"))

    # examples
    reviewed_ok = {r.example_id for r in ds.reviews.values() if r.decision in ("accept", "revise")}
    for r in ds.reviews.values():
        if r.example_id not in ds.examples:
            issues.append(Issue("error", "review_unknown_example", r.review_id, r.example_id))
    quality: dict[str, list[str]] = {}
    for ex in ds.examples.values():
        reasons: list[str] = []
        if ex.case_id not in ds.cases:
            issues.append(Issue("error", "dangling_case", ex.example_id, f"unknown case {ex.case_id}"))
        if ex.exclusion_reason:
            reasons.append(f"explicit_exclusion:{ex.exclusion_reason}")
        if ex.gold_label is None and ex.proposed_label is None:
            reasons.append("no_label")
        for path, s in _leaf_strings(ex.inputs):
            if is_placeholder_text(s):
                reasons.append(f"placeholder_input:{path}")
        if ex.task == "task1":
            for k in ("reported_financials", "restated_financials"):
                if not ex.inputs.get(k):
                    reasons.append(f"missing_financials:{k}")
        evs = []
        for eid in ex.evidence_ids:
            if eid not in ds.evidence:
                reasons.append(f"dangling_evidence:{eid}")
                issues.append(Issue("error", "dangling_evidence", ex.example_id, eid))
            else:
                evs.append(ds.evidence[eid])
        if not any(e.role == EvidenceRole.input_source for e in evs):
            reasons.append("no_input_source_evidence")
        for e in evs:
            st = fresh.get(e.evidence_id, QuoteStatus.unchecked)
            if st not in VERIFIED:
                reasons.append(f"quote_unverified:{e.evidence_id}:{st.value}")
            src = ds.sources.get(e.source_id)
            if src and src.extraction_status in BAD_EXTRACTION:
                reasons.append(f"source_extraction:{src.source_id}:{src.extraction_status.value}")
        leak = check_leakage(ex, ds.evidence)
        issues.extend(leak)
        reasons.extend(f"leakage:{i.code}" for i in errors(leak))
        vis = check_visibility(ds, ex)  # explicit per-example allowlist; missing links fail closed
        issues.extend(vis)
        reasons.extend(f"visibility:{i.code}" for i in errors(vis))
        if ex.review_status == ReviewStatus.accepted and ex.example_id not in reviewed_ok:
            issues.append(Issue("warning", "accepted_without_review_record", ex.example_id,
                                "status accepted but no accept/revise review record (not usable for formal runs)"))
        quality[ex.example_id] = sorted(set(reasons))

    for m in ds.splits.values():
        issues.extend(validate_splits(ds, m))
    return issues, quality


def formal_exclusions(ds: Dataset, ex: TaskExample) -> list[str]:
    reasons = []
    if ex.data_origin != DataOrigin.research:
        reasons.append("data_origin:synthetic_fixture")
    if ex.review_status != ReviewStatus.accepted:
        reasons.append(f"review_status:{ex.review_status.value}")
    if not any(r.decision in ("accept", "revise") and r.reviewer.strip() for r in ds.reviews_for(ex.example_id)):
        reasons.append("no_human_review_record")
    if ex.gold_label is None:
        reasons.append("no_gold_label")
    return reasons


def readiness_report(ds: Dataset) -> dict[str, Any]:
    issues, quality = validate_dataset(ds)
    sev = Counter(i.severity for i in issues)
    tasks: dict[str, Any] = {}
    for t in TASK_IDS:
        exs = [e for e in ds.examples.values() if e.task == t]
        elig_dev = [e for e in exs if not quality[e.example_id]]
        elig_formal = [e for e in elig_dev if not formal_exclusions(ds, e)]
        labels = Counter(str(e.gold_label if e.gold_label is not None else e.proposed_label) for e in exs)
        elig_labels = Counter(str(e.gold_label if e.gold_label is not None else e.proposed_label) for e in elig_dev)
        reasons = Counter(r.split(":")[0] if not r.startswith("leakage") else r for e in exs for r in quality[e.example_id])
        tasks[t] = {
            "n_examples": len(exs),
            "eligible_development": len(elig_dev),
            "eligible_formal": len(elig_formal),
            "review_status": dict(Counter(e.review_status.value for e in exs)),
            "label_distribution_all": dict(labels),
            "label_distribution_eligible": dict(elig_labels),
            "single_class_eligible": len(elig_labels) <= 1 and len(elig_dev) > 0,
            "exclusion_reason_counts": dict(reasons),
            "excluded_examples": {e.example_id: quality[e.example_id] for e in exs if quality[e.example_id]},
        }
    coverage: dict[str, dict[str, str]] = defaultdict(dict)
    for cid in ds.cases:
        for t in ("task1", "task2", "task3"):
            hit = [e for e in ds.examples.values() if e.case_id == cid and e.task == t]
            if not hit:
                why = (ds.cases[cid].extra.get("unsupported_tasks") or {}).get(t)
                coverage[cid][t] = f"not_constructed: {why}" if why else "no_example_in_dataset"
            elif all(quality[e.example_id] for e in hit):
                coverage[cid][t] = "excluded:" + ";".join(sorted({r for e in hit for r in quality[e.example_id]}))
            else:
                coverage[cid][t] = "usable"
    return {
        "counts": {"cases": len(ds.cases), "sources": len(ds.sources), "evidence": len(ds.evidence),
                   "examples": len(ds.examples), "reviews": len(ds.reviews), "split_manifests": len(ds.splits)},
        "data_origin": sorted({o.value for o in {e.data_origin for e in ds.examples.values()}}),
        "issue_counts": dict(sev),
        "issues": [i.to_dict() for i in issues],
        "tasks": tasks,
        "case_task_coverage": coverage,
        "splits": {m.split_id: {"status": m.status, "notes": m.notes} for m in ds.splits.values()},
        "any_formal_ready": any(t["eligible_formal"] > 0 for t in tasks.values()),
    }


def render_readiness_markdown(rep: dict[str, Any]) -> str:
    banner = ""
    if "synthetic_fixture" in rep["data_origin"]:
        banner = "> **SYNTHETIC FIXTURE: software-test data only. Nothing here is a research result.**\n\n"
    L = ["# Dataset readiness & exclusion report", "", banner + f"Counts: {rep['counts']}", "",
         f"Issues: {rep['issue_counts'] or 'none'}", f"Formal-run ready: **{rep['any_formal_ready']}**", ""]
    for t, d in rep["tasks"].items():
        L += [f"## {t}", f"- examples: {d['n_examples']}; eligible (development): {d['eligible_development']}; "
              f"eligible (formal, human-reviewed): {d['eligible_formal']}",
              f"- review status: {d['review_status']}", f"- label distribution (eligible): {d['label_distribution_eligible']}"
              + ("  **(single-class: macro-F1 and binary F1 diverge; see PROTOCOL)**" if d["single_class_eligible"] else ""),
              f"- exclusion reasons: {d['exclusion_reason_counts'] or 'none'}"]
        for eid, rs in d["excluded_examples"].items():
            L.append(f"  - `{eid}`: {', '.join(rs)}")
        L.append("")
    L += ["## Case x task coverage", "", "| case | task1 | task2 | task3 |", "|---|---|---|---|"]
    for cid, row in rep["case_task_coverage"].items():
        L.append(f"| {cid} | {row['task1']} | {row['task2']} | {row['task3']} |")
    errs = [i for i in rep["issues"] if i["severity"] == "error"]
    L += ["", "## Validation errors", ""] + ([f"- `{i['code']}` {i['ref']}: {i['message']}" for i in errs] or ["none"])
    return "\n".join(L) + "\n"
