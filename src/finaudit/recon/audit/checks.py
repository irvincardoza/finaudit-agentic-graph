"""Per-example deterministic audit checks.

Each check returns findings ``{code, severity, message}`` (severity: error | warning | info). They are
review aids: a reviewer still decides. Checks:

* Task 1: arithmetic of restatement bridges in the evidence; growth-survives-restatement; mixed period
  lengths; unmatched items; explanation numbers backed by inputs/evidence; direction of bridge
  components named in the explanation.
* Task 2: does the enforcement record itself quote the passage (strongest support for "misleading")?;
  decisive evidence outside the model input.
* Task 3: category cue overlap (definition keywords for several categories), keyword traps (e.g.
  "fictitious sales"), multi-mechanism orders whose other findings were not put in the input.
* All: "no fraud found" statements in the evidence; explanation amounts not found in any input/evidence.
"""
from __future__ import annotations

import re
from typing import Any

from ..datasets.store import Dataset
from ..schemas import EvidenceRole, SourceKind, TaskExample
from .financials import analyze_task1, flatten
from .numbers import extract_amounts, looks_like_table_row, parse_table_row, supported

# --- Task 3 category cues (from the Appendix D definitions + docs/recon/annotation/GUIDELINE.md) ---------------
CATEGORY_CUES: dict[str, list[str]] = {
    "REVENUE_TIMING": [r"revenue recogni", r"recogni\w* revenue", r"premature", r"fictitious sales?", r"bill[- ]and[- ]hold",
                       r"channel stuffing", r"side letter", r"persuasive evidence of an arrangement", r"pull\w* (forward|in)",
                       r"round[- ]trip", r"consignment", r"upfront recognition", r"before .{0,30}criteria"],
    "ACCOUNTING_ESTIMATE": [r"\breserves?\b", r"allowance", r"\bestimat", r"impairment", r"valuation allowance", r"useful li(fe|ves)",
                            r"depreciation", r"amortiz", r"percentage[- ]of[- ]completion", r"cost[- ]to[- ]cost", r"fair value",
                            r"judg(e)?ment", r"assumption"],
    "EARNINGS_SMOOTHING": [r"cookie[- ]jar", r"smooth", r"consensus", r"analysts?'? (estimates|expectations)", r"earnings targets?",
                           r"meet\w* .{0,25}(targets?|expectations|estimates)", r"\bEPS\b", r"earnings management", r"across periods"],
    "EXPENSE_DEFERRAL": [r"capitaliz", r"\bdefer", r"failed to (record|accrue)", r"unrecorded", r"understat\w* (expenses?|costs?|liabilit)",
                         r"delay\w* .{0,20}(impairment|recogni)", r"cost of (goods|products) sold", r"prepaid", r"rebates?",
                         r"cost savings"],
    "NARRATIVE_DISTORTION": [r"misleading (statements?|disclosures?)", r"misrepresent", r"materially misleading", r"omi(t|ssion)",
                             r"failed to disclose", r"told investors", r"touted", r"press release", r"non-GAAP", r"key performance",
                             r"circulation", r"disclosure violations?", r"public statements?"],
}
# phrases that appear verbatim in one definition but often describe a different mechanism (paper App. C.3.3)
KEYWORD_TRAPS = {r"fictitious sales?": "REVENUE_TIMING definition keyword; if the falsified figure is not a GAAP revenue line "
                                       "(e.g. circulation counts) guideline T3-R1 says NARRATIVE_DISTORTION",
                 r"cookie[- ]jar": "named in EARNINGS_SMOOTHING, but reserve manipulation is also ACCOUNTING_ESTIMATE (guideline T3-R2)",
                 r"impairment": "appears in BOTH ACCOUNTING_ESTIMATE ('impairment judgments') and EXPENSE_DEFERRAL "
                                "('delayed impairment recognition'); guideline T3-R3"}
