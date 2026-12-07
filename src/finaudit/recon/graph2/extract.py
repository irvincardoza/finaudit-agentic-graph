"""AuditGraph v2 LLM extraction: ID-anchored, closed-vocabulary records, one per line (no quotes, no free predicates).

The extractor never sees the task question, a label word or a category name (``test_ag2_prompt_hygiene``). It writes
short pipe-separated lines that reference unit IDs only, so a truncated response keeps every complete line before the
cut, and Python resolves every reference to an exact verbatim span. Every invalid line is dropped with a reason code
and counted; nothing is dropped silently.
"""
from __future__ import annotations

import re
from collections import Counter
from typing import Any

from ..util import hash_obj
from . import vocab as V

CAPS = {"C": 4, "D_per_C": 3, "E": 12, "F": 5, "R": 5}

DOC_EXTRACT = """You are indexing part of a company filing for an auditor. Do NOT judge it and do NOT give any verdict.
Refer to text ONLY by the unit IDs shown in [brackets]. Never copy sentences, except the short driver phrase asked for below.

INPUT UNITS (the statement under review):
{input_units}

CONTEXT UNITS (elsewhere in the same filing):
{context_units}
{facts}
MENUS
ACCOUNTS: {accounts}
DRIVER KINDS: {drivers}
DIRECTIONS: up | down | flat | na
PERIODS: {periods}
RELATIONS:
{relations}

Write one record per line in exactly these formats, then a final line END:
C|<claim id C1..C4>|<input unit ids, comma-separated>|<ACCOUNT>|<DIRECTION>|<PERIOD or ->
D|<claim id>.<k>|<one input unit id>|<driver phrase of at most 8 words copied from that unit>|<DRIVER KIND>
E|<context unit id or F id>|<RELATION>|<claim id or claim id.k>

C lines: the performance or causal claims the input makes (metric, direction, period). D lines: the causes the input
states for each claim. E lines: a context unit or computed fact that bears on a claim or driver, with its relation;
write an E line only when one of the relations applies. At most 4 C lines, 3 D lines per claim, 12 E lines.
Claim ids are C1, C2, ... (not unit ids); driver ids are C1.1, C1.2, ... Write every id WITHOUT brackets.
Format example (made-up ids and values, for the format only):
C|C1|a1,a2|REVENUE|up|FY2099
D|C1.1|a2|higher unit volume|volume_or_demand
E|m7|QUALIFIES|C1.1
E|F2|SUPPORTS|C1
END
"""

T3_EXTRACT = """You are indexing an enforcement narrative for an auditor. Do NOT classify it and do NOT give any verdict.
Refer to text ONLY by the sentence IDs shown in [brackets].

SENTENCES:
{units}

MENUS
ACCOUNT: {acct}
ACT: {act}
EFFECT: {effect}

Write one record per line in exactly these formats, then a final line END:
F|<finding id F1..F5>|<sentence ids, comma-separated>|<ACCOUNT>|<ACT>|<EFFECT>|<entry: y if a booked accounting entry was misstated, n if only a statement or disclosure>|<id of the sentence stating the impropriety or ->|<id of a sentence naming an earnings target or ->
R|<statement finding id>|<entry finding id>   (a statement finding that only repeats or publicises an entry finding)

One F line per distinct misconduct finding (at most 5), in the order the narrative presents them.
Finding ids are F1, F2, ...; write every id WITHOUT brackets.
Format example (made-up ids, for the format only):
F|F1|p2.1,p2.2|OPEX|expense_or_liability_unrecorded|expense_understated|y|p2.2|-
F|F2|p3.1|DISCLOSURE_OR_OPERATIONAL_METRIC|statement_or_omission|none|n|-|-
R|F2|F1
END
"""


def extract_template_hash() -> str:
    return hash_obj({"doc": DOC_EXTRACT, "t3": T3_EXTRACT, "caps": CAPS})


