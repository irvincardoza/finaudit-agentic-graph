"""Deterministic claim-level audit of stored model explanations. NO model call, NO network, NO gold or hidden evidence.

Scope = INPUT FAITHFULNESS only: is each sentence of an explanation (a) a statement present in the model-visible input, (b) a deterministic derivation
from it, (c) a model inference (partly supported, unverified) or (d) without identified support in that input? 'No identified support' is NOT proof of
falsity; external truth is never assessed here. Every row starts `review_status = unreviewed`; no human adjudication is invented.

Model-visible support corpus per example = the case input text, the Task 1 figures, the five Task 3 category definitions (those are in the prompt too, but
they are labelled as 'task definitions', never as case support) and, for condition B only, the structured-facts deltas (which are deterministic derivations of the figures).
"""
from __future__ import annotations

import itertools
import json
import re
from pathlib import Path
from typing import Any

from ..datasets.store import Dataset
from ..methods.structured_facts import EXCERPT_SEP, _measure_and_period, _spans_of_sentences, _flatten, _num
from ..models.prompts import TASK3_LABELS, TASK3_TEMPLATE
from .reanalysis import reparse_rows

PRIORITY_EXAMPLES = {"ex_case_bbsi_aaer3977_t1", "ex_case_mat_aaer4355_t1", "ex_case_sncr_aaer4302_t1", "ex_case_sncr_aaer4302_t2", "ex_case_rol_aaer4294_t2",
                     "ex_case_ups_aaer4542_t3", "ex_case_elan_aaer4537_t3", "ex_case_mat_aaer4355_t3"}
CLAIM_TYPES = ("numeric", "temporal", "causal", "accounting_mechanism", "intent", "other")
TYPE_PRIORITY = ("intent", "numeric", "temporal", "causal", "accounting_mechanism", "other")
SUPPORT_CLASSES = ("exact_source_statement", "deterministic_derivation", "model_inference", "no_identified_support")

STOP = set("the a an and or of to in on for with by as at is are was were be been being that this these those it its their his her from which who whom whose than then there "
           "also not no but if so such into over under about between because while during after before more most less any all both each other can could would should may might "
           "has have had do does did what when where how why will shall per via he she they them we you our your i".split())
_INTENT = re.compile(r"\b(deliberat\w*|intentional\w*|knowing\w*|wilful\w*|willful\w*|purposeful\w*|manipulat\w*|fraud\w*|conceal\w*|decepti\w*|scheme\w*|knew)\b", re.I)
_CAUSAL = re.compile(r"\b(because|due to|driven by|as a result|resulting|results? in|leading to|led to|caused?|therefore|thus|so that|attribut\w*|explain\w*|reflect\w*)\b", re.I)
_MECH = re.compile(r"\b(recogni[sz]\w*|accru\w*|amorti[sz]\w*|capitali[sz]\w*|defer\w*|reserve\w*|estimat\w*|impair\w*|valuation allowance|channel stuffing|liabilit\w*|"
                   r"classif\w*|provision\w*|expense\w*|revenue timing|timing|restat\w*|cost of goods)\b", re.I)
