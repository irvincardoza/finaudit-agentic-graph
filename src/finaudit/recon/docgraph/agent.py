"""Agentic extractor <-> judge loop over the full-filing document graph (protocol item 9, 2026-12-04).

Round 0 (layer 0): the judge sees the task input plus the seed nodes (where the input text and numbers sit in the filing).
Each later round:
  1. the judge returns its answer, a confidence (0-1), the questions it still has and any evidence it doubts;
  2. if confidence >= threshold or the round limit is hit, stop: the judge's last answer is the final answer;
  3. otherwise the extractor gets the judge's questions and doubts plus a MENU of graph neighbours of the current
     evidence (one layer further out), and returns: node IDs to add, keyword searches, a keep/drop reply to each doubt,
     and "not in the filing" for questions the filing cannot answer;
  4. code checks every ID against the menu, runs the keyword searches itself, applies the drops, and the next round starts.
Every reply is stored with what code accepted and dropped. `ask(role, prompt) -> text` is any model call, so the loop
runs offline with a fake. The failure analyst is separate and only ever runs after scoring, on wrong answers.
"""
from __future__ import annotations

import json
import re
from typing import Any, Callable

from ..method.prompts import RULES
from ..models.prompts import render_prompt
from .build import DocGraph, _norm

Ask = Callable[[str, str], str]
VERDICT_KEY = {"task1": "attribution_correct", "task2": "is_misleading"}
HUB_TYPES = {"ACCOUNT", "ENTITY", "SECTION", "TABLE", "FILING"}
# Edge ranks: how specific a link is. An exact shared number or an explicit "see Note 5" says the most; a shared topic
# hub the least. The menu lists candidates in this order so a limited menu keeps the strongest links.
RANK = {"same_number": 0, "refers_to": 1, "about": 2, "entity": 3, "same_table": 4, "account": 5, "next": 6, "search": 7}
MAX_EVIDENCE, MAX_ADD, MENU_SIZE, TEXT_CAP = 40, 6, 30, 900
HUB_FANOUT = 8  # at most this many members of one ACCOUNT/ENTITY hub per evidence node (v2)

JUDGE_TAIL = """
You also see EVIDENCE from the same original filing (nodes of a document graph, with IDs and how they connect).
Use it only if it helps. Return valid JSON with exactly these keys:
{{"{vk}": true or false, "explanation": "brief explanation citing node IDs",
  "confidence": a number from 0 to 1 for how sure you are,
  "questions": ["what you would still need to check in the filing, one short question each (empty if none)"],
  "doubts": [{{"id": "<evidence node ID>", "why": "why this evidence may be wrong or irrelevant"}}]}}
"""

JUDGE_TAIL_NOGRAPH = """
Return valid JSON with exactly these keys:
{{"{vk}": true or false, "explanation": "brief explanation",
  "confidence": a number from 0 to 1 for how sure you are,
  "questions": ["what you would still need to check, one short question each (empty if none)"],
  "doubts": []}}
"""

JUDGE_TAIL_FULL = """
You also see the full original filing above. Use it only if it helps. Return valid JSON with exactly these keys:
{{"{vk}": true or false, "explanation": "brief explanation quoting the filing where it matters",
  "confidence": a number from 0 to 1 for how sure you are,
  "questions": [],
  "doubts": []}}
"""

EXTRACTOR = """You help a judge by finding evidence in ONE company filing, represented as a graph.
The judge's task: {task_line}
The judge's questions: {questions}
Evidence the judge doubts: {doubts}

Evidence already shown (IDs): {have}

MENU of nodes one step further out in the graph (ID | type | how it connects | start of text):
{menu}

Return JSON only:
{{"add": [{{"id": "<ID from the MENU>", "why": "which question it helps"}}],
  "search": ["up to 2 keywords or short phrases to look for elsewhere in the filing"],
  "doubt_replies": [{{"id": "<doubted ID>", "keep": true or false, "why": "..."}}],
  "not_in_filing": ["questions the filing cannot answer"]}}
Rules: pick at most {max_add} IDs, only from the MENU. Do not answer the task yourself.
"""

