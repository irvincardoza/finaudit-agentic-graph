"""Task 5: ask a filing a question. A model uses graph tools instead of reading the whole filing.

    answer = ask_filing(graph, "Which line items grew more than 50%?", client.ask)

The reply holds the answer, the node IDs it rests on, and every step (thought, tool, result). Code checks the answer:
every cited node must exist and have been read or returned by a tool, and every number of 3+ digits in the answer must
appear in the cited text or in a tool result. A failing answer is returned with `valid: false` and the reason; it is
never silently repaired.
"""
from __future__ import annotations

import json
import re
from typing import Any, Callable

from ..agents.walk import _json
from ..graph.build import DocGraph
from .tools import QueryTools

MAX_STEPS = 10

PROMPT = """You are helping an auditor query ONE company filing (10-K or 10-Q) that has been turned into a graph of
sections, paragraphs and table rows. You cannot see the whole filing; use the tools, one per step.

QUESTION: {question}

OUTLINE (section | title | size)
{outline}

TOOLS
  find_change {{"min_pct": 0.25, "direction": "up|down|either", "label": "words in row label", "min_abs": 0}}
       -> table rows whose current value moved by more than min_pct (0.25 = 25%) against the prior year, computed by code
  find_rows   {{"label": "words"}}                 -> rows with that label and their current and prior values
  search      {{"query": "keywords"}}              -> paragraphs and rows containing the words
  traverse    {{"ids": ["P12"], "edges": [optional: same_number, refers_to, about, mentions, same_table, next, section]}}
  read        {{"ids": ["P12", "T3.R4"]}}           -> full text of up to 6 nodes
  answer      {{"answer": "text", "ids": ["nodes the answer rests on"]}}   -> ends the session

RULES: copy numbers exactly as the tools show them. Cite only nodes a tool returned or you read. If the filing does not
contain the answer, say so in `answer` with empty ids. Steps left: {left}.

STEPS SO FAR
{history}

Return JSON only: {{"thought": "one sentence", "action": "...", "args": {{...}}}}
"""


def ask_filing(g: DocGraph, question: str, ask: Callable[[str, str], str], max_steps: int = MAX_STEPS) -> dict[str, Any]:
    tools = QueryTools(g, [])
    history: list[str] = []
    steps: list[dict[str, Any]] = []
    seen_text: list[str] = []
    result: dict[str, Any] = {"question": question, "answer": None, "cited": [], "valid": False, "why": "no answer given"}
    for i in range(max_steps):
        reply = ask("query", PROMPT.format(question=question, outline=tools.outline()[:5000],
                                             history="\n".join(history[-8:]) or "(none yet)", left=max_steps - i))
        try:
            x = _json(reply)
        except (ValueError, json.JSONDecodeError):
            steps.append({"step": i, "error": "unparseable reply", "raw": reply[:300]})
            history.append(f"[{i}] (reply was not valid JSON)")
            continue
        action, args, thought = x.get("action"), x.get("args") or {}, str(x.get("thought", ""))[:300]
        rec: dict[str, Any] = {"step": i, "thought": thought, "action": action, "args": args}
        ids = [s for s in args.get("ids") or [] if isinstance(s, str)]
        if action == "find_change":
            try:
                obs: Any = tools.find_change(float(args.get("min_pct", 0.25)), str(args.get("direction", "up")),
                                             str(args.get("label", "")), float(args.get("min_abs", 0)))
            except (TypeError, ValueError):
                obs = {"error": "bad arguments"}
        elif action == "find_rows":
            obs = tools.find_rows(str(args.get("label", "")))
        elif action == "search":
            obs = tools.search(str(args.get("query", "")))
        elif action == "traverse":
            obs = tools.traverse(ids, args.get("edges"))
        elif action == "read":
            obs = tools.read(ids)
        elif action == "answer":
            text = str(args.get("answer", ""))[:1500]
            why = _check(text, ids, tools, seen_text)
            result.update({"answer": text, "cited": ids, "valid": why is None, "why": why or "ok"})
            rec["observation"] = "answered"
            steps.append(rec)
            break
        else:
            obs = {"error": f"unknown action {action!r}"}
        shown = json.dumps(obs, ensure_ascii=False)
        seen_text.append(shown)
        rec["observation"] = obs
        steps.append(rec)
        history.append(f"[{i}] {thought} | {action} {json.dumps(args)[:150]} -> {shown[:1500]}")
    result["steps"] = steps
    result["nodes_read"] = len(tools.read_ids)
    return result


def _check(answer: str, ids: list[str], tools: QueryTools, seen_text: list[str]) -> str | None:
    for i in ids:
        if i not in tools.g.nodes:
            return f"{i} does not exist"
        if i not in tools.read_ids:
            return f"{i} was never read or returned by a tool"
    cited = re.sub(r"[,\s$]", "", " ".join(tools.g.nodes[i].text for i in ids) + " ".join(seen_text))
    bare = re.sub(r"\b(?:P\d+|T\d+(?:\.R\d+)?|SEC\d+)\b", " ", answer)
    for num in re.findall(r"\d[\d,]*(?:\.\d+)?", bare):
        if len(re.sub(r"\D", "", num)) >= 3 and num.replace(",", "") not in cited:
            return f"number {num} is not in the cited text or any tool result"
    return None