def unit_line(u: dict[str, Any]) -> str:
    if u.get("row"):
        hdr = f" | header: {u['header']}" if u.get("header") else ""
        cap = f" (table: {u['caption'][:80]})" if u.get("caption") else ""
        return f"[{u['id']}] {u['sec_title']}{cap}{hdr}\n      row: {u['text']}"
    return f"[{u['id']}] {u['sec_title']}: {u['text']}"


def render_doc_extract(input_units: list[dict[str, Any]], context_units: list[dict[str, Any]], facts: list[dict[str, Any]],
                       periods: list[str]) -> str:
    fx = ""
    if facts:
        fx = "\nCOMPUTED FACTS (by code, from the input tables):\n" + "\n".join(f"[{f['id']}] {f['text']}" for f in facts) + "\n"
    return DOC_EXTRACT.format(
        input_units="\n".join(f"[{u['id']}] {u['text']}" for u in input_units),
        context_units="\n".join(unit_line(u) for u in context_units) or "(none)",
        facts=fx,
        accounts=" | ".join(V.ACCOUNTS),
        drivers=" | ".join(V.DRIVER_KINDS),
        periods=" | ".join(periods) if periods else "(use - )",
        relations="\n".join(f"  {k}: {v}" for k, v in V.RELATIONS.items()),
    )


def render_t3_extract(units: list[dict[str, Any]]) -> str:
    return T3_EXTRACT.format(units="\n".join(f"[{u['id']}] {u['text']}" for u in units), acct=" | ".join(V.T3_ACCT),
                             act=" | ".join(V.T3_ACT), effect=" | ".join(V.T3_EFFECT))


def _clean(tok: str) -> str:
    """Strip display brackets/quotes around one id ('[a1]' -> 'a1'); counted by the caller when it changes anything."""
    return tok.strip().strip("[]()`'\"").strip()


def _ids(s: str) -> list[str]:
    return [_clean(x) for x in s.split(",") if _clean(x)]


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


def _phrase_in(phrase: str, unit: str) -> bool:
    return bool(_norm(phrase)) and _norm(phrase) in _norm(unit)


_STOP = {"the", "of", "a", "an", "and", "or", "in", "on", "to", "for", "our", "its", "their", "with", "by", "from", "at", "as"}


def _phrase_near(phrase: str, unit: str, min_share: float = 0.8) -> bool:
    """Near-verbatim: >= 80% of the phrase's content words occur in the unit (e.g. a dropped 'our'). Not a paraphrase test."""
    toks = [t for t in _norm(phrase).split() if t not in _STOP and len(t) > 1]
    if len(toks) < 2:
        return False
    have = set(_norm(unit).split())
    return sum(t in have for t in toks) / len(toks) >= min_share


