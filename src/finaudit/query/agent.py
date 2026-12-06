"""Task 5: ask a filing a question. A model uses graph tools instead of reading the whole filing.

    answer = ask_filing(graph, "Which line items grew more than 50%?", client.ask)

The reply holds the answer, the node IDs it rests on, and every step (thought, tool, result). Code checks the answer:
every cited node must exist and have been read or returned by a tool, and every number the check covers (finaudit/verify.py:
3+ digits, decimals, percentages) must come from the cited nodes or from numbers the tools computed for them.
An answer that gives such a number and cites no node fails. A failing answer is returned with `valid: false` and the reason; it is
never silently repaired.
"""
from __future__ import annotations

import json
import re
from typing import Any, Callable

from ..agents.walk import _json
from ..graph.build import DocGraph
from ..verify import source_numbers, unsupported_number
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


def _check(answer: str, ids: list[str], tools: QueryTools, seen_text: list[str] | None = None) -> str | None:
    """None if the answer passes. Cited nodes must exist and have been read or returned by a tool. Every number the check
    covers (see finaudit/verify.py) must come from the CITED nodes (their text and column headers) or from numbers the
    tools computed for them (current, prior, % change). Numbers seen only in other tool output, or in nodes the answer does
    not cite, do not count. A numeric answer that cites no node fails."""
    for i in ids:
        if i not in tools.g.nodes:
            return f"{i} does not exist"
        if i not in tools.read_ids:
            return f"{i} was never read or returned by a tool"
    texts = []
    for i in ids:
        texts.append(tools.g.nodes[i].text)
        tbl = next((o for r, o, d in tools.g.neighbors(i) if r == "contains" and d == "in" and tools.g.nodes[o].type == "TABLE"), None)
        if tbl:
            texts.append(tools.g.nodes[tbl].data.get("header", ""))
    extra = [v for i in ids for v in tools.computed.get(i, [])]
    bad = unsupported_number(answer, source_numbers(texts, extra))
    if bad and not ids:
        return f"number {bad} is given but no node is cited"
    return f"number {bad} is not in the cited nodes or the numbers the tools computed for them" if bad else None
