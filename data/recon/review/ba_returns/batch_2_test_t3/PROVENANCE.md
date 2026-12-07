# BA return: batch_2_test_t3 (frozen issuer-disjoint Task 3 test split, 68 items)

- Reviewer: BA-1 (as written on every row). Returned to Daksh Kashyap, who forwarded the three CSVs to Manish Madishetty;
  they were saved from Downloads into this repo on 2026-11-30.
- `original/`: the three CSVs exactly as received (byte-for-byte; SHA-256 checked against the downloaded copies). Never edit them.
- `*_for_import.csv`: identical except `reviewed_at`. The returned sheets say `2026-11` on every row; the importer needs a full date,
  so `2026-11-30` (the day the files reached this repo) was filled in. **That date was supplied on our side, not written by the reviewer**,
  following the same convention as batch_1_dev50. Every other cell is unchanged (checked by script).
- Imported into `data/versions/reviewed_v1` with `afb review-import`: part 1 (34) and part 2 (34). The blind kappa sheet (18 items)
  is never imported as an approval: it is the reviewer's independent first pass, kept for agreement analysis. Because the same person
  wrote both passes, it measures how far the AI draft moved one reviewer, not agreement between two reviewers.
- Labels were drafted by an LLM (Claude Opus 5.5, per Daksh) before review.
- **Redaction (2026-11-30, before the repository was made public):** the reviewer's name was replaced by the ID `BA-1` in every
  file, including the `reviewer_name` cells and file names of `original/`. No other cell was changed. SHA-256 of the original
  files as received, before redaction:
  - `b5f489142f50a754ae98099cc272e3380587c0bec5c105604e84fbaafae18c8b` blind_kappa_subset sheet
  - `954b1a04cd752ee73a26a2581412e2ef46c12391b1570f3413df45802e9f9ca3` part 1 adjudication sheet
  - `be7ee1714507e2da773a0d70b9c30c0c92e9973411a6557610a093e317b73250` part 2 adjudication sheet
