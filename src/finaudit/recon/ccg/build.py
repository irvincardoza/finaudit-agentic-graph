"""Build a Claim-Check Graph (CCG) for one Task 1 or Task 2 input. Code only, no LLM.

Node types (Task 1): STATEMENT, LINE, NUMBER, REASON, CHECK
Node types (Task 2): STATEMENT, CLAIM, REASON, QUESTION
Edge types: says, about, reported, restated, explains, tests, asks
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any

# ----------------------------------------------------------------- graph container
@dataclass
class Node:
    id: str
    type: str
    text: str
    data: dict[str, Any] = field(default_factory=dict)


@dataclass
class Edge:
    src: str
    rel: str
    dst: str


@dataclass
class Graph:
    task: str
    nodes: list[Node] = field(default_factory=list)
    edges: list[Edge] = field(default_factory=list)

    def add(self, type_: str, text: str, **data: Any) -> str:
        prefix = {"STATEMENT": "S", "LINE": "L", "NUMBER": "N", "REASON": "R",
                  "CHECK": "K", "CLAIM": "C", "QUESTION": "Q"}[type_]
        nid = f"{prefix}{sum(1 for n in self.nodes if n.type == type_) + 1}"
        self.nodes.append(Node(nid, type_, text, dict(data)))
        return nid

    def link(self, src: str, rel: str, dst: str) -> None:
        self.edges.append(Edge(src, rel, dst))

    def node(self, nid: str) -> Node:
        return next(n for n in self.nodes if n.id == nid)

    def of_type(self, t: str) -> list[Node]:
        return [n for n in self.nodes if n.type == t]

    def to_dict(self) -> dict[str, Any]:
        return {"task": self.task,
                "nodes": [n.__dict__ for n in self.nodes],
                "edges": [e.__dict__ for e in self.edges]}


# ----------------------------------------------------------------- text helpers
_SENT = re.compile(r"(?<=[.!?])\s+(?=[A-Z(“\"•])|\s*\n+\s*|\s*\[…\]\s*|\s*…\s*")
_REASON = re.compile(
    r"\b(primarily due to|mainly due to|due primarily to|due to|primarily driven by|driven primarily by|driven by|"
    r"primarily attributable to|attributable to|primarily as a result of|as a result of|primarily a result of|"
    r"resulting from|primarily resulting from|reflects|reflecting|was influenced primarily by|"
    r"we attribute [^.]*? to|because of|led by)\b", re.I)


def sentences(text: str) -> list[str]:
    return [s.strip(" •") for s in _SENT.split(text) if s and len(s.strip(" •")) > 3]


def reasons_in(sentence: str) -> list[str]:
    """Return the phrase(s) a sentence gives as the cause, e.g. 'due to X'."""
    out = []
    for m in _REASON.finditer(sentence):
        tail = sentence[m.end():].strip()
        tail = re.split(r"(?<=[a-z0-9%)])\.\s|;", tail)[0].strip(" ,.")
        if len(tail) > 8:
            out.append(f"{m.group(0)} {tail}"[:220])
    # drop a reason that is only the tail of an earlier, longer reason
    return [r for i, r in enumerate(out) if not any(r.split(" ", 2)[-1] in o for o in out[:i])]


def _words(s: str) -> set[str]:
    stop = {"usd", "millions", "thousands", "billions", "pct", "the", "and", "of", "net", "total", "change",
            "increase", "income", "negative", "as", "stated", "rounded", "adjustment", "restatement"}
    return {w for w in re.findall(r"[a-z]+", s.lower().replace("_", " ")) if w not in stop and len(w) > 2}


def _line_label(key: str) -> str:
    k = re.sub(r"_(usd|pct)(_[a-z]+)?$|_usd_[a-z]+|_\(.*?\)", "", key)
    return k.replace("_", " ").strip().capitalize()


def _unit(key: str) -> str:
    for u in ("billions", "millions", "thousands"):
        if u in key:
            return f"${u[:-1]}" if "usd" in key else u
    return "%" if "pct" in key else ("$" if "usd" in key else "")


def _fmt(v: float, unit: str) -> str:
    if unit == "%":
        return f"{v:g}%"
    if unit.startswith("$"):
        sfx = {"$billion": "B", "$million": "M", "$thousand": "K"}.get(unit, "")
        return f"${v:,g}{sfx}"
    return f"{v:,g}"


# ----------------------------------------------------------------- Task 1
SAME_TOL = 0.005  # numbers within 0.5% count as "the same" (rounding)


def build_task1(inputs: dict[str, Any]) -> Graph:
    """Task 1: does management's explanation of a number still hold after the restatement?"""
    g = Graph("task1")
    rep, rest = inputs.get("reported_financials", {}), inputs.get("restated_financials", {})

    # 1. STATEMENT nodes: management's sentences, word for word
    stmt_ids = [(g.add("STATEMENT", s), s) for s in sentences(inputs["management_attribution"])]

    # 2. LINE nodes: each line in the financial tables, with its reported and restated NUMBERS
    line_ids: dict[str, str] = {}
    keys = list(rep) + [k for k in rest if k not in rep]
    for key in keys:
        unit = _unit(key)
        lid = g.add("LINE", _line_label(key), key=key, unit=unit)
        line_ids[key] = lid
        for basis, table in (("reported", rep), ("restated", rest)):
            for period, val in (table.get(key) or {}).items():
                nid = g.add("NUMBER", f"{period}: {_fmt(val, unit)} ({basis})", period=period, value=val, basis=basis)
                g.link(lid, basis, nid)

    # 3. STATEMENT -says about-> LINE (shared words), REASON -explains-> what the sentence is about
    for sid, s in stmt_ids:
        sw = _words(s)
        hits = [lid for key, lid in line_ids.items() if _words(key) and _words(key) <= sw | _words(key) & sw and _words(key) & sw]
        for lid in hits:
            g.link(sid, "about", lid)
        for r in reasons_in(s):
            rid = g.add("REASON", r)
            g.link(rid, "explains", sid)
            # a reason that names another line in the table can be tested against that line
            for key, lid in line_ids.items():
                kw = _words(key)
                if kw and len(kw & _words(r)) >= max(1, len(kw) - 1):
                    g.link(rid, "about", lid)

    add_checks(g, rep, rest, line_ids)
    return g


