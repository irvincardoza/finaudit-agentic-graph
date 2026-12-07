"""Multi-agent council over the full-filing document graph (protocol item 9, council variant, 2026-12-04).

Agents
  judge        answers the task; gives confidence, questions (each addressed to a section analyst) and replies to
               every open critic challenge (accept or rebut, citing node IDs). Cannot see the filing except evidence.
  critic       argues for the OPPOSITE answer as strongly as the evidence allows; raises challenges and says which
               section analyst should look for what. Never gives the final answer.
  analysts     three extractors, each limited to its own part of the filing:
                 mdna   - Management's Discussion and Analysis
                 fin    - financial statements and their notes (tables, notes)
                 other  - everything else (business, risk factors, controls, legal, exhibits)
               Each receives the questions/challenges routed to it and a menu of nodes from ITS region only
               (graph neighbours of current evidence + keyword hits), and returns IDs to add with a stance
               (supports the judge / against the judge / context) or "not in my section".
  code         the referee: builds the graph, routes questions, validates every ID against the menu it offered,
               enforces the original-filing-only rule, the evidence cap and the stop rule, and records everything.
Stop: (judge confidence >= threshold AND no open critic challenge AND round >= min_rounds-1) OR round limit
      OR no analyst added anything and the critic raised nothing new.
"""
from __future__ import annotations

import json
import re
from typing import Any

from ..method.prompts import RULES
from .agent import VERDICT_KEY, Ask, _json, _preview, judge_prompt, menu, render_evidence
from .build import DocGraph, _norm

REGIONS = {"mdna": "Management's Discussion and Analysis (MD&A)",
           "fin": "financial statements and their notes",
           "other": "rest of the filing (business, risk factors, controls, legal)"}
MAX_EVIDENCE, MAX_ADD_PER_ANALYST, REGION_MENU = 45, 4, 20

JUDGE_COUNCIL_TAIL = """
A critic and three section analysts work with you. Earlier rounds:
{history}

OPEN CHALLENGES from the critic (reply to EVERY one):
{challenges}

Return valid JSON with exactly these keys:
{{"{vk}": true or false, "explanation": "brief explanation citing node IDs",
  "confidence": a number from 0 to 1,
  "replies": [{{"challenge": "<challenge id>", "verdict": "accept" or "rebut", "why": "...", "ids": ["node IDs"]}}],
  "questions": [{{"to": "mdna" or "fin" or "other", "q": "what that analyst should look for"}}]}}
"""

CRITIC = """You are the CRITIC in a review of one company filing. Your job is to argue for the OPPOSITE of the judge's
answer as strongly as the evidence honestly allows, so that the judge does not settle too early.
Task: {task_line}
Decision rule: {rule}
Task input:
{task_input}

Evidence so far (from the original filing):
{evidence}

Judge's current answer: {vk} = {verdict} (confidence {conf})
Judge's reasoning: {reasoning}

Return JSON only:
{{"challenges": [{{"id": "C<n>", "text": "the strongest specific objection to the judge's answer",
                   "ask": "mdna" or "fin" or "other", "look_for": "what that analyst should search for"}}],
  "strength": a number from 0 to 1 for how strong the case against the judge is}}
Raise at most 3 challenges, each "text" under 60 words and "look_for" under 30 words.
If you honestly find no real objection, return an empty list and a low strength.
Do not repeat challenges the judge already answered: {answered}
"""

ANALYST = """You are the {region_name} analyst. You may only use nodes from YOUR part of one company filing.
The judge's task: {task_line}
Requests routed to you:
{requests}

Evidence already shown (IDs): {have}

MENU of nodes from your part of the filing (ID | type | how it connects | start of text):
{menu}

Return JSON only:
{{"add": [{{"id": "<ID from the MENU>", "stance": "supports_judge" or "against_judge" or "context", "why": "which request it answers and why that link leads to it"}}],
  "not_in_my_section": ["requests your part of the filing cannot answer"]}}
Pick at most {k} IDs, only from the MENU. Prefer specific links (same number, a cross-reference, the note about an
account) over a shared topic or a keyword match when both answer the request. Keep each "why" under 25 words and each not_in_my_section item under 20 words.
Do not answer the task.
"""