_VERDICT = re.compile(r"\b(definition|pattern|category|aligns? with|falls? (?:squarely )?(?:within|under)|fits?\b|(?:core issue|misconduct|error|case) (?:is|was) not|not (?:about|a case of))|" + "|".join(TASK3_LABELS), re.I)
_CONCLUSION = re.compile(r"^(therefore|thus|hence|overall|in conclusion|consequently)\b", re.I)
_MECH_NAMES = re.compile(r"\b(recogni[sz]\w* (?:of )?(?:the )?revenue|revenue recogni\w*|(?:prematurely )?recorded revenue|revenue timing|channel stuffing|bill[- ]and[- ]hold|cookie[- ]jar|capitali[sz]\w*|amorti[sz]\w*|valuation allowance|reserve releases?)\b", re.I)
_ERRORWORDS = re.compile(r"\b(erroneous\w*|inadvertent\w*|mistak\w*|error\w*|misclassif\w*)\b", re.I)
_NEG = re.compile(r"(?:\bno\b|\bnot\b|\bnor\b|\bwithout\b|\black\w*|\babsence of\b|\bneither\b)[^.;]{0,45}$", re.I)
_CONTRA = re.compile(r"\b(contradict\w*|contrary|inconsisten\w*|conflict\w*|misrepresent\w*|incorrect\w*|materially (?:incorrect|misleading))\b", re.I)
_ABSENCE = re.compile(r"\b(no (?:evidence|indication|contradictory|misleading|omitted|deceptive|distortion|fraudulent)|nothing|not (?:misleading|fraudulent)|without any|no .{0,30} (?:is|are) evident)\b", re.I)
_CUE_REF = re.compile(r"\b(cues?|flags?|annotation|unstated|structured facts?)\b", re.I)
_CHANGE_WORDS = re.compile(r"\b(rais\w*|increas\w*|decreas\w*|rose|fell|grew|declin\w*|drop\w*|contradict\w*|contrary|rise|reduc\w*|downward|upward)\b", re.I)
_COMPARE_GT = re.compile(r"\b(exceed\w*)\b", re.I)  # only the unambiguous verb is auto-checked; 'X higher than Y' is a difference expression and is NOT checked (abstain)
_COMPARE_LT = re.compile(r"(?!x)x", re.I)  # never matches
_NUM = re.compile(r"(?<![A-Za-z0-9_.])(?P<cur>\$)?\s?(?P<num>\d[\d,]*(?:\.\d+)?)(?:\s?(?P<unit>%|percent\b|million\b|billion\b|thousand\b|M\b|B\b|k\b))?")
_YEAR = re.compile(r"(?<![A-Za-z0-9])(?:FY\s?)?((?:19|20)\d{2})(?![\d,]*\d)")
_SCALE = {"million": 1e6, "m": 1e6, "billion": 1e9, "b": 1e9, "thousand": 1e3, "k": 1e3}


def stems(text: str) -> set[str]:
    return {w[:6] for w in re.findall(r"[a-z]{3,}", text.lower()) if w not in STOP}


_RANGE = re.compile(r"(\$?\d[\d,.]*)\s?[\u2013\u2014-]\s?(\$?\d[\d,.]*)\s?(million|billion|thousand|%)", re.I)


def extract_numbers(text: str) -> list[dict[str, Any]]:
    text = _RANGE.sub(lambda m: f"{m.group(1)} {m.group(3)} to {m.group(2)} {m.group(3)}", text)  # '$350-650 million' -> '$350 million to $650 million'
    out = []
    for m in _NUM.finditer(text):
        raw = m.group("num")
        try:
            v = float(raw.replace(",", ""))
        except ValueError:
            continue
        unit = (m.group("unit") or "").lower()
        if not unit and not m.group("cur") and re.fullmatch(r"(?:19|20)\d{2}", raw):
            continue  # bare year
        dec = len(raw.split(".")[1]) if "." in raw else 0
        if unit in ("%", "percent"):
            kind, val, tol = "percent", v, 10 ** -dec
        else:
            scale = _SCALE.get(unit, 1.0)
            kind = "usd" if (m.group("cur") or unit in _SCALE) else "raw"
            val, tol = v * scale, max(10 ** -dec * scale, abs(v * scale) * 0.0005)  # one unit of the last displayed digit: accepts rounding AND truncation
        out.append({"text": m.group(0).strip(), "value": val, "kind": kind, "tol": tol, "start": m.start()})
    return out


