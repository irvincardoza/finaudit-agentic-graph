"""Comparability checks for XBRL company facts. Nothing here decides that a filing is a
restatement or that a later fact is a 'corrected' fact: such pairs are only CANDIDATES and every
comparison carries explicit reasons plus a human-review requirement.

Checked before two values may be compared: taxonomy, concept, unit, reporting start/end dates,
accession (must differ), filing order, and form (an amendment alone is not evidence of restatement).
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, Iterable


@dataclass(frozen=True)
class Fact:
    taxonomy: str
    concept: str
    unit: str
    start: str | None  # None for instant (balance-sheet) facts
    end: str
    val: float | int | str
    accn: str
    form: str | None = None
    filed: str | None = None
    fy: int | None = None
    fp: str | None = None
    frame: str | None = None


def extract_facts(companyfacts: dict[str, Any], taxonomy: str, concept: str) -> list[Fact]:
    node = companyfacts.get("facts", {}).get(taxonomy, {}).get(concept)
    if not node:
        return []
    out: list[Fact] = []
    for unit, items in (node.get("units") or {}).items():
        for it in items:
            out.append(Fact(taxonomy, concept, unit, it.get("start"), it["end"], it["val"], it["accn"],
                            it.get("form"), it.get("filed"), it.get("fy"), it.get("fp"), it.get("frame")))
    return out


def compare_facts(a: Fact, b: Fact) -> dict[str, Any]:
    """Compare ``a`` (earlier-filed, 'original') with ``b`` (later-filed). Returns a dict with
    status in {'comparable_candidate','unresolved'} and the list of reasons."""
    reasons: list[str] = []
    if a.taxonomy != b.taxonomy:
        reasons.append(f"taxonomy differs: {a.taxonomy} vs {b.taxonomy}")
    if a.concept != b.concept:
        reasons.append(f"concept differs: {a.concept} vs {b.concept}")
    if a.unit != b.unit:
        reasons.append(f"unit differs: {a.unit} vs {b.unit}")
    if a.start != b.start or a.end != b.end:
        reasons.append(f"reporting period differs: {a.start}..{a.end} vs {b.start}..{b.end}")
    if a.accn == b.accn:
        reasons.append("same accession: cannot be an original-vs-later pair")
    if not a.filed or not b.filed:
        reasons.append("filing date missing: order cannot be established")
    elif b.filed <= a.filed:
        reasons.append(f"second fact not filed after first ({a.filed} vs {b.filed})")
    notes = []
    if b.form and b.form.upper().endswith("/A"):
        notes.append("later fact is from an amended filing; an amendment is NOT by itself a restatement")
    notes.append("later-filed value is NOT assumed to be the corrected value; context/segment dimensions "
                 "and restatement disclosures must be checked by a reviewer")
    same_value = a.val == b.val
    return {
        "status": "unresolved" if reasons else "comparable_candidate",
        "reasons": reasons,
        "notes": notes,
        "value_changed": None if reasons else (not same_value),
        "requires_human_review": True,
        "a": asdict(a),
        "b": asdict(b),
    }


def candidate_pairs(facts: Iterable[Fact]) -> list[dict[str, Any]]:
    """All (earlier, later) pairs of facts for the same concept/unit/period filed in different
    accessions. Pairs with identical values are kept (value_changed=False) so unchanged periods are visible."""
    facts = sorted(facts, key=lambda f: (f.unit, f.start or "", f.end, f.filed or "", f.accn))
    pairs: list[dict[str, Any]] = []
    for i, a in enumerate(facts):
        for b in facts[i + 1:]:
            if (a.unit, a.start, a.end) != (b.unit, b.start, b.end) or a.accn == b.accn:
                continue
            pairs.append(compare_facts(a, b))
    return pairs
