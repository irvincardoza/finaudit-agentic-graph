"""Deterministic 'structured facts' representation of the SAME task-visible evidence the baseline prompt receives.

Design constraints (from the sprint brief)
* input = exactly the baseline's model-visible inputs (Task 1: figures + management explanation; Task 2: the passage only; Task 3: the supplied description);
* only task-relevant facts; every fact carries its source span (character offsets into the model-visible text field), verifiable by slicing;
* uncertainty is MARKED (``unstated``) rather than resolved: no inferred causal links, no judgement about correctness, no category;
* no LLM, no network: extraction cost is CPU only, additional inference calls = 0 (``EXTRA_INFERENCE_CALLS``); if this ever changes the calls must be added to the method budget;
* the cue lexicons below are fixed, generic financial-reporting vocabulary, are NOT mapped to labels, and are hashed (``LEXICON_SHA256``) into every run manifest.
  They were written after the author had seen the draft examples, so they must not be tuned on run results.

Two conditions are provided:
  ``structured_facts``      sentences (verbatim, lossless) + numbers + cue matches + derived figure deltas + ``unstated`` flags
  ``facts_format_control``  the SAME JSON wrapper with verbatim sentences and spans only (no annotations): separates 'JSON formatting' from 'annotations'.
"""
from __future__ import annotations

import json
import re
from typing import Any

from ..models.prompts import TASK3_LABELS
from ..util import hash_obj

METHOD_VERSION = "structured_facts_v2"
CONTROL_VERSION = "facts_format_control_v2"
EXTRA_INFERENCE_CALLS = 0
EXCERPT_SEP = " [...] "
from .completeness import COMPLETENESS_METHODS  # noqa: E402  (instruction conditions, Task 2 only)
from .probability import PROBABILITY_METHODS  # noqa: E402
from .t1_structure import T1S_METHODS  # noqa: E402  (Task 1 same-prompt evidence-structure ablation)
from .ccg_t1 import CCG_METHODS  # noqa: E402  (Task 1 Claim-Check graph, same-prompt design)
from .t3_guided import T3G_METHODS  # noqa: E402  (Task 3 guided prompt, frozen)
from .t12_guided import T12G_METHODS  # noqa: E402  (Task 1/2 guided prompts, frozen 2026-12-06)
METHODS = ("baseline", "structured_facts", "facts_format_control") + COMPLETENESS_METHODS + PROBABILITY_METHODS + T1S_METHODS + CCG_METHODS + T3G_METHODS + T12G_METHODS

# --- fixed generic lexicons: (cue_type -> regex alternatives). NOT label-mapped.
LEXICONS: dict[str, dict[str, list[str]]] = {
    "common": {
        "comparison": [r"increas\w*", r"decreas\w*", r"declin\w*", r"improv\w*", r"grew\w*", r"growth", r"higher", r"lower", r"compared (?:to|with)", r"versus", r"year[- ]over[- ]year", r"reduc\w*", r"rose", r"fell"],
        "causal": [r"due to", r"driven by", r"primarily", r"mainly", r"as a result of", r"attributable to", r"because", r"resulting from", r"result of", r"reflect\w*", r"partially offset"],
        "hedge_or_forward": [r"expect\w*", r"believe\w*", r"anticipat\w*", r"may", r"could", r"intend\w*", r"outlook", r"substantially all", r"approximately"],
        "non_gaap_or_adjusted": [r"non-gaap", r"adjusted", r"as adjusted", r"excluding", r"pro forma"],
        "reporting_period": [r"fiscal (?:year )?\d{4}", r"FY ?\d{2,4}", r"Q[1-4] ?\d{0,4}", r"(?:first|second|third|fourth) quarter", r"year ended [A-Z][a-z]+ \d{1,2}, \d{4}", r"quarter ended [A-Z][a-z]+ \d{1,2}, \d{4}", r"\b20\d{2}\b"],
    },
    "task3": {
        "actor": [r"chief (?:executive|financial|operating|accounting) officer", r"\bCEO\b", r"\bCFO\b", r"\bcontroller\b", r"senior (?:management|executives?)", r"\bexecutives?\b", r"\bofficers?\b", r"\bmanagement\b", r"the company", r"\bemployees?\b", r"\bauditors?\b", r"\bsuppliers?\b", r"\bcustomers?\b"],
        "action": [r"recogni[sz]\w*", r"record\w*", r"reduc\w*", r"capitali[sz]\w*", r"defer\w*", r"restat\w*", r"adjust\w*", r"reclassif\w*", r"accru\w*", r"approv\w*", r"direct\w*", r"report\w*", r"disclos\w*"],
        "accounting_object": [r"revenues?", r"sales", r"reserves?", r"allowances?", r"expenses?", r"costs?", r"inventor(?:y|ies)", r"impairment", r"liabilit\w+", r"accru\w+", r"earnings", r"net income", r"goodwill", r"receivables?", r"savings", r"rebates?", r"margins?", r"tax\w*", r"disclosures?", r"financial statements?"],
        "timing": [r"before", r"after", r"prematurely", r"period[- ]end", r"quarter\w*", r"later periods?", r"prior periods?", r"fiscal \w+", r"in advance", r"until"],
        "purpose": [r"to (?:meet|achieve|hit|reach|avoid)", r"targets?", r"earnings per share", r"EPS", r"guidance", r"expectations", r"analysts?", r"in order to"],
    },
}
LEXICON_SHA256 = hash_obj(LEXICONS)
_COMPILED: dict[str, dict[str, re.Pattern]] = {}


