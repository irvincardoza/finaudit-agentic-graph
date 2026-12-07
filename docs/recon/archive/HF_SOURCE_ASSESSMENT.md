# Assessment of `WaguyMZ/Financial_statements_fraud_dataset` as a DISCOVERY source (not a data source)

Inspected 2026-11-15: pinned revision `b4c976c8662bc7f24568d71f30a41eeccb677f85` (lastModified 2026-07-13), public, not gated, 394 downloads. Downloaded only the dataset card and one 1.77 MB file (`AAER_PREPROCESSED/df_aaer_with_misstatements_since_2009.csv`, sha256 b08ca50d…7523b); the other ~70 files (financial tables, MD&A summary zip, split folds) were not downloaded.

**Licence.** Front matter says `license: gpl` with no version and no data-specific terms. GPL is a software licence; its application to a dataset (and to text derived from SEC filings) is unclear. Conservative treatment: use only to find candidates; do not redistribute or republish its rows, summaries or flags; do not train/evaluate on it; cite it. The file is stored under git-ignored `data/external/` with a PROVENANCE note.

**Provenance.** Card says it is the official dataset of the paper "Read Between the Lines" (Mazars/LORIA/Sorbonne Paris Nord), listing 3,300 AAER reports, 17,863 MD&A summaries "using a self-hosted QWEN3 32B model" and 269,097 quarterly financial reports. It does NOT say how the AAER-level fields (`fraud_scheme_description`, `summary`, `labels`/`glabels`, `mis_*` flags) were produced. Test on five orders I downloaded from SEC: the 6-gram overlap between the dataset's descriptions/summaries and the SEC order text is 0–11%, so these fields are paraphrased/generated, not source-extracted quotations. They are therefore never used as evidence or labels. The card also says the "entire raw dataset" is available only by contacting the authors.

**Schema (this file).** 1,451 rows = one per (AAER, company, fiscal quarter): aaer_id, aaer_no, aeer_date, company, role, cik, year, fraud_scheme_description, fiscal_quarter, url, summary, 12 binary `mis_*` flags. 256 distinct (AAER, CIK) releases, 220 events after merging overlapping quarters per CIK. Rows repeat per quarter, so they were deduplicated to events. The viewer/schema was not needed.

**Usefulness.** Good for finding issuer/CIK/AAER/URL candidates and affected quarters; every CIK I checked (5 + Surgalign's successor CIK) matched the EDGAR entity name. Its category flags and category names do not map to the paper's five categories and were not mapped.

**Decision.** Keep as a discovery index only; verify everything against SEC originals; fall back to the official SEC AAER index when licence or provenance matters (the SEC index parser already exists: `afb collect aaer-index`).
