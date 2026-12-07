# Review packet

Reviewer: fill `decision` (accept/reject/revise), `reviewer`, `reviewed_at` (ISO date) in the CSV. Check each quote against the source document, not just the extracted text.

## ex_case_adtinc_aaer4009_t4 (task4) - ADT Inc.
- automated flags: none
- proposed label: `[]` (UNREVIEWED draft)
- proposed explanation: No restatement table in the corrective filings searched; UNREVIEWED Task 3 draft label is NARRATIVE_DISTORTION (no booked account).
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
These proceedings arise out of ADT’s violations of Section 13(a) of the Exchange Act and Rule 13a-11 thereunder relating to disclosure requirements concerning non-GAAP financial 2 measures contained in Item 10(e)(1)(i)(A) of Regulation S-K.1 Specifically, ADT did not afford equal or greater prominence to comparable GAAP financial measures in two of its earnings releases containing non-GAAP financial measures – ADT’s Q4 2017 and Fiscal Year 2017 Earnings Release dated and furnished to the Commission on March 15, 2018 (the “FY 2017 Earnings Release”) and ADT’s Q1 2018 Earning Release dated and furnished to the Commission on May 9, 2018 (the “Q1 2018 Earnings Release”).
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_adtinc_aaer4009_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2018/34-84956.pdf|page 1] These proceedings arise out of ADT’s violations of Section 13(a) of the Exchange Act and
Rule 13a-11 thereunder relating to disclosure requirements concerning non-GAAP financial 

 2
measures contained in Item 10(e)(1)(i)(A) of Regulation S-K.1  Specifically, ADT did not afford
equal or greater prominence to comparable GAAP financial measures in two of its earnings
releases containing non-GAAP financial measures – ADT’s Q4 2017 and Fiscal Year 2017
Earnings Release dated and furnished to the Commission on March 15, 2018 (the “FY 2017
Earnings Release”) and ADT’s Q1 2018 Earning Release dated and furnished to the Commission
on May 9, 2018 (the “Q1 2018 Earnings Release”).

## ex_case_amyris_aaer4264_t4 (task4) - AMYRIS, INC.
- automated flags: none
- proposed label: `['DEBT_AND_OTHER_LIABILITIES:understated', 'OPERATING_EXPENSES:understated', 'OTHER_INCOME_EXPENSE:understated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-K/A filed 2019-10-04 (0001171843-19-006372): adjusted accounts DEBT_AND_OTHER_LIABILITIES:understated, OPERATING_EXPENSES:understated, OTHER_INCOME_EXPENSE:understated; minor (<5% of total adjustment, not proposed): RECEIVABLES:understated, ACCRUED_LIABILITIES_RESERVES:understated, PREPAID_AND_OTHER_ASSETS:overstated, INCOME_TAX_EXPENSE:understated, COST_OF_REVENUE:overstated, DEFERRED_REVENUE:overstated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. During the first two quarters of 2018, Amyris improperly recognized certain royalty revenues that rendered its financial statements materially inaccurate. These revenue recognition errors resulted from internal accounting control failures that led to important information not being communicated to the company’s internal accounting staff concerning certain significant royalty payments, which also resulted in Amyris’s failure to make and keep accurate books and records. 2. Amyris failed to devise internal accounting controls to provide reasonable assurance that relevant information was communicated to its accounting staff so that transactions, including the estimation of royalty revenue could be recorded in accordance with U.S. generally accepted accounting principles (“GAAP”). Amyris also lacked sufficient resources within its finance and accounting function to provide reasonable assurance that the company properly applied GAAP to its royalty revenue transactions. 3. As a consequence of Amyris’s control insufficiencies, it overstated its royalty revenues in the first two quarters of 2018, rendering the company’s financial statements materially inaccurate and leading to the Company’s restatement of its quarterly revenue results for the first three quarters of 2018. As a result of this conduct, Amyris violated Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 13a-11 and 13a-13 thereunder.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_amyris_aaer4264_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2021/34-93341.pdf|page 2] 1. During the first two quarters of 2018, Amyris improperly recognized certain royalty
revenues that rendered its financial statements materially inaccurate.  These revenue recognition
errors resulted from internal accounting control failures that led to important information not being
communicated to the company’s internal accounting staff concerning certain significant royalty
payments, which also resulted in Amyris’s failure to make and keep accurate books and records.
2. Amyris failed to devise internal accounting controls to provide reasonable
assurance that relevant information was communicated to its accounting staff so that transactions,
including the estimation of royalty revenue could be recorded in accordance with U.S. generally
accepted accounting principles (“GAAP”).  Amyris also lacked sufficient resources within its
finance and accounting function to provide reasonable assurance that the company properly
applied GAAP to its royalty revenue transactions.
3. As a consequence of Amyris’s control insufficiencies, it overstated its royalty
revenues in the first two quarters of 2018, rendering the company’s financial statements materially
inaccurate and leading to the Company’s restatement of its quarterly revenue results for the first
three quarters of 2018.  As a result of this conduct, Amyris violated Sections 13(a), 13(b)(2)(A), and
13(b)(2)(B) of the Exchange Act and Rules 13a-11 and 13a-13 thereunder.
- [ev_9bed5d3d9aa3|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1365916/000117184319006372/f10ka_100119p.htm|restatement table] Long-term debt, net of current portion | 61,893 | (1,673 | ) | g | 60,220
- [ev_894ff9505446|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1365916/000117184319006372/f10ka_100119p.htm|restatement table] Loss upon extinguishment of debt | (1,521 | ) | – | (10,376 | ) | ak | (11,897 | )
- [ev_6bb26b602415|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1365916/000117184319006372/f10ka_100119p.htm|restatement table] Loss upon extinguishment of debt | (3,624 | ) | – | (10,376 | ) | ak | (14,000 | ) | (3,528 | ) | – | (10,376 | ) | ak | (13,904 | )
- [ev_7b251ae5a0b8|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1365916/000117184319006372/f10ka_100119p.htm|restatement table] Loss upon extinguishment of debt | 461 | – | – | 461 | (3,067 | ) | – | (10,376 | ) | ak | (13,443 | )
- [ev_1c9546f36fe6|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1365916/000117184319006372/f10ka_100119p.htm|restatement table] Research and development | 57,027 | (72 | ) | 607 | ae | 57,562
- [ev_fd484e1e1c4e|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1365916/000117184319006372/f10ka_100119p.htm|restatement table] Sales, general and administrative | 63,219 | 72 | 562 | af | 63,853
- [ev_9d91ed4c9fb5|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1365916/000117184319006372/f10ka_100119p.htm|restatement table] Research and development | 14,249 | (72 | ) | 1 | 14,178 | 29,027 | (72 | ) | 1 | 28,956
- [ev_fa9a5e61f53f|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1365916/000117184319006372/f10ka_100119p.htm|restatement table] Sales, general and administrative | 15,949 | 72 | 562 | af | 16,583 | 28,727 | 72 | 562 | af | 29,361
- [ev_166e207585d0|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1365916/000117184319006372/f10ka_100119p.htm|restatement table] Interest expense | (34,033 | ) | – | (3,048 | ) | ah | (37,081 | )
- [ev_84a9fad5c019|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1365916/000117184319006372/f10ka_100119p.htm|restatement table] (Loss) gain from change in fair value of derivative instruments | (1,742 | ) | – | (47,110 | ) | ai | (48,852 | )
- [ev_e5067c3bffa5|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1365916/000117184319006372/f10ka_100119p.htm|restatement table] Other income (expense), net | (955 | ) | – | (1 | ) | (956 | )
- [ev_8203bdddd745|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1365916/000117184319006372/f10ka_100119p.htm|restatement table] Interest expense | (12,184 | ) | – | (666 | ) | ah | (12,850 | )
- [ev_98b1414a9c6f|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1365916/000117184319006372/f10ka_100119p.htm|restatement table] Interest expense | (9,303 | ) | – | (670 | ) | ah | (9,973 | ) | (21,487 | ) | – | (1,336 | ) | ah | (22,823 | )

## ex_case_apexglob_aaer4199_t4 (task4) - Apex Global Brands Inc.
- automated flags: none
- proposed label: `['TAX_ASSETS_LIABILITIES:overstated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-K filed 2020-04-30 (0001564590-20-020246): adjusted accounts TAX_ASSETS_LIABILITIES:overstated; minor (<5% of total adjustment, not proposed): none.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This proceeding concerns material misstatements by Apex Global Brands Inc.2 (“Apex” or “the Company”) regarding its primary asset and only revenue source, trademarks held by the company. From at least January 2017 to April 2018 Apex materially overstated its financial statement by failing to timely recognize impairments of its trademarks. During the time of overstatement, Apex’s trademarks provided the company’s sole source of revenue of approximately $29 million to $35 million. By January 2017, three of Apex’s trademarks were impaired, but impairment charges were not recognized until February 3, 2018 when it impaired these three trademarks for a total of $34.5 million. 2. Apex’s misstatements were due to inappropriate quarterly and annual impairment assessment of the trademarks, while the Company was experiencing a series of significant setbacks in its business and industry environment, licensing business, and market valuation. Apex performed only limited qualitative impairment assessments that failed to appropriately take into account negative information indicating that the trademarks were more likely than not impaired. Such an indication would have required a quantitative assessment of value, which Apex did not perform. Apex was also aware as early as August 2016 that the values of certain of Apex’s trademarks were more likely than not materially lower than the carrying values on the Company’s books. 3. In Apex’s fiscal year 2017 annual report and three subsequent quarterly reports, the Company misreported to investors, including in an offering, significantly inflated values for its trademarks. This information was material. Investors would reasonably expect to know if a company’s major asset and revenue source was materially impaired. As a result, Apex violated the antifraud Sections 17(a)(2) and 17(a)(3) of the Securities Act. In addition, Apex violated the reporting, internal accounting controls and books and records provisions of the Exchange Act.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_apexglob_aaer4199_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2020/33-10907.pdf|page 2] 1. This proceeding concerns material misstatements by Apex Global Brands Inc.2
(“Apex” or “the Company”) regarding its primary asset and only revenue source, trademarks
held by the company.  From at least January 2017 to April 2018 Apex materially overstated its
financial statement by failing to timely recognize impairments of its trademarks. During the time
of overstatement, Apex’s trademarks provided the company’s sole source of revenue of
approximately $29 million to $35 million. By January 2017, three of Apex’s trademarks were
impaired, but impairment charges were not recognized until February 3, 2018 when it impaired
these three trademarks for a total of $34.5 million.

2. Apex’s misstatements were due to inappropriate quarterly and annual impairment
assessment of the trademarks, while the Company was experiencing a series of significant
setbacks in its business and industry environment, licensing business, and market valuation.
Apex performed only limited qualitative impairment assessments that failed to appropriately take
into account negative information indicating that the trademarks were more likely than not
impaired.  Such an indication would have required a quantitative assessment of value, which
Apex did not perform.  Apex was also aware as early as August 2016 that the values of certain of
Apex’s trademarks were more likely than not materially lower than the carrying values on the
Company’s books.

3. In Apex’s fiscal year 2017 annual report and three subsequent quarterly reports, the
Company misreported to investors, including in an offering, significantly inflated values for its
trademarks.  This information was material.  Investors would reasonably expect to know if a
company’s major asset and revenue source was materially impaired.  As a result, Apex violated the
antifraud Sections 17(a)(2) and 17(a)(3) of the Securities Act.  In addition, Apex violated the
reporting, internal accounting controls and books and records provisions of the Exchange Act.
- [ev_6547166db24a|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/844161/000156459020020246/apex-10k_20200201.htm|restatement table] Deferred income taxes | $ | 12,055 | $ | 11,268

## ex_case_baxterin_aaer4283_t4 (task4) - BAXTER INTERNATIONAL INC
- automated flags: none
- proposed label: `['ACCRUED_LIABILITIES_RESERVES:overstated', 'COST_OF_REVENUE:understated', 'GOODWILL_INTANGIBLES:understated', 'OPERATING_EXPENSES:understated', 'PREPAID_AND_OTHER_ASSETS:overstated', 'PROPERTY_EQUIPMENT:overstated', 'RECEIVABLES:understated', 'REVENUE:overstated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-K filed 2020-03-17 (0001628280-20-003693): adjusted accounts ACCRUED_LIABILITIES_RESERVES:overstated, COST_OF_REVENUE:understated, GOODWILL_INTANGIBLES:understated, OPERATING_EXPENSES:understated, PREPAID_AND_OTHER_ASSETS:overstated, PROPERTY_EQUIPMENT:overstated, RECEIVABLES:understated, REVENUE:overstated; minor (<5% of total adjustment, not proposed): INCOME_TAX_EXPENSE:overstated, INVENTORY:overstated, DEBT_AND_OTHER_LIABILITIES:understated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. Baxter is a publicly-traded, U.S.-based healthcare product company that generates the majority of its revenue outside of the U.S. Baxter reports its consolidated financial results in U.S. dollars, although many of its subsidiaries have a different functional currency as they manufacture and sell products globally and transact in foreign currencies. The values of these foreign currencies relative to the U.S. dollar fluctuate frequently. 2. From at least 1995 through July 2019, the foreign exchange rate convention (“FX Convention”) Baxter used to record foreign currency transactions recognized by subsidiaries in their functional currencies and to uniformly translate the results of subsidiaries with foreign functional currencies into U.S. dollars was not in accordance with U.S. generally accepted accounting principles (“GAAP”). 3. Beginning in at least 2009 and continuing through July 2019, Baxter improperly leveraged its FX Convention by engaging in intra-company transactions for the purpose of generating foreign exchange accounting gains or avoiding foreign exchange accounting losses (the “FX Transactions”). These FX Transactions had the effect of materially misstating Baxter’s net income as reported in its public filings. 4. In October 2019, Baxter announced that it was conducting an internal investigation concerning the FX Transactions. In March 2020, Baxter restated its financial statements, which reduced its previously reported net income for 2017 through June 30, 2019 and retained earnings as of January 1, 2017 by $582 million, collectively. Of this amount, $517 million was related to foreign exchange gains and losses dating back to 2010, which was in part attributable to FX Transactions. 5. Based on this conduct, and as described in further detail below, Baxter violated Sections 17(a)(2) and 17(a)(3) of the Securities Act and Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 13a-1, 13a-11 and 13a-13 thereunder.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_baxterin_aaer4283_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2022/33-11032.pdf|page 2] 1. Baxter is a publicly-traded, U.S.-based healthcare product company that generates
the majority of its revenue outside of the U.S.  Baxter reports its consolidated financial results in
U.S. dollars, although many of its subsidiaries have a different functional currency as they
manufacture and sell products globally and transact in foreign currencies.  The values of these
foreign currencies relative to the U.S. dollar fluctuate frequently.
2. From at least 1995 through July 2019, the foreign exchange rate convention (“FX
Convention”) Baxter used to record foreign currency transactions recognized by subsidiaries in their
functional currencies and to uniformly translate the results of subsidiaries with foreign functional
currencies into U.S. dollars was not in accordance with U.S. generally accepted accounting
principles (“GAAP”).
3. Beginning in at least 2009 and continuing through July 2019, Baxter improperly
leveraged its FX Convention by engaging in intra-company transactions for the purpose of
generating foreign exchange accounting gains or avoiding foreign exchange accounting losses (the
“FX Transactions”).  These FX Transactions had the effect of materially misstating Baxter’s net
income as reported in its public filings.
4. In October 2019, Baxter announced that it was conducting an internal investigation
concerning the FX Transactions.  In March 2020, Baxter restated its financial statements, which
reduced its previously reported net income for 2017 through June 30, 2019 and retained earnings as
of January 1, 2017 by $582 million, collectively.  Of this amount, $517 million was related to
foreign exchange gains and losses dating back to 2010, which was in part attributable to FX
Transactions.
5. Based on this conduct, and as described in further detail below, Baxter violated
Sections 17(a)(2) and 17(a)(3) of the Securities Act and Sections 13(a), 13(b)(2)(A), and
13(b)(2)(B) of the Exchange Act and Rules 13a-1, 13a-11 and 13a-13 thereunder.
- [ev_9abbb44eb260|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Accounts payable and accrued liabilities | 2,832 | ( 22 ) | (b)(e)(g) | 2,810
- [ev_c4d8306da6e5|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Other non-current liabilities | 1,516 | 43 | (a)(c)(e)(g) | 1,559
- [ev_a130f3d259b4|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Accounts payable and accrued liabilities | 2,593 | ( 40 ) | (b)(e)(g) | 2,553
- [ev_798091a297e2|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Other non-current liabilities | 1,464 | 26 | (a)(c)(e)(g) | 1,490
- [ev_57796ecbfae4|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Accounts payable and accrued liabilities | 2,529 | ( 51 ) | (e)(g) | 2,478
- [ev_622996f5f2aa|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Cost of sales | 6,346 | ( 6 ) | (c)(e) | 6,340
- [ev_53849cf59688|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Cost of sales | 6,091 | 19 | (c)(e) | 6,110
- [ev_a8b0e68bb52d|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Cost of sales | 3,233 | 6 | (c)(e) | 3,239
- [ev_9db251580537|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Cost of sales | 1,552 | 6 | (c)(e) | 1,558
- [ev_249351c7ca56|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Cost of sales | 1,649 | 1 | (c)(e) | 1,650
- [ev_12369376abf8|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Goodwill | 2,958 | 44 | (e) | 3,002
- [ev_b53d9da06dd5|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Other intangible assets, net | 1,398 | 12 | (e)(g) | 1,410
- [ev_48c0c759133f|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Goodwill | 2,938 | ( 1 ) | (e) | 2,937
- [ev_4a89e8819621|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Other intangible assets, net | 1,364 | ( 1 ) | (g) | 1,363
- [ev_ab45f12ee259|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Goodwill | 2,930 | ( 1 ) | (e) | 2,929
- [ev_fb2f780b386e|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Selling, general and administrative expenses | 2,617 | 3 | (e)(f) | 2,620
- [ev_3798c8a79c95|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Research and development expenses | 655 | ( 1 ) | (e) | 654
- [ev_73d0ff87f2a8|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Selling, general and administrative expenses | 2,566 | 61 | (e)(f) | 2,627
- [ev_969b3539fb03|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Research and development expenses | 613 | 2 | (e) | 615
- [ev_4826b8dee5ad|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Selling, general and administrative expenses | 642 | ( 1 ) | (e) | 641
- [ev_3f8fc1b46b2a|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Prepaid expenses and other current assets | 622 | ( 8 ) | (b)(e)(g) | 614
- [ev_6fa9f8144934|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Other non-current assets | 824 | ( 5 ) | (a)(c)(e)(g) | 819
- [ev_0d26a66b105e|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Prepaid expenses and other current assets | 651 | ( 9 ) | (b)(e)(g) | 642
- [ev_f46009a1bda9|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Other non-current assets | 895 | ( 1 ) | (a)(c)(e)(g) | 894
- [ev_138addcbc40a|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Prepaid expenses and other current assets | 626 | ( 12 ) | (b)(e)(g) | 614
- [ev_60a9c30cd6b1|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Property, plant and equipment, net | 4,542 | ( 12 ) | (c)(e) | 4,530
- [ev_a5359f460803|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Property, plant and equipment, net | 4,541 | ( 56 ) | (c)(e) | 4,485
- [ev_a810d81fc9e3|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Property, plant and equipment, net | 4,539 | ( 63 ) | (c)(e) | 4,476
- [ev_c3e3e6a7473c|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Property, plant and equipment, net | 4,520 | ( 44 ) | (c)(e) | 4,476
- [ev_3a0572c0a532|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Property, plant and equipment, net | 4,531 | ( 45 ) | (c) | 4,486
- [ev_79bebf07a56e|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Accounts receivable, net | 1,812 | 28 | (e)(g) | 1,840
- [ev_8b26b8c786be|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Accounts receivable, net | 1,885 | 12 | (e)(g) | 1,897
- [ev_80f50e9c9ae0|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Accounts receivable, net | 1,802 | ( 1 ) | (e)(g) | 1,801
- [ev_c73bc57fc2e7|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Accounts receivable, net | 1,826 | 11 | (e)(g) | 1,837
- [ev_248d191d8496|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Accounts receivable, net | 1,783 | 6 | (g) | 1,789
- [ev_62f67b8ebeaa|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Net sales | $ | 11,127 | $ | ( 28 ) | (e) | $ | 11,099
- [ev_afd1b166f01b|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Net sales | $ | 10,561 | $ | 23 | (e) | $ | 10,584
- [ev_09730c39de04|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Net sales | $ | 2,840 | $ | ( 6 ) | (e) | $ | 2,834
- [ev_3675bc99bee6|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Net sales | $ | 2,632 | $ | 6 | (e) | $ | 2,638
- [ev_ad61dd2404bd|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/10456/000162828020003693/bax-20191231.htm|restatement table] Net sales | $ | 2,841 | $ | ( 8 ) | (e) | $ | 2,833

## ex_case_borgwarn_aaer4164_t4 (task4) - BORGWARNER INC
- automated flags: none
- proposed label: `['INCOME_TAX_EXPENSE:understated', 'OTHER_INCOME_EXPENSE:overstated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-K/A filed 2018-09-28 (0000908255-18-000056): adjusted accounts INCOME_TAX_EXPENSE:understated, OTHER_INCOME_EXPENSE:overstated; minor (<5% of total adjustment, not proposed): none.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. From 2012 until the fourth quarter of 2016, BorgWarner failed to estimate its “incurred but not reported” or “IBNR” liability for future asbestos claims. As a result, BorgWarner’s financial statements were materially misstated. Although the Company recorded liabilities for filed asbestos-related claims and noted that future claims were probable, prior to 2016, BorgWarner concluded that it could not reasonably estimate its IBNR liability for future asbestos claims. BorgWarner came to this conclusion without conducting sufficient analysis, including any substantive quantitative inquiry, despite possessing nearly 40 years of historical raw claims data. Rather, the Company’s assessment was based on untested qualitative assumptions not relevant to calculating an estimate. As reported in its 2017 Form 10-K/A, filed in 2018, BorgWarner could have estimated its IBNR asbestos liability as early as 2012. 2. In the fourth quarter of 2016, BorgWarner recorded a pre-tax $703.6 million charge for the IBNR liability and identified the charge as being the result of a change in estimate. Thereafter, the Company concluded that the charge was the result of an error and filed a restatement in 2018 to reflect its IBNR liabilities in appropriate prior periods dating back to 2012. The restated numbers were material to the Company’s financial statements and impacted, among other items, the amounts accrued for asbestos-related liabilities and pre-tax earnings. BorgWarner reported that its failure to record the IBNR estimate was due to a material weakness in the Company’s internal controls over financial reporting. 3. As a result of the conduct described in this Order, BorgWarner violated Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 13a-1, 13a-11, and 13a-13 thereunder.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_borgwarn_aaer4164_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2020/34-89677.pdf|page 2] 1. From 2012 until the fourth quarter of 2016, BorgWarner failed to estimate its
“incurred but not reported” or “IBNR” liability for future asbestos claims.  As a result,
BorgWarner’s financial statements were materially misstated.  Although the Company recorded
liabilities for filed asbestos-related claims and noted that future claims were probable, prior to
2016, BorgWarner concluded that it could not reasonably estimate its IBNR liability for future
asbestos claims.  BorgWarner came to this conclusion without conducting sufficient analysis,
including any substantive quantitative inquiry, despite possessing nearly 40 years of historical raw
claims data.  Rather, the Company’s assessment was based on untested qualitative assumptions not
relevant to calculating an estimate.  As reported in its 2017 Form 10-K/A, filed in 2018,
BorgWarner could have estimated its IBNR asbestos liability as early as 2012.
2. In the fourth quarter of 2016, BorgWarner recorded a pre-tax $703.6 million charge
for the IBNR liability and identified the charge as being the result of a change in estimate.
Thereafter, the Company concluded that the charge was the result of an error and filed a
restatement in 2018 to reflect its IBNR liabilities in appropriate prior periods dating back to 2012.
The restated numbers were material to the Company’s financial statements and impacted, among
other items, the amounts accrued for asbestos-related liabilities and pre-tax earnings.  BorgWarner
reported that its failure to record the IBNR estimate was due to a material weakness in the
Company’s internal controls over financial reporting.
3. As a result of the conduct described in this Order, BorgWarner violated Sections
13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 13a-1, 13a-11, and 13a-13
thereunder.
- [ev_d2f5100deed8|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/908255/000090825518000056/a10ka12312017.htm|restatement table] Provision for income taxes | 30.3 | 275.7 | 306.0 | 280.4 | (18.9 | ) | 261.5
- [ev_386d6d0cf035|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/908255/000090825518000056/a10ka12312017.htm|restatement table] Other expense, net | 889.7 | (752.2 | ) | 137.5 | 101.4 | 51.4 | 152.8

## ex_case_brixmorp_aaer4061_t4 (task4) - Brixmor Property Group Inc.
- automated flags: none
- proposed label: `[]` (UNREVIEWED draft)
- proposed explanation: No restatement table in the corrective filings searched; human-reviewed Task 3 gold is NARRATIVE_DISTORTION (no booked account).
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. These proceedings arise from Brixmor’s violations of the antifraud and books and records provisions of the Exchange Act. Brixmor is a publicly-traded real estate investment trust (“REIT”) that is one of the nation’s largest owners and operators of open-air shopping centers. Between the third quarter of 2013 and the third quarter of 2015 (the “Relevant Period”), Brixmor, acting through its then senior executives, manipulated and falsely reported its “Same Property Net Operating Income Growth Rate,” or “SP NOI Growth Rate,” a non-GAAP measure relied on by investors and analysts to assess Brixmor’s financial performance. During the Relevant Period, Brixmor materially misstated its SP NOI Growth Rate in all but one of its quarterly filings (Forms 10-Q), each of its two annual filings (Forms 10-K), and its related Forms 8-K.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_brixmorp_aaer4061_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2019/34-86538.pdf|page 2] 1. These proceedings arise from Brixmor’s violations of the antifraud and books and
records provisions of the Exchange Act.  Brixmor is a publicly-traded real estate investment trust
(“REIT”) that is one of the nation’s largest owners and operators of open-air shopping centers.
Between the third quarter of 2013 and the third quarter of 2015 (the “Relevant Period”),
Brixmor, acting through its then senior executives, manipulated and falsely reported its “Same
Property Net Operating Income Growth Rate,” or “SP NOI Growth Rate,” a non-GAAP measure
relied on by investors and analysts to assess Brixmor’s financial performance.  During the
Relevant Period, Brixmor materially misstated its SP NOI Growth Rate in all but one of its
quarterly filings (Forms 10-Q), each of its two annual filings (Forms 10-K), and its related Forms
8-K.

## ex_case_chinamed_aaer3479_t4 (task4) - China MediaExpress Holdings, Inc.
- automated flags: none
- proposed label: `[]` (UNREVIEWED draft)
- proposed explanation: No restatement table in the corrective filings searched; UNREVIEWED Task 3 draft label is NARRATIVE_DISTORTION (no booked account).
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
The Securities and Exchange Commission today charged a China-based company and the CEO with fraudulently misleading investors about its financial condition by touting cash balances that were millions of dollars higher than actual amounts. The case is the latest from the SEC's Cross-Border Working Group that focuses on companies with substantial foreign operations that are publicly traded in the U.S. The Working Group has enabled the SEC to file fraud cases against more than 65 foreign issuers or executives and deregister the securities of more than 50 companies. The SEC alleges that China MediaExpress, which purports to operate a television advertising network on inter-city and airport express buses in the People's Republic of China, began falsely reporting significant increases in its business operations, financial condition, and profits almost immediately upon becoming a publicly-traded company through a reverse merger. In addition to grossly overstating its cash balances, China MediaExpress also falsely stated in public filings and press releases that two multi-national corporations were its advertising clients when, in fact, they were not. The company's chairman and CEO Zheng Cheng signed the public filings and attested to their accuracy. After suspicions of fraud were raised by the company's external auditor and an internal investigation ensued, Zheng attempted to pay off a senior accountant assigned to the case. According to the SEC's complaint filed in Washington D.C., China MediaExpress became a publicly-traded company in October 2009 and began materially overstating its cash balances in press releases and SEC filings. For example, its 2009 annual report filed on March 31, 2010, reported $57 million in cash on hand when it actually had a cash balance of merely $141,000. Later that year on November 9, 2010, China MediaExpress issued a press release boasting a cash balance of $170 million at the end of the third quarter of its fiscal year. The actual cash balance was just $10 million. According to the SEC's complaint, after China Media materially misrepresented its financial condition, its stock price tripled to more than $20 per share. At the same time, China Media received $53 million from a hedge fund pursuant to a sale of the company's preferred and common stock to that fund. Zheng was financially incentivized to misrepresent China MediaExpress' financial condition, as he had agreements to receive stock if the company met certain net income targets. For instance, when China Media met net income targets for fiscal year 2009, Zheng personally received 600,000 shares of China MediaExpress stock that were worth approximately $6 million at the time.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_chinamed_aaer3479_t3_0|input_source|verified_exact|https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22731|] The Securities and Exchange Commission today charged a China-based company and the CEO with fraudulently misleading investors about its financial condition by touting cash balances that were millions of dollars higher than actual amounts. The case is the latest from the SEC's Cross-Border Working Group that focuses on companies with substantial foreign operations that are publicly traded in the U.S. The Working Group has enabled the SEC to file fraud cases against more than 65 foreign issuers or executives and deregister the securities of more than 50 companies.

The SEC alleges that China MediaExpress, which purports to operate a television advertising network on inter-city and airport express buses in the People's Republic of China, began falsely reporting significant increases in its business operations, financial condition, and profits almost immediately upon becoming a publicly-traded company through a reverse merger. In addition to grossly overstating its cash balances, China MediaExpress also falsely stated in public filings and press releases that two multi-national corporations were its advertising clients when, in fact, they were not. The company's chairman and CEO Zheng Cheng signed the public filings and attested to their accuracy. After suspicions of fraud were raised by the company's external auditor and an internal investigation ensued, Zheng attempted to pay off a senior accountant assigned to the case.

According to the SEC's complaint filed in Washington D.C., China MediaExpress became a publicly-traded company in October 2009 and began materially overstating its cash balances in press releases and SEC filings. For example, its 2009 annual report filed on March 31, 2010, reported $57 million in cash on hand when it actually had a cash balance of merely $141,000. Later that year on November 9, 2010, China MediaExpress issued a press release boasting a cash balance of $170 million at the end of the third quarter of its fiscal year. The actual cash balance was just $10 million.

According to the SEC's complaint, after China Media materially misrepresented its financial condition, its stock price tripled to more than $20 per share. At the same time, China Media received $53 million from a hedge fund pursuant to a sale of the company's preferred and common stock to that fund. Zheng was financially incentivized to misrepresent China MediaExpress' financial condition, as he had agreements to receive stock if the company met certain net income targets. For instance, when China Media met net income targets for fiscal year 2009, Zheng personally received 600,000 shares of China MediaExpress stock that were worth approximately $6 million at the time.

## ex_case_chinanat_aaer3463_t4 (task4) - China Natural Gas, Inc.
- automated flags: none
- proposed label: `[]` (UNREVIEWED draft)
- proposed explanation: No restatement table in the corrective filings searched; UNREVIEWED Task 3 draft label is NARRATIVE_DISTORTION (no booked account).
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
The Securities and Exchange Commission today announced that on June 5, 2013, the U.S. District Court for the Southern District of New York entered settled final judgments as to defendants China-based China Natural Gas Inc. and its chairman and former CEO Qinan Ji. The defendants have agreed to pay penalties to settle fraud charges the SEC brought against them last year for secretly loaning company funds to benefit Ji's son and nephew while failing to disclose the true nature of the loans. As alleged in the SEC's complaint filed on May 14, 2012, China Natural Gas failed to disclose in 2010 the related-party nature of two loans totaling $14.3 million, which were made to benefit a real estate company that was 90 percent owned by Ji's son and 10 percent owned by Ji's nephew. Ji approved both loans without obtaining prior authorization from the board or informing the CFO, and he repeatedly lied to the board, the auditors, investors, and the company's internal investigators to conceal the related-party nature of the loans. The SEC also alleged that in the fourth quarter of 2008, China Natural Gas paid $19.6 million to acquire a natural gas company, but did not timely and properly report the transaction in its SEC filings. To settle the SEC's charges, China Natural Gas agreed to pay a penalty of $815,000, and Ji agreed to pay a penalty of $100,000. Ji also agreed to reimburse China Natural Gas his trading profit of $77,479. China Natural Gas consented to the entry of a final judgment enjoining it from violating Section 17(a)(2) of the Securities Act of 1933, Sections 13(a), 13(b)(2)(A), 13(b)(2)(B) and 14(a) of the Securities Exchange Act of 1934 and Exchange Act Rules 12b-20, 13a-1, 13a-11, 13a-13 and 14a-9. Ji consented to the entry of a final judgment enjoining him from violating Section 17(a) of the Securities Act, Sections 10(b), 13(b)(5) and 14(a) of the Exchange Act and Exchange Act Rules 10b-5, 13a-14, 13b2-1, 13b2-2 and 14a-9, and Section 304 of the Sarbanes-Oxley Act of 2002, and from aiding and abetting violations of Sections 13(a), 13(b)(2)(A) and 13(b)(2)(B) of the Exchange Act and Exchange Act Rules 12b-20, 13a-1, 13a-11 and 13a-13, barring him from serving as an officer or director of a public company for 10 years. For more information, see Litigation Release No. 22368 (May 14, 2012); End text Complaint <p><img src="/images/arrowright_dkblue.gif" width=10 height=9 alt="" border="0"> <a href="/litigation/complaints/xxxx/compxxxxx.pdf">SEC Complaint</a></p> Return to top SEC homepage About the SEC Budget & Performance Careers Commission Votes Contact Contracts Transparency Accessibility & Disability Super Intelligence FOIA Inspector General No FEAR Act Data Ombuds SEC Excess Personal Property Guidance Websites Investor.gov Related Sites USA.gov Site Information Plain Writing Privacy & Security Site Map Stay connected. Sign up for email updates. Your email address Sign Up X Facebook Instagram RSS
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_chinanat_aaer3463_t3_0|input_source|verified_exact|https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22719|] The Securities and Exchange Commission today announced that on June 5, 2013, the U.S. District Court for the Southern District of New York entered settled final judgments as to defendants China-based China Natural Gas Inc. and its chairman and former CEO Qinan Ji. The defendants have agreed to pay penalties to settle fraud charges the SEC brought against them last year for secretly loaning company funds to benefit Ji's son and nephew while failing to disclose the true nature of the loans.

As alleged in the SEC's complaint filed on May 14, 2012, China Natural Gas failed to disclose in 2010 the related-party nature of two loans totaling $14.3 million, which were made to benefit a real estate company that was 90 percent owned by Ji's son and 10 percent owned by Ji's nephew. Ji approved both loans without obtaining prior authorization from the board or informing the CFO, and he repeatedly lied to the board, the auditors, investors, and the company's internal investigators to conceal the related-party nature of the loans. The SEC also alleged that in the fourth quarter of 2008, China Natural Gas paid $19.6 million to acquire a natural gas company, but did not timely and properly report the transaction in its SEC filings.

To settle the SEC's charges, China Natural Gas agreed to pay a penalty of $815,000, and Ji agreed to pay a penalty of $100,000. Ji also agreed to reimburse China Natural Gas his trading profit of $77,479. China Natural Gas consented to the entry of a final judgment enjoining it from violating Section 17(a)(2) of the Securities Act of 1933, Sections 13(a), 13(b)(2)(A), 13(b)(2)(B) and 14(a) of the Securities Exchange Act of 1934 and Exchange Act Rules 12b-20, 13a-1, 13a-11, 13a-13 and 14a-9. Ji consented to the entry of a final judgment enjoining him from violating Section 17(a) of the Securities Act, Sections 10(b), 13(b)(5) and 14(a) of the Exchange Act and Exchange Act Rules 10b-5, 13a-14, 13b2-1, 13b2-2 and 14a-9, and Section 304 of the Sarbanes-Oxley Act of 2002, and from aiding and abetting violations of Sections 13(a), 13(b)(2)(A) and 13(b)(2)(B) of the Exchange Act and Exchange Act Rules 12b-20, 13a-1, 13a-11 and 13a-13, barring him from serving as an officer or director of a public company for 10 years.

For more information, see Litigation Release No. 22368 (May 14, 2012);

End text
Complaint
<p><img src="/images/arrowright_dkblue.gif" width=10 height=9 alt="" border="0">
<a href="/litigation/complaints/xxxx/compxxxxx.pdf">SEC Complaint</a></p>

Return to top

SEC homepage

About the SEC

Budget & Performance

Careers

Commission Votes

Contact

Contracts

Transparency

Accessibility & Disability

