"""AI-built Claim-Check Graph for Task 1 (the "builder" agent).

An AI does the READING steps, one small call per step; code does the NUMBERS and checks everything the AI returns.

  Step 1  AI   split the quote into statements           -> STATEMENT nodes   (each must be an exact piece of the quote)
  Step 2  AI   give each table row a plain name           -> LINE nodes        (row keys must exist)
  Step 3  code one NUMBER node per row x period x table   -> reported/restated edges
  Step 4  AI   find the reason(s) inside each statement   -> REASON nodes + explains edges (exact piece of that statement)
  Step 5  AI   say which line each statement/reason is about -> about edges     (IDs must exist)
  Step 6  code the same CHECK nodes as the code-only graph -> tests edges

Anything the AI returns that fails a check is dropped and recorded in graph.dropped with the reason (never silently).
The AI never sees labels, never does arithmetic and never says whether the explanation holds; a second model
(the "judge") reads the finished graph in the normal one-call prompt (method t1s_ccg_ai).

`ask` is any function prompt -> text, so the builder runs offline in tests with a fake.
"""
from __future__ import annotations

import json
import re
from typing import Any, Callable

from .build import Graph, _fmt, _line_label, _unit, add_checks

Ask = Callable[[str], str]

P_STATEMENTS = """You split a company's explanation into separate claims.
Return JSON only: {{"statements": ["...", "..."]}}
Rules:
- Each statement is one claim, copied EXACTLY from the text (same words, same order, same punctuation). Do not rewrite.
- Split a long sentence where it makes a new claim (for example a new number or a new business line); keep a claim and its "because" part together.
- Cover the whole text, in order.

Text:
{quote}
"""

P_LINES = """You name the rows of a financial table in plain English.
Return JSON only: {{"lines": [{{"key": "<row key exactly as given>", "name": "<short plain name>"}}]}}
Rules: one entry per row key; use the row key exactly as given; the name says what the number is (no units).

Row keys:
{keys}
"""

P_REASONS = """You find the reasons a company gives for a change.
Return JSON only: {{"reasons": [{{"statement": "<statement id>", "reason": "<exact words>"}}]}}
Rules:
- A reason is the part that says WHY something changed (often after "due to", "driven by", "because", "reflects", "from").
- Copy the reason EXACTLY from that statement. Do not rewrite or combine statements.
- A statement can have zero, one or several reasons. If none, leave it out.

Statements:
{statements}
"""

P_LINKS = """You connect pieces of an explanation to the table lines they talk about.
Return JSON only: {{"about": [{{"from": "<S or R id>", "line": "<L id>"}}]}}
Rules:
- Link a statement or reason to a line only if it talks about that line's number (directly, or as the thing that drove it).
- Use only the ids listed below. Do not judge whether anything is true.

Lines:
{lines}

Statements and reasons:
{pieces}
"""


