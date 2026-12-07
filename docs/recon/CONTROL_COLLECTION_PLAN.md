# Matched-control collection plan (PROPOSED; no SEC request made yet)

Goal: for Tasks 1 and 2, add real "not misleading / holds up" examples from the SAME companies, so a model cannot score well by recognising enforcement-case companies.
Every new example is an UNREVIEWED draft until a human decision is imported.

## Why nothing can be generated offline
The filings already on disk are mostly inside each company's violation window, and the window is only recorded as free text ("Q4 2015 - FY2018 ..."). A paragraph from
a filing inside the window can itself be misleading, so picking it as a "clean" control would be a guess. Controls must come from filings OUTSIDE the order's stated period.

## Selection rules (fixed before looking at any model output)
1. Same issuer (CIK) as an existing positive; same form type and same section type (MD&A) as that positive.
2. Filing period entirely outside the SEC order's stated relevant period, and no 10-K/A or 8-K Item 4.02 restating that period.
3. Passage has the same kind of language as the positive (a comparison plus a stated cause), length within 0.5x to 2x of the positive.
4. Chosen by these rules only (not by what a model answers); exact offsets and filing accession stored; quote verified against the downloaded text.

## Step A (smallest, needs your approval): 6 small index requests
`afb sec submissions --cik <CIK> --form 10-K` and `--form 10-Q` for the six issuers that currently have Task 1/2 examples:
Mattel 0000063276, Rollins 0000084839, Barrett Business Services 0000902791, Synchronoss 0001131554, Compass Minerals 0001227654, Kraft Heinz 0001637459.
12 requests at most, JSON index only (no filing bodies), declared `SEC_USER_AGENT`, at most 1 request per second, cached, stop on repeated 403s.

## Step B (after you see the index): choose filings and download them
I list the exact accession numbers, file names and approximate sizes, and ask again before downloading any filing body.

## Step C: draft controls, verify quotes, mark UNREVIEWED, add them to a new dataset version with evidence links, run the guard and tests.

Not done here: Irvin's 62 cases (separate issuers), Task 3, any model run.

## Step A result (done 2026-11-23)
Index lists for the six issuers were fetched (about 6 live requests, the form filters reused the cache; declared user agent, 1 request per second) and saved as
`docs/recon/reports/control_candidates/submissions_<CIK>_<form>.txt`. No filing body was downloaded.

## Step B proposal (NOT executed; needs approval): 12 annual reports outside each order's stated window
Windows below are the dataset's own free-text periods and must be confirmed against each order before any passage is used.
| issuer | stated window | proposed 10-K filings (filed; accession; file) |
|---|---|---|
| Rollins 0000084839 | Q1 2016, Q2 2017 | 2014-02-26 `0001552781-14-000153` e00043_rol-10k.htm; 2015-02-25 `0001552781-15-000273` e00088-rol_10k.htm |
| Mattel 0000063276 | Q3-Q4 2017 | 2014-02-26 `0001193125-14-069306` d620872d10k.htm; 2015-02-25 `0001193125-15-062193` d813832d10k.htm |
| Barrett (BBSI) 0000902791 | FY2012 - Q2 2015 | 2017-03-08 `0001564590-17-003697` bbsi-10k_20161231.htm; 2018-03-06 `0001564590-18-004568` bbsi-10k_20171231.htm |
| Synchronoss 0001131554 | FY2013 - FY2016 | 2012-02-28 `0001047469-12-001638` a2207384z10-k.htm; 2013-02-21 `0001047469-13-001391` a2213010z10-k.htm |
| Compass Minerals 0001227654 | 2017 - Q1 2022 (as recorded) | 2014-02-24 `0001140361-14-009227` form10k.htm; 2015-02-23 `0001140361-15-008475` form10k.htm |
| Kraft Heinz 0001637459 | Q4 2015 - FY2018 | 2021-02-17 `0001637459-21-000009` khc-20201226.htm; 2022-02-17 `0001637459-22-000018` khc-20211225.htm |
Caveats: Kraft Heinz has no filings before its window, so controls are post-window and may carry aftermath language; BBSI's FY2012 reserve issue may reach back before FY2013;
10-K/A restatements exist for Mattel (2019, 2020) and Synchronoss (2018), which these picks avoid. Size: a 10-K main document is typically 0.5 to 5 MB; 12 files, roughly 10 to 40 MB in total
(not measured). Cached on disk by the project's SEC client; text extraction and quote checks are offline.

## Step B result (done 2026-11-23, approved)
The 12 listed 10-K main documents were downloaded (all HTTP 200, 30,862,844 bytes in total) into `data/staging/control_candidates/` (git-ignored; re-fetchable) with a hash manifest
`MANIFEST.json` (script `scripts/recon/fetch_control_filings.py`).

## Step C result (offline): 24 UNREVIEWED candidate passages
`scripts/recon/make_control_candidates.py` proposes 2 passages per filing (MD&A only; 0.5x-2x the length of the issuer's existing positive; comparison cue, cause cue and a figure; closest in length),
blind to any model output. `data/staging/control_candidates/CANDIDATES.csv` has exact offsets, source and text hashes (all 24 re-verified against the downloaded bytes) and empty
reviewer columns. Known limits: some filings split a paragraph over several lines, so a candidate can start mid-sentence (flag `starts_mid_sentence`; a reviewer trims or rejects it);
these are only LEADS. Whether a passage is genuinely "not misleading" is a human decision and also needs the SEC order checked; nothing here is a label.
