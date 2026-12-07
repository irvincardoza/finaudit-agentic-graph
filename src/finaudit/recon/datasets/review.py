"""Review packet export and reviewer-decision import.

The pipeline NEVER fabricates a decision: rows whose ``decision`` cell is blank stay unreviewed;
rows with a decision must also carry ``reviewer`` and ``reviewed_at`` written by the reviewer.
"""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

from ..models.prompts import render_prompt
from ..schemas import FraudCategory, Review, ReviewStatus, TaskExample
from ..util import atomic_write_text, make_id, utc_now_iso
from .store import Dataset
from .validate import validate_dataset

COLUMNS = [
    "example_id", "task", "case_id", "issuer", "data_origin", "automated_flags", "model_visible_input_json",
    "proposed_label", "proposed_explanation", "drafting_notes", "supporting_evidence",
    # --- reviewer fills the columns below ---
    "decision", "reviewer", "reviewed_at", "label_override", "explanation_override", "notes",
]
REVIEWER_COLUMNS = COLUMNS[COLUMNS.index("decision"):]
DECISIONS = {"accept", "reject", "revise"}
V1_DECISION_MAP = {"approve": "accept", "revise": "revise", "reject": "reject", "escalate": "escalate"}
YES_NO = {"yes", "no", "unclear"}
TASK_FIT = {"core", "boundary", "out_of_scope", "unclear"}
_ISO_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}")


def _notes_text(ex: TaskExample) -> str:
    n = ex.extra.get("drafting_notes") or {}
    parts = [f"AMBIGUITY: {a}" for a in n.get("ambiguities", [])]
    if n.get("alternatives"):
        parts.append("ALTERNATIVE TASK-3 CATEGORIES: " + ", ".join(n["alternatives"]))
    if n.get("is_summary"):
        parts.append("INPUT IS A SUMMARY (original excerpt retained as evidence)")
    return " | ".join(parts)


def select_examples(ds: Dataset, example_ids=None, case_ids=None) -> set[str] | None:
    """Example ids in a batch (None = no filter). Unknown ids raise, so a typo never yields a silently short batch."""
    if not example_ids and not case_ids:
        return None
    unknown = [e for e in (example_ids or []) if e not in ds.examples] + [c for c in (case_ids or []) if c not in ds.cases]
    if unknown:
        raise ValueError(f"unknown example/case ids: {unknown}")
    return {eid for eid, ex in ds.examples.items() if eid in set(example_ids or []) or ex.case_id in set(case_ids or [])}