# ----------------------------------------------------------------------------- red-flag checklist (protocol item 11)
# Fixed questions from published sources, not from our cases. Each: id, region to search, question, source.
CHECKS: dict[str, list[dict[str, str]]] = {
    "task2": [
        {"id": "C1", "region": "mdna", "name": "claims vs filing",
         "q": "For each driver or assurance the passage states (e.g. 'X improved', 'no events indicate Y'), do figures or "
              "statements elsewhere in the filing show the opposite or a materially weaker picture?",
         "src": "half-truth: true only so far as it goes, omitting critical qualifying information (Macquarie v. Moab, 2024)"},
        {"id": "C2", "region": "fin", "name": "estimate-driven change",
         "q": "Is part of the change the passage describes caused by a change in an accounting estimate or assumption "
              "(depreciation rates, useful lives, residual values, reserves, allowances, fair-value inputs) that the "
              "passage presents as operating performance?",
         "src": "Beneish depreciation index (DEPI); estimate changes as earnings management"},
        {"id": "C3", "region": "mdna", "name": "known adverse trend",
         "q": "Does the filing show a known adverse trend or uncertainty (falling volumes, segment profit, margins, demand, "
              "channel inventory, liquidity) that the passage's framing implies is absent or temporary?",
         "src": "Reg. S-K Item 303 known trends and uncertainties"},
        {"id": "C4", "region": "fin", "name": "impairment indicators",
         "q": "If the passage says no impairment or no triggering events, does the filing show indicators such as declining "
              "segment results or cash flows, adverse industry or market conditions, a narrowing fair-value cushion, or a "
              "planned sale or restructuring of the unit?",
         "src": "ASC 350-20-35-3C goodwill impairment indicators"},
        {"id": "C5", "region": "mdna", "name": "external blame",
         "q": "Does the passage attribute results to external factors (currency, competition, macro conditions, weather) "
              "while the filing points to company-specific causes (pricing actions, channel inventory changes, pull-in "
              "sales, policy changes)?",
         "src": "half-truth attribution; Item 303 discussion of the causes of changes"},
        {"id": "C6", "region": "fin", "name": "quantification and offsets",
         "q": "Are the passage's drivers unquantified even though the filing has the amounts, or are offsets, one-time "
              "items or negatives that bear on the same claim left out?",
         "src": "the Task 2 decision rule (quantified claims, negatives and one-off items disclosed)"},
    ],
    "task1": [
        {"id": "C1", "region": "fin", "name": "other source of the change",
         "q": "Does the filing show another source of the change: estimate or reserve changes, acquisitions, one-time "
              "gains, related-party revenue, or revenue concentrated at period end?",
         "src": "the Task 1 decision rule's list of other sources"},
        {"id": "C2", "region": "fin", "name": "earnings-quality signals for the driver",
         "q": "For the stated driver, do receivables grow faster than revenue, does operating cash flow lag income, or did "
              "margins or depreciation rates change in a way that inflates the result?",
         "src": "Beneish indices (DSRI, TATA, GMI, DEPI)"},
        {"id": "C3", "region": "fin", "name": "judgmental recognition",
         "q": "Is the driver's revenue recognised under judgmental policies (bill-and-hold, sell-in to distributors, "
              "percentage of completion, variable consideration or royalty estimates)?",
         "src": "revenue-recognition red flags (ASC 606 estimates)"},
        {"id": "C4", "region": "mdna", "name": "driver substance",
         "q": "Does the MD&A give operating evidence for the stated driver (units, volumes, customers, prices) that the "
              "restatement does not touch?",
         "src": "Item 303 causes of changes; separates real volume from accounting amounts"},
    ],
}
T2_READING = ("Reading of the rule for this review: 'balancing context' means what the passage itself discloses. Facts found "
              "elsewhere in the filing are evidence for testing the passage's claims.\n")