NO_FRAUD_RE = re.compile(r"did not find that [^.]{0,60}fraud|no evidence of fraud|not (find|found) [^.]{0,40}fraud", re.I)
ADDITIONAL_FINDING_RE = re.compile(r"^\s*(In addition|Additionally|Separately|Also,)", re.I)
REDUCTION_WORDS = re.compile(r"\b(reduc\w*|decreas\w*|lower\w*|overstat\w*|cut|removed?|reversal|improperly recogni\w*)\b", re.I)
OFFSET_RE = re.compile(r"\b(?:partly |partially )?offset\b|\bwhile\b|\bbut\b", re.I)
STOP = set("a an and the of to in for on by with as at from or that this these those is was were be been are its it their "
           "which who than other revenue revenues net total".split())
MONTHS = set("january february march april may june july august september october november december".split())


def _f(code: str, severity: str, message: str, **extra: Any) -> dict[str, Any]:
    return {"code": code, "severity": severity, "message": message, **extra}


def _stem(t: str) -> str:
    t = t.lower()
    for suf in ("ies", "es", "s", "ed", "ing"):
        if len(t) > 4 and t.endswith(suf):
            return t[: -len(suf)]
    return t


def _tokens(s: str) -> list[str]:
    return [_stem(t) for t in re.findall(r"[A-Za-z0-9]+", s.replace("’", "'"))]


def shared_content_ngrams(a: str, b: str, n: int = 5, min_content: int = 3) -> list[str]:
    """Shared word n-grams (light stemming) with >= ``min_content`` content tokens (no stopwords, numbers, months)."""
    def grams(s: str) -> set[tuple[str, ...]]:
        t = _tokens(s)
        return {tuple(t[i:i + n]) for i in range(len(t) - n + 1)}
    out = []
    for g in grams(a) & grams(b):
        content = [w for w in g if w not in STOP and w not in MONTHS and not w.isdigit()]
        if len(content) >= min_content:
            out.append(" ".join(g))
    return sorted(out)


def category_cues(text: str) -> dict[str, list[str]]:
    hits: dict[str, list[str]] = {}
    for cat, pats in CATEGORY_CUES.items():
        found = sorted({m.group(0).lower() for p in pats for m in re.finditer(p, text, re.I)})
        if found:
            hits[cat] = found
    return hits


def _sentences(text: str) -> list[str]:
    return [s for s in re.split(r"(?<=[.;])\s+", text) if s.strip()]


def _bridge_header(text: str, char_start: int | None) -> list[str] | None:
    """Find the pipe-separated header row (As Previously Reported | ... | As Restated) above a table row."""
    if char_start is None:
        return None
    before = text[:char_start].splitlines()[-14:]
    for line in reversed(before):
        if "|" in line and re.search(r"previously reported|as restated|adjustment", line, re.I):
            return [c.strip() for c in line.split("|") if c.strip()]
    return None


def bridge_components(ds: Dataset, ev_id: str) -> list[dict[str, Any]]:
    """Parse a restatement-bridge row (reported, adjustments..., restated) and its column headers.

    Handles side-by-side groups (e.g. three-month and nine-month bridges in one table). Returns one dict per group.
    """
    ev = ds.evidence.get(ev_id)
    if ev is None or not looks_like_table_row(ev.quote):
        return []
    row = parse_table_row(ev.quote)
    src = ds.sources.get(ev.source_id)
    text = ds.text_of(src) if src else None
    header = _bridge_header(text or "", ev.char_start)
    if not header or len(row.values) < 3 or len(header) != len(row.values):
        return []
    starts = [i for i, h in enumerate(header) if re.search(r"previously reported", h, re.I)]
    out = []
    for gi, i in enumerate(starts):
        j = next((k for k in range(i + 1, len(header)) if re.search(r"restated", header[k], re.I)
                  and not re.search(r"previously", header[k], re.I)), None)
        if j is None or j - i < 2:
            continue
        reported, restated = row.values[i], row.values[j]
        comps = [{"name": h, "value": v} for h, v in zip(header[i + 1:j], row.values[i + 1:j])]
        total = (reported or 0.0) + sum(c["value"] or 0.0 for c in comps)
        out.append({"evidence_id": ev_id, "label": row.label, "group": gi + 1, "n_groups": len(starts), "reported": reported,
                    "restated": restated, "components": comps,
                    "sum_check_ok": restated is not None and abs(total - restated) < 0.5, "computed_restated": total})
    return out