Super Intelligence

FOIA

Inspector General

No FEAR Act Data

Ombuds

SEC Excess Personal Property Guidance

Websites

Investor.gov

Related Sites

USA.gov

Site Information

Plain Writing

Privacy & Security

Site Map

Stay connected. Sign up for email updates.

Your email address

Sign Up

X

Facebook

Instagram

RSS

## ex_case_chsinc_aaer4330_t4 (task4) - CHS INC
- automated flags: none
- proposed label: `['COST_OF_REVENUE:overstated', 'OTHER_INCOME_EXPENSE:understated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-K filed 2016-11-03 (0000823277-16-000065): adjusted accounts COST_OF_REVENUE:overstated, OTHER_INCOME_EXPENSE:understated; minor (<5% of total adjustment, not proposed): none.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This matter concerns violations of the reporting, books and records, and internal accounting controls provisions of the Exchange Act by CHS. As part of its business, the company enters into contracts with railroads to transport commodities throughout North America. From at least 2014 through 2018, a CHS employee manipulated the quantities and values of these rail freight contracts. He was able to do this because of CHS’s insufficient internal accounting controls. For example, CHS allowed the employee to both execute trades and determine their valuations. As a result of the employee’s misconduct, CHS filed materially false financial statements with the Commission on Forms 10-K, 10-Q, and 8-K. CHS later restated its net income for its fiscal years 2014 through 2018.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_chsinc_aaer4330_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2022/34-95663.pdf|page 2] 1. This matter concerns violations of the reporting, books and records, and internal
accounting controls provisions of the Exchange Act by CHS. As part of its business, the company
enters into contracts with railroads to transport commodities throughout North America. From at
least 2014 through 2018, a CHS employee manipulated the quantities and values of these rail
freight contracts. He was able to do this because of CHS’s insufficient internal accounting controls.
For example, CHS allowed the employee to both execute trades and determine their valuations. As
a result of the employee’s misconduct, CHS filed materially false financial statements with the
Commission on Forms 10-K, 10-Q, and 8-K. CHS later restated its net income for its fiscal years
2014 through 2018.
- [ev_7d29ef0b3bd3|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/823277/000082327716000065/chscp10k83116.htm|restatement table] Cost of goods sold | $ | 41,016,798 | $ | (5,311 | ) | $ | 41,011,487
- [ev_89c6a5cba9b5|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/823277/000082327716000065/chscp10k83116.htm|restatement table] Interest expense, net | 134,942 | 5,311 | 140,253

## ex_case_cmp_aaer4340_t4 (task4) - Compass Minerals International, Inc.
- automated flags: none
- proposed label: `['ACCRUED_LIABILITIES_RESERVES:understated', 'INVENTORY:understated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-Q/A filed 2021-09-03 (0001227654-21-000220): adjusted accounts ACCRUED_LIABILITIES_RESERVES:understated, INVENTORY:understated; minor (<5% of total adjustment, not proposed): INCOME_TAX_EXPENSE:understated, TAX_ASSETS_LIABILITIES:overstated, REVENUE:overstated, OPERATING_EXPENSES:understated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
This case involves various disclosure violations by Compass Minerals. From 2017 to 2018, Compass made repeated misrepresentations about its plans to reduce costs and about the production levels at its Goderich salt mine. [...] In 2017, Compass told investors this upgrade was “progressing on plan” and that it would generate $30 million in annual savings for the company beginning in 2018—equivalent to about a 17% increase in the company’s operating income. These statements were materially misleading. [...] In early 2018, Compass told investors the upgrade had already saved the company $5 million in 2017. This was not true. While the upgrade had reduced certain expenses by about $1 million, overall in 2017, the upgrade had instead increased costs that year.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_cmp_aaer4340_cmp_a|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf|page 2] This case involves various disclosure violations by Compass Minerals. From 2017 to 2018, Compass made repeated misrepresentations about its plans to reduce costs and about the production levels at its Goderich salt mine.
- [ev_case_cmp_aaer4340_cmp_b|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf|page 2] In 2017, Compass told investors this upgrade was “progressing on plan” and that it would generate $30 million in annual savings for the company beginning in 2018—equivalent to about a 17% increase in the company’s operating income. These statements were materially misleading.
- [ev_case_cmp_aaer4340_cmp_c|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf|page 2] In early 2018, Compass told investors the upgrade had already saved the company $5 million in 2017. This was not true. While the upgrade had reduced certain expenses by about $1 million, overall in 2017, the upgrade had instead increased costs that year.
- [ev_37f6ed8fce70|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1227654/000122765421000220/cmp-20210331.htm|restatement table] Other noncurrent liabilities (c) | 143.5 | 153.9
- [ev_c582732a58fd|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1227654/000122765421000220/cmp-20210331.htm|restatement table] Other noncurrent liabilities (c) | 143.9 | 154.0
- [ev_7b3e0325487b|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1227654/000122765421000220/cmp-20210331.htm|restatement table] Inventories (a) | 219.9 | 231.7
- [ev_59e2aaab61e1|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1227654/000122765421000220/cmp-20210331.htm|restatement table] Inventories (a) | 299.9 | 298.7

## ex_case_codiagno_aaer4428_t4 (task4) - Co-Diagnostics, Inc.
- automated flags: none
- proposed label: `['COST_OF_REVENUE:overstated', 'PREPAID_AND_OTHER_ASSETS:understated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-Q/A filed 2020-11-03 (0001493152-20-020357): adjusted accounts COST_OF_REVENUE:overstated, PREPAID_AND_OTHER_ASSETS:understated; minor (<5% of total adjustment, not proposed): none.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. These proceedings concern Co-Diagnostics’s issuance of misleading press releases on February 6 and 10, 2020 concerning a screening test it had developed to detect the novel coronavirus, later named COVID-19 by the World Health Organization. Specifically, the press releases misleadingly suggested that the test could be used by consumers to detect COVID-19, when in fact, at that time, the test was intended for Research Use Only (“RUO”), which meant it could not be sold for clinical diagnostic purposes. 2. Co-Diagnostics offered and sold securities to investors after it issued the February 6 and 10, 2020 press releases. 3. In addition, Co-Diagnostics failed to disclose related party transactions involving the family members of the company’s Chief Executive Officer (“CEO”) and then-Chief Financial Officer (“CFO”), Secretary, and General Counsel in its annual reports for the fiscal years ended December 31, 2018, 2019, and 2020 and in its definitive proxy statements filed in 2019, 2020, and 2021. Co-Diagnostics also failed to keep accurate books and records and failed to have disclosure controls and procedures designed to ensure the company disclosed related party transactions as required. 4. Based on this conduct, and as described in further detail below, Co-Diagnostics violated Sections 17(a)(2) and 17(a)(3) of the Securities Act and Sections 13(a), 13(b)(2)(A), and 14(a) of the Exchange Act, and Rules 12b-20, 13a-1, 13a-15(a) and 14a-3 thereunder. Negligence is sufficient to establish a violation of Sections 17(a)(2) and 17(a)(3) of the Securities Act. Aaron v. SEC, 446 U.S. 680, 696-97 (1980). RESPONDENT 5. Co-Diagnostics, a Utah company with its principal executive offices in Salt Lake City, Utah, develops, manufactures, and sells reagents used for diagnostic tests, as well as polymerase chain reaction (“PCR”) test kits used for diagnostic and research purposes. Co-Diagnostics’s common stock is registered under Section 12(b) of the Exchange Act and trades on the Nasdaq under the ticker “CODX.” OTHER RELEVANT INDIVIDUALS 6. Dwight H. Egan (“Egan”)
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_codiagno_aaer4428_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2023/33-11209.pdf|page 2] 1. These proceedings concern Co-Diagnostics’s issuance of misleading press releases
on February 6 and 10, 2020 concerning a screening test it had developed to detect the novel
coronavirus, later named COVID-19 by the World Health Organization.  Specifically, the press
releases misleadingly suggested that the test could be used by consumers to detect COVID-19,
when in fact, at that time, the test was intended for Research Use Only (“RUO”), which meant it
could not be sold for clinical diagnostic purposes.
2. Co-Diagnostics offered and sold securities to investors after it issued the February 6
and 10, 2020 press releases.
3. In addition, Co-Diagnostics failed to disclose related party transactions involving
the family members of the company’s Chief Executive Officer (“CEO”) and then-Chief Financial
Officer (“CFO”), Secretary, and General Counsel in its annual reports for the fiscal years ended
December 31, 2018, 2019, and 2020 and in its definitive proxy statements filed in 2019, 2020, and
2021.  Co-Diagnostics also failed to keep accurate books and records and failed to have disclosure
controls and procedures designed to ensure the company disclosed related party transactions as
required.
4. Based on this conduct, and as described in further detail below, Co-Diagnostics
violated Sections 17(a)(2) and 17(a)(3) of the Securities Act and Sections 13(a), 13(b)(2)(A), and
14(a) of the Exchange Act, and Rules 12b-20, 13a-1, 13a-15(a) and 14a-3 thereunder.  Negligence
is sufficient to establish a violation of Sections 17(a)(2) and 17(a)(3) of the Securities Act.  Aaron
v. SEC, 446 U.S. 680, 696-97 (1980).
RESPONDENT
5. Co-Diagnostics, a Utah company with its principal executive offices in Salt Lake
City, Utah, develops, manufactures, and sells reagents used for diagnostic tests, as well as
polymerase chain reaction (“PCR”) test kits used for diagnostic and research purposes.
Co-Diagnostics’s common stock is registered under Section 12(b) of the Exchange Act and trades
on the Nasdaq under the ticker “CODX.”
OTHER RELEVANT INDIVIDUALS
6. Dwight H. Egan (“Egan”)
- [ev_2014de7e52a9|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1692415/000149315220020357/form10-qa.htm|restatement table] Cost of revenue | 8,826,414 | (2,369,369 | ) | 6,457,045
- [ev_8370d58a917c|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1692415/000149315220020357/form10-qa.htm|restatement table] Prepaid expenses | 521,180 | 2,369,369 | 2,890,549

## ex_case_comscore_aaer4091_t4 (task4) - COMSCORE, INC.
- automated flags: none
- proposed label: `['REVENUE:overstated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-K filed 2018-03-23 (0001158172-18-000050): adjusted accounts REVENUE:overstated; minor (<5% of total adjustment, not proposed): INCOME_TAX_EXPENSE:overstated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This matter concerns a financial accounting and disclosure fraud committed by Comscore, a publicly-traded data services and measurement company, principally through the conduct of its former Chief Executive Officer, Serge Matta (“Matta”). From February 2014 through February 2016 (the “Relevant Period”), Comscore public filings materially overstated revenue by approximately $50 million as result of a fraudulent scheme and improper accounting involving the manipulation of non-monetary and monetary contracts. Comscore’s and Matta’s actions enabled the company to artificially exceed its analysts’ consensus revenue target in seven consecutive quarters. In addition, from April 2014 through February 2016, Comscore and Matta made false and misleading statements about two important performance metrics. 2. Comscore entered into non-monetary transactions (“NMTs”) for the purpose of improperly increasing revenue recognition. Comscore valued these NMTs, which involved the exchange of data between Comscore and a counterparty, by assessing the fair value of the data it surrendered in each transaction. In negotiating certain of these arrangements, however, Matta included certain data that the counterparty did not ask for, want, need, or use. In addition, in communications with internal accountants and the independent auditor regarding the NMTs, Matta and other Comscore employees made false or misleading statements about the true purpose of the agreements, the commercial substance of the transactions, and the fair value of the assets. As a result, Comscore’s revenue related to these transactions was overstated by over $34.5 million during the Relevant Period. 3. Comscore also entered into certain monetary transactions that improperly increased revenue recognition. In two instances, Matta knew that contracts he negotiated were related and linked but he misrepresented or failed to disclose the true facts to Comscore’s internal accountants and its independent auditor, which had the impact of overstating revenue by approximately $12 million in 2015. In two other instances, Matta agreed to deliver data to a counterparty by the end of a quarter and then entered into undisclosed side agreements to deliver additional data after the quarter closed. Placing future data delivery obligations into a side agreement allowed Comscore to take the position that all data at issue had been delivered before the current quarter closed, thereby permitting Comscore to recognize all of the revenue associated with the transaction in that quarter rather than defer some or all of the revenue to subsequent quarters. 4. In addition, Comscore made false or misleading disclosures regarding two important performance metrics. In 2014 and 2015, Comscore disclosed inflated customer totals that falsely conveyed a consistent increase in the number of net new customers added. In fact, the [...] 5. In February 2016, after receiving a tip, Comscore’s Audit Committee commenced an internal investigation. On March 23, 2018, Comscore, under new management, filed its Form 10-K for the year ended December 31, 2017, which included a restatement (the “Rest
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_comscore_aaer4091_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2019/33-10692.pdf|page 2] 1. This matter concerns a financial accounting and disclosure fraud committed by
Comscore, a publicly-traded data services and measurement company, principally through the
conduct of its former Chief Executive Officer, Serge Matta (“Matta”).  From February 2014
through February 2016 (the “Relevant Period”), Comscore public filings materially overstated
revenue by approximately $50 million as result of a fraudulent scheme and improper accounting
involving the manipulation of non-monetary and monetary contracts.  Comscore’s and Matta’s
actions enabled the company to artificially exceed its analysts’ consensus revenue target in seven
consecutive quarters.  In addition, from April 2014 through February 2016, Comscore and Matta
made false and misleading statements about two important performance metrics.

2. Comscore entered into non-monetary transactions (“NMTs”) for the purpose of
improperly increasing revenue recognition.  Comscore valued these NMTs, which involved the
exchange of data between Comscore and a counterparty, by assessing the fair value of the data it
surrendered in each transaction.  In negotiating certain of these arrangements, however, Matta
included certain data that the counterparty did not ask for, want, need, or use.  In addition, in
communications with internal accountants and the independent auditor regarding the NMTs, Matta
and other Comscore employees made false or misleading statements about the true purpose of the
agreements, the commercial substance of the transactions, and the fair value of the assets.  As a
result, Comscore’s revenue related to these transactions was overstated by over $34.5 million
during the Relevant Period.

3. Comscore also entered into certain monetary transactions that improperly
increased revenue recognition.  In two instances, Matta knew that contracts he negotiated were
related and linked but he misrepresented or failed to disclose the true facts to Comscore’s internal
accountants and its independent auditor, which had the impact of overstating revenue by
approximately $12 million in 2015.  In two other instances, Matta agreed to deliver data to a
counterparty by the end of a quarter and then entered into undisclosed side agreements to deliver
additional data after the quarter closed.  Placing future data delivery obligations into a side
agreement allowed Comscore to take the position that all data at issue had been delivered before
the current quarter closed, thereby permitting Comscore to recognize all of the revenue associated
with the transaction in that quarter rather than defer some or all of the revenue to subsequent
quarters.

4. In addition, Comscore made false or misleading disclosures regarding two
important performance metrics.  In 2014 and 2015, Comscore disclosed inflated customer totals
that falsely conveyed a consistent increase in the number of net new customers added.  In fact, the
- [ev_case_comscore_aaer4091_t3_1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2019/33-10692.pdf|page 3] 5. In February 2016, after receiving a tip, Comscore’s Audit Committee commenced
an internal investigation.  On March 23, 2018, Comscore, under new management, filed its Form
10-K for the year ended December 31, 2017, which included a restatement (the “Rest
- [ev_285d24879f25|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1158172/000115817218000050/scor2017ye10-k.htm|restatement table] Revenues | $ | 368,817 | $ | (57,537 | ) | $ | (28,964 | ) | $ | (11,513 | ) | $ | — | $ | — | $ | (98,014 | ) | $ | 270,803
- [ev_35002e199e4c|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1158172/000115817218000050/scor2017ye10-k.htm|restatement table] Revenues | $ | 329,151 | $ | — | $ | (16,251 | ) | $ | (8,625 | ) | $ | — | $ | — | $ | (24,876 | ) | $ | 304,275

## ex_case_cpiaeros_aaer4510_t4 (task4) - CPI AEROSTRUCTURES INC
- automated flags: none
- proposed label: `['REVENUE:overstated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-Q/A filed 2019-02-27 (0001387131-19-001515): adjusted accounts REVENUE:overstated; minor (<5% of total adjustment, not proposed): none.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This matter involves financial reporting, accounting, internal accounting controls, and disclosure controls and procedures failures by CPI Aero, an aerospace structural products manufacturer. These failures led to multiple restatements of CPI Aero’s financial statements for fiscal periods between January 1, 2018 and December 31, 2022 concerning, among other things, reported revenue, inventory, loss reserves, and deferred tax asset and liability balances contained in the Income Taxes footnote. In addition, CPI Aero reported multiple material weaknesses in its internal control over financial reporting (“ICFR”) and failed to maintain effective disclosure controls and procedures (“DCP”) for the six consecutive annual reporting periods from 2018 through 2023. 2. As a result of this conduct, CPI Aero violated Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act, and Rules 12b-20, 13a-1, 13a-11, 13a-13, and 13a-15(a) thereunder.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_cpiaeros_aaer4510_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2024/34-100389.pdf|page 2] 1. This matter involves financial reporting, accounting, internal accounting controls,
and disclosure controls and procedures failures by CPI Aero, an aerospace structural products
manufacturer.  These failures led to multiple restatements of CPI Aero’s financial statements for
fiscal periods between January 1, 2018 and December 31, 2022 concerning, among other things,
reported revenue, inventory, loss reserves, and deferred tax asset and liability balances contained in
the Income Taxes footnote.  In addition, CPI Aero reported multiple material weaknesses in its
internal control over financial reporting (“ICFR”) and failed to maintain effective disclosure
controls and procedures (“DCP”) for the six consecutive annual reporting periods from 2018
through 2023.

 2. As a result of this conduct, CPI Aero violated Sections 13(a), 13(b)(2)(A), and
13(b)(2)(B) of the Exchange Act, and Rules 12b-20, 13a-1, 13a-11, 13a-13, and 13a-15(a)
thereunder.
- [ev_16b6f1eea971|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/889348/000138713119001515/cvu-10qa_093018.htm|restatement table] Revenue | $ | 19,944,558 | $ | 927,257 | $ | 19,017,301

## ex_case_cronosgr_aaer4357_t4 (task4) - Cronos Group Inc.
- automated flags: none
- proposed label: `['GOODWILL_INTANGIBLES:overstated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-Q/A filed 2022-02-18 (0001656472-22-000021): adjusted accounts GOODWILL_INTANGIBLES:overstated; minor (<5% of total adjustment, not proposed): PROPERTY_EQUIPMENT:overstated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This matter concerns accounting violations by Cronos, a Canadian cannabis company, which occurred in its first years operating as a U.S. publicly-traded issuer. In 2019, shortly after becoming subject to SEC reporting requirements, Cronos embarked on a significant business expansion, seeking to enter the nascent cannabis vaporizer market. Cronos, however, lacked the requisite familiarity with applicable accounting requirements as well as the appropriate internal accounting controls to prepare financial reports that complied with U.S. reporting requirements. 2. Between 2019 and 2021, Cronos furnished to and/or filed with the Commission, financial statements in three separate quarters that contained material accounting errors. In two of the three quarters—the first quarter of 2019 and the third quarter of 2019—Cronos improperly recognized revenue in connection with certain transactions with the same counter-party where the sale of cannabis raw materials (or cannabis flower) by Cronos occurred simultaneously with the purchase by Cronos of processed cannabis product. Separately, in the third quarter of 2019, a since- terminated senior executive of Cronos entered into an undisclosed oral agreement with a different counter-party to sell cannabis raw material to the counter-party but then repurchase the cannabis product, either as a derivative product or in some other form, in the following quarter. This oral repurchase agreement made it inappropriate for Cronos to recognize revenue in connection with the sale transaction. Finally, in the second quarter of 2021, Cronos failed to timely record impairment charges in connection with goodwill and intangible assets associated with its U.S. reporting unit. As a result of the foregoing accounting errors, Cronos furnished to and/or filed with the Commission, periodic reports that contained materially inaccurate financial statements. 3. After discovering the accounting errors, Cronos filed restated financial statements for the relevant quarters. In connection with the first and third quarters of 2019, Cronos disclosed that it had materially overstated its revenue by $5.8 million. In connection with the second quarter of 2021, Cronos disclosed that it should have recorded approximately $234.9 million in impairment charges in relation to its U.S. reporting unit. Concerning all three quarters, Cronos disclosed that it had identified material weaknesses in its internal control over financial reporting. RESPONDENT 4. Cronos Group Inc. is incorporated in the Province of British Columbia and is principally headquartered in Toronto, Ontario. Cronos engages in the cultivation, manufacturing, and marketing of cannabis and cannabis-derived products. Cronos’ securities, which are registered with the Commission pursuant to Section 12(b) of the Exchange Act, are dually-listed on the Toronto Stock Exchange and on the NASDAQ (ticker: CRON). From March 2018 through December 31, 2019, Cronos qualified as a foreign private issuer and had reporting, books and [...] 5. At the start of 2019, Cronos’ business w
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_cronosgr_aaer4357_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2022/33-11123.pdf|page 2] 1. This matter concerns accounting violations by Cronos, a Canadian cannabis
company, which occurred in its first years operating as a U.S. publicly-traded issuer.  In 2019,
shortly after becoming subject to SEC reporting requirements, Cronos embarked on a significant
business expansion, seeking to enter the nascent cannabis vaporizer market.  Cronos, however,
lacked the requisite familiarity with applicable accounting requirements as well as the appropriate
internal accounting controls to prepare financial reports that complied with U.S. reporting
requirements.
2. Between 2019 and 2021, Cronos furnished to and/or filed with the Commission,
financial statements in three separate quarters that contained material accounting errors.  In two of
the three quarters—the first quarter of 2019 and the third quarter of 2019—Cronos improperly
recognized revenue in connection with certain transactions with the same counter-party where the
sale of cannabis raw materials (or cannabis flower) by Cronos occurred simultaneously with the
purchase by Cronos of processed cannabis product.  Separately, in the third quarter of 2019, a since-
terminated senior executive of Cronos entered into an undisclosed oral agreement with a different
counter-party to sell cannabis raw material to the counter-party but then repurchase the cannabis
product, either as a derivative product or in some other form, in the following quarter.  This oral
repurchase agreement made it inappropriate for Cronos to recognize revenue in connection with the
sale transaction.  Finally, in the second quarter of 2021, Cronos failed to timely record impairment
charges in connection with goodwill and intangible assets associated with its U.S. reporting unit.
As a result of the foregoing accounting errors, Cronos furnished to and/or filed with the
Commission, periodic reports that contained materially inaccurate financial statements.
3. After discovering the accounting errors, Cronos filed restated financial statements for
the relevant quarters.  In connection with the first and third quarters of 2019, Cronos disclosed that
it had materially overstated its revenue by $5.8 million.  In connection with the second quarter of
2021, Cronos disclosed that it should have recorded approximately $234.9 million in impairment
charges in relation to its U.S. reporting unit.  Concerning all three quarters, Cronos disclosed that it
had identified material weaknesses in its internal control over financial reporting.
RESPONDENT
4. Cronos Group Inc. is incorporated in the Province of British Columbia and is
principally headquartered in Toronto, Ontario.  Cronos engages in the cultivation, manufacturing,
and marketing of cannabis and cannabis-derived products.  Cronos’ securities, which are registered
with the Commission pursuant to Section 12(b) of the Exchange Act, are dually-listed on the
Toronto Stock Exchange and on the NASDAQ (ticker: CRON).  From March 2018 through
December 31, 2019, Cronos qualified as a foreign private issuer and had reporting, books and
- [ev_case_cronosgr_aaer4357_t3_1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2022/33-11123.pdf|page 3] 5. At the start of 2019, Cronos’ business w
- [ev_1dd040179994|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1656472/000165647222000021/cron-20210630.htm|restatement table] Intangible assets, net | 70,409 | ( 56,500 ) | 13,909
- [ev_437637305905|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1656472/000165647222000021/cron-20210630.htm|restatement table] Goodwill | 179,543 | ( 178,414 ) | 1,129

## ex_case_diamondf_aaer3527_t4 (task4) - Diamond Foods Inc
- automated flags: none
- proposed label: `['ACCRUED_LIABILITIES_RESERVES:understated', 'COST_OF_REVENUE:understated', 'GOODWILL_INTANGIBLES:understated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-K/A filed 2012-11-14 (0001193125-12-470647): adjusted accounts ACCRUED_LIABILITIES_RESERVES:understated, COST_OF_REVENUE:understated, GOODWILL_INTANGIBLES:understated; minor (<5% of total adjustment, not proposed): INCOME_TAX_EXPENSE:overstated, TAX_ASSETS_LIABILITIES:overstated, INVENTORY:understated, REVENUE:understated, PROPERTY_EQUIPMENT:understated, OPERATING_EXPENSES:understated, PREPAID_AND_OTHER_ASSETS:overstated, RECEIVABLES:understated, OTHER_INCOME_EXPENSE:understated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
The Securities and Exchange Commission ("Commission") today filed separate actions against Diamond Foods, Inc. ("Diamond"), a San Francisco-based snack food company, and its former chief executive officer (CEO) Michael Mendes, and its former chief financial officer (CFO) Steven Neil for their roles in an accounting scheme to falsify walnut costs in order to boost earnings and meet estimates by stock analysts. According to the Commission's complaints against former CFO Steven Neil and Diamond, which were filed in federal court in San Francisco, Neil directed the effort to fraudulently underreport money paid to walnut growers by delaying the recording of payments into later fiscal periods. In internal e-mails, Neil referred to these commodity costs as a "lever" to manage earnings in Diamond's financial statements. By manipulating walnut costs, Diamond correspondingly reported higher net income and inflated earnings to exceed analysts' estimates for fiscal quarters in 2010 and 2011. After Diamond restated its financial results in November 2012 to reflect the true costs of acquiring walnuts, the company's stock price slid to just $17 per share from a high of $90 per share in 2011. Diamond Foods agreed to pay $5 million to settle the SEC's charges. Former CEO Michael Mendes, who allegedly should have known that Diamond's reported walnut cost was incorrect at the time he certified the company's financial statements, also agreed to settle charges against him. The SEC's litigation continues against Neil. According to the Commission's complaints filed against Neil and Diamond, one of the company's significant lines of business involves buying walnuts from its growers and selling the walnuts to retailers. With sharp increases in walnut prices in 2010, Diamond encountered a situation where it needed to pay more to its growers in order to maintain longstanding relationships with them. Yet Diamond could not increase the amounts paid to growers for walnuts, which was its largest commodity cost, without also decreasing the net income that Diamond reports to the investing public. And Neil was facing pressure to meet or exceed the earnings estimates of Wall Street stock analysts.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_diamondf_aaer3527_t3_0|input_source|verified_exact|https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22902|] The Securities and Exchange Commission ("Commission") today filed separate actions against Diamond Foods, Inc. ("Diamond"), a San Francisco-based snack food company, and its former chief executive officer (CEO) Michael Mendes, and its former chief financial officer (CFO) Steven Neil for their roles in an accounting scheme to falsify walnut costs in order to boost earnings and meet estimates by stock analysts.

According to the Commission's complaints against former CFO Steven Neil and Diamond, which were filed in federal court in San Francisco, Neil directed the effort to fraudulently underreport money paid to walnut growers by delaying the recording of payments into later fiscal periods. In internal e-mails, Neil referred to these commodity costs as a "lever" to manage earnings in Diamond's financial statements. By manipulating walnut costs, Diamond correspondingly reported higher net income and inflated earnings to exceed analysts' estimates for fiscal quarters in 2010 and 2011. After Diamond restated its financial results in November 2012 to reflect the true costs of acquiring walnuts, the company's stock price slid to just $17 per share from a high of $90 per share in 2011.

Diamond Foods agreed to pay $5 million to settle the SEC's charges. Former CEO Michael Mendes, who allegedly should have known that Diamond's reported walnut cost was incorrect at the time he certified the company's financial statements, also agreed to settle charges against him. The SEC's litigation continues against Neil.

According to the Commission's complaints filed against Neil and Diamond, one of the company's significant lines of business involves buying walnuts from its growers and selling the walnuts to retailers. With sharp increases in walnut prices in 2010, Diamond encountered a situation where it needed to pay more to its growers in order to maintain longstanding relationships with them. Yet Diamond could not increase the amounts paid to growers for walnuts, which was its largest commodity cost, without also decreasing the net income that Diamond reports to the investing public. And Neil was facing pressure to meet or exceed the earnings estimates of Wall Street stock analysts.
- [ev_a08a549671b7|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1320947/000119312512470647/d438164d10ka.htm|restatement table] Accounts payable and accrued liabilities | 144,060 | 61,514 | 6,826 | (6,547 | ) | 205,853
- [ev_3125676b1be8|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1320947/000119312512470647/d438164d10ka.htm|restatement table] Other liabilities | 25,969 | — | — | 6,419 | 32,388
- [ev_bda9a8c0d959|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1320947/000119312512470647/d438164d10ka.htm|restatement table] Accounts payable and accrued liabilities | 127,921 | 20,750 | 549 | (3,464 | ) | 145,756
- [ev_ed86b93d3b73|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1320947/000119312512470647/d438164d10ka.htm|restatement table] Other liabilities | 17,153 | — | — | 1,445 | 18,598
- [ev_d2a28965c158|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1320947/000119312512470647/d438164d10ka.htm|restatement table] Cost of sales | 714,775 | 35,566 | 341 | (473 | ) | 750,209
- [ev_a3516a908ef7|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1320947/000119312512470647/d438164d10ka.htm|restatement table] Cost of sales | 519,161 | 18,270 | — | 53 | 537,484
- [ev_12118017bb77|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1320947/000119312512470647/d438164d10ka.htm|restatement table] Goodwill | 407,587 | — | — | 2,148 | 409,735
- [ev_5a40fa5710f2|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1320947/000119312512470647/d438164d10ka.htm|restatement table] Goodwill | 396,788 | — | — | 6,476 | 403,264
- [ev_863ab4d90420|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1320947/000119312512470647/d438164d10ka.htm|restatement table] Other intangible assets, net | 449,018 | — | — | 4,089 | 453,107

## ex_case_elancoan_aaer4537_t4 (task4) - Elanco Animal Health Inc
- automated flags: none
- proposed label: `['IMPAIRMENT_WRITEDOWN:understated', 'INCOME_TAX_EXPENSE:overstated', 'OPERATING_EXPENSES:understated', 'REVENUE:overstated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-K filed 2023-03-01 (0001739104-23-000004): adjusted accounts IMPAIRMENT_WRITEDOWN:understated, INCOME_TAX_EXPENSE:overstated, OPERATING_EXPENSES:understated, REVENUE:overstated; minor (<5% of total adjustment, not proposed): TAX_ASSETS_LIABILITIES:understated, PROPERTY_EQUIPMENT:overstated, ACCRUED_LIABILITIES_RESERVES:understated, COST_OF_REVENUE:overstated, PREPAID_AND_OTHER_ASSETS:understated, INVENTORY:overstated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This matter concerns Elanco’s failure to disclose material information concerning its sales practices that rendered statements it made about its revenue growth misleading. Following a spin-off from Eli Lilly and Company (“Lilly”) in September 2018, Elanco emphasized internally the importance of meeting guidance on its revenue, core revenue growth, and earnings-per-share (“EPS”) provided to investors and analysts, to prove that Elanco could succeed as a standalone entity. Alongside cost-saving efforts and new product development, it repeatedly highlighted to investors the growing demand from end-users in animal health generally and for its products in particular. 2. From the first quarter of 2019 to the first quarter of 2020, Elanco relied on quarter- end incentives to its distributors so Elanco could make sales to meet its internal quarterly revenue and core revenue growth targets (the “Quarter-End Incentivized Sales” or “Incentivized Sales”). More specifically, Elanco would entice distributors to make end-of-quarter purchases in excess of then-existing customer demand by offering them incentives such as rebates and extended payment terms. These incentives allowed Elanco to improve its revenue each quarter, but caused distributors to purchase products ahead of end-user demand. Without these Incentivized Sales, Elanco would have missed its internal revenue and core growth targets in each quarter in 2019. 3. Internally, Elanco employees raised concerns about the use of Quarter-End Incentivized Sales, including that relying on such sales could negatively impact future inventory levels at distributors (i.e., “channel inventory”) and consequently future revenue. Despite these concerns, Elanco failed to disclose the use of its Quarter-End Incentivized Sales publicly, rendering positive statements it made about revenue materially misleading. Indeed, Elanco publicly attributed its revenue growth to strong consumer demand. Moreover, Elanco also failed to warn investors of the impact Incentivized Sales to distributors in excess of consumer demand could have on its future revenue and core revenue growth, and that its future performance may suffer if its distributors refused the enticements. 4. Ultimately, Elanco decided to stop offering Quarter-End Incentivized Sales to distributors and to reduce channel inventory in the first quarter of 2020, which impacted Elanco’s revenue and profits for the quarter. On May 7, 2020, Elanco announced an expected $160 million decline in revenue for the first and second quarters of 2020 that caused its share price to drop by over 13%. The statement cited the uncertainty of the COVID-19 pandemic and a “strategic change” in Elanco’s inventory management practices – including reductions in channel inventory – as the reason for the decline. Elanco publicly stated that it had not anticipated a strategic change to reduce channel inventory levels when it started the year. However, prior to the onset of the COVID-19 pandemic, Elanco had already planned to gradually reduce channel inventory levels 3 each quarter and issued lower annual revenue guidance at the start of 2020 that incorporated that change. In addition, internal documents and communications from prior to the COVID-19 pandemic reflect that Elanco was planning to make a larger change to its channel inventory levels in connection with a planned merger in the second half of the year. 5. As a result of such conduct, and as described in more detail below, Elanco violated Securities Act Sections 17(a)(2) and (3) and Exchange Act Section 13(a) and Rules 12b-20, 13a-1, 13a-11, 13a-13, and 13a-15(a) thereunder. RESPONDENT 6. Elanco Animal Health Inc. is an Indiana corporation headquartered in Greenfield, Indiana. Elanco manufactures and sells animal health products, such as flea and tick medications, livestock feed additives, and vaccines. Elanco’s common stock is registered under Section 12(b) of the Exchange Act and trades on the New York Stock
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_elancoan_aaer4537_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2024/33-11326.pdf|page 2] 1. This matter concerns Elanco’s failure to disclose material information concerning its
sales practices that rendered statements it made about its revenue growth misleading. Following a
spin-off from Eli Lilly and Company (“Lilly”) in September 2018, Elanco emphasized internally
the importance of meeting guidance on its revenue, core revenue growth, and earnings-per-share
(“EPS”) provided to investors and analysts, to prove that Elanco could succeed as a standalone
entity. Alongside cost-saving efforts and new product development, it repeatedly highlighted to
investors the growing demand from end-users in animal health generally and for its products in
particular.

2. From the first quarter of 2019 to the first quarter of 2020, Elanco relied on quarter-
end incentives to its distributors so Elanco could make sales to meet its internal quarterly revenue
and core revenue growth targets (the “Quarter-End Incentivized Sales” or “Incentivized Sales”).
More specifically, Elanco would entice distributors to make end-of-quarter purchases in excess of
then-existing customer demand by offering them incentives such as rebates and extended payment
terms. These incentives allowed Elanco to improve its revenue each quarter, but caused distributors
to purchase products ahead of end-user demand. Without these Incentivized Sales, Elanco would
have missed its internal revenue and core growth targets in each quarter in 2019.

3. Internally, Elanco employees raised concerns about the use of Quarter-End
Incentivized Sales, including that relying on such sales could negatively impact future inventory
levels at distributors (i.e., “channel inventory”) and consequently future revenue. Despite these
concerns, Elanco failed to disclose the use of its Quarter-End Incentivized Sales publicly,
rendering positive statements it made about revenue materially misleading. Indeed, Elanco publicly
attributed its revenue growth to strong consumer demand. Moreover, Elanco also failed to warn
investors of the impact Incentivized Sales to distributors in excess of consumer demand could have
on its future revenue and core revenue growth, and that its future performance may suffer if its
distributors refused the enticements.

4. Ultimately, Elanco decided to stop offering Quarter-End Incentivized Sales to
distributors and to reduce channel inventory in the first quarter of 2020, which impacted Elanco’s
revenue and profits for the quarter. On May 7, 2020, Elanco announced an expected $160 million
decline in revenue for the first and second quarters of 2020 that caused its share price to drop by
over 13%. The statement cited the uncertainty of the COVID-19 pandemic and a “strategic
change” in Elanco’s inventory management practices – including reductions in channel inventory –
as the reason for the decline. Elanco publicly stated that it had not anticipated a strategic change to
reduce channel inventory levels when it started the year. However, prior to the onset of the
COVID-19 pandemic, Elanco had already planned to gradually reduce channel inventory levels 

 3
each quarter and issued lower annual revenue guidance at the start of 2020 that incorporated that
change. In addition, internal documents and communications from prior to the COVID-19
pandemic reflect that Elanco was planning to make a larger change to its channel inventory levels
in connection with a planned merger in the second half of the year.

5. As a result of such conduct, and as described in more detail below, Elanco violated
Securities Act Sections 17(a)(2) and (3) and Exchange Act Section 13(a) and Rules 12b-20, 13a-1,
13a-11, 13a-13, and 13a-15(a) thereunder.

RESPONDENT

6. Elanco Animal Health Inc. is an Indiana corporation headquartered in Greenfield,
Indiana. Elanco manufactures and sells animal health products, such as flea and tick medications,
livestock feed additives, and vaccines. Elanco’s common stock is registered under Section 12(b) of
the Exchange Act and trades on the New York Stock
- [ev_d0f964838003|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1739104/000173910423000004/elan-20221231.htm|restatement table] Asset impairment and write-down charges | 9 | — | 9 | 278 | 6 | 284 | 334 | 6 | 340
- [ev_90f5c583c5a8|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1739104/000173910423000004/elan-20221231.htm|restatement table] Income tax benefit | ( 95 ) | 7 | ( 88 ) | ( 112 ) | 9 | ( 103 )
- [ev_478d5ca0c9c2|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1739104/000173910423000004/elan-20221231.htm|restatement table] Income (loss) before income taxes | 71 | 4 | 75 | ( 18 ) | 4 | ( 14 ) | ( 42 ) | ( 2 ) | ( 44 )
- [ev_7e688c56224f|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1739104/000173910423000004/elan-20221231.htm|restatement table] Research and development | 369 | — | 369 | 327 | 2 | 329
- [ev_8de34d142152|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1739104/000173910423000004/elan-20221231.htm|restatement table] Marketing, selling and administrative | 1,404 | ( 1 ) | 1,403 | 996 | 1 | 997
- [ev_6d2ba0d608ef|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1739104/000173910423000004/elan-20221231.htm|restatement table] Asset impairment, restructuring and other special charges | 628 | 6 | 634 | 623 | — | 623
- [ev_1f2239e82298|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1739104/000173910423000004/elan-20221231.htm|restatement table] Stock-based compensation | 48 | ( 1 ) | 47 | — | — | —
- [ev_d3d863815a21|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1739104/000173910423000004/elan-20221231.htm|restatement table] Revenue | $ | 4,765 | $ | ( 1 ) | $ | 4,764 | $ | 3,273 | $ | ( 2 ) | $ | 3,271
- [ev_0b0d45860741|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1739104/000173910423000004/elan-20221231.htm|restatement table] Sales rebates and discounts | 316 | 3 | 319
- [ev_b0d790db37a2|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1739104/000173910423000004/elan-20221231.htm|restatement table] Revenue | $ | 1,225 | $ | 1 | $ | 1,226 | $ | 1,177 | $ | ( 2 ) | $ | 1,175 | $ | 1,028 | $ | ( 2 ) | $ | 1,026

## ex_case_fuqiinte_aaer3483_t4 (task4) - Fuqi International, Inc.
- automated flags: none
- proposed label: `[]` (UNREVIEWED draft)
- proposed explanation: No restatement table in the corrective filings searched; UNREVIEWED Task 3 draft label is NARRATIVE_DISTORTION (no booked account).
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
The Securities and Exchange Commission today announced the filing of fraud and related charges against Fuqi International, Inc. (Fuqi), a China-based jewelry company, and its Chairman of the Board of Directors and former CEO and President, Yu Kwai Chong (Chong). Fuqi and Chong have agreed to settle the SEC's claims against them. The Commission alleges that Fuqi and Chong failed to disclose cash transfers of approximately $134 million to three purportedly unknown entities. Chong directed and authorized the transfers, which occurred between September 11, 2009 and November 24, 2010. Fuqi's full board of directors was not aware of and did not approve the cash transfers, and the transactions were made without any written agreement or repayment terms. Although Fuqi has been unable to obtain independent third-party verification of a majority of the underlying cash transfers to or from the company's bank accounts, internal company records indicate that the transferred funds were returned to Fuqi throughout the same period. The funds, however, were not returned to the same bank accounts or in the same amounts as the initial transfers of cash from Fuqi. Fuqi lacked adequate internal accounting controls and incorrectly recorded the cash transfers in its books and records as increases or decreases in "other payables" or "prepaids" accounts. In addition, Chong falsely certified that Fuqi's quarterly report on Form 10-Q, for the quarter ended September 30, 2009, contained no material misstatements or omissions even though Fuqi, at Chong's direction, had transferred $27.6 million to unknown third parties during that quarter. Fuqi also did not disclose the cash transfers in its November 10, 2009 current report on Form 8-K, which rendered Fuqi's statements relating to cash in the Form 8-K misleading. In the settled complaint, the Commission alleges that Fuqi and Chong violated the antifraud provisions of the securities laws, Section 10(b) of the Exchange Act of 1934 (Exchange Act) and Rule 10b-5. The Commission further alleges violations of reporting, recordkeeping and internal controls provisions of the federal securities laws, Sections 13(a), 13(b)(2)(A) & (B), and 13(b)(5) of the Exchange Act and Rules 13a-1, 13a-11, 13a-13, 13a-14, 13b2-1 and 13b2-2. Without admitting or denying the allegations, Fuqi and Chong have consented to the entry of a final judgment that: (i) permanently enjoins them from future violations of the federal securities laws; (ii) orders Fuqi and Chong to pay civil penalties of $1 million and $150,000, respectively; and (iii) bars Chong from serving as an officer and director for five years. The proposed settlement is subject to approval by the court.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_fuqiinte_aaer3483_t3_0|input_source|verified_exact|https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22739|] The Securities and Exchange Commission today announced the filing of fraud and related charges against Fuqi International, Inc. (Fuqi), a China-based jewelry company, and its Chairman of the Board of Directors and former CEO and President, Yu Kwai Chong (Chong). Fuqi and Chong have agreed to settle the SEC's claims against them.

