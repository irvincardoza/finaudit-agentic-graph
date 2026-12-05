"""Task 4: red-flag localization. Find the places in a full filing that do not add up, ranked, each with its reason.

Step 1 (code):  detectors.detect(graph) -> candidate flags, every one pointing at graph nodes.
Step 2 (model, optional): one triage call ranks the candidates and writes a one-sentence reason per flag. Code checks
the reply: only listed candidates can be ranked, and every number of 3+ digits in a reason must appear in the text of
the flag's nodes. Unlisted candidates are kept after the ranked ones, so triage can reorder but never delete.
"""
from __future__ import annotations

import json
import re
from typing import Any, Callable

from ..graph.build import DocGraph
from .catalog import BY_ID
from .detectors import Flag, detect

TRIAGE = """You are an auditor reviewing automatic red flags raised on ONE company filing (a 10-K or 10-Q).
Each candidate cites its rule, the published work behind the rule, and the filing text it points at.
Rank the candidates from most to least worth an auditor's time, and give one sentence per candidate on why it matters
or why it is probably benign. Use only the text shown. Do not invent facts or numbers.

CANDIDATES
{candidates}

Return JSON only: {{"ranked": [{{"flag": "F3", "reason": "one sentence"}}]}}  (at most {k} entries, best first)
"""


def _text_of(g: DocGraph, flag: Flag, cap: int = 350) -> str:
    return " || ".join(re.sub(r"\s+", " ", g.nodes[n].text)[:cap] for n in flag.nodes[:3])


def localize(g: DocGraph, top_k: int = 10, ask: Callable[[str, str], str] | None = None,
             thresholds: dict[str, float] | None = None, pool: int = 30) -> dict[str, Any]:
    """Ranked red flags for one filing graph. `ask` (role "triage") is optional; without it the ranking is code-only."""
    flags = detect(g, thresholds)
    out: dict[str, Any] = {"source_id": g.source_id, "n_candidates": len(flags), "mode": "code" if ask is None else "triage"}
    cand = flags[:pool]
    ids = {f"F{i + 1}": f for i, f in enumerate(cand)}
    reasons: dict[str, str] = {}
    order = list(ids)
    dropped = []
    if ask is not None and cand:
        lines = [f"F{i + 1} | rule {f.rule} {f.name} ({BY_ID[f.rule].source}) | {f.detail} | nodes {', '.join(f.nodes[:4])} | {_text_of(g, f)}"
                 for i, f in enumerate(cand)]
        raw = ask("triage", TRIAGE.format(candidates="\n".join(lines), k=top_k))
        try:
            m = re.search(r"\{.*\}", raw, re.S)
            ranked = json.loads(m.group(0))["ranked"] if m else []
        except (ValueError, KeyError, json.JSONDecodeError):
            ranked = []
            dropped.append({"why": "triage reply was not valid JSON", "raw": raw[:300]})
        picked: list[str] = []
        for r in ranked:
            fid = r.get("flag") if isinstance(r, dict) else None
            if fid not in ids or fid in picked:
                dropped.append({"why": f"unknown or repeated flag {fid!r}"})
                continue
            cited = " ".join(g.nodes[n].text for n in ids[fid].nodes) + " " + ids[fid].detail
            cited = re.sub(r"[,\s$]", "", cited)
            bad = next((n for n in re.findall(r"\d[\d,]*(?:\.\d+)?", str(r.get("reason", "")))
                        if len(re.sub(r"\D", "", n)) >= 3 and n.replace(",", "") not in cited), None)
            if bad:
                dropped.append({"why": f"number {bad} in the reason is not in the flag's text", "flag": fid})
                continue
            picked.append(fid)
            reasons[fid] = str(r.get("reason", ""))[:300]
        order = picked + [f for f in order if f not in picked]
    out["flags"] = [{"rank": i + 1, "flag": fid, "rule": ids[fid].rule, "rule_name": ids[fid].name, "nodes": ids[fid].nodes,
                     "section": ids[fid].section, "score": round(ids[fid].score, 2), "detail": ids[fid].detail,
                     "source": BY_ID[ids[fid].rule].source, "reason": reasons.get(fid)}
                    for i, fid in enumerate(order[:top_k])]
    out["dropped_triage"] = dropped
    return out