FAILURE = """A two-agent system (an extractor that finds evidence in a company filing and a judge that answers) got this
case WRONG. Explain the most likely reason.
Task: {task_line}
Correct answer: {gold}
System's final answer: {pred} (confidence {conf})
Round-by-round transcript (evidence IDs, the judge's reasoning, its questions, what the extractor could not find).
Read the judge's reasoning: decide whether it failed for lack of context, wrong evidence, misreading numbers,
ignoring evidence it had, stopping too early, or because the task/rule is ambiguous for this case.
{transcript}
Return JSON only: {{"cause": one of {causes}, "explanation": "2-3 sentences", "evidence_that_was_missing": "what would have helped, or empty"}}
"""
CAUSES = ["missing_context", "wrong_evidence_chosen", "misread_numbers", "ignored_available_evidence",
          "overconfident_early_stop", "task_or_label_ambiguity", "other"]


def _json(text: str) -> dict[str, Any]:
    m = re.search(r"\{.*\}", text or "", re.S)
    if not m:
        raise ValueError("no JSON object")
    return json.loads(m.group(0))


def _preview(g: DocGraph, nid: str, n: int) -> str:
    t = re.sub(r"\s+", " ", g.nodes[nid].text)
    return t if len(t) <= n else t[: n - 1] + "…"


def _section_of(g: DocGraph, nid: str) -> str:
    for r, o, d in g.neighbors(nid):
        if r == "contains" and d == "in":
            if g.nodes[o].type == "SECTION":
                return _preview(g, o, 60)
            if g.nodes[o].type == "TABLE":
                return _section_of(g, o)
    return ""


def _first_para(g: DocGraph, sec: str) -> str | None:
    return next((o for r, o, d in g.neighbors(sec) if r == "contains" and d == "out" and g.nodes[o].type == "PARAGRAPH"), None)


def menu(g: DocGraph, evidence: list[str], limit: int = MENU_SIZE) -> list[tuple[str, str, int, tuple[str, str]]]:
    """Candidate nodes one hop (or one hub) away from the evidence.
    Returns (id, how it connects in words, rank, (edge type, evidence node it was reached from))."""
    have = set(evidence)
    cands: dict[str, tuple[str, int, tuple[str, str]]] = {}

    def offer(nid: str, why: str, rank: int, edge: tuple[str, str]) -> None:
        if nid in have or g.nodes[nid].type in HUB_TYPES:
            return
        if nid not in cands or rank < cands[nid][1]:
            cands[nid] = (why, rank, edge)

    for e in evidence:
        for rel, o, d in g.neighbors(e):
            t = g.nodes[o].type
            if rel in ("same_number", "next"):
                offer(o, f"{rel} {'from' if d == 'in' else 'with'} {e}", RANK[rel], (rel, e))
            elif rel == "refers_to" and t == "SECTION":
                p = _first_para(g, o)
                if p:
                    offer(p, f"{e} refers to section '{_preview(g, o, 40)}'", RANK["refers_to"], ("refers_to", e))
            elif rel == "mentions" and t in ("ENTITY", "ACCOUNT"):
                k = "entity" if t == "ENTITY" else "account"
                if t == "ACCOUNT":  # the note or section ABOUT this account comes first
                    for r2, o2, d2 in g.neighbors(o):
                        if r2 == "about" and (p := _first_para(g, o2)):
                            offer(p, f"start of section '{_preview(g, o2, 40)}' about {g.nodes[o].text}, which {e} is about",
                                  RANK["about"], ("about", e))
                members = [o2 for r2, o2, d2 in g.neighbors(o) if r2 == "mentions" and o2 != e]
                members.sort(key=lambda x: (g.nodes[x].type != "ROW", x))  # line items before paragraphs
                for o2 in members[:HUB_FANOUT]:
                    offer(o2, f"shares {t.lower()} {g.nodes[o].text} with {e}", RANK[k], (k, e))
            elif rel == "contains" and t == "TABLE":
                for r2, o2, d2 in g.neighbors(o):
                    if r2 == "contains" and d2 == "out" and g.nodes[o2].type == "ROW" and g.nodes[o2].data.get("values"):
                        offer(o2, f"same table as {e}", RANK["same_table"], ("same_table", e))
    ranked = sorted(cands.items(), key=lambda kv: (kv[1][1], kv[0]))
    return [(nid, why, rank, edge) for nid, (why, rank, edge) in ranked[:limit]]