def add_checks(g: "Graph", rep: dict, rest: dict, line_ids: dict[str, str]) -> None:
    """CHECK nodes (code arithmetic) + tests edges; shared by the code-built and AI-built graphs."""
    for key, lid in line_ids.items():
        r_vals, s_vals = rep.get(key) or {}, rest.get(key) or {}
        label = g.node(lid).text
        shared = [p for p in r_vals if p in s_vals]
        if shared:
            diffs = {p: (s_vals[p] - r_vals[p]) / abs(r_vals[p]) if r_vals[p] else 0.0 for p in shared}
            same = all(abs(d) <= SAME_TOL for d in diffs.values())
            worst = max(diffs, key=lambda p: abs(diffs[p]))
            kid = g.add("CHECK", f"Did {label} stay the same after the restatement?",
                        answer="yes" if same else "no",
                        detail="same in every period" if same else f"{worst}: {diffs[worst]:+.1%}")
            g.link(kid, "tests", lid)
        else:
            kid = g.add("CHECK", f"Did {label} stay the same after the restatement?", answer="can't tell",
                        detail="no period appears in both tables")
            g.link(kid, "tests", lid)
        pr = sorted(r_vals)
        ps = sorted(s_vals)
        if len(pr) >= 2 and pr[:2] == ps[:2]:
            a, b = pr[0], pr[1]
            d_rep, d_rest = r_vals[b] - r_vals[a], s_vals[b] - s_vals[a]
            sign = lambda x: (x > 0) - (x < 0)
            kid = g.add("CHECK", f"Is {label} still moving the same way ({a}→{b})?",
                        answer="yes" if sign(d_rep) == sign(d_rest) else "no",
                        detail=f"reported {d_rep:+,g}, restated {d_rest:+,g}")
            g.link(kid, "tests", lid)
            if d_rep:
                kept = d_rest / d_rep
                kid = g.add("CHECK", f"How much of the reported {label} change is left after the restatement?",
                            answer=f"{kept:.0%}", detail=f"reported {d_rep:+,g}, restated {d_rest:+,g}")
                g.link(kid, "tests", lid)
    # a reason linked to a table line inherits that line's checks
    for e in [e for e in g.edges if e.rel == "about" and e.src.startswith("R")]:
        for k in [k for k in g.edges if k.rel == "tests" and k.dst == e.dst]:
            g.link(k.src, "tests", e.src)


