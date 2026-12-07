# Task 4 review: pruning restatement-table candidates (about 2-3 minutes per item)

**Why this review exists.** The proposed label of each Task 4 example comes from code. It parses the issuer's own restatement tables ("As previously reported | adjustment | As restated/revised") in its corrective 10-K/A or next 10-K. Those tables also contain corrections that have nothing to do with the SEC finding, and the knock-on effects of the finding. Your job is to keep only the accounts the **described misconduct** misstated. Nothing becomes gold until you approve or revise it (AGENTS.md rule 1).

**What you see for each item:**
- the misconduct description (the model input);
- the proposed `ACCOUNT:direction` list;
- the "minor" accounts that were not proposed;
- the table rows behind each account, as evidence quotes with offsets.

## Decision rules
- **K1 Keep** an account if the description's mechanism misstated it directly, or it is the other side of that same entry.
  - Example: revenue booked early → `REVENUE:overstated` and `RECEIVABLES:overstated` (or `DEFERRED_REVENUE:understated`).
- **K2 Remove** corrections unrelated to the finding.
  - Example: a 10-K/A that also fixes a lease classification when the finding is about revenue.
- **K3 Remove** income-tax knock-ons, unless the finding itself is about tax (valuation allowance, tax provision).
- **K4 Direction.** Use the originally reported amount: `overstated` means the original was larger than the corrected amount. If the code's direction contradicts the rows shown, fix it and say so in the comment.
- **K5 Add** an account from the "minor" list only if K1 holds and the rows support it. Never add an account without a supporting row.
- **K6 Empty list.** Use `none` when the finding is a misleading statement or omission with no misstated booked entry.
- **K7 Reject** the item if the corrective filing is not about this misconduct, for example a restatement for a different period or event.

## How to record
In the review sheet (`afb review-export data/recon/task4_v1 --out data/recon/review/task4_v1`), set:
- `decision`: `accept` (proposed list correct as is), `revise` (put the corrected list in `label_override`), or `reject`.
- `label_override`: the corrected list, e.g. `REVENUE:overstated; RECEIVABLES:overstated`, or `none`.
- `reviewer` and `reviewed_at` (YYYY-MM-DD).
- `notes`: the rule IDs used (e.g. `K1, K3`).

Then run `afb review-import data/recon/task4_v1 data/recon/review/task4_v1/review_packet.csv`. After the import, regenerate the AG2 matrix: the t4 configs switch to formal mode automatically.