def search(g: DocGraph, term: str, have: set[str], k: int = 3) -> list[str]:
    words = [w for w in re.findall(r"[a-z0-9&]+", term.lower()) if len(w) > 2]
    if not words:
        return []
    scored = []
    for n in g.nodes.values():
        if n.type not in ("PARAGRAPH", "ROW") or n.id in have:
            continue
        t = _norm(n.text)
        hits = sum(1 for w in words if w in t)
        if hits == len(words):
            scored.append((-(t.count(words[0])), n.id))
    return [nid for _, nid in sorted(scored)[:k]]


def render_evidence(g: DocGraph, evidence: list[str], why: dict[str, str]) -> str:
    out = []
    for nid in evidence:
        n = g.nodes[nid]
        head = f"[{nid}] {n.type.lower()} in '{_section_of(g, nid)}'"
        if why.get(nid):
            head += f" ({why[nid]})"
        body = _preview(g, nid, TEXT_CAP)
        if n.type == "ROW":
            tbl = next((o for r, o, d in g.neighbors(nid) if r == "contains" and d == "in"), None)
            if tbl and g.nodes[tbl].data.get("header"):
                body = f"table columns: {g.nodes[tbl].data['header']}\nrow: {body}"
        out.append(f"{head}\n{body}")
    return "\n\n".join(out)


def judge_prompt(task: str, inputs: dict[str, Any], evidence_text: str | None, full_filing: str | None = None) -> str:
    base = render_prompt(task, inputs)
    head, sep, tail = base.partition("Task:\n")
    tail = re.sub(r"Return your answer as valid JSON.*$", "", tail, flags=re.S).rstrip()
    if full_filing is not None:  # full-filing control: the whole original filing, no graph, no agents
        return (f"{head}THE FULL ORIGINAL FILING (the complete text, nothing removed):\n{full_filing}\n\n{sep}{tail}\n"
                f"{RULES[task]}" + JUDGE_TAIL_FULL.format(vk=VERDICT_KEY[task]))
    if evidence_text is None:  # no-graph control: identical wording, rule and output keys, no filing evidence
        return f"{head}{sep}{tail}\n{RULES[task]}" + JUDGE_TAIL_NOGRAPH.format(vk=VERDICT_KEY[task])
    # the team's existing decision rule (same text as the `rules` / `rules_doc*` conditions), added after the 2026-12-04 pilot
    return (f"{head}EVIDENCE from the original filing:\n{evidence_text}\n\n{sep}{tail}\n{RULES[task]}"
            + JUDGE_TAIL.format(vk=VERDICT_KEY[task]))