CHECKLIST_TAIL = """
RED-FLAG CHECKLIST. Mark every check, citing evidence node IDs:
{checks}
"flag" = the evidence shows the problem; "clear" = the evidence shows it is not a problem; "not_applicable" = the passage
makes no such claim; "unknown" = you need more evidence (an analyst will be asked). Then apply the decision rule above.
Add this key to your JSON: "checks": [{{"id": "C1", "status": "flag" or "clear" or "not_applicable" or "unknown", "ids": ["node IDs"], "note": "under 30 words"}}]
"""


def _change_table(inputs: dict[str, Any]) -> str:
    """Task 1: exact facts computed by code from the task input (no model). Uses only numbers in the input; where the
    restated set lacks a period, the reported value is used and the line says so."""
    rep, res = inputs.get("reported_financials") or {}, inputs.get("restated_financials") or {}
    num = lambda v: isinstance(v, (int, float))
    lines, first = [], None
    for k, rp in rep.items():
        rp = {p: v for p, v in (rp or {}).items() if num(v)}
        rs = {p: v for p, v in (res.get(k) or {}).items() if num(v)}
        for p in rp:
            if p in rs and rp[p] != 0:
                lines.append(f"- {k} {p}: reported {rp[p]:,.2f}, restated {rs[p]:,.2f} "
                             f"({(rs[p] - rp[p]) / abs(rp[p]) * 100:+.1f}%)")
        per = list(rp)
        if len(per) < 2:
            continue
        a, b = per[0], per[-1]
        if b not in rs:
            continue
        ra, note = (rs[a], "") if a in rs else (rp[a], f" ({a} restated value not given; reported value used)")
        d_rep, d_res = rp[b] - rp[a], rs[b] - ra
        if first is None:
            first = (k, d_rep, d_res)
        flip = d_rep * d_res < 0
        what = ("the restated change has the OPPOSITE sign" if flip else
                f"{(d_rep - d_res) / abs(d_rep) * 100:.0f}% of the reported change removed" if d_rep else "no reported change")
        share = ""
        if k != first[0] and first[1] and first[2]:
            share = (f"; share of {first[0]} change: reported {d_rep / first[1] * 100:.0f}%, "
                     f"restated {d_res / first[2] * 100:.0f}%")
        lines.append(f"- {k} {a}->{b}: reported change {d_rep:+,.2f}, restated change {d_res:+,.2f}{note}, {what}{share}")
    return ("COMPUTED FACTS (exact, by code from the task input):\n" + "\n".join(lines) + "\n") if lines else ""


def _checks_from(j: dict[str, Any], task: str) -> dict[str, dict]:
    ids = {c["id"] for c in CHECKS[task]}
    out = {}
    for c in j.get("checks") or []:
        if isinstance(c, dict) and c.get("id") in ids:
            st = c.get("status") if c.get("status") in ("flag", "clear", "not_applicable", "unknown") else "unknown"
            out[c["id"]] = {"status": st, "ids": c.get("ids") or [], "note": str(c.get("note", ""))[:300]}
    for cid in ids - set(out):
        out[cid] = {"status": "unknown", "ids": [], "note": "(not answered)"}
    return out


def _salvage_adds(text: str) -> dict:
    """A reply cut off by the token limit still lists complete {"id": …, "stance": …} items: keep those."""
    adds = [{"id": m.group(1), "stance": m.group(2) or "context", "why": "(reply truncated)"}
            for m in re.finditer(r'\{"id":\s*"([^"]+)"(?:,\s*"stance":\s*"([a-z_]+)")?', text or "")]
    return {"add": adds, "not_in_my_section": [], "salvaged": True}