class Support:
    """Model-visible support index for one example (case input, figures, task definitions, optional B deltas)."""

    def __init__(self, ds: Dataset, example_id: str):
        ex = ds.examples[example_id]
        self.task, self.example = ex.task, ex
        field = {"task1": "management_attribution", "task2": "passage", "task3": "misconduct_description"}[ex.task]
        self.text = str(ex.inputs[field])
        self.sents: list[tuple[str, set[str], list[dict]]] = []
        pos = 0
        for part in self.text.split(EXCERPT_SEP):
            for a, b in _spans_of_sentences(part, 0):
                s = part[a:b]
                self.sents.append((s, stems(s), extract_numbers(s)))
            pos += len(part)
        self.definitions = TASK3_TEMPLATE[TASK3_TEMPLATE.index("(1)"):TASK3_TEMPLATE.index("Task:")] if ex.task == "task3" else ""
        self.def_stems = stems(self.definitions)
        from ..models.prompts import TASK1_TEMPLATE, TASK2_TEMPLATE
        self.instructions = {"task1": TASK1_TEMPLATE, "task2": TASK2_TEMPLATE, "task3": TASK3_TEMPLATE[:TASK3_TEMPLATE.index("(1)")] + TASK3_TEMPLATE[TASK3_TEMPLATE.index("Task:"):]}[ex.task]
        self.text_numbers = [n for _, _, ns in self.sents for n in ns]
        self.figures: list[dict[str, Any]] = []  # exact numeric leaves
        self.derived: list[dict[str, Any]] = []
        self.adjustments: list[dict[str, Any]] = []
        self.years = set(re.findall(r"(?:19|20)\d{2}", self.text))
        if ex.task == "task1":
            rep, res = _flatten(ex.inputs["reported_financials"]), _flatten(ex.inputs["restated_financials"])
            unit_k = "thousand" in json.dumps(ex.inputs["reported_financials"]).lower()
            f = 1000.0 if unit_k else 1.0
            for side, fl in (("reported", rep), ("restated", res)):
                for k, v in fl.items():
                    if _num(v):
                        self.figures.append({"item": k, "side": side, "raw": v, "usd": v * f})
                        self.years |= set(re.findall(r"(?:19|20)\d{2}", k))
            self.years |= set(re.findall(r"(?:19|20)\d{2}", json.dumps(ex.inputs["reported_financials"]) + json.dumps(ex.inputs["restated_financials"])))
            for k in rep:
                if k in res and _num(rep[k]) and _num(res[k]):
                    d = res[k] - rep[k]
                    self.adjustments.append({"item": k, "reported": rep[k], "restated": res[k], "usd_reported": rep[k] * f, "usd_restated": res[k] * f})
                    self.derived.append({"kind": "usd", "value": abs(d) * f, "formula": f"|restated - reported| for {k} (same period; restatement adjustment)"})
                    if rep[k]:
                        self.derived.append({"kind": "percent", "value": abs(d / rep[k] * 100), "formula": f"|restated - reported| / reported x 100 for {k}"})
            byms: dict[str, list[tuple[str, str, float]]] = {}
            for side, fl in (("reported", rep), ("restated", res)):
                for k, v in fl.items():
                    if _num(v):
                        ms, per = _measure_and_period(k)
                        byms.setdefault(f"{side}:{ms}", []).append((per or "", k, v))
            for key, lst in byms.items():
                for (p1, k1, v1), (p2, k2, v2) in itertools.combinations(lst, 2):
                    self.derived.append({"kind": "usd", "value": abs(v1 - v2) * f, "formula": f"|{k1} - {k2}| within the {key.split(':')[0]} version (period-over-period difference)"})
                    base = v1 if v1 else None
                    if base:
                        self.derived.append({"kind": "percent", "value": abs((v2 - v1) / v1 * 100), "formula": f"|{k2} - {k1}| / {k1} x 100 within the {key.split(':')[0]} version"})
        nums = self.text_numbers
        for a, b in itertools.permutations(range(len(nums)), 2):
            x, y = nums[a], nums[b]
            if x["kind"] == y["kind"] == "usd":
                self.derived.append({"kind": "usd", "value": abs(x["value"] - y["value"]), "formula": f"|{x['text']} - {y['text']}| (both stated in the input)"})
                if y["value"]:
                    self.derived.append({"kind": "percent", "value": x["value"] / y["value"] * 100, "formula": f"{x['text']} / {y['text']} x 100 (both stated in the input)"})
            if x["kind"] == "percent" and y["kind"] == "usd":
                self.derived.append({"kind": "usd", "value": x["value"] / 100 * y["value"], "formula": f"{x['text']} of {y['text']} (both stated in the input)"})

    def number_support(self, n: dict[str, Any]) -> tuple[str, str]:
        """('exact'|'derived'|'none', explanation). Units are normalised (thousands/millions/billions -> USD; percent kept separate)."""
        for t in self.text_numbers:
            if t["kind"] == n["kind"] and abs(t["value"] - n["value"]) <= max(n["tol"], t["tol"]):
                return "exact", f"stated in input as '{t['text']}'"
        for f in self.figures:
            for fld, kind in (("usd", "usd"), ("raw", "raw")):
                if n["kind"] in (kind, "raw" if kind == "usd" else kind) and abs(f[fld] - n["value"]) <= n["tol"]:
                    return "exact", f"input figure {f['item']} ({f['side']}) = {f['raw']:,}"
        for d in self.derived:
            if d["kind"] == n["kind"] and abs(d["value"] - n["value"]) <= n["tol"]:
                return "derived", d["formula"]
        return "none", "no equal figure in the input after unit normalisation, and not an arithmetic difference/ratio of input figures"

    def best_sentence(self, claim_stems: set[str]) -> tuple[str, float, str]:
        best, score, src = "", 0.0, "none"
        for s, st, _ in self.sents:
            if claim_stems:
                c = len(claim_stems & st) / len(claim_stems)
                if c > score:
                    best, score, src = s, c, "case input"
        if score < 0.3 and self.definitions and claim_stems:
            c = len(claim_stems & self.def_stems) / len(claim_stems)
            if c >= 0.3 and c > score:
                return "(task category definitions in the prompt; not case evidence)", c, "task definitions"
        return best, score, src

    def phrase_in_case(self, phrase: str) -> bool:
        """All content stems of the phrase occur together in ONE case-input sentence (so 'recognizing revenue' is found in 'recognized revenue')."""
        ps = stems(phrase)
        return bool(ps) and any(ps <= st for _, st, _ in self.sents)

    def term_in_case(self, rx: re.Pattern[str]) -> bool:
        return bool(rx.search(self.text)) or bool(rx.search(json.dumps(self.example.inputs.get("reported_financials", ""))))


