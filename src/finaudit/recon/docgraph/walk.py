"""Graph-walking agents over the document graph of one original filing (PROTOCOL.md, 2026-12-04 entry).

Pipeline for one question:
  1. PLANNER    reads the question, the filing's outline (its sections) and layer 0 (where the input sits), then
                writes a short understanding of the question and up to MAX_SUBQ sub-questions, each with a starting
                point (node IDs or search terms).
  2. EXPLORERS  one per sub-question. Each walks the graph with three tools (search, traverse, read), one step per call,
                and writes cited notes into a shared notebook. Every step records a short visible rationale ("thought").
  3. CODE CHECK every note: cited IDs must exist and must have been read (or be layer 0), and every number with 3+
                digits in the note must appear in the cited text. Failing notes are dropped and logged.
  4. JUDGE      drafts an answer from the verified notebook only, with numbered reasoning steps citing notes.
  5. CRITIC     raises up to MAX_CHALLENGES challenges, each as a new sub-question; one explorer follows up each.
  6. JUDGE      gives the final answer, replying to every challenge.

`ask(role, prompt) -> text` is any model call (roles: planner, explorer, judge, critic), so everything runs offline
with a fake in tests. Code, not a model, runs every tool, validates every ID and records every step.
Layers: layer 0 = the input's own nodes; a node first reached by `traverse` from a layer-k node is layer k+1;
a node first reached by `search` has no layer (a jump).
"""
from __future__ import annotations

import json
import re
from typing import Any, Callable

from .build import DocGraph, _norm

Ask = Callable[[str, str], str]
VERDICT_KEY = {"task1": "attribution_correct", "task2": "is_misleading"}
MAX_SUBQ, MAX_STEPS, MAX_FOLLOW_STEPS, MAX_CHALLENGES = 4, 8, 6, 2
HUB_FANOUT, PREVIEW, READ_CAP, NOTE_CAP = 8, 160, 1500, 40
EDGE_TYPES = ("same_number", "refers_to", "about", "mentions", "same_table", "next", "section")


