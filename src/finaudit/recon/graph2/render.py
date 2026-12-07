"""AuditGraph v2 rendering: the same verified graph content in information-matched blocks.

Kinds (doc track, Tasks 1-2):
  doc2      routed context units only, document order (the 'information' control; used by rules_doc2)
  flat_det  doc2 + deterministic computed facts / row edges as a bullet list
  flat      flat_det + validated LLM records and edges as triples sorted by ID
  graph     the same strings as `flat`, arranged as claim-centred audit blocks (the 'structure' condition)
  shuf      `graph` with LLM edge targets permuted within relation type (degree-preserving placebo)
Kinds (Task 3): t3_flat, t3_graph, t3_shuf (same idea over findings anchored to sentence IDs).

Invariant (unit-tested): flat, graph and shuf contain the same multiset of unit strings, computed-fact strings and
edge triples; only their arrangement differs. Nothing in any block names or suggests a task label.
"""
from __future__ import annotations

import hashlib
import random
from typing import Any

from ..audit.numbers import extract_amounts
from ..method import prompts as MP
from ..models.prompts import TASK_LABEL_KEY, render_prompt
from ..util import hash_obj
from .extract import unit_line
from .spine import SEC_TITLE

DOC_NOTE = ("The context below comes only from the same original filing (no later filings, no SEC or restatement documents). "
            "Units are cited by [ID]. Computed facts are arithmetic done by code. Relation tags were written by an indexing "
            "step and may be wrong: check them against the unit text. A routine disclosure is not evidence either way.\n\n")
T3_NOTE = ("Below, the same narrative is indexed into findings by an indexing step (sentence IDs [p.s]); the tags may be wrong, "
           "check them against the sentences. DOMINATES is computed by code (largest stated amount, else first listed).\n\n")
CONF_LINE = ('\nAlso add a key "confidence": your probability (0 to 1) that your answer is correct. Cite unit IDs like [m12] '
             "in the explanation for every fact you rely on.")


def render_hash() -> str:
    return hash_obj({"doc": DOC_NOTE, "t3": T3_NOTE, "conf": CONF_LINE, "v": "render-v1"})


