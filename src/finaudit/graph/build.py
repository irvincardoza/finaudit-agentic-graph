"""Turn ONE original SEC filing into a document graph (plain rules, no LLM). See docs/graph.md.

Nodes: FILING, SECTION, PARAGRAPH, TABLE, ROW, ACCOUNT (hub), ENTITY (hub).
Edges: contains, next, mentions, about, same_number, refers_to.

Leakage guard: a restated filing, amendment, SEC order, 8-K or company-facts file is refused (`_FORBIDDEN`).
"""
from __future__ import annotations

import json
import re
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .vocab import ACCOUNTS

ALLOWED_SUFFIX = ("_orig", "_filing")  # the original filing only
GRAPH_VERSION = "v2"
_STOPW = set("""total other less with from that this these those year years ended ending fiscal million millions billion
thousand thousands increase increased decrease decreased compared respectively which primarily period periods months three
nine during were have been also related amount amounts approximately result results balance balances share shares
company company's net before after
the and for are was its our not but all any may can has had who how per""".split())
_SENT_SPLIT = re.compile(r"(?<=[.;!?])\s+(?=[A-Z(\"“])")
_ACC = {k: re.compile(v, re.I) for k, v in ACCOUNTS.items() if k != "OTHER"}
_PAGE = re.compile(r"^\s*(Field: /?Page.*|\d{1,3}|Table of Contents)\s*$", re.I)
_ITEM = re.compile(r"^\s*(?:PART\s+[IV]+\s*[,.\-–—|]?\s*)?ITEM\s+(\d{1,2}[AB]?)\.?\s*[|:.\-–—]?\s*([A-Za-z’'][^|]{2,140}?)\s*\.?\s*$", re.I)
_TOC_ROW = re.compile(r"\|\s*\d{1,3}\s*$")
_NOTE_LINE = re.compile(r"^\s*NOTE\s+(\d{1,2})\s*[.:\-–—|]?\s*([A-Z][^|]{2,90})$", re.I)
_NOTE = re.compile(r"^\s*(?:NOTE\s+)?(\d{1,2})\.?\s*[-–—:.]?\s+([A-Z][A-Za-z ,&'’()\-/]{3,90})$")
_MONEY = re.compile(r"\$\s?(\d[\d,]*(?:\.\d+)?)\s*(million|billion|thousand)?", re.I)
_NUM = re.compile(r"^\(?-?\$?\s*([\d,]+(?:\.\d+)?)\)?$")
_REF_NOTE = re.compile(r"\bNote\s+(\d{1,2})\b")
_REF_ITEM = re.compile(r"\bItem\s+(\d{1,2}[AB]?)\b")
_ENTITY = re.compile(r"\b[A-Z][A-Z&]{1,6}\b")
_ENTITY_STOP = set("""A I II III IV V VI US USA U.S GAAP SEC LLC INC CORP CO LP LTD NOTE ITEM PART USD EPS CEO CFO COO ASC ASU
FASB IRS IFRS LIBOR SOFR NA OK THE AND OR OF TO IN ON FOR BY AS AT IS IT BE WE OUR NO NOT PLC NYSE NASDAQ MD EBITDA
Q1 Q2 Q3 Q4 FY TBD ID PDF HTML XBRL ICFR PCAOB SOX ESPP RSU RSUS PSU EU UK DOJ FDA DE NY CA TX FORM""".split())


@dataclass
class DNode:
    id: str
    type: str
    text: str
    data: dict[str, Any] = field(default_factory=dict)


@dataclass
class DocGraph:
    source_id: str
    nodes: dict[str, DNode] = field(default_factory=dict)
    edges: list[tuple[str, str, str]] = field(default_factory=list)

    def add(self, nid: str, type_: str, text: str, **data: Any) -> str:
        self.nodes[nid] = DNode(nid, type_, text, data)
        return nid

    def link(self, a: str, rel: str, b: str) -> None:
        self.edges.append((a, rel, b))

    def neighbors(self, nid: str) -> list[tuple[str, str, str]]:
        """(relation, other node, direction) for every edge touching nid."""
        if not hasattr(self, "_adj"):
            adj: dict[str, list] = defaultdict(list)
            for a, r, b in self.edges:
                adj[a].append((r, b, "out"))
                adj[b].append((r, a, "in"))
            self._adj = adj  # type: ignore[attr-defined]
        return self._adj.get(nid, [])  # type: ignore[attr-defined]

    def stats(self) -> dict[str, Any]:
        by_t: dict[str, int] = defaultdict(int)
        by_r: dict[str, int] = defaultdict(int)
        for n in self.nodes.values():
            by_t[n.type] += 1
        for _, r, _ in self.edges:
            by_r[r] += 1
        return {"nodes": len(self.nodes), "edges": len(self.edges), "node_types": dict(by_t), "edge_types": dict(by_r)}

    def to_json(self) -> dict[str, Any]:
        return {"source_id": self.source_id, "nodes": [n.__dict__ for n in self.nodes.values()],
                "edges": [{"src": a, "rel": r, "dst": b} for a, r, b in self.edges]}

    @classmethod
    def from_json(cls, obj: dict[str, Any]) -> "DocGraph":
        g = cls(obj["source_id"])
        for n in obj["nodes"]:
            g.add(n["id"], n["type"], n["text"], **n.get("data", {}))
        for e in obj["edges"]:
            g.link(e["src"], e["rel"], e["dst"])
        return g