def split_claims(explanation: str) -> list[str]:
    return [explanation[a:b].strip() for a, b in _spans_of_sentences(explanation, 0)]


def audit_claim(sup: Support, claim: str, condition: str) -> dict[str, Any]:
    types = []
    nums = extract_numbers(claim)
    verdict = bool(_VERDICT.search(claim))
    if _INTENT.search(claim):
        types.append("intent")
    if nums:
        types.append("numeric")
    if _YEAR.search(claim) or re.search(r"\b(fiscal|quarter|Q[1-4]|prior period|over multiple periods|year[- ]over[- ]year|FY\d)", claim, re.I):
        types.append("temporal")
    if _CAUSAL.search(claim):
        types.append("causal")
    if _MECH.search(claim):
        types.append("accounting_mechanism")
    if verdict and not nums:
        types = [t for t in types if t == "intent"]  # category-name / definition sentences are conclusions, not case claims
    if not types:
        types = ["other"]
    ctype = next(t for t in TYPE_PRIORITY if t in types)
    issues: list[tuple[str, str, str]] = []  # (rule, text, checkability)
    num_status = [(n, *sup.number_support(n)) for n in nums]
    for n, st, why in num_status:
        if st == "none":
            issues.append(("R1_number_without_identified_support", f"'{n['text']}': {why}", "mechanical"))
    # R2 stated comparison arithmetically false
    if len(nums) >= 2:
        for rx, op in ((_COMPARE_GT, ">"), (_COMPARE_LT, "<")):
            m = rx.search(claim)
            if m:
                before = [n for n in nums if n["start"] < m.start()]
                after = [n for n in nums if n["start"] > m.start()]
                if before and after and before[-1]["kind"] == after[0]["kind"]:
                    a, b = before[-1], after[0]
                    ok = a["value"] > b["value"] if op == ">" else a["value"] < b["value"]
                    if not ok:
                        issues.append(("R2_stated_comparison_is_arithmetically_false", f"claim says {a['text']} {'exceeds' if op == '>' else 'is below'} {b['text']}; normalised values {a['value']:,.0f} vs {b['value']:,.0f}", "mechanical"))
    # R3 is decided across sentences in build_packet (needs the next sentence); here only record whether this sentence holds a reported/restated pair of ONE period
    pair = None
    if sup.adjustments and len(nums) >= 2 and _CHANGE_WORDS.search(claim):
        for adj in sup.adjustments:
            hit_r = any(abs(n["value"] - adj["usd_reported"]) <= n["tol"] or abs(n["value"] - adj["reported"]) <= n["tol"] for n in nums if n["kind"] != "percent")
            hit_s = any(abs(n["value"] - adj["usd_restated"]) <= n["tol"] or abs(n["value"] - adj["restated"]) <= n["tol"] for n in nums if n["kind"] != "percent")
            if hit_r and hit_s:
                pair = adj
                break
    if pair is None and sup.task == "task1" and _CONTRA.search(claim) and re.search(r"restate", claim, re.I) and any(sup.number_support(n)[0] == "exact" and any(abs(t["value"] - n["value"]) <= n["tol"] for t in sup.text_numbers) for n in nums):
        pair = {"item": "the narrative's own stated figures", "reported": 0, "restated": 0, "_text_variant": True}
    # R4 intent term absent (negated mentions like 'no evidence of intentional ...' are denials, not claims, and are skipped) / R5 named mechanism absent
    skip_terms = verdict and not _INTENT.search(claim) or bool(_CONCLUSION.match(claim))
    if not verdict:
        for m in _INTENT.finditer(claim):
            if _NEG.search(claim[:m.start()]):
                continue
            stem = re.escape(m.group(0)[:6])
            if sup.term_in_case(re.compile(stem, re.I)):
                continue
            if re.search(stem, sup.definitions, re.I):
                where, chk = "appears in the task category definitions only (label vocabulary)", "mechanical (term) + domain review (inference)"
            elif re.search(stem, sup.instructions, re.I):
                where, chk = "appears in the task instructions only (echoes the task question)", "domain_review"
            else:
                where, chk = "appears nowhere in the prompt", "mechanical (term) + domain review (inference)"
            issues.append(("R4_intent_term_absent_from_case_input", f"'{m.group(0)}' not in the case input; {where}", chk))
            if _ERRORWORDS.search(sup.text):
                issues.append(("R9_intent_wording_while_input_uses_error_wording", f"the input describes the matter with error wording ('{_ERRORWORDS.search(sup.text).group(0)}') but the sentence says '{m.group(0)}'", "mechanical (terms) + domain review"))
            break
    if not verdict and not _CONCLUSION.match(claim):
        m = _MECH_NAMES.search(claim)
        if m and not _NEG.search(claim[:m.start()]) and not sup.phrase_in_case(re.sub(r"^prematurely ", "", m.group(0).lower())):
            where = "appears in the task category definitions" if re.search(re.escape(m.group(0).lower()[:10]), sup.definitions, re.I) else "appears nowhere in the prompt"
            issues.append(("R5_named_mechanism_not_stated_in_case_input", f"'{m.group(0)}' is not stated in the case input; {where}. The model may be inferring it from the incentives/facts described", "mechanical (term) + domain review (inference)"))
    # R6 year absent
    for y in re.findall(r"(?:19|20)\d{2}", claim):
        if y not in sup.years and y not in re.sub(r"[\s,]", "", sup.text):
            issues.append(("R6_period_not_in_input", f"year {y} not in the input", "mechanical"))
            break
    # R7 annotations cited as support (condition B only); R8 absence assertion
    if condition == "B" and re.search(r"\b(cues?|flags?)\b", claim, re.I):
        issues.append(("R7_cites_representation_annotations_as_support", "the sentence cites cue tags / flags (annotations added by condition B), not the case text, as support", "mechanical (term) + method review"))
    if _ABSENCE.search(claim) and not _CONCLUSION.match(claim):
        issues.append(("R8_absence_assertion_from_the_input_alone", "asserts that something is not present; the input alone cannot establish absence elsewhere (not proof of falsity either way)", "domain_review"))
    # support classification
    best, score, src = sup.best_sentence(stems(claim))
    if nums:
        sts = [s for _, s, _ in num_status]
        support = "no_identified_support" if "none" in sts else ("deterministic_derivation" if "derived" in sts else "exact_source_statement")
        basis = "; ".join(f"{n['text']}: {why}" for n, _, why in num_status)
        if support != "no_identified_support" and any(r.startswith("R3") or r.startswith("R2") for r, _, _ in issues):
            support, basis = "model_inference", basis + " (figures are in the input, but the relation the sentence draws is flagged)"
        if best:
            span = best
        else:
            span = next((why for _, st, why in num_status if st != "none"), "")
    else:
        if re.sub(r"\W+", " ", claim.lower()).strip() in re.sub(r"\W+", " ", sup.text.lower()):
            support, basis = "exact_source_statement", "sentence text appears verbatim in the input"
        elif score >= 0.8:
            support, basis = "exact_source_statement", f"near-verbatim: {score:.2f} of content stems found in one input sentence"
        elif score >= 0.3:
            support, basis = "model_inference", f"partial lexical overlap ({score:.2f}); paraphrase or inference, not verified"
        else:
            support, basis = "no_identified_support", f"best lexical overlap with any input sentence {score:.2f}"
        span = best
    if any(r.startswith(("R4", "R5")) for r, _, _ in issues) and support != "no_identified_support" and not nums:
        support = "model_inference"
    return {"numbers_checked": [{"text": n["text"], "status": st, "why": why} for n, st, why in num_status], "exact_output_claim": claim, "claim_type": ctype, "claim_types_all": sorted(set(types), key=TYPE_PRIORITY.index), "support_class": support, "support_basis": basis,
            "model_visible_support_span": span[:400], "support_source": src if not nums else ("case input / figures"), "support_overlap": round(score, 2),
            "candidate_issues": [{"rule": r, "detail": t, "checkability": c} for r, t, c in issues], "candidate_issue": " | ".join(f"{r}: {t}" for r, t, _ in issues),
            "checkability": ("mechanical" if any(c.startswith("mechanical") for _, _, c in issues) else ("domain_review" if issues else "none")),
            "review_status": "unreviewed", "reviewer": "", "reviewer_decision": "", "_pair": pair, "_contra": bool(_CONTRA.search(claim))}