def _salvage_challenges(text: str) -> dict:
    out = []
    for m in re.finditer(r'"text":\s*"((?:[^"\\]|\\.)*)"\s*,\s*"ask":\s*"(mdna|fin|other)"(?:\s*,\s*"look_for":\s*"((?:[^"\\]|\\.)*)")?', text or ""):
        out.append({"text": m.group(1), "ask": m.group(2), "look_for": m.group(3) or ""})
    return {"challenges": out, "strength": None, "salvaged": True}


_MDNA = re.compile(r"management.?s discussion|results of operations|md&a", re.I)
_FIN = re.compile(r"financial statements|supplementary data|^\s*\d{1,2}\.\s", re.I)


def region_of(g: DocGraph, nid: str) -> str:
    cur, seen = nid, 0
    while seen < 4:
        parent = next((o for r, o, d in g.neighbors(cur) if r == "contains" and d == "in"), None)
        if parent is None:
            return "other"
        n = g.nodes[parent]
        if n.type == "SECTION":
            if n.data.get("note") is not None or _FIN.search(n.text):
                return "fin"
            if _MDNA.search(n.text):
                return "mdna"
            return "other"
        cur, seen = parent, seen + 1
    return "other"


def region_menu(g: DocGraph, evidence: list[str], region: str, requests: list[str],
                use_graph: bool = True) -> list[tuple[str, str, tuple[str, str | None]]]:
    """Up to REGION_MENU candidates from one region: (id, how it connects, (edge type, from node)).
    Half the slots go to graph neighbours of the evidence (strongest edges first), the rest to keyword matches.
    use_graph=False is the keyword-only control (protocol item 10): every slot is a keyword match."""
    have = set(evidence)
    out: dict[str, tuple[str, tuple[str, str | None]]] = {}
    if use_graph:
        for nid, why, _, edge in menu(g, evidence, limit=400):
            if region_of(g, nid) == region:
                out.setdefault(nid, (why, edge))
            if len(out) >= REGION_MENU // 2:
                break
    words = [w for w in re.findall(r"[a-z][a-z&]{3,}", " ".join(requests).lower())
             if w not in {"what", "which", "does", "were", "that", "this", "with", "from", "have", "there", "whether", "filing",
                          "company", "look", "search", "find", "about", "their", "they", "into", "show", "shows"}]
    if words:
        scored = []
        for n in g.nodes.values():
            if n.type not in ("PARAGRAPH", "ROW") or n.id in have or n.id in out or region_of(g, n.id) != region:
                continue
            t = _norm(n.text)
            s = sum(1 for w in set(words) if w in t)
            if s >= 2:
                scored.append((-s, n.id))
        for _, nid in sorted(scored)[: REGION_MENU - len(out)]:
            out[nid] = (f"keyword match in {region}", ("keyword", None))
    return [(nid, why, edge) for nid, (why, edge) in list(out.items())[:REGION_MENU]]