def run_case(task: str, inputs: dict[str, Any], g: DocGraph, seeds: list[str], ask: Ask,
             threshold: float = 0.8, max_rounds: int = 10, min_rounds: int = 2) -> dict[str, Any]:
    """min_rounds: the judge cannot stop before it has seen at least (min_rounds - 1) extractor layers
    (the 2026-12-04 pilot judge reported 0.95 confidence on layer 0 in 5/5 cases, so the loop never ran)."""
    vk = VERDICT_KEY[task]
    evidence = list(dict.fromkeys(seeds))[:MAX_EVIDENCE]
    why = {s: "layer 0: where the input sits in the filing" for s in evidence}
    layer = {s: 0 for s in evidence}
    rounds, final = [], None
    task_line = ("does management's explanation of the change still hold after the restatement?" if task == "task1"
                 else "is this passage misleading?")
    for rnd in range(max_rounds):
        jp = judge_prompt(task, inputs, render_evidence(g, evidence, why))
        jr = ask("judge", jp)
        rec: dict[str, Any] = {"round": rnd, "evidence": list(evidence), "judge_reply": jr, "dropped": []}
        try:
            j = _json(jr)
            ok = isinstance(j.get(vk), bool)
        except (ValueError, json.JSONDecodeError):
            j, ok = {}, False
        if not ok:
            rec["dropped"].append({"who": "judge", "why": f"no valid {vk} in reply"})
            rounds.append(rec)
            break
        conf = float(j.get("confidence", 0) or 0)
        final = {vk: j[vk], "explanation": str(j.get("explanation", "")), "confidence": conf, "round": rnd}
        rec["judge"] = {vk: j[vk], "confidence": conf, "questions": j.get("questions", []), "doubts": j.get("doubts", [])}
        if (conf >= threshold and rnd >= min_rounds - 1) or rnd == max_rounds - 1:
            rec["stop"] = "confident" if conf >= threshold else "round limit"
            rounds.append(rec)
            break
        m = menu(g, evidence)
        if not m:
            rec["stop"] = "no more graph neighbours"
            rounds.append(rec)
            break
        menu_text = "\n".join(f"{nid} | {g.nodes[nid].type.lower()} | {w} | {_preview(g, nid, 160)}" for nid, w, _, _ in m)
        doubts = [d for d in j.get("doubts", []) if isinstance(d, dict) and d.get("id") in evidence]
        ep = EXTRACTOR.format(task_line=task_line, questions=json.dumps(j.get("questions", [])), doubts=json.dumps(doubts),
                              have=", ".join(evidence), menu=menu_text, max_add=MAX_ADD)
        er = ask("extractor", ep)
        rec["extractor_reply"] = er
        try:
            x = _json(er)
        except (ValueError, json.JSONDecodeError):
            rec["dropped"].append({"who": "extractor", "why": "unparseable reply"})
            rounds.append(rec)
            continue
        allowed = {nid: w for nid, w, _, _ in m}
        edge_of = {nid: ed for nid, _, _, ed in m}
        added, detail = [], []
        for a in (x.get("add") or [])[:MAX_ADD]:
            nid = a.get("id") if isinstance(a, dict) else None
            if nid in allowed and nid not in evidence and len(evidence) < MAX_EVIDENCE:
                evidence.append(nid)
                why[nid] = f"layer {rnd + 1}: {allowed[nid]}"
                layer[nid] = rnd + 1
                added.append(nid)
                detail.append({"id": nid, "edge": edge_of[nid][0], "from": edge_of[nid][1], "agent": "extractor",
                               "reason": str(a.get("why", ""))[:300]})
            else:
                rec["dropped"].append({"who": "extractor", "item": a, "why": "not in the menu, duplicate or evidence full"})
        for term in (x.get("search") or [])[:2]:
            for nid in search(g, str(term), set(evidence)):
                if len(evidence) < MAX_EVIDENCE:
                    evidence.append(nid)
                    why[nid] = f"layer {rnd + 1}: keyword search '{term}'"
                    layer[nid] = rnd + 1
                    added.append(nid)
                    detail.append({"id": nid, "edge": "keyword", "from": None, "agent": "extractor", "reason": f"search '{term}'"})
        for d in x.get("doubt_replies") or []:
            if isinstance(d, dict) and d.get("keep") is False and d.get("id") in evidence and d.get("id") not in seeds:
                evidence.remove(d["id"])
                rec.setdefault("removed", []).append(d["id"])
        rec["added"] = added
        rec["added_detail"] = detail
        rec["not_in_filing"] = x.get("not_in_filing") or []
        rounds.append(rec)
        if not added and not rec.get("removed"):
            rec["stop"] = "extractor found nothing new"   # the judge's last answer stands
            break
    return {"final": final, "rounds": rounds, "n_rounds": len(rounds), "evidence_final": evidence,
            "layers": layer, "graph_stats": g.stats()}