The Commission alleges that Fuqi and Chong failed to disclose cash transfers of approximately $134 million to three purportedly unknown entities. Chong directed and authorized the transfers, which occurred between September 11, 2009 and November 24, 2010. Fuqi's full board of directors was not aware of and did not approve the cash transfers, and the transactions were made without any written agreement or repayment terms. Although Fuqi has been unable to obtain independent third-party verification of a majority of the underlying cash transfers to or from the company's bank accounts, internal company records indicate that the transferred funds were returned to Fuqi throughout the same period. The funds, however, were not returned to the same bank accounts or in the same amounts as the initial transfers of cash from Fuqi. Fuqi lacked adequate internal accounting controls and incorrectly recorded the cash transfers in its books and records as increases or decreases in "other payables" or "prepaids" accounts. In addition, Chong falsely certified that Fuqi's quarterly report on Form 10-Q, for the quarter ended September 30, 2009, contained no material misstatements or omissions even though Fuqi, at Chong's direction, had transferred $27.6 million to unknown third parties during that quarter. Fuqi also did not disclose the cash transfers in its November 10, 2009 current report on Form 8-K, which rendered Fuqi's statements relating to cash in the Form 8-K misleading.

In the settled complaint, the Commission alleges that Fuqi and Chong violated the antifraud provisions of the securities laws, Section 10(b) of the Exchange Act of 1934 (Exchange Act) and Rule 10b-5. The Commission further alleges violations of reporting, recordkeeping and internal controls provisions of the federal securities laws, Sections 13(a), 13(b)(2)(A) & (B), and 13(b)(5) of the Exchange Act and Rules 13a-1, 13a-11, 13a-13, 13a-14, 13b2-1 and 13b2-2. Without admitting or denying the allegations, Fuqi and Chong have consented to the entry of a final judgment that: (i) permanently enjoins them from future violations of the federal securities laws; (ii) orders Fuqi and Chong to pay civil penalties of $1 million and $150,000, respectively; and (iii) bars Chong from serving as an officer and director for five years. The proposed settlement is subject to approval by the court.

## ex_case_gtadvanc_aaer4045_t4 (task4) - GT Advanced Technologies Inc.
- automated flags: none
- proposed label: `[]` (UNREVIEWED draft)
- proposed explanation: No restatement table in the corrective filings searched; UNREVIEWED Task 3 draft label is NARRATIVE_DISTORTION (no booked account).
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This matter involves accounting misconduct and material misrepresentations by GT Advanced Technologies Inc. (“GT”) in connection the company’s second quarter Forms 10-Q for 2014 concerning a supply contract and debt agreement that GT entered into with Apple, Inc. (“Apple”) in October 2013. The supply agreement required GT to manufacture large scale “sapphire glass” for use by Apple as cover screens for its next generation iPhone in a facility leased from Apple. The debt agreement required Apple to advance to GT $578 million in four installments with each installment payment being contingent on GT meeting certain quality and quantity milestones. Further, GT was to repay the debt to Apple by delivering sapphire glass. The relationship with Apple was extremely high profile for the company, material to GT’s revenue and reported liabilities and how its stock was valued, and closely followed by analysts. 2. By April 25, 2014, GT’s CEO, Thomas Gutierrez (“Gutierrez”), and other officials were aware that GT failed to meet the required quantity, quality, and delivery standards, including a “fourth milestone” in the debt agreement. GT knew that Apple had withheld its fourth installment payment of $139 million due to that failure. In connection with quarterly filing for the first quarter 2014, GT failed to disclose its performance failures under the contracts, resulting in Apple not making the fourth milestone payment. The company’s failure to meet the fourth milestone gave Apple the right to call back $306 million in GT’s debt from the prior installments and, by the second quarter 2014, would have required GT to recognize the debt as current and not long-term debt. The “current” debt reclassification would have had an immediate, material impact on GT’s liquidity and status as a going concern. Had GT properly classified the Apple debt as current, its current liabilities would have increased from $393.5 million to $700.2 million. The accelerated repayment obligation of $306.7 million would have affected GT’s liquidity and status as a going concern because GT’s second quarter working capital was only $155.6 million. For the second quarter, the misclassification of the Apple debt caused GT to overstate working capital by $306.7 million, or by 200%, and to understate current liabilities by $306.7 million or 43%. 3. In order to avoid recognizing the debt as current, GT, without reasonable basis, formed a position that Apple was in breach of a lease agreement covering a facility used to produce sapphire and, as a result of Apple’s purported breach, GT was released from its performance and milestone obligations to Apple under the debt agreement. In the view of GT, under these [...] 4. During an August 5, 2014 earnings call in connection with GT’s quarterly financial reporting for its second quarter, Gutierrez represented on the call that GT expected to hit performance targets and receive the fourth installment payment from Apple by October 2014. The statement was misleading and created a false impression regarding the relationship between the parties and GT’s performance under the contract. Gutierrez failed to disclose to investors or Apple that GT had taken the internal position that Apple breached the lease and considered itself excused from performing under the debt agreement. This position severely jeopardized, if not eliminated, any reasonable expectation by GT that Apple would pay the fourth installment payment. In addition, prior to the earnings call, neither Gutierrez nor the company disclosed that GT had missed the fourth milestone in April, and continued in a state of failed performance in the months that had elapsed. Apple also had not agreed to pay GT the fourth installment payment. 5. In connection with GT’s disclosure of sources of cash, liquidity, backlog, and EPS projections, GT included unsupported sales projections for sales of sapphire glass furnaces. The projections assumed future sales despite several indications to GT that these sales were unrealistic, including that Apple refused to authorize the sales and that GT’s prospective customers were unable to commit to purchase orders. 6. Within eight weeks of the second quarter filing and earnings calls, GT filed for bankruptcy under Chapter 11 of the Bankruptcy Code, resulting in significant investor harm.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_gtadvanc_aaer4045_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2019/33-10636.pdf|page 2] 1. This matter involves accounting misconduct and material misrepresentations by GT
Advanced Technologies Inc. (“GT”) in connection the company’s second quarter Forms 10-Q for
2014 concerning a supply contract and debt agreement that GT entered into with Apple, Inc.
(“Apple”) in October 2013.  The supply agreement required GT to manufacture large scale
“sapphire glass” for use by Apple as cover screens for its next generation iPhone in a facility leased
from Apple.  The debt agreement required Apple to advance to GT $578 million in four
installments with each installment payment being contingent on GT meeting certain quality and
quantity milestones.  Further, GT was to repay the debt to Apple by delivering sapphire glass.  The
relationship with Apple was extremely high profile for the company, material to GT’s revenue and
reported liabilities and how its stock was valued, and closely followed by analysts.
2. By April 25, 2014, GT’s CEO, Thomas Gutierrez (“Gutierrez”), and other officials
were aware that GT failed to meet the required quantity, quality, and delivery standards, including
a “fourth milestone” in the debt agreement.  GT knew that Apple had withheld its fourth
installment payment of $139 million due to that failure.  In connection with quarterly filing for the
first quarter 2014, GT failed to disclose its performance failures under the contracts, resulting in
Apple not making the fourth milestone payment.  The company’s failure to meet the fourth
milestone gave Apple the right to call back $306 million in GT’s debt from the prior installments
and, by the second quarter 2014, would have required GT to recognize the debt as current and not
long-term debt.  The “current” debt reclassification would have had an immediate, material impact
on GT’s liquidity and status as a going concern.  Had GT properly classified the Apple debt as
current, its current liabilities would have increased from $393.5 million to $700.2 million.  The
accelerated repayment obligation of $306.7 million would have affected GT’s liquidity and status
as a going concern because GT’s second quarter working capital was only $155.6 million.  For the
second quarter, the misclassification of the Apple debt caused GT to overstate working capital by
$306.7 million, or by 200%, and to understate current liabilities by $306.7 million or 43%.
3. In order to avoid recognizing the debt as current, GT, without reasonable basis,
formed a position that Apple was in breach of a lease agreement covering a facility used to produce
sapphire and, as a result of Apple’s purported breach, GT was released from its performance and
milestone obligations to Apple under the debt agreement.  In the view of GT, under these
- [ev_case_gtadvanc_aaer4045_t3_1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2019/33-10636.pdf|page 3] 4. During an August 5, 2014 earnings call in connection with GT’s quarterly financial
reporting for its second quarter, Gutierrez represented on the call that GT expected to hit
performance targets and receive the fourth installment payment from Apple by October 2014.  The
statement was misleading and created a false impression regarding the relationship between the
parties and GT’s performance under the contract.  Gutierrez failed to disclose to investors or Apple
that GT had taken the internal position that Apple breached the lease and considered itself excused
from performing under the debt agreement.  This position severely jeopardized, if not eliminated,
any reasonable expectation by GT that Apple would pay the fourth installment payment.  In
addition, prior to the earnings call, neither Gutierrez nor the company disclosed that GT had
missed the fourth milestone in April, and continued in a state of failed performance in the months
that had elapsed.  Apple also had not agreed to pay GT the fourth installment payment.
5. In connection with GT’s disclosure of sources of cash, liquidity, backlog, and EPS
projections, GT included unsupported sales projections for sales of sapphire glass furnaces.  The
projections assumed future sales despite several indications to GT that these sales were unrealistic,
including that Apple refused to authorize the sales and that GT’s prospective customers were
unable to commit to purchase orders.
6. Within eight weeks of the second quarter filing and earnings calls, GT filed for
bankruptcy under Chapter 11 of the Bankruptcy Code, resulting in significant investor harm.

## ex_case_hffoodsg_aaer4506_t4 (task4) - HF Foods Group Inc.
- automated flags: none
- proposed label: `['ACCRUED_LIABILITIES_RESERVES:overstated', 'GOODWILL_INTANGIBLES:overstated', 'PROPERTY_EQUIPMENT:overstated', 'RECEIVABLES:overstated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-K filed 2023-01-31 (0001680873-23-000004): adjusted accounts ACCRUED_LIABILITIES_RESERVES:overstated, GOODWILL_INTANGIBLES:overstated, PROPERTY_EQUIPMENT:overstated, RECEIVABLES:overstated; minor (<5% of total adjustment, not proposed): TAX_ASSETS_LIABILITIES:overstated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. These proceedings concern violations of the antifraud and other provisions of the federal securities laws by Respondent HF Foods, a Nevada-based food service distributor to Asian restaurants in the United States, resulting from materially false and misleading disclosures and other fraudulent conduct implemented by its former Chairman and CEO Zhou Min Ni and former CFO Jian Ming “Jonathan” Ni. 2. From August 2018 through 2020, Zhou Min Ni, with the assistance of Jonathan Ni, misappropriated approximately $3.4 million from HF Foods, through related party transactions and otherwise, for the benefit of himself and his family, including to purchase and maintain a stable of luxury vehicles for the personal use of Zhou Min Ni and his family. Additionally, in anticipation of a 2018 reverse merger between a predecessor entity to HF Foods and a special purpose acquisition company (“SPAC”), Zhou Min Ni and Jonathan Ni schemed to remove $7.4 million of liabilities from the predecessor company’s books by creating a fictitious line of credit in the name of a purported supplier to conceal future repayments on the liabilities. After the reverse merger, pursuant to which HF Foods became a public company, HF Foods converted the line of credit into promissory notes to continue concealing the fraudulent conduct. 3. As a result of the above misconduct, from 2018 to 2020, HF Foods’s public filings contained both materially inaccurate financial statements and other false and misleading statements, including materially false statements regarding related party transactions and executive compensation. Zhou Min Ni, as Chairman and CEO of HF Foods, and Jonathan Ni, as CFO of HF Foods, reviewed and signed filings by HF Foods containing materially false and misleading statements. 4. In 2023, after an internal investigation conducted by a Special Investigation Committee of the Board of Directors (“SIC”), HF Foods announced a restatement of financial statements for fiscal years 2019 and 2020. The company further announced that it had determined, based on factual findings made by the SIC, among other things: certain advances to related parties, including payments for luxury cars, did not occur in the normal course of business, and certain payments should have been counted as compensation for the CEO; the purported supplier to which HF Foods extended a line of credit was not a supplier to HF Foods and there is no evidence that funds from the line of credit were provided to the purported supplier (contrary to what had been represented to the public); and payments to another related party were not commensurate with the services provided.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_hffoodsg_aaer4506_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2024/33-11289.pdf|page 2] 1. These proceedings concern violations of the antifraud and other provisions of the
federal securities laws by Respondent HF Foods, a Nevada-based food service distributor to Asian
restaurants in the United States, resulting from materially false and misleading disclosures and
other fraudulent conduct implemented by its former Chairman and CEO Zhou Min Ni and former
CFO Jian Ming “Jonathan” Ni.

2. From August 2018 through 2020, Zhou Min Ni, with the assistance of Jonathan Ni,
misappropriated approximately $3.4 million from HF Foods, through related party transactions and
otherwise, for the benefit of himself and his family, including to purchase and maintain a stable of
luxury vehicles for the personal use of Zhou Min Ni and his family.  Additionally, in anticipation
of a 2018 reverse merger between a predecessor entity to HF Foods and a special purpose
acquisition company (“SPAC”), Zhou Min Ni and Jonathan Ni schemed to remove $7.4 million of
liabilities from the predecessor company’s books by creating a fictitious line of credit in the name
of a purported supplier to conceal future repayments on the liabilities.  After the reverse merger,
pursuant to which HF Foods became a public company, HF Foods converted the line of credit into
promissory notes to continue concealing the fraudulent conduct.

3. As a result of the above misconduct, from 2018 to 2020, HF Foods’s public filings
contained both materially inaccurate financial statements and other false and misleading
statements, including materially false statements regarding related party transactions and executive
compensation. Zhou Min Ni, as Chairman and CEO of HF Foods, and Jonathan Ni, as CFO of HF
Foods, reviewed and signed filings by HF Foods containing materially false and misleading
statements.

4. In 2023, after an internal investigation conducted by a Special Investigation
Committee of the Board of Directors (“SIC”), HF Foods announced a restatement of financial
statements for fiscal years 2019 and 2020. The company further announced that it had determined,
based on factual findings made by the SIC, among other things: certain advances to related parties,
including payments for luxury cars, did not occur in the normal course of business, and certain
payments should have been counted as compensation for the CEO; the purported supplier to which
HF Foods extended a line of credit was not a supplier to HF Foods and there is no evidence that
funds from the line of credit were provided to the purported supplier (contrary to what had been
represented to the public); and payments to another related party were not commensurate with the
services provided.
- [ev_1b79cb7d0a07|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1680873/000168087323000004/hffg-20211231.htm|restatement table] Accounts payable | 28,392 | — | 35 | (b)
- [ev_6aad5977607f|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1680873/000168087323000004/hffg-20211231.htm|restatement table] Accounts payable - related parties | 1,783 | — | ( 35 ) | (b)
- [ev_f847ee655b24|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1680873/000168087323000004/hffg-20211231.htm|restatement table] Accrued expenses and other liabilities | 6,178 | 994 | 391 | (e)
- [ev_c7a585955d1a|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1680873/000168087323000004/hffg-20211231.htm|restatement table] Accounts payable | 36,504 | — | ( 520 ) | (k) | 35,984
- [ev_0a9ada864732|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1680873/000168087323000004/hffg-20211231.htm|restatement table] Accounts payable - related parties | 1,473 | — | 520 | (k) | 1,993
- [ev_6dd13b2a2810|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1680873/000168087323000004/hffg-20211231.htm|restatement table] Intangible assets, net | 175,798 | ( 175,798 ) | — | —
- [ev_04416a7aae4d|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1680873/000168087323000004/hffg-20211231.htm|restatement table] Trademarks and other intangibles, net | — | 25,884 | — | 25,884
- [ev_46aa44f0c92d|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1680873/000168087323000004/hffg-20211231.htm|restatement table] Property and equipment, net | 136,869 | — | 5,839 | (a) | 142,708
- [ev_294a878a9f82|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1680873/000168087323000004/hffg-20211231.htm|restatement table] Property and equipment, net | $ | 136,044 | $ | — | $ | 5,932 | (a)
- [ev_403235033f70|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1680873/000168087323000004/hffg-20211231.htm|restatement table] Accounts receivable, net | $ | 24,852 | — | $ | 5 | (b)
- [ev_b3c2a174f272|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1680873/000168087323000004/hffg-20211231.htm|restatement table] Accounts receivable - related parties | 1,267 | — | ( 5 ) | (b)

## ex_case_homeloan_aaer3713_t4 (task4) - Home Loan Servicing Solutions, Ltd.
- automated flags: none
- proposed label: `['RECEIVABLES:understated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-Q/A filed 2014-08-18 (0001445305-14-003733): adjusted accounts RECEIVABLES:understated; minor (<5% of total adjustment, not proposed): none.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This matter involves two sets of misstatements made by HLSS from 2012 to 2014, one concerning related party transactions and the other concerning valuation of company assets. First, HLSS inaccurately disclosed that it had policies governing conflicts of interest inherent in related party transactions, which included the recusal of its Chairman of the Board (the “Chairman”) from negotiating and approving transactions with related parties such as Ocwen Financial Corp. (“Ocwen”), for which the Chairman also served as Executive Chairman. Second, HLSS’s erroneous valuations of its primary asset, contributed to HLSS misstating its financial results for the years 2012 and 2013 and the first quarter of 2014. These misstatements resulted from an internal accounting controls failure that allowed the company to adopt a valuation methodology that did not conform to U.S. Generally Accepted Accounting Principles (“GAAP”). 2. In its Forms 10-K and 10-KA for the year 2013, HLSS disclosed in the 1A “Risk Factors” section that it had “adopted policies, procedures and practices to avoid potential conflicts with respect to [its] dealings with [Ocwen and other related entities], including [the Chairman] recusing himself from negotiations regarding, and approvals of, transactions with these entities.” In the “Business and Related Transactions” section of two 14A proxy statements filed in 2013 and 2014 and incorporated in the Part III Item 10 Section headed “Directors, Executive Officers and Corporate Governance” of its Forms 10-K for the years 2012 and 2013, HLSS likewise disclosed, “Due to the nature of [the Chairman’s] obligations to each of the [related entities], he recuses himself from decisions pertaining to related transactions.” The purpose of these disclosures was to assure investors that HLSS was safeguarding against potential conflicts due to the Chairman’s role as Chairman of Ocwen and other related entities as well as HLSS. Because of HLSS’s unique relationship with Ocwen, from which HLSS purchased all of its assets of significance and to which it provided services, the potential for conflicts was a major concern for investors. 3. Contrary to its public disclosures, HLSS had no written policies or procedures concerning recusals for related party transactions. And, although the Chairman had a practice of recusing himself from certain negotiations and approvals of related party transactions, that practice was inconsistent and ad hoc. As a result, HLSS failed to devise and maintain its disclosed internal accounting controls to prevent potential conflicts of interest in its related party transactions. Due to these control failures, the Chairman approved many transactions between HLSS and Ocwen in both his HLSS- and Ocwen-related capacities. Also, due to other internal accounting control [...] 4. Separately, HLSS misstated its net income for the years 2012 and 2013 and the first quarter of 2014 by adopting an accounting methodology that did not conform to GAAP relating to the valuation of HLSS’s most significant asset – rights to mortgage servicing rights (“Rights to MSRs”) purchased from Ocwen. HLSS publicly disclosed that it valued these Rights to MSRs at fair value; however, it assigned them a value that was equivalent to their carrying value, and not to its best estimate of fair value, so long as the price reflected in the carrying value was within 5 percent of the price reflected in a fair value estimate provided by a third party. The Chairman warned HLSS senior management that this valuation methodology would inevitably result in differences between the carrying value and the third party fair value estimate that, while within 5 percent, were material to HLSS’s financial statements. Despite this warning, HLSS’s management and its Audit Committee failed to adequately review whether this valuation methodology complied with GAAP.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_homeloan_aaer3713_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2015/34-76074.pdf|page 2] 1. This matter involves two sets of misstatements made by HLSS from 2012 to 2014,
one concerning related party transactions and the other concerning valuation of company assets.
First, HLSS inaccurately disclosed that it had policies governing conflicts of interest inherent in
related party transactions, which included the recusal of its Chairman of the Board (the “Chairman”)
from negotiating and approving transactions with related parties such as Ocwen Financial Corp.
(“Ocwen”), for which the Chairman also served as Executive Chairman.  Second, HLSS’s
erroneous valuations of its primary asset, contributed to HLSS misstating its financial results for
the years 2012 and 2013 and the first quarter of 2014.  These misstatements resulted from an
internal accounting controls failure that allowed the company to adopt a valuation methodology
that did not conform to U.S. Generally Accepted Accounting Principles (“GAAP”).

2. In its Forms 10-K and 10-KA for the year 2013, HLSS disclosed in the 1A “Risk
Factors” section that it had “adopted policies, procedures and practices to avoid potential conflicts
with respect to [its] dealings with [Ocwen and other related entities], including [the Chairman]
recusing himself from negotiations regarding, and approvals of, transactions with these entities.”  In
the “Business and Related Transactions” section of two 14A proxy statements filed in 2013 and
2014 and incorporated in the Part III Item 10 Section headed “Directors, Executive Officers and
Corporate Governance” of its Forms 10-K for the years 2012 and 2013, HLSS likewise disclosed,
“Due to the nature of [the Chairman’s] obligations to each of the [related entities], he recuses
himself from decisions pertaining to related transactions.”  The purpose of these disclosures was to
assure investors that HLSS was safeguarding against potential conflicts due to the Chairman’s role
as Chairman of Ocwen and other related entities as well as HLSS.  Because of HLSS’s unique
relationship with Ocwen, from which HLSS purchased all of its assets of significance and to which
it provided services, the potential for conflicts was a major concern for investors.

3. Contrary to its public disclosures, HLSS had no written policies or procedures
concerning recusals for related party transactions.  And, although the Chairman had a practice of
recusing himself from certain negotiations and approvals of related party transactions, that practice
was inconsistent and ad hoc.  As a result, HLSS failed to devise and maintain its disclosed internal
accounting controls to prevent potential conflicts of interest in its related party transactions.  Due to
these control failures, the Chairman approved many transactions between HLSS and Ocwen in both
his HLSS- and Ocwen-related capacities.  Also, due to other internal accounting control
- [ev_case_homeloan_aaer3713_t3_1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2015/34-76074.pdf|page 3] 4. Separately, HLSS misstated its net income for the years 2012 and 2013 and the first
quarter of 2014 by adopting an accounting methodology that did not conform to GAAP relating to
the valuation of HLSS’s most significant asset – rights to mortgage servicing rights (“Rights to
MSRs”) purchased from Ocwen.  HLSS publicly disclosed that it valued these Rights to MSRs at
fair value; however, it assigned them a value that was equivalent to their carrying value, and not to
its best estimate of fair value, so long as the price reflected in the carrying value was within 5
percent of the price reflected in a fair value estimate provided by a third party.  The Chairman
warned HLSS senior management that this valuation methodology would inevitably result in
differences between the carrying value and the third party fair value estimate that, while within 5
percent, were material to HLSS’s financial statements.  Despite this warning, HLSS’s management
and its Audit Committee failed to adequately review whether this valuation methodology complied
with GAAP.
- [ev_1901fa06ea5e|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1513161/000144530514003733/hlss_q1x10-qax03312014.htm|restatement table] Notes Receivable - Rights to MSRs | $ | 634,399 | $ | 3,395 | $ | 637,794
- [ev_f957a4531f49|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1513161/000144530514003733/hlss_q1x10-qax03312014.htm|restatement table] Notes Receivable - Rights to MSRs | $ | 651,060 | $ | (17,291 | ) | $ | 633,769
- [ev_51ca2304e513|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1513161/000144530514003733/hlss_q1x10-qax03312014.htm|restatement table] Interest income – notes receivable - Rights to MSRs | $ | 81,852 | $ | 20,686 | $ | 102,538
- [ev_6975e4f0061e|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1513161/000144530514003733/hlss_q1x10-qax03312014.htm|restatement table] Interest income – notes receivable – Rights to MSRs | $ | 44,570 | $ | 3,297 | $ | 47,867

## ex_case_ideanomi_aaer4512_t4 (task4) - IDEANOMICS, INC.
- automated flags: none
- proposed label: `['ACCRUED_LIABILITIES_RESERVES:understated', 'DEBT_AND_OTHER_LIABILITIES:overstated', 'PREPAID_AND_OTHER_ASSETS:understated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-Q/A filed 2021-11-22 (0001410578-21-000418): adjusted accounts ACCRUED_LIABILITIES_RESERVES:understated, DEBT_AND_OTHER_LIABILITIES:overstated, PREPAID_AND_OTHER_ASSETS:understated; minor (<5% of total adjustment, not proposed): none.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. These proceedings involve multiple acts of accounting and disclosure fraud by Ideanomics, a publicly traded company, and its senior management. Beginning in at least 2017 and continuing through at least 2019, Ideanomics and its senior executives engaged in the following misconduct: • Ideanomics issued a false and misleading press release on November 13, 2017, in which it provided $300 million revenue guidance for fiscal year 2017.4 At the time this press release was issued, there were numerous facts known to Company management indicating that the Company would not be able to meet this guidance. • In December 2017 and March 2019, Ideanomics’s then-Chairman Bruno Wu was substantively involved in negotiating agreements between Ideanomics and Tiger Sports Media, Ltd. (“Tiger Sports”) and Beijing Financial Holdings, Ltd. (“Beijing Financial”), Hong Kong-based entities, relating to transactions that benefited Wu personally. Wu falsely told Company management that those entities were not related to him or his companies, and Company management failed to properly investigate Wu’s connection to those entities. In fact, Wu exercised control over Tiger Sports and Beijing Financial and used cash and other assets from those companies for his personal benefit. In addition,
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_ideanomi_aaer4512_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2024/33-11296.pdf|page 2] 1. These proceedings involve multiple acts of accounting and disclosure fraud by
Ideanomics, a publicly traded company, and its senior management.  Beginning in at least 2017
and continuing through at least 2019, Ideanomics and its senior executives engaged in the
following misconduct:

• Ideanomics issued a false and misleading press release on November 13, 2017, in which it
provided $300 million revenue guidance for fiscal year 2017.4  At the time this press
release was issued, there were numerous facts known to Company management indicating
that the Company would not be able to meet this guidance.

• In December 2017 and March 2019, Ideanomics’s then-Chairman Bruno Wu was
substantively involved in negotiating agreements between Ideanomics and Tiger Sports
Media, Ltd. (“Tiger Sports”) and Beijing Financial Holdings, Ltd. (“Beijing Financial”),
Hong Kong-based entities, relating to transactions that benefited Wu personally.  Wu
falsely told Company management that those entities were not related to him or his
companies, and Company management failed to properly investigate Wu’s connection to
those entities.  In fact, Wu exercised control over Tiger Sports and Beijing Financial and
used cash and other assets from those companies for his personal benefit.   In addition,
- [ev_7a5059af1da4|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/837852/000141057821000418/idex-20210630x10qa.htm|restatement table] Other current liabilities | ​ | 1,920 | ​ | 315 | ​ | 2,235
- [ev_d3c4061a27fa|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/837852/000141057821000418/idex-20210630x10qa.htm|restatement table] Other long-term liabilities | ​ | 535 | ​ | 6,740 | ​ | 7,275
- [ev_933e49d1aa3b|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/837852/000141057821000418/idex-20210630x10qa.htm|restatement table] Current portion of lease liabilities | ​ | 430 | ​ | ( 315 ) | ​ | 115
- [ev_072879f224ed|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/837852/000141057821000418/idex-20210630x10qa.htm|restatement table] Operating lease liability – long-term | ​ | 6,759 | ​ | ( 6,740 ) | ​ | 19
- [ev_29027fe614cb|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/837852/000141057821000418/idex-20210630x10qa.htm|restatement table] Other non-current assets | ​ | 516 | ​ | 6,962 | ​ | 7,478

## ex_case_imperial_aaer3485_t4 (task4) - Imperial Petroleum, Inc.
- automated flags: none
- proposed label: `[]` (UNREVIEWED draft)
- proposed explanation: No restatement table in the corrective filings searched; UNREVIEWED Task 3 draft label is NARRATIVE_DISTORTION (no booked account).
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
On September 18, 2013, the Securities and Exchange Commission charged a company in Evansville, Ind., and several executives and suppliers for posing to investors as a legitimate biodiesel production business while concealing the extensive illegal activity that accounted for 99 percent of its revenues. According to the Commission's complaint, when Imperial Petroleum purchased Middletown, Ind.-based E-Biofuels LLC as a subsidiary in 2010, E-Biofuels' owners falsely represented that they were producing renewable fuel from raw agricultural products such as soybean oil and chicken fat. E-Biofuels received significant government incentives based on its biodiesel production representations. But E-Biofuels actually used middlemen to buy finished biodiesel and portrayed those purchases in fake invoices as the raw "feedstock" needed to produce biodiesel. E-Biofuels later sold the purchased biodiesel for as high as double the price it paid for it. When Imperial's CEO Jeffrey Wilson learned that E-Biofuels was not producing biodiesel from raw materials, he allowed the scheme to continue instead of taking corrective action. Imperial's annual revenue increased from $1 million to more than $100 million and its stock price soared as the company falsely told investors that E-Biofuels was in the business of environmentally friendly biodiesel production. Imperial's stock price plummeted to less than 10 cents per share after the scheme fell apart, resulting in a market loss of approximately $60 million. The Commission's complaint filed in federal court in Indianapolis charges Imperial Petroleum and Wilson as well as three former owners of E-Biofuels â" brothers Craig and Chad Ducey of Fisher, Ind. and Brian Carmichael, who now lives in Bend, Oregon. The complaint also charges three New Jersey-based companies â" Caravan Trading LLC, Cima Green LLC, and CIMA Energy Group â" and their operators Joseph Furando and Evelyn Pattison (a/k/a Katirina Tracy) for acting as the middlemen in the scheme. They allegedly provided false and misleading documents to deceive government regulators and attract investors to Imperial. In a separate action, the U.S. Attorney's Office for the Southern District of Indiana announced criminal charges.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_imperial_aaer3485_t3_0|input_source|verified_exact|https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22800|] On September 18, 2013, the Securities and Exchange Commission charged a company in Evansville, Ind., and several executives and suppliers for posing to investors as a legitimate biodiesel production business while concealing the extensive illegal activity that accounted for 99 percent of its revenues.

According to the Commission's complaint, when Imperial Petroleum purchased Middletown, Ind.-based E-Biofuels LLC as a subsidiary in 2010, E-Biofuels' owners falsely represented that they were producing renewable fuel from raw agricultural products such as soybean oil and chicken fat. E-Biofuels received significant government incentives based on its biodiesel production representations. But E-Biofuels actually used middlemen to buy finished biodiesel and portrayed those purchases in fake invoices as the raw "feedstock" needed to produce biodiesel. E-Biofuels later sold the purchased biodiesel for as high as double the price it paid for it. When Imperial's CEO Jeffrey Wilson learned that E-Biofuels was not producing biodiesel from raw materials, he allowed the scheme to continue instead of taking corrective action. Imperial's annual revenue increased from $1 million to more than $100 million and its stock price soared as the company falsely told investors that E-Biofuels was in the business of environmentally friendly biodiesel production. Imperial's stock price plummeted to less than 10 cents per share after the scheme fell apart, resulting in a market loss of approximately $60 million.

The Commission's complaint filed in federal court in Indianapolis charges Imperial Petroleum and Wilson as well as three former owners of E-Biofuels â" brothers Craig and Chad Ducey of Fisher, Ind. and Brian Carmichael, who now lives in Bend, Oregon. The complaint also charges three New Jersey-based companies â" Caravan Trading LLC, Cima Green LLC, and CIMA Energy Group â" and their operators Joseph Furando and Evelyn Pattison (a/k/a Katirina Tracy) for acting as the middlemen in the scheme. They allegedly provided false and misleading documents to deceive government regulators and attract investors to Imperial.

In a separate action, the U.S. Attorney's Office for the Southern District of Indiana announced criminal charges.

## ex_case_jdasoftw_aaer3585_t4 (task4) - JDA Software Group, Inc.
- automated flags: none
- proposed label: `['ACCRUED_LIABILITIES_RESERVES:understated', 'DEFERRED_REVENUE:understated', 'GOODWILL_INTANGIBLES:understated', 'RECEIVABLES:understated', 'REVENUE:understated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-K filed 2012-08-06 (0001006892-12-000035): adjusted accounts ACCRUED_LIABILITIES_RESERVES:understated, DEFERRED_REVENUE:understated, GOODWILL_INTANGIBLES:understated, RECEIVABLES:understated, REVENUE:understated; minor (<5% of total adjustment, not proposed): TAX_ASSETS_LIABILITIES:understated, PREPAID_AND_OTHER_ASSETS:overstated, INCOME_TAX_EXPENSE:understated, OPERATING_EXPENSES:understated, OTHER_INCOME_EXPENSE:overstated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
During the time period from fiscal year 2008 through the third quarter of fiscal year 2011, JDA Software Group, Inc. (“JDA”), a software solutions company, materially misstated its revenue, net income, and other financial metrics in certain of its annual and quarterly reports filed with the Commission and in certain of its earnings releases. In particular, JDA failed to properly record and report revenue from its software license sales in the correct accounting periods because it did not establish vendor specific objective evidence of fair value (“VSOE”) for Managed Services and certain types of consulting arrangements sold in conjunction with its software licenses. In addition, JDA failed to accurately record and report revenues from the sale of software licenses and certain services agreements that were linked to each other. JDA’s failures in these areas were caused by inadequate internal controls surrounding revenue recognition. JDA lacked adequate revenue recognition policies and procedures and failed to identify all service-related contracts needed for VSOE testing to determine the fair value of certain services. Ultimately, in August 2012, JDA restated its financial results for fiscal years 2008 through the third quarter of fiscal year 2011, and in its restatement acknowledged, among other things, material weaknesses in its internal controls over financial reporting. By engaging in the foregoing conduct, JDA violated the reporting, books and records, and internal controls provisions of the federal securities laws, namely Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 12b-20, 13a-1, 13a-11, and 13a-13 thereunder. RESPONDENT JDA Software Group, Inc. (“JDA”), a Delaware corporation headquartered in Scottsdale, Arizona, is a leading provider of business software solutions for a broad range of industry groups ranging from foods, manufacturing, retail, government and defense contracting. In December 2012, JDA was acquired by RedPrairie, a privately held software company for approximately $1.9 billion. Both JDA and RedPrairie are owned by New Mountain Capital, LLC, a private investment company. Prior to its acquisition by RedPrairie, JDA’s common stock was registered with the Commission pursuant to Section 12(b) of the Securities Act of 1933 (“Securities Act”) and traded on the NASDAQ Global Select Market. Since JDA had stock registered under Section 12 of the Securities Act, it was required to file reports with the Commission pursuant to Sections 13(a) of the Exchange Act. [...] 1. In 1997, the American Institute of Certified Public Accountants (“AICPA”) issued Statement of Position 97-2, Software – Revenue Recognition (“SOP 97-2”), the first industry- specific GAAP guidance on revenue recognition for software and software-related products. Following the issuance of SOP 97-2, the AICPA also released numerous standards and Technical Practice Aids (“TPAs”) clarifying specific aspects of software revenue recognition. In June 2009, existing GAAP pronouncements were codified into the Accounting Standards Codification, effective for interim and annual periods ending after September 15, 2009. SOP 97-2, its related amendments and related TPAs were codified at ASC 985-605 (hereinafter “ASC 985-605”). 2. JDA’s business involved selling computer software licenses and services related to those software licenses to various customers located throughout the world. The primary related services were: (i) Managed (Hosting/Cloud) Services; (ii) Consulting Services; (iii) Post Contract Customer Support (Maintenance); and (iv) Education/Training. Managed Services involved, among other things, JDA hosting the software for customers on JDA’s servers. Consulting Services involves assisting customers in all phases of systems implementation, inclu
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_jdasoftw_aaer3585_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2014/34-73209.pdf|page 2] During the time period from fiscal year 2008 through the third quarter of fiscal year 2011,
JDA Software Group, Inc. (“JDA”), a software solutions company, materially misstated its revenue,
net income, and other financial metrics in certain of its annual and quarterly reports filed with the
Commission and in certain of its earnings releases.  In particular, JDA failed to properly record and
report revenue from its software license sales in the correct accounting periods because it did not
establish vendor specific objective evidence of fair value (“VSOE”) for Managed Services and
certain types of consulting arrangements sold in conjunction with its software licenses.  In addition,
JDA failed to accurately record and report revenues from the sale of software licenses and certain
services agreements that were linked to each other.  JDA’s failures in these areas were caused by
inadequate internal controls surrounding revenue recognition.  JDA lacked adequate revenue
recognition policies and procedures and failed to identify all service-related contracts needed for
VSOE testing to determine the fair value of certain services.

 Ultimately, in August 2012, JDA restated its financial results for fiscal years 2008 through
the third quarter of fiscal year 2011, and in its restatement acknowledged, among other things,
material weaknesses in its internal controls over financial reporting.  By engaging in the foregoing
conduct, JDA violated the reporting, books and records, and internal controls provisions of the
federal securities laws, namely Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act
and Rules 12b-20, 13a-1, 13a-11, and 13a-13 thereunder.

RESPONDENT

 JDA Software Group, Inc. (“JDA”), a Delaware corporation headquartered in Scottsdale,
Arizona, is a leading provider of business software solutions for a broad range of industry groups
ranging from foods, manufacturing, retail, government and defense contracting.  In December 2012,
JDA was acquired by RedPrairie, a privately held software company for approximately $1.9 billion.
Both JDA and RedPrairie are owned by New Mountain Capital, LLC, a private investment
company.  Prior to its acquisition by RedPrairie, JDA’s common stock was registered with the
Commission pursuant to Section 12(b) of the Securities Act of 1933 (“Securities Act”) and traded
on the NASDAQ Global Select Market.  Since JDA had stock registered under Section 12 of the
Securities Act, it was required to file reports with the Commission pursuant to Sections 13(a) of the
Exchange Act.
- [ev_case_jdasoftw_aaer3585_t3_1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2014/34-73209.pdf|page 3] 1.  In 1997, the American Institute of Certified Public Accountants (“AICPA”) issued
Statement of Position 97-2, Software – Revenue Recognition (“SOP 97-2”), the first industry-
specific GAAP guidance on revenue recognition for software and software-related products.
Following the issuance of SOP 97-2, the AICPA also released numerous standards and Technical
Practice Aids (“TPAs”) clarifying specific aspects of software revenue recognition.   In June 2009,
existing GAAP pronouncements were codified into the Accounting Standards Codification,
effective for interim and annual periods ending after September 15, 2009.  SOP 97-2, its related
amendments and related TPAs were codified at ASC 985-605 (hereinafter “ASC 985-605”).
2. JDA’s business involved selling computer software licenses and services related to
those software licenses to various customers located throughout the world.  The primary related
services were: (i) Managed (Hosting/Cloud) Services; (ii) Consulting Services; (iii) Post Contract
Customer Support (Maintenance); and (iv) Education/Training.  Managed Services involved,
among other things, JDA hosting the software for customers on JDA’s servers.  Consulting
Services involves assisting customers in all phases of systems implementation, inclu
- [ev_1411b17403a9|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1006892/000100689212000035/jdas-12312011x10xk.htm|restatement table] Accrued expenses and other liabilities | 84,256 | 3,772 | 88,028
- [ev_a0ae05c72ccf|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1006892/000100689212000035/jdas-12312011x10xk.htm|restatement table] Other non-current liabilities | — | 284 | 284
- [ev_4ac771b2dd75|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1006892/000100689212000035/jdas-12312011x10xk.htm|restatement table] Accounts payable | 11,397 | 542 | 11,939
- [ev_53f6b7319999|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1006892/000100689212000035/jdas-12312011x10xk.htm|restatement table] Accrued expenses and other liabilities | (4,622 | ) | (1,916 | ) | (6,538 | )
- [ev_78440bbdaae8|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1006892/000100689212000035/jdas-12312011x10xk.htm|restatement table] Deferred revenue — current portion | 88,055 | 27,849 | 115,904
- [ev_b0dbd68180bf|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1006892/000100689212000035/jdas-12312011x10xk.htm|restatement table] Deferred revenue — long-term portion | 9,090 | 6,385 | 15,475
- [ev_1d675c81f4a1|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1006892/000100689212000035/jdas-12312011x10xk.htm|restatement table] Deferred revenue | (22,322 | ) | 22,845 | 523
- [ev_17f30ea3a269|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1006892/000100689212000035/jdas-12312011x10xk.htm|restatement table] Goodwill and other intangible assets (2) | 282,489 | (1,227 | ) | 281,262 | 311,355 | (1,219 | ) | 310,136
- [ev_56d980864099|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1006892/000100689212000035/jdas-12312011x10xk.htm|restatement table] Goodwill | 226,863 | 4,514 | 231,377
- [ev_6c36b2cfa770|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1006892/000100689212000035/jdas-12312011x10xk.htm|restatement table] Increase of goodwill recorded in acquisitions | $ | 91,588 | $ | 5,741 | $ | 97,329
- [ev_91b93b6f64c6|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1006892/000100689212000035/jdas-12312011x10xk.htm|restatement table] Accounts receivable, net | 102,118 | 8,924 | 111,042
- [ev_6a442dee0657|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1006892/000100689212000035/jdas-12312011x10xk.htm|restatement table] Accounts receivable | (2,613 | ) | (3,321 | ) | (5,934 | )
- [ev_63b7e570245e|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1006892/000100689212000035/jdas-12312011x10xk.htm|restatement table] Product revenues | 268,122 | 6,796 | 274,918
- [ev_a3b4b9a3f419|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1006892/000100689212000035/jdas-12312011x10xk.htm|restatement table] Service revenues | 117,678 | (1,628 | ) | 116,050
- [ev_1e8640ce1a9d|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1006892/000100689212000035/jdas-12312011x10xk.htm|restatement table] Cost of product revenues | 50,326 | (59 | ) | 50,267
- [ev_788d5846853f|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1006892/000100689212000035/jdas-12312011x10xk.htm|restatement table] Cost of service revenues | 95,345 | (187 | ) | 95,158

## ex_case_keyuanpe_aaer3447_t4 (task4) - Keyuan Petrochemicals, Inc.
- automated flags: none
- proposed label: `[]` (UNREVIEWED draft)
- proposed explanation: No restatement table in the corrective filings searched; UNREVIEWED Task 3 draft label is NARRATIVE_DISTORTION (no booked account).
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
The Securities and Exchange Commission ("Commission") today charged Keyuan Petrochemicals, Inc., a China-based issuer formed through a reverse merger in April 2010, with violations of the anti-fraud, reporting, books and records, and internal control provisions of the federal securities laws. The SEC further charged Aichun Li, Keyuan's former Chief Financial Officer, with aiding and abetting Keyuan's reporting and books and records violations and for failing to implement internal accounting controls. Keyuan and Li have agreed to settle the SEC's claims against them. According to the SEC's complaint, between May 2010 and January 2011, in what was its first year as a U.S. public company, Keyuan systematically failed to disclose in its SEC filings numerous material related party transactions, as required by U.S. Generally Accepted Accounting Principles ("GAAP") and Commission rules and regulations. The related parties included the company's three founding and controlling shareholders, including its current Chief Executive Officer, entities controlled by or affiliated with these persons, and entities controlled by Keyuan's management or their family members. The related party transactions included sales of products, purchases of raw materials, loan guarantees, and short term financing. Keyuan also operated an off-balance sheet cash account that was kept off the company's books by the former Vice President of Accounting. The account was used to pay for various items, including cash bonuses for senior officers and reimbursements to the CEO for business expenses, including travel, entertainment, and rent for an apartment. The account was also used to fund giftsâ"both cash and non-cashâ"for Chinese government officials. By failing to properly record these transactions on the company's books and records, the company misstated its reported balances in its financial statements filed with the Commission. The SEC further alleges that Keyuan's then-CFO Aichun Li, a resident of North Carolina, played a role in the company's failure to disclose the related party transactions. Li was hired to ensure the company's compliance with U.S. accounting and financial reporting regulations, and she received information and encountered red flags that should have indicated that the company was not properly identifying or disclosing related party transactions. Despite such knowledge, Li signed Keyuan's registration statements and quarterly reports that failed to disclose material related party transactions.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_keyuanpe_aaer3447_t3_0|input_source|verified_exact|https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22627|] The Securities and Exchange Commission ("Commission") today charged Keyuan Petrochemicals, Inc., a China-based issuer formed through a reverse merger in April 2010, with violations of the anti-fraud, reporting, books and records, and internal control provisions of the federal securities laws. The SEC further charged Aichun Li, Keyuan's former Chief Financial Officer, with aiding and abetting Keyuan's reporting and books and records violations and for failing to implement internal accounting controls. Keyuan and Li have agreed to settle the SEC's claims against them.