def run_council(task: str, inputs: dict[str, Any], g: DocGraph, seeds: list[str], ask: Ask,
                threshold: float = 0.8, max_rounds: int = 10, min_rounds: int = 2, use_graph: bool = True,
                checklist: bool = False) -> dict[str, Any]:
    vk = VERDICT_KEY[task]
    task_line = ("does management's explanation of the change still hold after the restatement?" if task == "task1"
                 else "is this passage misleading?")
    task_input = json.dumps(inputs, ensure_ascii=False)[:3000]
    evidence = list(dict.fromkeys(seeds))[:MAX_EVIDENCE]
    why = {s: "layer 0: where the input sits in the filing" for s in evidence}
    # layer of each evidence node: 0 = the input's own paragraph/rows; a node reached by an edge from a layer-k node is
    # layer k+1; a keyword match is not reached through an edge, so it gets no layer ("jump")
    layer: dict[str, int | None] = {s: 0 for s in evidence}
    open_ch: dict[str, dict] = {}
    answered: list[str] = []
    history: list[str] = []
    rounds, final = [], None
    for rnd in range(max_rounds):
        rec: dict[str, Any] = {"round": rnd, "evidence": list(evidence), "dropped": []}
        ch_text = "\n".join(f"{cid}: {c['text']}" for cid, c in open_ch.items()) or "(none)"
        jp = judge_prompt(task, inputs, render_evidence(g, evidence, why))
        jp = jp[: jp.rfind("You also see EVIDENCE")] if "You also see EVIDENCE" in jp else jp
        if checklist:
            jp += ("\n" + (_change_table(inputs) if task == "task1" else T2_READING)
                   + CHECKLIST_TAIL.format(checks="\n".join(f"{c['id']} ({c['name']}): {c['q']}" for c in CHECKS[task])))
        jp += JUDGE_COUNCIL_TAIL.format(history="\n".join(history[-6:]) or "(first round)", challenges=ch_text, vk=vk)
        jr = ask("judge", jp)
        rec["judge_reply"] = jr
        try:
            j = _json(jr)
            ok = isinstance(j.get(vk), bool)
        except (ValueError, json.JSONDecodeError):
            j, ok = {}, False
        if not ok:
            rec["dropped"].append({"who": "judge", "why": f"no valid {vk}"})
            rounds.append(rec)
            break
        conf = float(j.get("confidence", 0) or 0)
        final = {vk: j[vk], "explanation": str(j.get("explanation", "")), "confidence": conf, "round": rnd}
        replies = [r for r in (j.get("replies") or []) if isinstance(r, dict) and r.get("challenge") in open_ch]
        for r in replies:
            answered.append(f"{r['challenge']} ({r.get('verdict')}): {open_ch[r['challenge']]['text']}")
            open_ch.pop(r["challenge"], None)
        rec["judge"] = {vk: j[vk], "confidence": conf, "replies": replies, "questions": j.get("questions", []),
                        "unanswered_challenges": list(open_ch)}
        unknown: list[str] = []
        if checklist:
            checks = _checks_from(j, task)
            rec["judge"]["checks"] = checks
            final["checks"] = checks
            unknown = [cid for cid, c in checks.items() if c["status"] == "unknown"]
        history.append(f"round {rnd}: judge {vk}={j[vk]} conf {conf}; replies {[(r['challenge'], r.get('verdict')) for r in replies]}")
        if rnd == max_rounds - 1:
            rec["stop"] = "round limit"
            rounds.append(rec)
            break
        if conf >= threshold and not open_ch and not unknown and rnd >= min_rounds - 1:
            rec["stop"] = "confident, no open challenges" + (", no unknown checks" if checklist else "")
            rounds.append(rec)
            break
        # critic
        cp = CRITIC.format(task_line=task_line, rule=RULES[task].strip(), task_input=task_input,
                           evidence=render_evidence(g, evidence, why), vk=vk, verdict=j[vk], conf=conf,
                           reasoning=final["explanation"][:1500], answered=json.dumps(answered[-6:]))
        cr = ask("critic", cp)
        rec["critic_reply"] = cr
        critic_failed = False
        try:
            c = _json(cr)
        except (ValueError, json.JSONDecodeError):
            c = _salvage_challenges(cr)
            critic_failed = not c["challenges"]
            rec["dropped"].append({"who": "critic", "why": "reply not valid JSON; " +
                                   (f"salvaged {len(c['challenges'])} complete challenge(s)" if c["challenges"] else "nothing salvaged")})
        new_ch = []
        for ch in (c.get("challenges") or [])[:3]:
            if isinstance(ch, dict) and ch.get("text"):
                cid = f"C{rnd}.{len(new_ch) + 1}"
                open_ch[cid] = {"text": str(ch["text"])[:400], "ask": ch.get("ask") if ch.get("ask") in REGIONS else "fin",
                                "look_for": str(ch.get("look_for", ""))[:300]}
                new_ch.append(cid)
        rec["critic"] = {"challenges": {k: open_ch[k] for k in new_ch}, "strength": c.get("strength")}
        history.append(f"round {rnd}: critic raised {[(k, open_ch[k]['text'][:120]) for k in new_ch]}")
        # route requests to the section analysts
        reqs: dict[str, list[str]] = {k: [] for k in REGIONS}
        for q in j.get("questions") or []:
            if isinstance(q, dict) and q.get("q"):
                for reg in ([q["to"]] if q.get("to") in REGIONS else list(REGIONS)):
                    reqs[reg].append(f"judge asks: {q['q']}")
            elif isinstance(q, str):
                for reg in REGIONS:
                    reqs[reg].append(f"judge asks: {q}")
        for cid in new_ch:
            reqs[open_ch[cid]["ask"]].append(f"critic {cid}: {open_ch[cid]['look_for'] or open_ch[cid]['text']}")
        by_id = {c["id"]: c for c in CHECKS[task]} if checklist else {}
        for cid in unknown:
            reqs[by_id[cid]["region"]].append(f"check {cid} ({by_id[cid]['name']}): {by_id[cid]['q']}")
        added, detail = [], []
        rec["analysts"] = {}
        for reg, rq in reqs.items():
            if not rq or len(evidence) >= MAX_EVIDENCE:
                continue
            m = region_menu(g, evidence, reg, rq, use_graph)
            if not m:
                rec["analysts"][reg] = {"menu": 0, "added": [], "note": "nothing in this section to offer"}
                continue
            mt = "\n".join(f"{nid} | {g.nodes[nid].type.lower()} | {w} | {_preview(g, nid, 160)}" for nid, w, _ in m)
            ar = ask(f"analyst_{reg}", ANALYST.format(region_name=REGIONS[reg], task_line=task_line, requests="\n".join(rq),
                                                      have=", ".join(evidence), menu=mt, k=MAX_ADD_PER_ANALYST))
            allowed = {nid: w for nid, w, _ in m}
            edge_of = {nid: ed for nid, _, ed in m}
            got = []
            try:
                a = _json(ar)
            except (ValueError, json.JSONDecodeError):
                a = _salvage_adds(ar)
                rec["dropped"].append({"who": f"analyst_{reg}", "why": f"reply not valid JSON; salvaged {len(a['add'])} complete item(s)"})
            for x in (a.get("add") or [])[:MAX_ADD_PER_ANALYST]:
                nid = x.get("id") if isinstance(x, dict) else None
                if nid in allowed and nid not in evidence and len(evidence) < MAX_EVIDENCE:
                    evidence.append(nid)
                    why[nid] = f"round {rnd + 1}, {reg} analyst, {x.get('stance', 'context')}: {allowed[nid]}"
                    got.append(nid)
                    frm = edge_of[nid][1]
                    layer[nid] = (layer[frm] + 1) if frm in layer and layer[frm] is not None else None
                    detail.append({"id": nid, "edge": edge_of[nid][0], "from": frm, "layer": layer[nid],
                                   "agent": f"analyst_{reg}",
                                   "stance": x.get("stance", "context"), "reason": str(x.get("why", ""))[:300]})
                else:
                    rec["dropped"].append({"who": f"analyst_{reg}", "item": x, "why": "not in its menu, duplicate or cap"})
            rec["analysts"][reg] = {"menu": len(m), "added": got, "not_in_my_section": a.get("not_in_my_section") or [],
                                    "reply": ar}
            added += got
        rec["added"] = added
        rec["added_detail"] = detail
        rec["not_in_filing"] = [n for v in rec["analysts"].values() for n in v.get("not_in_my_section", [])]
        history.append(f"round {rnd}: analysts added {added or 'nothing'}")
        rounds.append(rec)
        if not added and not new_ch and not critic_failed and not unknown:
            rec["stop"] = "no new evidence and no new challenge"
            break
    return {"final": final, "rounds": rounds, "n_rounds": len(rounds), "evidence_final": evidence,
            "open_challenges_at_end": list(open_ch), "graph_stats": g.stats(), "layers": layer, "navigation": "graph" if use_graph else "keyword",
            "checklist": checklist}
