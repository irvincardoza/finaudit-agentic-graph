"""Render a Claim-Check Graph as (a) a plain-text block for the model, (b) Mermaid for people."""
from __future__ import annotations

from .build import Graph

TITLES = {"STATEMENT": "What the company wrote", "LINE": "Lines in the tables", "NUMBER": "Numbers",
          "REASON": "Reasons the company gives", "CHECK": "Checks (computed by code)",
          "CLAIM": "Claims in the passage", "QUESTION": "Questions to check"}


def to_text(g: Graph) -> str:
    out = []
    for t in ["STATEMENT", "CLAIM", "LINE", "NUMBER", "REASON", "CHECK", "QUESTION"]:
        ns = g.of_type(t)
        if not ns:
            continue
        out.append(f"## {TITLES[t]}")
        for n in ns:
            links = [f"{e.rel} {e.dst}" for e in g.edges if e.src == n.id]
            extra = ""
            if "answer" in n.data:
                extra = f" -> {n.data['answer']}" + (f" ({n.data['detail']})" if n.data.get("detail") else "")
            out.append(f"[{n.id}] {n.text}{extra}" + (f"   ({'; '.join(links)})" if links else ""))
        out.append("")
    return "\n".join(out).strip()


def to_mermaid(g: Graph) -> str:
    esc = lambda s, k=60: (s if len(s) <= k else s[: k - 1] + "…").replace('"', "'")
    lines = ["flowchart LR"]
    for n in g.nodes:
        label = n.text + (f" → {n.data['answer']}" if "answer" in n.data else "")
        lines.append(f'  {n.id}["{n.id} · {esc(label)}"]')
    for e in g.edges:
        lines.append(f"  {e.src} -- {e.rel} --> {e.dst}")
    return "\n".join(lines)
