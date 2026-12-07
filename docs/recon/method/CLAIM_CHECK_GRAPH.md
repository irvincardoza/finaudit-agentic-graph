# The graph approach, explained simply (and a clearer version)

Irvin Cardoza · prototype on branch `irvin/claim-check-graph` · code in `src/finaudit/recon/ccg/`

This page answers the professor's question "what is in the graph and what happens?" in two parts:
1. what the current graph (AuditGraph v2) does, and why it was hard to explain;
2. a smaller graph, the **Claim-Check Graph**, where every node and every edge can be described in one sentence.

---

## 1. The current graph (AuditGraph v2) in one paragraph

Code cuts the 10-K into sentences and table rows ("units") and tags each with an account (revenue, tax, …).
Code computes some numbers (restated vs reported, year-on-year change). Then **an LLM** reads the units and
writes "claim" and "driver" records, and links units with five relation types
(SUPPORTS, CONTRADICTS, QUALIFIES, OTHER_FACTOR, REPEATS). A verifier checks the links, and a second LLM
"repair" round fixes bad ones. The final graph is printed as text and given to the answering model.

**Why it was hard to explain:**

| Problem | Example |
|---|---|
| Too many nodes, many not about the claim | Diamond Foods gets 38 units, including unrelated risk-factor text |
| Edges are made by an LLM, so nobody can say *why* an edge exists | "QUALIFIES" vs "OTHER_FACTOR" is a judgement call |
| Several stages (spine → facts → extract → verify → repair → render) | hard to walk through on one slide |
| It didn't beat plain rules | ag2 0.631 vs rules_doc2 0.691 balanced accuracy; the repair round alone costs −0.051 |

---

## 2. The Claim-Check Graph (new)

**Idea:** the graph only holds things that are *in the input* plus *yes/no checks computed by code*.
No LLM builds the graph. The model reads the graph and gives the answer.

### Task 1: "Does management's explanation still hold after the restatement?"

**5 node types**

| Node | What it is | Where it comes from |
|---|---|---|
| STATEMENT (S) | one sentence management wrote, word for word | the input quote |
| LINE (L) | one line in the financial tables, e.g. "Operating income" | the input tables |
| NUMBER (N) | one value of that line, for one year, *reported* or *restated* | the input tables |
| REASON (R) | the "because" part of a sentence ("due to …", "driven by …") | the input quote |
| CHECK (K) | a yes/no question answered by arithmetic | computed by code |

**5 edge types**

| Edge | Meaning |
|---|---|
| STATEMENT **about** LINE | the sentence talks about this line (shared words) |
| REASON **explains** STATEMENT | this is the reason given in that sentence |
| REASON **about** LINE | the reason names a line we have numbers for |
| LINE **reported / restated** NUMBER | the line's original and corrected values |
| CHECK **tests** LINE / REASON | the check was computed on that line's numbers |

**The three checks (always the same three questions)**
1. Did the line stay the same after the restatement? (within 0.5%)
2. Is it still moving the same way (up stays up, down stays down)?
3. How much of the reported change is left after the restatement?

#### Example A: Roadrunner (answer: doesn't hold up)

Input quote: *"Operating income increased by $1.0 million, or 1.0%, to $96.7 million in 2015 from $95.7 million in 2014. …"*

```
S1  "Operating income increased by $1.0 million … to $96.7 million in 2015 …"   about L1
L1  Operating income
N1  FY2014 $95.7M reported      N3  FY2014 $66.3M restated
N2  FY2015 $96.7M reported      N4  FY2015 $62.4M restated
K1  Did Operating income stay the same?      → no  (FY2015 −35.5%)
K2  Is it still moving the same way?         → no  (reported +1.0, restated −3.9)
K3  How much of the change is left?          → −390% (the increase became a decrease)
```

How it leads to the answer: S1 says income **went up**. K2 says after the restatement it **went down**.
So the explanation of an increase cannot hold.