def _lex(task: str) -> dict[str, re.Pattern]:
    key = "task3" if task == "task3" else "common"
    if task not in _COMPILED:
        merged = {**LEXICONS["common"], **(LEXICONS["task3"] if task == "task3" else {})}
        _COMPILED[task] = {k: re.compile(r"(?<![A-Za-z0-9])(?:" + "|".join(v) + r")(?![A-Za-z0-9])", re.IGNORECASE) for k, v in merged.items()}
    return _COMPILED[task]


_NUM_RE = re.compile(r"(?P<cur>[$€£])?\s?(?P<num>\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)(?:\s?(?P<unit>%|percent|million|billion|thousand|bps))?", re.IGNORECASE)
_SENT_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9\"'(\[$])")
_ABBREV = re.compile(r"(?:\b(?:Inc|Co|Corp|Ltd|No|Nos|Mr|Ms|Mrs|Dr|U\.S|vs|etc|approx|Fig|Sec)\.|\b[A-Z]\.)$")
_SCALE = {"million": 1e6, "billion": 1e9, "thousand": 1e3}


def _spans_of_sentences(text: str, base: int) -> list[tuple[int, int]]:
    """Sentence spans over ``text`` (offsets shifted by ``base``); abbreviation-aware, deterministic, lossless up to whitespace."""
    out, start = [], 0
    for m in _SENT_SPLIT.finditer(text):
        if _ABBREV.search(text[start:m.start()]):
            continue
        out.append((start + base, m.start() + base))
        start = m.end()
    out.append((start + base, len(text) + base))
    return [(a, b) for a, b in out if text[a - base:b - base].strip()]


def split_excerpts(text: str) -> list[tuple[int, int]]:
    out, pos = [], 0
    for part in text.split(EXCERPT_SEP):
        out.append((pos, pos + len(part)))
        pos += len(part) + len(EXCERPT_SEP)
    return out


_MONTH_BEFORE = re.compile(r"(?:January|February|March|April|May|June|July|August|September|October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)\.? $")


def find_numbers(text: str, base: int) -> list[dict[str, Any]]:
    out = []
    for m in _NUM_RE.finditer(text):
        if m.group("num").isdigit() and not m.group("unit") and not m.group("cur") and _MONTH_BEFORE.search(text[:m.start("num")]):
            continue  # the day in a calendar date ("December 31"), not a figure; the date stays in the sentence text
        raw = m.group("num")
        try:
            v = float(raw.replace(",", ""))
        except ValueError:
            continue
        unit = (m.group("unit") or "").lower()
        # skip bare 4-digit years: they are period references, listed under the 'reporting_period' cue instead
        if not unit and not m.group("cur") and re.fullmatch(r"(?:19|20)\d{2}", raw):
            continue
        scaled = v * _SCALE.get(unit, 1.0) if unit not in ("%", "percent", "bps") else v
        out.append({"text": m.group(0).strip(), "span": [base + m.start() + (len(m.group(0)) - len(m.group(0).lstrip())), base + m.end()],
                    "value": scaled, "unit": ("percent" if unit in ("%", "percent") else unit or None), "currency": m.group("cur")})
    return out


def find_cues(text: str, base: int, task: str) -> dict[str, list[dict[str, Any]]]:
    out: dict[str, list[dict[str, Any]]] = {}
    for cue, rx in _lex(task).items():
        hits = [{"text": m.group(0), "span": [base + m.start(), base + m.end()]} for m in rx.finditer(text)]
        if hits:
            out[cue] = hits
    return out


