"""Task 3 mechanism concept graph (proposed condition ``concepts``; deterministic, no model call).

Idea: the paper's five category definitions are lists of accounting MECHANISMS ("bill-and-hold", "reserve releases",
"delayed impairment", ...) and several of them overlap (reserves appear in ACCOUNTING_ESTIMATE and EARNINGS_SMOOTHING;
"fictitious sales" can be revenue or a narrative). Models make exactly those confusions. This module turns the
definitions into a small, fixed graph and annotates the case narrative with it before the single model call:

  nodes  MECHANISM concepts  (e.g. bill_and_hold, reserve_change, impairment)        -> each supports one category
         CONTEXT concepts    (e.g. earnings_target, postponed_loss, operational_metric) -> change the category of a
                                                                                          mechanism they co-occur with
  edges  supports:  mechanism -> category                       (from the paper's definition text, Appendix D)
         overrides: (mechanism, context) -> category             (from the annotation guideline T3-R1..R6)

``annotate(text)`` finds concepts with plain regular expressions over the model-visible narrative ONLY, keeps the exact
sentence each was found in, applies the override edges, and returns a hint block for the prompt. Nothing outside the
narrative is added (no labels, no evidence records, no other documents), so the input stays the paper's input.

Provenance rule: every trigger comes from the wording of the paper's definitions or the guideline, written before any
example was scored; ``GRAPH_VERSION`` + ``graph_hash()`` freeze it, and changing it means a new, re-reported condition.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any

from ..util import hash_obj

GRAPH_VERSION = "t3-concepts-v1.1"  # v1.1: generic false triggers removed (EBITDA expansion, analysts' consensus estimates)
CATS = ("REVENUE_TIMING", "ACCOUNTING_ESTIMATE", "EARNINGS_SMOOTHING", "EXPENSE_DEFERRAL", "NARRATIVE_DISTORTION")

# ---- MECHANISM nodes: id -> (category it supports, trigger regex, provenance) ----------------------------------------
MECHANISMS: dict[str, tuple[str, str, str]] = {
    # REVENUE_TIMING (paper def. 1)
    "premature_revenue": ("REVENUE_TIMING", r"(prematurely|improperly|early)\s+recogni[sz]\w*\s+(\w+\s+){0,3}revenue|revenue\s+(\w+\s+){0,4}(before|prior to)\s+(\w+\s+){0,6}(criteria|delivery|shipment|earned)|recogni[sz]\w*\s+revenue\s+(\w+\s+){0,6}(before|prematurely|early)|pull(ed|ing)?[- ](forward|in)", "def 1: premature revenue recognition"),
    "fictitious_sales": ("REVENUE_TIMING", r"fictitious\s+(sales|revenue|transactions?|customers?)|fake\s+(sales|revenue|invoices?)|sham\s+(sales|transactions?)|round[- ]trip", "def 1: fictitious sales"),
    "bill_and_hold": ("REVENUE_TIMING", r"bill[- ]and[- ]hold", "def 1: bill-and-hold transactions"),
    "channel_stuffing": ("REVENUE_TIMING", r"channel[- ]stuffing|stuff(ed|ing)\s+(the\s+)?(distribution\s+)?channel|unlimited\s+(right|rights)\s+(of|to)\s+return|consign\w*", "def 1: channel stuffing"),
    "revenue_overstated": ("REVENUE_TIMING", r"(overstat\w*|inflat\w*)\s+(its\s+|the\s+company\W?s\s+|reported\s+)?(\w+\s+){0,2}revenues?|revenues?\s+(were|was)\s+(materially\s+)?(overstated|inflated)|improper(ly)?\s+(\w+\s+){0,2}revenue\s+recognition|recogni[sz]\w*\s+revenue\s+(\w+\s+){0,3}improperly", "def 1: improper recognition of revenue"),
    # ACCOUNTING_ESTIMATE (paper def. 2)
    "reserve_change": ("ACCOUNTING_ESTIMATE", r"reserves?\b|allowances?\s+for\s+(loan|credit|doubtful|uncollectible)|loan\s+loss|credit\s+loss|accru(al|als|ed)\b", "def 2: reserve releases / allowance manipulation"),
    "estimate_judgment": ("ACCOUNTING_ESTIMATE", r"(?<!consensus )(?<!analysts’ )(?<!analysts' )(?<!analyst )(?<!consensus EPS )(?<!EPS )(?<!earnings )\bestimat\w+(?! of analysts)|assumptions?|valuation\s+(method|model|methodology)|fair\s+value|judg(e)?ments?|valuation\s+allowance", "def 2: discretionary estimates / judgments"),
    "impairment": ("ACCOUNTING_ESTIMATE", r"impair\w*|write[- ]?downs?|other[- ]than[- ]temporary", "def 2: impairment judgments"),
    "depreciation_life": ("ACCOUNTING_ESTIMATE", r"useful\s+li(fe|ves)|depreciation(?!\s+and\s+amortization\s*\()(?!,?\s+and\s+amortization\s+\(\W?EBITDA)|amortization\s+(period|estimate)", "def 2: depreciation or amortization estimate changes"),
    # EARNINGS_SMOOTHING (paper def. 3)
    "cookie_jar": ("EARNINGS_SMOOTHING", r"cookie[- ]jar|smooth\w*|bled\s+out|spread\s+(\w+\s+){0,3}(over|across)\s+(\w+\s+){0,2}(quarters|periods)", "def 3: cookie-jar reserves / smoothing"),
    # EXPENSE_DEFERRAL (paper def. 4)
    "capitalized_costs": ("EXPENSE_DEFERRAL", r"capitali[sz]\w*\s+(\w+\s+){0,3}(costs?|expenses?)|improper(ly)?\s+capitali[sz]", "def 4: improper capitalization of costs"),
    "unrecorded_liability": ("EXPENSE_DEFERRAL", r"fail\w*\s+to\s+(record|accrue|recogni[sz]e)\s+(\w+\s+){0,4}(liabilit\w*|expenses?|loss\w*|costs?)|(unrecorded|did\s+not\s+record)\s+(\w+\s+){0,3}(liabilit\w*|expenses?|loss\w*)", "def 4: failure to record liabilities"),
    "deferred_expense": ("EXPENSE_DEFERRAL", r"(defer\w*|delay\w*|postpon\w*)\s+(\w+\s+){0,4}(expenses?|costs?|losses?|impairments?|charges?)|understat\w*\s+(\w+\s+){0,3}(expenses?|costs?|cost\s+of\s+(goods|revenue|sales))|improperly\s+reduc\w*\s+(\w+\W?s?\s+){0,3}cost\s+of\s+(goods|revenue|sales)", "def 4: delaying / understating expenses or losses; T3-R6: premature cost reductions"),
    # NARRATIVE_DISTORTION (paper def. 5)
    "misleading_disclosure": ("NARRATIVE_DISTORTION", r"(fail\w*\s+to|did\s+not)\s+disclose|undisclosed|omi(t|tted|ssion)\w*|misleading\s+(statements?|disclosures?|press\s+releases?)|misrepresent\w*|press\s+releases?", "def 5: misleading disclosures / omission of material information"),
}

# ---- CONTEXT nodes: id -> (trigger regex, provenance) ----------------------------------------------------------------
CONTEXTS: dict[str, tuple[str, str]] = {
    "earnings_target": (r"consensus|analysts?\W?\s*(estimates?|expectations?)|(meet|hit|achieve|exceed)\w*\s+(\w+\s+){0,4}(targets?|guidance|estimates?|expectations?)|\bEPS\b|earnings\s+per\s+share", "T3-R2: tied to consensus EPS / targets"),
    "postponed_loss": (r"(known|existed|required)\s+(\w+\s+){0,6}(not\s+)?(recogni[sz]\w*|record\w*)\s+(until|in\s+a\s+later)|not\s+(timely\s+)?recogni[sz]\w*\s+until|delay\w*\s+(\w+\s+){0,3}(impairment|recognition)|fail\w*\s+to\s+timely", "T3-R3: a known loss postponed"),
    "operational_metric": (r"non[- ]GAAP|operational\s+metrics?|key\s+performance\s+(indicators?|metrics?)|backlog|same[- ]store|circulation|core\s+sales|subscribers|active\s+users", "T3-R1: falsified figure is an operational / non-GAAP metric"),
    "cost_reduction_early": (r"(supplier|vendor)\s+(\w+\s+){0,3}(rebates?|discounts?|credits?|contracts?)|cost\s+savings?|(reduce|reduc\w*)\s+(\w+\s+){0,2}cost\s+of\s+(goods|sales)", "T3-R6: premature recognition of cost reductions"),
}

# ---- OVERRIDE edges (guideline rules): (mechanism, context) -> (category, rule id) ----------------------------------
OVERRIDES: list[tuple[str, str, str, str]] = [
    ("reserve_change", "earnings_target", "EARNINGS_SMOOTHING", "T3-R2"),
    ("estimate_judgment", "earnings_target", "EARNINGS_SMOOTHING", "T3-R2"),
    ("impairment", "postponed_loss", "EXPENSE_DEFERRAL", "T3-R3"),
    ("fictitious_sales", "operational_metric", "NARRATIVE_DISTORTION", "T3-R1"),
    ("revenue_overstated", "operational_metric", "NARRATIVE_DISTORTION", "T3-R1"),
    ("premature_revenue", "cost_reduction_early", "EXPENSE_DEFERRAL", "T3-R6"),
]

_SENT = re.compile(r"(?<=[.!?])\s+(?=[A-Z(“\"])")


@dataclass
class Annotation:
    mechanisms: list[dict[str, Any]] = field(default_factory=list)   # {id, category, quote, provenance}
    contexts: list[dict[str, Any]] = field(default_factory=list)     # {id, quote, provenance}
    overrides: list[dict[str, Any]] = field(default_factory=list)    # {mechanism, context, category, rule}
    scores: dict[str, float] = field(default_factory=dict)
    suggestion: str | None = None

    def public(self) -> dict[str, Any]:
        return {"graph_version": GRAPH_VERSION, "mechanisms": self.mechanisms, "contexts": self.contexts,
                "overrides": self.overrides, "scores": self.scores, "suggestion": self.suggestion}


WINDOW = 90  # characters of narrative shown on each side of a match


def _first_sentence(sentences: list[str], pat: re.Pattern) -> str | None:
    """A short verbatim window of the first sentence that matches, cut at word boundaries."""
    for s in sentences:
        m = pat.search(s)
        if m:
            a, b = max(0, m.start() - WINDOW), min(len(s), m.end() + WINDOW)
            if a > 0:
                a = s.find(" ", a) + 1 or a
            if b < len(s):
                b = s.rfind(" ", m.end(), b) if s.rfind(" ", m.end(), b) > 0 else b
            return ("…" if a > 0 else "") + s[a:b].strip() + ("…" if b < len(s) else "")
    return None


def annotate(text: str) -> Annotation:
    """Concepts found in the narrative (with the first sentence each occurs in) and the category they point to.

    Scoring: each mechanism found adds 1 to its category; a mechanism found in the FIRST sentence that has any mechanism
    adds 0.5 more (T3-R5: the first-listed finding leads when impact is not stated); an override edge moves that
    mechanism's weight to the override category. NARRATIVE_DISTORTION counts only when no other mechanism is found, or
    when an override points to it (T3-R4: not a catch-all). Ties -> no suggestion.
    """
    sentences = [s for s in _SENT.split(text or "") if s.strip()]
    ann = Annotation()
    found: dict[str, str] = {}
    first_idx: dict[str, int] = {}
    for mid, (cat, rx, prov) in MECHANISMS.items():
        pat = re.compile(rx, re.I)
        q = _first_sentence(sentences, pat)
        if q:
            found[mid] = cat
            first_idx[mid] = next(i for i, s in enumerate(sentences) if pat.search(s))
            ann.mechanisms.append({"id": mid, "category": cat, "quote": q, "provenance": prov})
    ctx: set[str] = set()
    for cid, (rx, prov) in CONTEXTS.items():
        q = _first_sentence(sentences, re.compile(rx, re.I))
        if q:
            ctx.add(cid)
            ann.contexts.append({"id": cid, "quote": q, "provenance": prov})
    eff = dict(found)
    for mid, cid, cat, rule in OVERRIDES:
        if mid in found and cid in ctx:
            eff[mid] = cat
            ann.overrides.append({"mechanism": mid, "context": cid, "category": cat, "rule": rule})
    lead = min(first_idx.values()) if first_idx else None
    scores = {c: 0.0 for c in CATS}
    accounting = [m for m, c in eff.items() if c != "NARRATIVE_DISTORTION"]
    for mid, cat in eff.items():
        if cat == "NARRATIVE_DISTORTION" and accounting and not any(o["mechanism"] == mid for o in ann.overrides):
            continue
        scores[cat] += 1.0 + (0.5 if first_idx[mid] == lead else 0.0)
    ann.scores = {c: v for c, v in scores.items() if v}
    if ann.scores:
        best = max(ann.scores.values())
        top = [c for c, v in ann.scores.items() if v == best]
        ann.suggestion = top[0] if len(top) == 1 else None
    return ann


def hint_block(ann: Annotation, show_suggestion: bool = True) -> str:
    """The text added to the paper's Template 3 (before its 'Task:' line). Quotes are copied from the narrative."""
    if not ann.mechanisms and not ann.contexts:
        return ""
    lines = ["Automatically detected accounting concepts (deterministic phrase matching on the narrative above; "
             "may be incomplete or wrong, so verify against the narrative):"]
    for m in ann.mechanisms:
        lines.append(f'- {m["id"]} -> supports {m["category"]}: "{m["quote"]}"')
    for c in ann.contexts:
        lines.append(f'- context {c["id"]} ({c["provenance"]}): "{c["quote"]}"')
    for o in ann.overrides:
        lines.append(f'- rule {o["rule"]}: {o["mechanism"]} together with {o["context"]} -> {o["category"]}')
    if show_suggestion and ann.suggestion:
        lines.append(f"Concept-graph reading: {ann.suggestion} (a suggestion only; choose what the narrative supports).")
    return "\n".join(lines)


def graph_hash() -> str:
    return hash_obj({"v": GRAPH_VERSION, "m": MECHANISMS, "c": CONTEXTS, "o": OVERRIDES})