def export_review_packet(ds: Dataset, out_dir: Path | str, only_unreviewed: bool = True,
                         example_ids: set[str] | None = None,
                         extra_flags: dict[str, list[str]] | None = None) -> tuple[Path, Path]:
    """Write review_packet.csv/.md. ``example_ids`` limits the packet to one batch; ``extra_flags`` adds per-example
    flags (e.g. ``afb audit`` check codes) to the ``automated_flags`` column."""
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    _issues, quality = validate_dataset(ds)
    rows, md = [], ["# Review packet", "",
                    "Reviewer: fill `decision` (accept/reject/revise), `reviewer`, `reviewed_at` (ISO date) in the CSV. "
                    "Check each quote against the source document, not just the extracted text.", ""]
    if any(e.data_origin.value == "synthetic_fixture" for e in ds.examples.values()):
        md.insert(1, "> **SYNTHETIC FIXTURE: not real filings; do not treat as research data.**\n")
    for ex in sorted(ds.examples.values(), key=lambda e: (e.task, e.example_id)):
        if only_unreviewed and ex.review_status != ReviewStatus.unreviewed:
            continue
        if example_ids is not None and ex.example_id not in example_ids:
            continue
        case = ds.cases.get(ex.case_id)
        ev_lines = []
        for eid in ex.evidence_ids:
            ev = ds.evidence.get(eid)
            if not ev:
                ev_lines.append(f"[{eid}] MISSING")
                continue
            src = ds.sources.get(ev.source_id)
            where = f"page {ev.page}" if ev.page else (ev.section or "")
            ev_lines.append(f"[{eid}|{ev.role.value}|{ev.quote_status.value}|{src.url if src and src.url else 'no-url'}|{where}] {ev.quote}")
        flags = ";".join(list(quality.get(ex.example_id, [])) + list((extra_flags or {}).get(ex.example_id, []))) or "none"
        rows.append({
            "example_id": ex.example_id, "task": ex.task, "case_id": ex.case_id,
            "issuer": case.issuer_name if case else "", "data_origin": ex.data_origin.value,
            "automated_flags": flags, "model_visible_input_json": json.dumps(ex.inputs, ensure_ascii=False),
            "proposed_label": "" if ex.proposed_label is None else str(ex.proposed_label).lower() if isinstance(ex.proposed_label, bool) else ex.proposed_label,
            "proposed_explanation": ex.proposed_explanation or "", "drafting_notes": _notes_text(ex),
            "supporting_evidence": "\n".join(ev_lines), **{c: "" for c in REVIEWER_COLUMNS},
        })
        md += [f"## {ex.example_id} ({ex.task}) - {case.issuer_name if case else ''}", f"- automated flags: {flags}",
               f"- proposed label: `{ex.proposed_label}` (UNREVIEWED draft)", f"- proposed explanation: {ex.proposed_explanation}",
               f"- drafting notes: {_notes_text(ex) or 'none'}",
               "", "**Model-visible prompt (exactly what the model would see):**", "", "```text",
               render_prompt(ex.task, ex.inputs), "```", "", "**Supporting evidence (NOT model-visible):**", ""]
        md += [f"- {l}" for l in ev_lines] + [""]
    csv_path, md_path = out / "review_packet.csv", out / "review_packet.md"
    with open(csv_path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(rows)
    atomic_write_text(md_path, "\n".join(md) + "\n")
    return csv_path, md_path


def _parse_label(task: str, raw: str):
    raw = raw.strip()
    if task in ("task1", "task2"):
        if raw.lower() in ("true", "false"):
            return raw.lower() == "true"
        raise ValueError(f"label must be true/false for {task}, got {raw!r}")
    if task == "task4":  # 'REVENUE:overstated; RECEIVABLES:overstated' or 'none' for the empty set
        from ..task4.accounts import parse_t4_label
        return parse_t4_label(raw)
    if raw in {c.value for c in FraudCategory}:
        return raw
    raise ValueError(f"label must be one of the five categories, got {raw!r}")


def _split_ids(raw: str) -> list[str]:
    return [x.strip() for x in raw.replace(";", ",").split(",") if x.strip()]


def _import_v1_row(ds: Dataset, n: int, row: dict) -> tuple[Review | None, str | None]:
    """Adjudication-sheet row (v1 fields). Strict: contradictions and missing required fields are errors."""
    raw_dec = (row.get("reviewer_decision") or "").strip().lower()
    if not raw_dec:
        return None, None
    eid = (row.get("example_id") or "").strip()
    if eid not in ds.examples:
        return None, f"row {n}: unknown example_id {eid!r}"
    if raw_dec not in V1_DECISION_MAP:
        return None, f"row {n}: reviewer_decision must be one of {sorted(V1_DECISION_MAP)}, got {raw_dec!r}"
    decision = V1_DECISION_MAP[raw_dec]
    ex = ds.examples[eid]
    name, when, bg = [(row.get(k) or "").strip() for k in ("reviewer_name", "reviewed_at", "reviewer_background")]
    if not (name and when and bg):
        return None, f"row {n}: reviewer_name, reviewed_at and reviewer_background are required (not fabricated; write 'not stated' if unknown)"
    if not _ISO_DATE.match(when):
        return None, f"row {n}: reviewed_at must be a full ISO date YYYY-MM-DD written by the reviewer, got {when!r}"
    meta: dict = {}
    for fld, allowed in (("annotation_supported", YES_NO), ("task_fit", TASK_FIT), ("input_evidence_sufficient", YES_NO)):
        v = (row.get(fld) or "").strip().lower()
        if v and v not in allowed:
            return None, f"row {n}: {fld} must be one of {sorted(allowed)}, got {v!r}"
        meta[fld] = v or None
    if decision == "accept":
        missing = [k for k, v in meta.items() if v is None]
        if missing:
            return None, f"row {n}: 'approve' requires {missing}"
        if meta["annotation_supported"] == "no" or meta["task_fit"] == "out_of_scope":
            return None, f"row {n}: cannot 'approve' when annotation_supported=no or task_fit=out_of_scope"
    ids = _split_ids(row.get("supporting_evidence_ids") or "")
    bad = [i for i in ids if i not in ds.evidence]
    if bad:
        return None, f"row {n}: unknown supporting_evidence_ids {bad}"
    label_raw = (row.get("reviewer_label") or "").strip()
    expl = (row.get("reviewer_explanation") or "").strip() or None
    lab = None
    if label_raw:
        try:
            lab = _parse_label(ex.task, label_raw)
        except ValueError as exc:
            return None, f"row {n}: {exc}"
    if decision == "accept":
        if (lab is not None and lab != ex.proposed_label) or expl is not None:
            return None, f"row {n}: 'approve' cannot change the proposed label/explanation; use 'revise'"
        lab = expl = None
        if ex.proposed_label is None:
            return None, f"row {n}: nothing proposed to approve; use 'revise' with reviewer_label"
    elif decision == "revise" and lab is None and expl is None:
        return None, f"row {n}: 'revise' needs reviewer_label and/or reviewer_explanation"
    rid = make_id("rev", eid, name, when, decision)
    if rid in ds.reviews:
        return None, None
    return Review(review_id=rid, example_id=eid, reviewer=name, reviewed_at=when, decision=decision,  # type: ignore[arg-type]
                  label_override=lab, explanation_override=expl, notes=(row.get("reviewer_comment") or "").strip(),
                  imported_at=utc_now_iso(), supporting_evidence_ids=ids, reviewer_background=bg,
                  reviewer_comment=(row.get("reviewer_comment") or "").strip(), **meta), None


def import_reviews(ds: Dataset, csv_path: Path | str) -> tuple[list[Review], list[str]]:
    """Parse a reviewer-filled CSV (legacy columns or the v1 adjudication sheet). Returns (new reviews, errors).
    Nothing is applied yet. Blind first-pass sheets are NOT approvals and are refused."""
    new: list[Review] = []
    errs: list[str] = []
    with open(csv_path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        fields = reader.fieldnames or []
        if "sheet_type" in fields:
            rows = list(reader)
            kinds = {(r.get("sheet_type") or "").strip() for r in rows}
            if "blind_first_pass" in kinds:
                return [], ["this is a BLIND first-pass sheet: it records independent judgments for comparison and is never imported as an approval; "
                            "import the adjudication sheet instead"]
            for n, row in enumerate(rows, 2):
                rev, err = _import_v1_row(ds, n, row)
                if err:
                    errs.append(err)
                elif rev:
                    new.append(rev)
            return new, errs
        for n, row in enumerate(reader, 2):
            decision = (row.get("decision") or "").strip().lower()
            if not decision:
                continue  # unreviewed: leave as is
            eid = (row.get("example_id") or "").strip()
            if eid not in ds.examples:
                errs.append(f"row {n}: unknown example_id {eid!r}")
                continue
            if decision not in DECISIONS:
                errs.append(f"row {n}: decision must be one of {sorted(DECISIONS)}, got {decision!r}")
                continue
            reviewer, when = (row.get("reviewer") or "").strip(), (row.get("reviewed_at") or "").strip()
            if not reviewer or not when:
                errs.append(f"row {n}: reviewer and reviewed_at are required when decision is set (not fabricated)")
                continue
            ex = ds.examples[eid]
            try:
                lab = _parse_label(ex.task, row["label_override"]) if (row.get("label_override") or "").strip() else None
            except ValueError as exc:
                errs.append(f"row {n}: {exc}")
                continue
            expl = (row.get("explanation_override") or "").strip() or None
            if decision == "accept" and (lab is not None or expl is not None):
                errs.append(f"row {n}: overrides given with 'accept'; use 'revise'")
                continue
            if decision == "revise" and lab is None and expl is None:
                errs.append(f"row {n}: 'revise' needs label_override and/or explanation_override")
                continue
            if decision in ("accept", "revise") and lab is None and ex.proposed_label is None:
                errs.append(f"row {n}: no proposed label to accept; provide label_override with 'revise'")
                continue
            rid = make_id("rev", eid, reviewer, when, decision)
            if rid in ds.reviews:
                continue
            try:
                new.append(Review(review_id=rid, example_id=eid, reviewer=reviewer, reviewed_at=when, decision=decision,  # type: ignore[arg-type]
                                  label_override=lab, explanation_override=expl, notes=(row.get("notes") or "").strip(),
                                  imported_at=utc_now_iso()))
            except Exception as exc:
                errs.append(f"row {n}: {exc}")
    return new, errs


def apply_reviews(ds: Dataset, reviews: list[Review]) -> None:
    """Record reviews and update example status/gold fields. Latest review per example wins."""
    for r in reviews:
        ds.reviews[r.review_id] = r
    for eid in {r.example_id for r in reviews}:
        ex = ds.examples[eid]
        latest = ds.reviews_for(eid)[-1]
        upd: dict = {}
        if latest.decision == "reject":
            upd = {"review_status": ReviewStatus.rejected, "gold_label": None, "gold_explanation": None}
        elif latest.decision == "escalate":
            upd = {"review_status": ReviewStatus.escalated, "gold_label": None, "gold_explanation": None}
        else:
            upd = {
                "review_status": ReviewStatus.accepted,
                "gold_label": latest.label_override if latest.label_override is not None else ex.proposed_label,
                "gold_explanation": latest.explanation_override if latest.explanation_override is not None else ex.proposed_explanation,
            }
        ds.examples[eid] = TaskExample.model_validate({**ex.model_dump(mode="json"), **{k: (v.value if hasattr(v, "value") else v) for k, v in upd.items()}})