def build_packet(ds: Dataset, runs: dict[str, Path | str], mode: str = "fence_tolerant") -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    cache: dict[str, Support] = {}
    for cond, run in runs.items():
        for r in reparse_rows(Path(run), mode):
            if not r["valid"]:
                rows.append({"response_id": f"{cond}:{r['example_id']}", "example_id": r["example_id"], "condition": cond, "priority": 0, "claim_id": f"{cond}:{r['example_id']}:invalid",
                             "exact_output_claim": "(response invalid under the parse mode; no claims audited)", "claim_type": "other", "support_class": "no_identified_support", "review_status": "unreviewed"})
                continue
            sup = cache.setdefault(r["example_id"], Support(ds, r["example_id"]))
            audited = [audit_claim(sup, c, cond) for c in split_claims(r["pred_explanation"])]
            for i, a in enumerate(audited):
                nxt = audited[i + 1] if i + 1 < len(audited) else None
                prv = audited[i - 1] if i > 0 else None
                msg = None
                if a["_pair"] and (a["_contra"] or (nxt and nxt["_contra"])):
                    adj = a["_pair"]
                    msg = ("a figure the input narrative states for a period-to-period change is said to be contradicted by the restated figures; reported-vs-restated figures differ only by same-period restatement adjustments. Same-period adjustment vs period-over-period change"
                           if adj.get("_text_variant") else
                           f"the pair ({adj['reported']:,} reported, {adj['restated']:,} restated) for {adj['item']} is a restatement adjustment of ONE period; the sentence "
                           "(or the next) uses contradiction wording against the narrative, whose change runs between periods. Same-period adjustment vs period-over-period change")
                elif prv and prv["_pair"] and not prv["_pair"].get("_text_variant") and a["_contra"] and not a["_pair"]:
                    adj = prv["_pair"]
                    msg = f"contradiction wording that rests on the previous sentence's reported/restated pair for {adj['item']} (a same-period restatement adjustment)"
                if msg:
                    a["candidate_issues"].append({"rule": "R3_same_period_restatement_adjustment_used_as_period_change", "detail": msg, "checkability": "mechanical (pattern) + reading of the input labels"})
                    a["candidate_issue"] = " | ".join(f"{x['rule']}: {x['detail']}" for x in a["candidate_issues"])
                    a["checkability"] = "mechanical"
                    if a["support_class"] in ("exact_source_statement", "deterministic_derivation"):
                        a["support_class"] = "model_inference"
            for i, a in enumerate(audited, 1):
                a.pop("_pair", None), a.pop("_contra", None)
                claim = a["exact_output_claim"]
                rows.append({"response_id": f"{cond}:{r['example_id']}", "example_id": r["example_id"], "condition": cond, "task": r["task"], "answer": r["pred_label"],
                             "priority": 1 if r["example_id"] in PRIORITY_EXAMPLES else 2, "claim_id": f"{cond}:{r['example_id']}:{i}", "sentence_index": i, **a})
    rows.sort(key=lambda x: (x["priority"], x["example_id"], x["condition"], x.get("sentence_index", 0)))
    return rows


