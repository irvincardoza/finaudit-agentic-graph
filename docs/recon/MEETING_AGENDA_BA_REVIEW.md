# Reviewer kickoff: one-page agenda (45 minutes)

**Project.** An independent, public-data benchmark of whether AI models can reason about SEC financial reporting the way an auditor would. Source material: SEC enforcement orders and the 10-K / 10-Q filings they cite.
**Where we are.** 119 SEC-sourced items drafted by an AI. **None is human-verified.** Reviewers of a paper need human labels, agreement between two independent reviewers (Cohen's kappa, target 0.70 or higher) and test data that shares no company with the development data.
**What we need from you.** For each item: (A) is the proposed answer supported by the actual SEC order and filing, (B) does the passage the model sees contain enough to reach the answer, (C) does the case fit the task. Disagreement with the AI draft is useful, and so is "two accountants could differ".

| Time | Part | What happens |
|---|---|---|
| 0-8 | **Context and goals** | Status above. Ask: your accounting background, and how many hours you can realistically give. |
| 8-20 | **Six judgment calls** | We propose a default for each; you confirm or change it. Edits are recorded and the guideline is frozen as v1.0. |
| 20-38 | **Five live examples** | You see the input and the SEC evidence first, give your own answer, then we compare with the proposal. |
| 38-45 | **Schedule and ownership** | Waves, dates, second independent annotator, anonymous reviewer IDs, acknowledgement. |

## The six judgment calls (proposed defaults; your call)
| # | Question | Proposed default |
|---|---|---|
| 1 | Cases where the SEC found an accounting error but no fraud | Boundary for Tasks 1 and 3; exclude for Task 2 unless the order calls the narrative misleading |
| 2 | Task 1: does the original explanation hold after restatement, or did it foresee the restatement? | The first (management's stated driver still holds) |
| 3 | Task 1: right driver, wrong amount | True, boundary |
| 4 | Task 2: accurate reasoning but a wrong dollar figure | Exclude or boundary |
| 5 | Task 3: overlapping categories (non-GAAP, target-driven reserves, delayed impairment or premature supplier rebates) | Three tie-breaker rules; log the runner-up category in the comment |
| 6 | Task 3: style of the gold explanation | The accounting mechanism (what was done to which account in which period); no statute numbers |

## Five live examples (answer first, then compare)
1. **Synchronoss, Task 1:** revenue still grew after restatement, but was the driver management named the real one?
2. **Rollins, Task 2:** the "40th consecutive quarter" paragraph; is the passage alone enough to see a problem?
3. **Synchronoss restated, Task 2 control:** the corrected narrative.
4. **Rollins, Task 3:** reserve reductions tied to consensus EPS; which category, and the runner-up?
5. **Kraft Heinz, Task 3:** "premature" recognition of supplier rebates; which category?

## Ground rules
- **Blind first.** Your first pass is done without seeing our proposed answers. The five live examples are excluded from the agreement calculation.
- **"Unsure" is a valid answer.** Escalate instead of guessing.
- **Privacy.** We use anonymous reviewer IDs (for example BA_01, ANNOTATOR_02); filled sheets with names stay out of public commits.
- **Pilot numbers.** Agreement on 15-18 items has a wide confidence interval; treat it as a pilot check.

## Questions for you
Which items feel ambiguous, and why? What evidence is missing from the packet? When would you escalate? How long does one item take you?