```mermaid
flowchart LR
  S1["S1 · 'Operating income increased … to $96.7M'"] -- about --> L1["L1 · Operating income"]
  L1 -- reported --> N1["N1 · 2014 $95.7M"]
  L1 -- reported --> N2["N2 · 2015 $96.7M"]
  L1 -- restated --> N3["N3 · 2014 $66.3M"]
  L1 -- restated --> N4["N4 · 2015 $62.4M"]
  K2["K2 · still moving the same way? → NO"] -- tests --> L1
```

#### Example B: Maxwell (answer: holds up, even though the numbers changed)

Input quote: *"Ultracapacitor product revenue increased by 42% … The increase in revenue was influenced primarily by higher volume in our ultracapacitor product line …"*

```
R1  "influenced primarily by higher volume in our ultracapacitor product line"   explains S3, about L2
L2  Ultracapacitor revenue: 2010 $68.5M → 2011 $97.0M reported, $86.8M restated
K4  Did it stay the same?           → no  (−10.5%)
K5  Still moving the same way?      → yes (+28.5 reported, +18.3 restated)
K6  How much of the change is left? → 64%
```

How it leads to the answer: the numbers changed, but the reason (ultracapacitor growth) is still a real,
large increase. This is the kind of case where the graph is needed: "numbers changed → doesn't hold up" would get it wrong.

### Task 2: "Is this passage misleading?"

Task 2 gives only the passage, so there are no tables to compare. The graph lists the passage's **claims**
and the **questions** a reader should ask about each one.

| Node | What it is |
|---|---|
| STATEMENT (S) | one sentence, word for word |
| CLAIM (C) | what kind of claim the sentence makes: **cause** ("X changed because of Y"), **risk** ("if …, could …"), **assurance** ("we believe … sufficient"), **definition** ("this metric represents …"), or **fact** |
| REASON (R) | the "because" part, for cause claims |
| QUESTION (Q) | a fixed question for that kind of claim, with what the passage itself answers |

Edges: STATEMENT **says** CLAIM · REASON **explains** CLAIM · QUESTION **asks** CLAIM/REASON.

#### Example C: Hertz (answer: misleading)

```
S1  "… our monthly per vehicle depreciation costs decreased … due to improved residual values …"   says C1
C1  cause claim
R1  "due to improved residual values in the U.S., … mix optimization and improved procurement …"
Q1  Does the passage say how much of the change this reason explains?  → no
Q2  Does the passage mention any other cause or offset?                → no
```

How it leads to the answer: the passage gives four reasons, no amounts, and no other cause. The graph points
the model at exactly what is missing. (The SEC found the decrease was really from changed depreciation estimates.)

**Honest limit for Task 2:** a "risk" sentence ("if our security is breached …") is misleading only if the
breach already happened, which the passage alone cannot show. The graph marks these questions
"needs outside facts" instead of pretending to answer them.

---

## 3. What we measured so far (offline, no model calls)

| Check | Result |
|---|---|
| Task 1 graph size | 10 nodes on average (max 18), vs dozens of units in AuditGraph v2 |
| Task 2 graph size | 7 nodes on average (max 14) |
| Task 1 "all numbers unchanged → holds up" using only K1 checks | 29 / 32 correct |
| The 3 cases it gets wrong | Maxwell Technologies, Super Micro Computer, and the Cantaloupe control: all "numbers changed but the reason still holds" |

**What this means:** most of our Task 1 cases can be solved by the numbers alone, so no graph can show
much value on them. The graph matters on the hard cases (numbers changed, reason still true; or numbers
unchanged, reason false). We need more of those cases before a model run can tell us anything.

## 4. Next steps

1. Add ~10 harder Task 1 cases of the two kinds above.
2. Run baseline vs rules vs Claim-Check Graph vs shuffled graph on the same models (needs `afb plan` + approval first).
3. Drop the AuditGraph v2 repair round (measured to hurt, −0.051).

## How to run

```bash
PYTHONPATH=src python3 -m pytest -q --noconftest tests/recon/test_ccg.py
PYTHONPATH=src python3 -c "
import json; from afbrecon.ccg.build import build_task1; from afbrecon.ccg.render import to_text
r=[json.loads(l) for l in open('data/recon/irvin_t1_v2/task_examples.jsonl')][0]
print(to_text(build_task1(r['inputs'])))"
```