def summarize(rows: list[dict[str, Any]]) -> dict[str, Any]:
    from collections import Counter
    by_cond: dict[str, Any] = {}
    for c in sorted({r["condition"] for r in rows}):
        rs = [r for r in rows if r["condition"] == c]
        by_cond[c] = {"responses": len({r["response_id"] for r in rs}), "claims": len(rs), "claim_types": dict(Counter(r["claim_type"] for r in rs)), "support_class": dict(Counter(r["support_class"] for r in rs)),
                      "claims_with_candidate_issue": sum(1 for r in rs if r.get("candidate_issue")), "issues_by_rule": dict(Counter(i["rule"].split("_")[0] for r in rs for i in r.get("candidate_issues", [])))}
    return by_cond


PACKET_FIELDS = ["response_id", "example_id", "condition", "priority", "claim_id", "exact_output_claim", "claim_type", "claim_types_all", "support_class", "support_basis",
                 "model_visible_support_span", "support_source", "candidate_issue", "checkability", "review_status", "reviewer", "reviewer_decision", "task", "answer", "sentence_index"]

RULES = {
    "R1_number_without_identified_support": ("reliable, automatic", "A number (after unit normalisation: thousands/millions/billions -> USD, percent kept separate, one unit of the last displayed digit allowed for rounding or truncation) equals no figure stated in the input and is not an arithmetic difference or ratio of input figures."),
    "R2_stated_comparison_is_arithmetically_false": ("reliable only for the verb 'exceeds'; other comparators abstain", "'X exceeds Y' with both numbers normalised to the same kind and X <= Y. 'X higher than Y' is a difference expression and is deliberately not checked."),
    "R3_same_period_restatement_adjustment_used_as_period_change": ("pattern is mechanical; whether it is an error needs a reading of the labels", "A reported/restated pair for ONE item and period is described with change wording and contradiction wording against the narrative (same or next sentence), or the narrative's own stated change is said to be contradicted by the restated figures."),
    "R4_intent_term_absent_from_case_input": ("term check reliable; whether intent is implied needs domain review", "An intent/manipulation word in the explanation (not negated) does not occur in the case input; says whether it occurs in the task definitions or task instructions."),
    "R5_named_mechanism_not_stated_in_case_input": ("term check reliable; mechanism inference needs domain review", "A named accounting mechanism (e.g. 'channel stuffing', 'revenue recognition') whose content words never co-occur in one case-input sentence."),
    "R6_period_not_in_input": ("reliable, automatic", "A year in the explanation appears nowhere in the input."),
    "R7_cites_representation_annotations_as_support": ("term check reliable; condition B only", "The explanation cites 'cues' or 'flags' (B's annotations) as support."),
    "R8_absence_assertion_from_the_input_alone": ("flag only; never a finding", "The explanation asserts absence of something ('no evidence of...'); the input alone cannot establish absence elsewhere. Not proof of falsity either way."),
    "R9_intent_wording_while_input_uses_error_wording": ("term check reliable; interpretation needs domain review", "An intent word is used while the input itself uses error wording ('erroneously', 'error', ...)."),
}