def _json(text: str) -> dict[str, Any]:
    m = re.search(r"\{.*\}", text or "", re.S)
    if not m:
        raise ValueError("no JSON object in reply")
    return json.loads(m.group(0))


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def build_task1_ai(inputs: dict[str, Any], ask: Ask) -> Graph:
    g = Graph("task1")
    g.dropped = []  # type: ignore[attr-defined]
    g.calls = []    # type: ignore[attr-defined]
    quote = inputs["management_attribution"]
    rep, rest = inputs.get("reported_financials", {}), inputs.get("restated_financials", {})

    def call(step: str, prompt: str) -> dict[str, Any]:
        reply = ask(prompt)
        g.calls.append({"step": step, "prompt": prompt, "reply": reply})  # type: ignore[attr-defined]
        try:
            return _json(reply)
        except (ValueError, json.JSONDecodeError) as e:
            g.dropped.append({"step": step, "item": reply, "why": f"unparseable reply: {e}"})  # type: ignore[attr-defined]
            return {}

    # Step 1: statements (AI), each must be an exact piece of the quote
    nq = _norm(quote)
    for s in call("statements", P_STATEMENTS.format(quote=quote)).get("statements", []):
        if isinstance(s, str) and _norm(s) and _norm(s) in nq:
            g.add("STATEMENT", _norm(s))
        else:
            g.dropped.append({"step": "statements", "item": s, "why": "not an exact piece of the quote"})  # type: ignore[attr-defined]

    # Step 2: line names (AI), keys must exist; fall back to the code name so no row is lost
    keys = list(rep) + [k for k in rest if k not in rep]
    names = {}
    for e in call("lines", P_LINES.format(keys="\n".join(keys))).get("lines", []):
        k = e.get("key") if isinstance(e, dict) else None
        if k in keys and str(e.get("name", "")).strip():
            names[k] = str(e["name"]).strip()
        else:
            g.dropped.append({"step": "lines", "item": e, "why": "unknown row key or empty name"})  # type: ignore[attr-defined]
    line_ids: dict[str, str] = {}
    for key in keys:
        if key not in names:
            g.dropped.append({"step": "lines", "item": key, "why": "AI gave no name; code name used"})  # type: ignore[attr-defined]
        lid = g.add("LINE", names.get(key, _line_label(key)), key=key, unit=_unit(key), named_by="ai" if key in names else "code")
        line_ids[key] = lid
        # Step 3: numbers (code)
        for basis, table in (("reported", rep), ("restated", rest)):
            for period, val in (table.get(key) or {}).items():
                nid = g.add("NUMBER", f"{period}: {_fmt(val, _unit(key))} ({basis})", period=period, value=val, basis=basis)
                g.link(lid, basis, nid)

    # Step 4: reasons (AI), each must be an exact piece of its statement
    stmts = {n.id: n for n in g.of_type("STATEMENT")}
    listing = "\n".join(f"{sid}: {n.text}" for sid, n in stmts.items())
    for e in call("reasons", P_REASONS.format(statements=listing)).get("reasons", []) if stmts else []:
        sid = e.get("statement") if isinstance(e, dict) else None
        r = _norm(str(e.get("reason", ""))) if isinstance(e, dict) else ""
        if sid in stmts and r and r in stmts[sid].text:
            if any(x.text == r for x in g.of_type("REASON")):
                continue
            rid = g.add("REASON", r)
            g.link(rid, "explains", sid)
        else:
            g.dropped.append({"step": "reasons", "item": e, "why": "unknown statement id or not an exact piece of it"})  # type: ignore[attr-defined]

    # Step 5: about links (AI), ids must exist
    lines = "\n".join(f"{lid}: {g.node(lid).text}" for lid in line_ids.values())
    pieces = "\n".join(f"{n.id}: {n.text}" for n in g.of_type("STATEMENT") + g.of_type("REASON"))
    valid_src = {n.id for n in g.of_type("STATEMENT") + g.of_type("REASON")}
    seen = set()
    for e in call("links", P_LINKS.format(lines=lines, pieces=pieces)).get("about", []) if valid_src else []:
        src, dst = (e.get("from"), e.get("line")) if isinstance(e, dict) else (None, None)
        if src in valid_src and dst in line_ids.values() and (src, dst) not in seen:
            seen.add((src, dst))
            g.link(src, "about", dst)
        else:
            g.dropped.append({"step": "links", "item": e, "why": "unknown id or duplicate"})  # type: ignore[attr-defined]

    # Step 6: checks (code), identical to the code-only graph
    add_checks(g, rep, rest, line_ids)
    return g


def graph_to_json(g: Graph) -> dict[str, Any]:
    d = g.to_dict()
    d["dropped"] = getattr(g, "dropped", [])
    return d


def graph_from_json(d: dict[str, Any]) -> Graph:
    from .build import Edge, Node
    g = Graph(d["task"])
    g.nodes = [Node(**n) for n in d["nodes"]]
    g.edges = [Edge(**e) for e in d["edges"]]
    return g


# ============================================================ Task 2 (passage only)
KINDS = ("cause", "risk", "assurance", "definition", "fact")
QUESTIONS = {  # fixed checklist per claim kind; the builder only answers from the passage, never "is it misleading?"
    "cause": ["Does the passage say how much of the change each reason explains?",
              "Does the passage mention any other cause or offset?"],
    "risk": ["Is this written as something that might happen in the future?",
             "Does the passage say whether it has already happened?"],
    "assurance": ["Does the passage give numbers or facts that back up the assurance?",
                  "Does the passage say what the assurance is based on?"],
    "definition": ["Does the passage say what is counted and what is left out?"],
    "fact": ["Does the passage give a number or source for this fact?"],
}

P2_CLAIMS = """You split a company's disclosure passage into separate claims and say what kind each claim is.
Return JSON only: {{"claims": [{{"text": "<exact words>", "kind": "<cause|risk|assurance|definition|fact>"}}]}}
Kinds:
- cause: says something changed BECAUSE of something ("due to", "driven by", "as a result of").
- risk: says something MIGHT happen ("if", "may", "could").
- assurance: reassures the reader ("we believe", "sufficient", "not material", "adequate").
- definition: says how a number or metric is defined or counted.
- fact: any other plain statement.
Rules: copy each claim EXACTLY from the passage (same words, same order); cover the whole passage in order.

Passage:
{passage}
"""

P2_REASONS = """You find the reasons inside "cause" claims.
Return JSON only: {{"reasons": [{{"claim": "<claim id>", "reason": "<exact words>"}}]}}
Rules: a reason is the part that says WHY something changed. Copy it EXACTLY from that claim. Zero or more per claim.

Cause claims:
{claims}
"""