def run_case_nograph(task: str, inputs: dict[str, Any], ask: Ask) -> dict[str, Any]:
    """Control: the same judge (prompt, decision rule, output keys) with no filing evidence and no extractor."""
    vk = VERDICT_KEY[task]
    jr = ask("judge", judge_prompt(task, inputs, None))
    rec: dict[str, Any] = {"round": 0, "evidence": [], "judge_reply": jr, "dropped": [], "stop": "no-graph control"}
    final = None
    try:
        j = _json(jr)
        if isinstance(j.get(vk), bool):
            final = {vk: j[vk], "explanation": str(j.get("explanation", "")), "confidence": float(j.get("confidence", 0) or 0), "round": 0}
            rec["judge"] = {vk: j[vk], "confidence": final["confidence"], "questions": j.get("questions", []), "doubts": []}
        else:
            rec["dropped"].append({"who": "judge", "why": f"no valid {vk} in reply"})
    except (ValueError, json.JSONDecodeError):
        rec["dropped"].append({"who": "judge", "why": "unparseable reply"})
    return {"final": final, "rounds": [rec], "n_rounds": 1, "evidence_final": [], "layers": {}, "graph_stats": {}}


def run_case_full(task: str, inputs: dict[str, Any], filing_text: str, ask: Ask) -> dict[str, Any]:
    """Control: the same judge with the ENTIRE original filing pasted into the prompt (what the graph is meant to avoid)."""
    vk = VERDICT_KEY[task]
    jr = ask("judge", judge_prompt(task, inputs, None, full_filing=filing_text))
    rec: dict[str, Any] = {"round": 0, "evidence": ["(full filing)"], "judge_reply": jr, "dropped": [], "stop": "full-filing control"}
    final = None
    try:
        j = _json(jr)
        if isinstance(j.get(vk), bool):
            final = {vk: j[vk], "explanation": str(j.get("explanation", "")), "confidence": float(j.get("confidence", 0) or 0), "round": 0}
            rec["judge"] = {vk: j[vk], "confidence": final["confidence"], "questions": [], "doubts": []}
        else:
            rec["dropped"].append({"who": "judge", "why": f"no valid {vk} in reply"})
    except (ValueError, json.JSONDecodeError):
        rec["dropped"].append({"who": "judge", "why": "unparseable reply"})
    return {"final": final, "rounds": [rec], "n_rounds": 1, "evidence_final": [], "layers": {},
            "graph_stats": {}, "filing_chars": len(filing_text)}


def failure_analysis(task: str, result: dict[str, Any], gold: bool, ask: Ask) -> dict[str, Any]:
    """Analysis only (never a label or score): why did a wrong final answer happen?"""
    vk = VERDICT_KEY[task]
    lines = []
    for r in result["rounds"]:
        j = r.get("judge", {})
        try:
            expl = str(_json(r.get("judge_reply", "")).get("explanation", ""))[:900]
        except (ValueError, json.JSONDecodeError):
            expl = "(unparseable)"
        lines.append(f"round {r['round']}: evidence {r['evidence']}, added next {r.get('added', [])}, "
                     f"judge said {j.get(vk)} (conf {j.get('confidence')}), stop {r.get('stop', '')}\n"
                     f"  judge's reasoning: {expl}\n  judge's questions: {j.get('questions')}\n"
                     f"  extractor said not in filing: {r.get('not_in_filing', [])}"
                     + (f"\n  critic's challenges: {[c['text'] for c in r['critic']['challenges'].values()]}" if r.get("critic") else "")
                     + (f"\n  judge's replies to the critic: {j.get('replies')}" if j.get("replies") else ""))
    fin = result.get("final") or {}
    p = FAILURE.format(task_line=task, gold=gold, pred=fin.get(vk), conf=fin.get("confidence"),
                       transcript="\n".join(lines), causes=json.dumps(CAUSES))
    reply = ask("analyst", p)
    try:
        out = _json(reply)
        if out.get("cause") not in CAUSES:
            out["cause"] = "other"
    except (ValueError, json.JSONDecodeError):
        out = {"cause": "other", "explanation": "unparseable analyst reply"}
    out["raw"] = reply
    return out