According to the SEC's complaint, between May 2010 and January 2011, in what was its first year as a U.S. public company, Keyuan systematically failed to disclose in its SEC filings numerous material related party transactions, as required by U.S. Generally Accepted Accounting Principles ("GAAP") and Commission rules and regulations. The related parties included the company's three founding and controlling shareholders, including its current Chief Executive Officer, entities controlled by or affiliated with these persons, and entities controlled by Keyuan's management or their family members. The related party transactions included sales of products, purchases of raw materials, loan guarantees, and short term financing.

Keyuan also operated an off-balance sheet cash account that was kept off the company's books by the former Vice President of Accounting. The account was used to pay for various items, including cash bonuses for senior officers and reimbursements to the CEO for business expenses, including travel, entertainment, and rent for an apartment. The account was also used to fund giftsâ"both cash and non-cashâ"for Chinese government officials. By failing to properly record these transactions on the company's books and records, the company misstated its reported balances in its financial statements filed with the Commission.

The SEC further alleges that Keyuan's then-CFO Aichun Li, a resident of North Carolina, played a role in the company's failure to disclose the related party transactions. Li was hired to ensure the company's compliance with U.S. accounting and financial reporting regulations, and she received information and encountered red flags that should have indicated that the company was not properly identifying or disclosing related party transactions. Despite such knowledge, Li signed Keyuan's registration statements and quarterly reports that failed to disclose material related party transactions.

## ex_case_khc_aaer4248_t4 (task4) - The Kraft Heinz Company
- automated flags: none
- proposed label: `['ACCRUED_LIABILITIES_RESERVES:understated', 'COST_OF_REVENUE:understated', 'OPERATING_EXPENSES:understated', 'OTHER_INCOME_EXPENSE:understated', 'REVENUE:overstated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-K filed 2019-06-07 (0001637459-19-000049): adjusted accounts ACCRUED_LIABILITIES_RESERVES:understated, COST_OF_REVENUE:understated, OPERATING_EXPENSES:understated, OTHER_INCOME_EXPENSE:understated, REVENUE:overstated; minor (<5% of total adjustment, not proposed): INCOME_TAX_EXPENSE:overstated, PROPERTY_EQUIPMENT:overstated, DEBT_AND_OTHER_LIABILITIES:overstated, TAX_ASSETS_LIABILITIES:overstated, INVENTORY:overstated, PREPAID_AND_OTHER_ASSETS:understated, RECEIVABLES:understated, GOODWILL_INTANGIBLES:overstated, IMPAIRMENT_WRITEDOWN:overstated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
This matter concerns a multi-year expense management scheme by KHC’s procurement division to improperly reduce KHC’s cost of goods sold and achieve cost savings that were externally touted to the market and internally tied to performance-based targets. The misconduct resulted in KHC reporting inflated earnings before interest, taxes, depreciation and amortization (“EBITDA”), a key performance metric for investors. [...] In accordance with accounting principles generally accepted in the United States (“Generally Accepted Accounting Principles” or “U.S. GAAP”), if the upfront cash and discounts are tied to future commitments, then the expense savings must be recognized over the period the future obligations are satisfied. Procurement division employees, however, negotiated and maintained false and misleading supplier contracts that made it appear as if expense savings were provided in exchange for past or same-year events performed by KHC, when, in reality, they were upfront payments in exchange for a future benefit from KHC, in order to improperly recognize costs savings prematurely. [...] Over the Relevant Period, KHC entered into approximately 59 transactions which were improperly recognized as a result of the false and misleading documentation negotiated and generated by procurement division employees. Had these transactions been properly documented and accounted for, KHC’s cost of goods sold during that period would have been approximately $50 million higher than reported.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_khc_aaer4248_khc_a|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf|page 2] This matter concerns a multi-year expense management scheme by KHC’s procurement division to improperly reduce KHC’s cost of goods sold and achieve cost savings that were externally touted to the market and internally tied to performance-based targets. The misconduct resulted in KHC reporting inflated earnings before interest, taxes, depreciation and amortization (“EBITDA”), a key performance metric for investors.
- [ev_case_khc_aaer4248_khc_b|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf|page 2] In accordance with accounting principles generally accepted in the United States (“Generally Accepted Accounting Principles” or “U.S. GAAP”), if the upfront cash and discounts are tied to future commitments, then the expense savings must be recognized over the period the future obligations are satisfied. Procurement division employees, however, negotiated and maintained false and misleading supplier contracts that made it appear as if expense savings were provided in exchange for past or same-year events performed by KHC, when, in reality, they were upfront payments in exchange for a future benefit from KHC, in order to improperly recognize costs savings prematurely.
- [ev_case_khc_aaer4248_khc_c|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf|page 2] Over the Relevant Period, KHC entered into approximately 59 transactions which were improperly recognized as a result of the false and misleading documentation negotiated and generated by procurement division employees. Had these transactions been properly documented and accounted for, KHC’s cost of goods sold during that period would have been approximately $50 million higher than reported.
- [ev_ac66ba58e629|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Trade payables | 4,449 | (87 | ) | (d)(g) | 4,362
- [ev_78707f0539d4|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Other current liabilities | 1,381 | 108 | (a)(d)(g) | 1,489
- [ev_b6a652803951|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Other non-current liabilities | 1,017 | 71 | (a) | 1,088
- [ev_83c8fd9207a8|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Trade payables | 4,312 | (74 | ) | (g) | 4,238
- [ev_cc89d2d038c8|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Other current liabilities | 1,082 | 149 | (a)(g) | 1,231
- [ev_47ae34aa7c22|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Cost of products sold | 16,529 | (44 | ) | (a)(b)(c)(g) | 16,485 | 558 | 17,043
- [ev_a5cb5e1cf0bf|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Cost of products sold | 16,901 | (116 | ) | (a)(c)(g) | 16,785 | 369 | 17,154
- [ev_b654f3fbda00|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Cost of products sold | 12,651 | 21 | (a)(b)(g) | 12,672
- [ev_a055c79361c8|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Cost of products sold | 4,321 | 22 | (a)(b)(g) | 4,343
- [ev_67926290f37a|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Cost of products sold | 8,380 | 3 | (a)(b)(g) | 8,383
- [ev_0d1c78b15f3e|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Selling, general and administrative expenses, excluding impairment losses | 2,881 | (32 | ) | (c)(g) | 2,849 | 78 | 2,927
- [ev_f21e7ad4e205|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Selling, general and administrative expenses | 2,930 | (32 | ) | 2,898 | 78 | 2,976
- [ev_1ad0b4f37891|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Selling, general and administrative expenses, excluding impairment losses | 3,444 | (5 | ) | (c)(g) | 3,439 | 88 | 3,527
- [ev_2b1908095cb2|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Selling, general and administrative expenses | 3,444 | 13 | 3,457 | 88 | 3,545
- [ev_74e6e7bc1653|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Accrued marketing | 680 | 9 | (g) | 689
- [ev_430f08437801|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Other expense/(income), net | 9 | — | 9 | (636 | ) | (627 | )
- [ev_47327de2209a|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Other expense/(income), net | (15 | ) | — | (g) | (15 | ) | (457 | ) | (472 | )
- [ev_9d2c81957b91|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Interest expense | 962 | (3 | ) | (b)(g) | 959
- [ev_e69bfc7eab1c|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Interest expense | 318 | (2 | ) | (b)(g) | 316
- [ev_cddeaab237fc|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Interest expense | 635 | (2 | ) | (b)(g) | 633
- [ev_4b069b32e84f|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Net sales | $ | 26,232 | $ | (156 | ) | (c)(g) | $ | 26,076 | $ | — | $ | 26,076
- [ev_068adb6b4740|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Net sales | $ | 26,487 | $ | (187 | ) | (c)(g) | $ | 26,300 | $ | — | $ | 26,300
- [ev_f9c76b345df0|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Net sales | $ | 19,368 | $ | 9 | (g) | $ | 19,377
- [ev_18a2b75e1465|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Net sales | $ | 6,686 | $ | 4 | (g) | $ | 6,690
- [ev_e0eaa84084d0|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|restatement table] Net sales | $ | 12,990 | $ | 4 | (g) | $ | 12,994

## ex_case_l3techno_aaer3844_t4 (task4) - L3 Technologies, Inc.
- automated flags: none
- proposed label: `['ACCRUED_LIABILITIES_RESERVES:overstated', 'INCOME_TAX_EXPENSE:overstated', 'PREPAID_AND_OTHER_ASSETS:understated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-Q/A filed 2014-10-10 (0001193125-14-368908): adjusted accounts ACCRUED_LIABILITIES_RESERVES:overstated, INCOME_TAX_EXPENSE:overstated, PREPAID_AND_OTHER_ASSETS:understated; minor (<5% of total adjustment, not proposed): TAX_ASSETS_LIABILITIES:understated, RECEIVABLES:overstated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. These proceedings arise out of L3’s failure to maintain books, records and accounts that accurately reflected the transaction and dispositions of its assets, and for failing to maintain a sufficient system of internal accounting controls. These failures relate to L3’s Army Sustainment Division (“ASD”) improperly recording $17.9 million in revenue at the time based on invoices associated with unresolved claims against the U.S. Army that were created in L3’s internal accounting system but not delivered to the customer. 2. Employees aware of creating these invoices immediately reported concerns regarding potential violations of L3’s accounting policies and internal accounting controls to L3’s internal ethics department, which undertook a prompt review. But the review was not conducted in a sufficient and effective manner due in part to a failure by ethics investigators to adequately understand the billing process involved and their misinterpretation of statements made by witnesses. 3. As a consequence, it was not until June 2014 that L3 discovered the invoices that ASD had created in connection with unresolved claims but that had not been delivered. Based on a subsequent internal investigation, L3 concluded it had material weaknesses in its Internal Control Over Financial Reporting (“ICFR”) for the fiscal year ended December 31, 2013 and the end of the fiscal quarter ended March 28, 2014, and the company revised its financial statements from 2011 through 2014. RESPONDENT 4. L3, a Delaware corporation based in New York, New York, is a prime contractor for various foreign and U.S. Government agencies, including the U.S. Department of Defense. L3’s securities are registered with the Commission pursuant to Section 12(b) of the Exchange Act, and its securities trade on the New York Stock Exchange under the symbol LLL. FACTS The C-12 Contract 5. L3 contracted to maintain, through its subsidiary Vertex and later ASD, a fleet of approximately 100 fixed-wing C-12 airplanes for the U.S. Army at bases in the United States and around the world pursuant to a contract referred to as the “C-12 Contract.” The C-12 Contract had an approximately five-year term, commencing on June 2, 2010, and ending on January 31, 2015. In 2013, executives at ASD, the L3 division that managed the contract, realized that it had low margins, and in mid-2013, they realized that the contract was projected to lose money for the fiscal [...] 6. In or around August 2013, executives at ASD developed a “Revenue Recovery Initiative,” which had the purpose of identifying work performed under the C-12 Contract but that had not been billed to the U.S. Army, and then developing a plan to bill the U.S. Army for that work. By November 2013, ASD determined that approximately $50 million in work had been performed on the C-12 Contract but not billed. 7. Because of the complicated nature of the services performed under the contract, and the need for the U.S. Army to verify the work performed, L3 and the U.S. Army did not reach an agreement on payment of the unbilled items by the end of 2013. Creation of Invoices 8. Facing pressure from certain supervisors, in December 2013, the VP of Finance at ASD requested that certain ASD employees generate approximately 69 invoices on performed but unbilled work related to the C-12 Contract, but refrain from delivering them to the U.S. Army. ASD recognized an additional $17.9 million in revenue at the time based on the undelivered invoices, enabling ASD to barely satisfy the target required in order to qualify for management incentive bonuses. 9. L3’s revenue reco
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_l3techno_aaer3844_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2017/34-79772.pdf|page 2] 1. These proceedings arise out of L3’s failure to maintain books, records and accounts
that accurately reflected the transaction and dispositions of its assets, and for failing to maintain a
sufficient system of internal accounting controls.  These failures relate to L3’s Army Sustainment
Division (“ASD”) improperly recording $17.9 million in revenue at the time based on invoices
associated with unresolved claims against the U.S. Army that were created in L3’s internal
accounting system but not delivered to the customer.
2. Employees aware of creating these invoices immediately reported concerns
regarding potential violations of L3’s accounting policies and internal accounting controls to L3’s
internal ethics department, which undertook a prompt review.  But the review was not conducted in
a sufficient and effective manner due in part to a failure by ethics investigators to adequately
understand the billing process involved and their misinterpretation of statements made by
witnesses.
3. As a consequence, it was not until June 2014 that L3 discovered the invoices that
ASD had created in connection with unresolved claims but that had not been delivered.  Based on a
subsequent internal investigation, L3 concluded it had material weaknesses in its Internal Control
Over Financial Reporting (“ICFR”) for the fiscal year ended December 31, 2013 and the end of the
fiscal quarter ended March 28, 2014, and the company revised its financial statements from 2011
through 2014.
RESPONDENT
4. L3, a Delaware corporation based in New York, New York, is a prime contractor
for various foreign and U.S. Government agencies, including the U.S. Department of Defense.
L3’s securities are registered with the Commission pursuant to Section 12(b) of the Exchange Act,
and its securities trade on the New York Stock Exchange under the symbol LLL.
FACTS
The C-12 Contract
5. L3 contracted to maintain, through its subsidiary Vertex and later ASD, a fleet of
approximately 100 fixed-wing C-12 airplanes for the U.S. Army at bases in the United States and
around the world pursuant to a contract referred to as the “C-12 Contract.”  The C-12 Contract had
an approximately five-year term, commencing on June 2, 2010, and ending on January 31, 2015.
In 2013, executives at ASD, the L3 division that managed the contract, realized that it had low
margins, and in mid-2013, they realized that the contract was projected to lose money for the fiscal
- [ev_case_l3techno_aaer3844_t3_1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2017/34-79772.pdf|page 3] 6. In or around August 2013, executives at ASD developed a “Revenue Recovery
Initiative,” which had the purpose of identifying work performed under the C-12 Contract but that
had not been billed to the U.S. Army, and then developing a plan to bill the U.S. Army for that
work.  By November 2013, ASD determined that approximately $50 million in work had been
performed on the C-12 Contract but not billed.
7. Because of the complicated nature of the services performed under the contract, and
the need for the U.S. Army to verify the work performed, L3 and the U.S. Army did not reach an
agreement on payment of the unbilled items by the end of 2013.
Creation of Invoices
8. Facing pressure from certain supervisors, in December 2013, the VP of Finance at
ASD requested that certain ASD employees generate approximately 69 invoices on performed but
unbilled work related to the C-12 Contract, but refrain from delivering them to the U.S. Army.
ASD recognized an additional $17.9 million in revenue at the time based on the undelivered
invoices, enabling ASD to barely satisfy the target required in order to qualify for management
incentive bonuses.
9. L3’s revenue reco
- [ev_9d0183b8d5dd|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1039101/000119312514368908/d778750d10qa.htm|restatement table] Accrued employment costs | (12 | ) | 2 | (10 | )
- [ev_94892fdf1bf6|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1039101/000119312514368908/d778750d10qa.htm|restatement table] Accrued expenses | (49 | ) | (2 | ) | (51 | )
- [ev_30fec8f615c7|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1039101/000119312514368908/d778750d10qa.htm|restatement table] Other current liabilities | (8 | ) | 2 | (6 | )
- [ev_9dd36b5fd599|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1039101/000119312514368908/d778750d10qa.htm|restatement table] Accounts payable, trade | 105 | (11 | ) | 94
- [ev_1b7c15cdb9d8|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1039101/000119312514368908/d778750d10qa.htm|restatement table] Accrued employment costs | 13 | 4 | 17
- [ev_f1ce3e206730|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1039101/000119312514368908/d778750d10qa.htm|restatement table] Provision for income taxes | (79 | ) | 4 | — | (3 | ) | (78 | )
- [ev_4c458d16b1be|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1039101/000119312514368908/d778750d10qa.htm|restatement table] Income taxes | 38 | (10 | ) | 28
- [ev_f5ca524e84e6|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1039101/000119312514368908/d778750d10qa.htm|restatement table] Other assets | (4 | ) | (6 | ) | (10 | )
- [ev_4ee0bcbe7b8b|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1039101/000119312514368908/d778750d10qa.htm|restatement table] Other assets | 49 | (2 | ) | 47

## ex_case_lordstow_aaer4490_t4 (task4) - Lordstown Motors Corp.
- automated flags: none
- proposed label: `[]` (UNREVIEWED draft)
- proposed explanation: No restatement table in the corrective filings searched; UNREVIEWED Task 3 draft label is NARRATIVE_DISTORTION (no booked account).
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
SUMMARY These proceedings arise from misrepresentations by Lordstown and its former Chairman and CEO, Steve Burns, about the company’s plans to develop the first full-size electric pickup truck called the Endurance during and after the process of taking the company public. Lordstown, founded by Burns in 2019, became publicly traded in October 2020 through a merger with a special purpose acquisition company (“SPAC”) called DiamondPeak Holdings Corporation (“DiamondPeak”). During and after the merger, which raised approximately $675 million from investors, Lordstown and Burns made materially false and misleading statements about Lordstown’s business in SEC filings and other public statements. These statements told investors that Lordstown would be first-to-market with a viable electric pickup truck targeted for the commercial fleet market, and Lordstown already had an established base of customer demand evidenced by tens of thousands of “pre-orders” from commercial fleet customers. Knowing that this first-mover advantage would be critical to the company’s success, Lordstown and Burns misrepresented the true nature of the pre-orders for the truck, whether Lordstown had access to the key parts it needed to make the truck, and when the company would be able to deliver the truck to customers. Lordstown also filed financial statements audited by a purportedly independent accounting firm when that firm was not in fact independent under the relevant audit standards. As a private company, in early 2020, Lordstown engaged Clark Schaefer Hackett & Co., (“CSH”) to audit its 2019 financial statements under Generally Accepted Auditing Standards (“GAAS”), and to provide non-audit services by assisting management in preparing the financial statements and performing bookkeeping services. Later in the year, CSH audited the same 2019 financials under Public Company Accounting Oversight Board (“PCAOB”) standards. CSH violated SEC rules and independence standards by auditing the financial statements while providing prohibited bookkeeping services to Lordstown during the same audit and professional engagement period. In connection with the above material misstatements and omissions, and failure to file financial statements audited by an independent auditor, Lordstown violated Sections 17(a)(2) and 17(a)(3) of the Securities Act, Sections 13(a) and 14(a) of the Exchange Act and Rules 12b-20, 13a-11, and 14a-3 thereunder.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_lordstow_aaer4490_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2024/33-11274.pdf|page 2] SUMMARY

 These proceedings arise from misrepresentations by Lordstown and its former Chairman
and CEO, Steve Burns, about the company’s plans to develop the first full-size electric pickup
truck called the Endurance during and after the process of taking the company public.
Lordstown, founded by Burns in 2019, became publicly traded in October 2020 through a merger
with a special purpose acquisition company (“SPAC”) called DiamondPeak Holdings
Corporation (“DiamondPeak”). During and after the merger, which raised approximately $675
million from investors, Lordstown and Burns made materially false and misleading statements
about Lordstown’s business in SEC filings and other public statements. These statements told
investors that Lordstown would be first-to-market with a viable electric pickup truck targeted for
the commercial fleet market, and Lordstown already had an established base of customer demand
evidenced by tens of thousands of “pre-orders” from commercial fleet customers. Knowing that
this first-mover advantage would be critical to the company’s success, Lordstown and Burns
misrepresented the true nature of the pre-orders for the truck, whether Lordstown had access to
the key parts it needed to make the truck, and when the company would be able to deliver the
truck to customers.

Lordstown also filed financial statements audited by a purportedly independent
accounting firm when that firm was not in fact independent under the relevant audit standards.
As a private company, in early 2020, Lordstown engaged Clark Schaefer Hackett & Co.,
(“CSH”) to audit its 2019 financial statements under Generally Accepted Auditing Standards
(“GAAS”), and to provide non-audit services by assisting management in preparing the financial
statements and performing bookkeeping services. Later in the year, CSH audited the same 2019
financials under Public Company Accounting Oversight Board (“PCAOB”) standards. CSH
violated SEC rules and independence standards by auditing the financial statements while
providing prohibited bookkeeping services to Lordstown during the same audit and professional
engagement period.

In connection with the above material misstatements and omissions, and failure to file
financial statements audited by an independent auditor, Lordstown violated Sections 17(a)(2) and
17(a)(3) of the Securities Act, Sections 13(a) and 14(a) of the Exchange Act and Rules 12b-20,
13a-11, and 14a-3 thereunder.