def _sentences(text: str, task: str, annotate: bool) -> list[dict[str, Any]]:
    sents: list[dict[str, Any]] = []
    for ei, (ea, eb) in enumerate(split_excerpts(text), 1):
        for a, b in _spans_of_sentences(text[ea:eb], ea):
            s: dict[str, Any] = {"id": f"S{len(sents) + 1}", "excerpt": f"E{ei}", "span": [a, b], "text": text[a:b]}
            if annotate:
                nums = find_numbers(text[a:b], a)
                cues = find_cues(text[a:b], a, task)
                if nums:
                    s["numbers"] = nums
                if cues:
                    s["cues"] = cues
            sents.append(s)
    return sents


def _flatten(obj: Any, prefix: str = "") -> dict[str, Any]:
    if isinstance(obj, dict):
        return {k2: v2 for k, v in obj.items() for k2, v2 in _flatten(v, f"{prefix}{k}.").items()}
    if isinstance(obj, list):
        return {k2: v2 for i, v in enumerate(obj) for k2, v2 in _flatten(v, f"{prefix}{i}.").items()}
    return {prefix[:-1]: obj}


_PERIOD_RE = re.compile(r"(?i)^(?:fy\d{4}|q[1-4]_?\d{4}|(?:nine|six|three)_months_\d{4}|(?:19|20)\d{2})$")
_PERIOD_IN_KEY = re.compile(r"(?i)(?:^|[._])(fy\d{4}|q[1-4]_?\d{4}|(?:nine|six|three)_months_\d{4}|(?:19|20)\d{2})(?=$|[._])")
_UNIT_RE = re.compile(r"(?i)(usd[_ ](?:thousands|millions)|usd)")


def _num(x: Any) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def _measure_and_period(path: str) -> tuple[str, str | None]:
    segs = path.split(".")
    period = next((m.group(1) for m in (_PERIOD_IN_KEY.search(sg) for sg in segs) if m), None)
    keep = [sg for sg in segs if not _PERIOD_RE.match(sg)]
    measure = ".".join(keep)
    if period is None and keep:  # period embedded in a longer segment, e.g. nine_months_2017_valuation_allowance...
        m = re.match(r"(?i)^((?:nine|six|three)_months_\d{4}|q[1-4]_?\d{4}|fy\d{4})_(.+)$", keep[-1])
        if m:
            period, measure = m.group(1), ".".join([*keep[:-1], m.group(2)])
    return measure, period


def _unit_of(path: str, ctx: dict[str, Any]) -> str | None:
    m = _UNIT_RE.search(path)
    if m:
        return m.group(1).lower().replace(" ", "_")
    u = ctx.get("unit")
    return str(u).lower().replace(" ", "_") if isinstance(u, str) else None


def _split_leaves(side: Any) -> tuple[dict[str, Any], dict[str, str]]:
    """numeric leaves vs textual context leaves (e.g. 'unit', 'source')."""
    flat = _flatten(side)
    return ({k: v for k, v in flat.items() if _num(v)}, {k: str(v) for k, v in flat.items() if isinstance(v, str)})


def _figure_table(reported: Any, restated: Any, annotate: bool = True) -> tuple[list[dict[str, Any]], dict[str, Any], list[dict[str, str]]]:
    """Paired figure rows. A restatement-adjustment delta (restated minus originally reported, SAME measure, SAME period, SAME unit) is derived only
    when compatibility is established from the model-visible input itself; otherwise the delta is omitted and the reason is listed. Nothing is compared
    across different measures or periods, and no period-over-period growth figure is derived."""
    (n1, c1), (n2, c2) = _split_leaves(reported), _split_leaves(restated)
    rows, omitted = [], []
    for k in sorted(set(n1) | set(n2)):
        a, b = n1.get(k), n2.get(k)
        row: dict[str, Any] = {"item": k, "reported": a, "restated": b}
        if annotate:
            if a is None or b is None:
                omitted.append({"item": k, "reason": "present on only one side"})
            else:
                measure, period = _measure_and_period(k)
                ua, ub = _unit_of(k, c1), _unit_of(k, c2)
                if period is None:
                    omitted.append({"item": k, "reason": "period not identifiable from the item name"})
                elif ua is None or ua != ub:
                    omitted.append({"item": k, "reason": "unit not identifiable or different on the two sides"})
                else:
                    row.update(period=period, unit=ua, kind="restatement_adjustment", restated_minus_reported=b - a)
                    if a > 0 and b > 0:
                        row["pct_of_reported"] = round((b - a) / a * 100, 2)
        rows.append(row)
    ctx = {"reported": c1, "restated": c2} if (c1 or c2) else {}
    return rows, ctx, omitted