# ----------------------------------------------------------------------------------------------------------- tools
class GraphTools:
    """The three tools the explorers use. Pure code over the graph; also tracks what was read and each node's layer."""

    def __init__(self, g: DocGraph, seeds: list[str]):
        self.g = g
        self.read_ids: set[str] = set(seeds)
        self.layer: dict[str, int | None] = {s: 0 for s in seeds}

    def _section(self, nid: str) -> str:
        cur = nid
        for _ in range(3):
            parent = next((o for r, o, d in self.g.neighbors(cur) if r == "contains" and d == "in"), None)
            if parent is None:
                return ""
            if self.g.nodes[parent].type == "SECTION":
                return self.g.nodes[parent].text[:60]
            cur = parent
        return ""

    def _preview(self, nid: str, n: int = PREVIEW) -> str:
        t = re.sub(r"\s+", " ", self.g.nodes[nid].text)
        return t if len(t) <= n else t[: n - 1] + "…"

    def _seen(self, nid: str, layer: int | None) -> None:
        if nid not in self.layer:
            self.layer[nid] = layer

    def outline(self) -> str:
        lines = []
        for n in self.g.nodes.values():
            if n.type == "SECTION":
                kids = [o for r, o, d in self.g.neighbors(n.id) if r == "contains" and d == "out"]
                n_p = sum(1 for k in kids if self.g.nodes[k].type == "PARAGRAPH")
                n_t = sum(1 for k in kids if self.g.nodes[k].type == "TABLE")
                lines.append(f"{n.id} | {n.text[:70]} | {n_p} paragraphs, {n_t} tables")
        return "\n".join(lines)

    def search(self, query: str, k: int = 6) -> list[dict]:
        words = [w for w in re.findall(r"[a-z0-9&]+", str(query).lower()) if len(w) > 2]
        if not words:
            return []
        need = max(1, (len(words) + 1) // 2)
        scored = []
        for n in self.g.nodes.values():
            if n.type not in ("PARAGRAPH", "ROW"):
                continue
            t = _norm(n.text)
            hits = sum(1 for w in set(words) if w in t)
            if hits >= need:
                scored.append((-hits, n.id))
        out = []
        for _, nid in sorted(scored)[:k]:
            self._seen(nid, None)
            out.append({"id": nid, "how": f"search '{query}'", "section": self._section(nid), "text": self._preview(nid)})
        return out

    def traverse(self, ids: list[str], edges: list[str] | None = None, k: int = 12) -> list[dict]:
        want = set(edges or EDGE_TYPES)
        out: dict[str, dict] = {}

        def add(nid: str, how: str, src: str) -> None:
            if nid in out or nid in ids or self.g.nodes[nid].type not in ("PARAGRAPH", "ROW"):
                return
            src_layer = self.layer.get(src)
            self._seen(nid, None if src_layer is None else src_layer + 1)
            out[nid] = {"id": nid, "how": f"{how} from {src}", "section": self._section(nid), "text": self._preview(nid)}

        for src in ids:
            if src not in self.g.nodes:
                continue
            for rel, o, d in self.g.neighbors(src):
                t = self.g.nodes[o].type
                if rel in ("same_number", "next") and rel in want:
                    add(o, rel, src)
                elif rel == "refers_to" and "refers_to" in want and t == "SECTION":
                    first = next((x for r2, x, d2 in self.g.neighbors(o) if r2 == "contains" and d2 == "out"
                                  and self.g.nodes[x].type == "PARAGRAPH"), None)
                    if first:
                        add(first, f"refers_to section '{self.g.nodes[o].text[:40]}'", src)
                elif rel == "mentions" and t in ("ACCOUNT", "ENTITY"):
                    if t == "ACCOUNT" and "about" in want:
                        for r2, sec, d2 in self.g.neighbors(o):
                            if r2 == "about":
                                first = next((x for r3, x, d3 in self.g.neighbors(sec) if r3 == "contains" and d3 == "out"
                                              and self.g.nodes[x].type == "PARAGRAPH"), None)
                                if first:
                                    add(first, f"about: note '{self.g.nodes[sec].text[:40]}' on {self.g.nodes[o].text}", src)
                    if "mentions" in want:
                        members = sorted((x for r2, x, d2 in self.g.neighbors(o) if r2 == "mentions" and x != src),
                                         key=lambda x: (self.g.nodes[x].type != "ROW", x))
                        for x in members[:HUB_FANOUT]:
                            add(x, f"shares {t.lower()} {self.g.nodes[o].text}", src)
                elif rel == "contains" and d == "in" and t in ("TABLE", "SECTION"):
                    if t == "TABLE" and "same_table" in want:
                        for r2, x, d2 in self.g.neighbors(o):
                            if r2 == "contains" and d2 == "out":
                                add(x, "same_table", src)
                    if t == "SECTION" and "section" in want:
                        kids = [x for r2, x, d2 in self.g.neighbors(o) if r2 == "contains" and d2 == "out"
                                and self.g.nodes[x].type == "PARAGRAPH"]
                        for x in kids[:3]:
                            add(x, "same section (start)", src)
        return list(out.values())[:k]

    def read(self, ids: list[str]) -> list[dict]:
        out = []
        for nid in ids[:6]:
            if nid not in self.g.nodes:
                out.append({"id": nid, "error": "no such node"})
                continue
            n = self.g.nodes[nid]
            body = n.text if len(n.text) <= READ_CAP else n.text[:READ_CAP] + "…"
            if n.type == "SECTION":  # a heading alone says little: list what the section starts with
                kids = [o for r, o, d in self.g.neighbors(nid) if r == "contains" and d == "out"
                        and self.g.nodes[o].type in ("PARAGRAPH", "TABLE")][:8]
                body = f"section '{n.text}' starts with: " + " | ".join(f"{k}: {self._preview(k, 100)}" for k in kids)
            if n.type == "ROW":
                tbl = next((o for r, o, d in self.g.neighbors(nid) if r == "contains" and d == "in"), None)
                if tbl and self.g.nodes[tbl].data.get("header"):
                    body = f"table columns: {self.g.nodes[tbl].data['header']}\nrow: {body}"
            self.read_ids.add(nid)
            self._seen(nid, None)
            out.append({"id": nid, "type": n.type.lower(), "section": self._section(nid), "layer": self.layer.get(nid),
                        "text": body})
        return out


# ----------------------------------------------------------------------------------------------------------- prompts
PLANNER = """You plan how to answer a question using ONE company filing that has been turned into a graph of nodes
(sections, paragraphs, table rows) linked by edges (same number, cross-reference, note about a topic, same table, next
paragraph, shared topic or name).

QUESTION
{question}

FILING OUTLINE (section ID | title | size)
{outline}

LAYER 0 (where the question's input sits in the filing)
{seeds}

Return JSON only:
{{"understanding": "2-3 sentences: what the question turns on and which parts of the filing matter",
  "subquestions": [{{"id": "Q1", "q": "one specific thing to establish from the filing", "why": "how it bears on the answer",
                     "start": ["node IDs from layer 0 or the outline, or search terms in quotes"]}}]}}
At most {k} sub-questions. Each must be answerable from a filing (no outside facts, no later events).
"""

EXPLORER = """You explore ONE company filing, represented as a graph, to answer a sub-question. Work step by step.

MAIN QUESTION (context only, do not answer it): {question}
YOUR SUB-QUESTION: {subq}
START HERE: {start}

TOOLS (one per step):
  search   {{"query": "keywords"}}                    -> matching paragraphs/rows anywhere in the filing
  traverse {{"ids": ["P12"], "edges": [optional list]}} -> neighbours through edges: same_number, refers_to, about,
                                                          mentions, same_table, next, section
  read     {{"ids": ["P12", "T3.R4"]}}                  -> full text of up to 6 nodes (you must read a node before citing it)
  note     {{"fact": "one fact from what you read", "ids": ["P12"]}}  -> saved to the shared notebook
  finish   {{"answer": "short answer to your sub-question", "ids": ["cited node IDs"]}}

RULES: cite only nodes you have read. Copy numbers exactly as written in the node. Save each useful fact with `note` as
soon as you read it. Your `finish` answer is also passed to the judge, so cite the nodes it rests on. A note states what
the filing says, not your conclusion about the main question. If the filing does not answer the sub-question, finish and
say so.

STEPS SO FAR (thought, action, result):
{history}

Steps left: {left}. Return JSON only: {{"thought": "one or two sentences: why this step", "action": "...", "args": {{...}}}}
"""

JUDGE = """{task_text}
{rule}
EVIDENCE: a notebook of facts other agents found in the ORIGINAL filing. Every fact cites node IDs, and code has
checked that the IDs were read and that the fact's numbers appear in them. Use only this evidence and the input above.
{notebook}
{challenges}
Return valid JSON with exactly these keys:
{{{answer_spec}, "reasoning": ["step 1 citing notes like N3", "step 2", "..."],
  "explanation": "brief explanation", "confidence": a number from 0 to 1,
  "replies": [{{"challenge": "C1", "verdict": "accept" or "rebut", "why": "..."}}]}}
Keep "reasoning" to at most 6 short steps. "replies" is empty when there are no challenges.
"""

CRITIC = """You are a critic. Argue against the judge's draft answer as strongly as the evidence honestly allows.
QUESTION
{question}
NOTEBOOK
{notebook}
JUDGE'S DRAFT: {draft}
Return JSON only: {{"challenges": [{{"id": "C1", "text": "the objection, under 50 words",
                                      "subq": "what an explorer should establish in the filing to test it",
                                      "start": ["node IDs or search terms"]}}]}}
At most {k} challenges. Return an empty list if you find no real objection.
"""


def _json(text: str) -> dict[str, Any]:
    m = re.search(r"\{.*\}", text or "", re.S)
    if not m:
        raise ValueError("no JSON object")
    return json.loads(m.group(0))


def _task_text(task: str, inputs: dict[str, Any]) -> tuple[str, str]:
    """The task's own prompt without its output line, and the team's decision rule. task='explain' = free question."""
    if task == "explain":
        return f"QUESTION: {inputs['question']}", ""
    from ..method.prompts import RULES
    from ..models.prompts import render_prompt
    text = re.sub(r"Return your answer as valid JSON.*$", "", render_prompt(task, inputs), flags=re.S).rstrip()
    return text, RULES[task]


_NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")
_NODE_ID = re.compile(r"\b(?:P\d+|T\d+(?:\.R\d+)?|SEC\d+|[AE]:[A-Z&_]+)\b")


def _check_note(note: dict, tools: GraphTools) -> str | None:
    """None if the note passes; otherwise the reason it is dropped."""
    ids = [i for i in note.get("ids") or [] if isinstance(i, str)]
    if not ids:
        return "no cited node"
    for i in ids:
        if i not in tools.g.nodes:
            return f"{i} does not exist"
        if i not in tools.read_ids:
            return f"{i} was not read before citing"
    texts = []
    for i in ids:  # a row is checked together with its table's column header (years, units)
        texts.append(tools.g.nodes[i].text)
        tbl = next((o for r, o, d in tools.g.neighbors(i) if r == "contains" and d == "in"
                    and tools.g.nodes[o].type == "TABLE"), None)
        if tbl:
            texts.append(tools.g.nodes[tbl].data.get("header", ""))
    cited = re.sub(r"[,\s$]", "", " ".join(texts))
    fact = _NODE_ID.sub(" ", str(note.get("fact", "")))  # "P204" or "T8.R14" is a node ID, not a number
    for num in _NUM.findall(fact):
        digits = re.sub(r"\D", "", num)
        if len(digits) >= 3 and num.replace(",", "") not in cited:
            return f"number {num} is not in the cited text"
    return None


def _explore(subq: dict, question: str, tools: GraphTools, ask: Ask, max_steps: int, notebook: list[dict],
             who: str) -> dict:
    history: list[str] = []
    trace = []
    result = {"subq": subq, "steps": trace, "answer": None}
    for step in range(max_steps):
        p = EXPLORER.format(question=question[:2500], subq=subq.get("q", ""), start=json.dumps(subq.get("start") or []),
                            history="\n".join(history[-10:]) or "(none yet)", left=max_steps - step)
        reply = ask("explorer", p)
        try:
            x = _json(reply)
        except (ValueError, json.JSONDecodeError):
            trace.append({"step": step, "error": "unparseable reply", "raw": reply[:500]})
            history.append(f"[{step}] (your reply was not valid JSON)")
            continue
        action, args, thought = x.get("action"), x.get("args") or {}, str(x.get("thought", ""))[:300]
        rec: dict[str, Any] = {"step": step, "thought": thought, "action": action, "args": args}
        if action == "search":
            obs = tools.search(str(args.get("query", "")))
        elif action == "traverse":
            obs = tools.traverse([i for i in args.get("ids") or [] if isinstance(i, str)], args.get("edges"))
        elif action == "read":
            obs = tools.read([i for i in args.get("ids") or [] if isinstance(i, str)])
        elif action == "note":
            note = {"id": f"N{len(notebook) + 1}", "fact": str(args.get("fact", ""))[:400], "ids": args.get("ids") or [],
                    "by": who, "subq": subq.get("id")}
            why = _check_note(note, tools)
            if why or len(notebook) >= NOTE_CAP:
                obs = {"dropped": why or "notebook full"}
                rec["dropped_note"] = {**note, "why": obs["dropped"]}
            else:
                note["layers"] = {i: tools.layer.get(i) for i in note["ids"]}
                notebook.append(note)
                obs = {"saved": note["id"]}
        elif action == "finish":
            result["answer"] = {"text": str(args.get("answer", ""))[:600], "ids": args.get("ids") or []}
            concl = {"id": f"N{len(notebook) + 1}", "fact": f"[{subq.get('id')} answer] {result['answer']['text']}",
                     "ids": result["answer"]["ids"], "by": who, "subq": subq.get("id"), "kind": "sub-question answer"}
            why = _check_note(concl, tools) if concl["ids"] else None
            if concl["ids"] and not why and len(notebook) < NOTE_CAP:
                concl["layers"] = {i: tools.layer.get(i) for i in concl["ids"]}
                notebook.append(concl)
                rec["observation"] = f"finished; answer saved as {concl['id']}"
            else:
                rec["observation"] = "finished; answer not saved"
                rec["dropped_note"] = {**concl, "why": why or "no cited node"}
            trace.append(rec)
            break
        else:
            obs = {"error": f"unknown action {action!r}"}
        rec["observation"] = obs
        trace.append(rec)
        shown = json.dumps(obs, ensure_ascii=False)
        history.append(f"[{step}] thought: {thought} | {action} {json.dumps(args)[:200]} -> {shown[:1800]}")
    return result


def _notebook_text(notebook: list[dict], g: DocGraph) -> str:
    if not notebook:
        return "(no verified facts)"
    lines = []
    for n in notebook:
        lines.append(f"{n['id']}: {n['fact']} [cites {', '.join(n['ids'])}]")
    return "\n".join(lines)


def run_walk(task: str, inputs: dict[str, Any], g: DocGraph, seeds: list[str], ask: Ask) -> dict[str, Any]:
    tools = GraphTools(g, seeds)
    task_text, rule = _task_text(task, inputs)
    question = task_text + ("\n" + rule if rule else "")
    out: dict[str, Any] = {"seeds": seeds, "graph_stats": g.stats()}

    # 1. plan
    seed_text = "\n".join(f"[{s}] {tools._preview(s, 600)}" for s in seeds) or "(not found)"
    pr = ask("planner", PLANNER.format(question=question, outline=tools.outline()[:6000], seeds=seed_text, k=MAX_SUBQ))
    try:
        plan = _json(pr)
        subqs = [q for q in plan.get("subquestions") or [] if isinstance(q, dict) and q.get("q")][:MAX_SUBQ]
    except (ValueError, json.JSONDecodeError):
        plan, subqs = {"error": "unparseable planner reply", "raw": pr[:500]}, []
    if not subqs:  # fall back to one sub-question: the whole question, starting at layer 0
        subqs = [{"id": "Q1", "q": "What in the filing bears on the question, starting from the input's own text?",
                  "start": seeds}]
    out["plan"] = plan

    # 2-3. explore, with code-checked notes
    notebook: list[dict] = []
    out["explorations"] = [_explore(q, question, tools, ask, MAX_STEPS, notebook, f"explorer_{q.get('id', i)}")
                           for i, q in enumerate(subqs)]

    # 4. judge draft
    vk = VERDICT_KEY.get(task)
    spec = f'"{vk}": true or false' if vk else '"answer": "your answer to the question"'

    def judge(challenges: str) -> tuple[dict, str]:
        jr = ask("judge", JUDGE.format(task_text=task_text, rule=rule, notebook=_notebook_text(notebook, g),
                                       challenges=challenges, answer_spec=spec))
        try:
            return _json(jr), jr
        except (ValueError, json.JSONDecodeError):
            return {}, jr

    draft, raw = judge("")
    out["draft"] = {**draft, "raw": raw if not draft else None}

    # 5. critic + follow-up explorers
    cr = ask("critic", CRITIC.format(question=question, notebook=_notebook_text(notebook, g),
                                     draft=json.dumps({k: draft.get(k) for k in (vk or "answer", "explanation")})[:1500],
                                     k=MAX_CHALLENGES))
    try:
        chs = [c for c in _json(cr).get("challenges") or [] if isinstance(c, dict) and c.get("text")][:MAX_CHALLENGES]
    except (ValueError, json.JSONDecodeError):
        chs = []
    for i, c in enumerate(chs):
        c["id"] = f"C{i + 1}"
    out["challenges"] = chs
    out["follow_ups"] = [_explore({"id": c["id"], "q": c.get("subq") or c["text"], "start": c.get("start") or seeds},
                                  question, tools, ask, MAX_FOLLOW_STEPS, notebook, f"explorer_{c['id']}") for c in chs]

    # 6. final judge
    ch_text = ("CHALLENGES (reply to every one):\n" + "\n".join(f"{c['id']}: {c['text']}" for c in chs)) if chs else ""
    final, raw = judge(ch_text)
    valid = (isinstance(final.get(vk), bool) if vk else bool(final.get("answer")))
    out["final"] = ({k: final.get(k) for k in (vk or "answer", "explanation", "confidence", "reasoning", "replies")}
                    if valid else None)
    if not valid:
        out["final_raw"] = raw
    out["notebook"] = notebook
    out["dropped_notes"] = [s["dropped_note"] for e in out["explorations"] + out["follow_ups"] for s in e["steps"]
                            if s.get("dropped_note")]
    out["layers"] = tools.layer
    out["read"] = sorted(tools.read_ids)
    return out