def _num(cell: str) -> float | None:
    c = cell.strip().replace("$", "").strip()
    m = _NUM.match(c)
    if not m or not re.search(r"\d", c):
        return None
    v = float(m.group(1).replace(",", ""))
    return -v if c.startswith(("(", "-")) else v  # (1,234) and -1,234 are both negative


def _content(s: str) -> set[str]:
    """Content words, cut to 5 letters so 'revenues'/'revenue' and 'receivable'/'receivables' match."""
    return {w[:5] for w in re.findall(r"[a-z]{3,}", s.lower()) if w not in _STOPW}


def _sig_digits(written: str) -> int:
    """Significant digits of a number as written. Zeros after a decimal point count ("100.00" has 5), trailing zeros of a
    whole number do not ("120,000" has 2): that is how precisely the text states the amount."""
    digits = re.sub(r"\D", "", written).lstrip("0")
    return len(digits) if "." in written else len(digits.rstrip("0"))


def _first_sentence(s: str) -> str:
    return _SENT_SPLIT.split(s, maxsplit=1)[0]


def _sentence_at(s: str, pos: int) -> str:
    start = 0
    for m in _SENT_SPLIT.finditer(s):
        if m.end() <= pos:
            start = m.end()
        else:
            return s[start:m.start()]
    return s[start:]


def _unit(block_text: str) -> float:
    t = block_text.lower()
    if "in millions" in t:
        return 1e6
    if "in billions" in t:
        return 1e9
    if "in thousands" in t:
        return 1e3
    return 1.0


_FORBIDDEN = re.compile(r"_(rest\w*|amend\w*|order\w*|8k\w*|companyfacts|aaer)$", re.I)


