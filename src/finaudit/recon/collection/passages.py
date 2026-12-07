"""Find candidate Task 1 / Task 2 passages in an extracted filing (offline; no LLM).

Annotators spend most of their time locating the management sentence that explains a change. This scans the
extracted text for:

* ``attribution``: a change verb near a causal connective ("increased ... primarily due to", "driven by",
  "as a result of") -> Task 1 ``management_attribution`` / Task 2 passage candidates;
* ``performance_claim``: streak/record/target language ("consecutive quarter", "record", "exceeded guidance")
  -> Task 2 candidates (claims an enforcement order may later call misleading, e.g. Rollins).

Each candidate is an exact substring of the extracted text (so ``verify_quote`` will pass) with offsets, the
paragraph it sits in, and a ready-to-paste curation-spec evidence stub. Candidates are leads, not labels.
"""
from __future__ import annotations

import re
from typing import Any

CHANGE = r"(increas\w*|decreas\w*|grew|grow\w*|declin\w*|improv\w*|rose|fell|higher|lower|expan\w*)"
CAUSE = r"(primarily|principally|mainly|largely|partially|partly)?\s*(due to|driven by|attributable to|as a result of|resulting from|reflect\w*|because of)"
ATTRIB_RE = re.compile(CHANGE + r"(?:[^.;]|\.(?=\d)){0,220}?" + CAUSE, re.I)  # a "." inside "$48.6" does not end the clause
CLAIM_RE = re.compile(r"(consecutive (quarter|year)s?|record (revenue|earnings|quarter|year|sales)|all-time high|exceeded (guidance|expectations)|"
                      r"in line with (guidance|expectations)|strong demand|organic growth)", re.I)
PNL_RE = re.compile(r"\b(net revenues?|revenues?|net sales|gross sales|sales|gross (profit|margin)|cost of (revenues?|sales|goods|products)|"
                    r"operating (income|loss|margin)|net (income|loss|earnings)|earnings per share|EPS|EBITDA)\b", re.I)


def _paragraph_bounds(text: str, a: int, b: int, max_len: int = 1500) -> tuple[int, int]:
    start = text.rfind("\n", 0, a)
    start = 0 if start == -1 else start + 1
    end = text.find("\n", b)
    end = len(text) if end == -1 else end
    if end - start > max_len:  # very long line: fall back to sentence bounds
        s2 = max(text.rfind(". ", 0, a), start)
        e2 = text.find(". ", b)
        start, end = (s2 + 2 if s2 > start else start), (e2 + 1 if e2 != -1 else end)
    return start, end


def find_passages(text: str, kinds: tuple[str, ...] = ("attribution", "performance_claim"), max_results: int = 60,
                  section_hint: str | None = "management") -> list[dict[str, Any]]:
    """Return candidate paragraphs ranked by (in MD&A?, number of cues)."""
    md_a = None
    if section_hint:
        m = re.search(r"management.s discussion and analysis", text, re.I)
        md_a = m.start() if m else None
    found: dict[tuple[int, int], dict[str, Any]] = {}
    patterns = [("attribution", ATTRIB_RE), ("performance_claim", CLAIM_RE)]
    for kind, rx in patterns:
        if kind not in kinds:
            continue
        for m in rx.finditer(text):
            a, b = _paragraph_bounds(text, m.start(), m.end())
            para = text[a:b].strip()
            if len(para) < 80 or para.count("|") >= 3:  # skip table rows
                continue
            rec = found.setdefault((a, b), {"char_start": a, "char_end": b, "quote": text[a:b].strip(), "cues": [], "kinds": set()})
            rec["cues"].append(m.group(0)[:120])
            rec["kinds"].add(kind)
    out = []
    for rec in found.values():
        rec["kinds"] = sorted(rec["kinds"])
        rec["in_mdna"] = md_a is not None and rec["char_start"] >= md_a
        rec["pnl_line"] = bool(PNL_RE.search(rec["quote"][:200]))
        rec["score"] = len(rec["cues"]) + (2 if rec["in_mdna"] else 0) + (1 if len(rec["kinds"]) > 1 else 0) + (3 if rec["pnl_line"] else 0)
        out.append(rec)
    out.sort(key=lambda r: (-r["score"], r["char_start"]))
    return out[:max_results]


def spec_stub(rec: dict[str, Any], key: str, doc_key: str, role: str = "input_source") -> dict[str, Any]:
    return {"key": key, "doc": doc_key, "role": role, "quote": rec["quote"],
            "note": f"candidate from afb find-passages ({', '.join(rec['kinds'])}); cues: {rec['cues'][:3]}; VERIFY in the original filing"}