def extract_facts(task: str, inputs: dict[str, Any], annotate: bool = True) -> dict[str, Any]:
    """Facts from model-visible inputs ONLY (``inputs`` must be exactly ``TaskExample.inputs``)."""
    field = {"task1": "management_attribution", "task2": "passage", "task3": "misconduct_description"}[task]
    text = str(inputs[field])
    facts: dict[str, Any] = {"representation": METHOD_VERSION if annotate else CONTROL_VERSION, "task": task, "source_field": field,
                             "source_chars": len(text), "span_note": "spans are [start,end) character offsets into the source field text",
                             "sentences": _sentences(text, task, annotate)}
    if task == "task1":
        rows, ctx, omitted = _figure_table(inputs["reported_financials"], inputs["restated_financials"], annotate)
        facts["figures"] = rows
        if ctx:
            facts["figure_context_as_supplied"] = ctx
        if annotate:
            facts["figures_note"] = ("kind=restatement_adjustment means restated_minus_reported for the SAME item, period and unit (restated figure minus originally reported figure); it is not period-over-period growth and no growth figure is derived. "
                                     "pct_of_reported is given only when both figures are positive. Items without a delta were not compared (see delta_omitted).")
            if omitted:
                facts["delta_omitted"] = omitted
    if annotate:
        unstated: list[str] = []
        sents = facts["sentences"]
        all_nums = [n for s in sents for n in s.get("numbers", [])]
        if task == "task1":
            measures = sorted({(_measure_and_period(r["item"])[0] or r["item"]).split(".")[-1] for r in facts["figures"]})
            keys = {m: re.sub(r"[^a-z0-9]+", " ", re.sub(r"(?i)_?usd_(?:thousands|millions)|_?usd$", "", m).replace("_", " ").lower()).strip() for m in measures}
            for sent in sents:
                low = re.sub(r"[^a-z0-9]+", " ", sent["text"].lower())
                hit = [m for m, k in keys.items() if k and k in low]
                if hit:
                    sent["mentions_figure_items"] = hit
            if not all_nums:
                unstated.append("Not explicitly stated in this input: any figure for the size of the drivers named in the management explanation.")
            unstated.append("Not explicitly stated in this input: whether the drivers named in the management explanation account for the reported-versus-restated differences.")
        elif task == "task2":
            if any("comparison" in s.get("cues", {}) for s in sents) and len(all_nums) < 2:
                unstated.append("Not explicitly stated in this input: a comparison base (comparison wording appears with fewer than two figures).")
        else:
            if not any("purpose" in s.get("cues", {}) for s in sents):
                unstated.append("Not explicitly stated in this input: a purpose or motive (no purpose-cue wording matched).")
            if not all_nums:
                unstated.append("Not explicitly stated in this input: any figure.")
        facts["unstated_meaning"] = ("each 'unstated' entry means only: not explicitly stated in the model-visible input above (found by the cue lexicon or figure scan). "
                                     "It does not mean the company left it out of its disclosures and it is not a finding that anything was omitted or misleading.")
        facts["unstated"] = unstated
    return facts


def facts_json(facts: dict[str, Any]) -> str:
    return json.dumps(facts, ensure_ascii=False, separators=(",", ":"))


# ------------------------------------------------------------------------------------------ prompts
# Same instructions and output contract as the baseline; ONLY the evidence block changes.
_TASK1 = ("You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.\n"
          "Use only the information provided below.\n"
          "Reported and restated financials and the management attribution narrative, as structured facts (JSON; every fact carries its source span):\n"
          "{facts}\n"
          "Task:\n"
          "Determine whether the management attribution narrative correctly explains the source of the change from the reported financials to the restated financials. "
          "If the attribution is incorrect or incomplete in a materially misleading way, explain why.\n"
          "Return your answer as valid JSON with exactly these keys:\n"
          '{{ "attribution_correct": true or false,\n'
          '"explanation": "brief explanation grounded in the reported financials, restated financials, and attribution narrative" }}')