def parse_doc_lines(text: str | None, input_ids: set[str], context_ids: set[str], unit_text: dict[str, str],
                    periods: set[str]) -> dict[str, Any]:
    """Validate C/D/E lines. Deterministic normalizations (each counted in ``normalized``, never silent):
    display brackets around ids are stripped; a C line without a claim id gets the next C<k>; a claim id that is not
    C<k> (e.g. a unit id) is mapped to the next C<k> and that alias is honoured in D ids ('<alias>.<k>') and E targets;
    a bare driver id '<k>.<j>' refers to the k-th claim. Everything else that does not validate is dropped with a reason."""
    recs: dict[str, Any] = {"claims": [], "drivers": [], "edges": []}
    drops: Counter[str] = Counter()
    norm: Counter[str] = Counter()
    if not text or not text.strip():
        return {**recs, "drops": {}, "normalized": {}, "status": "empty", "n_lines": 0}
    lines = [ln.strip().strip("`").strip() for ln in text.splitlines() if ln.strip()]
    ended = any(_clean(ln).upper() == "END" for ln in lines)
    seen: set[str] = set()
    claims: dict[str, dict[str, Any]] = {}
    alias: dict[str, str] = {}
    order: list[str] = []

    def claim_ref(tok: str) -> str | None:
        t = _clean(tok)
        if t in claims:
            return t
        if t in alias:
            norm["claim_alias"] += 1
            return alias[t]
        if t.isdigit() and 1 <= int(t) <= len(order):
            norm["claim_index"] += 1
            return order[int(t) - 1]
        return None

    def driver_ref(tok: str) -> str | None:
        t = _clean(tok)
        m = re.fullmatch(r"(.+)\.([1-9])", t)
        if not m:
            return None
        c = claim_ref(m.group(1))
        return f"{c}.{m.group(2)}" if c else None

    for ln in lines:
        if _clean(ln).upper() == "END":
            break
        f = [x.strip() for x in ln.split("|")]
        kind = _clean(f[0]).upper() if f else ""
        if kind not in ("C", "D", "E"):
            drops["not_a_record"] += 1
            continue
        if any(x != _clean(x) for x in f[1:] if x and not re.search(r"\s", x.strip("[]"))):
            norm["brackets"] += 1
        key = "|".join(_clean(x) for x in f).lower()
        if key in seen:
            drops["duplicate"] += 1
            continue
        seen.add(key)
        if kind == "C":
            if len(f) == 5:  # claim id omitted
                f = [f[0], ""] + f[1:]
                norm["claim_id_missing"] += 1
            if len(f) != 6:
                drops["bad_arity"] += 1
                continue
            raw_cid, uids, acct, dirn, per = _clean(f[1]), _ids(f[2]), _clean(f[3]).upper(), _clean(f[4]).lower(), _clean(f[5])
            if per not in ("-", "") and per not in periods:  # the period is an optional attribute: repair or clear, never drop the claim
                if re.fullmatch(r"(19|20)\d\d", per) and f"FY{per}" in periods:
                    per = f"FY{per}"
                    norm["period_year_to_fy"] += 1
                else:
                    per = "-"
                    norm["period_cleared"] += 1
            if not uids or any(u not in input_ids for u in uids):
                drops["wrong_section" if any(u in context_ids for u in uids) else "unknown_id"] += 1
            elif acct not in V.ACCOUNTS or dirn not in V.DIRECTIONS:
                drops["bad_enum"] += 1
            elif len(claims) >= CAPS["C"]:
                drops["cap_exceeded"] += 1
            else:
                cid = raw_cid if (re.fullmatch(r"C[1-9]", raw_cid) and raw_cid not in claims) else f"C{len(claims) + 1}"
                while cid in claims:
                    cid = f"C{int(cid[1:]) + 1}"
                if raw_cid and raw_cid != cid:
                    alias[raw_cid] = cid
                    norm["claim_id_renamed"] += 1
                if len(uids) == 1 and uids[0] not in alias:  # 'E|m7|SUPPORTS|t3' = the claim stated in unit t3
                    alias[uids[0]] = cid
                claims[cid] = {"cid": cid, "units": uids, "acct": acct, "dir": dirn, "period": None if per in ("-", "") else per}
                order.append(cid)
        elif kind == "D":
            if len(f) != 5:
                drops["bad_arity"] += 1
                continue
            did, uid, phrase, dk = driver_ref(f[1]), _clean(f[2]), f[3].strip(), _clean(f[4]).lower()
            near = False
            if did and uid in input_ids and len(phrase.split()) <= 12 and not _phrase_in(phrase, unit_text.get(uid, "")):
                other = [u for u in sorted(input_ids) if _phrase_in(phrase, unit_text.get(u, ""))]
                if other:  # the phrase is verbatim in a different input unit: attribute it there (counted)
                    uid = other[0]
                    norm["driver_unit_corrected"] += 1
                elif _phrase_near(phrase, unit_text.get(uid, "")):
                    near = True
            if not did:
                drops["bad_id"] += 1
            elif uid not in input_ids:
                drops["wrong_section" if uid in context_ids else "unknown_id"] += 1
            elif dk not in V.DRIVER_KINDS:
                drops["bad_enum"] += 1
            elif len(phrase.split()) > 12 or not (near or _phrase_in(phrase, unit_text.get(uid, ""))):
                drops["phrase_not_in_unit"] += 1
            elif any(d["did"] == did for d in recs["drivers"]):
                drops["duplicate"] += 1
            elif sum(1 for d in recs["drivers"] if d["cid"] == did.split(".")[0]) >= CAPS["D_per_C"]:
                drops["cap_exceeded"] += 1
            else:
                if near:
                    norm["phrase_near_verbatim"] += 1
                recs["drivers"].append({"did": did, "cid": did.split(".")[0], "unit": uid, "phrase": phrase, "kind": dk,
                                        "near_verbatim": near})
        else:
            if len(f) != 4:
                drops["bad_arity"] += 1
                continue
            src, rel = _clean(f[1]), _clean(f[2]).upper()
            dids = {d["did"] for d in recs["drivers"]}
            dst = claim_ref(f[3]) or driver_ref(f[3])
            if src not in context_ids:
                drops["wrong_section" if src in input_ids else "unknown_id"] += 1
            elif rel not in V.RELATIONS:
                drops["bad_enum"] += 1
            elif dst is None or (dst not in claims and dst not in dids):
                drops["bad_id"] += 1
            elif any(e["src"] == src and e["rel"] == rel and e["dst"] == dst for e in recs["edges"]):
                drops["duplicate"] += 1
            elif len(recs["edges"]) >= CAPS["E"]:
                drops["cap_exceeded"] += 1
            else:
                recs["edges"].append({"src": src, "rel": rel, "dst": dst})
    recs["claims"] = list(claims.values())
    status = "ok" if ended else ("partial" if (recs["claims"] or recs["edges"]) else "empty")
    return {**recs, "drops": dict(drops), "normalized": dict(norm), "status": status, "n_lines": len(lines)}


