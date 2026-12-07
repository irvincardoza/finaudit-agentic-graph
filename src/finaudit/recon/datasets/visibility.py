"""Per-example evidence visibility: explicit allowlists, fail-closed prompt rendering, leak scan.

Rules
* An evidence record's visibility is a property of the (example, evidence) PAIR (``EvidenceLink``), not of the evidence:
  the same SEC passage may be model input for one example and hidden support for another.
* Every evidence id cited by an example needs an explicit link. Missing/unknown/orphan links FAIL CLOSED (validation error ->
  the example is excluded from every run; ``render_guarded_prompt`` raises).
* The model-visible text is RE-ASSEMBLED from the allowlisted (visible) links only and must equal ``example.inputs``; anything
  else in ``inputs`` is rejected.
* Labels, gold/proposed explanations, review notes, drafting notes, case metadata and hidden-evidence text are scanned against
  the model-visible text; a hit is an error.
"""
from __future__ import annotations

import re
from typing import Any

from ..extraction.quotes import normalize_quote
from ..models.prompts import TASK3_LABELS, render_prompt
from ..schemas import (Evidence, EvidenceLink, EvidenceRole, ExampleEvidenceRole, ExampleVisibility, TaskExample)
from .issues import Issue
from .store import Dataset

JOIN = " [...] "
FREE_FIELD = {"task1": "management_attribution", "task2": "passage", "task3": "misconduct_description"}
MIN_SECRET_LEN = 25  # shortest string treated as answer-revealing
MIN_SENTENCE_LEN = 40
DERIVE_VERSION = "derive_links:v1"


class VisibilityError(RuntimeError):
    """Raised when a prompt cannot be rendered safely (unknown visibility, hidden text in input, inputs not from the allowlist)."""


def _n(s: str) -> str:
    return normalize_quote(re.sub(r"\s+", " ", s)).lower()