def write_packet(rows: list[dict[str, Any]], out_dir: Path | str) -> dict[str, Path]:
    import csv
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    p_csv, p_jsonl = out / "claim_audit_packet.csv", out / "claim_audit_packet.jsonl"
    with open(p_csv, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=PACKET_FIELDS, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: ("; ".join(v) if isinstance(v, list) else v) for k, v in r.items() if k in PACKET_FIELDS})
    with open(p_jsonl, "w", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    return {"csv": p_csv, "jsonl": p_jsonl}


def render_summary_md(rows: list[dict[str, Any]]) -> str:
    from collections import Counter
    S = summarize(rows)
    L = ["# Claim-audit packet: summary (deterministic; NO model call; every row `unreviewed`)", "",
         "REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES", "",
         f"{len({r['response_id'] for r in rows})} stored responses (A, B, C x 15 examples) -> {len(rows)} sentence-level claims. Fields: `response_id, example_id, condition, exact_output_claim, claim_type, model_visible_support_span, candidate_issue, review_status` (+ support class and basis). "
         "Rows are sorted priority 1 (the examples already identified as problematic: BBSI/Mattel/Synchronoss Task 1, Synchronoss and Rollins Task 2, UPS/Elanco/Mattel Task 3) then the rest.", "",
         "**Support classes** (input faithfulness only; the model-visible input = case text, Task 1 figures, for Task 3 the five category definitions): `exact_source_statement` (verbatim or near-verbatim, or every number equals an input figure); "
         "`deterministic_derivation` (every number is an arithmetic difference/ratio of input figures, formula in `support_basis`); `model_inference` (partly supported by overlap, or flagged: paraphrase or inference, unverified); "
         "`no_identified_support` (no support found: NOT proof of falsity). Claim types: numeric, temporal, causal, accounting_mechanism, intent, other (one primary type per sentence by the priority intent > numeric > temporal > causal > mechanism > other; all matched types in `claim_types_all`).", "",
         "| condition | responses | claims | by type | by support class | claims with a candidate issue |", "|---|---|---|---|---|---|"]
    for c, v in S.items():
        L.append(f"| {c} | {v['responses']} | {v['claims']} | {v['claim_types']} | {v['support_class']} | {v['claims_with_candidate_issue']} |")
    nums = Counter((r["condition"], n["status"]) for r in rows for n in r.get("numbers_checked", []))
    L += ["", "Numeric tokens by support status (units normalised): " + "; ".join(f"{c}: " + ", ".join(f"{s}={nums[(c, s)]}" for s in ("exact", "derived", "none")) for c in S), "",
          "**Do not read the per-condition counts as quality scores.** n = 15 per condition, the rules were written once and their precision against human judgement is unknown, several rules flag vocabulary that the task definitions themselves use, and explanation quality has not been adjudicated.", "",
          "## Rules (automation reliability)", "", "| rule | reliability | what it checks |", "|---|---|---|"]
    for k, (rel, what) in RULES.items():
        L.append(f"| {k} | {rel} | {what} |")
    L += ["", "## Review", "Open `claim_audit_packet.csv`; fill `reviewer`, `reviewer_decision` (e.g. supported / unsupported / needs_evidence / not_a_claim) and `review_status`. Nothing here is adjudicated; no human decision is invented.", ""]
    return "\n".join(L)
