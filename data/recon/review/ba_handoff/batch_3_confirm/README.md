# Batch 3: please confirm the cut passages (BA-1)

You sourced 104 new cases. For each one we downloaded the SEC documents you pointed to and copied the passage word for
word, starting at the text you quoted. This sheet shows exactly what the AI model will read.

**What to check, per row of `review_packet.csv`:**
1. `model_visible_input_json`: is this the passage you meant? Does it start and stop in a sensible place?
2. `proposed_label`: this is your own label from the sourcing sheet. Does it still hold for this exact text?

**What to fill in:**

| Column | What to write |
|---|---|
| `decision` | `accept` if both are fine; `revise` if the label or explanation should change (put the new label in `label_override`); `reject` if the passage is wrong or unusable (say why in `notes`) |
| `reviewer` | `BA-1` |
| `reviewed_at` | the date, as YYYY-MM-DD |

Leave a row blank if you are unsure; blank rows stay unconfirmed.

**Flags we added (`automated_flags`):**
- `page_residue` (10 rows): a PDF page header such as "Case 1:21-cv-..." sits inside the text.
- `no_sentence_end` (1 row): the text stops mid-sentence.

These are left as in the document. Tell us in `notes` if one makes a passage unusable.

The Task 1 inputs also show the reported and restated figures. They are copied from the restatement table rows you
named; please check that they are the right rows.
