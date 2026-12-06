"""Graph-walking agent pipeline for one question (see docs/agents.md).

planner -> explorers (tools: search/traverse/read/note/finish) -> code check of every note -> judge -> critic with
follow-up explorers -> final judge. `ask(role, prompt) -> text` is any model call, so everything runs offline with a
scripted fake in tests. Code, not a model, runs every tool, validates every node ID and records every step.
"""
from __future__ import annotations

import json
import re
from typing import Any, Callable

from ..graph.ablate import shuffled, without
from ..graph.build import DocGraph
from ..verify import source_numbers, unsupported_number
from .tools import GraphTools, EDGE_TYPES, HUB_FANOUT, PREVIEW, READ_CAP, NOTE_CAP  # noqa: F401

Ask = Callable[[str, str], str]
VERDICT_KEY = {"task1": "attribution_correct", "task2": "is_misleading"}
MAX_SUBQ, MAX_STEPS, MAX_FOLLOW_STEPS, MAX_CHALLENGES = 4, 8, 6, 2
# Ablations (see run_walk): each switches off or damages ONE part of the pipeline so its contribution can be measured.
ABLATIONS = ("shuffle_edges", "no_same_number", "no_planner", "no_critic", "no_codecheck")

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
    from ..tasks.prompts import RULES, render_prompt
    text = re.sub(r"Return your answer as valid JSON.*$", "", render_prompt(task, inputs), flags=re.S).rstrip()
    return text, RULES[task]




def _check_note(note: dict, tools: GraphTools, verify: bool = True) -> str | None:
    """None if the note passes; otherwise the reason it is dropped. verify=False (the `no_codecheck` ablation) only
    requires that cited nodes exist."""
    ids = [i for i in note.get("ids") or [] if isinstance(i, str)]
    if not ids:
        return "no cited node"
    for i in ids:
        if i not in tools.g.nodes:
            return f"{i} does not exist"
        if verify and i not in tools.read_ids:
            return f"{i} was not read before citing"
    if not verify:
        return None
    texts = []
    for i in ids:  # a row is checked together with its table's column header (years, units)
        texts.append(tools.g.nodes[i].text)
        tbl = next((o for r, o, d in tools.g.neighbors(i) if r == "contains" and d == "in"
                    and tools.g.nodes[o].type == "TABLE"), None)
        if tbl:
            texts.append(tools.g.nodes[tbl].data.get("header", ""))
    bad = unsupported_number(str(note.get("fact", "")), source_numbers(texts))
    return f"number {bad} is not in the cited text" if bad else None


def _explore(subq: dict, question: str, tools: GraphTools, ask: Ask, max_steps: int, notebook: list[dict],
             who: str, verify: bool = True) -> dict:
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
            why = _check_note(note, tools, verify)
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
            why = _check_note(concl, tools, verify) if concl["ids"] else None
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


def run_walk(task: str, inputs: dict[str, Any], g: DocGraph, seeds: list[str], ask: Ask,
             ablate: frozenset[str] | set[str] = frozenset(), seed: int = 0) -> dict[str, Any]:
    """The full pipeline, or the pipeline with parts switched off (`ablate`, any of ABLATIONS):
    shuffle_edges  content edges re-paired at random, node degrees kept (graph/ablate.py)
    no_same_number the narrative-to-table edges removed
    no_planner     one sub-question from the input's own nodes instead of a plan
    no_critic      no critic and no follow-up explorers: the draft is the final answer
    no_codecheck   notes are saved without the check that their numbers are in the cited text"""
    unknown = set(ablate) - set(ABLATIONS)
    if unknown:
        raise ValueError(f"unknown ablation {sorted(unknown)}; choose from {ABLATIONS}")
    if "shuffle_edges" in ablate:
        g = shuffled(g, seed)
    if "no_same_number" in ablate:
        g = without(g, ("same_number",))
    verify = "no_codecheck" not in ablate
    tools = GraphTools(g, seeds)
    task_text, rule = _task_text(task, inputs)
    question = task_text + ("\n" + rule if rule else "")
    out: dict[str, Any] = {"seeds": seeds, "graph_stats": g.stats(), "ablate": sorted(ablate)}

    # 1. plan
    seed_text = "\n".join(f"[{s}] {tools._preview(s, 600)}" for s in seeds) or "(not found)"
    if "no_planner" in ablate:
        plan, subqs = {"skipped": "no_planner ablation"}, []
    else:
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
    out["explorations"] = [_explore(q, question, tools, ask, MAX_STEPS, notebook, f"explorer_{q.get('id', i)}", verify)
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

    # 5. critic + follow-up explorers (skipped by the no_critic ablation)
    chs: list[dict] = []
    if "no_critic" not in ablate:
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
                                  question, tools, ask, MAX_FOLLOW_STEPS, notebook, f"explorer_{c['id']}", verify) for c in chs]

    # 6. final judge: only when the critic raised something. With no challenge the draft IS the final answer
    # (a second identical judge call would cost money and, at temperature 0, return the same text).
    if chs:
        ch_text = "CHALLENGES (reply to every one):\n" + "\n".join(f"{c['id']}: {c['text']}" for c in chs)
        final, raw = judge(ch_text)
    else:
        final = draft
    valid = (isinstance(final.get(vk), bool) if vk else bool(final.get("answer")))
    out["final"] = ({k: final.get(k) for k in (vk or "answer", "explanation", "confidence", "reasoning", "replies")}
                    if valid else None)
    out["judge_calls"] = 2 if chs else 1
    if not valid:
        out["final_raw"] = raw
    out["notebook"] = notebook
    out["dropped_notes"] = [s["dropped_note"] for e in out["explorations"] + out["follow_ups"] for s in e["steps"]
                            if s.get("dropped_note")]
    out["layers"] = tools.layer
    out["read"] = sorted(tools.read_ids)
    return out