_TASK2 = ("You are a financial disclosure analyst.\n"
          "Input passage, as structured facts (JSON; every fact carries its source span):\n"
          "{facts}\n"
          "Task:\n"
          "Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.\n"
          "Return your answer as valid JSON with exactly these keys:\n"
          '{{ "is_misleading": true or false, "explanation": "brief explanation" }}')


def _task3_template() -> str:
    from ..models.prompts import TASK3_TEMPLATE
    return TASK3_TEMPLATE.replace("Case narrative:\n{input_text}\n", "Case narrative, as structured facts (JSON; every fact carries its source span):\n{facts}\n")


_TEMPLATES = {"task1": _TASK1, "task2": _TASK2, "task3": _task3_template()}


def method_template_hash(method: str | None = None) -> str:
    from . import probability
    from .completeness import COMPLETENESS_METHODS, template_hash
    if method in COMPLETENESS_METHODS:
        return template_hash()
    if method in CCG_METHODS:
        from .ccg_t1 import template_hash as ccg_hash
        return ccg_hash()
    if method in T1S_METHODS:
        from .t1_structure import template_hash as t1s_hash
        return t1s_hash()
    if method in T3G_METHODS:
        from .t3_guided import template_hash as t3g_hash
        return t3g_hash()
    if method in T12G_METHODS:
        from .t12_guided import template_hash as t12g_hash
        return t12g_hash()
    if method in probability.PROBABILITY_METHODS:
        return probability.template_hash()
    return hash_obj({"templates": _TEMPLATES, "version": METHOD_VERSION, "lexicon": LEXICON_SHA256})


def render_method_prompt(method: str, task: str, inputs: dict[str, Any], example_key: str = "") -> str:
    if method not in METHODS or method == "baseline":
        raise ValueError(f"render_method_prompt is for the non-baseline conditions, got {method!r}")
    if method in COMPLETENESS_METHODS:
        from .completeness import render
        return render(method, task, inputs)
    if method in T3G_METHODS:
        from .t3_guided import render as render_t3g
        return render_t3g(method, task, inputs)
    if method in T12G_METHODS:
        from .t12_guided import render as render_t12g
        return render_t12g(method, task, inputs)
    if method in CCG_METHODS:
        from .ccg_t1 import render as render_ccg
        return render_ccg(method, task, inputs, example_key)
    if method in T1S_METHODS:
        from .t1_structure import render as render_t1s
        return render_t1s(method, task, inputs, example_key)
    if method in PROBABILITY_METHODS:
        from .probability import render as render_probability
        return render_probability(method, task, inputs)
    facts = extract_facts(task, inputs, annotate=(method == "structured_facts"))
    return _TEMPLATES[task].format(facts=facts_json(facts))


