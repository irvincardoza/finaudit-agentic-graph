# The full-filing document graph and its agents (protocol items 9-10)

**Aim.** A 10-K runs to 145k–375k characters, roughly 40k–110k tokens in our sets. Pasting all of it into every call is
expensive and buries the few passages that matter. The graph is a map of the filing. Agents start where the task input
sits and follow links outward, and they read only the nodes they pick. They must say why they picked each one. Whether
this helps is measured, not assumed. On the same cases, the graph council is compared with three controls:
- a judge that gets the whole filing (`full_filing`);
- the same agents navigating by keyword search alone (`council_keyword`);
- a judge with no filing text at all (`no_graph`).

Each comparison reports accuracy and input tokens.

Code: `src/finaudit/recon/docgraph/` (`build.py` graph, `agent.py` menu and the two-agent loop, `council.py` council).
Audit: `scripts/recon/analysis/docgraph_audit.py` → `docs/recon/reports/results/docgraph_audit_v2.md`.

## Why these nodes

Each node type is the smallest unit an agent can cite and a reviewer can check against the filing.

| Node | What it is | Why it exists | What it deliberately is not |
|---|---|---|---|
| FILING | the whole document | the root; a graph per original filing (`_orig` / `_filing` only, enforced in code) | never a restated filing, SEC order or 8-K (leakage guard) |
| SECTION | an Item ("Item 7. MD&A") or a numbered note ("Note 10. Revenue Recognition") | filings are organised this way, and agents are split by section (MD&A / statements and notes / the rest) | not every heading: table-of-contents rows and sentence-like lines are excluded |
| PARAGRAPH | one block of running text, word for word | the unit management writes claims in; small enough to read, big enough to keep a claim with its reason | not a sentence: sentences cut "because …" off from the claim |
| TABLE | one table, with its column header | gives rows their columns (years, segments), and is the parent for "same table" moves | |
| ROW | one table row: label and numbers, with the unit | numbers are where restatements show; a row is the smallest checkable fact | not a cell: a cell without its label and columns is meaningless |
| ACCOUNT | a hub for an accounting topic (revenue, receivables, tax, …; closed list in `graph2/vocab.py`) | joins the MD&A discussion of a topic to the note and the line items about it, which sit far apart | not a free keyword: a fixed list, so links are predictable |
| ENTITY | a hub for a short all-caps name used in 2+ sections and at most 60 places (e.g. DSM) | joins a customer or partner across sections, which is how related-party issues surface | not common acronyms (stop list) or names used everywhere |

## Why these edges

Edges are ranked by how specific they are. Menus list stronger edges first, so when a menu is cut, the strong
links stay.

| Rank | Edge | Rule (code) | Why it exists | Known weakness |
|---|---|---|---|---|
| 0 | `same_number` PARAGRAPH→ROW | a $ amount in a sentence equals a row value after units and rounding, AND the row label shares content words with that sentence (two words if the label has two or more), unless the amount has ≥ 5 significant digits | a claim in the text and the number behind it are the strongest link a filing has; it is how a reader checks MD&A against the statements | rounded amounts still collide occasionally. In v1, without the label rule, about 11 of 15 spot-checked links were coincidences. In v2, about 16 of 17 randomly sampled links look right (audit file). Filings that write "$46 million" (2 significant digits) get few links |
| 1 | `refers_to` PARAGRAPH→SECTION | the text says "Note 5", "Item 1A" or "Risk Factors" | the filing's own pointers: the author tells you where the detail is | only explicit references |
| 2 | `about` SECTION→ACCOUNT | the section title names an account ("Revenue Recognition") | takes an agent from a topic to THE note on that topic, not to every mention of it | titles that do not name an account get no edge |
| 3 | `mentions` →ENTITY | the name appears in the text or row label | follows one counterparty across sections | names under 2 letters or in the stop list are missed |
| 4 | `same_table` (via `contains`) | rows of the table that holds an evidence row | the comparison rows (prior year, other segments) are next to the evidence | |
| 5 | `mentions` →ACCOUNT | a row LABEL names the account, or a paragraph's FIRST sentence does (its topic) | a broad topic link, used only when nothing more specific answers | v1 tagged any mention anywhere, so "revenue" hubs had 100–156 members and 54% of analyst additions went through them. v2 tags topics only, and a menu shows at most 8 members of one hub per evidence node, line items first |
| 6 | `next` PARAGRAPH→PARAGRAPH | reading order within a section | the explanation often continues in the next paragraph | |
| — | `contains` | FILING→SECTION→PARAGRAPH/TABLE→ROW | structure: which section a node is in (used to route agents and to show the judge where evidence sits) | not offered as a move by itself |

## How a node gets picked (and why it is recorded)

1. **Layer 0** is placed by code, not chosen by a model. It is the paragraph holding the quoted text, and, for Task 1, the
   rows holding the reported numbers.
2. The judge answers and asks questions. Each question is addressed to a section analyst (MD&A, statements and notes,
   the rest). The critic raises challenges against the answer.
3. Each analyst gets a **menu**: up to 20 nodes from its own section. Half are graph neighbours of the current
   evidence, strongest edges first. The rest are keyword matches for the questions. Every menu line says how the node
   connects, for example `same_number from P186` or `start of section 'Note 10. Revenue Recognition' about REVENUE`.
4. The analyst picks at most 4 nodes. For each one it gives a stance (supports the judge, against the judge, or
   context) and a reason. It is told to prefer specific links over topic or keyword matches.
5. Code accepts only IDs that were on the menu. Each accepted node is stored in `added_detail` with the edge, the
   evidence node it came from, the agent, the stance and the reason. Run summaries count added nodes by edge type, so
   it is visible whether the graph or plain keyword matches did the work.

## What we have measured so far

See `docs/recon/benchmark/PROTOCOL.md` items 9–10 and `runs/agent/*/RESULTS.md`.

On Task 1 (5 cases, graph v1), the council and the no-context judge gave the same verdicts on all 5. All 3 misses trace to
the wording of the Task 1 rule, not to missing context. The v2 graph, the full-filing control and the keyword control
have not been run yet.