def parse_t3_lines(text: str | None, unit_ids: set[str]) -> dict[str, Any]:
    recs: dict[str, Any] = {"findings": [], "repeats": []}
    drops: Counter[str] = Counter()
    if not text or not text.strip():
        return {**recs, "drops": {}, "status": "empty", "n_lines": 0}
    lines = [ln.strip().strip("`").strip() for ln in text.splitlines() if ln.strip()]
    ended = any(ln.upper() == "END" for ln in lines)
    fids: set[str] = set()
    for ln in lines:
        if ln.upper() == "END":
            break
        f = [x.strip() for x in ln.split("|")]
        kind = _clean(f[0]).upper() if f else ""
        if kind == "F":
            if len(f) != 9:
                drops["bad_arity"] += 1
                continue
            fid, sids, acct, act, eff, entry, imp, tgt = (_clean(f[1]), _ids(f[2]), _clean(f[3]).upper(), _clean(f[4]).lower(),
                                                          _clean(f[5]).lower(), _clean(f[6]).lower(), _clean(f[7]), _clean(f[8]))
            if not re.fullmatch(r"F[1-9]", fid) or fid in fids:
                drops["bad_id"] += 1
            elif not sids or any(s not in unit_ids for s in sids) or any(x not in ("-", "") and x not in unit_ids for x in (imp, tgt)):
                drops["unknown_id"] += 1
            elif acct not in V.T3_ACCT or act not in V.T3_ACT or eff not in V.T3_EFFECT or entry not in ("y", "n"):
                drops["bad_enum"] += 1
            elif len(fids) >= CAPS["F"]:
                drops["cap_exceeded"] += 1
            else:
                fids.add(fid)
                recs["findings"].append({"fid": fid, "sents": sids, "acct": acct, "act": act, "effect": eff, "entry": entry == "y",
                                         "improper": None if imp in ("-", "") else imp, "target": None if tgt in ("-", "") else tgt})
        elif kind == "R":
            a_, b_ = (_clean(f[1]), _clean(f[2])) if len(f) == 3 else ("", "")
            if len(f) != 3 or a_ not in fids or b_ not in fids or a_ == b_:
                drops["bad_id"] += 1
            elif {"stmt": a_, "entry": b_} in recs["repeats"]:
                drops["duplicate"] += 1
            else:
                recs["repeats"].append({"stmt": a_, "entry": b_})
        else:
            drops["not_a_record"] += 1
    status = "ok" if ended else ("partial" if recs["findings"] else "empty")
    return {**recs, "drops": dict(drops), "status": status, "n_lines": len(lines)}
