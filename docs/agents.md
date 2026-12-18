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

## Fixes (`run_walk(..., fixes={...})`, `finaudit run ... --fixes`)

Five changes, each a switch that is off by default: with no fix on, every prompt is byte-identical to the agent as first
published, so earlier runs, their plan IDs and their caches are unchanged. Each fix comes from reading the traces of the
DeepSeek V4 and Qwen3 Task 1 runs (150 runs of the earlier 50 cases per model pair). `--fixes all` switches on all five;
switching one on at a time measures what each contributes.

| Fix | What changes | What the traces showed |
|---|---|---|
| `filing_context` | planner, explorers and critic are told the filing is where the input was first published, before the restatement, and what to look for in it (`FILING_CONTEXT`) | 81-89% of sub-questions asked about the restatement, which that filing does not contain; those finished 33% of the time (DeepSeek) against 70% for the rest, and most that finished said the filing did not say |
| `forced_finish` | an explorer that used every step without `finish` gets one last call to report what it read, cited and code-checked like any answer (`WRAP_UP`) | 62% (DeepSeek) and 89% (Qwen) of explorations ended at the step limit with no answer; explorers used `note` in only 4-5% of explorations |
| `gated_critic` | after the critic, the judge may change its answer only if the follow-up explorers saved a new checked fact; otherwise code keeps the draft and records it in `critic_gate` | DeepSeek's judge changed 60 of 121 challenged drafts: 20 fixed, 36 broken (draft right 107/150, final 91/150) |
| `bm25_search` | the `search` tool ranks paragraphs and rows by BM25 (the `bm25` baseline's ranking) instead of counting matched words; quotes are ignored | 19-26% of searches returned nothing (quoted multi-word queries); ties fell back to document order |
| `absence_rule` | the judge is told that a fact not mentioning the restatement, or a line with no adjustment, is expected and is not evidence against the explanation (`ABSENCE_RULE`) | true facts such as "this line was not adjusted" were read as evidence that the attribution fails |

The fixes apply to Tasks 1 and 2 (Task 3's input is not part of a filing). `forced_finish` adds at most one explorer call
per exploration; the worst-case cost estimate counts it. Tune the fixes on development cases and report them on cases
they were not tuned on.