def code_only_verdict_t1(g: Graph) -> str:
    """The no-AI shortcut, shown so nobody mistakes it for the graph's value: all numbers same -> holds up."""
    answers = [n.data["answer"] for n in g.of_type("CHECK") if n.text.startswith("Did ")]
    return "holds up" if answers and all(a == "yes" for a in answers) else "doesn't hold up"


# ----------------------------------------------------------------- Task 2
_RISK = re.compile(r"\b(if|may|could|might|risk|would)\b", re.I)
_ASSURE = re.compile(r"\b(we believe|will be sufficient|sufficient to|no events|do not believe|not material|"
                     r"not at risk|adequate|we have adopted|designed to)\b", re.I)
_METRIC = re.compile(r"\b(represents|consist(s|ing)? of|we report|metric|is calculated|defined as|is based on|based on)\b", re.I)
_AMOUNT = re.compile(r"(\$\s?[\d,.]+|\d+(\.\d+)?\s?%|\d[\d,.]*\s(million|billion))")
_OFFSET = re.compile(r"\b(partially offset|offset by|in addition|also|other factors|partly)\b", re.I)


def build_task2(inputs: dict[str, Any]) -> Graph:
    """Task 2: is this passage misleading? The graph lists the passage's claims and what to check for each."""
    g = Graph("task2")
    for s in sentences(inputs["passage"]):
        sid = g.add("STATEMENT", s)
        if reasons_in(s):
            kind = "cause"          # "X changed because of Y"
        elif _ASSURE.search(s):
            kind = "assurance"      # "we believe / no events / sufficient"
        elif _METRIC.search(s):
            kind = "definition"     # "this metric represents ..."
        elif _RISK.search(s):
            kind = "risk"           # "if ... could ..."
        else:
            kind = "fact"
        cid = g.add("CLAIM", f"{kind}: {s[:90]}{'…' if len(s) > 90 else ''}", kind=kind)
        g.link(sid, "says", cid)
        for r in reasons_in(s):
            rid = g.add("REASON", r)
            g.link(rid, "explains", cid)
            q = g.add("QUESTION", "Does the passage say how much of the change this reason explains?",
                      answer="yes" if _AMOUNT.search(r) else "no")
            g.link(q, "asks", rid)
        if kind == "cause":
            q = g.add("QUESTION", "Does the passage mention any other cause or offset?",
                      answer="yes" if _OFFSET.search(s) else "no")
            g.link(q, "asks", cid)
        if kind == "risk":
            q = g.add("QUESTION", "Is this written as something that might happen? (misleading only if it already did)",
                      answer="yes", needs_outside_facts=True)
            g.link(q, "asks", cid)
        if kind == "assurance":
            q = g.add("QUESTION", "Does the passage give numbers that back up the assurance?",
                      answer="yes" if _AMOUNT.search(s) else "no")
            g.link(q, "asks", cid)
            q2 = g.add("QUESTION", "Could the company already know something that contradicts it? (needs outside facts)",
                       answer="can't tell from the passage", needs_outside_facts=True)
            g.link(q2, "asks", cid)
        if kind == "definition":
            q = g.add("QUESTION", "Does the definition say what is left out or counted? (needs outside facts to verify)",
                      answer="can't tell from the passage", needs_outside_facts=True)
            g.link(q, "asks", cid)
    return g
