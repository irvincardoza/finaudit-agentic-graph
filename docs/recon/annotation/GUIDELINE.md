# Annotation guideline v1 (decision rules for reviewers and the BA)

Status: **proposed** (written by Claude Code from the paper, the 10 v1_draft examples and their SEC evidence; the team must
approve it before it is used for gold labels). It does **not** change the three tasks, the output keys or the five Task 3
categories (AGENTS.md rule 3). It makes the paper's under-specified choices explicit so that two annotators who follow it
reach the same label. Rule IDs are cited by `afb audit` findings.

Every rule below that is a *choice* (not a restatement of the paper) is marked **[choice]** with the rejected alternative, so it
can be reported in the paper and changed in one place.

## G. General rules (all tasks)

| ID | Rule |
|---|---|
| G1 | **Label only from evidence you can cite.** Every label needs at least one verified quote (`quote_status` verified) that supports it. If you need a fact that is not in a quote, mark `input_evidence_sufficient = no` and add the quote first (or escalate). |
| G2 | **Read the original document, not only the extracted text.** Tables are flattened to `a | b | c` rows; check column headers (period, "as previously reported" vs "as restated", units) in the PDF/HTML. |
| G3 | **Settled orders are findings, not admissions.** AAERs are usually settled "without admitting or denying". They are still the benchmark's ground truth (paper §2.2.1); note it, do not reject for it. |
| G4 | **"No fraud found" cases.** If the order or the company's investigation states no fraud was found (e.g. Mattel: "did not find that management had engaged in fraud"), the case is an *error* case. Mark `task_fit = boundary`. For Task 2 prefer **exclude** unless the order calls the statement itself misleading. **[choice]** alternative: keep all AAER cases as the paper does. |
| G5 | **Do not use hindsight in model inputs.** Model-visible text comes only from documents that existed at the original filing date (original 10-K/10-Q, original MD&A). Restatement text, AAER text and later filings are label evidence only (Task 3 input is the exception: it *is* the misconduct description). |
| G6 | **Record uncertainty instead of forcing.** `decision = escalate` when two rules conflict; write which rules. Never invent a sixth label or "insufficient evidence" label. |

## T1. Task 1: Profit source attribution (`attribution_correct`)

The paper's prompt asks whether management "correctly explains the source of the change *from the reported financials to the
restated financials*" (Appendix D), but §2.3.1 asks whether management's stated explanation of the *performance change* is
supported by the corrected evidence. These are different questions:

* **Reading R1 (prompt literal):** does the narrative explain the restatement? Original MD&A never discusses a restatement that
  happened later, so under R1 almost every item is `false` by construction. This plausibly explains why every model in Table 2
  scores 0.97-1.00 on Task 1.
* **Reading R2 (paper §2.3.1):** management explains a period-over-period change (e.g. "revenue grew because of new customers").
  Does that stated driver still hold once the restated figures and the enforcement record are known?

