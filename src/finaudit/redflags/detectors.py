"""Deterministic red-flag detectors (no model). Each flag points at graph nodes, so every flag is traceable.

A numeric flag lists its table rows AND the paragraphs joined to those rows by `same_number` edges (the sentences
that talk about the same figure). A text flag lists its paragraph.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

from ..graph.build import DocGraph
from .catalog import BY_ID, RULES
from .tables import cur_prior, find_row, growth, table_of

REV = r"^(total )?(net )?(revenues?|sales)\b(?!.*(cost|deferred|percent|%|general|marketing|administrative|and |adjustments))|^customer services$"
COST = r"^(total )?cost of (revenues?|sales|goods sold|products sold|services?( provided)?)\b|^(total )?(product|service)s? costs?$"
AR = r"^(accounts |trade )?receivables?(, net| net)?$"
AR_EXCLUDE = r"^allowance|days|sold|securitiz|tax|income|other|related|interest|notes|financed|loan|increase|decrease|change"
INV = r"^inventor(y|ies)(, net)?$|^inventor(y|ies)\b(?!.*(increase|decrease|change|reserve))"
NI = r"^net (income|earnings|loss|\(loss\))"
CFO = r"net cash (provided by|used in|\(used in\)|from).{0,25}operating"
TA = r"^total assets$"
DEF = r"^(total )?(deferred|unearned) revenues?(, current| and customer deposits)?$|^(deferred|unearned) revenues?\b(?!.*(increase|decrease|change))"


@dataclass
class Flag:
    rule: str
    nodes: list[str]                 # the nodes the flag points at (rows first, then linked paragraphs)
    score: float                     # rule weight x how far past the threshold (text: x number of hits)
    detail: str                      # what was computed or matched, in words and numbers
    section: str = ""
    extra: dict = field(default_factory=dict)

    @property
    def name(self) -> str:
        return BY_ID[self.rule].name


def _linked_paragraphs(g: DocGraph, rows: list[str]) -> list[str]:
    out: list[str] = []
    for r in rows:
        for rel, o, d in g.neighbors(r):
            if rel == "same_number" and o not in out:
                out.append(o)
    return out


def _section(g: DocGraph, nid: str) -> str:
    cur = nid
    for _ in range(3):
        parent = next((o for r, o, d in g.neighbors(cur) if r == "contains" and d == "in"), None)
        if parent is None:
            return ""
        if g.nodes[parent].type == "SECTION":
            return g.nodes[parent].text[:60]
        cur = parent
    return ""


def _mk(g: DocGraph, rule: str, rows: list[str], x: float, detail: str, thr: float) -> Flag:
    over = max(0.0, x - thr) if rule not in ("N3", "N4") else max(0.0, x - thr) + 0.1
    return Flag(rule, rows + _linked_paragraphs(g, rows), BY_ID[rule].weight * (1 + over), detail, _section(g, rows[0]),
                {"value": round(x, 4), "threshold": thr})


def numeric_flags(g: DocGraph, thresholds: dict[str, float] | None = None) -> list[Flag]:
    th = {r.id: r.threshold for r in RULES if r.kind == "numeric"} | (thresholds or {})
    rev = find_row(g, REV)
    cost = find_row(g, COST, in_table=table_of(g, rev)) if rev else None
    cost = cost or find_row(g, COST)
    ar = find_row(g, AR, AR_EXCLUDE)
    inv, ni = find_row(g, INV), find_row(g, NI, r"per share|margin|%", allow_cashflow=True)
    cfo, ta, dr = find_row(g, CFO, allow_cashflow=True), find_row(g, TA), find_row(g, DEF)
    cp = {k: cur_prior(g, v) for k, v in dict(rev=rev, cost=cost, ar=ar, inv=inv, ni=ni, cfo=cfo, ta=ta, dr=dr).items() if v}
    out: list[Flag] = []
    gr = growth(cp["rev"]) if "rev" in cp else None
    if gr is not None and "ar" in cp and (ga := growth(cp["ar"])) is not None and ga - gr > th["N1"]:
        out.append(_mk(g, "N1", [rev, ar], ga - gr, f"receivables grew {ga:.0%} vs revenue {gr:.0%}", th["N1"]))
    if "cost" in cp and "inv" in cp and (gc := growth(cp["cost"])) is not None and (gi := growth(cp["inv"])) is not None and gi - gc > th["N2"]:
        out.append(_mk(g, "N2", [cost, inv], gi - gc, f"inventory grew {gi:.0%} vs cost of revenue {gc:.0%}", th["N2"]))
    if "rev" in cp and "cost" in cp and cp["rev"][0] and cp["rev"][1]:
        gm_c, gm_p = 1 - cp["cost"][0] / cp["rev"][0], 1 - cp["cost"][1] / cp["rev"][1]
        if gm_c > 0 and gm_p / gm_c > th["N3"]:
            out.append(_mk(g, "N3", [rev, cost], gm_p / gm_c, f"gross margin fell from {gm_p:.1%} to {gm_c:.1%} "
                                                                  f"(cost row used: '{g.nodes[cost].data.get('label', '')[:40]}')", th["N3"]))
    if gr is not None and 1 + gr > th["N4"]:
        out.append(_mk(g, "N4", [rev], 1 + gr, f"revenue grew {gr:.0%}", th["N4"]))
    if "ni" in cp and "cfo" in cp and "ta" in cp and cp["ta"][0]:
        tata = (cp["ni"][0] - cp["cfo"][0]) / abs(cp["ta"][0])
        if tata > th["N5"]:
            out.append(_mk(g, "N5", [ni, cfo, ta], tata, f"(net income - operating cash flow) / total assets = {tata:.1%}", th["N5"]))
    if "dr" in cp and gr is not None and gr > 0 and (gd := growth(cp["dr"])) is not None and gd < -th["N6"]:
        out.append(_mk(g, "N6", [dr, rev], -gd, f"deferred revenue fell {-gd:.0%} while revenue grew {gr:.0%}", th["N6"]))
    if "ni" in cp and "cfo" in cp and cp["ni"][0] > 0 and cp["cfo"][0] < 0:
        out.append(_mk(g, "N7", [ni, cfo], 0.0, "net income is positive but operating cash flow is negative", 0.0))
    return out


_NEG = re.compile(r"\b(no|not|none|never|without|did not|does not|do not|nor)\b[^.;]{0,50}$", re.I)
_STANDARD = re.compile(r"subtopic|accounting standards? update|\bASU\b|\bFASB\b|\bASC\b|new accounting pronouncement", re.I)


def _real_hit(rule_id: str, text: str, rx) -> list[str]:
    """Matches that are not negated ("did not identify any material weaknesses") and not accounting-standard boilerplate."""
    hits = []
    for m in rx.finditer(text):
        before = text[max(0, m.start() - 70): m.start()]
        if _NEG.search(before) and rule_id in ("T1", "T2", "T8", "T3"):
            continue
        if rule_id == "T8" and re.search(r"(amended and |^)restated|restated (certificate|articles|bylaws|by-laws|credit|agreement|plan|charter|declaration)|restate(d|ment) of (the )?(certificate|articles|bylaws|agreement)",
                                         text[max(0, m.start() - 15): m.end() + 40], re.I):
            continue
        if rule_id == "T2" and re.search(r"assessing the risk that a material weakness exists|reasonable assurance", text[max(0, m.start() - 80): m.end() + 80], re.I):
            continue
        if rule_id in ("T1", "T4", "T5") and _STANDARD.search(text[max(0, m.start() - 200): m.end() + 200]):
            continue
        hits.append(m.group(0))
    return hits


def text_flags(g: DocGraph) -> list[Flag]:
    out: list[Flag] = []
    pats = [(r, re.compile(r.pattern, re.I | re.S)) for r in RULES if r.kind == "text"]
    for n in g.nodes.values():
        if n.type != "PARAGRAPH" or len(n.text) < 60:
            continue
        sec = _section(g, n.id)
        if re.search(r"risk factors|forward-looking", sec, re.I) and not re.search(r"item 9a|controls", sec, re.I):
            weight_down = 0.5  # boilerplate risk language is common to every filing
        else:
            weight_down = 1.0
        for r, rx in pats:
            hits = _real_hit(r.id, n.text, rx) if r.id != "T6" else ([1] if rx.search(n.text) else [])
            if hits:
                m = rx.search(n.text)
                snippet = re.sub(r"\s+", " ", n.text[max(0, m.start() - 40): m.end() + 60])[:200]
                out.append(Flag(r.id, [n.id], r.weight * weight_down * (1 + 0.2 * (len(hits) - 1)), f"matched: ...{snippet}...", sec))
    return out


def detect(g: DocGraph, thresholds: dict[str, float] | None = None) -> list[Flag]:
    """All flags, strongest first."""
    flags = numeric_flags(g, thresholds) + text_flags(g)
    flags.sort(key=lambda f: (-f.score, f.nodes[0]))
    return flags
