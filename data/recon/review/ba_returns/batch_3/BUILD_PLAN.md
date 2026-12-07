# Batch 3 build plan (draft, 2026-12-06): nothing downloaded, built or run yet

Input: six sourcing sheets from BA-1, `batch3_part1..6` (2026-11), currently only in the user's Downloads folder.
They contain 104 leads, each with a different `lead_id`. Each lead points to SEC documents. A lead is not a ready
example: it has no model-visible text yet.

## 1. What batch 3 contains

| Task | Leads | Labels (BA-1's sourcing target) |
|---|---|---|
| Task 3 | 30 | EXPENSE_DEFERRAL 17, EARNINGS_SMOOTHING 9, NARRATIVE_DISTORTION 3, REVENUE_TIMING 1 |
| Task 2 | 58 (29 matched pairs) | 29 misleading (`true`); 29 controls (`false`): `corrected_narrative` or `clean_period` |
| Task 1 | 16 | 7 `positive`, 8 `unrelated_restatement`, 1 `right_driver_wrong_amount` |

- **Issuers:** 61 distinct.
- **Input sufficient** (`expected_input_evidence_sufficient`): yes 56, no 46, unclear 2.
- **Task 2 caveat:** "no" is expected for most Task 2 pairs, because the passage-only input does not show the
  outside evidence.

### Where the "~275" figure probably comes from

| Source | Usable human labels |
|---|---|
| `reviewed_v1` (accept or revise) | T3 99, T2 10, T1 4 = 113 |
| Batch 3 | 104 |
| `irvin_t1_v2` and `irvin_t2` (Irvin, human) | 32 + 30 = 62 |
| **Total** | **279** |

This is my reading of the figure; Daksh has not confirmed it.

## 2. Overlap with existing data (checked offline)

- **Task 3 leads:** none of the 30 issuers appears in `reviewed_v1` (dev or frozen test).
  - Two issuers appear only in Irvin's Task 2 data: Mylan and HP.
  - So the 30 can form a second, fresh Task 3 test set: no prompt or rule was written after seeing them.
- **Task 1 and Task 2 leads:** these deliberately reuse 23 issuers from the frozen Task 3 test split, for example
  Pareteum, CPI Aero, Park National, KCAP, ADT, Lordstown and OSG.
  - The tasks are scored separately and the inputs differ (a filing passage, not the SEC order), so no Task 3 label leaks.
  - Ten of these issuers are also in Irvin's Task 1 and Task 2 sets: CPI Aero, Great Lakes Dredge, Maxwell, Pareteum,
    Weatherford, Plug Power, Power Solutions, Ocwen, Under Armour and UPS.
  - Any Task 1 or Task 2 dev/test split must therefore group by issuer.
- **Pre-2011 orders** (6): B3-T3-ED-18 WorldCom, ES-07 Diebold, ES-08 W. R. Grace, ES-09 Fannie Mae, ES-10 ConAgra,
  ES-12 Sunbeam.
  - All six are Task 3 leads.
  - Higher contamination risk, and BA-1 marked them outside the preferred range.
  - Proposal: keep them, flag them `pre2011`, and also report every Task 3 table without them.
- **No AAER number printed** (8): ED-07, ED-09, ED-11, ED-12, ED-13, ES-03, ES-10, T1-FLR-02.
  - These are SEC orders, complaints or releases without an AAER number.
  - Keep `aaer_number` empty rather than inventing one.

## 3. Steps

Each step is either offline, or a live action that needs the user's explicit OK first.

1. **PROTOCOL entry first** (offline).
   - Record the decisions in this plan in `docs/benchmark/PROTOCOL.md` before any code: dataset `reviewed_v2`, the
     second Task 3 test set, and the pre-2011 flag.
   - This adds data and does not change any task definition.
2. **Store the originals** (offline).
   - Copy the six sheets to `review/ba_returns/batch_3/original/`, renamed `*_BA1_*`.
   - Replace the name with `BA-1`.
   - Append the pre-redaction SHA-256 hashes to `PROVENANCE.md`:

     | Sheet | SHA-256 (prefix) |
     |---|---|
     | part 1 | d55587d7 |
     | part 2 | 18cff4c5 |
     | part 3 | 16d3c7bc |
     | part 4 | 6f025ab3 |
     | part 5 | bbd233eb |
     | part 6 | 0550b3cc |

3. **Download the SEC documents** (LIVE SEC, **needs the user's OK**).

   | Item | Count |
   |---|---|
   | Unique URLs | 183 |
   | Already cached in `.cache/sec` | 10 |
   | To fetch | 173 |
   | of which EDGAR filings | about 120 |
   | of which orders, complaints and releases | about 63 |

   - URLs come from the `aaer_url`, original filing and restated/control columns, plus two complaint PDFs cited in the
     notes. The full list is in the scratchpad file `urls.json`.
   - **Etiquette:** declared `SEC_USER_AGENT`, at most 1 request per second, cached, bounded retries, stop on repeated 403s.
   - **Time:** about 3 minutes of requests at 1 per second.
   - **Size:** roughly 250 MB, estimated from the cache's current average of 1.3 MB per document.
   - **Index-page leads:** a few leads link to an EDGAR filing index rather than a document: the Grace, Sunbeam and
     ConAgra originals and their restatements. Each needs one extra request to find the primary document.
4. **Cut the passages** (offline, deterministic).
   - Write `curation/batch_03/spec.json` from the leads.
   - Find BA-1's "quote starts …" text in each document, then take the span the notes name. Examples: "the revenue
     paragraph and the first two product bullets"; for Task 3, the order's summary paragraphs.
   - `afb collect build` verifies every quote verbatim. For Task 1, it checks that every number in the structured
     input appears in a cited quote.
   - If a passage cannot be located, record it as unsupported, with the reason. Nothing is paraphrased or invented.
5. **Labels.** Two options; this is the user's decision.
   - **(a) Recommended: a short confirmation pass by BA-1.**
     - Export a review sheet (`afb review-export`) with the cut passage and BA-1's own sourcing label pre-filled.
     - BA-1 checks that the passage is what was meant and that the label still holds on that text.
     - Then run `afb review-import`, which requires `reviewer` and `reviewed_at`.
     - This keeps the rule that labels arrive only through `review-import` of a sheet the reviewer filled in for these
       exact inputs.
   - **(b) Faster: convert the sourcing sheets directly into a review-import file.**
     - The labels are BA-1's, but BA-1 never saw the exact model input. Results would need a banner saying so.
6. **Build `data/versions/reviewed_v2`** (offline).
   - Contents: `reviewed_v1` copied unchanged, plus batch 3.
   - `SPLIT.json`:

     | Split | What it holds |
     |---|---|
     | `dev` | Unchanged |
     | `test_t3` | The 68 items, frozen and unchanged |
     | `test_t3_b3` | The 30 new Task 3 items, frozen before any run |
     | Task 1 and Task 2 | Issuer-grouped |

   - Run `afb validate` and the leakage checks.
7. **Plan the runs** (offline: `afb plan`, which gives plan IDs and cost estimates).
   - **Task 3:** `baseline`, `t3_guided_v1`, `ag2_t3`, `ag2_t3_guided` on DeepSeek, Llama and Qwen.
     - `ag2_t3` also needs one index call per item.
     - For the 67 test items, each model and condition ran at a few cents. The real figures will come from `afb plan`.
   - **Tasks 1 and 2, passage-only track:** `baseline` and `rules`.
     - The graph conditions for Tasks 1 and 2 (`ag2*`, doc track) use filing context, so they stay a separate,
       bannered track and are never pooled (AGENTS.md rule 3).
     - `t3_guided_v1` is defined for Task 3 only.
8. **Run** (paid, **needs the user's approval of the exact plan IDs**), then report:
   - **Task 3:** three tables:
     - the frozen 68 (`test_t3`) alone;
     - the new 30 (`test_t3_b3`) alone;
     - all of Task 3 combined, marked as including dev items.
   - **Tasks 1 and 2:** reported separately.
   - Accuracy, macro-F1 and invalid answers, with intervals, and confusion matrices for Daksh's paper.
   - Every table also shown without the pre-2011 items.

## 4. Open questions

- Is Daksh's "~275" the 279 above (Irvin's 62 included)?
- Labels: option (a) or (b)?
- Keep the six pre-2011 Task 3 leads (flagged), or drop them?