def _component_mentioned(name: str, sentence: str) -> bool:
    sig = [t for t in _tokens(name) if t not in STOP and len(t) > 2]
    if not sig:
        return False
    st = set(_tokens(sentence))
    need = sig if len(sig) <= 2 else sig[:2]
    return all(t in st for t in need)


def _evidence_numbers(ds: Dataset, ex: TaskExample) -> list[float]:
    pool: list[float] = []
    for eid in ex.evidence_ids:
        ev = ds.evidence.get(eid)
        if not ev:
            continue
        if looks_like_table_row(ev.quote):
            vals = [v for v in parse_table_row(ev.quote).values if v is not None]
            pool += vals
            pool += [a - b for i, a in enumerate(vals) for b in vals[i + 1:]]  # e.g. reported - restated
        pool += [a.value for a in extract_amounts(ev.quote)]
    return pool


def check_example(ds: Dataset, ex: TaskExample) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    expl = ex.proposed_explanation or ""
    ev_quotes = {eid: ds.evidence[eid] for eid in ex.evidence_ids if eid in ds.evidence}
    # ---- all tasks: "no fraud found"
    for eid, ev in ev_quotes.items():
        if NO_FRAUD_RE.search(ev.quote):
            out.append(_f("no_fraud_finding", "warning", f"evidence {eid} states that no fraud was found; the case may be an "
                          "error rather than fraudulent misreporting (guideline G4: boundary or exclude)", evidence_id=eid))
    # ---- explanation amounts vs inputs + evidence (+ computed Task 1 facts)
    pool = _evidence_numbers(ds, ex)
    visible_text = " ".join(str(v) for v in ex.inputs.values() if isinstance(v, str))
    pool += [a.value for a in extract_amounts(visible_text)]
    pool += list(flatten(ex.inputs).values())
    t1 = analyze_task1(ex.inputs) if ex.task == "task1" else None
    if t1:
        pool += t1.numeric_pool
    unsupported = [a.raw for a in extract_amounts(expl) if not a.is_percent and not supported(a, pool, (1.0, 1e3, 1e6, 1e9))]
    if unsupported:
        out.append(_f("explanation_amount_unsupported", "warning", f"proposed explanation states amount(s) {unsupported} that match "
                      "no number in the inputs, cited evidence or computed facts (possible arithmetic/period error)", amounts=unsupported))
    # ---- Task 1
    if t1:
        out += t1.flags
        bridges = [b for eid in ex.evidence_ids for b in bridge_components(ds, eid)]
        for b in bridges:
            eid = b["evidence_id"]
            grp = f" group {b['group']}/{b['n_groups']}" if b["n_groups"] > 1 else ""
            comp_txt = ", ".join(f"{c['name']} {c['value']:+,.0f}" for c in b["components"] if c["value"])
            out.append(_f("restatement_bridge", "info", f"{eid}{grp} ({b['label']}): reported {b['reported']:,.0f} -> restated "
                          f"{b['restated']:,.0f}; components: {comp_txt}", bridge=b))
            if not b["sum_check_ok"]:
                out.append(_f("bridge_sum_mismatch", "error", f"{eid}{grp}: reported + adjustments = {b['computed_restated']:,.0f} "
                              f"!= restated {b['restated']:,.0f}"))
            for s in _sentences(expl):
                s = OFFSET_RE.split(s)[0]  # "... partly offset by X (+9.4M)" describes X correctly as an increase
                if not REDUCTION_WORDS.search(s):
                    continue
                for c in b["components"]:
                    if c["value"] and c["value"] > 0 and _component_mentioned(c["name"], s):
                        out.append(_f("explanation_component_direction", "error",
                                      f"explanation cites '{c['name']}' as part of a reduction, but in {eid} that adjustment is "
                                      f"{c['value']:+,.0f} (it INCREASES {b['label'] or 'the item'})", component=c["name"]))
        hidden_bridge = any(ds.evidence[b["evidence_id"]].role != EvidenceRole.input_source for b in bridges)
        if hidden_bridge:
            out.append(_f("explanation_relies_on_hidden_bridge", "warning", "the restatement bridge (adjustment by cause) is only in "
                          "label-support evidence; the model sees totals, so a gold explanation naming the causes cannot be "
                          "derived from the input (keep it, but expect low ROUGE; guideline T1-R4)"))
    # ---- Task 2
    if ex.task == "task2":
        passage = ex.inputs.get("passage", "")
        cites = []
        for eid, ev in ev_quotes.items():
            src = ds.sources.get(ev.source_id)
            if ev.role == EvidenceRole.input_source and src and src.kind != SourceKind.aaer:
                continue
            g = shared_content_ngrams(passage, ev.quote)
            if g and ev.role != EvidenceRole.input_source:
                cites.append((eid, g[:3]))
        if ex.proposed_label is False:
            pass  # controls are judged by their control type below
        elif cites:
            out.append(_f("enforcement_record_quotes_passage", "info", "label-support evidence repeats wording of the passage "
                          f"({'; '.join(f'{e}: {g}' for e, g in cites)}): the enforcement record addresses THIS statement "
                          "(strong support for 'misleading', guideline T2-R1)", cites=[e for e, _ in cites]))
        else:
            out.append(_f("misleading_inferred_from_case", "warning", "no label-support evidence repeats the passage; 'misleading' "
                          "is inferred from the case as a whole, not from a finding about this statement (guideline T2-R2)"))
    # ---- matched controls (negatives): guideline T1-R7 / T2-R4
    control = (ex.extra or {}).get("control")
    expected_control_label = {"task1": True, "task2": False}.get(ex.task)
    if control:
        if expected_control_label is None or ex.proposed_label is not expected_control_label:
            out.append(_f("control_label_mismatch", "error", f"control example ({control}) must propose {expected_control_label} "
                          f"for {ex.task}, got {ex.proposed_label!r}"))
        else:
            out.append(_f("matched_control", "info", f"matched control '{control}' (negative); reviewer confirms the control "
                          "condition holds in the original document (T1-R7 / T2-R4)"))
    elif ex.task in ("task1", "task2") and ex.proposed_label is expected_control_label:
        out.append(_f("negative_without_control_type", "info", "negative example without extra.control; record how it was "
                      "constructed (T1-R3 / T1-R7 / T2-R4)"))
    # ---- Task 3
    if ex.task == "task3":
        text = ex.inputs.get("misconduct_description", "")
        cues = category_cues(text)
        if len(cues) > 1:
            out.append(_f("category_cue_overlap", "warning", "input contains definition cues for several categories: "
                          + "; ".join(f"{k}: {v}" for k, v in cues.items()), cues=cues))
        if ex.proposed_label and ex.proposed_label not in cues:
            out.append(_f("proposed_category_without_cues", "warning", f"no {ex.proposed_label} definition cue occurs in the input"))
        for pat, why in KEYWORD_TRAPS.items():
            if re.search(pat, text, re.I):
                out.append(_f("definition_keyword_trap", "info", f"'{pat}' present: {why}"))
        for eid, ev in ev_quotes.items():
            if ev.role != EvidenceRole.input_source and ADDITIONAL_FINDING_RE.search(ev.quote):
                out.append(_f("multi_mechanism_order", "warning", f"{eid} describes an ADDITIONAL finding of the same order that is not "
                              "in the input; the excerpt choice decides the label (guideline T3-R5)", evidence_id=eid))
    return out


def audit_dataset(ds: Dataset) -> dict[str, list[dict[str, Any]]]:
    return {eid: check_example(ds, ex) for eid, ex in sorted(ds.examples.items())}