def with_titles(units: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [{**u, "sec_title": SEC_TITLE.get(u["sec"], u["sec"])} for u in units]


# ------------------------------------------------------------------------------------------------ doc track
def _facts_lines(g: dict[str, Any]) -> list[tuple[str, str]]:
    """(id, line) for the Task 1 computed facts (F-lines)."""
    return [(f["id"], f"[{f['id']}] {f['text']}") for f in g.get("facts", [])]


def _row_ann(g: dict[str, Any]) -> dict[str, list[str]]:
    """unit id -> its computed row lines (identical strings in every kind; only their position changes)."""
    out: dict[str, list[str]] = {}
    for e in g.get("row_edges", []):
        out.setdefault(e["unit"], []).append(f"[{e['unit']}] => computed: {e['text']}")
    return out


def _checks_lines(g: dict[str, Any]) -> list[str]:
    out = []
    for c in g.get("checks", []):
        flag = {True: "FLAG", False: "no flag", None: "no threshold"}.get(c.get("flag"), str(c.get("flag")))
        val = c.get("value")
        out.append(f"{c['id']}: {c.get('name', '')}: {val if not isinstance(val, dict) else ', '.join(f'{k}={v}' for k, v in val.items())} [{flag}]")
    return out


def shuffle_edges(edges: list[dict[str, Any]], seed_key: str) -> list[dict[str, Any]]:
    """Permute edge targets within each relation type (deterministic per example; relation counts and degrees kept)."""
    rng = random.Random(int(hashlib.sha256(seed_key.encode()).hexdigest()[:12], 16))
    out = [dict(e) for e in edges]
    by_rel: dict[str, list[int]] = {}
    for i, e in enumerate(out):
        by_rel.setdefault(e["rel"], []).append(i)
    for idx in by_rel.values():
        dsts = [out[i]["dst"] for i in idx]
        rng.shuffle(dsts)
        for i, d in zip(idx, dsts):
            out[i]["dst"] = d
    return out


def _record_lines(rec: dict[str, Any]) -> list[str]:
    out = [f"- {c['cid']}: claim on {c['acct']} ({c['dir']}, {c['period'] or 'period n/a'}) stated in [{', '.join(c['units'])}]"
           for c in rec.get("claims", [])]
    out += [f"- {d['did']}: driver '{d['phrase']}' ({d['kind']}) in [{d['unit']}]" for d in rec.get("drivers", [])]
    return out


def render_doc_block(g: dict[str, Any], kind: str) -> str:
    units = with_titles(g["context_units"])
    ann = _row_ann(g)
    facts = _facts_lines(g)
    if kind in ("doc2", "flat_det", "flat"):
        parts = ["CONTEXT UNITS (document order)"]
        cur = None
        for u in units:
            if u["sec_title"] != cur:
                cur = u["sec_title"]
                parts.append(f"-- {cur}")
            parts.append(unit_line(u))
        if kind in ("flat_det", "flat"):
            comp = [ln for _k, ln in facts] + [ln for u in units for ln in ann.get(u["id"], [])]
            if comp:
                parts += ["", "COMPUTED FACTS (by code)"] + [f"- {ln}" for ln in comp]
        if kind == "flat":
            rec = g.get("records") or {}
            if rec.get("claims"):
                parts += ["", "INDEX RECORDS (sorted by ID)"] + _record_lines(rec)
                parts += [f"- {e['src']} {e['rel']} {e['dst']}" for e in sorted(rec.get("edges", []), key=lambda e: (e["src"], e["rel"], e["dst"]))]
            else:
                parts += ["", "INDEX RECORDS: none (the indexing step returned no valid records for this example)"]
        cl = _checks_lines(g)
        if cl:
            parts += ["", "FILING-LEVEL CHECKS (background)"] + [f"- {c}" for c in cl]
        return "\n".join(parts)
    if kind not in ("graph", "shuf"):
        raise ValueError(f"unknown doc block kind {kind!r}")
    rec = g.get("records") or {}
    claims, drivers = rec.get("claims", []), rec.get("drivers", [])
    edges = rec.get("edges", []) if kind == "graph" else shuffle_edges(rec.get("edges", []), g["example_id"])
    by_id = {u["id"]: u for u in units}
    fact_line = dict(facts)
    placed_units: set[str] = set()
    placed_facts: set[str] = set()
    linked_src = {e["src"] for e in edges}
    parts: list[str] = []

    def unit_block(u: dict[str, Any], prefix: str) -> list[str]:
        placed_units.add(u["id"])
        return [f"{prefix}{unit_line(u)}"] + [f"{' ' * len(prefix)}  {ln}" for ln in ann.get(u["id"], [])]

    if not claims:
        parts.append("AUDIT GRAPH: the indexing step returned no valid claim records for this example; deterministic part only.")
    for c in claims:
        parts.append(f"CLAIM {c['cid']} [{', '.join(c['units'])}] account {c['acct']} | direction {c['dir']} | period {c['period'] or 'n/a'}")
        num_f = [k for k, _ln in facts if k not in placed_facts and k not in linked_src]
        num_u = [u for u in units if u["row"] and u["id"] not in placed_units and u["id"] not in linked_src and c["acct"] in u["accts"]]
        if num_f or num_u:
            parts.append("  NUMBERS (account hub; arithmetic by code)")
            for k in num_f:
                parts.append(f"    {fact_line[k]}")
                placed_facts.add(k)
            for u in num_u:
                parts += unit_block(u, "    ")
        for t in [c["cid"]] + [d["did"] for d in drivers if d["cid"] == c["cid"]]:
            if t != c["cid"]:
                d = next(d for d in drivers if d["did"] == t)
                parts.append(f"  DRIVER {t} '{d['phrase']}' ({d['kind']}) in [{d['unit']}]")
            linked = sorted((e for e in edges if e["dst"] == t), key=lambda e: by_id.get(e["src"], {}).get("start", 0))
            for e in linked:
                src = e["src"]
                if src in by_id and src not in placed_units:
                    parts += unit_block(by_id[src], f"    {e['rel']} <- ")
                elif src in fact_line and src not in placed_facts:
                    parts.append(f"    {e['rel']} <- {fact_line[src]}")
                    placed_facts.add(src)
                else:
                    parts.append(f"    {e['rel']} <- [{src}] (shown above)")
    rest_f = [k for k, _ln in facts if k not in placed_facts]
    if rest_f:
        parts += ["", "OTHER COMPUTED FACTS (by code)"] + [f"- {fact_line[k]}" for k in rest_f]
    rest_u = [u for u in units if u["id"] not in placed_units]
    if rest_u:
        parts += ["", "OTHER ROUTED CONTEXT (not linked by the index)"]
        for u in rest_u:
            parts += unit_block(u, "")
    cl = _checks_lines(g)
    if cl:
        parts += ["", "FILING-LEVEL CHECKS (background)"] + [f"- {c}" for c in cl]
    return "\n".join(parts)


# ------------------------------------------------------------------------------------------------ Task 3
def _amount_usd(text: str) -> float:
    vals = [a.value for a in extract_amounts(text) if not a.is_percent] if text else []
    return max(vals) if vals else 0.0


def t3_dominance(g: dict[str, Any]) -> dict[str, Any]:
    """Deterministic CONTRACT (statement finding that repeats an entry finding) and DOMINATES (largest stated amount
    among entry findings, else first listed; with no entry finding, the first statement finding)."""
    rec = g.get("records") or {}
    finds = rec.get("findings", [])
    text = {u["id"]: u["text"] for u in g["input_units"]}
    contracted = {r["stmt"]: r["entry"] for r in rec.get("repeats", [])}
    cands = [f for f in finds if f["entry"]] or [f for f in finds]
    if not cands:
        return {"dominant": None, "contracted": contracted, "amounts": {}}
    amounts = {f["fid"]: max((_amount_usd(text.get(s, "")) for s in f["sents"]), default=0.0) for f in finds}
    dom = max(cands, key=lambda f: (amounts[f["fid"]], -finds.index(f))) if any(amounts[f["fid"]] for f in cands) else cands[0]
    return {"dominant": dom["fid"], "contracted": contracted, "amounts": amounts}


def implied_label(g: dict[str, Any]) -> str | None:
    """0-call deterministic mapping of the dominant finding's attributes to a category (analysis only; NEVER shown)."""
    dom = t3_dominance(g)["dominant"]
    f = next((x for x in (g.get("records") or {}).get("findings", []) if x["fid"] == dom), None)
    if f is None:
        return None
    act, tgt = f["act"], f["target"] is not None or f["effect"] == "earnings_smoothed"
    if act in ("metric_falsified", "statement_or_omission", "control_failure_only") or not f["entry"]:
        return "NARRATIVE_DISTORTION"
    if act in ("recognized_early", "fictitious_or_unsupported_booking") or f["acct"] == "REVENUE":
        return "REVENUE_TIMING"
    if act in ("reserve_reduced_or_released", "reserve_built_for_later_release", "unsupported_adjustment"):
        return "EARNINGS_SMOOTHING" if tgt else "ACCOUNTING_ESTIMATE"
    if act == "estimate_input_manipulated":
        return "ACCOUNTING_ESTIMATE"
    return "EARNINGS_SMOOTHING" if (tgt and f["effect"] == "earnings_smoothed") else "EXPENSE_DEFERRAL"


# Task 3 finding attributes -> Task 4 account(s); direction from the finding's effect (analysis-only 0-call baseline)
_T4_OF_T3 = {"REVENUE": ["REVENUE"], "COST_OF_REVENUE": ["COST_OF_REVENUE"], "OPEX": ["OPERATING_EXPENSES"],
             "RESERVES_ALLOWANCES": ["ACCRUED_LIABILITIES_RESERVES"], "LIABILITIES_ACCRUALS": ["ACCRUED_LIABILITIES_RESERVES"],
             "TAX": ["INCOME_TAX_EXPENSE"], "DISCLOSURE_OR_OPERATIONAL_METRIC": []}


def implied_accounts(g: dict[str, Any]) -> list[str]:
    """0-call deterministic Task 4 prediction from the index findings (entry findings only; NEVER shown to a model)."""
    from ..task4.scoring import INFLATING
    out: set[str] = set()
    for f in (g.get("records") or {}).get("findings", []):
        if not f["entry"]:
            continue
        accs = _T4_OF_T3.get(f["acct"])
        if accs is None:  # ASSET_CAPITALISATION_IMPAIRMENT
            accs = ["IMPAIRMENT_WRITEDOWN"] if f["act"] == "loss_or_impairment_postponed" else ["PROPERTY_EQUIPMENT"]
        for a in accs:
            out.add(f"{a}:{INFLATING[a]}")
        if f["acct"] == "REVENUE" and f["act"] in ("recognized_early", "fictitious_or_unsupported_booking"):
            out.add("RECEIVABLES:overstated")
    return sorted(out)


def _finding_line(f: dict[str, Any]) -> str:
    extra = (f", impropriety stated in [{f['improper']}]" if f["improper"] else "") + (f", earnings target named in [{f['target']}]" if f["target"] else "")
    return (f"{f['fid']}: account {f['acct']} | act {f['act']} | effect {f['effect']} | "
            f"{'booked accounting entry' if f['entry'] else 'statement/disclosure only'}{extra}")


def render_t3_block(g: dict[str, Any], kind: str) -> str:
    rec = g.get("records") or {}
    finds = [dict(f) for f in rec.get("findings", [])]
    units = g["input_units"]
    if kind == "t3_shuf" and finds:
        rng = random.Random(int(hashlib.sha256(g["example_id"].encode()).hexdigest()[:12], 16))
        anchors = [f["sents"] for f in finds]
        rng.shuffle(anchors)
        for f, a in zip(finds, anchors):
            f["sents"] = a
    dom = t3_dominance({**g, "records": {**rec, "findings": finds}})
    dom_line = f"DOMINATES (computed): {dom['dominant']}" if dom["dominant"] else "DOMINATES: n/a (no findings indexed)"
    flags = [f"[{u['id']}] flags: {', '.join(u['flags'])}" for u in units if u.get("flags")]
    if kind == "t3_flat":
        parts = ["SENTENCES (document order)"] + [f"[{u['id']}] {u['text']}" for u in units]
        parts += ["", "INDEX RECORDS (sorted by ID)"] + [f"- {_finding_line(f)} | sentences [{', '.join(f['sents'])}]" for f in finds]
        parts += [f"- {r['stmt']} REPEATS {r['entry']}" for r in rec.get("repeats", [])]
        if not finds:
            parts.append("- none (the indexing step returned no valid findings)")
        parts += ["", dom_line] + flags
        return "\n".join(parts)
    if kind not in ("t3_graph", "t3_shuf"):
        raise ValueError(f"unknown Task 3 block kind {kind!r}")
    text = {u["id"]: u["text"] for u in units}
    placed: set[str] = set()
    parts = [dom_line]
    order = sorted(finds, key=lambda f: (f["fid"] != dom["dominant"], dom["contracted"].get(f["fid"]) is not None, f["fid"]))
    for f in order:
        head = "FINDING" if f["fid"] not in dom["contracted"] else f"  REPEATS {dom['contracted'][f['fid']]} -> FINDING"
        parts.append(f"{head} {_finding_line(f)}")
        for s in f["sents"]:
            if s not in placed:
                parts.append(f"    [{s}] {text.get(s, '')}")
                placed.add(s)
            else:
                parts.append(f"    [{s}] (shown above)")
    rest = [u for u in units if u["id"] not in placed]
    if rest:
        parts += ["", "SENTENCES NOT IN ANY FINDING"] + [f"[{u['id']}] {u['text']}" for u in rest]
    if not finds:
        parts.insert(0, "AUDIT GRAPH: the indexing step returned no valid findings for this example.")
    parts += [""] + [f"{r['stmt']} REPEATS {r['entry']}" for r in rec.get("repeats", [])] + flags
    return "\n".join(parts)


# ------------------------------------------------------------------------------------------------ decision prompt
def wrap_prompt(task: str, inputs: dict[str, Any], block: str, guided: bool = False) -> str:
    """rules prompt (paper prompt + guideline rules) + note + block, question restated, output schema + confidence.
    guided=True (ag2_t3_guided for Task 3, ag2_guided for Tasks 1-2): the frozen t3_guided_v1 / t1_guided_v1 / t2_guided_v1
    prompt replaces the rules prompt; the rest is identical."""
    if guided:
        if task == "task3":
            from ..methods.t3_guided import render as render_guided
            base = render_guided("t3_guided_v1", "task3", inputs)
        elif task in ("task1", "task2"):
            from ..methods.t12_guided import render_for_task
            base = render_for_task(task, inputs)
        else:
            raise ValueError(f"no guided AG2 prompt is defined for {task}")
    else:
        base = MP.rules_prompt(task, render_prompt(task, inputs))
    marker = "Return your answer as valid JSON"
    head, sep, tail = base.partition(marker)
    if not sep:
        raise ValueError("paper prompt lacks the output-schema line")
    note = T3_NOTE if task in ("task3", "task4") else DOC_NOTE
    key = TASK_LABEL_KEY[task]
    question = f"Now answer the task above ({key}) for the INPUT, using the indexed context as evidence."
    tail = tail.rstrip()
    tail = tail[:-1] + ', "confidence": 0.0 }' if tail.endswith("}") else tail
    return f"{head}\n{note}{block}\n\n{question}\n\n{sep}{tail}{CONF_LINE}"
