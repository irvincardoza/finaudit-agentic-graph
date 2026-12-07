# Release-number check for the five unconfirmed leads (2026-11-15)

Checked against the SEC press releases (and, for ADM and HCSG, secondary reports, because no SEC page was opened).
Discovery only: nothing here is evidence or a label. Order PDFs and filings are **not downloaded yet** (this session
cannot reach sec.gov); `afb collect build` must download and quote-verify them.

| Lead | CANDIDATES_v3 said | Checked | Order (release no.) | Restatement? | Status |
|---|---|---|---|---|---|
| Newell Brands | SEC 2023-234 | **SEC [2023-210](https://www.sec.gov/news/press-release/2023-210), 2023-09-29**; $12.5M; core sales growth (non-GAAP) inflated 2016–2017, sales pulled forward, accruals "scrubbed" | [33-11251](https://www.sec.gov/files/litigation/admin/2023/33-11251.pdf) (from the link name) | not stated in the release | **MISMATCH: use 2023-210** |
| Archer-Daniels-Midland | SEC 2024-186 | Settled charges announced late **January 2026**; $40M; Nutrition segment performance inflated FY2021–2022 via intersegment transactions ([CFO Dive](https://www.cfodive.com/news/5-takeaways-secs-action-adm-accounting-scandal/810920/)) | not found | 10-K/A said to be filed 2024-11-18 (not verified) | **MISMATCH: 2024-186 does not fit a 2026 settlement; release no. still to find** |
| Interface Inc. | SEC 2020-226 | **Confirmed**: SEC [2020-226](https://www.sec.gov/news/press-release/2020-226), 2020-09-28; $5M; unsupported manual adjustments in 2015–2016 when forecasts showed an EPS-consensus miss | [33-10854](https://www.sec.gov/litigation/admin/2020/33-10854.pdf) | not stated | confirmed |
| Healthcare Services Group | SEC 2021-162 | **Confirmed** by [Cooley PubCo](https://cooleypubco.com/2021/08/25/sec-charges-earnings-management/): 2021-08-24; $6M; litigation loss contingencies not accrued/disclosed, inflating quarterly EPS | 33-10967 (per Cooley) | not stated | confirmed (secondary source) |
| Fluor | not identified | SEC [2023-170](https://www.sec.gov/news/press-release/2023-170), 2023-09-06; $14.5M; optimistic estimates on two fixed-price projects, known costs left out, unapproved change orders in revenue | 34-98292 (individuals 34-98293 to 34-98297) | **Yes**: FY2016–FY2018 and quarters to 2019-09-30, restated in 2020 | found; Task 1 candidate |

None of these releases states an AAER number; the AAER number comes from the order PDF or the AAER index
(`afb collect aaer-index --year <year>`).
