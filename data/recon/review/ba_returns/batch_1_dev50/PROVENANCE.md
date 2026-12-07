# BA return: batch_1_dev50

- Reviewer: BA-1 (BCom, Finance and Business Analytics, UBC Sauder). Returned to Daksh Kashyap on 2026-11-27.
- `original/`: the two CSVs exactly as returned (byte-for-byte copies). Never edit them.
- `*_for_import.csv`: identical except `reviewed_at`. The returned sheets say `2026-11` on every row. The importer needs a full date,
  so `2026-11-27` was filled in. **That date was supplied by Daksh Kashyap on 2026-11-28 (the day the files arrived), not written by
  the reviewer.** Every other cell is unchanged.
- Imported into `data/versions/dev50` with `afb review-import` on 2026-11-28: 51 reviews. Result: 46 accepted (33 approve,
  13 revise), 3 rejected, 2 escalated.
- The blind sheet is never imported as an approval. It is the reviewer's independent first pass, kept for agreement analysis.
- Second-reader audit of these labels: [AUDIT.md](AUDIT.md).
- **Redaction (2026-11-30, before the repository was made public):** the reviewer's name was replaced by the ID `BA-1` in every
  file, including the `reviewer_name` cells and file names of `original/`. No other cell was changed. SHA-256 of the original
  files as received, before redaction:
  - `51f399882a0d1acd44639acbb8fc7a491623dfb99fa61d55e842bd9815eaeb1c` adjudication sheet
  - `be243553df8f029736f724389fc05279aa5d14a73b8cd61723704cfca462d4a5` blind_kappa_subset sheet