P2_ANSWERS = """You answer a fixed checklist about each claim, using ONLY the passage. Do not judge whether the passage is misleading.
Return JSON only: {{"answers": [{{"question": "<question id>", "answer": "yes|no|can't tell", "quote": "<exact words from the passage that show it, or empty>"}}]}}
Rules: answer "yes" only if you can quote the exact words that show it. If the passage does not say, answer "no" or "can't tell".

Passage:
{passage}

Questions:
{questions}
"""


def build_task2_ai(inputs: dict[str, Any], ask: Ask) -> Graph:
    """Task 2 builder: claims + kinds (AI), reasons (AI), checklist answers with quotes (AI); code verifies every piece."""
    g = Graph("task2")
    g.dropped = []  # type: ignore[attr-defined]
    g.calls = []    # type: ignore[attr-defined]
    passage = inputs["passage"]
    npas = _norm(passage)

    def call(step: str, prompt: str) -> dict[str, Any]:
        reply = ask(prompt)
        g.calls.append({"step": step, "prompt": prompt, "reply": reply})  # type: ignore[attr-defined]
        try:
            return _json(reply)
        except (ValueError, json.JSONDecodeError) as e:
            g.dropped.append({"step": step, "item": reply, "why": f"unparseable reply: {e}"})  # type: ignore[attr-defined]
            return {}

    # Step 1 (AI): claims + kind; text must be an exact piece of the passage, kind must be one of five
    claims: dict[str, Any] = {}
    for e in call("claims", P2_CLAIMS.format(passage=passage)).get("claims", []):
        t = _norm(str(e.get("text", ""))) if isinstance(e, dict) else ""
        kind = e.get("kind") if isinstance(e, dict) else None
        if not (t and t in npas):
            g.dropped.append({"step": "claims", "item": e, "why": "not an exact piece of the passage"})  # type: ignore[attr-defined]
            continue
        if kind not in KINDS:
            g.dropped.append({"step": "claims", "item": e, "why": f"unknown kind {kind!r}; stored as fact"})  # type: ignore[attr-defined]
            kind = "fact"
        sid = g.add("STATEMENT", t)
        cid = g.add("CLAIM", f"{kind}: {t[:90]}{'…' if len(t) > 90 else ''}", kind=kind)
        g.link(sid, "says", cid)
        claims[cid] = (t, kind)

    # Step 2 (AI): reasons inside cause claims, exact pieces of that claim
    cause = {cid: t for cid, (t, k) in claims.items() if k == "cause"}
    if cause:
        listing = "\n".join(f"{cid}: {t}" for cid, t in cause.items())
        for e in call("reasons", P2_REASONS.format(claims=listing)).get("reasons", []):
            cid = e.get("claim") if isinstance(e, dict) else None
            r = _norm(str(e.get("reason", ""))) if isinstance(e, dict) else ""
            if cid in cause and r and r in cause[cid]:
                rid = g.add("REASON", r)
                g.link(rid, "explains", cid)
            else:
                g.dropped.append({"step": "reasons", "item": e, "why": "unknown claim id or not an exact piece of it"})  # type: ignore[attr-defined]

    # Step 3 (code): attach the fixed questions for each claim kind
    qs: dict[str, str] = {}
    for cid, (t, kind) in claims.items():
        for q in QUESTIONS[kind]:
            qid = g.add("QUESTION", q, answer="not answered")
            g.link(qid, "asks", cid)
            qs[qid] = f"{q} (about {cid}: \"{t}\")"

    # Step 4 (AI): answer the checklist from the passage; a "yes" must quote the passage, otherwise it becomes "can't tell"
    if qs:
        listing = "\n".join(f"{qid}: {text}" for qid, text in qs.items())
        for e in call("answers", P2_ANSWERS.format(passage=passage, questions=listing)).get("answers", []):
            qid = e.get("question") if isinstance(e, dict) else None
            ans = str(e.get("answer", "")).strip().lower() if isinstance(e, dict) else ""
            quote = _norm(str(e.get("quote", ""))) if isinstance(e, dict) else ""
            if qid not in qs or ans not in ("yes", "no", "can't tell"):
                g.dropped.append({"step": "answers", "item": e, "why": "unknown question id or answer"})  # type: ignore[attr-defined]
                continue
            node = g.node(qid)
            if ans == "yes" and not (quote and quote in npas):
                g.dropped.append({"step": "answers", "item": e, "why": "yes without an exact quote; set to can't tell"})  # type: ignore[attr-defined]
                ans, quote = "can't tell", ""
            node.data["answer"] = ans
            if quote and quote in npas:
                node.data["detail"] = f"\"{quote}\""
    return g
