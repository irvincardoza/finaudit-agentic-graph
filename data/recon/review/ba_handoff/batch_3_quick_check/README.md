# Batch 3 quick check (BA-1): 25 rows

Thank you for the 104 batch 3 cases. Your labels are not being re-checked. This sheet covers only the passages **we** cut
from the SEC documents to match your pointers, in the 25 cases where our cut is most likely to differ from what you meant.

| Rows | Why they are here |
|---|---|
| 16 Task 1 rows | Our code picked the reported and restated figures from the restatement table you named. |
| 9 Task 2 / Task 3 rows | A PDF page header sits inside the passage (8), or the passage stops mid-sentence (1). |

(Two of the Task 1 rows also have a page header in the passage, so 16 + 11 flagged rows = 25.)

**For each row of `quick_check.csv`:** read `what_to_check`, then `model_visible_input_json` (exactly what the AI model
reads). `quick_check.md` shows the same rows in readable form, with the source quotes.

| Column | What to write |
|---|---|
| `decision` | `accept` if the passage and your label are fine; `revise` if the label should change (new label in `label_override`); `reject` if the passage is wrong or unusable (say why in `notes`) |
| `reviewer` | `BA-1` |
| `reviewed_at` | the date, as YYYY-MM-DD |

Leave a row blank if you are unsure; blank rows stay unconfirmed.

The other 79 batch 3 cases are reported as "labels by the reviewer, passages extracted automatically and verified word
for word against the filing, not passage-checked by the reviewer". The full 104-row sheet is in
`../batch_3_confirm/` if you ever want to look at more.
