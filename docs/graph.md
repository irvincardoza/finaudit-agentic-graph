# The filing graph

`finaudit.graph.build.build_docgraph(text, source_id)` turns **one original filing** into a graph with plain rules (no model),
so the same filing always gives the same graph.

```python
from finaudit.graph.build import build_docgraph
g = build_docgraph(open("filing.txt").read(), "acme_2016_orig")   # the id must end in _orig or _filing
print(g.stats())            # nodes, edges, counts per type
g.neighbors("P390")         # [(relation, other node, "out"|"in"), ...]
g.to_json()                 # save;  DocGraph.from_json(...) loads it back
```

## Nodes

| Node | ID | What it is |
|---|---|---|
| FILING | `F` | the whole document |
| SECTION | `SEC1`… | an Item ("ITEM 7. MANAGEMENT'S DISCUSSION …") or a numbered note ("5. Related Party …") |
| PARAGRAPH | `P1`… | one block of running text, word for word |
| TABLE | `T1`… | one table; keeps its column header and unit ("in thousands") |
| ROW | `T3.R4` | one table row: label, values, unit |
| ACCOUNT | `A:REVENUE` | a topic hub from the closed list in `graph/vocab.py` (revenue, tax, receivables, …) |
| ENTITY | `E:DSM` | a short all-caps name used in two or more sections (customer, partner, product) |

## Edges

| Edge | Joins | Rule |
|---|---|---|
| `contains` | FILING→SECTION→PARAGRAPH/TABLE→ROW | document structure |
| `next` | PARAGRAPH→PARAGRAPH | reading order inside a section |
| `mentions` | ROW/PARAGRAPH→ACCOUNT or ENTITY | a row label (or a paragraph's first sentence) names the account; or the text uses the entity's name |
| `about` | SECTION→ACCOUNT | the section title names the account |
| `same_number` | PARAGRAPH→ROW | a dollar amount `a` in a sentence equals a table value `v` with \|a − \|v\|\| ≤ max(0.6% of a, 50,000 (500 if a < 1,000,000)) **and** the row label shares at least min(2, label size) content words with the sentence, or the amount has ≥ 5 significant digits |
| `refers_to` | PARAGRAPH→SECTION | the text says "Note 5", "Item 1A" or "Risk Factors" |

How `same_number` is computed, exactly: table values are kept by absolute value in buckets of $100,000, and every bucket the
tolerance can reach is probed (a $26.3 billion sentence is compared with rows within about $158 million, about 3,000 buckets in all).
An earlier version probed only the two neighbouring buckets, which silently dropped every valid match for amounts above
$16.7 million; `tests/test_review_fixes.py` guards against it. Signs are ignored on purpose: text says "decreased by
$5.0 million" where the row holds -5,000. Significant digits are counted as written ("100.00" has 5, "120,000" has 2), and
content words are lower-cased words of 3+ letters cut to 5 letters, minus a short stop list.

`same_number` is the edge that makes the graph useful: it joins a sentence in the MD&A to the table row it is talking
about, wherever that row sits in the filing.

## How a filing becomes a graph

1. Split the text into blocks; drop page numbers.
2. Find section headings: Items, and notes in the forms `Note 3—…`, `5. FINANCE RECEIVABLES`, `(4) Financing`. Table-of-contents lines are skipped; "(Continued)" repeats stay in the same note.
3. Classify each block: lines with `|` cell separators are a TABLE (one ROW per line), the rest are PARAGRAPHs.
4. Read numbers: values are scaled by the table's unit; "$157.3 million" becomes 157,300,000; `(1,234)` and `-1,234` are negative.
5. Add edges with the rules above.

## Leakage guard

The builder refuses any source id ending in `_rest…`, `_amend…`, `_order…`, `_8k…`, `_companyfacts` or `_aaer`, and
accepts only ids ending in `_orig` / `_filing` (or the filing an example's input was quoted from, via
`data.input_source_for`). A restated filing or an SEC order would contain the answer to the tasks, so no graph is ever
built from one.

The same rule holds at the data level: an example whose input was quoted from a restated filing (a clean control) raises a
`ValueError` in `data.graph_source` and is listed in `skipped.json`; it is never paired with the case's original filing.

## Known weak spots

- Note headings in unusual formats can be missed (the notes then merge into one section).
- Amounts with only 1–2 significant digits ("$46 million") are too rough to match one table cell: no `same_number` edge.
- Entity hubs can pick up capitalised heading words.
- Signs are ignored by `same_number`, so a sentence about a decrease can link to a negative row, and also to an unrelated positive row of the same size that shares enough words.
- Account hubs come from a fixed word list; a topic described in other words is missed.
- Year columns are read from the table header (first four header lines); a table whose years sit further down is read as "first two numbers = current, prior".

## 3D and 2D pictures

```bash
finaudit graph example:ex_case_sncr_aaer4302_t2 --html graph3d.html          # interactive 3D, open in a browser
finaudit graph example:ex_case_sncr_aaer4302_t2 --mermaid P390 --depth 1     # a 2D neighbourhood (Mermaid text)
```

The 3D page uses the [3d-force-graph](https://github.com/vasturiano/3d-force-graph) library from a CDN (internet
needed to open it; the graph data is inside the file). From Python:

```python
from finaudit.viz.html3d import write_html3d
write_html3d(g, "graph3d.html", max_nodes=1500, highlight={"P390": 0, "T116.R5": 1})
```

`highlight` maps node IDs to layers: those nodes are drawn large and coloured red (layer 0), orange (1), yellow (2).
Filings have thousands of nodes, so the page shows up to `max_nodes`: every section and hub, then the paragraphs and
rows with the most meaningful edges. Edge colours: red `same_number`, yellow `refers_to`, dark red `about`, grey
`mentions`/`next`/`contains`.