## ex_case_malvernb_aaer4441_t4 (task4) - Malvern Bancorp, Inc.
- automated flags: none
- proposed label: `['ACCRUED_LIABILITIES_RESERVES:overstated', 'LOANS_AND_ALLOWANCE:understated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-Q/A filed 2020-04-16 (0001564590-20-016966): adjusted accounts ACCRUED_LIABILITIES_RESERVES:overstated, LOANS_AND_ALLOWANCE:understated; minor (<5% of total adjustment, not proposed): none.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. Between December 2017 and February 2021 (“Relevant Period”), Malvern repeatedly failed to timely recognize and appropriately account for issues related to several large commercial real estate loans resulting in material misstatements of Malvern’s financial statements for several quarters. Gangemi was Malvern’s Chief Financial Officer and principal accounting officer and reviewed and approved Malvern’s accounting that was improper. During the Relevant Period, Malvern failed to properly account for troubled debt restructurings, loan impairments and charge-offs, and impairment of other real estate owned. This led to Malvern’s restatement of its financial statements in its amended Form 10-Q for the quarter-ended December 31, 2019 and in its amended Form 10-K for the fiscal year-ended September 30, 2020. Throughout the Relevant Period, Malvern’s books and records with respect to these loans were inaccurate and its related internal accounting controls were ineffective. 2. Gangemi knew or should have known information indicating that Malvern’s accounting for the assets was incorrect. As Chief Financial Officer and principal accounting officer, Gangemi also failed to maintain accurate books and records and implement effective internal controls over financial reporting. 3. As a result of this conduct, Malvern violated Section 17(a)(2) and 17(a)(3) of the Securities Act, Section 13(a) of the Exchange Act and Rules 12b-20, 13a-1, 13a-11, and 13a-13 thereunder, and Section 13(b)(2)(A) and 13(b)(2)(B) of the Exchange Act. Gangemi caused Malvern’s violations. RESPONDENTS 4. Malvern Bancorp, Inc. (“Malvern”) was a corporation with its headquarters in Paoli,
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_malvernb_aaer4441_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2023/33-11223.pdf|page 2] 1. Between December 2017 and February 2021 (“Relevant Period”), Malvern
repeatedly failed to timely recognize and appropriately account for issues related to several large
commercial real estate loans resulting in material misstatements of Malvern’s financial statements
for several quarters. Gangemi was Malvern’s Chief Financial Officer and principal accounting
officer and reviewed and approved Malvern’s accounting that was improper. During the Relevant
Period, Malvern failed to properly account for troubled debt restructurings, loan impairments and
charge-offs, and impairment of other real estate owned. This led to Malvern’s restatement of its
financial statements in its amended Form 10-Q for the quarter-ended December 31, 2019 and in its
amended Form 10-K for the fiscal year-ended September 30, 2020. Throughout the Relevant
Period, Malvern’s books and records with respect to these loans were inaccurate and its related
internal accounting controls were ineffective.
2. Gangemi knew or should have known information indicating that Malvern’s
accounting for the assets was incorrect. As Chief Financial Officer and principal accounting
officer, Gangemi also failed to maintain accurate books and records and implement effective
internal controls over financial reporting.
3. As a result of this conduct, Malvern violated Section 17(a)(2) and 17(a)(3) of the
Securities Act, Section 13(a) of the Exchange Act and Rules 12b-20, 13a-1, 13a-11, and 13a-13
thereunder, and Section 13(b)(2)(A) and 13(b)(2)(B) of the Exchange Act. Gangemi caused
Malvern’s violations.
RESPONDENTS
4. Malvern Bancorp, Inc. (“Malvern”) was a corporation with its headquarters in Paoli,
- [ev_478f5c17a995|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1550603/000156459020016966/mlvf-10qa_20191231.htm|restatement table] Other liabilities | 7,284 | (457 | ) | 6,827
- [ev_6792d2a7669f|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1550603/000156459020016966/mlvf-10qa_20191231.htm|restatement table] Loans receivable, net of allowance for loan losses of $ 9,962 and $10,095, respectively | $ | 994,803 | $ | (2,174 | ) | $ | 992,629

## ex_case_manitexi_aaer4177_t4 (task4) - Manitex International, Inc.
- automated flags: none
- proposed label: `['ACCRUED_LIABILITIES_RESERVES:understated', 'INVENTORY:understated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-Q/A filed 2018-04-03 (0001564590-18-007546): adjusted accounts ACCRUED_LIABILITIES_RESERVES:understated, INVENTORY:understated; minor (<5% of total adjustment, not proposed): PREPAID_AND_OTHER_ASSETS:understated, OTHER_INCOME_EXPENSE:understated, RECEIVABLES:overstated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This matter involves financial and accounting fraud by senior officers and employees at Manitex, a publicly-traded company that manufactures and distributes cranes, forklifts and other heavy equipment and machinery. During downturns in Manitex’s business, certain of Manitex’s officers and employees engaged in two distinct, fraudulent schemes involving the use of related party entities to engage in fraudulent accounting practices. The first fraud was perpetrated by Andrew Rooke (“Rooke”), Manitex’s former Chief Operating Officer (“COO”), and Stephen Harrison (“Harrison”), the former general manager of Manitex’s Crane & Machinery subsidiary. The second fraud, which resulted in a restatement, involved Rooke, Harrison and Michael Schneider (“Schneider”), Manitex’s former Controller and Chief Financial Officer (“CFO”). As a result of the two schemes, Manitex issued materially misstated financial statements in its public filings for every period from at least the fourth quarter of 2014 through the second quarter of 2017. 2. In the first scheme, Manitex improperly accounted for and misled its outside auditor about its contributions of purported inventory from one of its subsidiaries to Lift Ventures, LLC (“Lift Ventures”), a joint venture created on December 16, 2014. Beginning in approximately January 2014, Rooke and Harrison created false inventory lists and shipping documents which were provided to Manitex’s outside auditor to cover up a $1.39 million inventory shortfall at one of Manitex’s subsidiaries. Subsequently, at Rooke’s direction, Manitex purportedly contributed the $1.39 million in nonexistent inventory to Lift Ventures, a joint venture Rooke and Manitex created with three foreign partners, and it was recorded on Manitex’s books as a non-marketable equity investment. As a result, Manitex overstated its 2014 operating income by approximately 11% and pre-tax income by approximately 15%. Manitex continued to list its contribution to Lift Ventures at or close to its full value in its periodic filings with the Commission until September 2016. 3. In the second scheme, Manitex improperly recognized revenue on and misled its auditor about approximately $12 million in purported “bill and hold” sales of cranes to S.V.W. Crane Equipment Company (“SVW”). In March 2016, Manitex approached SVW to enter into an agreement to purchase Manitex cranes and rent them to third parties. SVW had no operations, revenue, or significant assets, and did not have the financial ability to obtain financing or otherwise pay for or store the cranes purchased from Manitex. At Rooke’s direction, Harrison took charge of the SVW relationship, secured the financing for SVW’s crane purchases, and, on behalf of Manitex, guaranteed the financing for the cranes. Harrison, in consultation with Rooke, then created a purported financing subsidiary for SVW called Rental Consulting Services Company (“RCSC”), to conceal the fact that Manitex was making the financing payments. In order to make the payments, Harrison created a series of fraudulent invoices on RCSC letterhead for fictitious services that RCSC purportedly provided to Manitex. Schneider approved the payments although [...] 4. As a result of the conduct described above, Manitex violated Section 17(a) of the Securities Act, Sections 10(b), 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 10b-5, 12b-20, 13a-1, and 13a-13 thereunder. RESPONDENT 5. Manitex International,
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_manitexi_aaer4177_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2020/33-10860.pdf|page 2] 1. This matter involves financial and accounting fraud by senior officers and
employees at Manitex, a publicly-traded company that manufactures and distributes cranes,
forklifts and other heavy equipment and machinery.  During downturns in Manitex’s business,
certain of Manitex’s officers and employees engaged in two distinct, fraudulent schemes involving
the use of related party entities to engage in fraudulent accounting practices.  The first fraud was
perpetrated by Andrew Rooke (“Rooke”), Manitex’s former Chief Operating Officer (“COO”), and
Stephen Harrison (“Harrison”), the former general manager of Manitex’s Crane & Machinery
subsidiary.  The second fraud, which resulted in a restatement, involved Rooke, Harrison and
Michael Schneider (“Schneider”), Manitex’s former Controller and Chief Financial Officer
(“CFO”).  As a result of the two schemes, Manitex issued materially misstated financial statements
in its public filings for every period from at least the fourth quarter of 2014 through the second
quarter of 2017.
2. In the first scheme, Manitex improperly accounted for and misled its outside auditor
about its contributions of purported inventory from one of its subsidiaries to Lift Ventures, LLC
(“Lift Ventures”), a joint venture created on December 16, 2014.  Beginning in approximately
January 2014, Rooke and Harrison created false inventory lists and shipping documents which
were provided to Manitex’s outside auditor to cover up a $1.39 million inventory shortfall at one of
Manitex’s subsidiaries.  Subsequently, at Rooke’s direction, Manitex purportedly contributed the
$1.39 million in nonexistent inventory to Lift Ventures, a joint venture Rooke and Manitex created
with three foreign partners, and it was recorded on Manitex’s books as a non-marketable equity
investment.  As a result, Manitex overstated its 2014 operating income by approximately 11% and
pre-tax income by approximately 15%.  Manitex continued to list its contribution to Lift Ventures
at or close to its full value in its periodic filings with the Commission until September 2016.
3. In the second scheme, Manitex improperly recognized revenue on and misled its
auditor about approximately $12 million in purported “bill and hold” sales of cranes to S.V.W.
Crane Equipment Company (“SVW”).  In March 2016, Manitex approached SVW to enter into an
agreement to purchase Manitex cranes and rent them to third parties.  SVW had no operations,
revenue, or significant assets, and did not have the financial ability to obtain financing or otherwise
pay for or store the cranes purchased from Manitex.  At Rooke’s direction, Harrison took charge of
the SVW relationship, secured the financing for SVW’s crane purchases, and, on behalf of
Manitex, guaranteed the financing for the cranes.  Harrison, in consultation with Rooke, then
created a purported financing subsidiary for SVW called Rental Consulting Services Company
(“RCSC”), to conceal the fact that Manitex was making the financing payments.  In order to make
the payments, Harrison created a series of fraudulent invoices on RCSC letterhead for fictitious
services that RCSC purportedly provided to Manitex.  Schneider approved the payments although
- [ev_case_manitexi_aaer4177_t3_1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2020/33-10860.pdf|page 3] 4. As a result of the conduct described above, Manitex violated Section 17(a) of the
Securities Act, Sections 10(b), 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules
10b-5, 12b-20, 13a-1, and 13a-13 thereunder.
RESPONDENT
5. Manitex International,
- [ev_59732d1a22c7|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1302028/000156459018007546/mntx-10qa_20170630.htm|restatement table] Notes payable—short term | $ | 28,972 | $ | 1,796 | $ | — | $ | 74 | $ | — | $ | (140 | ) | $ | — | $ | — | $ | — | $ | — | $ | 30,702
- [ev_dd9e70c6ac9d|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1302028/000156459018007546/mntx-10qa_20170630.htm|restatement table] Accounts payable | 40,847 | — | — | — | — | — | — | — | — | 156 | 41,003
- [ev_73fefce53bc8|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1302028/000156459018007546/mntx-10qa_20170630.htm|restatement table] Accrued expenses | 10,528 | — | (47 | ) | — | — | — | — | — | — | — | 10,481
- [ev_65929066589e|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1302028/000156459018007546/mntx-10qa_20170630.htm|restatement table] Notes payable | 23,261 | 9,113 | — | 180 | — | (1,476 | ) | — | — | — | — | 31,078
- [ev_b91a40d004a1|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1302028/000156459018007546/mntx-10qa_20170630.htm|restatement table] Other long-term liabilities | 3,382 | (6 | ) | 347 | — | — | — | — | — | — | — | 3,723
- [ev_b8d6e0e56750|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1302028/000156459018007546/mntx-10qa_20170630.htm|restatement table] Inventory (net) | 63,487 | 9,508 | (1,600 | ) | — | — | — | — | — | — | (132 | ) | 71,263

