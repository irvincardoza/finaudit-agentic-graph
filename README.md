# finaudit-agentic-graph

**Agentic document graphs for auditing SEC 10-K filings.**
Turn a full 10-K into a graph with plain rules, then let AI agents *walk* it instead of reading the whole filing:
start where the question points, follow the links, take cited notes, decide.

- **Tasks 1–3** are the three tasks of [AuditFraudBench](https://arxiv.org/abs/2606.08345) (profit-source attribution, misleading narrative, fraud pattern), run on a graph of the **original** 10-K.
- **Task 4 (ours): red-flag localization.** Find the places in a full filing that do not add up, using rules from published research.
- **Task 5 (ours): queryable 10-K.** Ask a filing questions ("which line items rose more than 50%?") and get answers with cited sources.

Everything in the graph builder, red-flag detectors and structured queries is plain Python, **standard library only**, no model and no API key. Models are used only by the agents, and only with `--live`.

```
git clone https://github.com/irvincardoza/finaudit-agentic-graph && cd finaudit-agentic-graph
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e .
fagg demo                                               # no key needed
```

## Contents

[Quick start](#quick-start) · [How the graph works](#how-the-graph-works) · [How the agents work](#how-the-agents-work) · [The five tasks](#the-five-tasks) · [3D diagram](#generate-a-3d-diagram) · [Data](#data) · [Code map](#code-map) · [Cost safety](#cost-safety) · [Tests](#tests) · [Limits](#limits) · [References](#references)

## Quick start

Python 3.11 or newer. No dependencies to install beyond the package itself (`pip install -e .[dev]` adds pytest).

```bash
fagg demo                     # builds a real filing's graph, lists red flags, runs a Task 5 query, writes graph3d.html
fagg data                     # lists Nick's reviewed examples
fagg graph example:ex_case_sncr_aaer4302_t2
```

```
src_case_sncr_aaer4302_orig10k: 2074 nodes, 3665 edges
nodes: ROW 938, PARAGRAPH 842, TABLE 217, SECTION 40, ACCOUNT 21, ENTITY 15, FILING 1
edges: contains 2037, next 806, mentions 751, same_number 49, refers_to 16, about 6
```

To use your own filing, pass its text file (tables written with `|` between cells). Name the file `*_orig.txt` to
confirm it is the **original** filing, not a restated one:

```bash
fagg graph my_company_orig.txt --json graph.json --html graph3d.html
fagg redflags my_company_orig.txt --top 10
fagg query my_company_orig.txt --min-pct 50 --direction up
```

For the paid agent commands, copy `.env.example` to `.env`, set `ANTHROPIC_API_KEY` (or `OPENROUTER_API_KEY` and
`provider = "openrouter"` in `configs/default.toml`), and see [Cost safety](#cost-safety).

## How the graph works

One original filing becomes one graph. Nodes are the pieces of the filing; edges say *why* two pieces are connected.

```mermaid
flowchart TD
    F[FILING] -->|contains| S7[SECTION: Item 7 MD&A]
    F -->|contains| S8[SECTION: Item 8 Financial Statements]
    F -->|contains| N10[SECTION: Note 10 Revenue]
    S7 -->|contains| P1("PARAGRAPH P390<br/>Net revenues increased $48.6 million to $476.8 million …")
    S7 -->|contains| P2("PARAGRAPH P391")
    P1 -->|next| P2
    S8 -->|contains| T1[TABLE T116]
    T1 -->|contains| R1["ROW T116.R5<br/>Net revenues | 476,750 | 428,117"]
    P1 -->|same_number| R1
    P1 -->|mentions| A[ACCOUNT A:REVENUE]
    R1 -->|mentions| A
    N10 -->|about| A
    P2 -->|refers_to| N10
```

| Node | What it is |
|---|---|
| FILING, SECTION | the document; an Item or a numbered note |
| PARAGRAPH, TABLE, ROW | a block of text word for word; a table; one table row with its numbers and unit |
| ACCOUNT, ENTITY | topic hubs (revenue, tax, …) and names used in several sections |

| Edge | Meaning |
|---|---|
| `contains`, `next` | structure and reading order |
| `same_number` | a dollar amount in a sentence equals a value in a table row, and the row is about the same thing |
| `refers_to` | the text says "Note 5" or "Item 1A" |
| `about`, `mentions` | a note or row/paragraph is about an account, or uses an entity's name |

The point of `same_number`: the MD&A sentence "net revenues increased $48.6 million to $476.8 million" is joined to the
table row that holds 476,750, wherever it sits in a 300-page filing. Full rules, examples and weak spots: [docs/graph.md](docs/graph.md).

**Leakage guard.** Only the *original* filing can be turned into a graph. Restated filings, amendments, SEC orders and
8-Ks are refused by the builder, because they would contain the answers.

## How the agents work

```mermaid
flowchart LR
    I[Task input] --> L0[Layer 0:<br/>where the input sits<br/>in the graph]
    L0 --> PL[Planner]
    PL --> EX[Explorers<br/>search · traverse · read · note]
    EX --> NB[(Notebook of<br/>cited facts)]
    NB --> CK{Code check<br/>IDs exist · were read<br/>numbers in the text}
    CK --> JU[Judge]
    JU --> CR[Critic +<br/>follow-up explorers]
    CR --> JF[Final judge]
```

The input's own paragraph is **layer 0**; a node reached by an edge from a layer-k node is layer k+1; a node found by
keyword search is a jump. Each fact in the notebook records its layer, so every run shows how far from the input the
evidence sat. Details, tools and prompts: [docs/agents.md](docs/agents.md).

## The five tasks

The tasks are **independent of each other**: each has its own input, output and evaluation, and none uses another's labels. Tasks 1–3 come from AuditFraudBench; Task 4 uses red-flag rules from published research on 10-K filings; Task 5 is a query tool. They share only the filing graph.

| # | Task | Source | Graph use | Command |
|---|---|---|---|---|
| 1 | Is management's explanation of a profit change right? (`attribution_correct`) | AuditFraudBench | start at the explanation and the reported-figure rows, expand, decide | `fagg run task1` |
| 2 | Is this passage misleading? (`is_misleading`) | AuditFraudBench | start at the passage's node in the full 10-K, expand, decide | `fagg run task2` |
| 3 | Which of 5 fraud patterns? | AuditFraudBench | none (the input is an SEC description, not a filing) | `fagg run task3` |
| 4 | Where in the filing do things not add up? | **ours** | scan the whole graph with 16 published red-flag rules | `fagg redflags FILE` |
| 5 | Ask the filing a question | **ours** | structured queries and a query agent, answers cite nodes | `fagg query`, `fagg ask` |

Every paid command prints a free plan first. Example for Task 1/2:

```bash
fagg run task2                                       # worst-case cost and a PLAN ID, no calls made
fagg run task2 --live --confirm-plan 351b68e6c7ef9995   # use the ID printed for you
```

**Task 4** (code only, no key):

```bash
fagg redflags example:ex_case_sncr_aaer4302_t2 --top 5
fagg redflags summary                   # flags per rule per filing (no accuracy claim)
```
```
 1. [T2] Internal-control weakness  nodes P825  | ITEM 9A. CONTROLS AND PROCEDURES
 2. [T5] Change in accounting policy or estimate  nodes P517  | ITEM 8. FINANCIAL STATEMENTS ...
```
Rules and their sources: [docs/red-flags.md](docs/red-flags.md) (Beneish 1999, Dechow et al. 2011, Sloan 1996, PCAOB AS 2110, …).

**Task 5**:

```bash
fagg query example:ex_case_sncr_aaer4302_t2 --min-pct 50 --direction up --min-abs 50000000 --limit 3
```
```
  T150.R39   Borrowings on revolving line of credit     40,000,000 ->   144,000,000   260.0%
  T150.R46   Net increase (decrease) in cash and cash   -88,333,000 ->    33,384,000   137.8%
  T159.R10   Income from discontinued operations ...    64,459,000 ->   141,572,000   119.6%
```
```bash
fagg ask example:ex_case_sncr_aaer4302_t2 "Which line items grew more than 50%?" --live --confirm-plan <ID>
```
The agent's answer cites node IDs; code rejects an answer that cites an unread node or contains a number that is not in the cited text.

Full task definitions, answer keys and evaluation: [docs/tasks.md](docs/tasks.md).

## Generate a 3D diagram

```bash
fagg graph example:ex_case_sncr_aaer4302_t2 --html graph3d.html     # then open graph3d.html in a browser
fagg graph my_company_orig.txt --html graph3d.html --max-nodes 800
```

Drag to rotate, scroll to zoom, hover a node to read its text, click to fly to it. Sections are orange, paragraphs
blue, tables green, rows teal, account hubs red, entity hubs purple; red moving particles mark `same_number` edges.
To colour the path an agent took, pass layers from a run record:

```python
import json
from fagg.viz.html3d import write_html3d
rec = json.loads(open("runs/task2_<plan>/records.jsonl").readline())
write_html3d(g, "walk3d.html", highlight={k: v for k, v in rec["layers"].items() if v is not None})
```

The page loads the open-source [3d-force-graph](https://github.com/vasturiano/3d-force-graph) library from a CDN, so
it needs internet when opened; the graph data is inside the file. A flat view of one neighbourhood:
`fagg graph FILE --mermaid P390 --depth 1` prints a [Mermaid](https://mermaid.js.org) diagram.

## Data

`data/nick_reviewed_v1/` contains only data reviewed by Nick (Zixi Lian, reviewer BA-1): 4 Task 1, 10 Task 2 and 99
Task 3 accepted examples, his 119 review decisions, the evidence quotes and the 13 filing texts the agents read.
Labels were drafted by an AI assistant and each was accepted, revised or rejected by Nick against the SEC record; he reviewed passages and examples, not whole 10-Ks. See [data/README.md](data/README.md).

## Code map

| Path | What it does | How to use it |
|---|---|---|
| `src/fagg/graph/build.py` | filing text → `DocGraph` | `build_docgraph(text, "x_orig")` |
| `src/fagg/graph/vocab.py` | the closed list of account topics | add a topic = add one regex |
| `src/fagg/graph/seeds.py` | find the input's nodes (layer 0) | `seed_nodes(g, inputs)` |
| `src/fagg/agents/tools.py` | `search` / `traverse` / `read`, layers | `GraphTools(g, seeds)` |
| `src/fagg/agents/walk.py` | planner → explorers → judge → critic pipeline | `run_walk(task, inputs, g, seeds, ask)` |
| `src/fagg/tasks/prompts.py` | AuditFraudBench prompts and decision rules | `render_prompt("task1", inputs)` |
| `src/fagg/redflags/` | Task 4: `catalog.py` (rules + sources), `detectors.py`, `localize.py`, `score.py`, `tables.py` | `localize(g, top_k=10)` |
| `src/fagg/query/` | Task 5: `tools.py`, `agent.py`, `questions.py` | `QueryTools(g, []).find_change(0.5)`, `ask_filing(g, q, ask)` |
| `src/fagg/viz/` | `html3d.py` 3D page, `mermaid.py` 2D neighbourhood | `write_html3d(g, "g.html")` |
| `src/fagg/data.py` | load examples and their original filing | `load_examples(task="task2")` |
| `src/fagg/llm.py` | Anthropic / OpenRouter client, cache, cost cap, scripted fake | `make_client(cfg).ask` |
| `src/fagg/runner.py` | runs Tasks 1–3, plan IDs, `RESULTS.md` | used by `fagg run` |
| `src/fagg/cli.py` | the `fagg` command | `fagg --help` |
| `configs/default.toml` | models, prices, cost cap | copy and edit |
| `docs/` | `graph.md`, `agents.md`, `tasks.md`, `red-flags.md` | |
| `tests/` | offline tests | `pytest` |

## Cost safety

- Graph building, red flags, structured queries, scoring, the demo and all tests are free and offline.
- Every command that calls a model prints a **worst-case cost and a PLAN ID** and stops. To spend money add `--live --confirm-plan <ID>`.
- The run stops at `max_cost_usd` in the config. Replies are cached in `runs/cache`; a reply without token counts stops the run (a missing cost is never treated as zero).
- Keys are read from the environment or `.env` and never printed or stored. `.env` and `runs/` are git-ignored.

## Tests

```bash
pip install -e .[dev]
pytest            # 29 tests, offline, about 3 seconds
```

## Limits

- The reviewed set is small (4 / 10 / 99); read results as sanity checks, not benchmark scores. No accuracy numbers are committed here.
- Graph weak spots (unusual note headings, rounded amounts, fixed account list) are listed in [docs/graph.md](docs/graph.md).
- Task 4 rules are a starting catalogue; thresholds are arguments; a flag is a place to look, not a finding. Task 4 is independent of Tasks 1-3 and has no human answer key yet (`fagg redflags score --key` takes one); no accuracy is claimed.
- Task 5 starter questions have code-computed gold that a human must verify.
- Some clean controls were quoted from a *restated* 10-K; they cannot be graphed and are listed in `skipped.json`.
- Tasks 4 and 5 are new designs pending supervisor and team approval.

## References

- AuditFraudBench, arXiv:2606.08345 (Tasks 1–3, prompts).
- Beneish (1999), *The Detection of Earnings Manipulation*, Financial Analysts Journal. Dechow, Ge, Larson & Sloan (2011), *Predicting Material Accounting Misstatements*, Contemporary Accounting Research. Sloan (1996), *Do Stock Prices Fully Reflect Information in Accruals and Cash Flows…*, The Accounting Review. Schilit & Perler, *Financial Shenanigans*. PCAOB AS 2110 / AICPA AU-C 240. SEC Release 33-8350. (Check details before citing: see [docs/red-flags.md](docs/red-flags.md).)
- LocAgent (ACL 2025) and GraphReader (2024) for the graph-walking tool design.

## License

MIT, see [LICENSE](LICENSE). Data are public SEC filings plus review annotations by the project team.