def build_docgraph(text: str, source_id: str, input_source: bool = False) -> DocGraph:
    """input_source=True: the caller found this source as the filing the example's input was quoted from
    (`input_source_for`). Restated filings, amendments, SEC orders, 8-Ks and company facts are refused either way."""
    if _FORBIDDEN.search(source_id) or not (source_id.endswith(ALLOWED_SUFFIX) or input_source):
        raise ValueError(f"{source_id}: only the original filing may be turned into a graph (leakage guard)")
    g = DocGraph(source_id)
    g.add("F", "FILING", source_id)
    lines = [ln for ln in text.split("\n") if not _PAGE.match(ln)]
    blocks, cur = [], []
    for ln in lines:
        st = ln.strip()
        head = None
        if st and len(st) < 170 and not _TOC_ROW.search(st):
            mi = _ITEM.match(st.replace("|", " "))
            mn = _NOTE_LINE.match(st)
            if mi and not re.search(r"\b(of this|see|refer|included in|in part|of the 10-k|of our|which|herein|incorporated)\b", st, re.I):
                head = ("ITEM", mi.group(1).upper(), st.replace(" | ", " "))
            elif mn:
                head = ("NOTE", mn.group(1), st.replace(" | ", " "))
                if re.search(r"\(continued\)\s*$", st, re.I):
                    head = ("NOTE_CONT", mn.group(1), st)
        if head:
            if cur:
                blocks.append(cur)
                cur = []
            blocks.append(head)
        elif st:
            cur.append(ln.rstrip())
        elif cur:
            blocks.append(cur)
            cur = []
    if cur:
        blocks.append(cur)

    sec = g.add("SEC0", "SECTION", "Cover and front matter")
    g.link("F", "contains", sec)
    n_sec = n_p = n_t = 0
    last_p: str | None = None
    unit_hint = 1.0
    entity_sections: dict[str, set[str]] = defaultdict(set)
    entity_nodes: dict[str, list[str]] = defaultdict(list)
    note_ids: dict[str, str] = {}
    item_ids: dict[str, str] = {}
    money_mentions: list[tuple[str, float, str, int]] = []  # (paragraph, amount, sentence, significant digits)
    rows_values: list[tuple[str, list[float]]] = []
    in_toc = True
    in_fin = False      # after Item 8 / "Financial Statements": all-capital note headings are allowed there
    last_note = 0

    def about(sec_id: str, title: str) -> None:
        for acc, rx in _ACC.items():
            if rx.search(title):
                aid = f"A:{acc}"
                if aid not in g.nodes:
                    g.add(aid, "ACCOUNT", acc)
                g.link(sec_id, "about", aid)

    for b in blocks:
        if isinstance(b, tuple):
            kind, key, title = b
            if kind == "NOTE_CONT":
                if key in note_ids:
                    sec = note_ids[key]
                    last_p = None
                    continue
                kind = "NOTE"
            n_sec += 1
            sec = g.add(f"SEC{n_sec}", "SECTION", title, **({"item": key} if kind == "ITEM" else {"note": key}))
            g.link("F", "contains", sec)
            (item_ids if kind == "ITEM" else note_ids)[key] = sec
            if kind == "ITEM":
                in_fin = key == "8" or bool(re.search(r"financial statements", title, re.I))
            else:
                last_note = int(key)
                about(sec, title)
            in_toc = False
            last_p = None
            continue
        joined = " ".join(s.strip() for s in b)
        # "9. | Income Taxes" (number and title in two cells) and "(4) Financing Arrangements" are note headings too
        head_txt = re.sub(r"^\s*(\(?\d{1,2}\)?\.?)\s*\|\s*", r"\1 ", joined) if len(b) == 1 and joined.count("|") == 1 else joined
        paren = bool(re.match(r"^\s*\(\d{1,2}\)", head_txt))
        head_txt_n = re.sub(r"^\s*\((\d{1,2})\)", r"\1.", head_txt)
        is_table = (sum(1 for s in b if s.count("|") >= 1) >= max(1, len(b) // 2) and any(s.count("|") >= 1 for s in b)
                    and head_txt == joined)
        single = len(b) == 1 and len(head_txt) < 140 and "|" not in head_txt
        m_note = _NOTE.match(head_txt_n) if single and not in_toc else None
        in_order = bool(m_note) and in_fin and int(m_note.group(1)) in (last_note + 1, last_note + 2)
        cont = bool(m_note) and re.search(r"\(continued\)\s*$", head_txt, re.I) and m_note.group(1) in note_ids
        if m_note and cont:  # a page-break repeat of a note heading: stay in the same note
            sec = note_ids[m_note.group(1)]
            last_p = None
            continue
        if (m_note and (in_order or not (joined.isupper() or paren or head_txt != joined))
                and len(m_note.group(2).split()) <= 10):
            n_sec += 1
            sec = g.add(f"SEC{n_sec}", "SECTION", head_txt.strip(), note=m_note.group(1))
            g.link("F", "contains", sec)
            note_ids.setdefault(m_note.group(1), sec)
            last_note = int(m_note.group(1))
            about(sec, head_txt)
            last_p = None
            continue
        if is_table:
            n_t += 1
            tid = g.add(f"T{n_t}", "TABLE", b[0].strip()[:160], unit=unit_hint)
            g.link(sec, "contains", tid)
            u = _unit(joined) if _unit(joined) != 1.0 else unit_hint
            g.nodes[tid].data["unit"] = u
            header = []
            for s in b:
                cells0 = s.split("|")
                data_vals = [v for v in (_num(c) for c in cells0[1:]) if v is not None and not (1990 <= v <= 2040 and float(v).is_integer())]
                if header and cells0[0].strip() and cells0[0].strip() != "$" and data_vals:
                    break  # first real data row: everything above it is the column header
                header.append(s.strip())
            g.nodes[tid].data["header"] = " / ".join(header[:4])[:400]
            for i, s in enumerate(b):
                cells = [c.strip() for c in s.split("|")]
                label = cells[0]
                vals = [v for v in (_num(c) for c in cells[1:]) if v is not None]
                if not label and not vals:
                    continue
                rid = g.add(f"{tid}.R{i + 1}", "ROW", s.strip(), label=label, values=vals, unit=u)
                g.link(tid, "contains", rid)
                if vals:
                    rows_values.append((rid, [v * u for v in vals]))
                _tag(g, rid, label, sec, entity_sections, entity_nodes)
            continue
        if len(joined) < 40:
            if _unit(joined) != 1.0:
                unit_hint = _unit(joined)
            continue
        if _unit(joined) != 1.0 and len(joined) < 120:
            unit_hint = _unit(joined)
        n_p += 1
        pid = g.add(f"P{n_p}", "PARAGRAPH", joined)
        g.link(sec, "contains", pid)
        if last_p:
            g.link(last_p, "next", pid)
        last_p = pid
        _tag(g, pid, joined, sec, entity_sections, entity_nodes, topic=_first_sentence(joined))
        for m in _MONEY.finditer(joined):
            v = float(m.group(1).replace(",", ""))
            mult = {"million": 1e6, "billion": 1e9, "thousand": 1e3}.get((m.group(2) or "").lower(), 1.0)
            digits = len(re.sub(r"\D", "", m.group(1)).lstrip("0"))
            sig = _sig_digits(m.group(1))
            if v * mult >= 1e5 and digits >= 3:  # "$1.1 million" is too coarse to identify one table cell
                money_mentions.append((pid, v * mult, _sentence_at(joined, m.start()), sig))
        for m in _REF_NOTE.finditer(joined):
            g.nodes[pid].data.setdefault("ref_notes", []).append(m.group(1))
        for m in _REF_ITEM.finditer(joined):
            g.nodes[pid].data.setdefault("ref_items", []).append(m.group(1).upper())
        if re.search(r"\bRisk Factors\b", joined):
            g.nodes[pid].data.setdefault("ref_items", []).append("1A")

    # entity hubs: names used in at least two different sections, and not everywhere
    for ent, secs in entity_sections.items():
        if len(secs) >= 2 and len(entity_nodes[ent]) <= 60:
            eid = g.add(f"E:{ent}", "ENTITY", ent)
            for n in sorted(set(entity_nodes[ent])):
                g.link(n, "mentions", eid)
    # same_number: a $ amount in text equal to a row value (compared without sign: text says "decreased by $5.0 million"
    # where the row holds -5,000), allowing for rounding in the text. Rows sit in $100k buckets; every bucket the
    # tolerance reaches is probed.
    by_bucket: dict[int, list[tuple[str, float]]] = defaultdict(list)
    for rid, vals in rows_values:
        for v in vals:
            if abs(v) >= 1e5:
                by_bucket[int(abs(v) // 1e5)].append((rid, abs(v)))
    seen = set()
    for pid, amt, sentence, sig in money_mentions:
        decimals_tol = max(0.006 * amt, 0.05e6 if amt >= 1e6 else 500)
        words = _content(sentence)
        for k in range(int((amt - decimals_tol) // 1e5), int((amt + decimals_tol) // 1e5) + 1):
            for rid, v in by_bucket.get(k, []):
                if abs(v - amt) > decimals_tol or (pid, rid) in seen:
                    continue
                # v2: a rounded amount alone matches many unrelated cells; also require the row to be about the same
                # thing as the sentence, unless the amount is precise enough (>= 5 significant digits) to stand alone
                lab = _content(g.nodes[rid].data.get("label", ""))
                if sig < 5 and len(words & lab) < min(2, len(lab) or 1):
                    continue
                seen.add((pid, rid))
                g.link(pid, "same_number", rid)
    # refers_to
    for n in list(g.nodes.values()):
        for k in dict.fromkeys(n.data.get("ref_notes", [])):
            if k in note_ids:
                g.link(n.id, "refers_to", note_ids[k])
        for k in set(n.data.get("ref_items", [])):
            if k in item_ids and item_ids[k] != n.id:
                g.link(n.id, "refers_to", item_ids[k])
    return g


def _tag(g: DocGraph, nid: str, text: str, sec: str, entity_sections, entity_nodes, topic: str | None = None) -> None:
    """Account hubs from `topic` (a row label, or a paragraph's first sentence), entity hubs from the whole text."""
    for acc, rx in _ACC.items():
        if rx.search(text if topic is None else topic):
            aid = f"A:{acc}"
            if aid not in g.nodes:
                g.add(aid, "ACCOUNT", acc)
            g.link(nid, "mentions", aid)
    for m in set(_ENTITY.findall(text)):
        if m not in _ENTITY_STOP and not m.isdigit():
            entity_sections[m].add(sec)
            entity_nodes[m].append(nid)




def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip().lower()