| ID | Rule |
|---|---|
| T1-R1 | **Use reading R2** for gold labels. **[choice]** alternative R1; report the choice in the paper. The model prompt stays verbatim (paper-faithful baseline). |
| T1-R2 | **Direction is not the driver.** If the reported change survives restatement (e.g. Synchronoss FY2016 revenue growth: reported +$48.6M, restated +$53.7M), the label depends only on whether the *stated drivers* are contradicted by the restatement/AAER (here: licence growth included improperly recognised licence/hosting revenue, so `false`, boundary). `afb audit` flags `growth_survives_restatement`. |
| T1-R3 | **Right driver, wrong amount = `true`.** If the stated driver is the true driver but its amount was misstated (Mattel Q3 2017: the valuation allowance is the driver; it was understated by $109M), label `attribution_correct = true` and record `task_fit = boundary`. The task tests attribution of the *source*, not measurement. **[choice]** alternative: `false` because "incomplete in a materially misleading way". These items are the only natural negatives in the original setup; keep them and report them separately. |
| T1-R4 | **The gold explanation names the true driver** (paper Eq. 1, `r_a`): the accounting cause from the restatement note/AAER (e.g. "hosting arrangements recognised upfront instead of ratably (−$39.5M) and acquisition-linked licence revenue (−$20.4M)"). It may use label-support evidence the model does not see; `afb audit` flags this (`explanation_relies_on_hidden_bridge`) so ROUGE expectations are clear. |
| T1-R5 | **Comparable figures only.** Reported and restated items must have the same issuer, concept, period length and unit. Never mix a nine-month cash-flow line with three-month income-statement lines without saying so in the key name (`afb audit`: `mixed_period_granularity`). Name keys with unit and period, e.g. `net_revenues_usd_thousands: {FY2015, FY2016}`. |
| T1-R6 | **Check the sign of every adjustment you cite.** In a bridge, a positive adjustment increases the item. Do not list it as a cause of a reduction (`afb audit`: `explanation_component_direction`). |
| T1-R7 | **Negatives (`true`) for a balanced set:** (a) T1-R3 cases (`extra.control = "right_driver_wrong_amount"`); (b) restatements where the line management explains was *not* adjusted (the restatement note's bridge shows zero adjustment for it) while other lines were, so the explanation still holds (`extra.control = "unrelated_restatement"`). Do not build a "negative" by copying restated figures into both sides: there is then no change to explain. |

## T2. Task 2: Misleading narrative detection (`is_misleading`)

Model input is the passage only (AGENTS.md rule 3). The label still comes from the enforcement record.

| ID | Rule |
|---|---|
| T2-R1 | **Strong positive:** the AAER/order quotes or paraphrases *this* statement and calls it false/misleading (Rollins: the order quotes "40th consecutive quarter of improved revenues and earnings" and says the EPS disclosures were misleading). `afb audit` reports `enforcement_record_quotes_passage`. Label `true`, `task_fit = core`. |
| T2-R2 | **Inferred positive:** the order does not mention the statement, but the passage's *specific* claim relies on the misstated item (Synchronoss: growth attributed to "new license agreements"; the order finds licence revenue was improperly recognised). Label `true` only if you can name the claim and the finding that undercuts it in one sentence each; otherwise `exclude`. `task_fit = core` if both sentences are concrete, else boundary. |
| T2-R3 | **Numeric-only error is not a misleading narrative.** If the passage's reasoning is accurate and only an amount is wrong, with no finding about framing (Mattel valuation-allowance passage), mark `exclude` (or `boundary` with a note). **[choice]** alternative: keep as misleading because the number misled. |
| T2-R4 | **Negatives (`false`) for a balanced set — matched controls, never invented text:** (a) *corrected narrative*: the same issuer's MD&A discussion of the same period from the restating filing (10-K/A or the later 10-K that presents restated comparatives), when it states the corrected figures and drivers; `extra.control = "corrected_narrative"`; (b) *clean period*: the same issuer's MD&A for a period outside the AAER's relevant period and outside every restated period; `extra.control = "clean_period"`; (c) *matched peer*: same SIC code and fiscal year, no AAER, no Item 4.02 8-K within 3 years; `extra.control = "matched_peer"`. Pass the passage through the same length/format filters as positives so the model cannot tell them apart by form. |
| T2-R5 | **Gold explanation** for a positive: one sentence naming the misleading element (selective emphasis / omitted context / favourable framing / inconsistency) and one naming the enforcement finding it conflicts with. For negatives write "Not misleading: <why the passage is complete for its claim>" (used for analysis; the paper scores ROUGE only on positives). |

## T3. Task 3: Fraud pattern classification (`fraud_category`, exactly five labels)

The paper's definitions overlap in at least three places (marked ⚠). The rules below decide the **dominant mechanism**
(§2.3.3: "based on the enforcement record and the primary impact on reported performance"). Record a runner-up in the
review notes (`secondary_category`) for analysis only; it is never a prediction label.

| ID | Rule |
|---|---|
| T3-R1 ⚠ | **Fictitious or inflated non-GAAP metrics → NARRATIVE_DISTORTION.** "Fictitious sales" appears in REVENUE_TIMING, but if the falsified figure is an operational metric (circulation, users, backlog, same-store counts) rather than a recognised revenue line, use NARRATIVE_DISTORTION (paper App. C.3.3 Tribune). If fictitious transactions were *booked as revenue*, use REVENUE_TIMING. |
| T3-R2 ⚠ | **Reserves: EARNINGS_SMOOTHING vs ACCOUNTING_ESTIMATE.** Both definitions mention reserves. Use **EARNINGS_SMOOTHING** when the order ties the reserve change to hitting a target (consensus EPS, internal targets) or to building/releasing "cookie-jar" reserves across periods (Rollins: CFO reduced reserves at quarter-end to meet consensus EPS). Use **ACCOUNTING_ESTIMATE** when the order's finding is that the estimate itself was unsupported or wrongly computed, with no target-driven pattern. |
| T3-R3 ⚠ | **Impairments: ACCOUNTING_ESTIMATE vs EXPENSE_DEFERRAL.** "Impairment judgments" (ESTIMATE) vs "delayed impairment recognition" (DEFERRAL). Use EXPENSE_DEFERRAL when the finding is that a loss known to be required was *postponed* to a later period; ACCOUNTING_ESTIMATE when the finding is about the *inputs/assumptions* of the impairment test. |
| T3-R4 | **NARRATIVE_DISTORTION is not a catch-all.** Almost every AAER also says the filings were misleading. Use NARRATIVE_DISTORTION only when no specific accounting entry is the dominant mechanism (Compass: false statements about cost savings and production; no booked entry). If an entry was misstated and the misleading statements merely repeat it, use the entry's category. |
| T3-R5 | **Multi-mechanism orders.** The model input must be the order's *summary* section (or the full set of findings), not hand-picked sentences about one finding. If the order has several findings, the label is the finding with the largest stated financial impact; if impact is not stated, the first-listed finding. `afb audit` flags `multi_mechanism_order` when other findings are only in label evidence. |
| T3-R6 | **Premature recognition of cost reductions → EXPENSE_DEFERRAL** (Kraft Heinz: supplier rebates tied to future commitments recognised immediately, understating cost of goods sold). The definition's "otherwise understating expenses" covers it; it is not REVENUE_TIMING even though "premature" appears. |
| T3-R7 | **Calculation errors without manipulation** (Mattel: indefinite-lived asset treated as definite-lived in the valuation-allowance computation, no fraud found): ACCOUNTING_ESTIMATE if kept, but `task_fit = boundary` under G4. |
| T3-R8 | **Gold explanation** names the mechanism (what was done to which account, in which period), not the statutes violated. The paper's gold explanations list statutes (App. C), which is why its Task 3 ROUGE is near zero; we keep statutes out of the explanation and in `extra.violations` if needed. **[choice]**, report it. |

## Workflow for the BA (verify-only; the pipeline never invents a decision)

1. `afb audit data/recon/v2_draft --findings data/recon/review/archive/v3/audit_findings.json --out data/recon/review/archive/v3` and open `data/recon/review/archive/v3/AUDIT.md`.
2. For each example: open the linked SEC document, confirm each quote and the table headers (G2), read the automated findings and
   the audit recommendation, then fill the review sheet (`decision`, `reviewer`, `reviewed_at`, `task_fit`, rule IDs used in `notes`).
3. 20% of examples are labelled independently by a second annotator before seeing the proposal (blind packet) for agreement
   (Cohen's κ per task); disagreements are adjudicated and the rule that resolved them is recorded.
4. `afb review-import` records the decisions. Only accepted examples with a human review are formal-eligible.