## ex_case_mat_aaer4355_t4 (task4) - Mattel, Inc.
- automated flags: none
- proposed label: `['ACCRUED_LIABILITIES_RESERVES:understated', 'COST_OF_REVENUE:overstated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-K/A filed 2019-11-12 (0001628280-19-013975): adjusted accounts ACCRUED_LIABILITIES_RESERVES:understated, COST_OF_REVENUE:overstated; minor (<5% of total adjustment, not proposed): REVENUE:understated, INCOME_TAX_EXPENSE:understated, PREPAID_AND_OTHER_ASSETS:overstated, OPERATING_EXPENSES:understated, TAX_ASSETS_LIABILITIES:understated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
The audit committee’s investigation concluded that there were material misstatements in the tax-related valuation allowance for Q3 2017, which was understated by $109 million, and in the tax expense for Q4 2017, which was overstated by $109 million. The valuation allowance was understated in Q3 because Mattel’s Thomas the Tank Engine asset (“Thomas”) was erroneously treated for purposes of the valuation allowance calculation as a definite-lived asset that should be amortized, whereas at the time it was classified as an indefinite-lived asset on Mattel’s balance sheet.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_mat_aaer4355_mat_aaer_para1|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf|page 2] The audit committee’s investigation concluded that there were material misstatements in the tax-related valuation allowance for Q3 2017, which was understated by $109 million, and in the tax expense for Q4 2017, which was overstated by $109 million. The valuation allowance was understated in Q3 because Mattel’s Thomas the Tank Engine asset (“Thomas”) was erroneously treated for purposes of the valuation allowance calculation as a definite-lived asset that should be amortized, whereas at the time it was classified as an indefinite-lived asset on Mattel’s balance sheet.
- [ev_c0e85789b8d8|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm|restatement table] Accrued liabilities | $ | 700,421 | $ | 3,948 | $ | 704,369
- [ev_7e3f027da8a8|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm|restatement table] Accrued liabilities | 568,845 | 7,388 | 576,233
- [ev_88057533684b|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm|restatement table] Other noncurrent liabilities | 576,327 | 108,958 | 685,285
- [ev_fc08bad83ce0|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm|restatement table] Cost of sales | 3,061,122 | (4,200 | ) | 3,056,922
- [ev_12dd811014b7|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm|restatement table] Cost of sales | 2,902,259 | 4,200 | 2,906,459
- [ev_c0b4c46edb80|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm|restatement table] Cost of sales | 456,840 | (1,600 | ) | 455,240

## ex_case_maxwellt_aaer3932_t4 (task4) - Maxwell Technologies, Inc.
- automated flags: none
- proposed label: `['COST_OF_REVENUE:overstated', 'DEFERRED_REVENUE:understated', 'INVENTORY:understated', 'OPERATING_EXPENSES:overstated', 'RECEIVABLES:understated', 'REVENUE:overstated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-Q/A filed 2013-08-14 (0000319815-13-000061): adjusted accounts COST_OF_REVENUE:overstated, DEFERRED_REVENUE:understated, INVENTORY:understated, OPERATING_EXPENSES:overstated, RECEIVABLES:understated, REVENUE:overstated; minor (<5% of total adjustment, not proposed): DEBT_AND_OTHER_LIABILITIES:understated, ACCRUED_LIABILITIES_RESERVES:overstated, PREPAID_AND_OTHER_ASSETS:understated, INCOME_TAX_EXPENSE:overstated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. From December 2011 through January 2013, Maxwell, a California-based company that develops, manufactures, and markets energy storage and power delivery products, engaged in an accounting fraud scheme that improperly recognized over $19 million in revenue from future quarters in violation of U.S. Generally Accepted Accounting Principles (“GAAP”). Maxwell, an SEC recidivist, issued materially false and misleading statements about its revenue, revenue growth, and gross margins, and inflated its reported financial results to better meet analysts’ expectations. Maxwell did not have sufficient internal accounting controls to identify and properly account for its revenue throughout the relevant period. 2. Maxwell’s primary source of revenue growth during the relevant period was expected to come from ultracapacitors, essentially small energy storage and power delivery products used in automotive, heavy transportation, renewable energy, backup power, wireless communications and industrial and consumer electronics applications. Maxwell’s ultracapacitor revenue growth was material to analysts and investors and was highlighted in all press releases and earnings calls. 3. Maxwell, through Andrews, a former Senior Vice President of Sales and Maxwell officer, prematurely recorded ultracapacitor revenue as a result of his conduct and the failures of the company’s finance and accounting department controls. Maxwell, through Andrews, used several improper tactics to prematurely record revenue, including: customer side deals with contingent payment terms and full right of return; channel stuffing; extending payment terms; falsifying purchase orders (“POs”) and third-party confirmations; and by instructing certain distributors to order product they neither wanted nor needed at quarter-end. The fraud created the misperception that Maxwell’s ultracapacitor growth was far more successful than reality. 4. Maxwell’s finance and accounting department, including then-controller DeWitt, repeatedly overrode and ignored automated controls and missed red flags that should have alerted them to material revenue recognition departures. Although Andrews and his sales department took steps to hide the side deals from Maxwell’s senior financial personnel, the [...] 5. On or about January 9, 2013, Maxwell initiated an internal investigation after its audit committee received a detailed internal whistleblower letter describing the revenue recognition fraud. As a result of that investigation, on March 7, 2013, Maxwell announced that its previously issued financial statements on Form 10-K for 2011 and all quarterly reports on Forms 10-Q in 2011 and 2012 could not be relied upon. Maxwell also disclosed material weaknesses in its internal control over financial reporting due to “errors” it discovered in the “timing of recognition of revenue from sales to certain distributors.” Maxwell’s stock price declined 11.09%, closing at $8.10 per share on March 8, 2013. Soon thereafter, on March 18, 2013, Maxwell’s external auditor resigned after concluding it could not rely on representations made by senior financial personnel. After the external auditor’s resignation, Maxwell’s stock price declined an additional 20.57%, closing at $5.91 per share on the news. 6. On August 1, 2013, Maxwell filed a restatement of the 2011 Form 10-K and Forms 10-Q for the first three quarters of 2012 that reduced revenue by 6.4% and 7.5% respectively. The restatement also turned net income gains into net losses for fiscal year-end 2011 and certain quarters in 2012. 7. As a result of the conduct described herein, Maxwell violated the antifraud provisions of Exchange Act Section 10(b) and Rules 10b-5(a) and 10b-5(c) thereunder, and Securities Act Section 17(a), the reporting provisions of Exchange Act Section 13(a) and Rules 12b-20, 13a-1, 13a-11, and 13a-13 thereunder, the books and records provisions of Exchange Act Section 13(b)(2)(A), and the internal accounting control provisions of Section 13(b)(2)(B). 8. As a result of the conduct described herein, Andrews violated the antifraud provisions of Securities Exchange Act Section 10(b) and Rules 10b-5(a) and 10b-5(c) thereunder, and Securities Act Section 17(a) and caused Maxwell to violate Securities Act Section 17(a) and Exchange Act Sections 10(b), 13(a), 13(b)(2)(A) and 13(b)(2)(B) and Rules 10b-5(a), 10b-5(c), 12b-20, 13a-1, 13a-11, and 13a-13 thereunder. Andrews also violated Exchange Act Section 13(b)(5) and Exchange Act Rules 13b2-1 and 13b2-2. 4 9. As a result of the conduct described herein, Schramm and DeWitt caused Maxwell to violate Exchange Act Sections 13(a), 13(b)(2)(A) and 13(b)(2)(B) and Rules 12b-20, 13a-1, 13a-11, and 13a-13 thereunder. RESPONDENTS 10. Maxwell Technologies, Inc.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_maxwellt_aaer3932_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2018/33-10472.pdf|page 2] 1. From December 2011 through January 2013, Maxwell, a California-based company
that develops, manufactures, and markets energy storage and power delivery products, engaged in
an accounting fraud scheme that improperly recognized over $19 million in revenue from future
quarters in violation of U.S. Generally Accepted Accounting Principles (“GAAP”).  Maxwell, an
SEC recidivist, issued materially false and misleading statements about its revenue, revenue
growth, and gross margins, and inflated its reported financial results to better meet analysts’
expectations.  Maxwell did not have sufficient internal accounting controls to identify and properly
account for its revenue throughout the relevant period.

2. Maxwell’s primary source of revenue growth during the relevant period was
expected to come from ultracapacitors, essentially small energy storage and power delivery
products used in automotive, heavy transportation, renewable energy, backup power, wireless
communications and industrial and consumer electronics applications.  Maxwell’s ultracapacitor
revenue growth was material to analysts and investors and was highlighted in all press releases and
earnings calls.

3. Maxwell, through Andrews, a former Senior Vice President of Sales and Maxwell
officer, prematurely recorded ultracapacitor revenue as a result of his conduct and the failures of
the company’s finance and accounting department controls.  Maxwell, through Andrews, used
several improper tactics to prematurely record revenue, including:  customer side deals with
contingent payment terms and full right of return; channel stuffing; extending payment terms;
falsifying purchase orders (“POs”) and third-party confirmations; and by instructing certain
distributors to order product they neither wanted nor needed at quarter-end.  The fraud created the
misperception that Maxwell’s ultracapacitor growth was far more successful than reality.

4. Maxwell’s finance and accounting department, including then-controller DeWitt,
repeatedly overrode and ignored automated controls and missed red flags that should have
alerted them to material revenue recognition departures.  Although Andrews and his sales
department took steps to hide the side deals from Maxwell’s senior financial personnel, the
- [ev_case_maxwellt_aaer3932_t3_1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2018/33-10472.pdf|page 3] 5. On or about January 9, 2013, Maxwell initiated an internal investigation after its
audit committee received a detailed internal whistleblower letter describing the revenue
recognition fraud.  As a result of that investigation, on March 7, 2013, Maxwell announced that its
previously issued financial statements on Form 10-K for 2011 and all quarterly reports on Forms
10-Q in 2011 and 2012 could not be relied upon.  Maxwell also disclosed material weaknesses in
its internal control over financial reporting due to “errors” it discovered in the “timing of
recognition of revenue from sales to certain distributors.”  Maxwell’s stock price declined 11.09%,
closing at $8.10 per share on March 8, 2013.  Soon thereafter, on March 18, 2013, Maxwell’s
external auditor resigned after concluding it could not rely on representations made by senior
financial personnel.  After the external auditor’s resignation, Maxwell’s stock price declined an
additional 20.57%, closing at $5.91 per share on the news.

6. On August 1, 2013, Maxwell filed a restatement of the 2011 Form 10-K and Forms
10-Q for the first three quarters of 2012 that reduced revenue by 6.4% and 7.5% respectively.  The
restatement also turned net income gains into net losses for fiscal year-end 2011 and certain
quarters in 2012.

7. As a result of the conduct described herein, Maxwell violated the antifraud
provisions of Exchange Act Section 10(b) and Rules 10b-5(a) and 10b-5(c) thereunder, and
Securities Act Section 17(a), the reporting provisions of Exchange Act Section 13(a) and Rules
12b-20, 13a-1, 13a-11, and 13a-13 thereunder, the books and records provisions of Exchange Act
Section 13(b)(2)(A), and the internal accounting control provisions of Section 13(b)(2)(B).

8. As a result of the conduct described herein, Andrews violated the antifraud
provisions of Securities Exchange Act Section 10(b) and Rules 10b-5(a) and 10b-5(c) thereunder,
and Securities Act Section 17(a) and caused Maxwell to violate Securities Act Section 17(a) and
Exchange Act Sections 10(b), 13(a), 13(b)(2)(A) and 13(b)(2)(B) and Rules 10b-5(a), 10b-5(c),
12b-20, 13a-1, 13a-11, and 13a-13 thereunder.  Andrews also violated Exchange Act Section
13(b)(5) and Exchange Act Rules 13b2-1 and 13b2-2.
 
 4
9. As a result of the conduct described herein, Schramm and DeWitt caused Maxwell
to violate Exchange Act Sections 13(a), 13(b)(2)(A) and 13(b)(2)(B) and Rules 12b-20, 13a-1,
13a-11, and 13a-13 thereunder.

RESPONDENTS

 10. Maxwell Technologies, Inc.
- [ev_e9cc36789159|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/319815/000031981513000061/mxwlq3201210qa.htm|restatement table] Cost of revenue | 25,534 | (963 | ) | 24,571
- [ev_1a487f512819|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/319815/000031981513000061/mxwlq3201210qa.htm|restatement table] Cost of revenue | 24,547 | 653 | 25,200
- [ev_0775651dc775|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/319815/000031981513000061/mxwlq3201210qa.htm|restatement table] Cost of revenue | 72,503 | (5,571 | ) | 66,932
- [ev_3538338d1f89|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/319815/000031981513000061/mxwlq3201210qa.htm|restatement table] Cost of revenue | 68,909 | (1,169 | ) | 67,740
- [ev_6c456ac2afee|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/319815/000031981513000061/mxwlq3201210qa.htm|restatement table] Deferred revenue | — | 5,149 | — | 5,149
- [ev_a716e4b172d9|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/319815/000031981513000061/mxwlq3201210qa.htm|restatement table] Inventories | 31,930 | 11,872 | — | 43,802
- [ev_ad6d3e9437f6|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/319815/000031981513000061/mxwlq3201210qa.htm|restatement table] Selling, general and administrative | 7,344 | (2 | ) | 7,342
- [ev_7ccc1ea8be3e|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/319815/000031981513000061/mxwlq3201210qa.htm|restatement table] Selling, general and administrative | 9,595 | 10 | 9,605
- [ev_0d595ea67f79|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/319815/000031981513000061/mxwlq3201210qa.htm|restatement table] Selling, general and administrative | 24,868 | 671 | 25,539
- [ev_5fa4306f6410|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/319815/000031981513000061/mxwlq3201210qa.htm|restatement table] Research and development | 15,974 | (26 | ) | 15,948
- [ev_974eebdfd620|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/319815/000031981513000061/mxwlq3201210qa.htm|restatement table] Selling, general and administrative | 29,378 | (2,619 | ) | 26,759
- [ev_83010067c23b|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/319815/000031981513000061/mxwlq3201210qa.htm|restatement table] Trade and other accounts receivable, net of allowance for doubtful accounts of $341 at September 30, 2012 | 52,988 | (14,172 | ) | — | 38,816
- [ev_8a0634a3b802|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/319815/000031981513000061/mxwlq3201210qa.htm|restatement table] Revenue | $ | 43,907 | $ | (1,194 | ) | $ | 42,713
- [ev_ff24fec7c41f|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/319815/000031981513000061/mxwlq3201210qa.htm|restatement table] Revenue | $ | 41,096 | $ | 934 | $ | 42,030
- [ev_8debc9628900|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/319815/000031981513000061/mxwlq3201210qa.htm|restatement table] Revenue | $ | 123,993 | $ | (9,238 | ) | $ | 114,755
- [ev_cdfa1d2591f5|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/319815/000031981513000061/mxwlq3201210qa.htm|restatement table] Revenue | $ | 114,818 | $ | (5,018 | ) | $ | 109,800

## ex_case_medifast_aaer3487_t4 (task4) - MEDIFAST INC
- automated flags: none
- proposed label: `['REVENUE:understated', 'TAX_ASSETS_LIABILITIES:understated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-K/A filed 2011-01-12 (0001144204-11-001968): adjusted accounts REVENUE:understated, TAX_ASSETS_LIABILITIES:understated; minor (<5% of total adjustment, not proposed): INCOME_TAX_EXPENSE:understated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. In March 2010, Medifast restated its financial statements for 2006, 2007, and 2008 (“2010 Restatement”). The 2010 Restatement was required because Medifast had improperly accounted for its income tax provision for the affected years, which resulted in material understatements of its income tax expense and material overstatements of its net income after tax. Medifast’s inaccurate financial statements resulted in part from improper accounting that did not comply with generally accepted accounting principles (“GAAP”), and from a deficient system of internal controls that failed to ensure the appropriate recording and reporting of its income tax expense. 2. Soon after its 2010 Restatement, Medifast engaged a new auditing firm. During Medifast’s 2010 audit, this firm identified additional material errors related to Medifast’s revenue recognition and expense recognition accounting. In April 2011, Medifast restated its financial statements for 2008 and 2009 to correct material misstatements of its revenue and expenses for those years (“2011 Restatement”). These material misstatements also resulted from improper accounting that did not comply with GAAP, and from a deficient system of internal controls that failed to ensure the appropriate recording and reporting of Medifast’s revenue and expenses. 3. Medifast’s improper accounting practices and internal controls deficiencies resulted in Medifast filing periodic reports with the Commission for the years 2006 through 2009 which materially overstated its income and understated its expenses. As a result, Medifast violated Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 12b-20 and 13a-1 thereunder.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_medifast_aaer3487_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2013/34-70448.pdf|page 2] 1. In March 2010, Medifast restated its financial statements for 2006, 2007, and 2008
(“2010 Restatement”).  The 2010 Restatement was required because Medifast had improperly
accounted for its income tax provision for the affected years, which resulted in material
understatements of its income tax expense and material overstatements of its net income after tax.
Medifast’s inaccurate financial statements resulted in part from improper accounting that did not
comply with generally accepted accounting principles (“GAAP”), and from a deficient system of
internal controls that failed to ensure the appropriate recording and reporting of its income tax
expense.

2. Soon after its 2010 Restatement, Medifast engaged a new auditing firm.  During
Medifast’s 2010 audit, this firm identified additional material errors related to Medifast’s revenue
recognition and expense recognition accounting.  In April 2011, Medifast restated its financial
statements for 2008 and 2009 to correct material misstatements of its revenue and expenses for
those years (“2011 Restatement”).  These material misstatements also resulted from improper
accounting that did not comply with GAAP, and from a deficient system of internal controls that
failed to ensure the appropriate recording and reporting of Medifast’s revenue and expenses.

3. Medifast’s improper accounting practices and internal controls deficiencies resulted
in Medifast filing periodic reports with the Commission for the years 2006 through 2009 which
materially overstated its income and understated its expenses.  As a result, Medifast violated
Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 12b-20 and 13a-1
thereunder.
- [ev_c1f63c4c7284|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/910329/000114420411001968/v207872_10ka.htm|restatement table] Revenue | $ | 33,693,000 | $ | 40,699,000 | $ | 45,006,000 | $ | 46,220,000
- [ev_fd8e09854523|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/910329/000114420411001968/v207872_10ka.htm|restatement table] Revenue | $ | 25,169,000 | $ | 27,537,000 | $ | 27,281,000 | $ | 25,458,000
- [ev_69afc3e131e5|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/910329/000114420411001968/v207872_10ka.htm|restatement table] Revenue | $ | 20,089,000 | $ | 22,041,000 | $ | 21,846,000 | $ | 19,803,000
- [ev_49b7f71772b5|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/910329/000114420411001968/v207872_10ka.htm|restatement table] Deferred Tax Asset-non current | 897,000 | (637,000 | ) | 260,000
- [ev_a0b235ce82bd|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/910329/000114420411001968/v207872_10ka.htm|restatement table] Deferred Tax Liability | - | 1,506,000 | 1,506,000
- [ev_5972f71f0c9a|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/910329/000114420411001968/v207872_10ka.htm|restatement table] Income Taxes Payable | 592,000 | 211,000 | 803,000
- [ev_aea070def6e7|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/910329/000114420411001968/v207872_10ka.htm|restatement table] Deferred Tax Asset-non current | 517,000 | (302,000 | ) | 215,000
- [ev_5e36f208a972|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/910329/000114420411001968/v207872_10ka.htm|restatement table] Deferred Tax Liability | - | 2,270,000 | 2,270,000

## ex_case_newellbr_aaer4469_t4 (task4) - NEWELL BRANDS INC.
- automated flags: none
- proposed label: `['COST_OF_REVENUE:overstated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-K filed 2023-02-15 (0000814453-23-000026): adjusted accounts COST_OF_REVENUE:overstated; minor (<5% of total adjustment, not proposed): INCOME_TAX_EXPENSE:understated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This matter involves Newell’s misleading statements regarding non-GAAP financial measures that it called “core sales growth” and “core sales,” which Newell described in its earnings releases as giving investors “a more complete understanding of underlying sales trends.” Newell explained that the core sales measure would allow investors to understand “sales on a consistent basis” by removing from its “net sales” measure the effects of acquisitions, divestitures, and foreign currency fluctuations. Newell disclosed its year-over-year core sales growth rate as part of the headline of its quarterly earnings releases. Newell also provided investors guidance about its expected core sales growth rate, and analysts followed Newell’s publicly announced core sales growth. 2. From Q3 2016 through Q2 2017 (the “Relevant Period”), Newell announced core sales growth rates that were misleading because Newell did not also disclose that its publicly disclosed core sales growth rate was higher as the result of actions taken by Newell that were unrelated to its actual underlying sales trends. Internal communications during this period recognized that Newell’s sales were disappointing and had fallen short of management’s goals. In response, Newell’s then-CEO, Polk, approved plans to pull forward sales from future quarters, asked employees to examine accruals established for customer promotions in order to determine if they could be reduced, and agreed with decisions to reclassify consideration payable to customers that resulted in the value of that consideration not being deducted as required by generally accepted accounting principles (GAAP). These actions, which Newell did not disclose, increased Newell’s publicly disclosed core sales growth rates during the Relevant Period, and, as a result, Newell’s and Polk’s descriptions of Newell’s growth to investors as “strong” and “solid” were misleading. RESPONDENTS
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_newellbr_aaer4469_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2023/33-11251.pdf|page 2] 1. This matter involves Newell’s misleading statements regarding non-GAAP
financial measures that it called “core sales growth” and “core sales,” which Newell described in
its earnings releases as giving investors “a more complete understanding of underlying sales
trends.”  Newell explained that the core sales measure would allow investors to understand “sales
on a consistent basis” by removing from its “net sales” measure the effects of acquisitions,
divestitures, and foreign currency fluctuations.  Newell disclosed its year-over-year core sales
growth rate as part of the headline of its quarterly earnings releases.  Newell also provided
investors guidance about its expected core sales growth rate, and analysts followed Newell’s
publicly announced core sales growth.
2. From Q3 2016 through Q2 2017 (the “Relevant Period”), Newell announced core
sales growth rates that were misleading because Newell did not also disclose that its publicly
disclosed core sales growth rate was higher as the result of actions taken by Newell that were
unrelated to its actual underlying sales trends.  Internal communications during this period
recognized that Newell’s sales were disappointing and had fallen short of management’s goals.  In
response, Newell’s then-CEO, Polk, approved plans to pull forward sales from future quarters,
asked employees to examine accruals established for customer promotions in order to determine if
they could be reduced, and agreed with decisions to reclassify consideration payable to customers
that resulted in the value of that consideration not being deducted as required by generally accepted
accounting principles (GAAP).  These actions, which Newell did not disclose, increased Newell’s
publicly disclosed core sales growth rates during the Relevant Period, and, as a result, Newell’s
and Polk’s descriptions of Newell’s growth to investors as “strong” and “solid” were misleading.
RESPONDENTS
- [ev_d9e236bd19a5|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/814453/000081445323000026/nwl-20221231.htm|restatement table] Cost of products sold | 1,557 | ( 6 ) | 1,551 | 1,827 | ( 24 ) | 1,803 | 1,939 | ( 35 ) | 1,904 | 1,970 | ( 2 ) | 1,968

## ex_case_overseas_aaer3855_t4 (task4) - Overseas Shipholding Group, Inc.
- automated flags: none
- proposed label: `['TAX_ASSETS_LIABILITIES:understated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-K filed 2013-08-26 (0001144204-13-047751): adjusted accounts TAX_ASSETS_LIABILITIES:understated; minor (<5% of total adjustment, not proposed): RECEIVABLES:overstated, INCOME_TAX_EXPENSE:understated, OTHER_INCOME_EXPENSE:understated, PREPAID_AND_OTHER_ASSETS:understated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This matter concerns the failure of OSG to record material federal income tax liabilities in its financial statements from 2000 through the second quarter of 2012. The tax liabilities, reportable under Internal Revenue Code Section 956, which provides that when a “controlled foreign corporation” guarantees the debt of its U.S. parent company, the amounts borrowed by the parent are, in effect, “deemed dividends” and taxable to the parent. During the relevant period, OSG’s credit agreements contained a provision making its controlled foreign subsidiary, Overseas International Group, Inc. (“OIN”), and another subsidiary “jointly and severally” liable for OSG’s debt, thereby triggering Section 956 current tax liability for those amounts that OSG borrowed, and deferred tax liabilities for amounts not borrowed but available under the credit agreements. From 2000 to the second quarter of 2012, OSG failed to record and report these federal income tax liabilities in various annual and quarterly reports and earnings releases filed with the Commission. Certain of these nondisclosures constituted violations of Section 17(a)(2) and (3) of the Securities Act. 2. During the relevant period, OSG failed to recognize its tax liability despite significant indicia that the structure of its credit agreements, in effect, made OIN a guarantor and could trigger tax consequences, including tax memos from outside counsel and communications with the banks during the negotiation phase of the credit agreements. Despite these indicators, OSG failed to disclose the issue to its outside auditors and ascertain whether the credit agreements impacted its financial reporting. Moreover, OSG had inadequate internal accounting controls over its accounting for income taxes and had deficient controls over the impact of the credit agreements on its financial reporting process. 3. As a result of its misconduct, OSG restated its financial results for all annual reporting periods in fiscal years 2000 through 2011, as well as the results for the quarterly reporting periods in the first half of 2012. For example in 2000, by failing to record the deferred tax liability related to the prospective drawdowns under the first credit agreement to contain the “jointly and severally” language, OSG understated the deferred federal tax income tax liabilities in its financial statements by $122.5 million, or approximately 10% of its total liabilities. The failure to record the related income tax expense resulted in OSG recognizing a profit that year when it would have otherwise recognized a loss. By 2011 the cumulative failure to record the current and deferred income tax liabilities arising from the Section 956 issue resulted in an understatement of OSG’s income tax liabilities by approximately $512 million, or 17% of its total liabilities. Had OSG recorded the related income tax provision in that period, its net loss [...] 4. Myles Robert Itkin (“Itkin”), the chief financial officer (“CFO”) for OSG and its foreign subsidiary during the relevant period, who participated in the negotiation of and was the signator to OSG’s credit facilities, oversaw OSG’s financial reporting function, and became aware of significant red flags indicating tax consequences from the credit agreements, caused OSG’s Securities Act Section 17(a)(2) and (3) violations from 2011 through the second quarter of 2012 and caused the company’s reporting, books and records and internal accounting controls failures going back to 2009. Itkin also negligently misled OSG’s auditor by representing that OSG had not received any written tax advice concerning income tax issues and
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_overseas_aaer3855_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2017/33-10286.pdf|page 2] 1. This matter concerns the failure of OSG to record material federal income tax
liabilities in its financial statements from 2000 through the second quarter of 2012.  The tax
liabilities, reportable under Internal Revenue Code Section 956, which provides that when a
“controlled foreign corporation” guarantees the debt of its U.S. parent company, the amounts
borrowed by the parent are, in effect, “deemed dividends” and taxable to the parent.  During the
relevant period, OSG’s credit agreements contained a provision making its controlled foreign
subsidiary, Overseas International Group, Inc. (“OIN”), and another subsidiary “jointly and
severally” liable for OSG’s debt, thereby triggering Section 956 current tax liability for those
amounts that OSG borrowed, and deferred tax liabilities for amounts not borrowed but available
under the credit agreements.  From 2000 to the second quarter of 2012, OSG failed to record and
report these federal income tax liabilities in various annual and quarterly reports and earnings
releases filed with the Commission.  Certain of these nondisclosures constituted violations of
Section 17(a)(2) and (3) of the Securities Act.

2. During the relevant period, OSG failed to recognize its tax liability despite
significant indicia that the structure of its credit agreements, in effect, made OIN a guarantor and
could trigger tax consequences, including tax memos from outside counsel and communications
with the banks during the negotiation phase of the credit agreements.  Despite these indicators,
OSG failed to disclose the issue to its outside auditors and ascertain whether the credit
agreements impacted its financial reporting.  Moreover, OSG had inadequate internal accounting
controls over its accounting for income taxes and had deficient controls over the impact of the
credit agreements on its financial reporting process.

3. As a result of its misconduct, OSG restated its financial results for all annual
reporting periods in fiscal years 2000 through 2011, as well as the results for the quarterly
reporting periods in the first half of 2012.  For example in 2000, by failing to record the deferred
tax liability related to the prospective drawdowns under the first credit agreement to contain the
“jointly and severally” language, OSG understated the deferred federal tax income tax liabilities
in its financial statements by $122.5 million, or approximately 10% of its total liabilities. The
failure to record the related income tax expense resulted in OSG recognizing a profit that year
when it would have otherwise recognized a loss. By 2011 the cumulative failure to record the
current and deferred income tax liabilities arising from the Section 956 issue resulted in an
understatement of OSG’s income tax liabilities by approximately $512 million, or 17% of its
total liabilities. Had OSG recorded the related income tax provision in that period, its net loss
- [ev_case_overseas_aaer3855_t3_1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2017/33-10286.pdf|page 3] 4.  Myles Robert Itkin (“Itkin”), the chief financial officer (“CFO”) for OSG and its
foreign subsidiary during the relevant period, who participated in the negotiation of  and was the
signator to OSG’s credit facilities, oversaw OSG’s financial reporting function, and became
aware of significant red flags indicating tax consequences from the credit agreements, caused
OSG’s Securities Act Section 17(a)(2) and (3) violations from 2011 through the second quarter
of 2012 and caused the company’s reporting, books and records and internal accounting controls
failures going back to 2009.  Itkin also negligently misled OSG’s auditor by representing that
OSG had not received any written tax advice concerning income tax issues and
- [ev_85c353fb7a00|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/75208/000114420413047751/v346450_10k.htm|restatement table] Reserve for deferred income taxes and unrecognized tax benefits (f) | 712 | 277 | 720 | 214 | 678 | 205 | 681 | 197 | 711
- [ev_26765de88067|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/75208/000114420413047751/v346450_10k.htm|restatement table] Deferred income tax benefit | (10,176 | ) | (6,938 | )(b) | (17,114 | )

## ex_case_pareteum_aaer4247_t4 (task4) - PARETEUM Corp
- automated flags: none
- proposed label: `['DEFERRED_REVENUE:understated', 'RECEIVABLES:understated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-K/A filed 2015-10-19 (0001144204-15-059855): adjusted accounts DEFERRED_REVENUE:understated, RECEIVABLES:understated; minor (<5% of total adjustment, not proposed): none.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This case concerns accounting and disclosure fraud by Pareteum, a telecommunications company, spanning from 2018 through mid-2019 (the “relevant time period”). During this time, Pareteum’s public filings materially overstated revenue by approximately $12 million for fiscal year 2018 (60% of the ultimately restated revenue), and by approximately $30 million for the first and second quarters of 2019 (91% of the ultimately restated revenue). 2. These misstatements resulted from improper accounting practices, whereby certain now former executives directed that revenue be recognized based on non-binding purchase orders and prior to product shipment, which is not in accordance with generally accepted accounting principles (“GAAP”). Further, former senior accounting employees took steps to conceal these practices from Pareteum’s auditor. 3. On October 21, 2019, Pareteum issued a press release announcing that Pareteum’s financial results for 2018 and the first half of 2019 required restatement, and on December 14, 2020, Pareteum restated its financial results for 2018, reducing the full year revenue from $32.4 million to $20.3 million. On March 12, 2021, Pareteum reported its financial results for 2019, reporting a full year revenue of $62.05 million, including restated quarterly financial results for the first half of 2019 – reducing its stated revenue for the first quarter of 2019 from $23.04 million to $13.07 million, and for the second quarter of 2019 from $34.2 to $16.9 million. 4. As a result of the conduct described herein, Pareteum violated Section 17(a) of the Securities Act and Sections 10(b), 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 10b-5, 12b-20, 13a-1, 13a-11, and 13a-13 thereunder. 5. After determining that a restatement was needed, Pareteum’s Audit Committee began an independent investigation that resulted in the separation of multiple Pareteum executives – comprising almost all of the senior management team and certain senior executives in sales and finance positions. Pareteum took additional remedial measures, including modifying and improving internal accounting controls and procedures to prevent recurrence of the misconduct. Pareteum also provided cooperation to the Commission staff during the staff’s investigation, including providing presentations to the staff summarizing facts developed during the course of its own internal investigation and identifying key documents. [...] 6. Pareteum Corporation is incorporated in Delaware with a principal place of business in New York, NY. Pareteum is a telecommunications and cloud software company. Its common stock is registered with the Commission pursuant to Section 12(b) of the Exchange Act, and traded on the NASDAQ exchange under the symbol “TEUM.” NASDAQ delisted Pareteum’s common stock on February 2, 2021 for its failure to timely file required periodic reports with the Commission. Pareteum’s common stock currently trades on the OTC Pink market as “TEUM.” FACTS
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_pareteum_aaer4247_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2021/33-10975.pdf|page 2] 1. This case concerns accounting and disclosure fraud by Pareteum, a
telecommunications company, spanning from 2018 through mid-2019 (the “relevant time period”).
During this time, Pareteum’s public filings materially overstated revenue by approximately $12
million for fiscal year 2018 (60% of the ultimately restated revenue), and by approximately $30
million for the first and second quarters of 2019 (91% of the ultimately restated revenue).

2. These misstatements resulted from improper accounting practices, whereby certain
now former executives directed that revenue be recognized based on non-binding purchase orders
and prior to product shipment, which is not in accordance with generally accepted accounting
principles (“GAAP”).  Further, former senior accounting employees took steps to conceal these
practices from Pareteum’s auditor.

3. On October 21, 2019, Pareteum issued a press release announcing that Pareteum’s
financial results for 2018 and the first half of 2019 required restatement, and on December 14, 2020,
Pareteum restated its financial results for 2018, reducing the full year revenue from $32.4 million to
$20.3 million.  On March 12, 2021, Pareteum reported its financial results for 2019, reporting a full
year revenue of $62.05 million, including restated quarterly financial results for the first half of
2019 – reducing its stated revenue for the first quarter of 2019 from $23.04 million to $13.07
million, and for the second quarter of 2019 from $34.2 to $16.9 million.

4. As a result of the conduct described herein, Pareteum violated Section 17(a) of the
Securities Act and Sections 10(b), 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and
Rules 10b-5, 12b-20, 13a-1, 13a-11, and 13a-13 thereunder.

5. After determining that a restatement was needed, Pareteum’s Audit Committee
began an independent investigation that resulted in the separation of multiple Pareteum executives –
comprising almost all of the senior management team and certain senior executives in sales and
finance positions.  Pareteum took additional remedial measures, including modifying and improving
internal accounting controls and procedures to prevent recurrence of the misconduct.  Pareteum also
provided cooperation to the Commission staff during the staff’s investigation, including providing
presentations to the staff summarizing facts developed during the course of its own internal
investigation and identifying key documents.
- [ev_case_pareteum_aaer4247_t3_1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2021/33-10975.pdf|page 3] 6. Pareteum Corporation is incorporated in Delaware with a principal place of
business in New York, NY.  Pareteum is a telecommunications and cloud software company.  Its
common stock is registered with the Commission pursuant to Section 12(b) of the Exchange Act,
and traded on the NASDAQ exchange under the symbol “TEUM.”  NASDAQ delisted Pareteum’s
common stock on February 2, 2021 for its failure to timely file required periodic reports with the
Commission.  Pareteum’s common stock currently trades on the OTC Pink market as “TEUM.”

FACTS
- [ev_2f0e62ed2371|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1084384/000114420415059855/v422093_10ka.htm|restatement table] Deferred Revenue | 142,731 | 129,036 | 271,767
- [ev_28b8d8e3bf66|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1084384/000114420415059855/v422093_10ka.htm|restatement table] Non-current portion of deferred revenue | - | 2,364,389 | 2,364,389
- [ev_f7120fbfcfcb|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1084384/000114420415059855/v422093_10ka.htm|restatement table] Accounts receivable, net of an allowance for doubtful accounts of $7,693 at December 31, 2013 | 5,976,879 | (882,032 | ) | 5,094,847

## ex_case_powersol_aaer4169_t4 (task4) - POWER SOLUTIONS INTERNATIONAL, INC.
- automated flags: none
- proposed label: `['INCOME_TAX_EXPENSE:understated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-K filed 2015-03-13 (0001193125-15-091420): adjusted accounts INCOME_TAX_EXPENSE:understated; minor (<5% of total adjustment, not proposed): none.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This case concerns accounting fraud by former executives of PSI, a publicly traded company that manufactures and sells engines. Gary Winemaster (“Winemaster”), PSI’s former Chief Executive Officer, Craig Davis (“Davis”), PSI’s former Vice President of Sales, and James Needham (“Needham”), PSI’s former General Manager for Industrial, Heavy Duty Products, fraudulently inflated PSI’s revenue in order to try to meet PSI’s prior revenue guidance and analysts’ revenue expectations. As a result of their fraud, PSI issued materially misstated financial statements in its public filings for every period from the fourth quarter of 2014 through the fourth quarter of 2015. Taken together, the fraud caused PSI to overstate its revenues by almost $25 million. 2. Winemaster, Davis and Needham caused PSI to fraudulently recognize revenue for purported sales of products that the customer had not yet agreed to accept; that had not yet been completed to customer specifications; and for which Winemaster, Davis and Needham had negotiated improper “bill and hold” arrangements. They also caused PSI to improperly recognize revenue for transactions for which they had created undisclosed side agreements that included contingencies such as product return rights and special financing and payment terms. They also caused PSI to improperly recognize revenue in amounts that exceeded the actual sale price. 3. Winemaster, Davis, and Needham orchestrated the transactions that resulted in the accounting misstatements. They engineered transactions designed to create the appearance of revenue in certain periods when, in fact, PSI was not entitled to report revenue from those transactions at that time. 4. Winemaster, Davis, and Needham also misled certain members of PSI’s accounting department, or hid information from them, to ensure that PSI recognized revenue from the transactions in question. They misled accounting department personnel in an effort to meet PSI’s revenue targets. They also engaged in fraudulent conduct to conceal the true nature of several transactions from PSI’s auditor (“Auditor A”). 5. Beginning in August 2016, PSI disclosed information concerning its misstated financial statements in various Forms 8-K filed over time. When PSI disclosed this information about its financials, PSI’s stock price fell significantly. [...] 6. On May 16, 2019, PSI issued restated financial statements when it filed its 2017 Form 10-K. The restated financial statements included significant reductions in revenue as a result of PSI’s fraud. The reductions in revenue as a result of the fraud totaled $846,000 for the fourth quarter of 2014, and more than $24 million for fiscal year 2015. In addition to the fraud-related adjustments, PSI also made other revenue-related adjustments to its previously issued financial statements. 7. The following chart summarizes the quantitative impact on PSI’s financial statements from its accounting fraud: RESPONDENT 8. Power Solutions International, Inc., a Delaware corporation headquartered in Wood Dale, Illinois, manufactures and sells power systems to industrial equipment manufacturers and transportation companies. PSI became a publicly traded company on April 29, 2011. PSI’s common stock was registered with the SEC pursuant to Section 12(b) of the Exchange Act and traded on the NASDAQ as “PSIX.” NASDAQ delisted PSI’s common stock on April 17, 2017 for its failure to timely file required periodic reports with the SEC.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_powersol_aaer4169_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2020/34-89984.pdf|page 2] 1. This case concerns accounting fraud by former executives of PSI, a publicly traded
company that manufactures and sells engines. Gary Winemaster (“Winemaster”), PSI’s former
Chief Executive Officer, Craig Davis (“Davis”), PSI’s former Vice President of Sales, and James
Needham (“Needham”), PSI’s former General Manager for Industrial, Heavy Duty Products,
fraudulently inflated PSI’s revenue in order to try to meet PSI’s prior revenue guidance and
analysts’ revenue expectations. As a result of their fraud, PSI issued materially misstated financial
statements in its public filings for every period from the fourth quarter of 2014 through the fourth
quarter of 2015. Taken together, the fraud caused PSI to overstate its revenues by almost $25
million.
2. Winemaster, Davis and Needham caused PSI to fraudulently recognize revenue for
purported sales of products that the customer had not yet agreed to accept; that had not yet been
completed to customer specifications; and for which Winemaster, Davis and Needham had
negotiated improper “bill and hold” arrangements. They also caused PSI to improperly recognize
revenue for transactions for which they had created undisclosed side agreements that included
contingencies such as product return rights and special financing and payment terms. They also
caused PSI to improperly recognize revenue in amounts that exceeded the actual sale price.
3. Winemaster, Davis, and Needham orchestrated the transactions that resulted in the
accounting misstatements. They engineered transactions designed to create the appearance of
revenue in certain periods when, in fact, PSI was not entitled to report revenue from those
transactions at that time.
4. Winemaster, Davis, and Needham also misled certain members of PSI’s accounting
department, or hid information from them, to ensure that PSI recognized revenue from the
transactions in question. They misled accounting department personnel in an effort to meet PSI’s
revenue targets. They also engaged in fraudulent conduct to conceal the true nature of several
transactions from PSI’s auditor (“Auditor A”).
5. Beginning in August 2016, PSI disclosed information concerning its misstated
financial statements in various Forms 8-K filed over time. When PSI disclosed this information
about its financials, PSI’s stock price fell significantly.
- [ev_case_powersol_aaer4169_t3_1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2020/34-89984.pdf|page 3] 6. On May 16, 2019, PSI issued restated financial statements when it filed its 2017
Form 10-K. The restated financial statements included significant reductions in revenue as a result
of PSI’s fraud. The reductions in revenue as a result of the fraud totaled $846,000 for the fourth
quarter of 2014, and more than $24 million for fiscal year 2015. In addition to the fraud-related
adjustments, PSI also made other revenue-related adjustments to its previously issued financial
statements.
7. The following chart summarizes the quantitative impact on PSI’s financial
statements from its accounting fraud:


RESPONDENT
8. Power Solutions International, Inc., a Delaware corporation headquartered in
Wood Dale, Illinois, manufactures and sells power systems to industrial equipment manufacturers
and transportation companies. PSI became a publicly traded company on April 29, 2011. PSI’s
common stock was registered with the SEC pursuant to Section 12(b) of the Exchange Act and
traded on the NASDAQ as “PSIX.” NASDAQ delisted PSI’s common stock on April 17, 2017 for
its failure to timely file required periodic reports with the SEC.
- [ev_7c177fb99fb3|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1137091/000119312515091420/d853000d10k.htm|restatement table] Income tax provision | $ | 2,713 | $ | 1,283 | $ | 3,996
- [ev_69130e8b5325|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1137091/000119312515091420/d853000d10k.htm|restatement table] Income tax provision | $ | 2,021 | $ | 229 | $ | 2,250

## ex_case_ppgindus_aaer4094_t4 (task4) - PPG INDUSTRIES INC
- automated flags: none
- proposed label: `['OPERATING_EXPENSES:overstated', 'OTHER_INCOME_EXPENSE:overstated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-K/A filed 2018-06-28 (0000079879-18-000039): adjusted accounts OPERATING_EXPENSES:overstated, OTHER_INCOME_EXPENSE:overstated; minor (<5% of total adjustment, not proposed): INCOME_TAX_EXPENSE:overstated, REVENUE:overstated, DEBT_AND_OTHER_LIABILITIES:overstated, COST_OF_REVENUE:understated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. PPG manufactures paint and other specialty industrial, automotive and architectural coating materials. From December 2016 through April 2018 (the “relevant period”), PPG maintained materially inaccurate books and records and insufficient internal accounting controls. The misstatements resulted from the conduct of a PPG senior accounting officer (“Officer A”) and employees within PPG’s finance division who manipulated accounting entries. The misstatements were designed to enable PPG to meet, or come closer to meeting, analysts’ consensus earnings estimates. 2. Officer A made improper accounting determinations and directed subordinate personnel to delay recording or not to record certain expense accruals, and to misclassify certain income as from continuing operations, in contravention of generally accepted accounting principles (“GAAP”). As a result, PPG’s income from continuing operations in its published financial results was inflated for the years ended December 31, 2016 and December 31, 2017, and for certain quarters within that period. PPG included its misleading financial results in press releases and its filings with the Commission. Because of similar accounting misconduct, PPG’s books and records contained intentional inaccuracies during the closing period for the first quarter of 2018; these inaccuracies were later corrected in PPG’s Form 10-Q for that quarter. 3. PPG restated its financial statements for the relevant period on June 28, 2018 (the “Restatement”). The Restatement disclosed 14 instances of accounting misconduct during the relevant period, reduced PPG’s previously reported GAAP pretax income from continuing operations by a cumulative $6 million for 2016 and 2017, and identified a material weakness in PPG’s internal control over financial reporting. 4. Based on the foregoing and the conduct described below, PPG violated Section 17(a) of the Securities Act and Sections 10(b), 13(a), 13(b)(2)(A) and 13(b)(2)(B) of the Exchange Act and Rules 10b-5, 12b-20, 13a-1, 13a-11, and 13a-13 thereunder.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_ppgindus_aaer4094_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2019/33-10701.pdf|page 2] 1. PPG manufactures paint and other specialty industrial, automotive and architectural
coating materials.  From December 2016 through April 2018 (the “relevant period”), PPG
maintained materially inaccurate books and records and insufficient internal accounting controls.
The misstatements resulted from the conduct of a PPG senior accounting officer (“Officer A”) and
employees within PPG’s finance division who manipulated accounting entries.  The misstatements
were designed to enable PPG to meet, or come closer to meeting, analysts’ consensus earnings
estimates.

 2. Officer A made improper accounting determinations and directed subordinate
personnel to delay recording or not to record certain expense accruals, and to misclassify certain
income as from continuing operations, in contravention of generally accepted accounting
principles (“GAAP”).  As a result, PPG’s income from continuing operations in its published
financial results was inflated for the years ended December 31, 2016 and December 31, 2017, and
for certain quarters within that period.  PPG included its misleading financial results in press
releases and its filings with the Commission.  Because of similar accounting misconduct, PPG’s
books and records contained intentional inaccuracies during the closing period for the first quarter
of 2018; these inaccuracies were later corrected in PPG’s Form 10-Q for that quarter.

 3. PPG restated its financial statements for the relevant period on June 28, 2018 (the
“Restatement”).  The Restatement disclosed 14  instances of accounting misconduct during the
relevant period, reduced PPG’s previously reported GAAP pretax income from continuing
operations by a cumulative $6 million for 2016 and 2017, and identified a material weakness in
PPG’s internal control over financial reporting.

 4. Based on the foregoing and the conduct described below, PPG violated Section
17(a) of the Securities Act and Sections 10(b), 13(a), 13(b)(2)(A) and 13(b)(2)(B) of the Exchange
Act and Rules 10b-5, 12b-20, 13a-1, 13a-11, and 13a-13 thereunder.
- [ev_db6834f0e8fa|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/79879/000007987918000039/ppg201710ka.htm|restatement table] Business restructuring charge | 191 | 50 | 26.2 | % | 141 | 0.53
- [ev_c11892042fd3|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/79879/000007987918000039/ppg201710ka.htm|restatement table] Selling, general and administrative | 3,570 | (6 | ) | (c) | 3,564
- [ev_be649b7818b4|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/79879/000007987918000039/ppg201710ka.htm|restatement table] Selling, general and administrative | $3,581 | $7 | (c) | $3,588
- [ev_c69d1f64b32b|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/79879/000007987918000039/ppg201710ka.htm|restatement table] Business restructuring | 195 | (4 | ) | (e) | 191
- [ev_d310b559bdd6|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/79879/000007987918000039/ppg201710ka.htm|restatement table] Selling, general and administrative | 888 | (6 | ) | (c) | 882
- [ev_adf841fccd44|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/79879/000007987918000039/ppg201710ka.htm|restatement table] Net gain on disposals of ownership interests in business affiliates | (13 | ) | (5 | ) | 38.5 | % | (8 | ) | (0.04 | )
- [ev_3d758fb4d1cc|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/79879/000007987918000039/ppg201710ka.htm|restatement table] Gain from sale of the Plaka business | (25 | ) | (1 | ) | 3.2 | % | (24 | ) | (0.09 | )
- [ev_749020e406aa|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/79879/000007987918000039/ppg201710ka.htm|restatement table] Other income | (154 | ) | 4 | (b) | (150 | )
- [ev_98f3357d81c9|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/79879/000007987918000039/ppg201710ka.htm|restatement table] Other income | (131 | ) | 4 | (e) | (127 | )
- [ev_2b1a9b4a0e1f|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/79879/000007987918000039/ppg201710ka.htm|restatement table] Other income | (72 | ) | 3 | (b) | (69 | )

## ex_case_pyxusint_aaer3993_t4 (task4) - PYXUS INTERNATIONAL, INC.
- automated flags: none
- proposed label: `['COST_OF_REVENUE:understated', 'INCOME_TAX_EXPENSE:understated', 'REVENUE:understated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-Q/A filed 2016-05-25 (0000939930-16-000123): adjusted accounts COST_OF_REVENUE:understated, INCOME_TAX_EXPENSE:understated, REVENUE:understated; minor (<5% of total adjustment, not proposed): OTHER_INCOME_EXPENSE:understated, OPERATING_EXPENSES:overstated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This matter concerns violations of the reporting, books and records, and internal accounting control provisions of the Exchange Act by Alliance One, a tobacco processing company, from at least 2011 to 2015. Throughout the period, the processes and control activities designed to support the amounts of inventory, deferred crop costs, and the revenue transactions at Alliance One’s subsidiary in Kenya, Alliance One Tobacco (Kenya) Ltd. (“Alliance One Kenya”), were not sufficient at a local or regional level. Additionally, Alliance One Kenya’s management overrode existing controls and failed to report accounting errors to Alliance One. As a result, Alliance One filed with the Commission materially misstated financial statements in annual and quarterly reports from at least 2011 through the second quarter of 2015. 2. In May 2016, Alliance One filed restated financial statements to correct the accounting errors of Alliance One Kenya, determined that its internal control over financial reporting had not been designed or operating effectively, and reported the existence of material weaknesses in its internal control over financial reporting, which had been remediated. The correction of these errors decreased the reported amount of inventory by approximately $32 million, decreased accounts receivable by approximately $7 million, and decreased retained earnings by approximately $39 million. RESPONDENT 3. Alliance One, a Virginia corporation based in Morrisville, North Carolina, purchases, processes, and sells tobacco leaf. Alliance One’s stock is registered under Section 12(b) of the Exchange Act and is listed on the New York Stock Exchange (NYSE: AOI). Alliance One has a wholly-owned Kenyan subsidiary, Alliance One Kenya. The subsidiary’s operations were downsized and certain operations were largely terminated in 2015. Alliance One maintains regional operating and financial management in Africa (“Alliance One Africa”), which oversaw Alliance One Kenya’s operations. Alliance One Kenya’s financial statements were consolidated into Alliance One’s financial statements. Other than inter-company sales, Alliance One Kenya had one main customer during the relevant time frame (“the Customer”). FACTS 4. Alliance One publicly announced that it was restructuring Alliance One Kenya in June 2015 and terminated the majority of Alliance One Kenya’s management in September 2015. In October 2015, Alliance One Africa’s regional management identified discrepancies in Alliance One Kenya’s physical inventory and learned that Alliance One Kenya’s Customer disputed the [...] 5. On November 7, 2015, Alliance One disclosed that it was delaying filing a quarterly report due to accounting discrepancies it had discovered at Alliance One Kenya. Alliance One announced that the discrepancies consisted primarily of inventory variances and accounts receivable, and could date back to 2008 or earlier. In February 2016, Alliance One announced that its consolidated financial statements for most of its quarterly and annual periods dating back to its fiscal year ended March 31, 2012 could no longer be relied upon, and that accounting discrepancies could also affect earlier periods. 6. Alliance One’s misstated financial statements resulted from improper accounting practices at Alliance One Kenya from at least 2011 through September 2015, including recording fictitious sales, improper revenue recognition, overstating inventory, and understating costs. Alliance One misstated the trade and other receivables, tobacco, cash, advances, other assets, and fixed assets, accounts payable and accrued expenses line items in its financial statements. For the same per
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_pyxusint_aaer3993_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2018/34-84562.pdf|page 2] 1. This matter concerns violations of the reporting, books and records, and internal
accounting control provisions of the Exchange Act by Alliance One, a tobacco processing company,
from at least 2011 to 2015.  Throughout the period, the processes and control activities designed to
support the amounts of inventory, deferred crop costs, and the revenue transactions at Alliance
One’s subsidiary in Kenya, Alliance One Tobacco (Kenya) Ltd. (“Alliance One Kenya”), were not
sufficient at a local or regional level.  Additionally, Alliance One Kenya’s management overrode
existing controls and failed to report accounting errors to Alliance One.  As a result, Alliance One
filed with the Commission materially misstated financial statements in annual and quarterly reports
from at least 2011 through the second quarter of 2015.

2. In May 2016, Alliance One filed restated financial statements to correct the
accounting errors of Alliance One Kenya, determined that its internal control over financial
reporting had not been designed or operating effectively, and reported the existence of material
weaknesses in its internal control over financial reporting, which had been remediated.  The
correction of these errors decreased the reported amount of inventory by approximately $32 million,
decreased accounts receivable by approximately $7 million, and decreased retained earnings by
approximately $39 million.

RESPONDENT

 3. Alliance One, a Virginia corporation based in Morrisville, North Carolina,
purchases, processes, and sells tobacco leaf.  Alliance One’s stock is registered under Section 12(b)
of the Exchange Act and is listed on the New York Stock Exchange (NYSE: AOI).  Alliance One
has a wholly-owned Kenyan subsidiary, Alliance One Kenya.  The subsidiary’s operations were
downsized and certain operations were largely terminated in 2015.  Alliance One maintains
regional operating and financial management in Africa (“Alliance One Africa”), which oversaw
Alliance One Kenya’s operations.  Alliance One Kenya’s financial statements were consolidated
into Alliance One’s financial statements.  Other than inter-company sales, Alliance One Kenya had
one main customer during the relevant time frame (“the Customer”).

FACTS

 4. Alliance One publicly announced that it was restructuring Alliance One Kenya in
June 2015 and terminated the majority of Alliance One Kenya’s management in September 2015.
In October 2015, Alliance One Africa’s regional management identified discrepancies in Alliance
One Kenya’s physical inventory and learned that Alliance One Kenya’s Customer disputed the
- [ev_case_pyxusint_aaer3993_t3_1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2018/34-84562.pdf|page 3] 5. On November 7, 2015, Alliance One disclosed that it was delaying filing a
quarterly report due to accounting discrepancies it had discovered at Alliance One Kenya.
Alliance One announced that the discrepancies consisted primarily of inventory variances and
accounts receivable, and could date back to 2008 or earlier.  In February 2016, Alliance One
announced that its consolidated financial statements for most of its quarterly and annual periods
dating back to its fiscal year ended March 31, 2012 could no longer be relied upon, and that
accounting discrepancies could also affect earlier periods.

 6. Alliance One’s misstated financial statements resulted from improper accounting
practices at Alliance One Kenya from at least 2011 through September 2015, including recording
fictitious sales, improper revenue recognition, overstating inventory, and understating costs.
Alliance One misstated the trade and other receivables, tobacco, cash, advances, other assets, and
fixed assets, accounts payable and accrued expenses line items in its financial statements.  For the
same per
- [ev_3f784bfd7f8b|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/939930/000093993016000123/aoi-20150630x10qa.htm|restatement table] Cost of goods and services sold | 229,598 | 8,456 | — | (1,172 | ) | 236,884
- [ev_005651038147|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/939930/000093993016000123/aoi-20150630x10qa.htm|restatement table] Cost of goods and services sold | 213,913 | 3,797 | — | (1,839 | ) | 215,873
- [ev_081e259c5fcf|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/939930/000093993016000123/aoi-20150630x10qa.htm|restatement table] Income (loss) before income taxes and other items | (24,404 | ) | (8,456 | ) | 2,923 | 634 | (29,303 | )
- [ev_bfa762f28bca|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/939930/000093993016000123/aoi-20150630x10qa.htm|restatement table] Income tax expense (benefit) | (1,362 | ) | (2,174 | ) | 202 | 120 | (3,214 | )
- [ev_fed5f21b91cf|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/939930/000093993016000123/aoi-20150630x10qa.htm|restatement table] Income (loss) before income taxes and other items | (20,992 | ) | (3,797 | ) | 125 | 1,839 | (22,825 | )
- [ev_c373d6d8df53|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/939930/000093993016000123/aoi-20150630x10qa.htm|restatement table] Income tax expense (benefit) | (2,914 | ) | 6,325 | (3,167 | ) | 76 | 320
- [ev_e7484c867915|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/939930/000093993016000123/aoi-20150630x10qa.htm|restatement table] Sales and other operating revenues | $ | 263,812 | $ | — | $ | 2,923 | $ | (455 | ) | $ | 266,282
- [ev_2d82ee3951e5|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/939930/000093993016000123/aoi-20150630x10qa.htm|restatement table] Sales and other operating revenues | $ | 249,017 | $ | — | $ | 125 | $ | — | $ | 249,144

## ex_case_roadrunn_aaer4375_t4 (task4) - Roadrunner Transportation Systems, Inc.
- automated flags: none
- proposed label: `['GOODWILL_INTANGIBLES:overstated', 'IMPAIRMENT_WRITEDOWN:understated', 'INCOME_TAX_EXPENSE:understated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-Q/A filed 2018-01-30 (0001440024-18-000008): adjusted accounts GOODWILL_INTANGIBLES:overstated, IMPAIRMENT_WRITEDOWN:understated, INCOME_TAX_EXPENSE:understated; minor (<5% of total adjustment, not proposed): ACCRUED_LIABILITIES_RESERVES:understated, OPERATING_EXPENSES:understated, TAX_ASSETS_LIABILITIES:overstated, PREPAID_AND_OTHER_ASSETS:overstated, RECEIVABLES:overstated, PROPERTY_EQUIPMENT:overstated, DEPRECIATION_AMORTIZATION:overstated, CREDIT_LOSS_PROVISION:understated, REVENUE:overstated, OTHER_INCOME_EXPENSE:overstated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. From at least July 2013 through January 2017, Roadrunner engaged in a multi-year accounting fraud scheme by manipulating its financial reports to hit prior earnings guidance and analyst projections. Among other things, Roadrunner hid incurred expenses by improperly deferring them and spreading them over multiple quarters to minimize their impact on Roadrunner’s net earnings, avoided writing down assets that were worthless and receivables that were uncollectable, and manipulated earnout liabilities related to Roadrunner’s acquisitions which, in practical effect, created an income “cushion” that could be accessed in future quarters to offset expenses. Roadrunner also concealed its fraud from Roadrunner’s independent auditor. As a result of this conduct, Roadrunner materially misstated its financial results in its earnings releases, earnings calls, and quarterly and annual reports from at least the second quarter of 2013 through the third quarter of 2016.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_roadrunn_aaer4375_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2023/33-11156.pdf|page 2] 1. From at least July 2013 through January 2017, Roadrunner engaged in a multi-year
accounting fraud scheme by manipulating its financial reports to hit prior earnings guidance and
analyst projections. Among other things, Roadrunner hid incurred expenses by improperly
deferring them and spreading them over multiple quarters to minimize their impact on
Roadrunner’s net earnings, avoided writing down assets that were worthless and receivables that
were uncollectable, and manipulated earnout liabilities related to Roadrunner’s acquisitions which,
in practical effect, created an income “cushion” that could be accessed in future quarters to offset
expenses. Roadrunner also concealed its fraud from Roadrunner’s independent auditor. As a result
of this conduct, Roadrunner materially misstated its financial results in its earnings releases,
earnings calls, and quarterly and annual reports from at least the second quarter of 2013 through
the third quarter of 2016.
- [ev_2cc0a66c1ef4|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1440024/000144002418000008/rrts-20160930x10qa.htm|restatement table] Goodwill | 694,302 | (2,174 | ) | (1,896 | ) | — | (9,626 | ) | (372,081 | ) | 3,984 | 312,509
- [ev_0af9c8418147|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1440024/000144002418000008/rrts-20160930x10qa.htm|restatement table] Intangible assets, net | 70,268 | — | (1,000 | ) | — | — | — | — | 69,268
- [ev_8963a6958895|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1440024/000144002418000008/rrts-20160930x10qa.htm|restatement table] Goodwill | 691,118 | (2,136 | ) | (530 | ) | — | (9,626 | ) | 3,984 | 682,810
- [ev_2f3a64c2a187|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1440024/000144002418000008/rrts-20160930x10qa.htm|restatement table] Intangible assets, net | 76,694 | — | (1,000 | ) | — | — | — | 75,694
- [ev_0e3a67c4c772|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1440024/000144002418000008/rrts-20160930x10qa.htm|restatement table] Impairment charges | — | — | — | — | — | 372,081 | — | 372,081
- [ev_f65e8d64e82d|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1440024/000144002418000008/rrts-20160930x10qa.htm|restatement table] Income (loss) before provision for income taxes | 12,954 | (3,287 | ) | (1,041 | ) | (871 | ) | (2,222 | ) | (372,081 | ) | — | (366,548 | )
- [ev_dd5e806ffd52|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1440024/000144002418000008/rrts-20160930x10qa.htm|restatement table] Provision for (benefit from) income taxes | 5,015 | (51,945 | ) | (46,930 | )
- [ev_79ca46429602|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1440024/000144002418000008/rrts-20160930x10qa.htm|restatement table] Income (loss) before provision for income taxes | 20,886 | (3,576 | ) | (6,829 | ) | (1,656 | ) | (6,293 | ) | (372,081 | ) | — | (369,549 | )

## ex_case_rol_aaer4294_t4 (task4) - Rollins, Inc.
- automated flags: none
- proposed label: `['ACCRUED_LIABILITIES_RESERVES:understated', 'DEPRECIATION_AMORTIZATION:overstated', 'GOODWILL_INTANGIBLES:understated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-K filed 2023-02-16 (0000084839-23-000006): adjusted accounts ACCRUED_LIABILITIES_RESERVES:understated, DEPRECIATION_AMORTIZATION:overstated, GOODWILL_INTANGIBLES:understated; minor (<5% of total adjustment, not proposed): TAX_ASSETS_LIABILITIES:understated, PREPAID_AND_OTHER_ASSETS:understated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
This matter involves improper earnings management practices by Rollins, Inc. (“Rollins”). During the quarterly close process in two quarters—the first quarter of 2016 and the second quarter of 2017—Rollins’ then-Chief Financial Officer, Paul Edward Northen, directed reductions to certain corporate-level accounting reserves for the purpose of enabling the company to publicly report earnings per share (“EPS”) in line with research analysts’ consensus estimates. At the time that Northen directed reductions to the reserve accounts, he was aware that the company’s preliminary earnings results were close to, but short of, consensus EPS estimates. Northen directed the reduction in the accounting reserve accounts, which had the effect of increasing the company’s net income, toward the very end of the quarterly close process, without conducting an analysis of the appropriate accounting criteria under generally accepted accounting principles (“GAAP”) and without adequately memorializing the basis for his decision to reduce the accounting reserves at issue. Had these reserves not been reduced, Rollins would have missed consensus EPS estimates in the two quarters by one penny.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_rol_aaer4294_rol_a1|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf|page 2] This matter involves improper earnings management practices by Rollins, Inc. (“Rollins”). During the quarterly close process in two quarters—the first quarter of 2016 and the second quarter of 2017—Rollins’ then-Chief Financial Officer, Paul Edward Northen, directed reductions to certain corporate-level accounting reserves for the purpose of enabling the company to publicly report earnings per share (“EPS”) in line with research analysts’ consensus estimates. At the time that Northen directed reductions to the reserve accounts, he was aware that the company’s preliminary earnings results were close to, but short of, consensus EPS estimates. Northen directed the reduction in the accounting reserve accounts, which had the effect of increasing the company’s net income, toward the very end of the quarterly close process, without conducting an analysis of the appropriate accounting criteria under generally accepted accounting principles (“GAAP”) and without adequately memorializing the basis for his decision to reduce the accounting reserves at issue. Had these reserves not been reduced, Rollins would have missed consensus EPS estimates in the two quarters by one penny.
- [ev_b664699d641b|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/84839/000008483923000006/rol-20221231x10k.htm|restatement table] Other long-term accrued liabilities | ​ | 67,345 | ​ | 11,501 | ​ | 78,846 | ​ | ​ | ​ | ​ | ​ | ​ | ​ | ​ | ​
- [ev_f70a00b49bf2|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/84839/000008483923000006/rol-20221231x10k.htm|restatement table] Depreciation and amortization | ​ | ​ | 94,205 | ​ | ​ | ( 7,647 ) | ​ | ​ | 86,558 | ​ | ​ | 88,329 | ​ | ​ | ( 8,998 ) | ​ | ​ | 79,331 | ​
- [ev_558a3acbaf04|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/84839/000008483923000006/rol-20221231x10k.htm|restatement table] Goodwill | ​ | $ | 721,819 | ​ | $ | 64,685 | ​ | $ | 786,504 | ​ | ​ | ​ | ​ | ​ | ​ | ​ | ​ | ​ | ​

## ex_case_saexplor_aaer4402_t4 (task4) - SAExploration Holdings, Inc.
- automated flags: none
- proposed label: `['RECEIVABLES:overstated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-Q/A filed 2020-02-07 (0001564590-20-003873): adjusted accounts RECEIVABLES:overstated; minor (<5% of total adjustment, not proposed): PREPAID_AND_OTHER_ASSETS:overstated, DEBT_AND_OTHER_LIABILITIES:overstated, OPERATING_EXPENSES:overstated, INCOME_TAX_EXPENSE:overstated, TAX_ASSETS_LIABILITIES:overstated, DEFERRED_REVENUE:understated, REVENUE:overstated, ACCRUED_LIABILITIES_RESERVES:understated, OTHER_INCOME_EXPENSE:understated, COST_OF_REVENUE:overstated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
Litigation Release No. 25700 / April 25, 2023 Accounting and Auditing Enforcement No. 4402 / April 25, 2023 Securities and Exchange Commission v. SAExploration Holdings, Inc., et al., No. 1:20-CV-08423 (S.D.N.Y. filed Oct. 8, 2020) SEC Obtains Final Judgment from Former Executive for His Role in $100 Million Accounting Fraud On April 21, 2023, the U.S. District Court for the Southern District of New York entered final judgment against Jeffrey Hastings for his role in a multi-year accounting fraud engaged in while he was CEO of Houston-based seismic data company SAExploration Holdings, Inc. (SAE). The SEC's amended complaint alleges that Hastings and three other former SAE executives falsely inflated the revenue of SAE by approximately $100 million and concealed their theft of millions of dollars from the company. According to the SEC's amended complaint, Hastings, along with his co-defendants, caused SAE to enter into a series of seismic data acquisition contracts totaling approximately $140 million with a purportedly unrelated Alaska-based company that was in fact controlled by Hastings and co-defendant Brent Whiteley. The amended complaint alleges that SAE improperly recorded approximately $100 million in revenue in light of the Alaskan company's inability to pay and the SAE executives' control of the company. As also alleged, Hastings and his co-defendants misappropriated $12 million from SAE and routed approximately half of those funds back to SAE to create the false impression that the related Alaskan company was actually paying SAE for seismic data, and then kept the remainder of the misappropriated funds for themselves. Without denying the SEC's allegations, Hastings consented to the entry of a final judgment permanently enjoining him from violating Section 17(a) of the Securities Act of 1933 and Sections 10(b), 13(a), 13(b)(2)(A), 13(b)(2)(B), and 13(b)(5) of the Securities Exchange Act of 1934, Rules 10b-5, 12b-20, 13a-1, 13a-11, 13a-13, 13b2-1, 13b2-2, and 13a-14 thereunder, and Section 304(a) of the Sarbanes-Oxley Act of 2002 ("SOX"). The final judgment also orders Hastings to pay $1,116,987.27 in disgorgement plus $194,835.52 in prejudgment interest, for a total of $1,311,822.79, which shall be deemed satisfied by the Order of Restitution entered against Hastings in the criminal case of United States v. Hastings, No. 1:20-cr-534-GHW-1 (S.D.N.Y.). Hastings was also ordered to reimburse SAE $1,206,626 pursuant to Section 304(a) of the SOX. On December 17, 2020, the U.S. District Court for the Southern District of New York entered a final consent judgment against SAE. The SEC's ongoing litigation against other defendants is being conducted by Nick Margida, Peter Lallas and Yael Berger, and supervised by James Connor. Resources Final Judgment - Jeffrey A. Hastings Order - Lori Hastings Return to top SEC homepage About the SEC Budget & Performance Careers Commission Votes Contact Contracts Transparency
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_saexplor_aaer4402_t3_0|input_source|verified_exact|https://www.sec.gov/enforcement-litigation/litigation-releases/lr-25700|] Litigation Release No. 25700 / April 25, 2023

Accounting and Auditing Enforcement No. 4402 / April 25, 2023

Securities and Exchange Commission v. SAExploration Holdings, Inc., et al., No. 1:20-CV-08423 (S.D.N.Y. filed Oct. 8, 2020)

SEC Obtains Final Judgment from Former Executive for His Role in $100 Million Accounting Fraud

On April 21, 2023, the U.S. District Court for the Southern District of New York entered final judgment against Jeffrey Hastings for his role in a multi-year accounting fraud engaged in while he was CEO of Houston-based seismic data company SAExploration Holdings, Inc. (SAE). The SEC's amended complaint alleges that Hastings and three other former SAE executives falsely inflated the revenue of SAE by approximately $100 million and concealed their theft of millions of dollars from the company.

According to the SEC's amended complaint, Hastings, along with his co-defendants, caused SAE to enter into a series of seismic data acquisition contracts totaling approximately $140 million with a purportedly unrelated Alaska-based company that was in fact controlled by Hastings and co-defendant Brent Whiteley. The amended complaint alleges that SAE improperly recorded approximately $100 million in revenue in light of the Alaskan company's inability to pay and the SAE executives' control of the company. As also alleged, Hastings and his co-defendants misappropriated $12 million from SAE and routed approximately half of those funds back to SAE to create the false impression that the related Alaskan company was actually paying SAE for seismic data, and then kept the remainder of the misappropriated funds for themselves.

Without denying the SEC's allegations, Hastings consented to the entry of a final judgment permanently enjoining him from violating Section 17(a) of the Securities Act of 1933 and Sections 10(b), 13(a), 13(b)(2)(A), 13(b)(2)(B), and 13(b)(5) of the Securities Exchange Act of 1934, Rules 10b-5, 12b-20, 13a-1, 13a-11, 13a-13, 13b2-1, 13b2-2, and 13a-14 thereunder, and Section 304(a) of the Sarbanes-Oxley Act of 2002 ("SOX"). The final judgment also orders Hastings to pay $1,116,987.27 in disgorgement plus $194,835.52 in prejudgment interest, for a total of $1,311,822.79, which shall be deemed satisfied by the Order of Restitution entered against Hastings in the criminal case of United States v. Hastings, No. 1:20-cr-534-GHW-1 (S.D.N.Y.). Hastings was also ordered to reimburse SAE $1,206,626 pursuant to Section 304(a) of the SOX.

On December 17, 2020, the U.S. District Court for the Southern District of New York entered a final consent judgment against SAE.

The SEC's ongoing litigation against other defendants is being conducted by Nick Margida, Peter Lallas and Yael Berger, and supervised by James Connor.

Resources

Final Judgment - Jeffrey A. Hastings

Order - Lori Hastings

Return to top

SEC homepage

About the SEC

Budget & Performance

Careers

Commission Votes

Contact

Contracts

Transparency
- [ev_bd51a2f5b206|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1514732/000156459020003873/saex-10qa_20190331.htm|restatement table] Accounts receivable, net | 71,490 | 1,072 | 72,562
- [ev_eeefbe4fba22|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1514732/000156459020003873/saex-10qa_20190331.htm|restatement table] Long-term accounts receivable, net | 52,804 | (52,804 | ) | —
- [ev_7e07ee1dfe07|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1514732/000156459020003873/saex-10qa_20190331.htm|restatement table] Tax credits receivable, net | — | 13,198 | 13,198

## ex_case_santande_aaer4002_t4 (task4) - Santander Consumer USA Holdings Inc.
- automated flags: none
- proposed label: `['ACCRUED_LIABILITIES_RESERVES:overstated', 'LOANS_AND_ALLOWANCE:overstated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-Q/A filed 2016-10-27 (0001580608-16-000242): adjusted accounts ACCRUED_LIABILITIES_RESERVES:overstated, LOANS_AND_ALLOWANCE:overstated; minor (<5% of total adjustment, not proposed): PREPAID_AND_OTHER_ASSETS:overstated, RECEIVABLES:overstated, TAX_ASSETS_LIABILITIES:overstated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. SCUSA is a public consumer finance company that purchases and securitizes subprime automobile loans in the form of retail installment contracts (RICs). More than 75% of the RICs that SCUSA purchases are considered subprime, which means that they may carry higher credit risk and at times are more likely to default than loans issued to borrowers with higher credit scores. By volume, SCUSA issues more subprime securitizations than any other issuer. 2. For at least eight reporting periods, SCUSA failed to calculate and report its incurred credit loss allowance in conformity with Generally Accepted Accounting Principles (“GAAP”). Credit loss allowance reflects whether SCUSA has sufficiently reserved for credit losses on higher risk loans, including subprime loans. SCUSA’s method of assessing impairment for a large category of these loans that had previously been restructured, and its lack of segregation of those loans for evaluation, was not in conformity with GAAP. In addition, SCUSA used an incorrect discount rate and made errors in calculating the accretion of that discount, which also impacted its reporting of the impairment of these assets. 3. SCUSA made these errors for years—beginning before its initial public offering in January 2014 and continuing through most of 2016. As a result of these and other errors, SCUSA restated its financial statements twice during this period. The errors largely resulted from SCUSA’s flawed internal accounting controls, which took years for it to remediate. As a result of this conduct, SCUSA violated the reporting, books and records, and internal accounting controls provisions of the federal securities laws.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_santande_aaer4002_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2018/34-84829.pdf|page 2] 1. SCUSA is a public consumer finance company that purchases and securitizes
subprime automobile loans in the form of retail installment contracts (RICs).  More than 75% of
the RICs that SCUSA purchases are considered subprime, which means that they may carry higher
credit risk and at times are more likely to default than loans issued to borrowers with higher credit
scores.  By volume, SCUSA issues more subprime securitizations than any other issuer.

2. For at least eight reporting periods, SCUSA failed to calculate and report its
incurred credit loss allowance in conformity with Generally Accepted Accounting Principles
(“GAAP”).  Credit loss allowance reflects whether SCUSA has sufficiently reserved for credit
losses on higher risk loans, including subprime loans.  SCUSA’s method of assessing impairment
for a large category of these loans that had previously been restructured, and its lack of segregation
of those loans for evaluation, was not in conformity with GAAP.  In addition, SCUSA used an
incorrect discount rate and made errors in calculating the accretion of that discount, which also
impacted its reporting of the impairment of these assets.

3. SCUSA made these errors for years—beginning before its initial public offering in
January 2014 and continuing through most of 2016.  As a result of these and other errors, SCUSA
restated its financial statements twice during this period.  The errors largely resulted from
SCUSA’s flawed internal accounting controls, which took years for it to remediate.  As a result of
this conduct, SCUSA violated the reporting, books and records, and internal accounting controls
provisions of the federal securities laws.
- [ev_9b9cb441ffd1|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1580608/000158060816000242/restatement-scusa2016q110xq.htm|restatement table] Other liabilities | 235,184 | (28,615 | ) | 206,569
- [ev_5e05fd9ce102|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1580608/000158060816000242/restatement-scusa2016q110xq.htm|restatement table] Various other liabilities | 7,654 | 77,457 | 85,111
- [ev_f12fc5626acd|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1580608/000158060816000242/restatement-scusa2016q110xq.htm|restatement table] Notes payable | 30,948,314 | 184,735 | 2.4 | % | 28,626,060 | 148,856 | 2.1 | %
- [ev_34cb28742899|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1580608/000158060816000242/restatement-scusa2016q110xq.htm|restatement table] Other liabilities | 1,673,019 | — | — | 1,033,756 | — | —
- [ev_12c0a53f7533|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1580608/000158060816000242/restatement-scusa2016q110xq.htm|restatement table] Finance receivables held for sale, net | $ | 2,324,190 | $ | (1,529 | ) | $ | 2,322,661
- [ev_6154a9dc538e|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1580608/000158060816000242/restatement-scusa2016q110xq.htm|restatement table] Finance receivables held for investment, net | 24,082,180 | (120,277 | ) | 23,961,903
- [ev_b597b8001a97|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1580608/000158060816000242/restatement-scusa2016q110xq.htm|restatement table] Finance receivables held for investment, net | $ | 22,897,337 | $ | (364,030 | ) | $ | 22,533,307
- [ev_098a64476d0b|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1580608/000158060816000242/restatement-scusa2016q110xq.htm|restatement table] Personal loans | $ | 869,349 | $ | —
- [ev_3e62e15fc78f|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1580608/000158060816000242/restatement-scusa2016q110xq.htm|restatement table] Personal loans | 1,727,635 | 97,668 | 22.6 | % | 2,128,655 | 111,956 | 21.0 | %

## ex_case_sncr_aaer4302_t4 (task4) - Synchronoss Technologies, Inc.
- automated flags: none
- proposed label: `['DEFERRED_REVENUE:understated', 'GOODWILL_INTANGIBLES:overstated', 'RECEIVABLES:overstated', 'REVENUE:overstated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-K/A filed 2018-07-09 (0001131554-18-000049): adjusted accounts DEFERRED_REVENUE:understated, GOODWILL_INTANGIBLES:overstated, RECEIVABLES:overstated, REVENUE:overstated; minor (<5% of total adjustment, not proposed): TAX_ASSETS_LIABILITIES:understated, INCOME_TAX_EXPENSE:understated, OPERATING_EXPENSES:understated, DEPRECIATION_AMORTIZATION:understated, ACCRUED_LIABILITIES_RESERVES:understated, PROPERTY_EQUIPMENT:understated, PREPAID_AND_OTHER_ASSETS:understated, DEBT_AND_OTHER_LIABILITIES:overstated, OTHER_INCOME_EXPENSE:overstated, COST_OF_REVENUE:understated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
In July 2018, SNCR announced a restatement of its audited financial statements for the fiscal years ended December 31, 2016 and 2015 and restated selected financial data for the fiscal years ended 2014 and 2013 totaling approximately $190 million in cumulative revenues. As part of this announcement, SNCR restated revenues related to certain transactions for which SNCR had recognized revenue improperly and in a manner inconsistent with generally accepted accounting principles (“GAAP”). The restatement primarily related to three categories of transactions, for which SNCR improperly recognized revenue: (1) transactions for which there was not persuasive evidence of an arrangement; (2) acquisitions/divestitures in which SNCR recognized revenue on license agreement(s) instead of combining those purported amounts with the purchase or sales prices; and (3) license/hosting transactions, in which SNCR converted prior multi-term software- as-a-service (“SaaS”) agreements into perpetual license agreements, and improperly recognized the revenue upfront, instead of recognizing it ratably over the term of the arrangements. [...] Certain instances of SNCR’s improper accounting were the result of misconduct by certain of SNCR’s senior executives and other employees.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_sncr_aaer4302_sncr_aaer_sum2|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf|page 2] In July 2018, SNCR announced a restatement of its audited financial statements for the fiscal years ended December 31, 2016 and 2015 and restated selected financial data for the fiscal years ended 2014 and 2013 totaling approximately $190 million in cumulative revenues. As part of this announcement, SNCR restated revenues related to certain transactions for which SNCR had recognized revenue improperly and in a manner inconsistent with generally accepted accounting principles (“GAAP”). The restatement primarily related to three categories of transactions, for which SNCR improperly recognized revenue: (1) transactions for which there was not persuasive evidence of an arrangement; (2) acquisitions/divestitures in which SNCR recognized revenue on license agreement(s) instead of combining those purported amounts with the purchase or sales prices; and (3) license/hosting transactions, in which SNCR converted prior multi-term software- as-a-service (“SaaS”) agreements into perpetual license agreements, and improperly recognized the revenue upfront, instead of recognizing it ratably over the term of the arrangements.
- [ev_case_sncr_aaer4302_sncr_aaer_sum3|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf|page 2] Certain instances of SNCR’s improper accounting were the result of misconduct by certain of SNCR’s senior executives and other employees.
- [ev_3a1b696191c4|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155418000049/sncr-12311710xka.htm|restatement table] Deferred revenues | 27,542 | 33,398 | (151 | ) | (3,360 | ) | 1 | — | 57,430
- [ev_55758bb64e39|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155418000049/sncr-12311710xka.htm|restatement table] Deferred revenues | 12,134 | 52,965 | 531 | — | — | — | 65,630
- [ev_2c7a99d422a2|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155418000049/sncr-12311710xka.htm|restatement table] Goodwill | 269,905 | — | — | (41,358 | ) | — | (3,896 | ) | 224,651
- [ev_c4dd03b9c1a9|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155418000049/sncr-12311710xka.htm|restatement table] Intangible assets, net | 203,864 | — | — | (19,830 | ) | (21,066 | ) | — | 162,968
- [ev_7bf5668a878f|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155418000049/sncr-12311710xka.htm|restatement table] Goodwill | 275,914 | — | — | (54,903 | ) | 16,490 | (3,896 | ) | 233,605
- [ev_34b543bbb495|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155418000049/sncr-12311710xka.htm|restatement table] Intangible assets, net | 215,666 | — | — | (20,941 | ) | (8,560 | ) | — | 186,165
- [ev_2d2eed4f73e8|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155418000049/sncr-12311710xka.htm|restatement table] Goodwill | 278,315 | — | — | (54,901 | ) | 16,488 | (3,896 | ) | 236,006
- [ev_74169ed3b150|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155418000049/sncr-12311710xka.htm|restatement table] Accounts receivable, net | 137,233 | (344 | ) | (36,509 | ) | 7,896 | (802 | ) | — | 107,474
- [ev_fc8274735844|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155418000049/sncr-12311710xka.htm|restatement table] Note receivable from related party | 83,000 | — | — | (12,731 | ) | — | — | 70,269
- [ev_de7cc8396995|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155418000049/sncr-12311710xka.htm|restatement table] Accounts receivable, net | 208,607 | (155 | ) | (60,711 | ) | — | 8,486 | — | 156,227
- [ev_88c444c9acfa|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155418000049/sncr-12311710xka.htm|restatement table] Accounts receivable, net | 154,061 | (174 | ) | (41,754 | ) | — | 8,110 | — | 120,243
- [ev_54cddf37ef14|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155418000049/sncr-12311710xka.htm|restatement table] Accounts receivable, net | 150,790 | (42 | ) | (42,041 | ) | — | 7,659 | — | 116,366
- [ev_ca46b5e0855e|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155418000049/sncr-12311710xka.htm|restatement table] Net revenues | $ | 476,750 | $ | (39,492 | ) | $ | 9,435 | $ | (20,399 | ) | $ | — | $ | — | $ | 426,294
- [ev_3af2147b402a|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155418000049/sncr-12311710xka.htm|restatement table] Net revenues | $ | 428,117 | $ | (26,908 | ) | $ | 1,442 | $ | (30,090 | ) | $ | — | $ | — | $ | 372,561
- [ev_be9888abaae0|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155418000049/sncr-12311710xka.htm|restatement table] Net revenues | $ | 307,301 | $ | (14,563 | ) | $ | (53,322 | ) | $ | (6,000 | ) | $ | — | $ | — | $ | 233,416
- [ev_6e97ee9a5c19|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155418000049/sncr-12311710xka.htm|restatement table] Net revenues | $ | 225,368 | $ | (5,544 | ) | $ | (4,508 | ) | $ | — | $ | — | $ | — | $ | 215,316

## ex_case_steinmar_aaer3704_t4 (task4) - Stein Mart, Inc.
- automated flags: none
- proposed label: `['ACCRUED_LIABILITIES_RESERVES:understated', 'INVENTORY:overstated', 'OTHER_INCOME_EXPENSE:overstated', 'PREPAID_AND_OTHER_ASSETS:understated', 'PROPERTY_EQUIPMENT:understated', 'REVENUE:understated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-Q/A filed 2013-05-03 (0001193125-13-199157): adjusted accounts ACCRUED_LIABILITIES_RESERVES:understated, INVENTORY:overstated, OTHER_INCOME_EXPENSE:overstated, PREPAID_AND_OTHER_ASSETS:understated, PROPERTY_EQUIPMENT:understated, REVENUE:understated; minor (<5% of total adjustment, not proposed): OPERATING_EXPENSES:understated, INCOME_TAX_EXPENSE:overstated, TAX_ASSETS_LIABILITIES:overstated, DEPRECIATION_AMORTIZATION:understated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
From at least 2010 to November 2012, Stein Mart, Inc. (“Stein Mart”) materially misstated its pre-tax income in certain quarterly periods as a result of improperly valuing inventory that was subject to price discounts, or markdowns. During the relevant period, Stein Mart used three types of markdowns: a temporary markdown, which was a temporary price reduction for certain promotional sales; a permanent markdown, which was a permanent price reduction; and a “Perm POS” markdown, which also was a permanent price reduction but the merchandise subject to Perm POS markdowns was marketed in a manner similar to merchandise subject to temporary markdowns. Stein Mart did not value the inventory associated with Perm POS markdowns in accordance with Generally Accepted Accounting Principles (“GAAP”). In particular – despite the fact that merchandise subject to Perm POS markdowns had a permanent price reduction – Stein Mart improperly valued the inventory associated with Perm POS markdowns by writing down the inventory values at the time the product was sold as opposed to immediately when the markdown was taken. Moreover, during the relevant period, Stein Mart had a number of other internal control deficiencies and accounting errors surrounding, among other things, software assets, credit card liabilities, and other inventory-related issues. Ultimately, in May 2013, Stein Mart restated its financial results for the first quarter of 2012, all reporting periods in fiscal year 2011, and its annual reporting period in fiscal year 2010 primarily because of its accounting error involving Perm POS markdowns. As a result, of this error, in the first quarter of 2012, Stein Mart materially overstated its pre-tax income by almost 30%. Moreover, in connection with the restatement, the company acknowledged material weaknesses in internal control over financial reporting. By engaging in the foregoing conduct, Stein Mart violated the reporting, books and records, and internal controls provisions of the federal securities laws, namely Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 12b-20, 13a-1, 13a-11, and 13a-13 thereunder. RESPONDENT Stein Mart, Inc. (“Stein Mart”), a Delaware corporation headquartered in Jacksonville, Florida, is a national apparel retailer with 270 stores operating in 30 states. Stein Mart’s [...] 31. FACTS A. Introduction 1. Stein Mart, as a retail company, carries inventory as one of its most significant assets. Under GAAP, companies value their inventory pursuant to FASB Accounting Standards Codification Topic 330 (“ASC 330”) which requires valuing inventory at the lower of cost or market. To arrive at the lower of cost or market, Stein Mart utilized the Retail Inventory Method (“RIM”), an averaging method commonly used within the retail industry that is consistent with GAAP. 2. Stein Mart, a national retailer, often offers its merchandise to customers at retail price reductions referred to as “markdowns.” As described in greater detail below, proper analysis of these markdowns is critical in properly determining the value of ending inventories. 3. Stein Mart has historically used three categories of markdowns for tracking merchandise: (i) temporary or point of sale (“POS”) markdowns, (ii) permanent markdowns, and (iii) “Perm POS” markdowns. 4. Temporary Markdowns are a temporary reduction in the selling price of an item to stimulate demand or reduce the inventory. Stein Mart used these types of markdowns for certain promotional sales, like a Fourth of July weekend sale. Once the sale period ended, the merchandise subject to a temporary markdo
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_steinmar_aaer3704_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2015/34-75958.pdf|page 2] From at least 2010 to November 2012, Stein Mart, Inc. (“Stein Mart”) materially
misstated its pre-tax income in certain quarterly periods as a result of improperly valuing
inventory that was subject to price discounts, or markdowns.  During the relevant period, Stein
Mart used three types of markdowns: a temporary markdown, which was a temporary price
reduction for certain promotional sales; a permanent markdown, which was a permanent price
reduction; and a “Perm POS” markdown, which also was a permanent price reduction but the
merchandise subject to Perm POS markdowns was marketed in a manner similar to merchandise
subject to temporary markdowns.
Stein Mart did not value the inventory associated with Perm POS markdowns in
accordance with Generally Accepted Accounting Principles (“GAAP”).  In particular – despite
the fact that merchandise subject to Perm POS markdowns had a permanent price reduction –
Stein Mart improperly valued the inventory associated with Perm POS markdowns by writing
down the inventory values at the time the product was sold as opposed to immediately when the
markdown was taken.  Moreover, during the relevant period, Stein Mart had a number of other
internal control deficiencies and accounting errors surrounding, among other things, software
assets, credit card liabilities, and other inventory-related issues.
Ultimately, in May 2013, Stein Mart restated its financial results for the first quarter of
2012, all reporting periods in fiscal year 2011, and its annual reporting period in fiscal year 2010
primarily because of its accounting error involving Perm POS markdowns.  As a result, of this
error, in the first quarter of 2012, Stein Mart materially overstated its pre-tax income by almost
30%.  Moreover, in connection with the restatement, the company acknowledged material
weaknesses in internal control over financial reporting.  By engaging in the foregoing conduct,
Stein Mart violated the reporting, books and records, and internal controls provisions of the
federal securities laws, namely Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act
and Rules 12b-20, 13a-1, 13a-11, and 13a-13 thereunder.
RESPONDENT
Stein Mart, Inc. (“Stein Mart”), a Delaware corporation headquartered in Jacksonville,
Florida, is a national apparel retailer with 270 stores operating in 30 states.  Stein Mart’s
- [ev_case_steinmar_aaer3704_t3_1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2015/34-75958.pdf|page 3] 31.
FACTS
A. Introduction
1. Stein Mart, as a retail company, carries inventory as one of its most significant assets.
Under GAAP, companies value their inventory pursuant to FASB Accounting Standards
Codification Topic 330 (“ASC 330”) which requires valuing inventory at the lower of
cost or market.  To arrive at the lower of cost or market, Stein Mart utilized the Retail
Inventory Method (“RIM”), an averaging method commonly used within the retail
industry that is consistent with GAAP.
2. Stein Mart, a national retailer, often offers its merchandise to customers at retail price
reductions referred to as “markdowns.”  As described in greater detail below, proper
analysis of these markdowns is critical in properly determining the value of ending
inventories.
3. Stein Mart has historically used three categories of markdowns for tracking merchandise:
(i) temporary or point of sale (“POS”) markdowns, (ii) permanent markdowns, and (iii)
“Perm POS” markdowns.
4. Temporary Markdowns are a temporary reduction in the selling price of an item to
stimulate demand or reduce the inventory.  Stein Mart used these types of markdowns for
certain promotional sales, like a Fourth of July weekend sale.  Once the sale period
ended, the merchandise subject to a temporary markdo
- [ev_c7fb07b331e3|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/884940/000119312513199157/d439000d10qa.htm|restatement table] Accrued expenses and other current liabilities | 79,499 | (5,310 | ) | (3)(6) | 74,189
- [ev_095fe3f2be47|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/884940/000119312513199157/d439000d10qa.htm|restatement table] Other liabilities | 34,377 | 20,731 | (2)(6) | 55,108
- [ev_b79888701b87|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/884940/000119312513199157/d439000d10qa.htm|restatement table] Accrued expenses and other current liabilities | (4,444 | ) | 1,913 | (3)(6) | (2,531 | )
- [ev_1bf8df6b9ed7|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/884940/000119312513199157/d439000d10qa.htm|restatement table] Other liabilities | (71 | ) | (753 | ) | (2)(6) | (824 | )
- [ev_b1f44ae7ffc3|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/884940/000119312513199157/d439000d10qa.htm|restatement table] Inventories | 267,019 | (4,239 | ) | (1)(7) | 262,780
- [ev_302703ba9274|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/884940/000119312513199157/d439000d10qa.htm|restatement table] Inventories | (26,509 | ) | 1,826 | (1)(7) | (24,683 | )
- [ev_7cb18bf911d9|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/884940/000119312513199157/d439000d10qa.htm|restatement table] Other income, net | 4,538 | (718 | ) | (3,820 | ) | (4) | —
- [ev_c4aca2d78415|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/884940/000119312513199157/d439000d10qa.htm|restatement table] Other income, net | 8,316 | (4,534 | ) | (3,782 | ) | (4) | —
- [ev_ee436f208ab3|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/884940/000119312513199157/d439000d10qa.htm|restatement table] Prepaid expenses and other current assets | 26,895 | (5,845 | ) | (2)(6)(8) | 21,050
- [ev_f3b2a7157727|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/884940/000119312513199157/d439000d10qa.htm|restatement table] Other assets | 17,551 | 5,336 | (2)(6) | 22,887
- [ev_b0de0b7fb6ae|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/884940/000119312513199157/d439000d10qa.htm|restatement table] Prepaid expenses and other current assets | 1,575 | 1,418 | (2)(6)(8) | 2,993
- [ev_09990d9088a7|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/884940/000119312513199157/d439000d10qa.htm|restatement table] Other assets | (501 | ) | 341 | (2)(6) | (160 | )
- [ev_7367e98df649|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/884940/000119312513199157/d439000d10qa.htm|restatement table] Property and equipment, net | 104,353 | 9,503 | (2)(8) | 113,856
- [ev_1ea81ed0324d|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/884940/000119312513199157/d439000d10qa.htm|restatement table] Loss on disposal of property and equipment | — | 40 | (8) | 40
- [ev_989d53b69f21|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/884940/000119312513199157/d439000d10qa.htm|restatement table] Acquisition of property and equipment | (5,424 | ) | (1,695 | ) | (2)(8) | (7,119 | )
- [ev_c393ec5c1b37|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/884940/000119312513199157/d439000d10qa.htm|restatement table] Net sales | $ | 303,392 | $ | — | $ | 6,316 | (4)(5) | $ | 309,708
- [ev_8b13bc7e332e|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/884940/000119312513199157/d439000d10qa.htm|restatement table] Net sales | $ | 303,546 | $ | — | $ | 5,672 | (4) | $ | 309,218

## ex_case_supermic_aaer4161_t4 (task4) - Super Micro Computer, Inc.
- automated flags: none
- proposed label: `['ACCRUED_LIABILITIES_RESERVES:understated', 'INVENTORY:understated', 'PREPAID_AND_OTHER_ASSETS:understated', 'RECEIVABLES:overstated', 'REVENUE:overstated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-Q/A filed 2019-05-17 (0001375365-19-000037): adjusted accounts ACCRUED_LIABILITIES_RESERVES:understated, INVENTORY:understated, PREPAID_AND_OTHER_ASSETS:understated, RECEIVABLES:overstated, REVENUE:overstated; minor (<5% of total adjustment, not proposed): COST_OF_REVENUE:overstated, TAX_ASSETS_LIABILITIES:understated, OPERATING_EXPENSES:overstated, OTHER_INCOME_EXPENSE:understated, INCOME_TAX_EXPENSE:overstated, PROPERTY_EQUIPMENT:understated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. Super Micro Computer, Inc., a producer of computer servers headquartered in California, engaged in improper accounting—prematurely recognizing revenue and understating expenses from at least fiscal year (“FY”) 2015 through FY 2017.2 As a result, Super Micro filed with the Commission materially misstated financial statements in its annual, quarterly and current reports during the period. 2. Super Micro’s executives pushed employees to maximize end-of-quarter revenue and minimize expenses, without devising and maintaining sufficient internal accounting controls to record revenue and expenses in conformity with U.S. Generally Accepted Accounting Principles (“GAAP”). Super Micro improperly accelerated revenue recognition and reporting by: (1) recognizing revenue before delivering the goods to customers; (2) sending goods to customers prior to the customer-specified delivery date; (3) improperly changing the shipment terms to a large Super Micro customer in order to recognize revenue upon shipment rather than when the goods were delivered to the customer; (4) recognizing revenue with respect to transactions that included customer acceptance terms before the customers had accepted the goods; (5) sending incomplete or mis-assembled goods to customers at the end of quarters; (6) recognizing revenue on sales to a large distributor upon shipment, when the revenue should have been recognized when Super Micro received payment from the distributor; (7) holding the bill of lading for certain [...] 3. Super Micro also improperly under-reported certain expenses by misusing its cooperative marketing program to pay a variety of unrelated expenses, such as warehousing costs for goods at quarter end, shipping costs, and product repair costs. Super Micro employees also submitted claims for funds to which Super Micro was not entitled in connection with a vendor’s cooperative marketing program. In addition, Super Micro over-valued inventory and under-stated expenses by failing to reduce inventory and record an associated expense in instances where Super Micro no longer held the inventory for sale. 4. Accordingly, Super Micro violated certain antifraud, reporting, books and records, and internal accounting controls provisions of the federal securities laws.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_supermic_aaer4161_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2020/33-10822.pdf|page 2] 1. Super Micro Computer, Inc., a producer of computer servers headquartered in
California, engaged in improper accounting—prematurely recognizing revenue and understating
expenses from at least fiscal year (“FY”) 2015 through FY 2017.2  As a result, Super Micro filed
with the Commission materially misstated financial statements in its annual, quarterly and current
reports during the period.

2. Super Micro’s executives pushed employees to maximize end-of-quarter revenue
and minimize expenses, without devising and maintaining sufficient internal accounting controls to
record revenue and expenses in conformity with U.S. Generally Accepted Accounting Principles
(“GAAP”).  Super Micro improperly accelerated revenue recognition and reporting by:  (1)
recognizing revenue before delivering the goods to customers; (2) sending goods to customers
prior to the customer-specified delivery date; (3) improperly changing the shipment terms to a
large Super Micro customer in order to recognize revenue upon shipment rather than when the
goods were delivered to the customer; (4) recognizing revenue with respect to transactions that
included customer acceptance terms before the customers had accepted the goods; (5) sending
incomplete or mis-assembled goods to customers at the end of quarters; (6) recognizing revenue on
sales to a large distributor upon shipment, when the revenue should have been recognized when
Super Micro received payment from the distributor; (7) holding the bill of lading for certain
- [ev_case_supermic_aaer4161_t3_1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2020/33-10822.pdf|page 3] 3. Super Micro also improperly under-reported certain expenses by misusing its
cooperative marketing program to pay a variety of unrelated expenses, such as warehousing costs
for goods at quarter end, shipping costs, and product repair costs.  Super Micro employees also
submitted claims for funds to which Super Micro was not entitled in connection with a vendor’s
cooperative marketing program.  In addition, Super Micro over-valued inventory and under-stated
expenses by failing to reduce inventory and record an associated expense in instances where Super
Micro no longer held the inventory for sale.

4. Accordingly, Super Micro violated certain antifraud, reporting, books and records,
and internal accounting controls provisions of the federal securities laws.
- [ev_b03a6d6d4f6c|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Accounts payable (1) | $ | 348,733 | $ | (1,362 | ) | $ | — | $ | 3,957 | $ | 32,178 | $ | — | $ | 383,506
- [ev_28ed91acd861|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Accrued liabilities (1) | 70,893 | (285 | ) | 6,877 | 20,724 | 4,181 | — | 102,390
- [ev_74a0714cf065|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Other long-term liabilities | 60,647 | — | 6,003 | — | — | — | 66,650
- [ev_b0bb15adbaeb|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Accounts payable | 50,407 | 8,428 | 58,835
- [ev_40863d2d3a20|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Accrued liabilities | — | 9,722 | 9,722
- [ev_8873e14aa0f9|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Inventories | 642,314 | 52,422 | — | 23,043 | 908 | — | 718,687
- [ev_84d750104d6f|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Inventories | 448,980 | 48,714 | — | 18,205 | 908 | — | 516,807
- [ev_6e5269a7c567|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Provision for excess and obsolete inventories | 6,026 | 26 | 6,052
- [ev_81e5910ed57b|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Inventories | (21,809 | ) | (7,874 | ) | (29,683 | )
- [ev_7ddd0cfc7186|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Prepaid expenses and other current assets (1) | 13,485 | — | — | — | 89,321 | — | 102,806
- [ev_80f0f2dffc92|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Other assets | 14,040 | — | — | — | (3,557 | ) | — | 10,483
- [ev_6b2a27c47386|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Prepaid expenses and other current assets | — | 14,948 | 14,948
- [ev_578c369f2adb|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Prepaid expenses and other current assets (1) | 13,435 | — | — | — | 65,992 | — | 79,427
- [ev_c243bc525d7b|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Other assets | 8,546 | — | — | — | 4,339 | — | 12,885
- [ev_2ff5c00ba410|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Accounts receivable, net (1)* | 391,334 | (62,968 | ) | — | — | (57,630 | ) | — | 270,736
- [ev_f13d29e8f640|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Accounts receivable, net | $ | 7,614 | $ | 780 | $ | 8,394
- [ev_3bc5f85a7600|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Accounts receivable, net (1)* | 288,941 | (60,590 | ) | — | — | (53,418 | ) | — | 174,933
- [ev_3d59f0649c1f|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Accounts receivable, net | $ | 4,678 | $ | (4,629 | ) | $ | 49
- [ev_10c3598c195e|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Allowance for doubtful accounts | 1,014 | 47 | 1,061
- [ev_4a0e2d140827|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Net sales (1) | $ | 631,124 | $ | (14,022 | ) | $ | (2,304 | ) | $ | — | $ | — | $ | — | $ | 614,798
- [ev_effe5eab3963|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Net sales | $ | 4,069 | $ | 6,148 | $ | 10,217
- [ev_0b833f5d32ad|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Net sales (1) | $ | 1,812,046 | $ | (6,317 | ) | $ | 1,032 | $ | — | $ | — | $ | — | $ | 1,806,761
- [ev_1ec83141daf8|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Net sales | $ | 14,414 | $ | 5,777 | $ | 20,191
- [ev_39c925edaf38|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1375365/000137536519000037/smci-20170331x10qxa.htm|restatement table] Net sales (1) | $ | 532,721 | $ | (20,638 | ) | $ | 1,385 | $ | — | $ | — | $ | — | $ | 513,468

## ex_case_surgalig_aaer4318_t4 (task4) - Surgalign Holdings, Inc.
- automated flags: none
- proposed label: `['INVENTORY:overstated', 'OPERATING_EXPENSES:understated', 'RECEIVABLES:overstated', 'REVENUE:understated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-K/A filed 2020-06-08 (0001193125-20-162640): adjusted accounts INVENTORY:overstated, OPERATING_EXPENSES:understated, RECEIVABLES:overstated, REVENUE:understated; minor (<5% of total adjustment, not proposed): INCOME_TAX_EXPENSE:understated, ACCRUED_LIABILITIES_RESERVES:understated, IMPAIRMENT_WRITEDOWN:understated, TAX_ASSETS_LIABILITIES:understated, GOODWILL_INTANGIBLES:overstated, PREPAID_AND_OTHER_ASSETS:understated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. From 2015 through 2019, RTI shipped orders weeks or months before its customers had originally requested delivery, thereby pulling sales forward from future quarters, to address projected quarterly revenue shortfalls. In some instances, RTI did so after requesting and obtaining customer permission; in other instances, RTI shipped orders early without customer approval and then prematurely recognized revenue for the sales. In multiple quarters, RTI would not have met its revenue guidance without these undisclosed pull-forwards. RTI and its former senior management, including its CFO until September 2017, Robert Jordheim, did not disclose to investors that RTI’s apparent success at achieving its revenue guidance resulted from its reliance on pull-forwards, and they did not disclose the known uncertainty that this practice created for RTI’s future revenue streams. In 2020, RTI issued a restatement to correct, among other things, its [...] 2. Surgalign Holdings, Inc. (formerly known as RTI Surgical Holdings, Inc., and RTI Surgical, Inc. (“RTI”)) is a Delaware corporation with its principal place of business in Deerfield, Illinois, and currently has a class of securities registered pursuant to Section 12(b) of the Exchange Act. Surgalign’s common stock trades on the Nasdaq exchange under the symbol “SRGA.” Surgalign files periodic reports, including annual reports on Form 10-K and quarterly reports on Form 10-Q, with the Commission pursuant to Section 13(a) of the Exchange Act and related rules thereunder. During the relevant period, RTI had a class of securities registered pursuant to Section 12(b) of the Exchange Act, and its stock traded on the Nasdaq exchange under the symbol “RTIX.” 3. Jordheim
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_surgalig_aaer4318_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2022/33-11088.pdf|page 2] 1. From 2015 through 2019, RTI shipped orders weeks or months before its customers
had originally requested delivery, thereby pulling sales forward from future quarters, to address
projected quarterly revenue shortfalls.   In some instances, RTI did so after requesting and
obtaining customer permission; in other instances, RTI shipped orders early without customer
approval and then prematurely recognized revenue for the sales.  In multiple quarters, RTI would
not have met its revenue guidance without these undisclosed pull-forwards.  RTI and its former
senior management, including its CFO until September 2017, Robert Jordheim, did not disclose to
investors that RTI’s apparent success at achieving its revenue guidance resulted from its reliance
on pull-forwards, and they did not disclose the known uncertainty that this practice created for
RTI’s future revenue streams.  In 2020, RTI issued a restatement to correct, among other things, its
- [ev_case_surgalig_aaer4318_t3_1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2022/33-11088.pdf|page 3] 2. Surgalign Holdings, Inc. (formerly known as RTI Surgical Holdings, Inc., and
RTI Surgical, Inc. (“RTI”)) is a Delaware corporation with its principal place of business in
Deerfield, Illinois, and currently has a class of securities registered pursuant to Section 12(b) of the
Exchange Act.  Surgalign’s common stock trades on the Nasdaq exchange under the symbol
“SRGA.”  Surgalign files periodic reports, including annual reports on Form 10-K and quarterly
reports on Form 10-Q, with the Commission pursuant to Section 13(a) of the Exchange Act and
related rules thereunder.  During the relevant period, RTI had a class of securities registered
pursuant to Section 12(b) of the Exchange Act, and its stock traded on the Nasdaq exchange under
the symbol “RTIX.”
3. Jordheim
- [ev_54d8d95810bd|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1760173/000119312520162640/d925332d10ka.htm|restatement table] Inventories—net | 106,694 | 586 | 107,280
- [ev_a6b6fc187d74|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1760173/000119312520162640/d925332d10ka.htm|restatement table] Inventories | (4,331 | ) | 488 | (3,843 | )
- [ev_e44fee6f0f65|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1760173/000119312520162640/d925332d10ka.htm|restatement table] Inventories | (411 | ) | (728 | ) | (1,139 | )
- [ev_e30c6c9a7d3d|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1760173/000119312520162640/d925332d10ka.htm|restatement table] Inventories | (4,572 | ) | 1,792 | (2,780 | )
- [ev_733ab551c21e|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1760173/000119312520162640/d925332d10ka.htm|restatement table] Inventories | (5,843 | ) | 85 | (5,758 | )
- [ev_6b6ca0e294d3|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1760173/000119312520162640/d925332d10ka.htm|restatement table] Marketing, general and administrative | 107,439 | 111 | 107,550
- [ev_5ec6fa540f38|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1760173/000119312520162640/d925332d10ka.htm|restatement table] Marketing, general and administrative | 115,103 | (94 | ) | 115,009
- [ev_b25eb2a6ab87|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1760173/000119312520162640/d925332d10ka.htm|restatement table] Research and development | 13,375 | (60 | ) | 13,315
- [ev_08bcb3a3b499|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1760173/000119312520162640/d925332d10ka.htm|restatement table] Severance and restructuring costs | 12,173 | (157 | ) | 12,016
- [ev_1e5122b2f641|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1760173/000119312520162640/d925332d10ka.htm|restatement table] Marketing, general and administrative | 29,671 | 38 | 29,709
- [ev_e175690e8c0d|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1760173/000119312520162640/d925332d10ka.htm|restatement table] Accounts receivable | $ | 41,594 | $ | 187 | $ | 41,781
- [ev_f02699072ff7|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1760173/000119312520162640/d925332d10ka.htm|restatement table] Accounts receivable | 5,073 | (170 | ) | 4,903
- [ev_c511885eb435|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1760173/000119312520162640/d925332d10ka.htm|restatement table] Accounts receivable | (7,640 | ) | 1,455 | (6,185 | )
- [ev_88c5a6a3bd95|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1760173/000119312520162640/d925332d10ka.htm|restatement table] Accounts receivable | 9,540 | (2,474 | ) | 7,066
- [ev_bac46d994fba|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1760173/000119312520162640/d925332d10ka.htm|restatement table] Accounts receivable | (6,587 | ) | 69 | (6,518 | )
- [ev_bb1b0e9af768|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1760173/000119312520162640/d925332d10ka.htm|restatement table] Revenues | $ | 282,293 | $ | 838 | $ | 283,131
- [ev_fe09bfe2392d|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1760173/000119312520162640/d925332d10ka.htm|restatement table] Revenues | $ | 279,563 | $ | 786 | $ | 280,349
- [ev_1893efb115f2|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1760173/000119312520162640/d925332d10ka.htm|restatement table] Revenues | $ | 69,939 | $ | 475 | $ | 70,414
- [ev_dc5550bf113f|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1760173/000119312520162640/d925332d10ka.htm|restatement table] Revenues | $ | 67,351 | $ | 166 | $ | 67,517
- [ev_a0c85c9a50c3|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1760173/000119312520162640/d925332d10ka.htm|restatement table] Revenues | $ | 140,575 | $ | (1,049 | ) | $ | 139,526

## ex_case_swisherh_aaer3775_t4 (task4) - Swisher Hygiene Inc.
- automated flags: none
- proposed label: `['GOODWILL_INTANGIBLES:understated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-Q/A filed 2013-02-20 (0001354488-13-000771): adjusted accounts GOODWILL_INTANGIBLES:understated; minor (<5% of total adjustment, not proposed): TAX_ASSETS_LIABILITIES:understated, ACCRUED_LIABILITIES_RESERVES:understated, RECEIVABLES:understated, REVENUE:overstated, PROPERTY_EQUIPMENT:overstated, PREPAID_AND_OTHER_ASSETS:overstated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. Swisher reported materially misstated financial results to the investing public and in filings with the Commission during the first three quarters of 2011. The filings with the Commission included Registration Statements, Forms 8-K and quarterly reports on Forms 10-Q. 2. The improper accounting involved, among other things, the accounting for business combinations in a manner that was not in conformity with Generally Accepted Accounting Principles (“GAAP”), as well as the improper use of reserve accounts to reduce losses. 3. In addition, beginning in the second quarter of 2011 and continuing through the remainder of that year, Swisher engaged in a scheme to manage reported financial results to predetermined Adjusted EBITDA targets.2 The scheme, orchestrated by one or more senior officers of Swisher, occurred during the financial statement closing process for each of the relevant periods and involved the manipulation and recording of accounting entries that were not in conformity with GAAP in order to achieve a predetermined target. Once the desired target was achieved, the financial statement closing process would cease with no further analysis of other significant accounts. Accounting entries that were utilized in furtherance of the scheme included those related to earnout accruals, compensation for employees of acquired entities, unfavorable contracts, insurance reserves and the allowance for doubtful accounts receivable. 4. As a result of the improper accounting, on February 19, 20 and 21, 2013, respectively, Swisher filed amended and restated quarterly reports on Forms 10-Q/A for the quarterly periods ended March 31, 2011, June 30, 2011 and September 30, 2011. [...] 5. Swisher also acknowledged in its Form 10-K for the fiscal year ended December 31, 2011, filed on February 26, 2013, and in its amended Forms 10-Q for 2011 that as of those reporting periods, Swisher’s internal control over financial reporting and disclosure controls and procedures were not effective as a result of material weaknesses in the company’s internal control over financial reporting. RESPONDENT
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_swisherh_aaer3775_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2016/33-10081.pdf|page 2] 1. Swisher reported materially misstated financial results to the investing public and
in filings with the Commission during the first three quarters of 2011.  The filings with the
Commission included Registration Statements, Forms 8-K and quarterly reports on Forms 10-Q.

2. The improper accounting involved, among other things, the accounting for
business combinations in a manner that was not in conformity with Generally Accepted
Accounting Principles (“GAAP”), as well as the improper use of reserve accounts to reduce
losses.

3.  In addition, beginning in the second quarter of 2011 and continuing through the
remainder of that year, Swisher engaged in a scheme to manage reported financial results to
predetermined Adjusted EBITDA targets.2  The scheme, orchestrated by one or more senior
officers of Swisher, occurred during the financial statement closing process for each of the
relevant periods and involved the manipulation and recording of accounting entries that were not
in conformity with GAAP in order to achieve a predetermined target.  Once the desired target
was achieved, the financial statement closing process would cease with no further analysis of
other significant accounts.  Accounting entries that were utilized in furtherance of the scheme
included those related to earnout accruals, compensation for employees of acquired entities,
unfavorable contracts, insurance reserves and the allowance for doubtful accounts receivable.

4. As a result of the improper accounting, on February 19, 20 and 21, 2013,
respectively, Swisher filed amended and restated quarterly reports on Forms 10-Q/A for the
quarterly periods ended March 31, 2011, June 30, 2011 and September 30, 2011.
- [ev_case_swisherh_aaer3775_t3_1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2016/33-10081.pdf|page 3] 5. Swisher also acknowledged in its Form 10-K for the fiscal year ended December
31, 2011, filed on February 26, 2013, and in its amended Forms 10-Q for 2011 that as of those
reporting periods, Swisher’s internal control over financial reporting and disclosure controls and
procedures were not effective as a result of material weaknesses in the company’s internal
control over financial reporting.

RESPONDENT
- [ev_98553194baba|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1504747/000135448813000771/swsh_10qa.htm|restatement table] Intangible assets | 30,721 | 11,579 | 42,300
- [ev_8c771883ef63|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1504747/000135448813000771/swsh_10qa.htm|restatement table] Goodwill | 49,862 | (8,099 | ) | 41,763
- [ev_ae0503a84237|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1504747/000135448813000771/swsh_10qa.htm|restatement table] Other intangibles | 6,778 | 1,264 | 8,042
- [ev_b914b61c884f|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1504747/000135448813000771/swsh_10qa.htm|restatement table] Goodwill | 8,273 | (1,124 | ) | 7,149

## ex_case_underarm_aaer4220_t4 (task4) - Under Armour, Inc.
- automated flags: none
- proposed label: `[]` (UNREVIEWED draft)
- proposed explanation: No restatement table in the corrective filings searched; UNREVIEWED Task 3 draft label is NARRATIVE_DISTORTION (no booked account).
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This matter concerns Under Armour’s failure to disclose material information about its revenue management practices that rendered statements it made misleading. Since becoming a publicly traded company, Under Armour has emphasized its consistent revenue growth, and regularly reported revenue and revenue growth that exceeded analysts’ consensus estimates (“analysts’ revenue estimates”). For 26 consecutive quarters, beginning in the second quarter of 2010, Under Armour’s reported year-over-year revenue growth exceeded 20%, and Under Armour repeatedly highlighted this growth streak in earnings calls and earnings releases. 2. By the second half of 2015, Under Armour’s internal revenue and revenue growth forecasts for the third and fourth quarters of 2015 began to indicate shortfalls from analysts’ revenue estimates. Concerned about the possible negative impact on the company’s stock price that could result from missing these estimates, Under Armour sought to accelerate, or “pull forward,” existing orders that customers had requested be shipped in future quarters that could be completed in the current quarter to close the gap between its internal forecasts and analysts’ revenue estimates. To effectuate this, Under Armour typically asked customers to accept shipment of certain products in the current quarter that they had already ordered for delivery in the next quarter. 3. For six consecutive quarters from the third quarter of 2015 through the fourth quarter of 2016 (the “Relevant Period”), Under Armour used pull forwards to help it meet analysts’ revenue estimates. During the Relevant Period, Under Armour pulled forward approximately $408 million in orders. Under Armour’s failure to disclose to investors the impact of its pull forward practices was misleading.2 Without these pull forwards each quarter, Under Armour would have missed analysts’ revenue estimates throughout the Relevant Period, and would have missed its better than 20% revenue growth streak in the fourth quarter of 2015 and the third quarter of 2016. On January 31, 2017, the day Under Armour announced that it missed analysts’ revenue estimates for the fourth quarter and full-year 2016, the company’s stock price dropped by approximately 23%. Under Armour’s year-over-year growth rate for each quarter has remained in the single digits or negative since that time. 4. As a result of Under Armour’s failure to disclose the impact of its pull forward practice on revenue growth, Under Armour’s public statements were materially misleading. In particular, throughout the Relevant Period, Under Armour made positive statements regarding its revenue growth rate and the factors contributing to the revenue growth rate, without disclosing the significant impact on revenue from its use of pull forwards. Under Armour also failed to [...] 5. As a result of such conduct, and as described in more detail below, Under Armour violated Sections 17(a)(2) and 17(a)(3) of the Securities Act and Section 13(a) of the Exchange Act and Rules 13a-1, 13a-11, 13a-13, and 12b-20 thereunder.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_underarm_aaer4220_t3_0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2021/33-10940.pdf|page 2] 1. This matter concerns Under Armour’s failure to disclose material information
about its revenue management practices that rendered statements it made misleading. Since
becoming a publicly traded company, Under Armour has emphasized its consistent revenue
growth, and regularly reported revenue and revenue growth that exceeded analysts’ consensus
estimates (“analysts’ revenue estimates”). For 26 consecutive quarters, beginning in the second
quarter of 2010, Under Armour’s reported year-over-year revenue growth exceeded 20%, and
Under Armour repeatedly highlighted this growth streak in earnings calls and earnings releases.
2. By the second half of 2015, Under Armour’s internal revenue and revenue growth
forecasts for the third and fourth quarters of 2015 began to indicate shortfalls from analysts’
revenue estimates. Concerned about the possible negative impact on the company’s stock price
that could result from missing these estimates, Under Armour sought to accelerate, or “pull
forward,” existing orders that customers had requested be shipped in future quarters that could be
completed in the current quarter to close the gap between its internal forecasts and analysts’
revenue estimates. To effectuate this, Under Armour typically asked customers to accept
shipment of certain products in the current quarter that they had already ordered for delivery in
the next quarter.
3. For six consecutive quarters from the third quarter of 2015 through the fourth
quarter of 2016 (the “Relevant Period”), Under Armour used pull forwards to help it meet
analysts’ revenue estimates. During the Relevant Period, Under Armour pulled forward
approximately $408 million in orders. Under Armour’s failure to disclose to investors the impact
of its pull forward practices was misleading.2 Without these pull forwards each quarter, Under
Armour would have missed analysts’ revenue estimates throughout the Relevant Period, and
would have missed its better than 20% revenue growth streak in the fourth quarter of 2015 and
the third quarter of 2016. On January 31, 2017, the day Under Armour announced that it missed
analysts’ revenue estimates for the fourth quarter and full-year 2016, the company’s stock price
dropped by approximately 23%. Under Armour’s year-over-year growth rate for each quarter has
remained in the single digits or negative since that time.
4. As a result of Under Armour’s failure to disclose the impact of its pull forward
practice on revenue growth, Under Armour’s public statements were materially misleading. In
particular, throughout the Relevant Period, Under Armour made positive statements regarding its
revenue growth rate and the factors contributing to the revenue growth rate, without disclosing
the significant impact on revenue from its use of pull forwards. Under Armour also failed to
- [ev_case_underarm_aaer4220_t3_1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2021/33-10940.pdf|page 3] 5. As a result of such conduct, and as described in more detail below, Under Armour
violated Sections 17(a)(2) and 17(a)(3) of the Securities Act and Section 13(a) of the Exchange
Act and Rules 13a-1, 13a-11, 13a-13, and 12b-20 thereunder.

## ex_case_universa_aaer3494_t4 (task4) - Universal Travel Group
- automated flags: none
- proposed label: `['COST_OF_REVENUE:understated', 'OPERATING_EXPENSES:overstated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-Q/A filed 2009-10-29 (0001144204-09-055158): adjusted accounts COST_OF_REVENUE:understated, OPERATING_EXPENSES:overstated; minor (<5% of total adjustment, not proposed): none.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
The Securities and Exchange Commission today announced the filing of fraud and related charges against Universal Travel Group (UTG), a China-based travel services company, its former CEO and Chair, Jiangping Jiang (Jiang), and its former Director, Secretary and Interim CFO, Jing Xie (Xie). UTG, Jiang and Xie have agreed to settle the SEC's claims against them. The Commission alleges that UTG, Jiang and Xie failed to disclose cash transfers of approximately $41 million to thirty-four unknown entities in Hong Kong and China between September 2008 and March 2011. The transferred cash derived from private and public stock offerings in the U.S., and UTG claims it was returned to Chinese accounts of its subsidiaries as part of a currency exchange. The complaint alleges that the undisclosed transfers rendered false and misleading the risk factor and liquidity discussions in UTG's public disclosure. The Commission alleges further that the defendants failed to disclose further risks arising from UTG's receipt and usages of cash revenues, and from its inadequate controls over cash and its failure properly to document cash transactions. Further, prior to June 2011 the Commission alleges that the defendants falsely described UTG's business organization, failing to disclose that UTG had transferred certain subsidiaries to third parties pursuant to agreements designed to give UTG the economic benefits of ownership, and UTG materially overstated its revenues and profits in its quarterly reports in 2010. In 2010, UTG is also alleged to have failed to obtain an auditor's attestation to its assessment of internal controls. Jiang and Xie are alleged to have knowingly failed to establish proper internal controls at UTG, caused documents to be falsified, and falsely certified to UTG's internal controls for 2010. In the settled complaint, the Commission alleges that UTG, Jiang and Xie violated the antifraud provisions of the securities laws, Section 17(a) of the Securities Act of 1933 and Section 10(b) of the Securities Exchange Act of 1934 (Exchange Act) and Rule 10b-5 thereunder. The Commission further alleges violations of, or aiding and abetting violations of, the reporting, recordkeeping and internal controls provisions of the federal securities laws, Sections 13(a), 13(b)(2)(A) & (B), and 13(b)(5) of the Exchange Act and Rules 12b-20, 13a-1, 13a-13, 13a-14 and 13b2-1 thereunder. Without admitting or denying the allegations, UTG, Jiang and Xie have consented to the entry of final judgments that: (i) permanently enjoins them from future violations of the federal securities laws; (ii) orders UTG, Jiang and Xie to pay civil penalties of $750,000, $125,000 and $60,000, respectively; and (iii) bars Jiang and Xie from serving as an officer or director of a public company for five years. The proposed settlement is subject to approval by the court.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_universa_aaer3494_t3_0|input_source|verified_exact|https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22823|] The Securities and Exchange Commission today announced the filing of fraud and related charges against Universal Travel Group (UTG), a China-based travel services company, its former CEO and Chair, Jiangping Jiang (Jiang), and its former Director, Secretary and Interim CFO, Jing Xie (Xie). UTG, Jiang and Xie have agreed to settle the SEC's claims against them.

The Commission alleges that UTG, Jiang and Xie failed to disclose cash transfers of approximately $41 million to thirty-four unknown entities in Hong Kong and China between September 2008 and March 2011. The transferred cash derived from private and public stock offerings in the U.S., and UTG claims it was returned to Chinese accounts of its subsidiaries as part of a currency exchange. The complaint alleges that the undisclosed transfers rendered false and misleading the risk factor and liquidity discussions in UTG's public disclosure. The Commission alleges further that the defendants failed to disclose further risks arising from UTG's receipt and usages of cash revenues, and from its inadequate controls over cash and its failure properly to document cash transactions. Further, prior to June 2011 the Commission alleges that the defendants falsely described UTG's business organization, failing to disclose that UTG had transferred certain subsidiaries to third parties pursuant to agreements designed to give UTG the economic benefits of ownership, and UTG materially overstated its revenues and profits in its quarterly reports in 2010. In 2010, UTG is also alleged to have failed to obtain an auditor's attestation to its assessment of internal controls. Jiang and Xie are alleged to have knowingly failed to establish proper internal controls at UTG, caused documents to be falsified, and falsely certified to UTG's internal controls for 2010.

In the settled complaint, the Commission alleges that UTG, Jiang and Xie violated the antifraud provisions of the securities laws, Section 17(a) of the Securities Act of 1933 and Section 10(b) of the Securities Exchange Act of 1934 (Exchange Act) and Rule 10b-5 thereunder. The Commission further alleges violations of, or aiding and abetting violations of, the reporting, recordkeeping and internal controls provisions of the federal securities laws, Sections 13(a), 13(b)(2)(A) & (B), and 13(b)(5) of the Exchange Act and Rules 12b-20, 13a-1, 13a-13, 13a-14 and 13b2-1 thereunder. Without admitting or denying the allegations, UTG, Jiang and Xie have consented to the entry of final judgments that: (i) permanently enjoins them from future violations of the federal securities laws; (ii) orders UTG, Jiang and Xie to pay civil penalties of $750,000, $125,000 and $60,000, respectively; and (iii) bars Jiang and Xie from serving as an officer or director of a public company for five years. The proposed settlement is subject to approval by the court.
- [ev_e0117b7838fa|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1336644/000114420409055158/v164025_10qa.htm|restatement table] Cost of services | 11,521,673 | 354,106 | 11,875,779
- [ev_7d6075c7b3ce|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1336644/000114420409055158/v164025_10qa.htm|restatement table] Cost of services | 20,938,269 | 676,380 | 21,614,649
- [ev_ba4de83bfb40|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1336644/000114420409055158/v164025_10qa.htm|restatement table] Selling, general and administrative expenses | 2,643,949 | (1,079,030 | ) | 1,564,919
- [ev_2b2a0ffb3b31|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1336644/000114420409055158/v164025_10qa.htm|restatement table] Selling, general and administrative expenses | 4,499,019 | (1,401,303 | ) | 3,097,716

## ex_case_voltinfo_aaer3439_t4 (task4) - Volt Information Sciences, Inc.
- automated flags: none
- proposed label: `['DEFERRED_REVENUE:understated', 'GOODWILL_INTANGIBLES:overstated', 'IMPAIRMENT_WRITEDOWN:understated', 'PREPAID_AND_OTHER_ASSETS:understated', 'REVENUE:understated']` (UNREVIEWED draft)
- proposed explanation: Restatement tables in 10-K filed 2013-04-09 (0001193125-13-147328): adjusted accounts DEFERRED_REVENUE:understated, GOODWILL_INTANGIBLES:overstated, IMPAIRMENT_WRITEDOWN:understated, PREPAID_AND_OTHER_ASSETS:understated, REVENUE:understated; minor (<5% of total adjustment, not proposed): TAX_ASSETS_LIABILITIES:understated, INCOME_TAX_EXPENSE:understated, ACCRUED_LIABILITIES_RESERVES:understated, OPERATING_EXPENSES:understated, RECEIVABLES:overstated, DEPRECIATION_AMORTIZATION:overstated, OTHER_INCOME_EXPENSE:understated, PROPERTY_EQUIPMENT:overstated, DEBT_AND_OTHER_LIABILITIES:overstated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
SEC Charges Volt Information Sciences, Inc. and Two Former Officers with Securities Fraud The Securities and Exchange Commission yesterday filed civil injunctive complaints in the U.S. District Court for the Southern District of New York in connection with improper accounting at Volt Information Sciences, Inc. ("Volt" or the "Company"), a company located in New York, New York. In its complaint against Jack J. Egan, Jr. Volt's former Chief Financial Officer, the Commission alleges that Egan participated in a scheme to materially overstate revenue. For Volt's fourth quarter and fiscal year ended October 28, 2007, Egan signed and filed financial statements reporting $7.55 million of revenue that had not been earned and was not recognizable under U.S. Generally Accepted Accounting Principles. The $7.55 million of improper revenue caused Volt's net income for its fourth quarter and fiscal year ended October 28, 2007, to be materially overstated. The complaint further alleges that the scheme relied on fabricated paperwork purporting to be a contract selling software to a customer. Egan knew that any sale of the software was impossible because Volt intended to lease the same software to the same customer the following year. Nevertheless, Egan authorized that the $7.55 million in improper revenue be included in the Company's consolidated income statement for 2007, which were included in Volt's: (1) 2007 Form 10-K filed with the Commission on January 11, 2008, as amended by Form 10-K/A filed with the Commission on February 25, 2008; and (2) earnings release on Form 8-K furnished to the Commission on December 20, 2007. Egan signed the fraudulent 2007 Form 10-K and subsequent SEC filings that included the same overstatement of revenue. In addition, the complaint alleges that Egan mislead Volt's external auditors and he signed one or more certifications required by Section 302 of the Sarbanes Oxley Act that were false and misleading. The Commission's complaint charges Egan with violations of Section 17(a) of the Securities Act of 1933 ("Securities Act"); Sections 10(b) and 13(b)(5) of the Securities Exchange Act of 1934 ("Exchange Act"); and Exchange Act Rules 10b-5, 13b2-1, 13b2-2, and 13a-14. The complaint further charges Egan with aiding and abetting violations by the Company. The Commission seeks that Egan be permanently enjoined, be ordered to pay a civil money penalty, and be prohibited from acting as an officer or director.
Identify the financial-statement accounts whose ORIGINALLY REPORTED amounts were misstated by the misconduct described, including the other side of each misstated entry, and for each account whether the originally reported amount was overstated or understated (larger or smaller than the correct amount). Use only these accounts:
"TAX_ASSETS_LIABILITIES": deferred tax assets / liabilities, income taxes payable / receivable, valuation allowance
"DEFERRED_REVENUE": deferred / unearned revenue, contract liabilities
"COST_OF_REVENUE": cost of sales / revenue / goods sold, cost of services
"CREDIT_LOSS_PROVISION": provision for loan / credit losses, bad-debt expense
"LOANS_AND_ALLOWANCE": loans receivable and the allowance for loan losses (banks, lenders)
"RECEIVABLES": accounts / trade receivable, unbilled receivables, allowance for doubtful accounts
"OPERATING_EXPENSES": selling, general and administrative, R&D and other operating expenses
"REVENUE": revenue, net sales, sales (including segment / product revenue)
"DEPRECIATION_AMORTIZATION": depreciation and amortization expense
"IMPAIRMENT_WRITEDOWN": impairment charges, write-downs, write-offs of assets
"INCOME_TAX_EXPENSE": income tax expense / benefit (provision for income taxes)
"INVENTORY": inventories
"PREPAID_AND_OTHER_ASSETS": prepaid expenses and other current / non-current assets
"PROPERTY_EQUIPMENT": property, plant and equipment, capitalized software, rental / revenue earning equipment
"GOODWILL_INTANGIBLES": goodwill and intangible assets
"ACCRUED_LIABILITIES_RESERVES": accrued liabilities, accounts payable, reserves, warranty / legal / rebate accruals
"DEBT_AND_OTHER_LIABILITIES": debt, borrowings, lease and other financing liabilities
"OTHER_INCOME_EXPENSE": other income / expense, interest, gains and losses
Do not list totals or subtotals (gross profit, operating income, net income, equity). If the misconduct was a misleading statement or omission with no misstated accounting entry, return an empty list.
Return your answer as valid JSON with exactly these keys:
{ "affected_accounts": ["ACCOUNT:overstated" or "ACCOUNT:understated", ...], "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_voltinfo_aaer3439_t3_0|input_source|verified_exact|https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22589|] SEC Charges Volt Information Sciences, Inc. and Two Former Officers with Securities Fraud

The Securities and Exchange Commission yesterday filed civil injunctive complaints in the U.S. District Court for the Southern District of New York in connection with improper accounting at Volt Information Sciences, Inc. ("Volt" or the "Company"), a company located in New York, New York.

In its complaint against Jack J. Egan, Jr. Volt's former Chief Financial Officer, the Commission alleges that Egan participated in a scheme to materially overstate revenue. For Volt's fourth quarter and fiscal year ended October 28, 2007, Egan signed and filed financial statements reporting $7.55 million of revenue that had not been earned and was not recognizable under U.S. Generally Accepted Accounting Principles. The $7.55 million of improper revenue caused Volt's net income for its fourth quarter and fiscal year ended October 28, 2007, to be materially overstated. The complaint further alleges that the scheme relied on fabricated paperwork purporting to be a contract selling software to a customer. Egan knew that any sale of the software was impossible because Volt intended to lease the same software to the same customer the following year. Nevertheless, Egan authorized that the $7.55 million in improper revenue be included in the Company's consolidated income statement for 2007, which were included in Volt's: (1) 2007 Form 10-K filed with the Commission on January 11, 2008, as amended by Form 10-K/A filed with the Commission on February 25, 2008; and (2) earnings release on Form 8-K furnished to the Commission on December 20, 2007. Egan signed the fraudulent 2007 Form 10-K and subsequent SEC filings that included the same overstatement of revenue. In addition, the complaint alleges that Egan mislead Volt's external auditors and he signed one or more certifications required by Section 302 of the Sarbanes Oxley Act that were false and misleading.

The Commission's complaint charges Egan with violations of Section 17(a) of the Securities Act of 1933 ("Securities Act"); Sections 10(b) and 13(b)(5) of the Securities Exchange Act of 1934 ("Exchange Act"); and Exchange Act Rules 10b-5, 13b2-1, 13b2-2, and 13a-14. The complaint further charges Egan with aiding and abetting violations by the Company. The Commission seeks that Egan be permanently enjoined, be ordered to pay a civil money penalty, and be prohibited from acting as an officer or director.
- [ev_85408a12722d|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/103872/000119312513147328/d504639d10k.htm|restatement table] Deferred revenue, net, current portion | 12,846 | 11,245 | 1,631 | - | - | - | - | - | 25,722
- [ev_54da991aeb90|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/103872/000119312513147328/d504639d10k.htm|restatement table] Deferred revenue, net, excluding current portion | 2,431 | 50,660 | - | - | - | - | - | - | 53,091
- [ev_c3b8729d6c51|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/103872/000119312513147328/d504639d10k.htm|restatement table] Purchased intangible assets, net and goodwill | 101,685 | (913 | ) | - | - | - | (83,621 | ) | - | (963 | ) | 16,188
- [ev_0d3f5e98acfa|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/103872/000119312513147328/d504639d10k.htm|restatement table] Impairment of purchased intangibles and goodwill | 46,400 | - | - | - | - | 88,832 | - | - | 135,232
- [ev_cd43478a1127|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/103872/000119312513147328/d504639d10k.htm|restatement table] Impairment of purchased intangibles and goodwill | 6,039 | (6,039 | ) | - | 1,239 | (1,239 | ) | - | - | -
- [ev_f738a8badc46|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/103872/000119312513147328/d504639d10k.htm|restatement table] Prepaid insurance | 25,419 | - | - | - | 590 | - | - | - | 26,009
- [ev_bdd426796db6|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/103872/000119312513147328/d504639d10k.htm|restatement table] Other current assets | 41,050 | (3,245 | ) | (1,063 | ) | - | 663 | - | 3,703 | 20,866 | 61,974
- [ev_d3ded183da80|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/103872/000119312513147328/d504639d10k.htm|restatement table] Prepaid insurance and other assets, excluding current portion | 10,201 | 153 | 780 | - | 28,789 | - | (778 | ) | - | 39,145
- [ev_62e09679c44d|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/103872/000119312513147328/d504639d10k.htm|restatement table] Staffing services revenue | $ | 2,037,499 | $ | - | $ | 30,228 | $ | 308,473 | $ | - | $ | - | $ | 196 | $ | - | $ | 2,376,396
- [ev_d55d46413ed2|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/103872/000119312513147328/d504639d10k.htm|restatement table] Other revenue | 389,819 | (40,786 | ) | 113 | - | - | - | 496 | - | 349,642
- [ev_71f36480118f|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/103872/000119312513147328/d504639d10k.htm|restatement table] NET REVENUE | 2,427,318 | (40,786 | ) | 30,341 | 308,473 | - | - | 692 | - | 2,726,038
- [ev_cfc975a6ccea|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/103872/000119312513147328/d504639d10k.htm|restatement table] Direct cost of staffing services revenue | 1,704,841 | - | (1,073 | ) | 308,473 | 438 | - | 298 | - | 2,012,977
- [ev_ab26a2c6b907|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/103872/000119312513147328/d504639d10k.htm|restatement table] Cost of other revenue | 347,043 | (2,652 | ) | (5,308 | ) | - | 186 | 101 | 761 | - | 340,131

