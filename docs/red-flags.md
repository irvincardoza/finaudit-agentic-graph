# Red flags (Task 4)

Every rule is in `src/finaudit/redflags/catalog.py` with its source. Numeric thresholds are arguments (`finaudit.redflags.detectors.numeric_flags(g, thresholds={"N1": 0.3})`), not hidden constants. `weight` orders flags of different rules; it is not a probability. A flag is a place to look, not a finding.

Numeric rules read current and prior-year values from the table header's years. Row finders match a row's core name (the label without the clause after it: "Trade receivables, net of allowance ... of $9,386" is "Trade receivables"), prefer the primary statements in Item 8, and skip cash-flow tables. They still pick the first match, so a filing with several revenue or cost lines can be read from the wrong one (a services company's "Cost of services" is not its total cost of revenue; N3 prints the cost row it used): check the cited rows.

| ID | Red flag | Kind | Threshold | Meaning | Source |
|---|---|---|---|---|---|
| N1 | Receivables grow faster than revenue | numeric | 0.2 | Receivables up much more than revenue can mean revenue booked before cash is likely to arrive. | Beneish (1999), The Detection of Earnings Manipulation, Financial Analysts Journal 55(5) (DSRI); Dechow, Ge, Larson & Sloan (2011), Predicting Material Accounting Misstatements, Contemporary Accounting Research 28(1) (change in receivables) |
| N2 | Inventory grows faster than cost of revenue | numeric | 0.2 | Inventory building faster than cost of sales can mean unsold or overvalued stock. | Beneish (1999), The Detection of Earnings Manipulation, Financial Analysts Journal 55(5) (AQI/GMI context); Dechow, Ge, Larson & Sloan (2011), Predicting Material Accounting Misstatements, Contemporary Accounting Research 28(1) (change in inventory); Schilit & Perler, Financial Shenanigans (McGraw-Hill) |
| N3 | Gross margin deteriorates | numeric | 1.1 | Prior-year gross margin divided by current: above the threshold means margin fell, a pressure to manage earnings. | Beneish (1999), The Detection of Earnings Manipulation, Financial Analysts Journal 55(5) (GMI) |
| N4 | Very high revenue growth | numeric | 1.3 | Fast growth raises pressure to keep growing and the chance of aggressive recognition. | Beneish (1999), The Detection of Earnings Manipulation, Financial Analysts Journal 55(5) (SGI) |
| N5 | Accruals large relative to assets | numeric | 0.1 | (Net income - operating cash flow) / total assets: profit not backed by cash. | Sloan (1996), Do Stock Prices Fully Reflect Information in Accruals and Cash Flows about Future Earnings?, The Accounting Review 71(3); Beneish (1999), The Detection of Earnings Manipulation, Financial Analysts Journal 55(5) (TATA) |
| N6 | Deferred revenue falls while revenue grows | numeric | 0.1 | Releasing deferred revenue can pull future revenue forward. | Schilit & Perler, Financial Shenanigans (McGraw-Hill) |
| N7 | Positive income, negative operating cash flow | numeric | - | Reported profit with cash going out. | Sloan (1996), Do Stock Prices Fully Reflect Information in Accruals and Cash Flows about Future Earnings?, The Accounting Review 71(3); Dechow, Ge, Larson & Sloan (2011), Predicting Material Accounting Misstatements, Contemporary Accounting Research 28(1) |
| T1 | Going-concern doubt | text | - | Financial pressure on the company. | PCAOB AS 2110 / AICPA AU-C 240 (SAS 99), fraud risk factors |
| T2 | Internal-control weakness | text | - | Controls that failed or were not effective. | Doyle, Ge & McVay (2007), Determinants of weaknesses in internal control over financial reporting, Journal of Accounting and Economics 44; PCAOB AS 2110 / AICPA AU-C 240 (SAS 99), fraud risk factors |
| T3 | Auditor change or disagreement | text | - | A change in auditors, or a disagreement with them. | PCAOB AS 2110 / AICPA AU-C 240 (SAS 99), fraud risk factors |
| T4 | Related-party dealings | text | - | Dealings with insiders or affiliates outside the ordinary course. | PCAOB AS 2110 / AICPA AU-C 240 (SAS 99), fraud risk factors |
| T5 | Change in accounting policy or estimate | text | - | A new policy or estimate that moves reported earnings. | Schilit & Perler, Financial Shenanigans (McGraw-Hill); PCAOB AS 2110 / AICPA AU-C 240 (SAS 99), fraud risk factors |
| T6 | Unquantified driver in MD&A | text | - | A change is attributed to a driver with no amount (MD&A should quantify the reasons for material changes). | SEC Release 33-8350 (2003), Commission Guidance Regarding MD&A |
| T7 | Earnings-target pressure | text | - | Language about meeting expectations or guidance. | Dechow, Ge, Larson & Sloan (2011), Predicting Material Accounting Misstatements, Contemporary Accounting Research 28(1) (incentives); PCAOB AS 2110 / AICPA AU-C 240 (SAS 99), fraud risk factors |
| T8 | Regulatory inquiry or restatement | text | - | A subpoena, SEC inquiry or restatement is mentioned. | PCAOB AS 2110 / AICPA AU-C 240 (SAS 99), fraud risk factors |
| T9 | Unusual or non-recurring gain | text | - | A one-off item that lifts earnings. | Schilit & Perler, Financial Shenanigans (McGraw-Hill) |
## Reducing false alarms

- Mentions preceded by a negation ("did not identify any material weaknesses") are skipped for T1, T2, T3 and T8.
- Accounting-standard boilerplate (ASU, Subtopic, ASC, FASB) is skipped for T1, T4 and T5; auditor-report wording for T2; "amended and restated certificate/agreement" for T8.
- Paragraphs under Risk Factors have their score halved: that language is common to every filing.

## Please verify before citing

The citations were written from memory of the literature and should be checked against the originals (volume, pages, rule numbers) before they go in a paper.
