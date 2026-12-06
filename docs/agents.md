# Graph-walking agents

The agents read a filing the way a researcher would: start at the sentence the question is about, follow the links
that matter, take notes, and answer from the notes. Code, not a model, runs every tool, checks every cited node ID and
records every step, so the whole path of reasoning can be read afterwards.

```mermaid
flowchart TD
    Q[Question + task input] --> L0[Layer 0: find the input's paragraph / rows in the graph]
    L0 --> P[Planner: understanding + up to 4 sub-questions, each with a start node]
    P --> E1[Explorer 1]
    P --> E2[Explorer 2]
    P --> E3[Explorer ...]
    E1 --> NB[(Notebook: cited facts)]
    E2 --> NB
    E3 --> NB
    NB --> CK{Code check: node exists, was read, numbers appear in the text}
    CK -->|fails| DR[dropped, logged]
    CK -->|passes| J1[Judge: draft answer from notebook only]
    J1 --> C[Critic: up to 2 objections]
    C --> F[Follow-up explorers]
    F --> J2[Judge: final answer, replies to each objection]
    C -->|no objection| FIN[Draft is the final answer]
```

| Agent | Default model | Job |
|---|---|---|
| Planner | Claude Opus 5.5 | reads the question, the filing outline and layer 0; writes what the question turns on and ≤4 sub-questions |
| Explorer | Claude Haiku 5.5 | one per sub-question, ≤8 steps (follow-ups ≤6). Tools: `search`, `traverse`, `read`, `note`, `finish` |
| Code check | none | drops a note whose cited node does not exist or was not read, or whose numbers (3+ digits, decimals, percentages) do not trace to the cited text: same number, rescaled by 1,000 / 1,000,000, or simple arithmetic on cited numbers (`finaudit/verify.py`). Signs, columns and small whole numbers are not checked |
| Judge | Claude Opus 5.5 | answers from the checked notebook only, with numbered reasoning steps |
| Critic | Claude Haiku 5.5 | ≤2 objections, each becomes a follow-up sub-question; the judge must accept or rebut each |

Models and prices are set in `configs/default.toml`.

## Tools (`agents/tools.py`)

| Tool | Does |
|---|---|
| `search {"query"}` | paragraphs/rows anywhere in the filing containing at least half the words |
| `traverse {"ids", "edges"}` | neighbours through `same_number`, `refers_to`, `about`, `mentions`, `same_table`, `next`, `section` |
| `read {"ids"}` | full text of ≤6 nodes (a node must be read before it can be cited) |
| `note {"fact", "ids"}` | save a cited fact to the shared notebook (code-checked) |
| `finish {"answer", "ids"}` | end the sub-question; the answer is also saved as a cited note |

## Layers

The input's own paragraph (and, for Task 1, the table rows holding the reported numbers) is **layer 0**. A node first
reached by `traverse` from a layer-k node is layer k+1. A node first reached by `search` has no layer (a jump). Every
cited fact records its nodes' layers, so a run shows how far from the input the evidence sat (`RESULTS.md` lists the counts).

## Design sources

The tool set follows LocAgent (search / traverse / retrieve over a code graph) and the planning-plus-notebook loop of
GraphReader; the code check on notes and the critic are our additions.

## Using it from Python

```python
from finaudit.agents.walk import run_walk
from finaudit.graph.seeds import seed_nodes
seeds = seed_nodes(g, example["inputs"])                 # layer 0
result = run_walk("task2", example["inputs"], g, seeds, client.ask)   # client from finaudit.llm.make_client(cfg)
result["final"], result["notebook"], result["layers"]
```

Ablations (`run_walk(..., ablate={...})`, see [experiments.md](experiments.md)) switch off one part at a time. When the critic
raises no challenge the draft is the final answer (the judge is not called a second time).

`ask(role, prompt) -> text` is any function, so tests run the whole pipeline with a scripted fake
(`tests/test_agents.py`).