def _ws(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def _numeric_leaves(obj: Any):
    if isinstance(obj, dict):
        for v in obj.values():
            yield from _numeric_leaves(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from _numeric_leaves(v)
    elif isinstance(obj, (int, float)) and not isinstance(obj, bool):
        yield abs(int(obj))


def classify_visibility(ex: TaskExample, ev: Evidence) -> tuple[ExampleVisibility, str | None]:
    """Deterministic heuristic used ONLY by derive_links (migration). Returns (visibility, input field)."""
    q = _ws(ev.quote)
    for fld, v in ex.inputs.items():
        if isinstance(v, str) and q in _ws(v):
            return ExampleVisibility.visible, fld
    if ex.task == "task1":
        nums = {n for n in _numeric_leaves(ex.inputs) if n >= 1000}
        if any(f"{n:,}" in ev.quote for n in nums):
            return ExampleVisibility.partial, "financials"
    return ExampleVisibility.hidden, None


def derive_links(ds: Dataset) -> dict[str, EvidenceLink]:
    """Deterministically derive explicit links for every example from its inputs. The result is then re-verified by ``check_visibility``."""
    out: dict[str, EvidenceLink] = {}
    for ex in ds.examples.values():
        for pos, eid in enumerate(ex.evidence_ids):
            ev = ds.evidence.get(eid)
            if ev is None:
                continue
            vis, fld = classify_visibility(ex, ev)
            if vis == ExampleVisibility.hidden:
                role = ExampleEvidenceRole.explanation_support if ev.role == EvidenceRole.explanation_support else ExampleEvidenceRole.label_support
                note = "" if ev.role != EvidenceRole.input_source else "stored role is input_source (used as input for another example); hidden here"
            else:
                role, note = ExampleEvidenceRole.model_input, ""
            lid = f"lnk_{ex.example_id}__{eid}"
            out[lid] = EvidenceLink(link_id=lid, example_id=ex.example_id, evidence_id=eid, example_role=role, visibility=vis, field=fld, position=pos,
                                    derived_by=DERIVE_VERSION, note=note)
    return out


# ------------------------------------------------------------------------------------------ allowlist
def allowlisted_inputs(ds: Dataset, ex: TaskExample) -> dict[str, Any]:
    """Model-visible inputs rebuilt from visible links only (text fields) + the example's structured Task 1 figures."""
    links = ds.links_for(ex.example_id)
    fld = FREE_FIELD[ex.task]
    segs = [ds.evidence[l.evidence_id] for l in links if l.visibility == ExampleVisibility.visible and l.field == fld and l.evidence_id in ds.evidence]
    segs.sort(key=lambda e: next(l.position for l in links if l.evidence_id == e.evidence_id))
    inputs: dict[str, Any] = {fld: JOIN.join(_ws(e.quote) for e in segs)}
    if ex.task == "task1":
        inputs["reported_financials"] = ex.inputs.get("reported_financials")
        inputs["restated_financials"] = ex.inputs.get("restated_financials")
    return inputs


def _secret_strings(ds: Dataset, ex: TaskExample) -> list[tuple[str, str]]:
    """Strings that must never appear in the model-visible text, with a description of where they come from."""
    out: list[tuple[str, str]] = []

    def add(kind: str, text: Any) -> None:
        if isinstance(text, str) and len(_n(text)) >= MIN_SECRET_LEN:
            out.append((kind, text))

    for name in ("proposed_explanation", "gold_explanation"):
        add(name, getattr(ex, name))
    for k, v in (ex.extra or {}).items():
        stack = [v]
        while stack:
            x = stack.pop()
            if isinstance(x, str):
                add(f"example.extra.{k}", x)
            elif isinstance(x, dict):
                stack.extend(x.values())
            elif isinstance(x, list):
                stack.extend(x)
    for r in ds.reviews_for(ex.example_id):
        for name in ("notes", "reviewer_comment", "explanation_override"):
            add(f"review.{name}", getattr(r, name))
    case = ds.cases.get(ex.case_id)
    if case:
        add("case.summary", case.summary)
        for k, v in (case.extra or {}).items():
            if isinstance(v, str):
                add(f"case.extra.{k}", v)
    for l in ds.links_for(ex.example_id):
        ev = ds.evidence.get(l.evidence_id)
        if ev is None or l.visibility != ExampleVisibility.hidden:
            continue
        add(f"hidden evidence {ev.evidence_id} (quote)", ev.quote)
        for sent in re.split(r"(?<=[.;:])\s+", _ws(ev.quote)):
            if len(_n(sent)) >= MIN_SENTENCE_LEN:
                out.append((f"hidden evidence {ev.evidence_id} (sentence)", sent))
        add(f"hidden evidence {ev.evidence_id} (note)", ev.note)
    return out


def check_visibility(ds: Dataset, ex: TaskExample) -> list[Issue]:
    """Validation of one example's explicit visibility. All codes are errors (exclusions)."""
    ref, issues = ex.example_id, []
    links = ds.links_for(ex.example_id)
    by_ev = {l.evidence_id: l for l in links}
    for eid in ex.evidence_ids:
        if eid not in by_ev:
            issues.append(Issue("error", "visibility_unknown", ref, f"evidence {eid} has no explicit per-example visibility link (fail closed)"))
    for l in links:
        if l.evidence_id not in ex.evidence_ids:
            issues.append(Issue("error", "visibility_orphan_link", ref, f"link {l.link_id} names evidence not cited by the example"))
    if any(i.code == "visibility_unknown" for i in issues):
        return issues
    text_all = _n(" ".join(v for v in ex.inputs.values() if isinstance(v, str)))
    for l in links:
        ev = ds.evidence.get(l.evidence_id)
        if ev is None:
            issues.append(Issue("error", "visibility_orphan_link", ref, f"link {l.link_id}: unknown evidence"))
            continue
        shown = _n(ev.quote) in text_all
        if l.visibility == ExampleVisibility.visible and (l.field not in ex.inputs or _n(ev.quote) not in _n(str(ex.inputs.get(l.field, "")))):
            issues.append(Issue("error", "visibility_claim_false", ref, f"{l.evidence_id} is declared visible in field {l.field!r} but its quote is not in that input"))
        if l.visibility == ExampleVisibility.hidden and shown:
            issues.append(Issue("error", "hidden_evidence_in_input", ref, f"{l.evidence_id} is declared hidden but its full quote appears in the model-visible input"))
        if l.visibility == ExampleVisibility.partial and ex.task != "task1":
            issues.append(Issue("error", "visibility_partial_not_task1", ref, f"{l.evidence_id}: 'partial' is only meaningful for Task 1 figures"))
    # allowlist reassembly must reproduce the text input exactly
    try:
        allow = allowlisted_inputs(ds, ex)
    except (StopIteration, KeyError) as exc:
        issues.append(Issue("error", "input_not_from_allowlist", ref, f"cannot rebuild input from allowlist: {exc!r}"))
        return issues
    fld = FREE_FIELD[ex.task]
    if _ws(str(allow[fld])) != _ws(str(ex.inputs.get(fld, ""))):
        issues.append(Issue("error", "input_not_from_allowlist", ref, f"field {fld!r} is not exactly the join of its visible allowlisted evidence"))
    if ex.task == "task1":
        shown_quotes = " ".join(ds.evidence[l.evidence_id].quote for l in links if l.visibility != ExampleVisibility.hidden and l.evidence_id in ds.evidence)
        for n in sorted({n for n in _numeric_leaves(ex.inputs) if n >= 1000}):
            if f"{n:,}" not in shown_quotes:
                issues.append(Issue("error", "input_not_from_allowlist", ref, f"figure {n:,} is not in any allowlisted (visible/partial) evidence"))
    # answer-revealing strings
    for kind, s in _secret_strings(ds, ex):
        if _n(s) in text_all:
            issues.append(Issue("error", "answer_revealing_text_in_input", ref, f"text from {kind} appears in the model-visible input"))
            break
    lab = ex.gold_label if ex.gold_label is not None else ex.proposed_label
    if ex.task == "task3":
        for t in TASK3_LABELS:
            if t in " ".join(str(v) for v in ex.inputs.values()):
                issues.append(Issue("error", "label_identifier_in_input", ref, f"input contains label identifier {t}"))
    elif isinstance(lab, bool):
        for key in ("attribution_correct", "is_misleading"):
            if key in text_all:
                issues.append(Issue("error", "label_identifier_in_input", ref, f"input contains output key {key}"))
    return issues


def render_guarded_prompt(ds: Dataset, ex: TaskExample) -> str:
    """The ONLY prompt path for runs: checks the example's explicit visibility, then renders from the allowlist-rebuilt inputs."""
    errs = [i for i in check_visibility(ds, ex) if i.severity == "error"]
    if errs:
        raise VisibilityError(f"{ex.example_id}: " + "; ".join(f"{i.code}: {i.message}" for i in errs))
    return render_prompt(ex.task, {**ex.inputs, **allowlisted_inputs(ds, ex)})
