<div align="center">

# 🔎 Fin Audit AI

### Let AI read a 10-K the way an auditor does: follow the numbers, not the whole document.

<br/>

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Tests](https://img.shields.io/badge/tests-444%20passing-brightgreen?style=for-the-badge&logo=pytest&logoColor=white)
![Dependencies](https://img.shields.io/badge/dependencies-none-blue?style=for-the-badge)

![Claude](https://img.shields.io/badge/Claude-D97757?style=flat-square&logo=anthropic&logoColor=white)
![SEC EDGAR](https://img.shields.io/badge/SEC%20EDGAR-10--K%20filings-1F3A5F?style=flat-square)
![3D Force Graph](https://img.shields.io/badge/3d--force--graph-3D%20view-8A2BE2?style=flat-square)
![Mermaid](https://img.shields.io/badge/Mermaid-diagrams-FF3670?style=flat-square&logo=mermaid&logoColor=white)
![OpenRouter](https://img.shields.io/badge/OpenRouter-optional-444?style=flat-square)

[Quick start](#quick-start) · [How it works](#how-it-works) · [The five tasks](#the-five-tasks) · [3D view](#see-the-graph-in-3d) · [Data](#data) · [Project layout](#project-layout) · [FAQ](#faq)

</div>

---

## The project

Public companies file a yearly report with the SEC, the **10-K**. Sometimes a 10-K turns out to be wrong: the company later **restates** (amends) its numbers, and in the worst cases the SEC brings an enforcement action describing what went wrong. Those cases are a rare source of real, confirmed financial misstatements.

This repository is part of a research project at Simon Fraser University on **finding fraud in 10-K filings**. The research asks: *could an AI, reading only the original 10-K as it was first filed, have caught what was later shown to be wrong?* It builds on the [AuditFraudBench](https://arxiv.org/abs/2606.08345) benchmark, and we rebuild its tasks from real SEC cases, with the answers checked by a human reviewer.

**The problem this repository solves:** a 10-K is hundreds of pages, and giving the whole thing to an AI for every question is slow, costly and easy to get lost in. Fin Audit AI turns the filing into a **map** (a graph): every paragraph, table row and note becomes a point, and links connect pieces that belong together, such as a sentence in the MD&A and the table row that holds the same number. An AI agent then starts at the place a question is about and follows the links, the way an auditor follows a number from the story to the books. We call this an *agentic graph*.

The map is built with ordinary code, not AI, so the same filing always gives the same map. And it is built only from the **original** filing, never from the restated version or the SEC's order, so the answers cannot leak in.

## What it does

| | Task | In one line |
|---|---|---|
| 1 | Is management's explanation right? | Check a company's explanation of a profit change against the restated numbers |
| 2 | Is this passage misleading? | Judge one passage of a filing |
| 3 | What kind of fraud? | Sort an SEC case into one of five patterns |
| 4 | **Where should I look?** | Flag places in a filing that do not add up |
| 5 | **Ask the filing** | Ask a question, get an answer with sources |

Tasks 1–3 come from AuditFraudBench. Tasks 4 and 5 are our own additions.

## Quick start

You need Python 3.11 or newer. Nothing else gets installed.

```bash
git clone https://github.com/irvincardoza/finaudit-agentic-graph
cd finaudit-agentic-graph
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -e .
```

Try it. No account or API key needed:

```bash
finaudit demo
```

This builds the map of a real 10-K, lists the places an auditor should look at, answers a question about big changes in the numbers, and saves a 3D picture (`graph3d.html`).

Use your own filing (plain text, with `|` between table cells). Name it `something_orig.txt` to say it is the original filing, not a restated one:

```bash
finaudit graph my_company_orig.txt            # build the map and show its size
finaudit redflags my_company_orig.txt         # Task 4: where to look
finaudit query my_company_orig.txt --min-pct 50    # Task 5: rows that grew more than 50%
```

## How it works

```mermaid
flowchart LR
    A["📄 10-K text"] --> B["🗺️ Map of the filing<br/>(plain code)"]
    B --> C["🤖 AI agents walk the map"]
    B --> D["🚩 Red-flag rules"]
    B --> E["🔍 Questions and answers"]
    C --> F["Tasks 1-3"]
    D --> G["Task 4"]
    E --> H["Task 5"]
```

### The map

Each piece of the filing is a **node**. A **link** says why two nodes belong together.

```mermaid
flowchart TD
    S7["Section: Item 7, MD&A"] --> P["Paragraph<br/>Net revenues increased $48.6 million to $476.8 million"]
    S8["Section: Item 8, Financial Statements"] --> T["Table"] --> R["Row<br/>Net revenues | 476,750 | 428,117"]
    P -- "same number" --> R
    P -- "about" --> A(("Revenue"))
    R -- "about" --> A
    P -- "refers to" --> N["Section: Note 10, Revenue"]
```

| Link | What it means |
|---|---|
| **same number** | A dollar amount in a sentence equals a value in a table row, and they are about the same thing |
| **refers to** | The text says "see Note 5" or "Item 1A" |
| **about** | A paragraph, row or note is about a topic such as revenue, tax or receivables |
| **next / contains** | Reading order and structure (a section holds paragraphs, a table holds rows) |

The "same number" link is the useful one. It ties a sentence to its table row, however far apart they are.

Only the **original** filing is ever turned into a map. Restated filings, SEC orders and 8-Ks are refused, because they would contain the answers. Details: [docs/graph.md](docs/graph.md).

### What a real graph looks like

<p align="center"><img src="docs/img/graph_overview.png" alt="The graph of one real 10-K: 2,074 nodes and 3,680 links" width="100%"/></p>

This is the graph of one real 10-K (Synchronoss Technologies). Each dot is a paragraph, table row, table, section or topic; each line is a link. Most dots are paragraphs (blue) and table rows (teal). The few red lines are "same number" links: the sentences that talk about a figure in a table.

How big are they? Thousands of nodes and thousands of links per filing, not tens of thousands:

| Filing type | Nodes | Links |
|---|---|---|
| Annual reports (10-K), 5 reviewed filings | 1,870 to 2,709 | 3,415 to 4,382 |
| Quarterly reports (10-Q), 4 reviewed filings | 399 to 1,134 | 622 to 1,903 |

Redraw it for any filing: `python scripts/make_overview.py` (needs `pip install matplotlib networkx`, used only for this picture).

### The agents

For Tasks 1 and 2 the agents start at the passage the question is about and work outward, one link at a time, writing down what they find.

```mermaid
flowchart LR
    Q["Question"] --> P["Planner<br/>splits it into small questions"]
    P --> E["Explorers<br/>walk the map, take notes"]
    E --> C{"Code check<br/>is the note real?"}
    C --> J["Judge<br/>answers from the notes"]
    J --> K["Critic<br/>argues the other side"]
    K --> F["Final answer"]
```

Every note must point to text the agent actually read, and its numbers (3+ digits, decimals, percentages) must trace to that text: the same number, the same number rescaled by 1,000 or 1,000,000, or simple arithmetic on cited numbers. Signs and small whole numbers are not checked. Notes that fail are dropped and logged. Every step is saved, so you can read exactly how an answer was reached. Details: [docs/agents.md](docs/agents.md).

## The five tasks

The tasks are independent: each has its own input, output and checks, and none uses another's labels.

| # | Task | Command |
|---|---|---|
| 1 | Is management's explanation of a profit change right? | `finaudit run task1` |
| 2 | Is this passage misleading? | `finaudit run task2` |
| 3 | Which of five fraud patterns is this? (no map: the input is an SEC case description, not a filing) | `finaudit run task3` |
| 4 | Where in the filing do things not add up? | `finaudit redflags FILE` |
| 5 | Ask the filing a question | `finaudit query FILE` / `finaudit ask FILE "..."` |

### Tasks 1–3: run the AuditFraudBench tasks

```bash
finaudit data                                   # list the reviewed examples
finaudit run task2                              # free: shows the cost estimate and a PLAN ID
finaudit run task2 --live --confirm-plan <PLAN ID>    # paid: actually runs the AI
```

Results go to `runs/`: the answer, every step the agents took, the notes, and a `RESULTS.md` summary.

To see whether the map is what helps, run the same examples without it and compare (all free to plan; details in [docs/experiments.md](docs/experiments.md)):

```bash
finaudit run task2 --method bm25                    # baselines: passage, passage_rules, whole, bm25, dense, react
finaudit run task2 --ablate shuffle_edges --runs 3  # damage one part; each repeat is an independent sample
finaudit report runs/<A> runs/<B>                   # intervals, exact paired tests, MCC, calibration
```

### Task 4: where to look

Sixteen rules from published research on spotting trouble in financial statements. For example: receivables growing much faster than revenue, profit that is not backed by cash, a material weakness in controls, a change in an accounting estimate.

```bash
finaudit redflags example:ex_case_sncr_aaer4302_t2 --top 5
```

Each flag shows the rule, the paper it comes from, and the exact paragraph or table rows. Add `--triage --live --confirm-plan <ID>` to have an AI rank the flags and explain them in one sentence each. A flag is a place to look, not proof of a problem. The full list of rules and sources: [docs/red-flags.md](docs/red-flags.md).

### Task 5: ask the filing

Without an AI, ask structured questions:

```bash
finaudit query example:ex_case_sncr_aaer4302_t2 --min-pct 50 --direction up --min-abs 50000000
```

```
T150.R39   Borrowings on revolving line of credit     40,000,000 ->   144,000,000   260.0%
T159.R10   Income from discontinued operations ...    64,459,000 ->   141,572,000   119.6%
```

Or ask in plain words. The AI uses the map to find the answer and must cite where it came from:

```bash
finaudit ask example:ex_case_sncr_aaer4302_t2 "Which line items grew more than 50%?" --live --confirm-plan <ID>
```

An answer that cites something the AI never read, or gives a number that does not come from the cited rows, is rejected, and so is a numeric answer that cites nothing. Details and how to evaluate: [docs/tasks.md](docs/tasks.md).

## Try it in your browser

One command makes a web app for Tasks 4 and 5 on any filing. No server, no key; just open the file.

```bash
finaudit app example:ex_case_khc_aaer4248_t2 --out app.html --title "Kraft Heinz, original 10-K"
```

The app has three tabs next to a 3D map of the filing:

- **Overview:** the size of the filing and how many tokens it would take to send it whole.
- **Task 4, where to look:** the flagged places with the rule, the reason and the source paper. Click one to see the text and light it up in the map.
- **Task 5, ask the filing:** pick "rose or fell", a percent and an amount, and get the matching table rows instantly; or search the text. Each result lights up in the map. (Asking in plain words needs an AI key, so it is off in the web app.)

## See the graph in 3D

```bash
finaudit graph example:ex_case_sncr_aaer4302_t2 --html graph3d.html
```

Open `graph3d.html` in any browser. Drag to rotate, scroll to zoom, hover over a point to read it, click to fly to it.

- Orange = sections, blue = paragraphs, green = tables, teal = rows, red = topics
- Red moving dots on a link = a "same number" link

To highlight the path an agent took:

```python
import json
from finaudit.cli import load_graph
from finaudit.viz.html3d import write_html3d

g = load_graph("example:ex_case_sncr_aaer4302_t2")
record = json.loads(open("runs/task2_<plan>/records.jsonl").readline())
path = {node: layer for node, layer in record["layers"].items() if layer is not None}
write_html3d(g, "walk3d.html", highlight=path)
```

The page loads a small open-source library ([3d-force-graph](https://github.com/vasturiano/3d-force-graph)) from the internet when you open it. For a flat diagram of one neighbourhood: `finaudit graph FILE --mermaid P390`.

## Data

`data/task1/`, `data/task2/` and `data/task3/` hold the data, one folder per task. Each has reviewed, labeled data from an auditor (4 examples for Task 1, 10 for Task 2 and 99 for Task 3, with 119 review decisions, the supporting quotes, and the 10 original filings the agents read) and the 104 batch 3 cases the auditor sourced and labelled himself (passages cut by code, not checked by him), kept apart by `review_status`; results on all 223 are in [`docs/results_all223/`](docs/results_all223/README.md), and the afbrecon code, data and runs behind them are in this repository too ([`docs/recon.md`](docs/recon.md), `finaudit recon`).

Each label was checked against the SEC record by the auditor, who accepted, corrected or rejected it. The auditor reviewed individual passages and examples, not whole 10-Ks. More in [data/README.md](data/README.md).

## Project layout

| Folder or file | What it is |
|---|---|
| `data/` | The reviewed examples and filings |
| `src/finaudit/graph/` | Builds the map from a filing |
| `src/finaudit/agents/` | The walking agents and their tools |
| `src/finaudit/tasks/` | The Task 1–3 prompts from AuditFraudBench |
| `src/finaudit/redflags/` | Task 4: the rules and the code that applies them |
| `src/finaudit/query/` | Task 5: questions and answers |
| `src/finaudit/viz/` | The 3D picture and flat diagrams |
| `src/finaudit/llm.py` | Talks to the AI provider, keeps a cost cap, caches replies per run |
| `src/finaudit/baselines.py`, `graph/ablate.py` | The no-graph baselines and the graph ablations |
| `src/finaudit/verify.py` | The check that a number in an answer comes from the cited text |
| `src/finaudit/stats.py`, `report.py` | Intervals, exact paired tests, MCC and calibration (`finaudit report`) |
| `src/finaudit/cli.py` | The `finaudit` command |
| `configs/default.toml` | Which models to use, their prices, the spending limit |
| `docs/` | Longer guides for the graph, agents, tasks, red flags and experiments |
| `scripts/` | The overview picture, a data-quality audit, and a double-blind copy maker |
| `tests/` | Automatic tests |

Using the code from Python:

```python
from finaudit.graph.build import build_docgraph
from finaudit.redflags.localize import localize
from finaudit.query.tools import QueryTools

g = build_docgraph(open("my_company_orig.txt").read(), "my_company_orig")
print(g.stats())                                   # how big the map is
print(localize(g, top_k=5)["flags"])               # Task 4
print(QueryTools(g, []).find_change(0.5, "up"))    # Task 5
```

## FAQ

**Does it cost money?** Building the map, red flags, structured questions, the demo and the tests are free and need no key. Only the AI agents cost money, and only when you add `--live`.

**How do I stay safe on spending?** Every paid command first prints a worst-case cost and a PLAN ID, then stops. You must repeat the command with `--live --confirm-plan <that ID>`. It also stops at the limit in `configs/default.toml`.

**Which AI do I need?** Copy `.env.example` to `.env` and add an `ANTHROPIC_API_KEY`, or an `OPENROUTER_API_KEY` and set `provider = "openrouter"` in the config. Keys are never printed or saved.

**Can the map leak the answers?** No. The builder refuses restated filings, SEC orders and 8-Ks.

**How do I run the tests?** `pip install -e ".[dev]"` then `pytest`. They run offline in a few seconds. With `pip install -e ".[dev,recon]"` the afbrecon tests in `tests/recon/` run too (444 pass; 19 that need files not shipped here are skipped with the reason).

## Known limits

- The reviewed set is small (4, 10 and 99 examples). Use it to check that things work, not as a final score. This repository does not publish accuracy numbers.
- The map can miss unusual note headings and cannot link very rounded amounts such as "$46 million".
- Some control examples were quoted from a restated filing, so they cannot be mapped. Runs list them in `skipped.json` with the reason.
- Task 4 has no human answer key yet, so no accuracy is claimed for it. The rule sources should be checked against the original papers before citing.
- Task 5's starter questions have answers computed by code, which a person should verify first.
- Tasks 4 and 5 are new and still need supervisor and team approval.

## References

- AuditFraudBench, [arXiv:2606.08345](https://arxiv.org/abs/2606.08345): Tasks 1–3 and their prompts.
- Red-flag rules: Beneish (1999); Dechow, Ge, Larson and Sloan (2011); Sloan (1996); Schilit and Perler, *Financial Shenanigans*; PCAOB AS 2110; SEC Release 33-8350.
- Agent design: LocAgent (ACL 2025) and GraphReader (2024).

## License

MIT. See [LICENSE](LICENSE).
