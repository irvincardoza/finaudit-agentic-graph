# BA return: batch_3 (new-case sourcing, 104 leads)

- **Who sourced it:** BA-1 (as written in every `sourced_by` cell), in response to
  `review/ba_handoff/batch_3_new_case_sourcing/NEW_CASE_SOURCING_BRIEF.md`.
- **How it arrived:** the six CSVs were shared in the team WhatsApp chat. Manish Madishetty saved them to Downloads,
  and they were copied into this repo on 2026-12-06.
- **What they are:** sourcing leads, not review decisions on existing examples. Each row names an SEC order and the
  original and restated (or control) filings, gives a pointer to where the passage starts, and gives BA-1's target
  label and notes. No row contains model-visible input text.
- **Labels:** written by BA-1 while sourcing (`target_label_or_control`). They are not imported as gold. See
  `BUILD_PLAN.md` for how they become reviewed labels.
- **`original/`:** the six CSVs as received, except for one redaction: the reviewer's name was replaced by `BA-1` in the
  `sourced_by` cells and in the file names (the name -> `BA1`).
  - A script checked that no other cell changed: 104 `sourced_by` cells changed, none elsewhere.
  - Never edit these files.

## SHA-256 of the files as received, before redaction

| SHA-256 | Sheet | Rows |
|---|---|---|
| `d55587d7272fefc67004fc33c03b0670ceb188cd3d721081656ecb56a0ab3f16` | part 1 | 17 |
| `18cff4c5bf5effd869840713b92853e00f7b38a6b9230ad0119e14e37c454b5a` | part 2 | 17 |
| `16d3c7bcce555f9a1ba185121932d2cfbc2a453519d6831ac1dcc00e8f801b01` | part 3 | 18 |
| `6f025ab3a7547164a240a2128cd1260c4eac84dc8957a1260b9f86ebb12bfddf` | part 4 | 18 |
| `bbd233ebd712f0bb1e908d7cb6a2a5a4f1adb4b14c393e9fd0b5feb6d9060978` | part 5 | 18 |
| `0550b3cc9e998fd9e41f02bf4aa8cf35dba38adf345d105e02c72be75a252d22` | part 6 | 16 |