# ------------------------------------------------------------------------------------------ representation quality (offline, label-free)
def _norm_ws(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def representation_quality(task: str, inputs: dict[str, Any], facts: dict[str, Any]) -> dict[str, Any]:
    """Properties of the representation itself, independent of any model answer or gold label."""
    field = facts["source_field"]
    text = str(inputs[field])
    sents = facts["sentences"]
    span_ok = all(text[s["span"][0]:s["span"][1]] == s["text"] for s in sents)
    cue_ok = all(text[c["span"][0]:c["span"][1]] == c["text"] for s in sents for hits in s.get("cues", {}).values() for c in hits)
    num_ok = all(text[n["span"][0]:n["span"][1]].strip() == n["text"] for s in sents for n in s.get("numbers", []))
    rebuilt = _norm_ws(" ".join(s["text"] for s in sents))
    lossless = rebuilt == _norm_ws(text.replace(EXCERPT_SEP, " "))
    # independent recount: every numeric token in the source except bare years and the day in a calendar date
    tok = re.compile(r"\d[\d,]*(?:\.\d+)?")
    src_tokens = [m.group(0).rstrip(",") for m in tok.finditer(text)
                  if not (re.fullmatch(r"(?:19|20)\d{2}", m.group(0).rstrip(",")) or _MONTH_BEFORE.search(text[:m.start()]))]
    got_tokens = [t.rstrip(",") for s in sents for n in s.get("numbers", []) for t in tok.findall(n["text"])]
    missed = list(src_tokens)
    for g in got_tokens:
        if g in missed:
            missed.remove(g)
    n_src, n_got = len(src_tokens), len(got_tokens)
    invented = [g for g in got_tokens if g not in src_tokens]
    blob = facts_json(facts)
    leaked = [lab for lab in TASK3_LABELS if lab in blob or lab.replace("_", " ").lower() in blob.lower()]
    return {"task": task, "n_sentences": len(sents), "n_numbers_in_source": n_src, "n_numbers_extracted": n_got,
            "number_recall": ((n_src - len(missed)) / n_src) if n_src else None, "numbers_missed": missed,
            "spans_verify": span_ok, "cue_spans_verify": cue_ok, "number_spans_verify": num_ok, "lossless_sentence_text": lossless,
            "numbers_not_in_source": invented, "label_identifiers_present": leaked, "n_unstated_flags": len(facts.get("unstated", [])),
            "extra_inference_calls": EXTRA_INFERENCE_CALLS, "facts_chars": len(blob), "source_chars": len(text), "expansion_ratio": round(len(blob) / max(1, len(text)), 2)}


def quality_report_markdown(ds, example_ids: list[str] | None = None) -> str:
    """Representation quality + compute (prompt size) for each example. NO model output, NO labels used: pure properties of the representation."""
    from ..datasets.visibility import render_guarded_prompt
    from ..models.estimate import CHARS_PER_TOKEN_EXPECTED
    exs = [ds.examples[i] for i in (example_ids or sorted(ds.examples))]
    L = ["# Structured-facts representation quality (offline, label-free)", "",
         f"Method `{METHOD_VERSION}` · lexicon sha256 `{LEXICON_SHA256[:16]}…` · extra inference calls for the method: **{EXTRA_INFERENCE_CALLS}** (deterministic regex/arithmetic only; extraction is CPU time, not model tokens).", "",
         "Three things are kept apart: **representation quality** (this file: does the representation faithfully carry the visible evidence?), **answer quality** (model accuracy: only after an approved run) and "
         "**additional compute** (prompt tokens below; no extra calls). A good score here says nothing about whether the answers improve.", "",
         "| example | task | sentences | numeric tokens in source | recovered | missed | spans verify | lossless text | label ids present | chars baseline prompt | chars facts prompt | est. prompt tokens baseline / facts / control | unstated flags |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    tot = {"b": 0, "f": 0, "c": 0}
    allok = True
    for ex in exs:
        f = extract_facts(ex.task, ex.inputs)
        q = representation_quality(ex.task, ex.inputs, f)
        b, p, c = render_guarded_prompt(ds, ex), render_method_prompt("structured_facts", ex.task, ex.inputs), render_method_prompt("facts_format_control", ex.task, ex.inputs)
        t = [int(len(x) / CHARS_PER_TOKEN_EXPECTED) for x in (b, p, c)]
        tot["b"] += t[0]; tot["f"] += t[1]; tot["c"] += t[2]
        ok = q["spans_verify"] and q["cue_spans_verify"] and q["number_spans_verify"] and q["lossless_sentence_text"] and not q["numbers_not_in_source"] and not q["label_identifiers_present"]
        allok &= ok
        L.append(f"| {ex.example_id.replace('ex_case_', '')} | {ex.task} | {q['n_sentences']} | {q['n_numbers_in_source']} | {q['n_numbers_in_source'] - len(q['numbers_missed'])} | {', '.join(q['numbers_missed']) or '-'} | "
                 f"{'yes' if q['spans_verify'] and q['cue_spans_verify'] and q['number_spans_verify'] else 'NO'} | {'yes' if q['lossless_sentence_text'] else 'NO'} | {'NONE' if not q['label_identifiers_present'] else q['label_identifiers_present']} | "
                 f"{len(b):,} | {len(p):,} | {t[0]} / {t[1]} / {t[2]} | {q['n_unstated_flags']} |")
    L += ["", f"All representation checks pass for every example: **{allok}**.", "",
          f"Heuristic prompt tokens summed over {len(exs)} examples (chars/{CHARS_PER_TOKEN_EXPECTED:g}, not a tokenizer): baseline {tot['b']:,}; structured facts {tot['f']:,} (x{tot['f']/max(1,tot['b']):.2f}); format control {tot['c']:,} (x{tot['c']/max(1,tot['b']):.2f}).", "",
          "Limits (honest): the cue lexicons are generic and crude, written after the draft examples were seen; sentence splitting is regex-based; the `unstated` flags are absence checks, not understanding; "
          "the representation can still contain the information needed to see through a misleading passage only if the passage itself does. Numbers are matched per sentence, so a figure split across a table row can be missed (recall is reported, not assumed).", ""]
    return "\n".join(L)
