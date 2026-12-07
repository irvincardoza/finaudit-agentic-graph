# Readiness summary and suitability audit (dataset v0, 7 examples)

**Status: assistant's preliminary audit. No example is reviewed or approved. Nothing here is a reviewer decision.** Every example remains `unreviewed`. v0 itself is frozen (`data/versions/v0`, hash manifest) and unchanged; this audit adds files only.

Vocabulary: A = is the proposed answer supported by the full annotation evidence? B = is the needed evidence in the model-visible input? C = does the example belong in the task (core / boundary / out_of_scope)? These are three different questions (see `REVIEWER_INSTRUCTIONS.md` §11).

## 1. Per-example audit (assistant's preliminary view)
| # | Example | A supported | B input sufficient | C task fit | Bucket |
|---|---|---|---|---|---|
| 1 | Synchronoss Task 1 (revenue growth explanation vs restated revenue) | unclear | unclear | boundary | needs additional evidence; needs domain adjudication |
| 2 | Synchronoss Task 2 (FY2016 MD&A revenue paragraph) | unclear | **no** | core (paper design) | core candidate with an evidence-sufficiency limit |
| 3 | Synchronoss Task 3 (revenue-recognition order description) | yes | yes | core | core candidate |
| 4 | Compass Task 3 (Goderich misleading statements) | yes | yes | core | core candidate |
| 5 | Mattel Task 1 (tax provision explanation vs restated) | unclear (rule-dependent) | yes | boundary | **DISPUTED**; needs domain adjudication |
| 6 | Mattel Task 2 (valuation-allowance paragraph) | yes (numeric only) | **no** | boundary (numeric error, not framing) | boundary; recommend not in core pending decision |
| 7 | Mattel Task 3 (valuation allowance error) | unclear | yes | boundary | boundary; needs domain adjudication |

## 2. Groupings
**Potentially suitable for the core pilot (3 of 7; all still need human review):**
* Synchronoss Task 3, Compass Task 3: clear single-mechanism descriptions.
* Synchronoss Task 2: fits the paper's design (passage whose problem lies in what it leaves out), **but** the answer cannot be reached from the passage alone; results on it should be reported separately and not read as reasoning ability.

**Boundary cases (4 of 7):** Synchronoss Task 1; Mattel Task 1 (disputed), Task 2, Task 3.

**Needing additional evidence (assistant's observations; nothing has been added to v0):**
* Synchronoss Task 1: the company's own restated MD&A explanation of FY2016 growth (acquisition of Openwave: Messaging +$40.9M, Digital Transformation +$5.4M, Cloud licence/professional services +$7.5M) is in the already-downloaded FY2017 10-K but not in v0's evidence. Without it, `false` rests on one reading of the task (R1) and is only weakly supported under the other (R2).
* Mattel Task 1: the reported→restated Q3 provision change (+112,798) is larger than the valuation-allowance change (+108,958); the 10-K/A says other immaterial corrections (including an unrelated tax provision item) are in the same tables. The collected evidence does not decompose the 3,840 difference.
* **Correction to v0 reasoning (Compass Task 2):** v0 recorded Compass Task 2 as "not constructed" because the charged statements were earnings calls. That is incomplete. Order ¶31–32 also charge the FY2016–FY2018 10-K statement that the Goderich mine could produce 8 million tons a year, and the already-downloaded FY2017 10-K contains the row `Goderich, Ontario, Mine (b) | 8,000,000 | Rock Salt` with the capacity definition. That would be a short, tabular Task 2 candidate. It is **not** added; v0 is preserved; whether it is wanted is a curation question for a later version.
* Mattel Task 2 (alternative): the order says the erroneous $561.9M was repeated "twice" in the FY2017 10-K (¶12). That filing was not downloaded; no passage is proposed.

**Needing domain adjudication (accounting / task-definition judgement):** Mattel Task 1 (driver-vs-amount rule), Mattel Task 3 (estimate vs calculation error; five-label fit), Mattel Task 2 (scope: numeric error), Synchronoss Task 1 (which reading of Task 1; label support), Synchronoss Task 2 (what makes the passage misleading), Compass Task 3 (judge against input or full order).

## 3. Issues in the data model found during the audit
1. **Evidence role is stored per evidence record, not per example.** An AAER excerpt that is the *input* for a Task 3 example is stored with role `input_source`, and the same excerpt is *gold-supporting evidence* (hidden) for the Task 2 example of the same case. The v1 packets decide visibility per example from the actual input text, and the leakage checker's hidden-evidence test does not cover that case. No leak exists in v0, but the schema should carry per-example roles in a later version.
2. **Task 1's prompt wording and the paper's §2.3.1 description differ** (reported→restated change vs reported performance change). This changes which items qualify and which label is right.
3. **Single-class risk remains:** both Task 2 drafts are `true`; one Task 1 draft is `true` and one `false`; three different Task 3 labels. A pilot this small cannot support class-balanced or significance claims.
4. Quotation checks confirm words appear in the downloaded text only; they do not confirm that evidence supports a label.

## 4. Specific questions for the professor
1. **Task 1 reading:** should the item test (R1) the narrative against the reported→restated change, or (R2) whether management identified the true driver of the reported performance change? Is the Appendix D prompt wording ("explains the source of the change from the reported financials to the restated financials") authoritative?
2. **Incorrect amount vs incorrect driver:** approve, change or reject the proposed rule (driver right + amount wrong ⇒ `attribution_correct = true` with an amount flag, unless the narrative's own claims of importance or size are contradicted). Or should "material misstatement of the named driver" make it `false`? Should "correct attribution" items exist at all, given the paper's Task 1 is all-Misleading?
3. **Task 2 scope:** are passages whose only defect is a later-restated *number* (accurate reasoning, no framing issue) in scope? Are passage-only items acceptable when the needed evidence is outside the passage (as in the paper's own examples), and how should results on them be reported?
4. **Task 3 scope:** should every enforcement-found misstatement map to one of five labels, or only intentional manipulation? How should non-fraud errors (Mattel) and multi-mechanism orders (Compass) be handled? Is a secondary label for analysis acceptable as long as the model output stays single-label?
5. **Extra evidence for Task 1:** may management's *later* restated explanation (Synchronoss FY2017 10-K) be used as annotation evidence?
6. **Settled orders:** are findings in orders accepted "without admitting or denying" acceptable as ground truth for these tasks?
7. **Reviewer standard:** what qualifications are required to approve an example, and how many independent reviewers per example? (No reliability has been measured yet.)
8. **Compass capacity statement:** is a short tabular passage (capacity row plus definition) acceptable as a Task 2 item?

## 5. What was not done
No example was reviewed, approved or relabelled. No new documents were collected. No model, paid API, graph or agent code was run or written.
