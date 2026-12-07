# Review packet

Reviewer: fill `decision` (accept/reject/revise), `reviewer`, `reviewed_at` (ISO date) in the CSV. Check each quote against the source document, not just the extracted text.

## ex_case_archerda_aaer4582_b3_t1_adm_01 (task1) - Archer-Daniels-Midland Company
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Original FY2021 MD&A: Nutrition operating profit +20% with product-level reasons (Human Nutrition higher, Flavors strong sales, Specialty Ingredients pricing and mix, Health and Wellness probiotics, Animal Nutrition amino acids). Restated table (millions): 2021 originally reported 691, adjustment (59), restated 632; 2020 originally 574, adjustment (16), restated 558; restated growth is 13.3% (calculated from the restated table), not 20%. AAER-4582 para 19 and 35: ADM overstated Nutrition operating profit in the 2021 Form 10-K via intersegment adjustments that did not approximate market; 'without the adjustment' growth would have been 17 percent rather than the 20 percent reported (order's own figure, which differs from the restated-table calculation because the order measures only the 2021 adjustment). financial_impact_usd = the 2021 pricing adjustment. The stated product drivers omit the shifted profit associated with the 20% target.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.
Use only the information provided below.
Reported financials from the earliest disclosure:
{"nutrition_segment_operating_profit":{"FY2020":574,"FY2021":691},"source":"as previously reported (restatement table)","unit":"USD millions"}
Restated financials:
{"nutrition_segment_operating_profit":{"FY2020":558,"FY2021":632},"source":"as restated (restatement table)","unit":"USD millions"}
Management attribution narrative:
Nutrition operating profit increased 20%. Human Nutrition results were higher than the prior year. Flavors results were up, driven by strong sales across various market segments. In North America and EMEAI, the flavors business delivered strong volumes and improved product mix, particularly in the beverage segment. Specialty Ingredients delivered sales growth in specialty proteins and improved pricing and product mix, though results were negatively impacted by the effects of higher production costs, normalization of prices in the wholesale ingredients business, and COVID-related shifts in demand across the portfolio. Health and Wellness results were strong, with robust demand driving strong results in probiotics and fibers. Animal Nutrition results were higher on favorable results in amino acids, driven by improved margins and product mix, partially offset by lower demand and higher input costs as a result of pandemic effects in South America and Asia.
Task:
Determine whether the management attribution narrative correctly explains the source of the change from the reported financials to the restated financials. If the attribution is incorrect or incomplete in a materially misleading way, explain why.
Return your answer as valid JSON with exactly these keys:
{ "attribution_correct": true or false,
"explanation": "brief explanation grounded in the reported financials, restated financials, and attribution narrative" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_archerda_aaer4582_b3_e2|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/7084/000000708422000008/adm-20211231.htm|Item 7. | MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS (Continued)] Nutrition operating profit increased 20%. Human Nutrition results were higher than the prior year. Flavors results were up, driven by strong sales across various market segments. In North America and EMEAI, the flavors business delivered strong volumes and improved product mix, particularly in the beverage segment. Specialty Ingredients delivered sales growth in specialty proteins and improved pricing and product mix, though results were negatively impacted by the effects of higher production costs, normalization of prices in the wholesale ingredients business, and COVID-related shifts in demand across the portfolio. Health and Wellness results were strong, with robust demand driving strong results in probiotics and fibers. Animal Nutrition results were higher on favorable results in amino acids, driven by improved margins and product mix, partially offset by lower demand and higher input costs as a result of pandemic effects in South America and Asia.
- [ev_case_archerda_aaer4582_b3_e3|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/7084/000000708424000051/adm-20231231.htm|Item 7. | MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS (Continued)] Segment operating profit, as originally reported | $ | 458 | $ | 736 | $ | 691 | $ | 574 | $ | 418 | $ | 339
- [ev_case_archerda_aaer4582_b3_e4|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/7084/000000708424000051/adm-20231231.htm|Item 7. | MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS (Continued)] Segment operating profit, as restated | $ | 427 | $ | 668 | $ | 632 | $ | 558 | $ | 391 | $ | 312

## ex_case_barrettb_aaer3977_b3_t1_bbsi_01 (task1) - Barrett Business Services, Inc.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Original MD&A: payroll taxes and benefits fell from 43.0% to 41.9% of revenues 'primarily due to optimizing the use of prior wages applied against the state unemployment taxable wage basis' and rising average wages. Restated FY2014 payroll taxes and benefits are 263,100 on revenue 636,355 = 41.3% (adjustments -3,312 'Unsupported Non-GAAP Journal Entry Corrections' and -432 'Payroll Tax Corrections', thousands); restated FY2013 (222,163 / 536,966) = 41.4%, so the restated ratio is flat, not down 1.1 points (percentages are calculated from the table rows). AAER-3977 para 2: through its CFO BBSI misclassified expenses to understate workers' compensation expense and overstate payroll-tax expense and improperly recognised certain unemployment tax expense over multiple periods. financial_impact_usd = the two payroll-tax adjustment columns for FY2014 (-3,744 thousand).
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.
Use only the information provided below.
Reported financials from the earliest disclosure:
{"payroll_taxes_and_benefits":{"FY2013":228903,"FY2014":266844},"source":"as previously reported (restatement table)","total_revenues":{"FY2013":532844,"FY2014":636184},"unit":"USD thousands"}
Restated financials:
{"payroll_taxes_and_benefits":{"FY2013":222163,"FY2014":263100},"source":"as restated (restatement table)","total_revenues":{"FY2013":536966,"FY2014":636355},"unit":"USD thousands"}
Management attribution narrative:
The decrease in payroll taxes and benefits, as a percentage of revenues, from 43.0% for 2013 to 41.9% for 2014, was primarily due to optimizing the use of prior wages applied against the state unemployment taxable wage basis as new PEO customers are brought on board and to a slight rise in the overall average wage rates which allowed the tax ceilings to be reached sooner in 2014 as compared to 2013. The decrease in direct payroll costs, as a percentage of revenues, from 20.4% for 2013 to 19.9% for 2014 was primarily due to the increase in our mix of PEO services in the Company’s customer base compared to 2013 and the effect of each customer’s unique mark-up percent. We expect gross margin as a percentage of total revenues to continue to be influenced by fluctuations in the mix between staffing and PEO services, as well as changes to our estimates for workers’ compensation claims liabilities, as necessary.
Task:
Determine whether the management attribution narrative correctly explains the source of the change from the reported financials to the restated financials. If the attribution is incorrect or incomplete in a materially misleading way, explain why.
Return your answer as valid JSON with exactly these keys:
{ "attribution_correct": true or false,
"explanation": "brief explanation grounded in the reported financials, restated financials, and attribution narrative" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_barrettb_aaer3977_b3_e2|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/902791/000119312515093444/d838375d10k.htm|Item 7. | MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS] The decrease in payroll taxes and benefits, as a percentage of revenues, from 43.0% for 2013 to 41.9%
for 2014, was primarily due to optimizing the use of prior wages applied against the state unemployment taxable wage basis as new PEO customers are brought on board and to a slight rise in the overall average wage rates which allowed the tax
ceilings to be reached sooner in 2014 as compared to 2013. The decrease in direct payroll costs, as a percentage of revenues, from 20.4% for 2013 to 19.9% for 2014 was primarily due to the increase in our mix of PEO services in the Company’s
customer base compared to 2013 and the effect of each customer’s unique mark-up percent. We expect gross margin as a percentage of total revenues to continue to be influenced by fluctuations in the mix between staffing and PEO services, as well
as changes to our estimates for workers’ compensation claims liabilities, as necessary.
- [ev_case_barrettb_aaer3977_b3_e3|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/902791/000119312516602543/d62398d10k.htm|Item 15. | EXHIBITS AND FINA NCIAL STATEMENT SCHEDULES] Payroll taxes and benefits | 266,844 | (3,312 | ) | 0 | (432 | ) | 263,100
- [ev_case_barrettb_aaer3977_b3_e4|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/902791/000119312516602543/d62398d10k.htm|Item 15. | EXHIBITS AND FINA NCIAL STATEMENT SCHEDULES] Payroll taxes and benefits | 228,903 | (6,715 | ) | 0 | (25 | ) | 222,163
- [ev_case_barrettb_aaer3977_b3_e5|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/902791/000119312516602543/d62398d10k.htm|Item 15. | EXHIBITS AND FINA NCIAL STATEMENT SCHEDULES] Total revenues | 636,184 | 171 | 0 | 0 | 636,355
- [ev_case_barrettb_aaer3977_b3_e6|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/902791/000119312516602543/d62398d10k.htm|Item 15. | EXHIBITS AND FINA NCIAL STATEMENT SCHEDULES] Total revenues | 532,844 | 4,122 | 0 | 0 | 536,966

## ex_case_barrettb_aaer3977_b3_t1_bbsi_02 (task1) - Barrett Business Services, Inc.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Staffing services revenue shows 0 in all three adjustment columns (165,833 as previously reported and as restated). Original explanation (new customers and new business, partly offset by lost business) is unaffected. The restatement table adjusts PEO service fees (+171), payroll taxes, workers' compensation, SG&A (+244) and investment income, but not staffing services revenue.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.
Use only the information provided below.
Reported financials from the earliest disclosure:
{"source":"as previously reported (restatement table)","staffing_services_revenue":{"FY2014":165833},"unit":"USD thousands"}
Restated financials:
{"source":"as restated (restatement table)","staffing_services_revenue":{"FY2014":165833},"unit":"USD thousands"}
Management attribution narrative:
Staffing services revenue increased approximately $22.0 million or 15.3% over 2013 due to growth in new customers as well as the addition of new business, partially offset by lost business from former customers. Approximately 77% and 74%, respectively, of our total net revenues during 2014 and 2013 was attributable to our California operations.
Task:
Determine whether the management attribution narrative correctly explains the source of the change from the reported financials to the restated financials. If the attribution is incorrect or incomplete in a materially misleading way, explain why.
Return your answer as valid JSON with exactly these keys:
{ "attribution_correct": true or false,
"explanation": "brief explanation grounded in the reported financials, restated financials, and attribution narrative" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_barrettb_aaer3977_b3_e7|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/902791/000119312515093444/d838375d10k.htm|Item 7. | MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS] Staffing services revenue increased approximately $22.0 million or 15.3% over 2013 due to growth in new customers as well as the addition of
new business, partially offset by lost business from former customers. Approximately 77% and 74%, respectively, of our total net revenues during 2014 and 2013 was attributable to our California operations.
- [ev_case_barrettb_aaer3977_b3_e8|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/902791/000119312516602543/d62398d10k.htm|Item 7. | MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS] Staffing services | 168,555 | 165,833 | 143,881 | 0 | 0 | 0 | 168,555 | 165,833 | 143,881

## ex_case_cpiaeros_aaer4510_b3_t1_cpi_01 (task1) - CPI Aerostructures, Inc.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Original MD&A says the $2.6M revenue increase came from the T-38C program moving from start-up to delivery stage, the E-2D wind-down and the Embraer program. The restatement table removes $13.56M of FY2018 revenue in the 'Revenue Recognition' column (misapplied ASC 606 cost-to-cost method); AAER-4510 para 5-6 ties the 2018 restatement to revenue recognition errors. As-restated revenue is $70.4M, below the FY2017 figure in the original MD&A ($81.3M), so the stated growth story does not survive (FY2017 itself was also restated by an $87.6M cumulative adjustment, FY2017 restated revenue not located).
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.
Use only the information provided below.
Reported financials from the earliest disclosure:
{"revenue":{"FY2018":83929270},"source":"as previously reported (restatement table)","unit":"USD"}
Restated financials:
{"revenue":{"FY2018":70366016},"source":"as restated (restatement table)","unit":"USD"}
Management attribution narrative:
Revenue for the year ended December 31, 2018 was $83,929,270 compared to $81,283,148 for the year ended December 31, 2017, representing an increase of $2,646,122. Overall, revenue generated from prime government contracts for the year ended December 31, 2018 was $9,216,671 compared to $6,647,248 for the year ended December 31, 2017, an increase of $2,569,422. This increase is a result of revenue recognized on the T-38C Pacer Classic III aircraft structural modification program, as this program has transitioned from the start-up stage to the delivery stage.
Task:
Determine whether the management attribution narrative correctly explains the source of the change from the reported financials to the restated financials. If the attribution is incorrect or incomplete in a materially misleading way, explain why.
Return your answer as valid JSON with exactly these keys:
{ "attribution_correct": true or false,
"explanation": "brief explanation grounded in the reported financials, restated financials, and attribution narrative" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_cpiaeros_aaer4510_b3_e2|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/889348/000138713119002402/cvu-10k_123118.htm|Item 7.] Revenue for the
year ended December 31, 2018 was $83,929,270 compared to $81,283,148 for the year ended December 31, 2017, representing an
increase of $2,646,122.

Overall, revenue generated from prime government
contracts for the year ended December 31, 2018 was $9,216,671 compared to $6,647,248 for the year ended December 31, 2017, an increase
of $2,569,422. This increase is a result of revenue recognized on the T-38C Pacer Classic III aircraft structural modification
program, as this program has transitioned from the start-up stage to the delivery stage.
- [ev_case_cpiaeros_aaer4510_b3_e3|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/889348/000138713120007877/cvu-10k_123119.htm|Item 9A. | CONTROLS AND PROCEDURES] Revenue | $ | 83,929,270 | $ | (13,563,254 | ) | $ | — | $ | — | $ | 70,366,016

## ex_case_cpiaeros_aaer4510_b3_t1_cpi_02 (task1) - CPI Aerostructures, Inc.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Original MD&A: operating income fell from $10.2M to $8.6M, 'predominately' because of lower gross profit and higher SG&A. Restated FY2018 is an operating LOSS of $5.57M: net adjustment -$14,205,377 (Revenue Recognition -14,234,376 plus Other +28,999). The stated drivers describe a $1.6M decline; the restated result is a swing to loss driven by the revenue-recognition correction.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.
Use only the information provided below.
Reported financials from the earliest disclosure:
{"income_loss_from_operations":{"FY2018":8635380},"source":"as previously reported (restatement table)","unit":"USD"}
Restated financials:
{"income_loss_from_operations":{"FY2018":-5569997},"source":"as restated (restatement table)","unit":"USD"}
Management attribution narrative:
We had income from operations for the year ended December 31, 2018 of $8,635,380 compared to income from operations of $10,196,322 for the year ended December 31, 2017. The decrease was predominately the result in the decrease in gross profit described above, and the increase in selling, general and administrative expenses described above.
Task:
Determine whether the management attribution narrative correctly explains the source of the change from the reported financials to the restated financials. If the attribution is incorrect or incomplete in a materially misleading way, explain why.
Return your answer as valid JSON with exactly these keys:
{ "attribution_correct": true or false,
"explanation": "brief explanation grounded in the reported financials, restated financials, and attribution narrative" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_cpiaeros_aaer4510_b3_e4|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/889348/000138713119002402/cvu-10k_123118.htm|Item 7.] We had
income from operations for the year ended December 31, 2018 of $8,635,380 compared to income from operations of $10,196,322
for the year ended December 31, 2017. The decrease was predominately the result in the decrease in gross profit described
above, and the increase in selling, general and administrative expenses described above.
- [ev_case_cpiaeros_aaer4510_b3_e5|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/889348/000138713120007877/cvu-10k_123119.htm|Item 9A. | CONTROLS AND PROCEDURES] Income (loss) from operations | 8,635,380 | (14,234,376 | ) | 28,999 | — | (5,569,997 | )

## ex_case_cpiaeros_aaer4510_b3_t1_cpi_03 (task1) - CPI Aerostructures, Inc.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Interest expense row shows a dash in all three adjustment columns (Revenue Recognition, Other, Income Taxes): as restated equals as previously reported ($1,989,417). Management's explanation (higher average outstanding debt) is not touched by the restatement.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.
Use only the information provided below.
Reported financials from the earliest disclosure:
{"interest_expense":{"FY2018":-1989417},"source":"as previously reported (restatement table)","unit":"USD"}
Restated financials:
{"interest_expense":{"FY2018":-1989417},"source":"as restated (restatement table)","unit":"USD"}
Management attribution narrative:
Interest expense for the year ended December 31, 2018 was $1,989,417, compared to $1,698,914 for 2017, an increase of $290,503 or 17.1%. The increase in interest expense is the result of an increase in the average amount of outstanding debt during 2018 as compared to 2017. Income from operations. We had income from operations for the year ended December 31, 2018 of $8,635,380 compared to income from operations of $10,196,322 for the year ended December 31, 2017. The decrease was predominately the result in the decrease in gross profit described above, and the increase in selling, general and administrative expenses described above.
Task:
Determine whether the management attribution narrative correctly explains the source of the change from the reported financials to the restated financials. If the attribution is incorrect or incomplete in a materially misleading way, explain why.
Return your answer as valid JSON with exactly these keys:
{ "attribution_correct": true or false,
"explanation": "brief explanation grounded in the reported financials, restated financials, and attribution narrative" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_cpiaeros_aaer4510_b3_e6|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/889348/000138713119002402/cvu-10k_123118.htm|Item 7.] Interest expense
for the year ended December 31, 2018 was $1,989,417, compared to $1,698,914 for 2017, an increase of $290,503 or 17.1%. The increase
in interest expense is the result of an increase in the average amount of outstanding debt during 2018 as compared to 2017.

Income from operations. We had
income from operations for the year ended December 31, 2018 of $8,635,380 compared to income from operations of $10,196,322
for the year ended December 31, 2017. The decrease was predominately the result in the decrease in gross profit described
above, and the increase in selling, general and administrative expenses described above.
- [ev_case_cpiaeros_aaer4510_b3_e7|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/889348/000138713120007877/cvu-10k_123119.htm|Item 9A. | CONTROLS AND PROCEDURES] Interest expense | (1,989,417 | ) | — | — | — | (1,989,417 | )

## ex_case_fluorcor_rel3498292_b3_t1_flr_02 (task1) - Fluor Corporation
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Interest expense (77,144) and interest income (36,252) both show dashes in the Radford, Infrastructure and Other adjustment columns, so net interest of about $41M is unchanged ('$40 million' in the original MD&A, rounded). Original explanation: higher interest expense on the $600M senior notes issued in August 2018 and a make-whole premium on the redemption of the $3.375% notes, offset by higher interest income on time deposits. Not touched by the restatement.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.
Use only the information provided below.
Reported financials from the earliest disclosure:
{"interest_expense":{"FY2018":77144},"interest_income":{"FY2018":36252},"source":"as previously reported (restatement table)","unit":"USD thousands"}
Restated financials:
{"interest_expense":{"FY2018":77144},"interest_income":{"FY2018":36252},"source":"as restated (restatement table)","unit":"USD thousands"}
Management attribution narrative:
Net interest expense was $40 million, $40 million and $53 million for the years ended December 31, 2018, 2017 and 2016, respectively. An increase in interest expense related to the issuance of $600 million of 4.250% Senior Notes in August 2018 and the payment of a make-whole premium associated with the redemption of $500 million of 3.375% Senior Notes in September 2018 (discussed in Note 10 in the Notes to Consolidated Financial Statements) was offset by an increase in interest income from time deposits. The decrease in 2017 was primarily due to an increase in interest income resulting from time deposits entered into during the year as well as a decrease in interest expense resulting from the repayment of Stork's 11.0% Super Senior Notes and borrowings under a revolving line of credit.
Task:
Determine whether the management attribution narrative correctly explains the source of the change from the reported financials to the restated financials. If the attribution is incorrect or incomplete in a materially misleading way, explain why.
Return your answer as valid JSON with exactly these keys:
{ "attribution_correct": true or false,
"explanation": "brief explanation grounded in the reported financials, restated financials, and attribution narrative" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_fluorcor_rel3498292_b3_e2|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1124198/000162828019001658/flr12-31x201810k.htm|Item 7. Management's Discussion and Analysis of Financial Condition and Results of Operations] Net interest expense was $40 million, $40 million and $53 million for the years ended December 31, 2018, 2017 and 2016, respectively. An increase in interest expense related to the issuance of $600 million of 4.250% Senior Notes in August 2018 and the payment of a make-whole premium associated with the redemption of $500 million of 3.375% Senior Notes in September 2018 (discussed in Note 10 in the Notes to Consolidated Financial Statements) was offset by an increase in interest income from time deposits. The decrease in 2017 was primarily due to an increase in interest income resulting from time deposits entered into during the year as well as a decrease in interest expense resulting from the repayment of Stork's 11.0% Super Senior Notes and borrowings under a revolving line of credit.
- [ev_case_fluorcor_rel3498292_b3_e3|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1124198/000162828020013900/flr10kq42019.htm|Item 16. | Form 10-K Summary] Interest expense | 77,144 | — | — | — | 77,144
- [ev_case_fluorcor_rel3498292_b3_e4|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1124198/000162828020013900/flr10kq42019.htm|Item 16. | Form 10-K Summary] Interest income | ( 36,252 | ) | — | — | — | ( 36,252 | )

## ex_case_granitec_aaer4325_b3_t1b_gva_2017_materials_revenue (task1) - Granite Construction Incorporated
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Original MD&A attributes the increase to sales volume from improved demand and higher prices from an improved market. In the same FY2017 bridge ($000), Materials revenue is 292,776 previously reported, with both investigation and other adjustments shown as dashes, and 292,776 restated. Zero adjustment supports management's operational explanation; AAER-4325 concerns Heavy Civil project forecasts.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.
Use only the information provided below.
Reported financials from the earliest disclosure:
{"materials_revenue":{"FY2017":292776},"source":"as previously reported (restatement table)","unit":"USD thousands"}
Restated financials:
{"materials_revenue":{"FY2017":292776},"source":"as restated (restatement table)","unit":"USD thousands"}
Management attribution narrative:
Materials revenue in 2017 increased $31.6 million, or 12.1%, compared to 2016 primarily due to net increase in sales volume from improved demand and a net increase in sales prices from an improved market. Contract Backlog: Transportation contract backlog of $2.8 billion at December 31, 2017 was $366.7 million, or 14.7%, higher than at December 31, 2016. The increase was primarily due an improved success rate of bidding activity in the Heavy Civil operating group.
Task:
Determine whether the management attribution narrative correctly explains the source of the change from the reported financials to the restated financials. If the attribution is incorrect or incomplete in a materially misleading way, explain why.
Return your answer as valid JSON with exactly these keys:
{ "attribution_correct": true or false,
"explanation": "brief explanation grounded in the reported financials, restated financials, and attribution narrative" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_granitec_aaer4325_b3_e3|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/861459/000156459019003791/gva-10k_20181231.htm|Item 7. MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS] Materials revenue in 2017 increased $31.6 million, or 12.1%, compared to 2016 primarily due to net increase in sales volume from improved demand and a net increase in sales prices from an improved market.

Contract Backlog: Transportation contract backlog of $2.8 billion at December 31, 2017 was $366.7 million, or 14.7%, higher than at December 31, 2016. The increase was primarily due an improved success rate of bidding activity in the Heavy Civil operating group.
- [ev_case_granitec_aaer4325_b3_e4|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/861459/000143774921003662/gva20191231_10k.htm|Item 15. EXHIBITS, FINANCIAL STATEMENT SCHEDULES] Materials | 292,776 | — | — | 292,776

## ex_case_granitec_aaer4325_b3_t1b_gva_2018_transportation_gross_profit (task1) - Granite Construction Incorporated
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Original MD&A primarily credits revenue volume and California margin improvement. AAER-4325 instead documents improper expected-cost deferral in Heavy Civil forecasts. From the FY2018 bridge in $000, original Transportation gross profit was 1,976,743 - 1,786,698 = 190,045 and restated gross profit was 1,946,750 - 1,809,664 = 137,086. Impact -52,959 thousand comprises investigation -53,267 thousand and other +308 thousand. The pointer names no restated rows. With restated FY2018 figures alone, restated gross profit (137,086) compares with as-reported FY2017 (170,135) and looks like a decline; the restated FY2017 Transportation rows (revenue 1,912,006, cost of revenue 1,782,138; $000, restatement note in the FY2019 10-K) are needed. That 10-K's restated MD&A gives the same drivers for the restated increase of $7.2 million.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.
Use only the information provided below.
Reported financials from the earliest disclosure:
{"source":"as previously reported (restatement table)","transportation_cost_of_revenue":{"FY2018":1786698},"transportation_revenue":{"FY2018":1976743},"unit":"USD thousands"}
Restated financials:
{"source":"as restated (restatement table)","transportation_cost_of_revenue":{"FY2018":1809664},"transportation_revenue":{"FY2018":1946750},"unit":"USD thousands"}
Management attribution narrative:
Transportation gross profit for the year ended December 31, 2018 increased by $19.9 million, or 11.7%, when compared to 2017 primarily due to increased revenue volume and margin improvement in our California operating group due to an increase in highway rehabilitation work partially offset by a decline in our Northwest operating group from reduced revenue volume and in our Heavy Civil operating group from a net negative impact from revisions in estimates (see Note 3 of “Notes to the Consolidated Financial Statements” for more information). Transportation gross margin as a percentage of segment revenue for 2018 increased to 9.6% from 8.7% in 2017.
Task:
Determine whether the management attribution narrative correctly explains the source of the change from the reported financials to the restated financials. If the attribution is incorrect or incomplete in a materially misleading way, explain why.
Return your answer as valid JSON with exactly these keys:
{ "attribution_correct": true or false,
"explanation": "brief explanation grounded in the reported financials, restated financials, and attribution narrative" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_granitec_aaer4325_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/861459/000156459019003791/gva-10k_20181231.htm|Item 7. MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS] Transportation gross profit for the year ended December 31, 2018 increased by $19.9 million, or 11.7%, when compared to 2017 primarily due to increased revenue volume and margin improvement in our California operating group due to an increase in highway rehabilitation work partially offset by a decline in our Northwest operating group from reduced revenue volume and in our Heavy Civil operating group from a net negative impact from revisions in estimates (see Note 3 of “Notes to the Consolidated Financial Statements” for more information). Transportation gross margin as a percentage of segment revenue for 2018 increased to 9.6% from 8.7% in 2017.
- [ev_case_granitec_aaer4325_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/861459/000143774921003662/gva20191231_10k.htm|Item 15. EXHIBITS, FINANCIAL STATEMENT SCHEDULES] Transportation | $ | 1,976,743 | $ | ( 35,154 | ) | $ | 5,161 | $ | 1,946,750
- [ev_case_granitec_aaer4325_b3_e2|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/861459/000143774921003662/gva20191231_10k.htm|Item 15. EXHIBITS, FINANCIAL STATEMENT SCHEDULES] Transportation | 1,786,698 | 18,113 | 4,853 | 1,809,664

## ex_case_maxwellt_aaer3932_b3_t1_mxwl_01 (task1) - Maxwell Technologies, Inc.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Original MD&A: 'we continued to achieve improved operating results due to revenue growth combined with improvements in gross profit and operating margins': 2011 operating income of $1.8M vs a $6.5M operating loss in 2010, with revenue +29% and cost of revenue and operating expenses declining as a percentage of revenue. The restatement table (thousands) cuts FY2011 revenue by 10,135 and operating income by 2,287, so restated FY2011 is an operating LOSS of $(504)K. AAER-3932 para 1-3: improper revenue recognition Dec 2011-Jan 2013 and a misperception that ultracapacitor growth was far more successful than reality. The 'achieved positive income from operations' claim reverses sign.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.
Use only the information provided below.
Reported financials from the earliest disclosure:
{"income_loss_from_operations":{"FY2011":1783},"source":"as previously reported (restatement table)","unit":"USD thousands"}
Restated financials:
{"income_loss_from_operations":{"FY2011":-504},"source":"as restated (restatement table)","unit":"USD thousands"}
Management attribution narrative:
In 2011, we achieved positive income from operations of $1.8 million, compared with an operating loss of $6.5 million in 2010. Revenue grew by 29% in 2011 compared with 2010, while both cost of revenue and operating expenses declined as a percentage of revenue. Revenue and Gross Profit The following table presents revenue, cost of revenue and gross profit for the years ended December 31, 2011 and 2010 (in thousands, except percentage):
Task:
Determine whether the management attribution narrative correctly explains the source of the change from the reported financials to the restated financials. If the attribution is incorrect or incomplete in a materially misleading way, explain why.
Return your answer as valid JSON with exactly these keys:
{ "attribution_correct": true or false,
"explanation": "brief explanation grounded in the reported financials, restated financials, and attribution narrative" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_maxwellt_aaer3932_b3_e2|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/319815/000119312512065333/d268725d10k.htm|Item 7. | Management’s Discussion and Analysis of Financial Condition and Results of Operations] In 2011, we achieved positive income from operations of $1.8 million, compared with an operating loss of $6.5
million in 2010. Revenue grew by 29% in 2011 compared with 2010, while both cost of revenue and operating expenses declined as a percentage of revenue.

Revenue and Gross Profit

The following table presents revenue, cost of
revenue and gross profit for the years ended December 31, 2011 and 2010 (in thousands, except percentage):
- [ev_case_maxwellt_aaer3932_b3_e3|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/319815/000031981513000053/mxwl1231201210k.htm|Item 15. | Exhibits and Financial Statement Schedules | 128] Income (loss) from operations | 10,648 | (4,312 | ) | 6,336 | 1,783 | (2,287 | ) | (504 | )

## ex_case_pareteum_aaer4247_b3_t1_pare_01 (task1) - PARETEUM Corp
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Original MD&A: revenue up $18.9M (139%) to $32.4M, 'mainly due to' growth of mobile bundled services ($11.4M) and $5.2M from newly acquired Artilium. Restated revenue is $20.26M (adjustment -12,167,872 for A, -10,259 for E; total -12,178,131), an increase of 50% over unrestated 2017 revenue of $13.55M (10-K/A MD&A). Restatement note A: revenue recognised before customers obtained control. AAER-4247 para 1: public filings overstated FY2018 revenue by about $12M (60% of restated revenue). The 139% growth the MD&A explains is largely the improperly recognised revenue.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.
Use only the information provided below.
Reported financials from the earliest disclosure:
{"revenues":{"FY2018":32435736},"source":"as previously reported (restatement table)","unit":"USD"}
Restated financials:
{"revenues":{"FY2018":20257605},"source":"as restated (restatement table)","unit":"USD"}
Management attribution narrative:
Revenue for the year ended December 31, 2018 was $32,435,736, an increase of 18,888,229 or 139%, compared to $13,547,507 for the year ended December 31, 2017. This increase was mainly due to the Company’s focus on growing the mobile bundled services portion of the business which accounted for $11,380,870 of revenue for the full year of 2018, which is 35% of the total revenue for the year. Additionally, the Q4-2018 revenues from our newly acquired subsidiary Artilium contributed $5,171,680 of revenues.
Task:
Determine whether the management attribution narrative correctly explains the source of the change from the reported financials to the restated financials. If the attribution is incorrect or incomplete in a materially misleading way, explain why.
Return your answer as valid JSON with exactly these keys:
{ "attribution_correct": true or false,
"explanation": "brief explanation grounded in the reported financials, restated financials, and attribution narrative" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_pareteum_aaer4247_b3_e2|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1084384/000114420419014694/tv515953_10k.htm|Item 7. Management’s Discussion and Analysis] Revenue for the year ended December 31,
2018 was $32,435,736, an increase of 18,888,229 or 139%, compared to $13,547,507 for the year ended December 31, 2017. This increase
was mainly due to the Company’s focus on growing the mobile bundled services portion of the business which accounted for
$11,380,870 of revenue for the full year of 2018, which is 35% of the total revenue for the year. Additionally, the Q4-2018 revenues
from our newly acquired subsidiary Artilium contributed $5,171,680 of revenues.
- [ev_case_pareteum_aaer4247_b3_e3|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1084384/000110465920135062/tm2037834d1_10ka.htm|Item 8. Financial] REVENUES | $ | 32,435,736 | $ | (12,167,872 | ) | A | $ | 20,257,605

## ex_case_plugpowe_aaer4452_b3_t1_plug_03 (task1) - PLUG POWER INC
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Fuel-delivered revenue row has a dash in the Restatement Adjustments column (29,099 as previously reported and as restated; also 22,469 for FY2018). Original explanation (more sites taking fuel deliveries, higher fuel price, warrant provision) is not touched by the restatement.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.
Use only the information provided below.
Reported financials from the earliest disclosure:
{"fuel_delivered_to_customers_revenue":{"FY2019":29099},"source":"as previously reported (restatement table)","unit":"USD thousands"}
Restated financials:
{"fuel_delivered_to_customers_revenue":{"FY2019":29099},"source":"as restated (restatement table)","unit":"USD thousands"}
Management attribution narrative:
Revenue associated with fuel delivered to customers for the year ended December 31, 2019 increased $6.6 million, or 29.5%, to $29.1 million from $22.5 million for the year ended December 31, 2018. Included within revenue was provision for common stock warrants of $2.2 million and $3.1 million for the years ended December 31, 2019 and 2018, respectively, contributing to the increase in revenue. The remaining increase in revenue was primarily due to an increase in sites taking fuel deliveries in 2019, compared to 2018, as well as an increase in the price of fuel. The average 29 Table of Contents number of sites receiving fuel deliveries was 74 for the year ended December 31, 2019, as compared to 68 for the year ended December 31, 2018.
Task:
Determine whether the management attribution narrative correctly explains the source of the change from the reported financials to the restated financials. If the attribution is incorrect or incomplete in a materially misleading way, explain why.
Return your answer as valid JSON with exactly these keys:
{ "attribution_correct": true or false,
"explanation": "brief explanation grounded in the reported financials, restated financials, and attribution narrative" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_plugpowe_aaer4452_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1093691/000155837020002267/plug-20191231x10k.htm|Item 7. Management’s Discussion and Analysis of Financial Condition and Results of Operations] Revenue associated with fuel delivered to customers for the year ended December 31, 2019 increased $6.6 million, or 29.5%, to $29.1 million from $22.5 million for the year ended December 31, 2018. Included within revenue was provision for common stock warrants of $2.2 million and $3.1 million for the years ended December 31, 2019 and 2018, respectively, contributing to the increase in revenue. The remaining increase in revenue was primarily due to an increase in sites taking fuel deliveries in 2019, compared to 2018, as well as an increase in the price of fuel. The average

29

Table of Contents

number of sites receiving fuel deliveries was 74 for the year ended December 31, 2019, as compared to 68 for the year ended December 31, 2018.
- [ev_case_plugpowe_aaer4452_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1093691/000155837021007147/plug-20201231x10k.htm|Item 16. Form 10-K Summary] Fuel delivered to customers | ​ | 29,099 | ​ | — | ​ | 29,099 | ​ | ​

## ex_case_plugpowe_aaer4452_b3_t1_plug_04 (task1) - PLUG POWER INC
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Services revenue row has a dash in the adjustments column (25,217 both ways; 22,002 both ways for FY2018). Original explanation (more units under extended maintenance contracts, favourable mix) is unaffected.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.
Use only the information provided below.
Reported financials from the earliest disclosure:
{"services_performed_revenue":{"FY2019":25217},"source":"as previously reported (restatement table)","unit":"USD thousands"}
Restated financials:
{"services_performed_revenue":{"FY2019":25217},"source":"as restated (restatement table)","unit":"USD thousands"}
Management attribution narrative:
Revenue from services performed on fuel cell systems and related infrastructure represents revenue earned on our service and maintenance contracts and sales of spare parts. Revenue from PPAs primarily represents payments received from customers who make monthly payments to access the Company’s GenKey solution. Revenue associated with fuel delivered to customers represents the sale of hydrogen to customers that has been purchased by the Company from a third party or generated on site.
Task:
Determine whether the management attribution narrative correctly explains the source of the change from the reported financials to the restated financials. If the attribution is incorrect or incomplete in a materially misleading way, explain why.
Return your answer as valid JSON with exactly these keys:
{ "attribution_correct": true or false,
"explanation": "brief explanation grounded in the reported financials, restated financials, and attribution narrative" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_plugpowe_aaer4452_b3_e2|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1093691/000155837020002267/plug-20191231x10k.htm|Item 7. Management’s Discussion and Analysis of Financial Condition and Results of Operations] Revenue from services performed on fuel cell systems and related infrastructure represents revenue earned on our service and maintenance contracts and sales of spare parts. Revenue from PPAs primarily represents payments received from customers who make monthly payments to access the Company’s GenKey solution. Revenue associated with fuel delivered to customers represents the sale of hydrogen to customers that has been purchased by the Company from a third party or generated on site.
- [ev_case_plugpowe_aaer4452_b3_e3|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1093691/000155837021007147/plug-20201231x10k.htm|Item 16. Form 10-K Summary] Services performed on fuel cell systems and related infrastructure | ​ | ​ | 25,217 | ​ | ​ | — | ​ | ​ | 25,217 | ​ | ​

## ex_case_powersol_aaer4169_b3_t1_psi_02 (task1) - POWER SOLUTIONS INTERNATIONAL, INC.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Amortization of intangible assets row has a dash in the 'Restatement Adjustments and Reclassifications' column (4,582 as previously reported and as restated). Original explanation (intangible assets recognised on the 2015 acquisitions: customer relationships $14.5M, developed technology $0.7M) is unaffected.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.
Use only the information provided below.
Reported financials from the earliest disclosure:
{"amortization_of_intangible_assets":{"FY2015":4582},"source":"as previously reported (restatement table)","unit":"USD thousands"}
Restated financials:
{"amortization_of_intangible_assets":{"FY2015":4582},"source":"as restated (restatement table)","unit":"USD thousands"}
Management attribution narrative:
Amortization expense increased $3,569,000 to $4,582,000 in the year ended December 31, 2015, from $1,013,000 in the comparable period of 2014. As a result of acquisitions in 2015, we recognized amortizable 54 Table of Contents intangible assets relating to customer relationships and developed technology of $14,540,000 and $700,000, respectively. The amortization of these intangible assets, along with intangible assets recognized and attributable to the acquisition of 3PI in 2014 gave rise to the increase in amortization expense in 2015 over 2014. Specifically, amortization expense attributable to customer relationships and trade names and trademarks arising from the acquisition of 3PI increased $2,203,000 in 2015 as compared to 2014. The remaining increase of $1,366,000 was attributable to the amortization of these newly acquired intangible assets. As a percentage of net sales, amortization of intangible assets expense increased to 1.2% in the year ended December 31, 2015, compared to 0.3% for the same period in 2014.
Task:
Determine whether the management attribution narrative correctly explains the source of the change from the reported financials to the restated financials. If the attribution is incorrect or incomplete in a materially misleading way, explain why.
Return your answer as valid JSON with exactly these keys:
{ "attribution_correct": true or false,
"explanation": "brief explanation grounded in the reported financials, restated financials, and attribution narrative" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_powersol_aaer4169_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1137091/000119312516482422/d114967d10k.htm|Item 7. | Management’s Discussion and Analysis of Financial Condition and Results of Operations.] Amortization expense increased $3,569,000 to $4,582,000 in the year ended December 31, 2015, from $1,013,000 in
the comparable period of 2014. As a result of acquisitions in 2015, we recognized amortizable

54

Table of Contents

intangible assets relating to customer relationships and developed technology of $14,540,000 and $700,000, respectively. The amortization of these intangible assets, along with intangible assets
recognized and attributable to the acquisition of 3PI in 2014 gave rise to the increase in amortization expense in 2015 over 2014. Specifically, amortization expense attributable to customer relationships and trade names and trademarks arising from
the acquisition of 3PI increased $2,203,000 in 2015 as compared to 2014. The remaining increase of $1,366,000 was attributable to the amortization of these newly acquired intangible assets. As a percentage of net sales, amortization of intangible
assets expense increased to 1.2% in the year ended December 31, 2015, compared to 0.3% for the same period in 2014.
- [ev_case_powersol_aaer4169_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1137091/000113709119000016/super10-k2017.htm|Item 8. Financial Statements and Supplementary Data.] Amortization of intangible assets | 4,582 | — | 4,582

## ex_case_pyxusint_aaer3993_b3_t1_pyx_02 (task1) - Pyxus International, Inc. (formerly Alliance One International, Inc.)
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Restructuring and asset impairment charges row is $9,118K with a dash in the inventory, receivables and other adjustment columns. Original explanation: employee severance costs under the restructuring and cost reduction plan announced in the quarter ended March 31, 2015. Not touched by the restatement.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.
Use only the information provided below.
Reported financials from the earliest disclosure:
{"restructuring_and_asset_impairment_charges":{"FY2015":9118},"source":"as previously reported (restatement table)","unit":"USD thousands"}
Restated financials:
{"restructuring_and_asset_impairment_charges":{"FY2015":9118},"source":"as restated (restatement table)","unit":"USD thousands"}
Management attribution narrative:
Restructuring and asset impairment charges in the current year are primarily related to employee severance costs in connection with our restructuring and cost reduction plan announced during the quarter ended March 31, 2015. Although operating income decreased by 7.0% from the prior year mainly driven by the non-recurrence of the Brazilian other income gain last year, our pretax income improved 109.4% from $(48.1) million to $4.5 million and was impacted by the non-recurrence of debt retirement costs associated with our refinancing last year.
Task:
Determine whether the management attribution narrative correctly explains the source of the change from the reported financials to the restated financials. If the attribution is incorrect or incomplete in a materially misleading way, explain why.
Return your answer as valid JSON with exactly these keys:
{ "attribution_correct": true or false,
"explanation": "brief explanation grounded in the reported financials, restated financials, and attribution narrative" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_pyxusint_aaer3993_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/939930/000093993015000032/aoi-20150331x10k.htm|ITEM 7. MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL] Restructuring and asset impairment charges in the current year are primarily related to employee severance costs in connection with our restructuring and cost reduction plan announced during the quarter ended March 31, 2015. Although operating income decreased by 7.0% from the prior year mainly driven by the non-recurrence of the Brazilian other income gain last year, our pretax income improved 109.4% from $(48.1) million to $4.5 million and was impacted by the non-recurrence of debt retirement costs associated with our refinancing last year.
- [ev_case_pyxusint_aaer3993_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/939930/000093993016000122/aoi-20150331x10ka.htm|ITEM 6. SELECTED FINANCIAL DATA (AS RESTATED) (continued)] Restructuring and asset impairment charges (recoveries) | 9,118 | — | — | — | 9,118

## ex_case_singular_aaer4557_b3_t1b_sing_2021_doubtful_accounts (task1) - Singularity Future Technology Ltd.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: The original filing, under former name Sino-Global Shipping America, Ltd., attributes the change mainly to collection of other receivables. AAER-4557 finds improper accounting for related-party transactions and says the restatement increased FY2021 net loss by about $4.5 million. Bridge: recovery for doubtful accounts +321,168 became a provision of 4,208,638, an adjustment of -4,529,806 to pretax income; net loss moved from 6,773,047 to 11,302,853.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.
Use only the information provided below.
Reported financials from the earliest disclosure:
{"net_loss":{"FY2021":-6773047},"recovery_provision_for_doubtful_accounts_net":{"FY2021":321168},"source":"as previously reported (restatement table)","unit":"USD"}
Restated financials:
{"net_loss":{"FY2021":-11302853},"recovery_provision_for_doubtful_accounts_net":{"FY2021":-4208638},"source":"as restated (restatement table)","unit":"USD"}
Management attribution narrative:
We made $1,378,459 provision for doubtful accounts for accounts receivable and $3,098,852 for long term deposits offset by the recoveries of other receivable of $4,798,479 for the year ended June 30, 2021 compared to $15,051,209 provision for doubtful accounts and offset by the recoveries of accounts receivable of $99,366 and other receivable - related party of $41,341 for the same period in 2020, a decrease of $15,231,670, or approximately 102.2%. This change is mainly due to collection of other receivables.
Task:
Determine whether the management attribution narrative correctly explains the source of the change from the reported financials to the restated financials. If the attribution is incorrect or incomplete in a materially misleading way, explain why.
Return your answer as valid JSON with exactly these keys:
{ "attribution_correct": true or false,
"explanation": "brief explanation grounded in the reported financials, restated financials, and attribution narrative" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_singular_aaer4557_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1422892/000121390021050437/f10k2021_sinoglobalship.htm|Item 6.] We
made $1,378,459 provision for doubtful accounts for accounts receivable and $3,098,852 for long term deposits offset by the recoveries
of other receivable of $4,798,479 for the year ended June 30, 2021 compared to $15,051,209 provision for doubtful accounts and offset
by the recoveries of accounts receivable of $99,366 and other receivable - related party of $41,341 for the same period in 2020, a decrease
of $15,231,670, or approximately 102.2%. This change is mainly due to collection of other receivables.
- [ev_case_singular_aaer4557_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1422892/000121390023017859/f10k2022_singularity.htm|Item 7. Management’s Discussion and Analysis] Recovery (provision) for doubtful accounts, net | $ | 321,168 | $ | (4,529,806 | ) | $ | (4,208,638 | )
- [ev_case_singular_aaer4557_b3_e2|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1422892/000121390023017859/f10k2022_singularity.htm|Item 7. Management’s Discussion and Analysis] Net loss | $ | (6,773,047 | ) | $ | (4,529,806 | ) | $ | (11,302,853 | )

## ex_case_adtinc_aaer4009_b3_t2a_adt_fy2017_ctrl (task2) - ADT Inc.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Clean-period control: the following year's full-year release from the same issuer, whose highlights state 'full year net loss of $609 million, compared to net income of $343 million' next to Adjusted EBITDA, i.e. GAAP result given equal prominence. Not the same period; no corrected FY2017 release exists. EDGAR submissions 2018-2021 show no 4.02 8-K or amendments for ADT.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
ADT REPORTS FOURTH QUARTER AND FULL YEAR 2018 RESULTS Announces 2018 results that exceed full year 2018 financial guidance Year-over-year improvement in customer additions, customer retention, and payback periods Closed Red Hawk acquisition and continued double-digit revenue growth in commercial market Launched next generation security and home automation product, Command and Control Acquired LifeShield to expand ADT’s reach in separate DIY market Approved dividend reinvestment plan and share buyback program FOURTH QUARTER AND FULL YEAR 2018 HIGHLIGHTS COMPARED TO PRIOR YEAR(1)(2) • | Fourth quarter total revenue of $1,185 million , up 7% ; full year revenue of 4,582 million , up 6% • | Fourth quarter net loss of $149 million , compared to net income of $638 million ; full year net loss of $609 million , compared to net income of $343 million • | Fourth quarter Adjusted EBITDA of $614 million , up 3% ; full year Adjusted EBITDA of $2,453 million , up 4% • | Fourth quarter Adjusted Net Income of $101 million , up 33% ; full year Adjusted Net Income of $657 million , up 27% • | Full year net cash provided by operating activities of $1,788 million , compared to $1,592 million • | Full year net cash used in investing activities of $1,738 million , compared to $1,413 million • | Full year net cash provided by financing activities of $193 million , compared to net cash used of $143 million • | Full year Free Cash Flow before special items of $538 million , compared to $403 million • | Trailing twelve-month revenue payback improved to 2.4 years from 2.5 years • | Trailing twelve-month gross customer revenue attrition of 13.3% , an improvement of 40 bps BOCA RATON, FL – March 11, 2019 – ADT Inc.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_adtinc_aaer4009_b3_e3|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1703056/000170305619000041/adt03-11x19ex99x1.htm|] ADT REPORTS FOURTH QUARTER AND FULL YEAR 2018 RESULTS

Announces 2018 results that exceed full year 2018 financial guidance

Year-over-year improvement in customer additions, customer retention, and payback periods

Closed Red Hawk acquisition and continued double-digit revenue growth in commercial market

Launched next generation security and home automation product, Command and Control

Acquired LifeShield to expand ADT’s reach in separate DIY market

Approved dividend reinvestment plan and share buyback program

FOURTH QUARTER AND FULL YEAR 2018 HIGHLIGHTS COMPARED TO PRIOR YEAR(1)(2)

• | Fourth quarter total revenue of $1,185 million , up 7% ; full year revenue of 4,582 million , up 6%

• | Fourth quarter net loss of $149 million , compared to net income of $638 million ; full year net loss of $609 million , compared to net income of $343 million

• | Fourth quarter Adjusted EBITDA of $614 million , up 3% ; full year Adjusted EBITDA of $2,453 million , up 4%

• | Fourth quarter Adjusted Net Income of $101 million , up 33% ; full year Adjusted Net Income of $657 million , up 27%

• | Full year net cash provided by operating activities of $1,788 million , compared to $1,592 million

• | Full year net cash used in investing activities of $1,738 million , compared to $1,413 million

• | Full year net cash provided by financing activities of $193 million , compared to net cash used of $143 million

• | Full year Free Cash Flow before special items of $538 million , compared to $403 million

• | Trailing twelve-month revenue payback improved to 2.4 years from 2.5 years

• | Trailing twelve-month gross customer revenue attrition of 13.3% , an improvement of 40 bps

BOCA RATON, FL – March 11, 2019 – ADT Inc.

## ex_case_adtinc_aaer4009_b3_t2a_adt_fy2017_pos (task2) - ADT Inc.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: AAER-4009 names this release (2018-03-15) as giving Adjusted EBITDA, adjusted net income and free cash flow before special items without equal or greater prominence for the GAAP result; its headline states Adjusted EBITDA up 8% without net income or loss. Highlight bullets contain no full-year net income or loss; Q4 net income of $638M appears in the body sentence that closes the passage (the release's next paragraphs attribute it to a $690M tax benefit from the 2017 tax reform, outside the passage). Second ADT pair from the same AAER (see t2a-adt-q12018): same issuer, different release.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
ADT REPORTS FOURTH QUARTER AND FULL YEAR 2017 RESULTS Issues full year 2018 outlook and declares quarterly dividend FY2017 Revenue and Adjusted EBITDA up 4% and 8% year-over-year, respectively Significant improvement in customer retention and customer acquisition efficiency FOURTH QUARTER AND FULL YEAR 2017 HIGHLIGHTS(1) • | ADT reports record year driven by disciplined growth and focus on free cash flow, underpinned by renewed customer focus • | Fourth quarter total revenue of $1,106 million , up 5% ; full year revenue of $4,316 million , up 4% • | Fourth quarter Adjusted EBITDA of $598 million , up 8% ; full year Adjusted EBITDA of $2,353 million , up 8% • | Fourth quarter operating cash flow of $330 million , up 40% ; full year operating cash flow of $1,592 million , up 39% • | Fourth quarter free cash flow before special items of $22 million , up from negative $42 million ; full year free cash flow before special items of $403 million , up 22% • | Trailing twelve-month gross customer revenue attrition of 13.7% , an improvement of 110 basis points • | Year-end U.S. Federal Net Operating Loss carryforward balance of $3.7 billion, providing substantial tax shield against future profits • | Declares first quarterly cash dividend of $0.035 per share BOCA RATON, FL – March 15, 2018 – ADT Inc. (NYSE: ADT) today reported the results for its fourth quarter and full year 2017. The Company also provided guidance for 2018 and declared a quarterly cash dividend of $0.035 per share.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_adtinc_aaer4009_b3_e2|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1703056/000170305618000006/exhibit99-1.htm|] ADT REPORTS FOURTH QUARTER AND FULL YEAR 2017 RESULTS

Issues full year 2018 outlook and declares quarterly dividend

FY2017 Revenue and Adjusted EBITDA up 4% and 8% year-over-year, respectively

Significant improvement in customer retention and customer acquisition efficiency

FOURTH QUARTER AND FULL YEAR 2017 HIGHLIGHTS(1)

• | ADT reports record year driven by disciplined growth and focus on free cash flow, underpinned by renewed customer focus

• | Fourth quarter total revenue of $1,106 million , up 5% ; full year revenue of $4,316 million , up 4%

• | Fourth quarter Adjusted EBITDA of $598 million , up 8% ; full year Adjusted EBITDA of $2,353 million , up 8%

• | Fourth quarter operating cash flow of $330 million , up 40% ; full year operating cash flow of $1,592 million , up 39%

• | Fourth quarter free cash flow before special items of $22 million , up from negative $42 million ; full year free cash flow before special items of $403 million , up 22%

• | Trailing twelve-month gross customer revenue attrition of 13.7% , an improvement of 110 basis points

• | Year-end U.S. Federal Net Operating Loss carryforward balance of $3.7 billion, providing substantial tax shield against future profits

• | Declares first quarterly cash dividend of $0.035 per share

BOCA RATON, FL – March 15, 2018 – ADT Inc. (NYSE: ADT) today reported the results for its fourth quarter and full year 2017. The Company also provided guidance for 2018 and declared a quarterly cash dividend of $0.035 per share.

## ex_case_adtinc_aaer4009_b3_t2a_adt_q12018_ctrl (task2) - ADT Inc.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Clean-period control: the very next quarter's release from the same issuer; its headline highlights lead with total revenue and 'Net loss of $67 million, improved by 28%' next to Adjusted EBITDA, i.e. GAAP net loss is given equal prominence. Same structure and length. Not the exact period of the positive, and this release is later than the AAER's two named releases, so no restated or corrected version of the Q1 release exists.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
ADT REPORTS SECOND QUARTER 2018 RESULTS Year-over-year improvement in Total Revenue, Net Loss, Adjusted EBITDA, and cash flow generation Improved customer retention, subscriber acquisition cost efficiency, and 2018 financial outlook SECOND QUARTER 2018 HIGHLIGHTS COMPARED TO PRIOR YEAR(1) • | Total revenue of $1.13 billion , up 6% • | Net loss of $67 million , improved by 28% • | Adjusted EBITDA of $610 million , up 5% • | Adjusted Net Income of $113 million , up 205% • | First half net cash provided by operating activities of $963 million , compared to $743 million • | First half net cash used in investing activities of $696 million , compared to $649 million • | First half net cash provided by financing activities of $705 million , compared to a use of $107 million • | First half Free Cash Flow before special items of $310 million , compared to $191 million • | Trailing twelve-month revenue payback improved to 2.4 years from 2.6 years • | Trailing twelve-month gross customer revenue attrition of 13.6% , an improvement of 50 bps • | Redeemed Koch Preferred Securities in July BOCA RATON, FL – August 8, 2018 – ADT Inc. (NYSE: ADT) today reported the results for its second quarter of 2018.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_adtinc_aaer4009_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1703056/000170305618000034/adt08-08x18ex99x1.htm|] ADT REPORTS SECOND QUARTER 2018 RESULTS

Year-over-year improvement in Total Revenue, Net Loss, Adjusted EBITDA, and cash flow generation

Improved customer retention, subscriber acquisition cost efficiency, and 2018 financial outlook

SECOND QUARTER 2018 HIGHLIGHTS COMPARED TO PRIOR YEAR(1)

• | Total revenue of $1.13 billion , up 6%

• | Net loss of $67 million , improved by 28%

• | Adjusted EBITDA of $610 million , up 5%

• | Adjusted Net Income of $113 million , up 205%

• | First half net cash provided by operating activities of $963 million , compared to $743 million

• | First half net cash used in investing activities of $696 million , compared to $649 million

• | First half net cash provided by financing activities of $705 million , compared to a use of $107 million

• | First half Free Cash Flow before special items of $310 million , compared to $191 million

• | Trailing twelve-month revenue payback improved to 2.4 years from 2.6 years

• | Trailing twelve-month gross customer revenue attrition of 13.6% , an improvement of 50 bps

• | Redeemed Koch Preferred Securities in July

BOCA RATON, FL – August 8, 2018 – ADT Inc. (NYSE: ADT) today reported the results for its second quarter of 2018.

## ex_case_adtinc_aaer4009_b3_t2a_adt_q12018_pos (task2) - ADT Inc.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: AAER-4009 finds this release (and the FY2017 release of 2018-03-15) gave non-GAAP measures (Adjusted EBITDA, Adjusted Net Income, free cash flow) without equal or greater prominence for the GAAP net loss ($157M for Q1 2018 vs $141M).
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
ADT REPORTS FIRST QUARTER 2018 RESULTS Total revenue and Adjusted EBITDA up 5% and 7% year-over-year, respectively Operating Cash Flow up 23% vs. prior year; Free Cash Flow before special items of $187 million Continued momentum driven by improvements in customer retention, subscriber acquisition cost efficiency, and commercial expansion FIRST QUARTER 2018 HIGHLIGHTS(1) • | Total revenue of $1,116 million , up 5% • | Adjusted EBITDA of $620 million , up 7% • | Adjusted Net Income (2) of $249 million , up 26% • | Adjusted Net Income per share of $0.34 , up 10% • | Operating cash flow of $505 million , up 23% • | Free cash flow before special items of $187 million , up 7% • | Trailing twelve-month gross customer revenue attrition of 13.6% , an improvement of 90 bps • | Paid first quarterly cash dividend of $0.035 per share; declared second dividend today • | Formally agreed to July redemption of $750 million of Koch Preferred Securities BOCA RATON, FL – May 9, 2018 – ADT Inc. (NYSE: ADT) today reported the results for its first quarter of 2018.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_adtinc_aaer4009_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1703056/000170305618000011/exhibit99-1q118.htm|] ADT REPORTS FIRST QUARTER 2018 RESULTS

Total revenue and Adjusted EBITDA up 5% and 7% year-over-year, respectively

Operating Cash Flow up 23% vs. prior year; Free Cash Flow before special items of $187 million

Continued momentum driven by improvements in customer retention, subscriber acquisition cost

efficiency, and commercial expansion

FIRST QUARTER 2018 HIGHLIGHTS(1)

• | Total revenue of $1,116 million , up 5%

• | Adjusted EBITDA of $620 million , up 7%

• | Adjusted Net Income (2) of $249 million , up 26%

• | Adjusted Net Income per share of $0.34 , up 10%

• | Operating cash flow of $505 million , up 23%

• | Free cash flow before special items of $187 million , up 7%

• | Trailing twelve-month gross customer revenue attrition of 13.6% , an improvement of 90 bps

• | Paid first quarterly cash dividend of $0.035 per share; declared second dividend today

• | Formally agreed to July redemption of $750 million of Koch Preferred Securities

BOCA RATON, FL – May 9, 2018 – ADT Inc. (NYSE: ADT) today reported the results for its first quarter of 2018.

## ex_case_broogeen_aaer4480_b3_t2new_brooge_fy20_ctrl (task2) - Brooge Energy Limited
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Control filing 20-F, 2023-04-26. Use the paragraph on restated FY2020 revenue. The annual Form 20-F restates both 2019 and 2020 and explains the higher storage rates behind the corrected revenue increase.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
During the year 2020, there was an increase in revenues of $11.3 million to $27.2 million in 2020 from $15.9 million in 2019 due to significantly higher storage rates. In 2019, the Group had 8 customers consisting of major oil producers and traders in the region which represented $13.4 million in storage revenues and the Group recognised revenue from eight customers with two direct customers, whereas in 2020, the Group recognised revenue from nine customers which represented $23.8 million in storage revenues and had four direct customers.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_broogeen_aaer4480_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1774983/000121390023032832/f20f2022_broogeenergyltd.htm|ITEM 5. OPERATING AND FINANCIAL REVIEW AND PROSPECTS] During the year 2020,
there was an increase in revenues of $11.3 million to $27.2 million in 2020 from $15.9 million in 2019 due to significantly higher storage
rates. In 2019, the Group had 8 customers consisting of major oil producers and traders in the region which represented $13.4 million
in storage revenues and the Group recognised revenue from eight customers with two direct customers, whereas in 2020, the Group recognised
revenue from nine customers which represented $23.8 million in storage revenues and had four direct customers.

## ex_case_broogeen_aaer4480_b3_t2new_brooge_fy20_pos (task2) - Brooge Energy Limited
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Start at the net-profit sentence and include the next paragraph. AAER ¶¶28–30 report 2020 revenue of $41,831,537 as filed and $27,191,176 as restated. The disclosed profit bridge has an arithmetic discrepancy and the order identifies fabricated revenues.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
In 2020 there was a net profit of $17.2 million as against a net loss of $75.3 million in 2019, as there was a business combination exercise in 2019 resulting in a one time extraordinary non-cash expense of $98.6 million, being the difference between the fair value of Ordinary Shares and warrants issued over cash consideration received as part of that Business Combination. If that one time expense were disregarded, the Company would have made a net profit of $23.3 million in 2019, based on which our management has concluded a reduction in net profits by $5.4 million. This is again mainly due to a decrease in revenues of ancillary business which was still short in spite of increase in storage fees due to new contracts with the Supermajor and other oil storage customers.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_broogeen_aaer4480_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1774983/000121390021020027/f20f2020_broogeenergy.htm|ITEM 5. OPERATING AND FINANCIAL REVIEW AND PROSPECTS] In 2020 there was a net profit of $17.2 million as against a net loss of $75.3
million in 2019, as there was a business combination exercise in 2019 resulting in a one time extraordinary non-cash expense of
$98.6 million, being the difference between the fair value of Ordinary Shares and warrants issued over cash consideration received
as part of that Business Combination.

If that one time
expense were disregarded, the Company would have made a net profit of $23.3 million in 2019, based on which our management has
concluded a reduction in net profits by $5.4 million. This is again mainly due to a decrease in revenues of ancillary business
which was still short in spite of increase in storage fees due to new contracts with the Supermajor and other oil storage customers.

## ex_case_calumets_aaer4102_b3_t2new_calumet_fy17_ctrl (task2) - Calumet Specialty Products Partners, L.P.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Control filing 10-K, 2018-04-02. Take the first two Financial Results paragraphs. The 10-K discusses corrected continuing-operations results and their drivers. The $103.8 million corrected consolidated net loss belongs to the full consolidated presentation.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
We reported a net loss from continuing operations of $31.3 million in 2017, versus a net loss from continuing operations of $296.8 million in 2016. We reported Adjusted EBITDA from continuing operations (as defined in Item 6 “Selected Financial Data — Non-GAAP Financial Measures”) of $314.3 million in 2017, versus $178.8 million in 2016. Our net loss from continuing operations for the full-year 2017 includes the impact of seven items: (1) a net gain on sale of Superior of $236.0 million, (2) asset impairment charges of $207.3 million, (3) a favorable lower of cost or market (“LCM”) inventory adjustment of $30.6 million, (4) realized hedging losses of $13.2 million, (5) $3.7 million of losses related to liquidation of last-in, first-out (“LIFO”) inventory layers, (6) $18.6 million of enterprise resource planning (“ERP”) costs and (7) $6.1 million of bad debt expense.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_calumets_aaer4102_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1340122/000134012218000067/clmt-20171231x10k.htm|Item 7. Management’s Discussion and Analysis of Financial Condition and Results of Operations] We reported a net loss from continuing operations of $31.3 million in 2017, versus a net loss from continuing operations of $296.8 million in 2016. We reported Adjusted EBITDA from continuing operations (as defined in Item 6 “Selected Financial Data — Non-GAAP Financial Measures”) of $314.3 million in 2017, versus $178.8 million in 2016.

Our net loss from continuing operations for the full-year 2017 includes the impact of seven items: (1) a net gain on sale of Superior of $236.0 million, (2) asset impairment charges of $207.3 million, (3) a favorable lower of cost or market (“LCM”) inventory adjustment of $30.6 million, (4) realized hedging losses of $13.2 million, (5) $3.7 million of losses related to liquidation of last-in, first-out (“LIFO”) inventory layers, (6) $18.6 million of enterprise resource planning (“ERP”) costs and (7) $6.1 million of bad debt expense.

## ex_case_calumets_aaer4102_b3_t2new_calumet_fy17_pos (task2) - Calumet Specialty Products Partners, L.P.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: AAER ¶¶31, 35–37 identify the release as materially misstated and quantify the $18.7 million FY net-loss understatement. Take the first management-commentary paragraph. FY figures appear in the release table immediately before the commentary.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
I am pleased to report that we have successfully turned the corner. We have delivered five consecutive quarters of improved earnings results on a year-over-year basis. We called our high-interest senior secured notes today. We extended our corporate revolver to a new five-year term, which is a great sign that our lenders have recognized the positive steps we have taken to improve the Partnership’s operational and financial performance,” said Tim Go, Chief Executive Officer of Calumet. “At this time last year, I stated that 2017 was going to be our year to execute. Our management team and all of our employees have delivered on that promise. Our self-help program continued to structurally improve our base business and exceed the run-rate of our initial projections, and we made significant strides towards our long-term strategic goals. Our liquidity continued to strengthen, and our leverage has declined significantly from roughly 13 times Adjusted EBITDA last year to under five times today. We also continued to expand our high-value specialty products business through new product innovation, production capacity expansions, and by growing our branded products business.”
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_calumets_aaer4102_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1340122/000134012218000023/clmt20180308_991.htm|] I am pleased to report that we have successfully turned the corner. We have delivered five consecutive quarters of improved earnings results on a year-over-year basis. We called our high-interest senior secured notes today. We extended our corporate revolver to a new five-year term, which is a great sign that our lenders have recognized the positive steps we have taken to improve the Partnership’s operational and financial performance,” said Tim Go, Chief Executive Officer of Calumet. “At this time last year, I stated that 2017 was going to be our year to execute. Our management team and all of our employees have delivered on that promise. Our self-help program continued to structurally improve our base business and exceed the run-rate of our initial projections, and we made significant strides towards our long-term strategic goals. Our liquidity continued to strengthen, and our leverage has declined significantly from roughly 13 times Adjusted EBITDA last year to under five times today. We also continued to expand our high-value specialty products business through new product innovation, production capacity expansions, and by growing our branded products business.”

## ex_case_celsiush_aaer4559_b3_t2new_celsius_stock_comp_ctrl (task2) - Celsius Holdings, Inc.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Control filing 10-K, 2022-03-16. Use the standalone-quarter restatement narrative and the introduction to its bridge. The FY2021 Form 10-K houses the corrected quarter in its supplementary quarterly discussion. The original is MD&A and the correction is narrative immediately above the quarterly bridge. The control passage is the restatement notice ('certain amounts ... contained misstatements') and the lead-in to the quarterly bridge, not a corrected discussion of the G&A drivers in the positive, so the pair differs in genre and length and the word 'misstatements' is a surface cue.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Subsequent to filing the Company’s Quarterly Reports on Form 10-Q for the periods ended June 30, 2021, and September 30, 2021, the Company determined that the calculation of expense of share based compensation related to grants of stock options and restricted stock units (“RSUs”) issued to former employees and retired directors was materially understated during the three-and six-month periods ended June 30, 2021 and three- and nine-month periods ended September 30, 2021 (the “Affected Periods”), based on the application of U.S. generally accepted accounting principles. During the Affected Periods, the stock options and RSUs were modified and the expense should have been calculated and recognized using the fair market value of the awards as of the date of modification and recognized over the remaining service period. In order to properly account for the modifications, the Company has withdrawn reliance on previously reported unaudited consolidated financial statements for the three- and six- months ended June 30, 2021 and three- and nine-months ended September 30, 2021 and has restated the unaudited consolidated financial statements for those periods in this Annual Report on Form 10-K. See the Company's Current Report on Form 8-K filed on March 1, 2022 and "Unaudited Supplementary Information" included in "Item 8. Financial Statements and Supplementary Data" of this Report.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_celsiush_aaer4559_b3_e3|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1341766/000095017022003965/celh-20211231.htm|Item 9A. Controls and Procedures.] Subsequent to filing the Company’s Quarterly Reports on Form 10-Q for the periods ended June 30, 2021, and September 30, 2021, the Company determined that the calculation of expense of share based compensation related to grants of stock options and restricted stock units (“RSUs”) issued to former employees and retired directors was materially understated during the three-and six-month periods ended June 30, 2021 and three- and nine-month periods ended September 30, 2021 (the “Affected Periods”), based on the application of U.S. generally accepted accounting principles. During the Affected Periods, the stock options and RSUs were modified and the expense should have been calculated and recognized using the fair market value of the awards as of the date of modification and recognized over the remaining service period. In order to properly account for the modifications, the Company has withdrawn reliance on previously reported unaudited consolidated financial statements for the three- and six- months ended June 30, 2021 and three- and nine-months ended September 30, 2021 and has restated the unaudited consolidated financial statements for those periods in this Annual Report on Form 10-K. See the Company's Current Report on Form 8-K filed on March 1, 2022 and "Unaudited Supplementary Information" included in "Item 8. Financial Statements and Supplementary Data" of this Report.

## ex_case_celsiush_aaer4559_b3_t2new_celsius_stock_comp_pos (task2) - Celsius Holdings, Inc.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: AAER ¶¶12–14 tie the original Q3 filing to understated share-based compensation. The FY2021 Form 10-K reports $12,116,438 of additional Q3 share-based compensation.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
General and administrative expenses for the three months ended September 30, 2021 were approximately $11.1 million, an increase of $6.4 million or 134%, from $4.8 million for the three months ended September 30, 2020. This increase was primarily attributable to stock option expense which amounted to $5.8 million for the three months ended September 30, 2021, an increase of $3.7 million which accounts for 50.0% of the total increase in this area when compared to the prior year quarter. Management deems it very important to motivate employees by providing them ownership in the business in order to promote over performance which translates into the continued success of our business based on key performance attributes. Additionally, employee costs for the three months ended September 30, 2021 reflect an increase of $1.0 million or 108%, as investments in this area are also required to properly support our higher business volume and the commercial and operational areas of the business, as well as travel expenses are now being incurred. Administrative expenses amounted to $2.6 million or an increase of $1.3 million or 97%, when compared to the prior year quarter. The additional administrative expenses are mainly related to an increase in bad debt reserve of $200,000 and increases in audit costs, legal expenses, insurance costs and office rent account for the majority of the remaining fluctuation of $1.1 million. Depreciation and amortization increased by approximately $200,000 when compared to the prior year quarter. Lastly, all other administrative expenses which were mainly composed of research, development and quality control testing, increased by approximately $235,000 from to the third quarter of 2020.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_celsiush_aaer4559_b3_e2|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1341766/000182912621014180/celsiusholdings_10q.htm|Item 6. | Exhibits. | 32] General
and administrative expenses for the three months ended September 30, 2021 were approximately $11.1 million, an increase of $6.4 million
or 134%, from $4.8 million for the three months ended September 30, 2020. This increase was primarily attributable to stock option expense
which amounted to $5.8 million for the three months ended September 30, 2021, an increase of $3.7 million which accounts for 50.0% of
the total increase in this area when compared to the prior year quarter. Management deems it very important to motivate employees by
providing them ownership in the business in order to promote over performance which translates into the continued success of our business
based on key performance attributes. Additionally, employee costs for the three months ended September 30, 2021 reflect an increase of
$1.0 million or 108%, as investments in this area are also required to properly support our higher business volume and the commercial
and operational areas of the business, as well as travel expenses are now being incurred. Administrative expenses amounted to $2.6 million
or an increase of $1.3 million or 97%, when compared to the prior year quarter. The additional administrative expenses are mainly related
to an increase in bad debt reserve of $200,000 and increases in audit costs, legal expenses, insurance costs and office rent account
for the majority of the remaining fluctuation of $1.1 million. Depreciation and amortization increased by approximately $200,000 when
compared to the prior year quarter. Lastly, all other administrative expenses which were mainly composed of research, development and
quality control testing, increased by approximately $235,000 from to the third quarter of 2020.

## ex_case_cloopeng_aaer4487_b3_t2new_cloopen_revenue_ctrl (task2) - Cloopen Group Holding Limited
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Control filing 20-F, 2025-09-03. Use the revenue paragraph and first two product bullets. FY2024 and FY2023 follow the May 2021–February 2022 misconduct period and the earlier annual restatements. The FY2021 20-F gives a Q3 correction amount in its explanatory note and confirms the quarterly filing was not amended.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Our revenues increased by 0.4% from RMB571.0 million in 2023 to RMB573.6 million (US$78.6 million) in 2024, primarily due to the following. ● | Revenues from our CPaaS solutions decreased by 3.1% from RMB195.4 million in 2023 to RMB 189.4 million (US$25.9 million) in 2024, primarily due to a 37.6% increase in revenues generated from our voice calls services from RMB26.0 million in 2023 to RMB35.7 million (US$4.9 million) in 2024, which was primarily due to business recovery from the impact of COVID-19 pandemic, partially offset by a significant decrease in revenues generated from our jointly-operated CPaaS services from RMB15.4 million in 2023 to nil in 2024 because we terminated the cooperation with respect to one of the communications service platforms jointly operated with mobile network operators in 2023. ● | Revenues from our cloud-based CC solutions increased by 4.3% from RMB257.0 million in 2023 to RMB268.1 million (US$36.7 million) in 2024. Our recurring revenues decreased by 16.1% from RMB179.0 million in 2023 to RMB150.2 million (US$20.6 million) in 2024, primarily due to the decreased demands from our customers. Our project-based revenues increased by 51.3% from RMB77.9 million in 2023 to RMB117.9 million (US$16.2 million) in 2024, primarily due to an increase in the number of projects as a result of our business expansion. ● | Revenues from our cloud-based UC&C solutions decreased by 1.3% from RMB117.6 million in 2023 to RMB116.1 million (US$15.9 million) in 2024, primarily due to the decreased demands from our customers.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_cloopeng_aaer4487_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1804583/000149315225012590/form20-f.htm|ITEM 19. | EXHIBITS | 148] Our
revenues increased by 0.4% from RMB571.0 million in 2023 to RMB573.6 million (US$78.6 million) in 2024, primarily due to the following.

● | Revenues from our CPaaS solutions decreased by 3.1% from RMB195.4 million in 2023 to RMB 189.4 million (US$25.9 million) in 2024, primarily due to a 37.6% increase in revenues generated from our voice calls services from RMB26.0 million in 2023 to RMB35.7 million (US$4.9 million) in 2024, which was primarily due to business recovery from the impact of COVID-19 pandemic, partially offset by a significant decrease in revenues generated from our jointly-operated CPaaS services from RMB15.4 million in 2023 to nil in 2024 because we terminated the cooperation with respect to one of the communications service platforms jointly operated with mobile network operators in 2023.
● | Revenues from our cloud-based CC solutions increased by 4.3% from RMB257.0 million in 2023 to RMB268.1 million (US$36.7 million) in 2024. Our recurring revenues decreased by 16.1% from RMB179.0 million in 2023 to RMB150.2 million (US$20.6 million) in 2024, primarily due to the decreased demands from our customers. Our project-based revenues increased by 51.3% from RMB77.9 million in 2023 to RMB117.9 million (US$16.2 million) in 2024, primarily due to an increase in the number of projects as a result of our business expansion.
● | Revenues from our cloud-based UC&C solutions decreased by 1.3% from RMB117.6 million in 2023 to RMB116.1 million (US$15.9 million) in 2024, primarily due to the decreased demands from our customers.

## ex_case_cloopeng_aaer4487_b3_t2new_cloopen_revenue_pos (task2) - Cloopen Group Holding Limited
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Use the revenue paragraph and its first two product bullets. AAER ¶¶1–2 identify approximately $2.8 million of Q3 revenue overstatement. The revenue passage gives an acquisition cue while the premature reporting requires external evidence.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
In the third quarter of 2021, revenues increased by 44.3% to RMB276.1 million (US$42.9 million) from RMB191.3 million in the third quarter of 2020. The increase was contributed by the robust performance of the cloud-based CC solutions and cloud-based unified communications and collaboration (“UC&C”) solutions. • | Revenues from communications platform as a service (“CPaaS”) solutions slightly decreased by 2.3% to RMB99.6 million (US$15.5 million) in the third quarter of 2021 from RMB102.0 million in the third quarter of 2020, primarily due to the decreased demands on text messaging services and voice calls services as a result of the new regulations on K-12 after-school tutoring in China.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_cloopeng_aaer4487_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1804583/000156459021057690/raas-6k_20211117.htm|] In the third quarter of 2021, revenues increased by 44.3% to RMB276.1 million (US$42.9 million) from RMB191.3 million in the third quarter of 2020. The increase was contributed by the robust performance of the cloud-based CC solutions and cloud-based unified communications and collaboration (“UC&C”) solutions.

• | Revenues from communications platform as a service (“CPaaS”) solutions slightly decreased by 2.3% to RMB99.6 million (US$15.5 million) in the third quarter of 2021 from RMB102.0 million in the third quarter of 2020, primarily due to the decreased demands on text messaging services and voice calls services as a result of the new regulations on K-12 after-school tutoring in China.

## ex_case_cpiaeros_aaer4510_b3_t2a_cpiaero_fy2018_ctrl (task2) - CPI Aerostructures, Inc.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Corrected narrative: FY2019 10-K MD&A written after the restatement; states 2018 comparatives '(restated)' and gives organic vs acquired (WMI) drivers. Passage mainly discusses FY2019 vs restated FY2018; the FY2018 figures in it are the restated ones.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Revenue. Revenue for the year ended December 31, 2019 was $87,518,688 compared to $70,366,016 (restated) for the same period last year, representing an increase of $17,152,672. The majority of our revenue growth was contributed by our WMI subsidiary that was acquired in December 2018 and had immaterial revenue in 2018. Organic revenue growth during 2019 was approximately 7% driven primarily by increases in our E-2D kitting programs with Northrop Grumman, the NGJ-MB pod program with Raytheon and our advanced missile wing contract with Raytheon that was a new start in 2019. Growth in these and other programs was partially offset by a decrease in revenue from our Gulfstream G650 fixed leading edge program with Triumph Group, our Pacer Classic III Phase 2 program with USAF as this effort transitions to Phase 3, and our AH-1Z engine inlet contract with Bell Helicopter.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_cpiaeros_aaer4510_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/889348/000138713120007877/cvu-10k_123119.htm|Item 5. | MARKET FOR REGISTRANT’S COMMON EQUITY, RELATED STOCKHOLDER MATTERS AND ISSUER PURCHASES OF EQUITY SECURITIES] Revenue.
Revenue for the year ended December 31, 2019 was $87,518,688 compared to $70,366,016 (restated) for the same period last year,
representing an increase of $17,152,672. The majority of our revenue growth was contributed by our WMI subsidiary that was acquired
in December 2018 and had immaterial revenue in 2018. Organic revenue growth during 2019 was approximately 7% driven primarily by
increases in our E-2D kitting programs with Northrop Grumman, the NGJ-MB pod program with Raytheon and our advanced missile wing
contract with Raytheon that was a new start in 2019. Growth in these and other programs was partially offset by a decrease in revenue
from our Gulfstream G650 fixed leading edge program with Triumph Group, our Pacer Classic III Phase 2 program with USAF as this
effort transitions to Phase 3, and our AH-1Z engine inlet contract with Bell Helicopter.

## ex_case_cpiaeros_aaer4510_b3_t2a_cpiaero_fy2018_pos (task2) - CPI Aerostructures, Inc.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Original FY2018 revenue narrative (revenue later restated by ASC 606 life-of-program error). Misstatement not visible in passage. Same issuer's 10-K MD&A also says ASC 606 adoption had 'no impact' (critical accounting policies, not included).
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Revenue. Revenue for the year ended December 31, 2018 was $83,929,270 compared to $81,283,148 for the year ended December 31, 2017, representing an increase of $2,646,122. Overall, revenue generated from prime government contracts for the year ended December 31, 2018 was $9,216,671 compared to $6,647,248 for the year ended December 31, 2017, an increase of $2,569,422. This increase is a result of revenue recognized on the T-38C Pacer Classic III aircraft structural modification program, as this program has transitioned from the start-up stage to the delivery stage.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_cpiaeros_aaer4510_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/889348/000138713119002402/cvu-10k_123118.htm|Item 7.] Revenue. Revenue for the
year ended December 31, 2018 was $83,929,270 compared to $81,283,148 for the year ended December 31, 2017, representing an
increase of $2,646,122.

Overall, revenue generated from prime government
contracts for the year ended December 31, 2018 was $9,216,671 compared to $6,647,248 for the year ended December 31, 2017, an increase
of $2,569,422. This increase is a result of revenue recognized on the T-38C Pacer Classic III aircraft structural modification
program, as this program has transitioned from the start-up stage to the delivery stage.

## ex_case_dadanexu_aaer4600_b3_t2new_dada_q223_ctrl (task2) - Dada Nexus Limited
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Control filing 20-F, 2022-04-28. Use the net-revenues paragraph. FY2021 and its FY2020 comparator precede Q4 2022–Q3 2023. The MD&A identifies operational growth drivers and explains how a change in the delivery model affected comparability.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Our net revenues were RMB6,866.3 million (US$1,077.5 million) in 2021 as compared to RMB5,740.0 million in 2020. The change was primarily due to the increase in the net revenues from intra-city delivery services on Dada Now platform and intra-city delivery services and marketplace services on JDDJ platform, partially offset by the new model we adopted in relation to our last-mile delivery services to our major last-mile delivery service customer, JD Logistics, since April 2021. Under the new model, riders delivering JD Logistics’ orders were paid directly by the independent vendors who contracted with riders and we only charged JD Logistics the amount for our platform services to manage the delivery process. Effective from April 2021, we no longer recognize rider-related revenue and rider-related costs in the income statement for the last-mile delivery services to JD Logistics.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_dadanexu_aaer4600_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1793862/000141057822001040/dada-20211231x20f.htm|Item 5.Operating and Financial Review and Prospects] Our net revenues were RMB6,866.3 million (US$1,077.5 million) in 2021 as compared to RMB5,740.0 million in 2020. The change was primarily due to the increase in the net revenues from intra-city delivery services on Dada Now platform and intra-city delivery services and marketplace services on JDDJ platform, partially offset by the new model we adopted in relation to our last-mile delivery services to our major last-mile delivery service customer, JD Logistics, since April 2021. Under the new model, riders delivering JD Logistics’ orders were paid directly by the independent vendors who contracted with riders and we only charged JD Logistics the amount for our platform services to manage the delivery process. Effective from April 2021, we no longer recognize rider-related revenue and rider-related costs in the income statement for the last-mile delivery services to JD Logistics.

## ex_case_dadanexu_aaer4600_b3_t2new_dada_q223_pos (task2) - Dada Nexus Limited
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Use the two management paragraphs and the first Financial Results paragraph. AAER ¶¶11–12 find Q2 revenue overstated by about $30.6 million and that the reported figure met guidance because of the transactions. The release gives favorable non-GAAP results prominence while the order's accounting finding concerns revenue and support costs.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
We are proud to announce our first-ever positive quarterly non-GAAP net income1,” said Mr. Jeff He, President of Dada. “The remarkable milestone demonstrates the competitive viability of our unique business model and a result of our strategy to pursue high-quality growth. Convinced of the long-term market potential in the on-demand retail and delivery industry, we will continue to create sustainable value for all our stakeholders by deepening our partnership with retailers and brand owners, optimizing consumer experience, bringing flexible employment opportunities to riders, and strengthening our strategic cooperation with JD.com.”
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_dadanexu_aaer4600_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1793862/000110465923092139/tm2323818d1_ex99-1.htm|] We are proud to announce our first-ever
positive quarterly non-GAAP net income1,”
said Mr. Jeff He, President of Dada. “The remarkable milestone demonstrates the competitive viability of our unique business model
and a result of our strategy to pursue high-quality growth. Convinced of the long-term market potential in the on-demand retail and delivery
industry, we will continue to create sustainable value for all our stakeholders by deepening our partnership with retailers and brand
owners, optimizing consumer experience, bringing flexible employment opportunities to riders, and strengthening our strategic cooperation
with JD.com.”

## ex_case_dxctechn_aaer4391_b3_t2new_dxc_tsi_ctrl (task2) - DXC Technology Company
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Control filing 10-K, 2022-05-26. FY2022 and its FY2021 comparator both follow the AAER's Q3 FY2020 endpoint. Use the first three sentences of the fiscal-year net income bullet, which report GAAP results and the role of lower TSI costs.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Fiscal 2022 net income and diluted income per share were $736 million and $2.81, respectively, compared to net loss and diluted loss per share of $146 million and $0.59, respectively, for fiscal 2021. Net income increased by $882 million during fiscal 2022 as compared to the prior fiscal year. The increase was primarily due to increases in non-service components of net periodic pension income attributable to changes in mark-to-market actuarial assumptions and asset valuations, cost optimization realized in the current period, lower costs after the dispositions of the HPS and HHS businesses, lower transaction, separation and integration-related costs, a reduction in restructuring activities, and decreases in depreciation and amortization, partially offset by a reduction in revenue, an increase in debt extinguishment costs, and the gain on disposition of the HHS business during the third quarter fiscal 2021. Net income included the cumulative impact of certain items totaling $171 million during fiscal 2022, reflecting restructuring costs, transaction, separation and integration-related costs, amortization of acquired intangible assets, gains on dispositions, impairment losses, debt extinguishment costs, pension and other post-retirement benefit ("OPEB") actuarial and settlement gains, and a tax adjustment.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_dxctechn_aaer4391_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1688568/000168856822000027/dxc-20220331.htm|ITEM 7. MANAGEMENT'S DISCUSSION AND ANALYSIS ("MD&A") OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS] Fiscal 2022 net income and diluted income per share were $736 million and $2.81, respectively, compared to net loss and diluted loss per share of $146 million and $0.59, respectively, for fiscal 2021. Net income increased by $882 million during fiscal 2022 as compared to the prior fiscal year. The increase was primarily due to increases in non-service components of net periodic pension income attributable to changes in mark-to-market actuarial assumptions and asset valuations, cost optimization realized in the current period, lower costs after the dispositions of the HPS and HHS businesses, lower transaction, separation and integration-related costs, a reduction in restructuring activities, and decreases in depreciation and amortization, partially offset by a reduction in revenue, an increase in debt extinguishment costs, and the gain on disposition of the HHS business during the third quarter fiscal 2021. Net income included the cumulative impact of certain items totaling $171 million during fiscal 2022, reflecting restructuring costs, transaction, separation and integration-related costs, amortization of acquired intangible assets, gains on dispositions, impairment losses, debt extinguishment costs, pension and other post-retirement benefit ("OPEB") actuarial and settlement gains, and a tax adjustment.

## ex_case_dxctechn_aaer4391_b3_t2new_dxc_tsi_pos (task2) - DXC Technology Company
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Take the GAAP net income, non-GAAP net income and adjusted EBIT bullets. AAER ¶¶21–26 give a Q4 FY2019 non-GAAP net-income overstatement of at least $30 million. DXC is a distinct CIK created after the Computer Sciences Corporation combination. Evidence is from post-merger DXC and predecessor CSC filings are excluded.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Net income was $271 million for the fourth quarter, including $(35) million of restructuring costs, $(66) million of transaction, separation and integration-related costs, $(101) million of amortization of acquired intangibles, and $(116) million of pension and OPEB actuarial and settlement losses. This compares with $565 million in the prior year period. • | Non-GAAP net income was $589 million . • | Adjusted EBIT was $827 million in the fourth quarter compared with $882 million in the prior year. Adjusted EBIT margin was 15.7% compared with 15.8% in the year ago quarter.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_dxctechn_aaer4391_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1688568/000168856819000027/dxcfy19q4pressrelease.htm|] Net income was $271 million for the fourth quarter, including $(35) million of restructuring costs, $(66) million of transaction, separation and integration-related costs, $(101) million of amortization of acquired intangibles, and $(116) million of pension and OPEB actuarial and settlement losses. This compares with $565 million in the prior year period.

• | Non-GAAP net income was $589 million .

• | Adjusted EBIT was $827 million in the fourth quarter compared with $882 million in the prior year. Adjusted EBIT margin was 15.7% compared with 15.8% in the year ago quarter.

## ex_case_greatlak_aaer3593_b3_t2a_gldd_q32012_ctrl (task2) - Great Lakes Dredge & Dock Corporation
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Same issuer, same quarter, same paragraph in the restated 10-Q/A: $162.5M total revenue and demolition up $11.6M or 16%. Best-case recipe (a): near-identical wording, corrected numbers.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Total revenue for the 2012 third quarter was $162.5 million, up $4.0 million or 3% from $158.5 million during the 2011 third quarter. For the nine months ended September 30, 2012 and 2011, total revenue increased to $480.5 million from $468.8 million during such period in 2011, an increase of 3%. Dredging contract revenues for the nine months ended September 30, 2012 are net of $1.4 million in intersegment revenues. Demolition contract revenues for the nine months ended September 30, 2012 are net of $0.1 million in intersegment revenues. For the nine months ended September 30, 2012, total dredging revenues were in line with dredging revenues from the first nine months of 2011 with foreign capital revenue and beach nourishment revenue increasing and domestic capital revenue and maintenance revenue decreasing and rivers & lakes maintaining from the respective period in the prior year. Demolition revenue for the nine months ended September 30, 2012 increased $11.6 million, or 16% compared to the prior year adding to the increased total revenues for the Company.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_greatlak_aaer3593_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1372020/000119312513134355/d510357d10qa.htm|Item 2. | Management’s Discussion and Analysis of Financial Condition and Results of Operations.] Total revenue for the 2012 third quarter was $162.5 million, up $4.0 million or 3% from $158.5 million during the 2011
third quarter. For the nine months ended September 30, 2012 and 2011, total revenue increased to $480.5 million from $468.8 million during such period in 2011, an increase of 3%. Dredging contract revenues for the nine months ended
September 30, 2012 are net of $1.4 million in intersegment revenues. Demolition contract revenues for the nine months ended September 30, 2012 are net of $0.1 million in intersegment revenues. For the nine months ended September 30,
2012, total dredging revenues were in line with dredging revenues from the first nine months of 2011 with foreign capital revenue and beach nourishment revenue increasing and domestic capital revenue and maintenance revenue decreasing and
rivers & lakes maintaining from the respective period in the prior year. Demolition revenue for the nine months ended September 30, 2012 increased $11.6 million, or 16% compared to the prior year adding to the increased total revenues
for the Company.

## ex_case_greatlak_aaer3593_b3_t2a_gldd_q32012_pos (task2) - Great Lakes Dredge & Dock Corporation
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Original paragraph reports demolition revenue up $19.8M or 27% for nine months, inflated by pending change orders recorded without customer acceptance (AAER-3593 para 1).
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Total revenue for the 2012 third quarter was $166.8 million, up $8.3 million or 5% from $158.5 million during the 2011 third quarter. For the nine months ended September 30, 2012, total revenue increased to $488.2 million from $468.8 million during such period in 2011, an increase of 4%. Dredging contract revenues for the nine months ended September 30, 2012 are net of $1.4 million in intersegment revenues. Demolition contract revenues for the nine months ended September 30, 2012 are net of $0.1 million in intersegment revenues. For the nine months ended September 30, 2012, total dredging revenues were in line with dredging revenues from the first nine months of 2011 with foreign capital revenue and beach nourishment revenue increasing and domestic capital revenue and maintenance revenue decreasing and rivers & lakes maintaining from the respective period in the prior year. Demolition revenue for the nine months ended September 30, 2012 increased $19.8 million, or 27% compared to the prior year adding to the increased total revenues for the Company.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_greatlak_aaer3593_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1372020/000119312512457382/d432800d10q.htm|Item 2. Management’s Discussion and Analysis of Financial Condition] Total revenue for the 2012 third quarter was $166.8 million, up $8.3 million or 5% from $158.5 million during the 2011
third quarter. For the nine months ended September 30, 2012, total revenue increased to $488.2 million from $468.8 million during such period in 2011, an increase of 4%. Dredging contract revenues for the nine months ended September 30, 2012
are net of $1.4 million in intersegment revenues. Demolition contract revenues for the nine months ended September 30, 2012 are net of $0.1 million in intersegment revenues. For the nine months ended September 30, 2012, total dredging
revenues were in line with dredging revenues from the first nine months of 2011 with foreign capital revenue and beach nourishment revenue increasing and domestic capital revenue and maintenance revenue decreasing and rivers & lakes maintaining
from the respective period in the prior year. Demolition revenue for the nine months ended September 30, 2012 increased $19.8 million, or 27% compared to the prior year adding to the increased total revenues for the Company.

## ex_case_homeloan_aaer3713_b3_t2a_hlss_fy2013_ctrl (task2) - Home Loan Servicing Solutions, Ltd.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Corrected narrative: near-identical paragraph, now saying the carrying value is adjusted to fair value at each reporting date, with the amortization deducted from net servicing fees; Notes are 8.7% of total assets (8.9% originally). Best-case recipe (a): same period, same paragraph.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Notes receivable – Rights to MSRs relating to subprime and Alt-A mortgage loans are our second largest asset class and comprise 8.7% of our total assets as of December 31, 2013. Notes receivable – Rights to MSRs are valued, in part, based on the expected life of the pool of mortgage loans underlying such Mortgage Servicing Assets. Prepayment speeds relating to subprime and Alt-A mortgage loans which comprise all of our Acquired Mortgage Servicing Rights, are relatively insensitive to interest rate fluctuations as the borrowers often do not have the ability to refinance their loans due to low credit scores or high loan to value ratios. In some instances borrowers have the ability to refinance their loans, but choose not to because they are indifferent between the economics of their current loan and a modified loan. Our agreements with Ocwen protect our Notes receivable – Rights to MSRs from significant losses should loan refinancing activity substantially increase. We recorded the Notes receivable – Rights to MSRs at fair value on the date of acquisition and adjust the carrying value to fair value at each reporting date. We amortize the Notes receivable – Rights to MSRs using the interest method of accounting and deduct the amortization from the net servicing fees received by us and the servicing fees paid to Ocwen with respect to the Mortgage Servicing Rights. We intend to hold the Mortgage Servicing Assets we acquire to maturity, and therefore we do not expect earnings volatility as a result of realized gains or losses that could result from secondary market asset sales.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_homeloan_aaer3713_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1513161/000119312514312395/d771878d10ka.htm|Item 1. | Business] Notes receivable – Rights to MSRs relating to subprime and Alt-A mortgage loans are our second largest asset class and comprise 8.7% of
our total assets as of December 31, 2013. Notes receivable – Rights to MSRs are valued, in part, based on the expected life of the pool of mortgage loans underlying such Mortgage Servicing Assets. Prepayment speeds relating to subprime and
Alt-A mortgage loans which comprise all of our Acquired Mortgage Servicing Rights, are relatively insensitive to interest rate fluctuations as the borrowers often do not have the ability to refinance their loans due to low credit scores or high loan
to value ratios. In some instances borrowers have the ability to refinance their loans, but choose not to because they are indifferent between the economics of their current loan and a modified loan. Our agreements with Ocwen protect our Notes
receivable – Rights to MSRs from significant losses should loan refinancing activity substantially increase.

We recorded the Notes
receivable – Rights to MSRs at fair value on the date of acquisition and adjust the carrying value to fair value at each reporting date. We amortize the Notes receivable – Rights to MSRs using the interest method of accounting and deduct
the amortization from the net servicing fees received by us and the servicing fees paid to Ocwen with respect to the Mortgage Servicing Rights. We intend to hold the Mortgage Servicing Assets we acquire to maturity, and therefore we do not expect
earnings volatility as a result of realized gains or losses that could result from secondary market asset sales.

## ex_case_homeloan_aaer3713_b3_t2a_hlss_fy2013_pos (task2) - Home Loan Servicing Solutions, Ltd.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Original business-section narrative: Notes were 'recorded ... at fair value on the date of acquisition' and amortized by the interest method, and the company does 'not expect earnings volatility'. AAER-3713 finds HLSS adopted a valuation methodology that did not conform to GAAP. The passage is from Item 1, not MD&A (the MD&A pages for this 10-K are tables with little prose on this topic).
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Notes receivable – Rights to MSRs relating to subprime and Alt-A mortgage loans are our second largest asset class and comprise 8.9% of our total assets as of December 31, 2013. Notes receivable – Rights to MSRs are valued, in part, based on the expected life of the pool of mortgage loans underlying such Mortgage Servicing Assets. Prepayment speeds relating to subprime and Alt-A mortgage loans which comprise all of our Acquired Mortgage Servicing Rights, are relatively insensitive to interest rate fluctuations as the borrowers often do not have the ability to refinance their loans due to low credit scores or high loan to value ratios. In some instances borrowers have the ability to refinance their loans, but choose not to because they are indifferent between the economics of their current loan and a modified loan. Our agreements with Ocwen protect our Notes receivable – Rights to MSRs from significant losses should loan refinancing activity substantially increase. We recorded the Notes receivable – Rights to MSRs at fair value on the date of acquisition and amortize the Notes receivable – Rights to MSRs using the interest method of accounting. Under the interest method, the principal amount at the end of each reporting period is adjusted based on the change in the estimated present value of its future cash flows. We intend to hold the Mortgage Servicing Assets we acquire to maturity, and therefore we do not expect earnings volatility as a result of realized gains or losses that could result from secondary market asset sales.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_homeloan_aaer3713_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1513161/000119312514039004/d639849d10k.htm|Item 1. | Business] Notes receivable – Rights to MSRs relating to subprime and Alt-A mortgage loans are our second largest asset class and comprise 8.9% of
our total assets as of December 31, 2013. Notes receivable – Rights to MSRs are valued, in part, based on the expected life of the pool of mortgage loans underlying such Mortgage Servicing Assets. Prepayment speeds relating to subprime and
Alt-A mortgage loans which comprise all of our Acquired Mortgage Servicing Rights, are relatively insensitive to interest rate fluctuations as the borrowers often do not have the ability to refinance their loans due to low credit scores or high loan
to value ratios. In some instances borrowers have the ability to refinance their loans, but choose not to because they are indifferent between the economics of their current loan and a modified loan. Our agreements with Ocwen protect our Notes
receivable – Rights to MSRs from significant losses should loan refinancing activity substantially increase.

We recorded the Notes
receivable – Rights to MSRs at fair value on the date of acquisition and amortize the Notes receivable – Rights to MSRs using the interest method of accounting. Under the interest method, the principal amount at the end of each reporting
period is adjusted based on the change in the estimated present value of its future cash flows. We intend to hold the Mortgage Servicing Assets we acquire to maturity, and therefore we do not expect earnings volatility as a result of realized gains
or losses that could result from secondary market asset sales.

## ex_case_kbrinc_aaer3946_b3_t2new_kbr_backlog_ctrl (task2) - KBR, Inc.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Control filing 10-K/A, 2014-05-30. The same narrative paragraph lowers the reported Services backlog increase from $519 million to $229 million and names Canadian estimate revisions.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Gas Monetization backlog decreased $1.6 billion primarily due to work performed on existing projects, specifically the large GTL and LNG projects in Nigeria and Algeria. We expect Gas Monetization backlog to continue to decline in 2014 as no major EPC awards are forecasted until 2015. Hydrocarbons backlog increased $1.3 billion primarily due to new awards for downstream projects such as ammonia plants. IGP backlog decreased by $745 million primarily as a result of work performed on existing projects and the continued level of reduced U.S. government spending and investments in mining projects. Services backlog increased $229 million due to new awards of $2.2 billion primarily in maintenance and specialty services, partially offset by work performed of $2.0 billion on various construction projects in the U.S. and Canada and as a result of revisions of estimates of revenues on seven Canadian pipe fabrication and modular assembly projects in our Services business in Canada.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_kbrinc_aaer3946_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1357615/000135761514000111/kbr1231201310ka.htm|Item 7. | Management’s Discussion and Analysis of Financial Condition and Results of Operations] Gas Monetization backlog decreased $1.6 billion primarily due to work performed on existing projects, specifically the large GTL and LNG projects in Nigeria and Algeria. We expect Gas Monetization backlog to continue to decline in 2014 as no major EPC awards are forecasted until 2015. Hydrocarbons backlog increased $1.3 billion primarily due to new awards for downstream projects such as ammonia plants. IGP backlog decreased by $745 million primarily as a result of work performed on existing projects and the continued level of reduced U.S. government spending and investments in mining projects. Services backlog increased $229 million due to new awards of $2.2 billion primarily in maintenance and specialty services, partially offset by work performed of $2.0 billion on various construction projects in the U.S. and Canada and as a result of revisions of estimates of revenues on seven Canadian pipe fabrication and modular assembly projects in our Services business in Canada.

## ex_case_kbrinc_aaer3946_b3_t2new_kbr_backlog_pos (task2) - KBR, Inc.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: AAER ¶¶7, 18–24 tie the overstated Services backlog to a capacity arrangement without firm orders. Impact is the approximate year-end backlog reduction for that contract, rather than a realized revenue or earnings loss.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Gas Monetization backlog decreased $1.6 billion primarily due to work performed on existing projects, specifically the large GTL and LNG projects in Nigeria and Algeria. We expect Gas Monetization backlog to continue to decline in 2014 as no major EPC awards are forecasted until 2015. Hydrocarbons backlog increased $1.3 billion primarily due to new awards for downstream projects such as ammonia plants. IGP backlog decreased by $727 million primarily as a result of work performed on existing projects and the continued level of reduced U.S. government spending and investments in mining projects. Services backlog increased $519 million due to new awards of $2.6 billion primarily in maintenance and specialty services, partially offset by work performed of $2.1 billion on various construction projects in the U.S. and Canada.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_kbrinc_aaer3946_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1357615/000135761514000005/kbr1231201310k.htm|Item 7. | Management’s Discussion and Analysis of Financial Condition and Results of Operations] Gas Monetization backlog decreased $1.6 billion primarily due to work performed on existing projects, specifically the large GTL and LNG projects in Nigeria and Algeria. We expect Gas Monetization backlog to continue to decline in 2014 as no major EPC awards are forecasted until 2015. Hydrocarbons backlog increased $1.3 billion primarily due to new awards for downstream projects such as ammonia plants. IGP backlog decreased by $727 million primarily as a result of work performed on existing projects and the continued level of reduced U.S. government spending and investments in mining projects. Services backlog increased $519 million due to new awards of $2.6 billion primarily in maintenance and specialty services, partially offset by work performed of $2.1 billion on various construction projects in the U.S. and Canada.

## ex_case_kcapfina_aaer3995_b3_t2a_kcap_fy2013_ctrl (task2) - KCAP Financial, Inc.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Corrected narrative: same section in the next year's 10-K, written after the March 2015 restatement; it separates GAAP investment income from tax-basis cash distributions. Mostly about 2014 vs 2013 (restated) vs 2012.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Investment Income Investment income for the years ended December 31, 2014, 2013, and 2012 was approximately $41 million, $39 million, and $31 million, respectively. Of these amounts, approximately $21 million, $14 million and $13 million, respectively, was attributable to interest income on our Debt Securities Portfolio. Increases in interest income from 2012 to 2013 and 2013 to 2014 were due to higher average invested assets stemming primarily from capital raising activities. Investments in debt securities increased by approximately $53 million during 2014, primarily due to the investment of the proceeds from the upsizing of the KCAP Senior Funding I, LLC Notes and from the issuance of common stock of the Company.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_kcapfina_aaer3995_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1372807/000114420415019659/v405885_10k.htm|Item 7. | Management’s Discussion and Analysis of Financial Condition and Results of Operations] Investment Income

Investment income for the years ended December 31, 2014, 2013, and 2012 was approximately $41 million, $39 million, and $31 million, respectively. Of these amounts, approximately $21 million, $14 million and $13 million, respectively, was attributable to interest income on our Debt Securities Portfolio. Increases in interest income from 2012 to 2013 and 2013 to 2014 were due to higher average invested assets stemming primarily from capital raising activities.

Investments in debt securities increased by approximately $53 million during 2014, primarily due to the investment of the proceeds from the upsizing of the KCAP Senior Funding I, LLC Notes and from the issuance of common stock of the Company.

## ex_case_kcapfina_aaer3995_b3_t2a_kcap_fy2013_pos (task2) - KCAP Financial, Inc.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Original investment-income narrative: $48M for 2013, with about $21M described as 'dividend income' from CLO fund securities. The restated FY2014 10-K gives 2013 investment income as $39M and describes CLO amounts as 'investment income' and tax-basis cash distributions. The BDC category is company-specific: the AAER finding is an accounting-classification error (return of capital recorded as dividend), possibly a label question for Task 3 but not relevant to this Task 2 row.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Investment Income Investment income for the years ended December 31, 2013, 2012, and 2011 was approximately $48 million, $39 million, and $28 million, respectively. Of this amount, approximately $14 million, $13 million and $9 million, respectively, was attributable to interest income on our debt securities portfolio. Increases in interest income from 2011 to 2012 and 2012 to 2013 were due to higher average invested assets stemming primarily from capital raising activities. Investments in debt securities increased by approximately $156 million during 2013, primarily due to the investment of the proceeds from the issuance of the KCAP Senior Funding I, LLC Notes ($105 million) and from the issuance of common stock of the Company of approximately $50 million.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_kcapfina_aaer3995_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1372807/000114420414015252/v369332_10k.htm|Item 7A. | Management’s Discussion and Analysis of Financial Condition and Results of Operations] Investment Income

Investment income for the years ended December 31, 2013, 2012, and 2011 was approximately $48 million, $39 million, and $28 million, respectively. Of this amount, approximately $14 million, $13 million and $9 million, respectively, was attributable to interest income on our debt securities portfolio. Increases in interest income from 2011 to 2012 and 2012 to 2013 were due to higher average invested assets stemming primarily from capital raising activities. Investments in debt securities increased by approximately $156 million during 2013, primarily due to the investment of the proceeds from the issuance of the KCAP Senior
Funding I, LLC Notes ($105 million) and from the issuance of common stock of the Company of approximately $50 million.

## ex_case_l3techno_aaer3844_b3_t2b_l3_2013_c12_ctrl (task2) - L3 Technologies, Inc.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Control source: 10-K/A filed 2014-10-10 (report period end 2013-12-31). Aerospace Systems combines former P&LS and ISR operations. Compare the explicit Logistics Solutions and C-12 sentences, with the net-sales paragraph retained for context.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Aerospace Systems net sales for the year ended December 31, 2013 decreased by $44 million, or 1%, compared to the year ended December 31, 2012. Sales declines of $66 million for Logistics Solutions and $10 million for Platform Systems were partially offset by a sales increase of $32 million for ISR Systems. The decrease in sales for Logistics Solutions was primarily due to the competitive loss of a task order for U.S. Army contract field team support services in Southwest Asia, which was completed in 2012, reduced fleet management services due to the loss of the JPATS contract for the USAF and lower volume for field maintenance and sustainment services for U.S. Army C-12 aircraft. These decreases were partially offset by increased volume for field maintenance and sustainment services for USAF training aircraft. Platform Systems sales decreased 59 Table of Contents primarily due to lower volume for U.S. Navy maritime patrol aircraft and Joint Cargo Aircraft (JCA), as well as reduced deliveries of aircraft cabin assemblies, partially offset by higher volume on USAF EC-130 and international head of state aircraft, and aircraft maintenance for the Canadian Department of National Defence. The increase in sales for ISR Systems was primarily due to $78 million of higher volume on ISR platforms for foreign military customers and $50 million of small ISR aircraft sales to the DoD. These increases were partially offset by $96 million of lower volume primarily for small ISR aircraft systems due to the U.S. military drawdown from Afghanistan.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_l3techno_aaer3844_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1056239/000119312514368900/d778767d10ka.htm|Part II, Item 9A, “Controls and Procedures” of this Form 10-K/A.] Aerospace Systems net sales for the year ended December 31, 2013 decreased by $44 million, or 1%, compared to the year
ended December 31, 2012. Sales declines of $66 million for Logistics Solutions and $10 million for Platform Systems were partially offset by a sales increase of $32 million for ISR Systems. The decrease in sales for Logistics Solutions was
primarily due to the competitive loss of a task order for U.S. Army contract field team support services in Southwest Asia, which was completed in 2012, reduced fleet management services due to the loss of the JPATS contract for the USAF and lower
volume for field maintenance and sustainment services for U.S. Army C-12 aircraft. These decreases were partially offset by increased volume for field maintenance and sustainment services for USAF training aircraft. Platform Systems sales decreased

59

Table of Contents

primarily due to lower volume for U.S. Navy maritime patrol aircraft and Joint Cargo Aircraft (JCA), as well as reduced deliveries of aircraft cabin assemblies, partially offset by higher volume
on USAF EC-130 and international head of state aircraft, and aircraft maintenance for the Canadian Department of National Defence. The increase in sales for ISR Systems was primarily due to $78 million of higher volume on ISR platforms for foreign
military customers and $50 million of small ISR aircraft sales to the DoD. These increases were partially offset by $96 million of lower volume primarily for small ISR aircraft systems due to the U.S. military drawdown from Afghanistan.

## ex_case_l3techno_aaer3844_b3_t2b_l3_2013_c12_pos (task2) - L3 Technologies, Inc.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: AAER ¶¶9–11 and 15–19. The original credits increased C-12 volume as an offset. The amended discussion lists lower C-12 volume. The order identifies $17.9 million of revenue linked to unissued invoices, which is distinct from the broader cumulative adjustments.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
P&LS net sales for the year ended December 31, 2013 decreased by $40 million, or 2%, compared to the year ended December 31, 2012 due to a sales decline for Logistics Solutions. Platform Solutions sales remained substantially the same as 2012. The decrease in Logistics Solutions was primarily due to the competitive loss of a task order for U.S. Army contract field team support services in Southwest Asia, which was completed in 2012, and reduced fleet management services due to the loss of the JPATS contract for the USAF. These decreases were partially offset by increased volume for field maintenance and sustainment services for USAF training aircraft and U.S. Army C-12 aircraft. For Platform Solutions, higher volume on USAF EC-130 and international head of state aircraft, and aircraft maintenance for the Canadian Department of National Defence was offset by lower volume for U.S. Navy maritime patrol aircraft and Joint Cargo Aircraft (JCA), as well as reduced deliveries of aircraft cabin assemblies.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_l3techno_aaer3844_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1056239/000119312514067312/d644229d10k.htm|Item 7. Management’s Discussion and Analysis of Financial Condition and Results of Operations] P&LS net sales for the year ended December 31, 2013 decreased by $40 million, or 2%, compared to the year ended
December 31, 2012 due to a sales decline for Logistics Solutions. Platform Solutions sales remained substantially the same as 2012. The decrease in Logistics Solutions was primarily due to the competitive loss of a task order for U.S. Army
contract field team support services in Southwest Asia, which was completed in 2012, and reduced fleet management services due to the loss of the JPATS contract for the USAF. These decreases were partially offset by increased volume for field
maintenance and sustainment services for USAF training aircraft and U.S. Army C-12 aircraft. For Platform Solutions, higher volume on USAF EC-130 and international head of state aircraft, and aircraft maintenance for the Canadian Department of
National Defence was offset by lower volume for U.S. Navy maritime patrol aircraft and Joint Cargo Aircraft (JCA), as well as reduced deliveries of aircraft cabin assemblies.

## ex_case_latchinc_aaer4604_b3_t2new_latch_revenue_ctrl (task2) - Latch, Inc.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Control filing 10-K, 2024-12-19. Use the matching restated Revenue and Cost of Revenue paragraphs. The restated FY2021 comparison distinguishes hardware deliveries that met recognition criteria, software and installation services.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Revenue increased by $14.6 million for the year ended December 31, 2021 compared to the year ended December 31, 2020, driven by a $8.7 million increase in hardware deliveries that met revenue recognition criteria, $4.0 million increase in software revenue and $1.9 million increase in installation services revenue. We experienced delays in unit deliveries in the first half of 2020 as a result of the impact of COVID-19 on the residential multifamily construction market, however as the construction market and economy began to improve, unit deliveries started increasing during the third quarter of 2020. The hardware revenue growth was also driven by 2021 product releases such as C2, Latch Intercom and third-party smart home devices. The software revenue growth reflects an increase in building software access provided to customers as a result of hardware units deployed in 2020 and 2021. Growth in installation services revenue reflects the launch of those offerings in the quarter ended June 30, 2021.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_latchinc_aaer4604_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1826000/000182600024000073/lat-20221231.htm|Item 7. Management’s Discussion and Analysis of Financial Condition and Results of Operations] Revenue increased by $14.6 million for the year ended December 31, 2021 compared to the year ended December 31, 2020, driven by a $8.7 million increase in hardware deliveries that met revenue recognition criteria, $4.0 million increase in software revenue and $1.9 million increase in installation services revenue. We experienced delays in unit deliveries in the first half of 2020 as a result of the impact of COVID-19 on the residential multifamily construction market, however as the construction market and economy began to improve, unit deliveries started increasing during the third quarter of 2020. The hardware revenue growth was also driven by 2021 product releases such as C2, Latch Intercom and third-party smart home devices. The software revenue growth reflects an increase in building software access provided to customers as a result of hardware units deployed in 2020 and 2021. Growth in installation services revenue reflects the launch of those offerings in the quarter ended June 30, 2021.

## ex_case_latchinc_aaer4604_b3_t2new_latch_revenue_pos (task2) - Latch, Inc.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Use the Revenue and Cost of Revenue paragraphs. AAER ¶¶8–10, 23–25 identify FY2021 revenue overstatement tied to channel-partner side agreements, collectability and transaction pricing. The order reports $13.747 million of FY2021 revenue overstatement.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Revenue increased $23.3 million driven by an $18.9 million increase in hardware and other related revenue and a $4.4 million increase in software revenue. We experienced delays in unit deliveries in the first half of 2020 as a result of the impact of COVID-19 on the residential multi-family construction market, but as the construction market and economy began to improve, hardware unit deliveries started increasing during the third quarter of 2020. The 132% hardware and other related revenue growth is also attributable to accelerated demand, including for new 2021 product releases such as C2, Latch Intercom and third-party smart home devices as well as our new professional services offerings. The software revenue growth of 117% reflects the continued growth in the home units install base as a result of the hardware units delivered in 2020 and 2021.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_latchinc_aaer4604_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1826000/000182600022000020/lat-20211231.htm|Item 7. Management’s Discussion and Analysis of Financial Condition and Results of Operations] Revenue increased $23.3 million driven by an $18.9 million increase in hardware and other related revenue and a $4.4 million increase in software revenue. We experienced delays in unit deliveries in the first half of 2020 as a result of the impact of COVID-19 on the residential multi-family construction market, but as the construction market and economy began to improve, hardware unit deliveries started increasing during the third quarter of 2020. The 132% hardware and other related revenue growth is also attributable to accelerated demand, including for new 2021 product releases such as C2, Latch Intercom and third-party smart home devices as well as our new professional services offerings. The software revenue growth of 117% reflects the continued growth in the home units install base as a result of the hardware units delivered in 2020 and 2021.

## ex_case_lordstow_aaer4490_b3_t2b_lordstown_2020_preorders_ctrl (task2) - Lordstown Motors Corp.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Control source: 10-K filed 2023-03-06 (report period end 2022-12-31). The FY2022 marketing arrangements fall outside the August 2020–February 2021 pre-order finding and the earlier warrant restatement. The filing describes the intermediaries and explicitly distinguishes their agreements from purchases.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
An important aspect of our sales and marketing strategy involves pursuing relationships with specialty upfitting and fleet management companies to incorporate the Endurance and future vehicles we may develop into their fleets or sales programs. As their main area of business, fleet management companies act as an intermediary facilitating the acquisition of new vehicles for the ultimate end user fleets. They provide a valuable distribution channel for us because of their extensive end user relationships and ability to offer attractive financing rates. We have several agreements in place with fleet management companies that establish a framework for co-marketing and sales. These agreements do not commit the counterparties to purchase vehicles. As we develop our sales and aftermarket service strategy, we are focusing on sales in regions where we have local resources. Furthermore, we consider a number of factors when seeking sales and allocating available new vehicles to customers. These factors include, among others, the customer’s fleet size, the area in which the vehicles will be operated, the possibility of a strategic long-term relationship and in-house maintenance capabilities. To date, we have received non-binding indications of interest or pre-orders for the Endurance from various parties and, as we evaluate the allocations of vehicles we may produce, there remains uncertainty as to whether we will seek to and to what degree we will be able to convert previously-reported nonbinding pre-orders and other indications of interest in our vehicle into binding orders and ultimately sales.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_lordstow_aaer4490_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1759546/000155837023002862/ride-20221231x10k.htm|ITEM 1: Business.] An important aspect of our sales and marketing strategy involves pursuing relationships with specialty upfitting and fleet management companies to incorporate the Endurance and future vehicles we may develop into their fleets or sales programs. As their main area of business, fleet management companies act as an intermediary facilitating the acquisition of new vehicles for the ultimate end user fleets. They provide a valuable distribution channel for us because of their extensive end user relationships and ability to offer attractive financing rates. We have several agreements in place with fleet management companies that establish a framework for co-marketing and sales. These agreements do not commit the counterparties to purchase vehicles. As we develop our sales and aftermarket service strategy, we are focusing on sales in regions where we have local resources. Furthermore, we consider a number of factors when seeking sales and allocating available new vehicles to customers. These factors include, among others, the customer’s fleet size, the area in which the vehicles will be operated, the possibility of a strategic long-term relationship and in-house maintenance capabilities. To date, we have received non-binding indications of interest or pre-orders for the Endurance from various parties and, as we evaluate the allocations of vehicles we may produce, there remains uncertainty as to whether we will seek to and to what degree we will be able to convert previously-reported nonbinding pre-orders and other indications of interest in our vehicle into binding orders and ultimately sales.

## ex_case_lordstow_aaer4490_b3_t2b_lordstown_2020_preorders_pos (task2) - Lordstown Motors Corp.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: AAER ¶¶15 and 19 identify the S-1's 44,000 claim and explain that the purported fleet demand included intermediaries and parties without capacity. The prospectus discloses nonbinding terms and the SEC's counterparty finding requires the underlying records.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
As of the date of this prospectus, we have received pre-orders primarily from fleet operators to purchase over 44,000 Endurance vehicles. These pre-orders are not binding and did not require any deposit, so there can be no assurance that we will successfully convert them into binding orders or sales. It is possible that a significant number of customers who submitted pre-orders may cancel or delay their pre-orders. However, if we were able to convert these pre-orders into binding orders, they would represent sufficient demand to cover production into 2023 based on management’s planned production timeline.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_lordstow_aaer4490_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1759546/000110465920124501/tm2035569-1_s1.htm|] As of the date of this prospectus, we have received pre-orders primarily from fleet operators to purchase over 44,000 Endurance vehicles. These pre-orders are not binding and did not require any deposit, so there can be no assurance that we will successfully convert them into binding orders or sales. It is possible that a significant number of customers who submitted pre-orders may cancel or delay their pre-orders. However, if we were able to convert these pre-orders into binding orders, they would represent sufficient demand to cover production into 2023 based on management’s planned production timeline.

## ex_case_marvellt_aaer4076_b3_t2new_marvell_pull_ins_ctrl (task2) - Marvell Technology Group Ltd.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Control filing 10-K, 2016-07-21. The FY2016 10-K discussion compares quarterly pull-in shares within FY2015 and identifies Q4 FY2015 as a 3% quarter. The source describes legitimate revenue recognized on delivery, with omitted trend disclosure.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
From time to time, our customers agreed to take shipments in an earlier fiscal quarter than the fiscal quarter they originally requested delivery. When such agreement would not have occurred but for the request made by Marvell, we refer to such transactions internally as “pull-ins.” Pull-in sales increased compared to historical levels beginning in the fourth quarter of fiscal 2015 and returned to historical levels in the third quarter of fiscal 2016. Net revenue in fiscal 2016 related to pull-in sales for shipments taken early by our customers were approximately 9% and 11% of net revenue in the first and second quarters of fiscal 2016, respectively, and declined to less than 1% of net revenue in both the third and fourth quarters of fiscal 2016. This compares to net revenue in fiscal 2015 related to pull-in sales for shipments taken early by our customers, which were less than 1% in each of the first and second quarters of fiscal 2015, 1% in the third quarter of fiscal 2015 and increased to 3% in the fourth quarter of fiscal 2015. Customer concessions related to these pull-in transactions, if any, were 44 Table of Contents recorded in the same period in which the revenue was recognized. Beginning in fiscal 2017, our policy is not to engage in pull-in transactions and we therefore do not expect them to have any meaningful impact on our net revenue in future periods.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_marvellt_aaer4076_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1058057/000119312516653778/d164959d10k.htm|Item 7. | Management’s Discussion and Analysis of Financial Condition and Results of Operations] From time to time, our customers agreed
to take shipments in an earlier fiscal quarter than the fiscal quarter they originally requested delivery. When such agreement would not have occurred but for the request made by Marvell, we refer to such transactions internally as
“pull-ins.” Pull-in sales increased compared to historical levels beginning in the fourth quarter of fiscal 2015 and returned to historical levels in the third quarter of fiscal 2016. Net revenue in fiscal 2016 related to pull-in sales for
shipments taken early by our customers were approximately 9% and 11% of net revenue in the first and second quarters of fiscal 2016, respectively, and declined to less than 1% of net revenue in both the third and fourth quarters of fiscal 2016. This
compares to net revenue in fiscal 2015 related to pull-in sales for shipments taken early by our customers, which were less than 1% in each of the first and second quarters of fiscal 2015, 1% in the third quarter of fiscal 2015 and increased to 3%
in the fourth quarter of fiscal 2015. Customer concessions related to these pull-in transactions, if any, were

44

Table of Contents

recorded in the same period in which the revenue was recognized. Beginning in fiscal 2017, our policy is not to engage in pull-in transactions and we therefore do not expect them to have any
meaningful impact on our net revenue in future periods.

## ex_case_marvellt_aaer4076_b3_t2new_marvell_pull_ins_pos (task2) - Marvell Technology Group Ltd.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: AAER ¶¶12–14 and 38–40 describe $24 million in Q4 FY2015 sales pulled in from subsequent quarters and the MD&A omission. The fiscal-year passage discusses the same revenue trajectory and its attributed drivers.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
In fiscal 2015, we experienced growth in net revenue for the second consecutive year. Net revenue in fiscal 2015 reached a record high of $3.7 billion and was 9% higher than net revenue of $3.4 billion in fiscal 2014. The growth was led by a 28% increase in revenue from products for the mobile and wireless end markets, particularly in the first half of fiscal 2015, together with stable year over year growth in the storage market. Moreover, our operating income in fiscal 2015 accelerated more rapidly than revenue as we were able to effectively control our operating expenses. Going into fiscal 2016, we expect revenue growth to be driven by areas such as mobile handsets, tablets, connectivity and smart home devices along with a continued focus on operational execution.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_marvellt_aaer4076_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1058057/000119312515107187/d849642d10k.htm|Item 7. | Management’s Discussion and Analysis of Financial Condition and Results of Operations] In fiscal
2015, we experienced growth in net revenue for the second consecutive year. Net revenue in fiscal 2015 reached a record high of $3.7 billion and was 9% higher than net revenue of $3.4 billion in fiscal 2014. The growth was led by a 28% increase in
revenue from products for the mobile and wireless end markets, particularly in the first half of fiscal 2015, together with stable year over year growth in the storage market. Moreover, our operating income in fiscal 2015 accelerated more rapidly
than revenue as we were able to effectively control our operating expenses. Going into fiscal 2016, we expect revenue growth to be driven by areas such as mobile handsets, tablets, connectivity and smart home devices along with a continued focus on
operational execution.

## ex_case_maxwellt_aaer3932_b3_t2b_maxwell_2012_q3_receivables_ctrl (task2) - Maxwell Technologies, Inc.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Control source: 10-K filed 2013-08-01 (report period end 2012-12-31). The FY2012 10-K MD&A corrects the exact nine months and breaks out the affected Q3. Item 7 also explains the reallocation of related receivables to the periods in which recognition was appropriate.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
For the nine months ended September 30, 2012, the restatement adjustments decreased revenue by $9.2 million, from $124.0 million as previously reported, to $114.8 million, and decreased gross profit by $3.7 million, from $51.5 million as 33 Table of Contents previously reported to $47.8 million. As a result of the restatement adjustments, for the nine months ended September 30, 2012, net income decreased by $4.3 million, from $8.6 million as previously reported, to $4.3 million, and diluted net income per share decreased by $0.15, from $0.30 as previously reported, to $0.15.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_maxwellt_aaer3932_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/319815/000031981513000053/mxwl1231201210k.htm|Item 7. | Management’s Discussion and Analysis of Financial Condition and Results of Operations] For the nine months ended September 30, 2012, the restatement adjustments decreased revenue by $9.2 million, from $124.0 million as previously reported, to $114.8 million, and decreased gross profit by $3.7 million, from $51.5 million as

33

Table of Contents

previously reported to $47.8 million. As a result of the restatement adjustments, for the nine months ended September 30, 2012, net income decreased by $4.3 million, from $8.6 million as previously reported, to $4.3 million, and diluted net income per share decreased by $0.15, from $0.30 as previously reported, to $0.15.

## ex_case_maxwellt_aaer3932_b3_t2b_maxwell_2012_q3_receivables_pos (task2) - Maxwell Technologies, Inc.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: AAER ¶¶44–48 and 53 describe the quarter-end distributor shipments, extended terms and restatement. The FY2012 10-K reports total revenue adjustments of $9.2 million for nine months and $1.2 million for Q3. The SEC order refers to October 25 for this filing, while EDGAR records the original 10-Q filing date as October 30. The cash-flow narrative exposes collection and period-end pressures while the individual side agreements remain external.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Net cash used in operating activities was $11.6 million for the nine months ended September 30, 2012. This usage of cash related primarily to an increase in accounts receivable of $16.7 million and a decrease in accounts payable and accrued liabilities and other long-term liabilities of $6.0 million. The increase in accounts receivable was due to significant sales in the last month of the quarter, as well as slow payment from several customers. The decrease in accounts payable and accrued liabilities and other long-term liabilities was primarily due to $5.1 million in settlement payments to the SEC and DOJ in the first quarter of 2012 related to the Foreign Corrupt Practices Act matter. Net cash used in operating activities was $6.8 million for the nine months ended September 30, 2011, which related primarily to increases in accounts receivable and inventories associated with growth in our business, and settlement payments of $6.7 million related to the Foreign Corrupt Practices Act matter, offset by an increase in accounts payable and accrued liabilities primarily associated with the increase in inventories.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_maxwellt_aaer3932_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/319815/000119312512441503/d398744d10q.htm|Item 2. | Management’s Discussion and Analysis of Financial Condition and Results of Operations] Net cash used in operating activities was $11.6 million for the nine months ended September 30, 2012.
This usage of cash related primarily to an increase in accounts receivable of $16.7 million and a decrease in accounts payable and accrued liabilities and other long-term liabilities of $6.0 million. The increase in accounts receivable was due to
significant sales in the last month of the quarter, as well as slow payment from several customers. The decrease in accounts payable and accrued liabilities and other long-term liabilities was primarily due to $5.1 million in settlement payments to
the SEC and DOJ in the first quarter of 2012 related to the Foreign Corrupt Practices Act matter. Net cash used in operating activities was $6.8 million for the nine months ended September 30, 2011, which related primarily to increases in accounts
receivable and inventories associated with growth in our business, and settlement payments of $6.7 million related to the Foreign Corrupt Practices Act matter, offset by an increase in accounts payable and accrued liabilities primarily associated
with the increase in inventories.

## ex_case_ocwenfin_aaer3733_b3_t2b_ocwen_2013_hlss_ctrl (task2) - Ocwen Financial Corp.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Control source: 10-K/A filed 2014-08-18 (report period end 2013-12-31). The amended discussion revises 2013 interest expense from $245.8 million to $228.6 million and retains the description of fee allocation.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Interest expense related to the financing liabilities that we recognized in connection with the HLSS Transactions increased to $228.6 million for 2013 from $54.7 million in 2012. The average balance of the HLSS financing liabilities increased to $513.7million in 2013 from $92.0 million in 2012. As discussed in the following paragraphs, interest expense on the portion of the sales proceeds accounted for as a financing is greater than the interest on the match funded liabilities that were assumed by HLSS or repaid.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_ocwenfin_aaer3733_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/873860/000087386014000014/a2013123110ka.htm|ITEM 7. | MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS] Interest expense related to the financing liabilities that we recognized in connection with the HLSS Transactions increased to $228.6 million for 2013 from $54.7 million in 2012. The average balance of the HLSS financing liabilities increased to $513.7million in 2013 from $92.0 million in 2012. As discussed in the following paragraphs, interest expense on the portion of the sales proceeds accounted for as a financing is greater than the interest on the match funded liabilities that were assumed by HLSS or repaid.

## ex_case_ocwenfin_aaer3733_b3_t2b_ocwen_2013_hlss_pos (task2) - Ocwen Financial Corp.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: AAER ¶¶40–43 link the material HLSS valuation error to misstated 2013 results. FY2013 net income was adjusted upward $11.356 million for that error. The affected narrative reports misstated interest on the liability and largely retains its explanation of fee mechanics.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Interest expense related to the financing liabilities that we recognized in connection with the HLSS Transactions increased to $245.8 million for 2013 from $54.7 million in 2012. The average balance of the HLSS financing liabilities increased to $512.9 million in 2013 from $92.0 million in 2012. As discussed in the following paragraphs, interest expense on the portion of the sales proceeds accounted for as a financing is greater than the interest on the match funded liabilities that were assumed by HLSS or repaid.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_ocwenfin_aaer3733_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/873860/000144530514000799/a2013123110k.htm|ITEM 7. | MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS] Interest expense related to the financing liabilities that we recognized in connection with the HLSS Transactions increased to $245.8 million for 2013 from $54.7 million in 2012. The average balance of the HLSS financing liabilities increased to $512.9 million in 2013 from $92.0 million in 2012. As discussed in the following paragraphs, interest expense on the portion of the sales proceeds accounted for as a financing is greater than the interest on the match funded liabilities that were assumed by HLSS or repaid.

## ex_case_overseas_aaer3855_b3_t2a_osg_fy2011_ctrl (task2) - Overseas Shipholding Group, Inc.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Corrected narrative: states 2011 was an income tax PROVISION and ties the amounts to 'certain implications of the co-obligor borrowings and intercompany balances', the previously omitted driver. About the same length as the positive.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
INCOME TAX BENEFIT The income tax benefits for 2012 and 2010 and the income tax provision for 2011 are substantially based on the pre-tax results of the Company’s U.S. operations and certain implications of the co-obligor borrowings and intercompany balances. Significant judgment is required in determining the provision for income taxes. In the ordinary course of business, there are many transactions and calculations where the ultimate tax determination is uncertain. OSG is regularly under audit by tax authorities and tax years ended 2003 through 2011 are currently being audited by the Internal Revenue Service. Although management believes that its tax estimates are reasonable, the final determination of tax audits could be materially different from the historical income tax provisions, reserves for uncertain tax positions and accruals. The results of an audit could, therefore, have a material effect on the Company’s financial statements in the period or periods in which that determination is made.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_overseas_aaer3855_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/75208/000114420413047751/v346450_10k.htm|ITEM 7. MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL] INCOME TAX BENEFIT

The income tax benefits for 2012 and 2010 and the income tax provision for 2011 are substantially based
on the pre-tax results of the Company’s U.S. operations and certain implications of the co-obligor borrowings and intercompany
balances.

Significant judgment is required in determining the provision
for income taxes. In the ordinary course of business, there are many transactions and calculations where the ultimate tax determination
is uncertain. OSG is regularly under audit by tax authorities and tax years ended 2003 through 2011 are currently being audited
by the Internal Revenue Service. Although management believes that its tax estimates are reasonable, the final determination of
tax audits could be materially different from the historical income tax provisions, reserves for uncertain tax positions and accruals.
The results of an audit could, therefore, have a material effect on the Company’s financial statements in the period or
periods in which that determination is made.

## ex_case_overseas_aaer3855_b3_t2a_osg_fy2011_pos (task2) - Overseas Shipholding Group, Inc.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Original FY2011 tax narrative describes a 2011 tax benefit from reversal of deferred tax liabilities and says the benefit reflects 'the pre-tax results of the Company's U.S. operations'; the FY2012 10-K restates 2011 to an income tax provision of $1,986K (EBITDA table, as restated). Passage does not mention the joint-and-several credit-agreement exposure.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
INCOME TAX PROVISION/(BENEFIT) The income tax benefits for 2011, 2010 and 2009 are substantially based on the pre-tax results of the Company’s U.S. operations, adjusted to include non shipping income of the Company’s foreign subsidiaries. The tax benefit for 2011 primarily reflects the net reversal of previously established deferred tax liabilities aggregating approximately $5,300 and minor amounts related to foreign and state taxes. The tax benefit for 2010 also primarily reflected the net reversal of previously established deferred tax liabilities aggregating approximately $10,100 and also included the impact of adjusting prior year differences (between financial statement treatment and tax accounting for certain items), which were estimated as of year-end 2009, to actual based on tax returns as filed.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_overseas_aaer3855_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/75208/000114420412011875/v303067_10k.htm|ITEM 7. MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL] INCOME TAX PROVISION/(BENEFIT)

The income tax benefits for 2011, 2010 and 2009 are substantially
based on the pre-tax results of the Company’s U.S. operations, adjusted to include non shipping income of the Company’s
foreign subsidiaries.

The tax benefit for 2011 primarily reflects the net reversal of
previously established deferred tax liabilities aggregating approximately $5,300 and minor amounts related to foreign and state
taxes.

The tax benefit for 2010 also primarily reflected the net reversal
of previously established deferred tax liabilities aggregating approximately $10,100 and also included the impact of adjusting
prior year differences (between financial statement treatment and tax accounting for certain items), which were estimated as of
year-end 2009, to actual based on tax returns as filed.

## ex_case_pareteum_aaer4247_b3_t2b_pareteum_2018_revenue_ctrl (task2) - PARETEUM Corp
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Control source: 10-K/A filed 2020-12-14 (report period end 2018-12-31). The FY2018 restatement narrative explains the control-transfer and activation-fee errors and quantifies the corrections. The amended Item 7 uses the same FY2017 baseline with 50% restated growth.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
A. For the year ended December 31, 2018, the Company determined that it incorrectly recognized revenue prior to customers obtaining control of certain products or customer acceptance requirement provisions in contracts, due to an ineffective review of information provided by the sales and procurement teams. As a result, customers had not obtained control of the products in accordance with ASC 606-10-25-30. The primary net effect of the corrections of these errors on the Consolidated Statement of Comprehensive Loss resulted in reductions in total Revenues, Cost of revenues (excluding depreciation and amortization) and General and administrative expenses of $11,970,649, $255,364 and $1,001,493, respectively. Additionally, the Company determined that its accounting for activation fees under ASC 606 was incorrect. The Company had recognized the revenue upfront for activation fees versus being deferred and recognized over the life of the customer. The effect of the correction of this error was a reduction in Revenue on the Consolidated Statement of Comprehensive Loss and a corresponding increase in Net billings in excess of revenue on the Consolidated Balance Sheet of $197,223.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_pareteum_aaer4247_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1084384/000110465920135062/tm2037834d1_10ka.htm|] A.
For the year ended December 31, 2018, the Company determined that it incorrectly recognized revenue prior to customers obtaining
control of certain products or customer acceptance requirement provisions in contracts, due to an ineffective review of information
provided by the sales and procurement teams. As a result, customers had not obtained control of the products in accordance with
ASC 606-10-25-30. The primary net effect of the corrections of these errors on the Consolidated Statement of Comprehensive Loss
resulted in reductions in total Revenues, Cost of revenues (excluding depreciation and amortization) and General and administrative
expenses of $11,970,649, $255,364 and $1,001,493, respectively. Additionally, the Company determined that its accounting for activation
fees under ASC 606 was incorrect. The Company had recognized the revenue upfront for activation fees versus being deferred and
recognized over the life of the customer. The effect of the correction of this error was a reduction in Revenue on the Consolidated
Statement of Comprehensive Loss and a corresponding increase in Net billings in excess of revenue on the Consolidated Balance
Sheet of $197,223.

## ex_case_pareteum_aaer4247_b3_t2b_pareteum_2018_revenue_pos (task2) - PARETEUM Corp
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: AAER ¶¶10–11 and 29. The SEC found revenue booked on nonbinding orders before shipment. The FY2018 filing and its amendment show a decline from $32,435,736 to $20,257,605, which yields the recorded impact. The visible framing gives a reason to interrogate the claimed organic driver and billing conversion.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Revenue for the year ended December 31, 2018 was $32,435,736, an increase of 18,888,229 or 139%, compared to $13,547,507 for the year ended December 31, 2017. This increase was mainly due to the Company’s focus on growing the mobile bundled services portion of the business which accounted for $11,380,870 of revenue for the full year of 2018, which is 35% of the total revenue for the year. Additionally, the Q4-2018 revenues from our newly acquired subsidiary Artilium contributed $5,171,680 of revenues.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_pareteum_aaer4247_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1084384/000114420419014694/tv515953_10k.htm|Item 7. Management’s Discussion and Analysis] Revenue for the year ended December 31,
2018 was $32,435,736, an increase of 18,888,229 or 139%, compared to $13,547,507 for the year ended December 31, 2017. This increase
was mainly due to the Company’s focus on growing the mobile bundled services portion of the business which accounted for
$11,380,870 of revenue for the full year of 2018, which is 35% of the total revenue for the year. Additionally, the Q4-2018 revenues
from our newly acquired subsidiary Artilium contributed $5,171,680 of revenues.

## ex_case_parknati_aaer3804_b3_t2b_park_2010_vision_reserve_ctrl (task2) - Park National Corporation
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Control source: 10-K/A filed 2012-02-28 (report period end 2010-12-31). The original MD&A was incorporated into the 2010 10-K from Exhibit 13. The amended Item 7 raises the Vision Bank provision from $39.2 million to $61.4 million while the linked restatement note explains the guarantor and collateral errors.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
The provision for loan losses was $87.1 million in 2010, $68.8 million in 2009 and $70.5 million in 2008. Net loan charge-offs were $60.2 million in 2010, $52.2 million in 2009 and $57.5 million in 2008. The ratio of net loan charge-offs to average loans was 1.30% in 2010, 1.14% in 2009 and 1.32% in 2008. The loan loss provision for Vision Bank was $61.4 million in 2010, $44.4 million in 2009 and $47.0 million in 2008. Net loan charge-offs for Vision Bank were $36.6 million in 2010, $28.9 million in 2009 and $38.5 million in 2008. Vision Bank’s ratio of net loan charge-offs to average loans was 5.48% in 2010, 4.18% in 2009 and 5.69% in 2008. Park’s Ohio-based subsidiaries had a combined loan loss provision of $25.7 million in 2010, $24.4 million in 2009 and $23.5 million in 2008. Net loan charge-offs for Park’s Ohio-based subsidiaries were $23.6 million in 2010, $23.3 million in 2009 and $19.0 million in 2008. The net loan charge-off ratio for Park’s Ohio-based subsidiaries was 0.60% for both 2010 and 2009 and 0.52% for 2008.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_parknati_aaer3804_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/805676/000114420412011556/v301515_10ka.htm|ITEM 7. | MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS.] The provision
for loan losses was $87.1 million in 2010, $68.8 million in 2009 and $70.5 million in 2008. Net loan charge-offs were $60.2 million
in 2010, $52.2 million in 2009 and $57.5 million in 2008. The ratio of net loan charge-offs to average loans was 1.30% in 2010,
1.14% in 2009 and 1.32% in 2008.

The loan loss
provision for Vision Bank was $61.4 million in 2010, $44.4 million in 2009 and $47.0 million in 2008. Net loan charge-offs for
Vision Bank were $36.6 million in 2010, $28.9 million in 2009 and $38.5 million in 2008. Vision Bank’s ratio of net loan
charge-offs to average loans was 5.48% in 2010, 4.18% in 2009 and 5.69% in 2008.

Park’s
Ohio-based subsidiaries had a combined loan loss provision of $25.7 million in 2010, $24.4 million in 2009 and $23.5 million in
2008. Net loan charge-offs for Park’s Ohio-based subsidiaries were $23.6 million in 2010, $23.3 million in 2009 and $19.0
million in 2008. The net loan charge-off ratio for Park’s Ohio-based subsidiaries was 0.60% for both 2010 and 2009 and 0.52%
for 2008.

## ex_case_parknati_aaer3804_b3_t2b_park_2010_vision_reserve_pos (task2) - Park National Corporation
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: AAER ¶¶6–14 describe understatement of the allowance for impaired Vision Bank loans. ¶14 reports $22.2 million of additional FY2010 impairment. The cost and charge-off figures give a visible warning while the reliance on litigated guarantor cash flows remains external.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
The provision for loan losses was $64.9 million in 2010, $68.8 million in 2009 and $70.5 million in 2008. Net loan charge-offs were $60.2 million in 2010, $52.2 million in 2009 and $57.5 million in 2008. The ratio of net loan charge-offs to average loans was 1.30% in 2010, 1.14% in 2009 and 1.32% in 2008. The loan loss provision for Vision Bank was $39.2 million in 2010, $44.4 million in 2009 and $47.0 million in 2008. Net loan charge-offs for Vision Bank were $36.6 million in 2010, $28.9 million in 2009 and $38.5 million in 2008. Vision Bank’s ratio of net loan charge-offs to average loans was 5.48% in 2010, 4.18% in 2009 and 5.69% in 2008. Park’s Ohio-based subsidiaries had a combined loan loss provision of $25.7 million in 2010, $24.4 million in 2009 and $23.5 million in 2008. Net loan charge-offs for Park’s Ohio-based subsidiaries were $23.6 million in 2010, $23.3 million in 2009 and $19.0 million in 2008. The net loan charge-off ratio for Park’s Ohio-based subsidiaries was 0.60% for both 2010 and 2009 and 0.52% for 2008.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_parknati_aaer3804_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/805676/000114420411011555/v211720_ex13.htm|] The provision for loan losses was $64.9 million in 2010, $68.8 million in 2009 and $70.5 million in 2008. Net loan charge-offs were $60.2 million in 2010, $52.2 million in 2009 and $57.5 million in 2008. The ratio of net loan charge-offs to average loans was 1.30% in 2010, 1.14% in 2009 and 1.32% in 2008.

The loan loss provision for Vision Bank was $39.2 million in 2010, $44.4 million in 2009 and $47.0 million in 2008. Net loan charge-offs for Vision Bank were $36.6 million in 2010, $28.9 million in 2009 and $38.5 million in 2008. Vision Bank’s ratio of net loan charge-offs to average loans was 5.48% in 2010, 4.18% in 2009 and 5.69% in 2008.

Park’s Ohio-based subsidiaries had a combined loan loss provision of $25.7 million in 2010, $24.4 million in 2009 and $23.5 million in 2008. Net loan charge-offs for Park’s Ohio-based subsidiaries were $23.6 million in 2010, $23.3 million in 2009 and $19.0 million in 2008. The net loan charge-off ratio for Park’s Ohio-based subsidiaries was 0.60% for both 2010 and 2009 and 0.52% for 2008.

## ex_case_saexplor_aaer4402_b3_t2b_saexploration_2018_receivable_ctrl (task2) - SAExploration Holdings, Inc.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Control source: 10-K/A filed 2020-02-07 (report period end 2018-12-31). The amended FY2018 risk narrative substitutes the consolidated $13.2 million net tax credit asset associated with ASV and discusses the state appropriation risk. The Explanatory Note describes the consolidation and elimination.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
As of December 31, 2018, we have a $13.2 million tax credits receivable, net balance related to the tax credits earned by ASV. Following our sale of seismic data and related assets in January 2020, the balance of this receivable has been reduced to $2.7 million. We have classified this receivable as long–term because of the length of time we expect it will take to collect on it. Falling oil and natural gas prices have substantially reduced Alaska’s revenue from production taxes and other petroleum sources, resulting in appropriations to the oil and gas tax credit fund for purchase of tax credit certificates in the last several fiscal years at or below the amounts indicated by a statutory formula rather than amounts needed to pay for all the tax credit certificates in the queue for purchase. The Alaska budget that passed in 2019 for fiscal year 2020, which started July 1, 2019, had no appropriation to the oil and gas tax credit fund, but did include an appropriation of an estimated $700 million for purchases of tax credit certificates through the bond program described below. According to statements made by DOR officials, that amount would be enough to pay for the outstanding tax credit certificates awaiting purchase by the State of Alaska.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_saexplor_aaer4402_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1514732/000156459020003869/saex-10ka_20181231.htm|ITEM 1A. RISK FACTORS] As of December 31, 2018, we have a $13.2 million tax credits receivable, net balance related to the tax credits earned by ASV. Following our sale of seismic data and related assets in January 2020, the balance of this receivable has been reduced to $2.7 million. We have classified this receivable as long–term because of the length of time we expect it will take to collect on it.

Falling oil and natural gas prices have substantially reduced Alaska’s revenue from production taxes and other petroleum sources, resulting in appropriations to the oil and gas tax credit fund for purchase of tax credit certificates in the last several fiscal years at or below the amounts indicated by a statutory formula rather than amounts needed to pay for all the tax credit certificates in the queue for purchase. The Alaska budget that passed in 2019 for fiscal year 2020, which started July 1, 2019, had no appropriation to the oil and gas tax credit fund, but did include an appropriation of an estimated $700 million for purchases of tax credit certificates through the bond program described below. According to statements made by DOR officials, that amount would be enough to pay for the outstanding tax credit certificates awaiting purchase by the State of Alaska.

## ex_case_saexplor_aaer4402_b3_t2b_saexploration_2018_receivable_pos (task2) - SAExploration Holdings, Inc.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: AAER-4402 summarizes the amended complaint and consent judgment. The complaint alleges the purported independent Alaska customer could not pay and was controlled by the executives. The FY2018 10-K/A Explanatory Note identifies it as ASV and eliminates the intercompany receivable. The passage provides a collectability signal and omits related-party control.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
As of December 31, 2018, we have a $52.8 million accounts receivable, net of allowance for doubtful accounts of $19.0 million, from one customer. This is our single largest accounts receivable, constitutes the majority of our outstanding accounts receivable and is the largest single asset on our consolidated balance sheet as of December 31, 2018. We have classified this receivable as long–term because of the length of time we expect it will take to collect on it. In 2018, our customer was successful in licensing and selling the seismic data and we received $3.6 million; however, at this time, we believe that it is unlikely that the customer will be able to fully satisfy the receivable directly. Our customer had historically relied on the monetization of Tax Credits, which monetization was accomplished by receipt of payments from Alaska or from third party financing sources. However, falling oil and natural gas prices have substantially reduced Alaska’s revenue from production taxes resulting in Alaska paying only statutorily established minimum amount of appropriations for Tax Credit certificates in the last several fiscal years rather than the amount to pay all the prior year’s Tax Credit certificates. In an effort to satisfy the accounts receivable, our customer originally assigned to us $89.0 million of Tax Credit certificates and applications. As of December 31, 2018, we have monetized approximately $17.6 million of Tax Credit certificates and have an estimated $62.3 million of Tax Credit certificates and applications remaining for future monetization, net of actual and estimated audit adjustments related to issued and anticipated Tax Credit certificates.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_saexplor_aaer4402_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1514732/000156459019009158/saex-10k_20181231.htm|ITEM 1A. RISK FACTORS] As of December 31, 2018, we have a $52.8 million accounts receivable, net of allowance for doubtful accounts of $19.0 million, from one customer. This is our single largest accounts receivable, constitutes the majority of our outstanding accounts receivable and is the largest single asset on our consolidated balance sheet as of December 31, 2018. We have classified this receivable as long–term because of the length of time we expect it will take to collect on it.

In 2018, our customer was successful in licensing and selling the seismic data and we received $3.6 million; however, at this time, we believe that it is unlikely that the customer will be able to fully satisfy the receivable directly. Our customer had historically relied on the monetization of Tax Credits, which monetization was accomplished by receipt of payments from Alaska or from third party financing sources. However, falling oil and natural gas prices have substantially reduced Alaska’s revenue from production taxes resulting in Alaska paying only statutorily established minimum amount of appropriations for Tax Credit certificates in the last several fiscal years rather than the amount to pay all the prior year’s Tax Credit certificates. In an effort to satisfy the accounts receivable, our customer originally assigned to us $89.0 million of Tax Credit certificates and applications. As of December 31, 2018, we have monetized approximately $17.6 million of Tax Credit certificates and have an estimated $62.3 million of Tax Credit certificates and applications remaining for future monetization, net of actual and estimated audit adjustments related to issued and anticipated Tax Credit certificates.

## ex_case_sequenti_aaer4277_b3_t2b_sequential_2017_q3_goodwill_ctrl (task2) - Sequential Brands Group, Inc.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Control source: 10-K filed 2016-03-14 (report period end 2015-12-31). The FY2015 goodwill test and referenced historical periods predate the alleged Q4 2016 through Q3 2017 conduct. The 2017 year-end charge does not supply a same-quarter correction.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
In the first step, the Company will compare the estimated fair value of the reporting unit with its carrying value. As of December 31, 2015 and 2014, the Company has determined that it has a single reporting unit. As such, the Company considers its market capitalization (calculated as total common shares outstanding multiplied by the common equity price per share, as adjusted for a control premium factor) to represent its estimated fair value. If the estimated fair value of the reporting unit exceeds its carrying amount, no further analysis is needed. If, however, the estimated fair value of the reporting unit is less than its carrying amount, the Company will proceed to the second step and calculate the implied fair value of the reporting unit goodwill to determine whether any impairment is required. The implied fair value of the reporting unit goodwill is calculated by allocating the estimated fair value of the reporting unit to all of the unit’s assets and liabilities as if the unit had been acquired in a business combination. If the carrying value of the reporting unit’s goodwill exceeds the implied fair value of the goodwill, an impairment loss is recognized in the amount of that excess. The Company has not recorded a goodwill impairment charge for each of the fiscal years ended December 31, 2015, 2014 or 2013.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_sequenti_aaer4277_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1648428/000114420416087905/v433385_10k.htm|Item 15. | Exhibits, Financial Statement Schedules] In the first step, the Company will compare the estimated fair value of the reporting unit with its carrying
value. As of December 31, 2015 and 2014, the Company has determined that it has a single reporting unit. As such, the
Company considers its market capitalization (calculated as total common shares outstanding multiplied by the common equity price
per share, as adjusted for a control premium factor) to represent its estimated fair value. If the estimated fair value of
the reporting unit exceeds its carrying amount, no further analysis is needed. If, however, the estimated fair value of the reporting
unit is less than its carrying amount, the Company will proceed to the second step and calculate the implied fair value of the
reporting unit goodwill to determine whether any impairment is required. The implied fair value of the reporting unit goodwill
is calculated by allocating the estimated fair value of the reporting unit to all of the unit’s assets and liabilities as
if the unit had been acquired in a business combination. If the carrying value of the reporting unit’s goodwill exceeds the
implied fair value of the goodwill, an impairment loss is recognized in the amount of that excess. The Company has not recorded
a goodwill impairment charge for each of the fiscal years ended December 31, 2015, 2014 or 2013.

## ex_case_sequenti_aaer4277_b3_t2b_sequential_2017_q3_goodwill_pos (task2) - Sequential Brands Group, Inc.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: AAER-4277 reports the consent judgment. The SEC complaint ¶¶114–124 quotes the exact Q3 disclosure and alleges that a switch from market capitalization to discounted cash flows concealed a $300 million valuation gap. It alleges a $100 million reconciling item was omitted and the tax benefit was described inaccurately. https://www.sec.gov/files/litigation/complaints/2020/comp24981.pdf
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
During the quarter ended September 30, 2017, as a result of its qualitative assessment of the likelihood of goodwill impairment, the Company identified potential impairment indicators and determined that a quantitative assessment was necessary. Fair value for the quantitative assessment was determined under an income approach using estimates of discounted future cash flows (the “DCF Method”). The DCF Method relies on assumptions such as the Company’s projected future earnings and appropriate discount rates. The Company corroborated the results of the DCF Method by reconciling to within a reasonable range of its market capitalization (calculated as total common shares outstanding multiplied by the common equity price per share, as adjusted for a control premium factor). Reconciling items identified included the benefit of the Company’s fully reserved tax assets for which the market capitalization may not be giving full value. Based on the results of the quantitative assessment, the Company determined goodwill was not impaired for the period ended September 30, 2017.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_sequenti_aaer4277_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1648428/000114420417057893/sqbg-20170930x10q.htm|Item 1. Financial Statements] During the quarter ended September 30, 2017, as a result of its qualitative assessment of the likelihood of goodwill impairment, the Company identified potential impairment indicators and determined that a quantitative assessment was necessary. Fair value for the quantitative assessment was determined under an income approach using estimates of discounted future cash flows (the “DCF Method”). The DCF Method relies on assumptions such as the Company’s projected future earnings and appropriate discount rates. The Company corroborated the results of the DCF Method by reconciling to within a reasonable range of its market capitalization (calculated as total common shares outstanding multiplied by the common equity price per share, as adjusted for a control premium factor). Reconciling items identified included the benefit of the Company’s fully reserved tax assets for which the market capitalization may not be giving full value. Based on the results of the quantitative assessment, the Company determined goodwill was not impaired for the period ended September 30, 2017.

## ex_case_stonemor_aaer4107_b3_t2b_stonemor_2016_h1_cash_ctrl (task2) - Stonemor Partners L.P.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Control source: 10-Q filed 2012-08-07 (report period end 2012-06-30). The six months ended June 2012 and their June 2011 comparison precede the restated 2013–2016 periods and the 2015–2016 MD&A omissions. The FY2016 restatement discusses the annual billings and distribution issues, without a like-for-like six-month corrective narrative.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Cash flows provided by operating activities were $14.2 million during the six months ended June 30, 2012, an increase of $17.3 million compared to cash flows used in operating activities of $3.1 million during the same period last year. The increase is primarily due to a decrease in cash used for payables of $7.9 million, a decrease of cash inflows into the merchandise trusts of $9.3 million, a decrease in interest paid of $0.5 million and a decrease in acquisition related costs of $0.8 million, combined with increased cash flows of $2.1 million from our accounts receivable and the use of $3.5 million more in cash to satisfy merchandise liabilities.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_stonemor_aaer4107_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1286131/000119312512339959/d357899d10q.htm|Item 2. | Management’s Discussion and Analysis of Financial Condition and Results of Operations] Cash flows provided by operating activities were $14.2 million during the six months ended June 30, 2012, an increase of $17.3 million compared to cash flows used in operating activities of $3.1
million during the same period last year. The increase is primarily due to a decrease in cash used for payables of $7.9 million, a decrease of cash inflows into the merchandise trusts of $9.3 million, a decrease in interest paid of $0.5 million and
a decrease in acquisition related costs of $0.8 million, combined with increased cash flows of $2.1 million from our accounts receivable and the use of $3.5 million more in cash to satisfy merchandise liabilities.

## ex_case_stonemor_aaer4107_b3_t2b_stonemor_2016_h1_cash_pos (task2) - Stonemor Partners L.P.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: AAER ¶¶17–22 identify the declining pre-need sales trend, liquidity strain, layoffs and suspension of financing and acquisitions omitted from this Q2 MD&A. The cash-flow paragraphs show the financing gap while describing the cash-flow improvement.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Net cash flows provided by operating activities were $8.5 million during the six months ended June 30, 2016, an increase of $4.5 million from $4.0 million during the six months ended June 30, 2015. The $4.5 million favorable movement in net cash provided by operating activities resulted from a $6.2 million favorable movement in working capital and a $1.7 million unfavorable movement in net income excluding non-cash items. The favorable movement in working capital was principally due to larger withdrawals from and smaller realized gains in our merchandise trusts. The unfavorable movement in net income excluding non-cash items was due principally to our cemetery operations.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_stonemor_aaer4107_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1286131/000119312516673120/d196127d10q.htm|ITEM 2. | MANAGEMENT’S DISCUSSION AND ANALYSIS OF FINANCIAL CONDITION AND RESULTS OF OPERATIONS] Net cash flows provided by operating activities were $8.5 million during the six months ended June 30, 2016, an increase of
$4.5 million from $4.0 million during the six months ended June 30, 2015. The $4.5 million favorable movement in net cash provided by operating activities resulted from a $6.2 million favorable movement in working capital and a $1.7 million
unfavorable movement in net income excluding non-cash items. The favorable movement in working capital was principally due to larger withdrawals from and smaller realized gains in our merchandise trusts. The unfavorable movement in net income
excluding non-cash items was due principally to our cemetery operations.

## ex_case_underarm_aaer4220_b3_t2b_under_armour_2016_q3_growth_ctrl (task2) - Under Armour, Inc.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Control source: 8-K Exhibit 99.1 filed 2019-11-04 (report period end 2019-09-30). The Q3 2019 and Q3 2018 comparison is outside the cited 2015–2016 conduct and the subsequent 2017 effect. The control is the same issuer's SEC-furnished quarterly earnings narrative.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Revenue was down 1 percent to $1.4 billion (flat on a currency neutral basis). –Wholesale revenue decreased 2 percent to $892 million and direct-to-consumer revenue decreased 1 percent to $463 million, representing 32 percent of total revenue. –North America revenue decreased 4 percent to $1.0 billion and the international business increased 5 percent to $368 million (up 8 percent currency neutral), representing 26 percent of total revenue. Within the international business, revenue was up 9 percent in EMEA (up 13 percent currency neutral), up 4 percent in Asia-Pacific (up 6 percent currency neutral) and down 4 percent in Latin America (down 1 percent currency neutral).
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_underarm_aaer4220_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1336917/000133691719000069/exhibit991q32019.htm|] Revenue was down 1 percent to $1.4 billion (flat on a currency neutral basis).

–Wholesale revenue decreased 2 percent to $892 million and direct-to-consumer revenue decreased 1 percent to $463 million, representing 32 percent of total revenue.

–North America revenue decreased 4 percent to $1.0 billion and the international business increased 5 percent to $368 million (up 8 percent currency neutral), representing 26 percent of total revenue. Within the international business, revenue was up 9 percent in EMEA (up 13 percent currency neutral), up 4 percent in Asia-Pacific (up 6 percent currency neutral) and down 4 percent in Latin America (down 1 percent currency neutral).

## ex_case_underarm_aaer4220_b3_t2b_under_armour_2016_q3_growth_pos (task2) - Under Armour, Inc.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: AAER ¶¶26–29 identify $65 million of Q3 pull-forwards and describe extra discounts and payment terms used to obtain some of the early shipments. The filing excerpt displays pricing and timing pressure without quantifying pull-forwards. This is a revenue disclosure case.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Within product categories, apparel net revenues increased 18% to $1.02 billion compared with $866 million in the same period of the prior year, led by growth in men's training, women's training, golf and team sports. Footwear net revenues increased 42% to $279 million from $196 million in the prior year's period, driven by strong growth in running and basketball. Accessories net revenues increased 18% to $122 million from $104 million in the prior year's period, driven primarily by growth in bags and headwear.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_underarm_aaer4220_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1336917/000133691716000109/exhibit9913q16.htm|] Within product categories, apparel net revenues increased 18% to $1.02 billion compared with $866 million in the same period of the prior year, led by growth in men's training, women's training, golf and team sports. Footwear net revenues increased 42% to $279 million from $196 million in the prior year's period, driven by strong growth in running and basketball. Accessories net revenues increased 18% to $122 million from $104 million in the prior year's period, driven primarily by growth in bags and headwear.

## ex_case_unitedpa_aaer4542_b3_t2b_ups_2020_q3_freight_goodwill_ctrl (task2) - UNITED PARCEL SERVICE INC
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Control source: 10-K filed 2019-02-21 (report period end 2018-12-31). The 2018 reporting period and all comparator years in this paragraph precede the 2019–2020 findings. The annual filing describes the same goodwill tests and trigger assessment. The 2020 10-K's impairment recognition concerns Q4 and does not correct Q3 on the same period basis.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
We primarily determine the fair value of our reporting units using a discounted cash flow model (“DCF model”) and supplement this with observable valuation multiples for comparable companies, as appropriate. The completion of the DCF model requires that we make a number of significant assumptions to produce an estimate of future cash flows. These assumptions include projections of future revenue, costs, capital expenditures and working capital changes. In addition, we make assumptions about the estimated cost of capital and other relevant variables, as required, in estimating the fair value of our reporting units. The projections that we use in our DCF model are updated annually and will change over time based on the historical performance and changing business conditions for each of our reporting units. The determination of whether goodwill is impaired involves a significant level of judgment in these assumptions, and changes in our business strategy, government regulations, or economic or market conditions could significantly impact these judgments. We routinely monitor market conditions and other factors to determine if interim impairment tests are necessary. If impairment indicators are present in future periods, the resulting impairment charges could have a material impact on our results of operations.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_unitedpa_aaer4542_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1090727/000109072719000006/ups-12312018x10k.htm|Item 7. | Management’s Discussion and Analysis of Financial Condition and Results of Operations] We primarily determine the fair value of our reporting units using a discounted cash flow model (“DCF model”) and supplement this with observable valuation multiples for comparable companies, as appropriate. The completion of the DCF model requires that we make a number of significant assumptions to produce an estimate of future cash flows. These assumptions include projections of future revenue, costs, capital expenditures and working capital changes. In addition, we make assumptions about the estimated cost of capital and other relevant variables, as required, in estimating the fair value of our reporting units. The projections that we use in our DCF model are updated annually and will change over time based on the historical performance and changing business conditions for each of our reporting units. The determination of whether goodwill is impaired involves a significant level of judgment in these assumptions, and changes in our business strategy, government regulations, or economic or market conditions could significantly impact these judgments. We routinely monitor market conditions and other factors to determine if interim impairment tests are necessary. If impairment indicators are present in future periods, the resulting impairment charges could have a material impact on our results of operations.

## ex_case_unitedpa_aaer4542_b3_t2b_ups_2020_q3_freight_goodwill_pos (task2) - UNITED PARCEL SERVICE INC
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: AAER ¶33 quotes this exact paragraph and finds the no-trigger assurance materially false given the sale discussions. A reduced cushion is a visible warning and the contemporaneous offers and their prices are external evidence.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
We test goodwill and other indefinite-lived intangible assets for impairment annually at July 1st and between annual tests if an event occurs or circumstances change that would indicate that it is more likely than not that the carrying amount may be impaired. Testing goodwill and other indefinite-lived intangible assets for impairment requires that we make a number of significant assumptions, including assumptions related to future revenues, costs, capital expenditures, working capital and our cost of capital. We also are required to make assumptions relating to our overall business and operating strategy, and the regulatory and market environment. While none of our reporting units incurred any goodwill impairment charges in 2020 or 2019, the excess of fair value above carrying value of certain reporting units within our Supply Chain & Freight segment at July 1, 2020 declined, primarily due to changes in our estimates and assumptions. There were no events or changes in circumstances during the third quarter of 2020 that would indicate the carrying amount of our goodwill may be impaired as of November 2, 2020. However, future changes in estimates or assumptions, whether due to unexpected impacts on our business arising from COVID-19 or otherwise, our transformation activities, the continuing evaluation of our business portfolio, or other actual events or transactions, could increase the likelihood that the goodwill allocated to one or more of our reporting units becomes impaired.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_unitedpa_aaer4542_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1090727/000109072720000047/ups-20200930.htm|Item 2.Management’s Discussion and Analysis of Financial Condition and Results of Operations] We test goodwill and other indefinite-lived intangible assets for impairment annually at July 1st and between annual tests if an event occurs or circumstances change that would indicate that it is more likely than not that the carrying amount may be impaired. Testing goodwill and other indefinite-lived intangible assets for impairment requires that we make a number of significant assumptions, including assumptions related to future revenues, costs, capital expenditures, working capital and our cost of capital. We also are required to make assumptions relating to our overall business and operating strategy, and the regulatory and market environment. While none of our reporting units incurred any goodwill impairment charges in 2020 or 2019, the excess of fair value above carrying value of certain reporting units within our Supply Chain & Freight segment at July 1, 2020 declined, primarily due to changes in our estimates and assumptions. There were no events or changes in circumstances during the third quarter of 2020 that would indicate the carrying amount of our goodwill may be impaired as of November 2, 2020. However, future changes in estimates or assumptions, whether due to unexpected impacts on our business arising from COVID-19 or otherwise, our transformation activities, the continuing evaluation of our business portfolio, or other actual events or transactions, could increase the likelihood that the goodwill allocated to one or more of our reporting units becomes impaired.

## ex_case_vereitin_aaer4149_b3_t2new_vereit_affo_ctrl (task2) - VEREIT, Inc.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Control filing 10-Q/A, 2015-03-02. Use the gross- and net-method paragraph, which explains how Q2 2014 AFFO accounted for noncontrolling interests. The adjacent bridge gives the corrected figures.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
As discussed in the Explanatory Note to this Form 10-Q/A, the investigation conducted by the Audit Committee concluded that the Company erroneously calculated AFFO and/or AFFO per share for the three and six months ended June 30, 2014 and 2013 due to errors in reflecting non-controlling interests. We are now presenting the restated FFO and AFFO using two methods: 1) we calculate FFO and AFFO on a gross basis, whereby we start with net income attributable to both the stockholders and the non-controlling interest holders, and then adjust net income by the gross reported amounts of the items being adjusted (“Gross Method”); and 2) we calculate FFO and AFFO on a net basis, whereby we start with net income attributable only to the stockholders, and adjust net income by only the stockholders’ portion of the applicable items (“Net Method”). For presentation of the Net Method, the company has included the gross amounts of each adjustment on their respective line items and adjusted for the proportionate share which is attributable to non-controlling interest on a separate line item within FFO and AFFO.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_vereitin_aaer4149_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1507385/000119312515071591/d880874d10qa.htm|Item 1A of this Form 10-Q/A.] As discussed in the Explanatory Note to this Form 10-Q/A, the investigation conducted by the Audit Committee concluded that the Company
erroneously calculated AFFO and/or AFFO per share for the three and six months ended June 30, 2014 and 2013 due to errors in reflecting non-controlling interests. We are now presenting the restated FFO and AFFO using two methods: 1) we
calculate FFO and AFFO on a gross basis, whereby we start with net income attributable to both the stockholders and the non-controlling interest holders, and then adjust net income by the gross reported amounts of the items being adjusted
(“Gross Method”); and 2) we calculate FFO and AFFO on a net basis, whereby we start with net income attributable only to the stockholders, and adjust net income by only the stockholders’ portion of the applicable items (“Net
Method”). For presentation of the Net Method, the company has included the gross amounts of each adjustment on their respective line items and adjusted for the proportionate share which is attributable to non-controlling interest on a separate
line item within FFO and AFFO.

## ex_case_vereitin_aaer4149_b3_t2new_vereit_affo_pos (task2) - VEREIT, Inc.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Originally American Realty Capital Properties, Inc. Take the AFFO bullet and the two that follow. AAER ¶¶23–28 identify the false Q2 AFFO and about $13.1 million of unsupported adjustments described in ¶24. That amount is the order's adjustment total in its two-quarter discussion.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Increased AFFO : Increased AFFO to $205.3 million, up 429.0% compared to the same period a year earlier, and increased AFFO per share to $0.24, up 26% compared to the same period a year earlier. • | Pro Forma AFFO Run Rate : Pro forma normalized estimated AFFO run rate estimated as of year-end 2014 of $1.18 - $1.20 per share including 2014 completed and announced transactions. This AFFO estimate does not include any balance sheet acquisitions in excess of our $4.5 billion 2014 guidance, no dispositions, no rent growth or G&A synergies for 2015 and assumes results for Cole Capital consistent with the Company’s 2014 projection.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_vereitin_aaer4149_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1507385/000150738514000030/arcpexhibit991-pressreleas.htm|] Increased AFFO : Increased AFFO to $205.3 million, up 429.0% compared to the same period a year earlier, and increased AFFO per share to $0.24, up 26% compared to the same period a year earlier.

• | Pro Forma AFFO Run Rate : Pro forma normalized estimated AFFO run rate estimated as of year-end 2014 of $1.18 - $1.20 per share including 2014 completed and announced transactions. This AFFO estimate does not include any balance sheet acquisitions in excess of our $4.5 billion 2014 guidance, no dispositions, no rent growth or G&A synergies for 2015 and assumes results for Cole Capital consistent with the Company’s 2014 projection.

## ex_case_weatherf_aaer3806_b3_t2b_weatherford_2011_tax_ctrl (task2) - Weatherford International Corp
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Control source: 10-K/A filed 2012-12-17 (report period end 2011-12-31). The 2011 10-K/A restates the same year and identifies revised comparative rates and discrete causes. Its next subsection explains the restatement of interim tax figures.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Our provision for income taxes was $542 million in 2011, $396 million in 2010 and $163 million in 2009, which resulted in an effective tax rate of 73%, 201% and 59%, respectively. Our provision for income taxes was significantly impacted by discrete tax expense items in each of these years. In 2011, we recognized $20 million of withholding tax on the redemption of equity in one of our U.S. subsidiaries; in 2010, we recognized $124 million of tax expense related to the reorganization of our operations in Latin America; and, in 2009, we recognized a benefit of $34 million related to the reorganization of our international operations. Our provision for income taxes was impacted by increases in our reserves for uncertain tax positions of $77 million in 2011, $79 million in 2010 and $62 million in 2009 and valuation allowances of $29 million recognized in 2011, $55 million recognized in 2010 and $38 million recognized in 2009. Excluding these items, our effective tax rate was 56% in 2011, 70% in 2010 and 35% in 2009.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_weatherf_aaer3806_b3_e1|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1453090/000145309012000016/wft2011-10ka.htm|PART II] Our provision for income taxes was $542 million in 2011, $396 million in 2010 and $163 million in 2009, which resulted in an effective tax rate of 73%, 201% and 59%, respectively. Our provision for income taxes was significantly impacted by discrete tax expense items in each of these years. In 2011, we recognized $20 million of withholding tax on the redemption of equity in one of our U.S. subsidiaries; in 2010, we recognized $124 million of tax expense related to the reorganization of our operations in Latin America; and, in 2009, we recognized a benefit of $34 million related to the reorganization of our international operations. Our provision for income taxes was impacted by increases in our reserves for uncertain tax positions of $77 million in 2011, $79 million in 2010 and $62 million in 2009 and valuation allowances of $29 million recognized in 2011, $55 million recognized in 2010 and $38 million recognized in 2009. Excluding these items, our effective tax rate was 56% in 2011, 70% in 2010 and 35% in 2009.

## ex_case_weatherf_aaer3806_b3_t2b_weatherford_2011_tax_pos (task2) - Weatherford International Corp
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: AAER ¶¶61–67 describe the third restatement and errors in FY2011. The provision increased from $486 million to $542 million. The issuer filed under the Swiss predecessor CIK 0001453090. The order also names the later Weatherford entity under CIK 0001603923.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Our provision for income taxes was $486 million in 2011, $339 million in 2010 and $137 million in 2009. The increase in our provision for income taxes during 2011 was primarily due to higher income tax expense related to increases in reserves for unrecognized tax benefits, deferred tax adjustments for additional valuation allowances, withholding tax on the redemption of equity in one of our U.S. subsidiaries and changes in our geographic earnings mix. The increase in our provision for income taxes during 2010 was primarily due to additional reserves for unrecognized tax benefits, deferred tax adjustments for additional valuation allowances, tax expense related to the reorganization of our operations in Latin America, minimum tax in Mexico, curtailment expense on our SERP for which no related tax benefit was recorded and changes in our geographic earnings mix, all of which are partially offset by a tax benefit related to the devaluation of the Venezuelan bolivar.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_weatherf_aaer3806_b3_e0|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1453090/000119312512117415/d296757d10k.htm|Item 7. Management’s Discussion and Analysis of Financial] Our provision for income taxes was $486 million in 2011, $339 million in 2010 and $137 million in 2009. The increase in our provision for
income taxes during 2011 was primarily due to higher income tax expense related to increases in reserves for unrecognized tax benefits, deferred tax adjustments for additional valuation allowances, withholding tax on the redemption of equity in one
of our U.S. subsidiaries and changes in our geographic earnings mix. The increase in our provision for income taxes during 2010 was primarily due to additional reserves for unrecognized tax benefits, deferred tax adjustments for additional valuation
allowances, tax expense related to the reorganization of our operations in Latin America, minimum tax in Mexico, curtailment expense on our SERP for which no related tax benefit was recorded and changes in our geographic earnings mix, all of which
are partially offset by a tax benefit related to the devaluation of the Venezuelan bolivar.

## ex_case_american_rel2021252_b3_t3_es_03 (task3) - American Renal Associates Holdings, Inc.
- automated flags: none
- proposed label: `EARNINGS_SMOOTHING` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Revenue topside adjustments computed to hit pre-set days-sales-outstanding and revenue-per-treatment targets, with a revenue 'cookie jar' released when needed. Restated in the 10-K filed 2019-09-05 (linked). Company consented ($2M penalty). The complaint calls it a cookie jar released when needed to hit targets. The adjustments are to revenue, and the targets are internal metrics, not EPS consensus.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This is an accounting fraud case arising from a multimillion dollar scheme by three former ARA finance executives—Wilcox, Boucher, and Smith—to improperly manipulate certain revenue adjustments to make it appear that ARA’s financial performance was better than it actually was. Case 1:21-cv-10366 Document 1 Filed 12/06/21 Page 1 of 67 [...] Holding identified topside adjustment revenue in a “cookie-jar” called the “Contractual Adjustments” spreadsheet and only recognizing the revenue when needed; d. Manufacturing false and misleading documents to provide to ARA’s external auditors in an effort to conceal the ongoing topside scheme; and e. Misstating or omitting descriptions of topside adjustments in discussions with ARA’s CEO, Audit Committee and external auditors. Case 1:21-cv-10366 Document 1 Filed 12/06/21 Page 4 of 67 5 14. Wilcox, Boucher, and Smith each personally benefitted from the scheme by a) receiving bonuses that were inflated by ARA’s misstated metrics, b) selling stock at inflated prices, and/or c) receiving promotions to more senior positions at ARA. 15. Through the actions of Wilcox, Boucher, and/or Smith, as well as more junior employees acting at the direction of Wilcox, Boucher, and/or Smith, ARA also engaged in this fraudulent scheme. JURISDICTION AND VENUE 16. The SEC brings this action, and this Court has jurisdiction, pursuant to Sections 20 and 22 of the Securities Act of 1933 (“Securities Act”) [15 U.S.C.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_american_rel2021252_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/complaints/2021/comp-pr2021-252.pdf|page 1] 1. This is an accounting fraud case arising from a multimillion dollar scheme by three
former ARA finance executives—Wilcox, Boucher, and Smith—to improperly manipulate
certain revenue adjustments to make it appear that ARA’s financial performance was better than
it actually was.
Case 1:21-cv-10366   Document 1   Filed 12/06/21   Page 1 of 67
- [ev_case_american_rel2021252_b3_e1|input_source|verified_exact|https://www.sec.gov/files/litigation/complaints/2021/comp-pr2021-252.pdf|page 4] Holding identified topside adjustment revenue in a “cookie-jar” called the
“Contractual Adjustments” spreadsheet and only recognizing the revenue when
needed;
d. Manufacturing false and misleading documents to provide to ARA’s external
auditors in an effort to conceal the ongoing topside scheme; and
e. Misstating or omitting descriptions of topside adjustments in discussions with
ARA’s CEO, Audit Committee and external auditors.
Case 1:21-cv-10366   Document 1   Filed 12/06/21   Page 4 of 67

5

14. Wilcox, Boucher, and Smith each personally benefitted from the scheme by a)
receiving bonuses that were inflated by ARA’s misstated metrics, b) selling stock at inflated
prices, and/or c) receiving promotions to more senior positions at ARA.
15. Through the actions of Wilcox, Boucher, and/or Smith, as well as more junior
employees acting at the direction of Wilcox, Boucher, and/or Smith, ARA also engaged in this
fraudulent scheme.
JURISDICTION AND VENUE
16. The SEC brings this action, and this Court has jurisdiction, pursuant to Sections 20
and 22 of the Securities Act of 1933 (“Securities Act”) [15 U.S.C.

## ex_case_archerda_aaer4582_b3_t3_nd_04 (task3) - Archer-Daniels-Midland Company
- automated flags: none
- proposed label: `EARNINGS_SMOOTHING` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Intersegment price adjustments targeted to hit Nutrition operating-profit growth goals; segment results misstated, consolidated earnings unaffected. 2023 10-K restated by the 10-K/A filed 2024-11-18 (linked). The misstatement is the segment story, consolidated profit unchanged. The adjustments were chosen to hit growth targets.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This matter concerns accounting and disclosure fraud at Archer-Daniels-Midland Company that materially inflated the performance of a key business segment, “Nutrition,” which the company touted to investors as an important driver of the company’s overall growth. 2. Vikram Luthar, former CFO of Nutrition and subsequently ADM, along with Vince Macciocchi, Nutrition’s former President, led a series of transactions that inflated Nutrition’s operating profit at the expense of ADM’s other segments. ADM’s former CFO Ray Young acted negligently in overseeing and approving certain transactions. Each officer played a role in certain improper adjustments to sales between ADM’s business segments that boosted Nutrition’s operating profit in 2019, 2021, and 2022 (the “relevant period”). As a result, ADM’s periodic reports filed with the Commission contained materially false and misleading statements concerning Nutrition’s financial condition and results of operations. 3. On January 21, 2024, ADM announced an internal investigation regarding certain accounting practices and procedures in connection with the Nutrition segment, and that it had withdrawn Nutrition’s forward-looking outlook due to the ongoing investigation and placed Luthar on administrative leave. The next trading day, ADM’s stock price fell by 24 percent. In March 2024 ADM corrected prior period errors, and in November restated its previously issued 2023 Form 10-K and Forms 10-Q for the first and second quarters of 2024, in each instance to address errors in its historical segment reporting. [...] Luthar and Macciocchi oversaw efforts to identify and effectuate adjustments to intersegment sales targeted to specific dollar amounts to hit operating profit growth goals, or in certain instances, to mask or minimize a shortfall. These adjustments rendered the disclosure in ADM’s filings false as they resulted in intersegment transactions being recorded on terms that did not approximate market.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_archerda_aaer4582_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2026/33-11403.pdf|page 2] 1. This matter concerns accounting and disclosure fraud at Archer-Daniels-Midland
Company that materially inflated the performance of a key business segment, “Nutrition,” which the
company touted to investors as an important driver of the company’s overall growth.

2. Vikram Luthar, former CFO of Nutrition and subsequently ADM, along with Vince
Macciocchi, Nutrition’s former President, led a series of transactions that inflated Nutrition’s
operating profit at the expense of ADM’s other segments.  ADM’s former CFO Ray Young acted
negligently in overseeing and approving certain transactions.  Each officer played a role in certain
improper adjustments to sales between ADM’s business segments that boosted Nutrition’s
operating profit in 2019, 2021, and 2022 (the “relevant period”).  As a result, ADM’s periodic
reports filed with the Commission contained materially false and misleading statements concerning
Nutrition’s financial condition and results of operations.

3. On January 21, 2024, ADM announced an internal investigation regarding certain
accounting practices and procedures in connection with the Nutrition segment, and that it had
withdrawn Nutrition’s forward-looking outlook due to the ongoing investigation and placed Luthar
on administrative leave.  The next trading day, ADM’s stock price fell by 24 percent.  In March
2024 ADM corrected prior period errors, and in November restated its previously issued 2023
Form 10-K and Forms 10-Q for the first and second quarters of 2024, in each instance to address
errors in its historical segment reporting.
- [ev_case_archerda_aaer4582_b3_e1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2026/33-11403.pdf|page 4] Luthar and Macciocchi oversaw efforts to identify and effectuate adjustments to
intersegment sales targeted to specific dollar amounts to hit operating profit growth goals, or in
certain instances, to mask or minimize a shortfall.  These adjustments rendered the disclosure in
ADM’s filings false as they resulted in intersegment transactions being recorded on terms that did
not approximate market.

## ex_case_bankrate_aaer3683_b3_t3_es_02 (task3) - Bankrate, Inc.
- automated flags: none
- proposed label: `EARNINGS_SMOOTHING` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Post-quarter manual entries (cushion accrual release, unbooked expenses, unsupported revenue) to meet consensus Adjusted EBITDA and EPS. Reversed in the restatement of 2015-06-17 (FY2014 10-K filed 2015-06-18, linked). The order ties the manual quarter-end adjustments and every entry to meeting analyst estimates. The unsupported revenue ($781k) is larger than the accrual items ($499k).
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
This proceeding results from Bankrate, through its chief financial officer, Edward DiMaria, vice president and director of accounting, Matthew Gamsey, and vice president of finance, Hyunjin Lerner, intentionally manipulating its financial results for the second quarter of 2012 in order to meet and/or exceed analyst consensus estimates for key financial metrics. As a result of this manipulation, Bankrate materially overstated its financial results for the second quarter of 2012. After reviewing Bankrate’s preliminary financial results for the second quarter 2012, which fell short of analyst estimates for certain key metrics, DiMaria arbitrarily decided to increase Bankrate’s revenue following the end of the quarter in order to meet those metrics. As a result, DiMaria, through Lerner, improperly directed two Bankrate divisions, the Insurance and Credit Cards divisions, to book additional revenue of $300,000 and $500,000, respectively, without any support or analysis. [...] In the second quarter 2012, DiMaria improperly reversed $400,000 of the accrual amount, thereby reducing second quarter expenses, to help Bankrate meet analyst estimates. Finally, as part of its effort to artificially inflate its financial results to meet or exceed analyst estimates for the second quarter 2012, Bankrate intentionally failed to book approximately $99,000 in known accounting expenses that had been incurred in the second quarter. As a result of these improper accounting entries, entries that the company reversed as part of a broader restatement on June 17, 2015, Bankrate’s second quarter 2012 earnings release and associated Form 8-K, filed on July 31, 2012, reported adjusted earnings before interest, taxes, depreciation, and amortization (“Adjusted EBITDA”) of $37.5 million, exceeding analyst consensus estimates by approximately $300,000, and adjusted earnings per share (“Adjusted EPS”) of $0.18, thereby meeting analyst consensus estimates.2 Further, due to these improper accounting entries, Bankrate materially overstated its second quarter 2012 net income reported in its Form 10- Q filed on August 13, 2012.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_bankrate_aaer3683_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2015/33-9901.pdf|page 2] This proceeding results from Bankrate, through its chief financial officer, Edward DiMaria,
vice president and director of accounting, Matthew Gamsey, and vice president of finance, Hyunjin
Lerner, intentionally manipulating its financial results for the second quarter of 2012 in order to
meet and/or exceed analyst consensus estimates for key financial metrics.  As a result of this
manipulation, Bankrate materially overstated its financial results for the second quarter of 2012.

After reviewing Bankrate’s preliminary financial results for the second quarter 2012, which
fell short of analyst estimates for certain key metrics, DiMaria arbitrarily decided to increase
Bankrate’s revenue following the end of the quarter in order to meet those metrics.  As a result,
DiMaria, through Lerner, improperly directed two Bankrate divisions, the Insurance and Credit
Cards divisions, to book additional revenue of $300,000 and $500,000, respectively, without any
support or analysis.
- [ev_case_bankrate_aaer3683_b3_e1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2015/33-9901.pdf|page 3] In the second quarter 2012, DiMaria
improperly reversed $400,000 of the accrual amount, thereby reducing second quarter expenses, to
help Bankrate meet analyst estimates.  Finally, as part of its effort to artificially inflate its financial
results to meet or exceed analyst estimates for the second quarter 2012, Bankrate intentionally
failed to book approximately $99,000 in known accounting expenses that had been incurred in the
second quarter.
As a result of these improper accounting entries, entries that the company reversed as part
of a broader restatement on June 17, 2015, Bankrate’s second quarter 2012 earnings release and
associated Form 8-K, filed on July 31, 2012, reported adjusted earnings before interest, taxes,
depreciation, and amortization (“Adjusted EBITDA”) of $37.5 million, exceeding analyst
consensus estimates by approximately $300,000, and adjusted earnings per share (“Adjusted EPS”)
of $0.18, thereby meeting analyst consensus estimates.2  Further, due to these improper accounting
entries, Bankrate materially overstated its second quarter 2012 net income reported in its Form 10-
Q filed on August 13, 2012.

## ex_case_barrettb_aaer3977_b3_t3_ed_03 (task3) - Barrett Business Services, Inc.
- automated flags: none
- proposed label: `EXPENSE_DEFERRAL` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Workers' comp expense misclassified to payroll tax and spread into later periods; an $80M reserve increase the actuaries said was needed was concealed. Restated in the 10-K filed 2016-05-26 (FY2011-Q3 2015). The order says the needed increase was known and concealed, and expense was pushed to later periods. The reserve size is an actuarial estimate.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This matter involves accounting practices at BBSI, which violated the antifraud, books and records, periodic reporting, and internal accounting control provisions of the federal securities laws. BBSI is a publicly-listed professional employer services company headquartered in Vancouver, Washington. Clients hire BBSI to process payroll and payroll taxes, to provide workers’ compensation coverage, and to perform other business administration and consulting services. BBSI was historically primarily self-insured for the workers’ compensation coverage it provided. BBSI maintained liability reserves to fund payments it was required to make on workers’ compensation claims. Workers’ compensation has been one of BBSI’s largest liabilities. 2. From 2012 through 2014, BBSI through its former Chief Financial Officer, James Miller, engaged in a number of fraudulent accounting practices primarily to mask negative trends The Commission may . . . deny, temporarily or permanently, the privilege of appearing or practicing before it . . . to any person who is found…to have willfully violated, or willfully aided and abetted the violation of any provision of the Federal securities laws or the rules and regulations thereunder. 3 The findings herein are made pursuant to Respondents’ Offers of Settlement and are not binding on any other person or entity in this or any other proceeding. [...] (3) intentionally underreporting BBSI’s workers’ compensation liability by, in part, concealing the existence of a second actuarial report that corroborated BBSI’s independent actuary’s view that BBSI needed to increase its workers’ compensation reserve by $80 million.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_barrettb_aaer3977_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2018/33-10557.pdf|page 2] 1. This matter involves accounting practices at BBSI, which violated the antifraud,
books and records, periodic reporting, and internal accounting control provisions of the federal
securities laws.  BBSI is a publicly-listed professional employer services company headquartered in
Vancouver, Washington.  Clients hire BBSI to process payroll and payroll taxes, to provide
workers’ compensation coverage, and to perform other business administration and consulting
services.  BBSI was historically primarily self-insured for the workers’ compensation coverage it
provided.  BBSI maintained liability reserves to fund payments it was required to make on workers’
compensation claims.  Workers’ compensation has been one of BBSI’s largest liabilities.

2. From 2012 through 2014, BBSI through its former Chief Financial Officer, James
Miller, engaged in a number of fraudulent accounting practices primarily to mask negative trends


 The Commission may . . . deny, temporarily or permanently, the privilege of
appearing or practicing before it . . . to any person who is found…to have
willfully violated, or willfully aided and abetted the violation of any provision of
the Federal securities laws or the rules and regulations thereunder.

3  The findings herein are made pursuant to Respondents’ Offers of Settlement and are not
binding on any other person or entity in this or any other proceeding.
- [ev_case_barrettb_aaer3977_b3_e1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2018/33-10557.pdf|page 3] (3) intentionally
underreporting BBSI’s workers’ compensation liability by, in part, concealing the existence of a
second actuarial report that corroborated BBSI’s independent actuary’s view that BBSI needed to
increase its workers’ compensation reserve by $80 million.

## ex_case_celadong_rel201960_b3_t3_ed_07 (task3) - Celadon Group, Inc.
- automated flags: none
- proposed label: `EXPENSE_DEFERRAL` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Overvalued used trucks swapped at inflated prices with third parties to avoid recognizing impairment losses (known loss postponed). Company admitted the violations (LR-24459). Celadon never filed the restatement it announced (no restated filing exists).
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. Between June 2016 and April 2017, defendant Celadon Group, Inc. (“Celadon” or “Defendant”) orchestrated a fraudulent scheme designed to avoid disclosing substantial losses. The fraud involved a series of deceptive third-party transactions and Celadon’s subsequent filing of false financials for public consumption with the SEC. 2. The assets in question were more than a thousand trucks. Celadon held certain trucks on its books at values far in excess of what they could fetch in arms-length transactions. Had the company sold these vehicles on the open market, such sales would have necessitated Celadon booking significant losses on its financial statements amounting to tens of millions of dollars. [...] But Celadon deliberately paid such amounts in order to get the overvalued trucks off its books without recognizing losses. 24. Between June and October of 2016, Quality sold more than 900 trucks to Party A and purchased more than 600 trucks from Party A. The prices in these transactions were at least $20 million more than the trucks were worth. Further, Celadon – by selling several of its trucks for more than their net book values – managed to fabricate a tidy $1 million gain on the transactions with Party A.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_celadong_rel201960_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/complaints/2019/comp-pr2019-60.pdf|page 1] 1. Between June 2016 and April 2017, defendant Celadon Group,
Inc. (“Celadon” or “Defendant”) orchestrated a fraudulent scheme designed to
avoid disclosing substantial losses. The fraud involved a series of deceptive
third-party transactions and Celadon’s subsequent filing of false financials for
public consumption with the SEC.
2. The assets in question were more than a thousand trucks. Celadon
held certain trucks on its books at values far in excess of what they could fetch
in arms-length transactions. Had the company sold these vehicles on the open
market, such sales would have necessitated Celadon booking significant losses
on its financial statements amounting to tens of millions of dollars. 
- [ev_case_celadong_rel201960_b3_e1|input_source|verified_exact|https://www.sec.gov/files/litigation/complaints/2019/comp-pr2019-60.pdf|page 6] But Celadon
deliberately paid such amounts in order to get the overvalued trucks off its
books without recognizing losses.
24. Between June and October of 2016, Quality sold more than 900
trucks to Party A and purchased more than 600 trucks from Party A. The prices
in these transactions were at least $20 million more than the trucks were worth.
Further, Celadon – by selling several of its trucks for more than their net book
values – managed to fabricate a tidy $1 million gain on the transactions with
Party A.

## ex_case_celsiush_aaer4559_b3_t3_ed_17 (task3) - Celsius Holdings, Inc.
- automated flags: none
- proposed label: `EXPENSE_DEFERRAL` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Incremental stock-compensation cost from modified awards for departing employees and directors was not recorded, understating G&A (expense not recorded). Corrected in the FY2021 10-K filed 2022-03-16 (linked; the 8-K disclosing the understatement was not verified). Non-fraud charges. The required expense was left out of two quarters. The error was a misapplication of ASC 718, with no finding of intent or target.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. From at least late-2019 to mid-2023, fitness drink seller Celsius Holdings, Inc. engaged in SEC reporting, books and records, internal accounting controls, and disclosure controls and procedures violations. 2. Specifically, in 2021, Celsius improperly accounted for stock-based compensation expenses when the company modified the terms of stock awards for six departing employees and retiring board members. In quarterly reports for the second and third quarters of 2021 and certain current reports, Celsius issued financial statements that were materially inaccurate and misleading because they understated general and administrative expenses and were not in accordance with generally accepted accounting principles (“GAAP”). The improper accounting resulted in inaccurate books and records. Celsius also failed to devise and maintain internal accounting controls to address modifications to stock awards. 3. In 2022, the company corrected certain previously reported financial information to reflect stock-based compensation expenses for the second and third quarters of 2021 in accordance with GAAP, which caused Celsius’ previously reported net income to become a net loss for the three- and nine-month periods ended September 30, 2021. 4. In addition, from at least September 2019 to August 2023, Celsius failed to maintain disclosure controls and procedures designed to ensure that non-financial information required to be disclosed in the company’s Exchange Act filings was timely reported. During this period, the company did not have established or written controls or procedures relating to non- financial disclosures. [...] failed to recognize and record the incremental compensation costs as required in accordance with ASC 718 and, therefore, reported materially understated general and administrative expenses. Celsius issued materially misstated financial statements in quarterly reports on Forms 10-Q for the second and third quarters of 2021 and materially misstated financial information in its earnings releases furnished in Forms 8-K on August 12, 2021, and November 12, 2021. The improper accounting also resulted in inaccurate books and records.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_celsiush_aaer4559_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2025/34-102227.pdf|page 2] 1. From at least late-2019 to mid-2023, fitness drink seller Celsius Holdings, Inc.
engaged in SEC reporting, books and records, internal accounting controls, and disclosure controls
and procedures violations.

 2. Specifically, in 2021, Celsius improperly accounted for stock-based compensation
expenses when the company modified the terms of stock awards for six departing employees and
retiring board members. In quarterly reports for the second and third quarters of 2021 and certain
current reports, Celsius issued financial statements that were materially inaccurate and misleading
because they understated general and administrative expenses and were not in accordance with
generally accepted accounting principles (“GAAP”). The improper accounting resulted in
inaccurate books and records. Celsius also failed to devise and maintain internal accounting
controls to address modifications to stock awards.

 3. In 2022, the company corrected certain previously reported financial information to
reflect stock-based compensation expenses for the second and third quarters of 2021 in accordance
with GAAP, which caused Celsius’ previously reported net income to become a net loss for the
three- and nine-month periods ended September 30, 2021.

 4. In addition, from at least September 2019 to August 2023, Celsius failed to
maintain disclosure controls and procedures designed to ensure that non-financial information
required to be disclosed in the company’s Exchange Act filings was timely reported. During this
period, the company did not have established or written controls or procedures relating to non-
financial disclosures.
- [ev_case_celsiush_aaer4559_b3_e1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2025/34-102227.pdf|page 3] failed to recognize and record
the incremental compensation costs as required in accordance with ASC 718 and, therefore,
reported materially understated general and administrative expenses. Celsius issued materially
misstated financial statements in quarterly reports on Forms 10-Q for the second and third quarters
of 2021 and materially misstated financial information in its earnings releases furnished in Forms
8-K on August 12, 2021, and November 12, 2021. The improper accounting also resulted in
inaccurate books and records.

## ex_case_conagraf_rel20206_b3_t3_es_10 (task3) - ConAgra Foods, Inc. (now Conagra Brands)
- automated flags: none
- proposed label: `EARNINGS_SMOOTHING` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Outside the preferred 2011-2025 date range. Excess reserves used dollar-for-dollar against unrelated losses and an 'Estimated Liabilities' account used as a cookie jar to offset operating expenses. Other schemes in the same case: UAP subsidiary revenue and rebates (2000) and tax errors (2002-2005). Restatement filing linked: 10-K/A for FY2000 filed 2001-06-22 (restatement content not verified). AAER number not printed on the release page. The reserve misuse is first-listed and the release ties it to income and EPS. The UAP scheme (premature revenue) is a second, separate mechanism; the release does not split the $218.5 million by scheme.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
The Securities and Exchange Commission has filed civil charges against ConAgra Foods, Inc., a diversified international food company headquartered in Omaha, Nebraska, alleging that it engaged in improper, and in certain instances fraudulent, accounting practices during its fiscal years 1999 through 2001. The fraudulent practices alleged involved the misuse of corporate reserves to manipulate reported earnings in fiscal year 1999 and a scheme at its former subsidiary, United Agri-Products (UAP), in 2000 that involved, among other things, improper and premature revenue recognition. Additionally, the complaint alleges that between fiscal years 2002 and 2005, ConAgra's corporate tax department made numerous tax errors, causing the company to improperly account for tax benefits and understate its income tax expense. Between the first quarter of fiscal year 1999 and the third quarter of fiscal year 2001 ConAgra misstated its reported income before income taxes by nearly $218.5 million. As a result of the income tax errors, ConAgra misstated its reported income tax expense by $105 million. The complaint alleges varied misconduct that includes the following: [...] ConAgra fraudulently used an Estimated Liabilities reserve account as a "cookie jar" reserve, using it to offset millions in current period operating expenses. These reductions of excess reserves in 1999 caused ConAgra to overstate its annual reported income by 15% and its earnings per share by over 10 cents per share.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_conagraf_rel20206_b3_e0|input_source|verified_exact|https://www.sec.gov/enforcement-litigation/litigation-releases/lr-20206|] The Securities and Exchange Commission has filed civil charges against ConAgra Foods, Inc., a diversified international food company headquartered in Omaha, Nebraska, alleging that it engaged in improper, and in certain instances fraudulent, accounting practices during its fiscal years 1999 through 2001. The fraudulent practices alleged involved the misuse of corporate reserves to manipulate reported earnings in fiscal year 1999 and a scheme at its former subsidiary, United Agri-Products (UAP), in 2000 that involved, among other things, improper and premature revenue recognition. Additionally, the complaint alleges that between fiscal years 2002 and 2005, ConAgra's corporate tax department made numerous tax errors, causing the company to improperly account for tax benefits and understate its income tax expense. Between the first quarter of fiscal year 1999 and the third quarter of fiscal year 2001 ConAgra misstated its reported income before income taxes by nearly $218.5 million. As a result of the income tax errors, ConAgra misstated its reported income tax expense by $105 million.

The complaint alleges varied misconduct that includes the following:
- [ev_case_conagraf_rel20206_b3_e1|input_source|verified_exact|https://www.sec.gov/enforcement-litigation/litigation-releases/lr-20206|] ConAgra fraudulently used an Estimated Liabilities reserve account as a "cookie jar" reserve, using it to offset millions in current period operating expenses. These reductions of excess reserves in 1999 caused ConAgra to overstate its annual reported income by 15% and its earnings per share by over 10 cents per share.

## ex_case_dieboldi_aaer3137_b3_t3_es_07 (task3) - Diebold, Incorporated
- automated flags: none
- proposed label: `EARNINGS_SMOOTHING` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Outside the preferred 2011-2025 date range. 'Opportunity lists' closed the gap to analyst forecasts using bill-and-hold revenue, reserves and accruals, and delayed or capitalized expenses; the complaint also says 'Diebold also used cookie jar reserves to manage earnings.' Restated in the FY2007 10-K filed 2008-09-30 (linked). The scheme is defined by the forecast gap and uses reserves. Bill-and-hold revenue is the first-listed mechanism; per-mechanism totals are not stated.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This action concerns an earnings management fraud by Diebold, Incorporated ("Diebold"), an Ohio corporation that manufactures and sells automated teller machines ("ATMs"), bank security systems, and electronic voting machines. From at least 2002 to 2007, Diebold engaged in fraudulent accounting practices in order to inflate earnings to meet forecasts. These practices included (i) improper use of "bill and hold" accounting; (ii) recognition of revenue on a lease agreement subject to a side buy-back agreement; (iii) manipulating reserves and accruals; (iv) improperly delaying and capitalizing expenses; and (v) writing up the value of used inventory. 2. As a result of these practices, Diebold filed at least 40 annual, quarterly, and current reports with the Commission, and issued dozens of press releases, that contained material misstatements and omissions concerning the company's financial performance. Diebold's improper, and in many instances fraudulent, accounting practices misstated the company's reported pre-tax earnings by at least $127 million. To correct the recent misstatements, on September 30, 2008, Diebold restated its financial statements for the years 2003 through 2006, and the first quarter of 2007, in its Form 10-K for 2007. 3. By engaging in the practices and transactions alleged in this Complaint, Diebold violated Sections lOeb), 13(a), 13(b)(2)(A) and 13(b)(2)(B) of the Securities Exchange Act of 1934 ("Exchange Act") [15 U.S.c.§§ 78j(b), 78m(a), 78m(b)(2)(A), and 78m(b)(2)(B)] and Rules lOb-5, 12b-20, 13a-l, 13a-ll, and 13a-13 thereunder [17 C.F.R. §§ 240.lOb-5, 240. 12b-20, 240.13a-l, 240.13a-ll, and 240.13a-13]. 4. The Commission seeks entry of a final judgment permanently enjoining Diebold from further violations of these federal securities laws and imposing a civil monetary penalty. JURISDICTION AND VENUE 5. This Court has jurisdiction over this matter pursuant to Exchange Act Sections 21 and 27 [15 U.S.C. §§ 78u and 78aa]. [...] During the relevant time period, Diebold regularly manipulated earnings to meet forecasts. As quarters came to a close, Diebold's financial management received "flash reports," 2 sometimes on a daily basis, comparing Diebold's actual earnings to analyst earnings forecasts, which certain Diebold management often referred to as "required" or "necessary" earnings. 9. Toward the end of certain quarters,the company's financial management prepared "opportunity lists" of ways to close the gap between the company's actual financial results and analyst forecasts. While some items on the "opportunity lists" represented legitimate business opportunities, others were fraudulent accounting transactions designed to improperly recognize revenue or otherwise inflate Diebold's financial performance. As described below, these fraudulent accounting practices included, but were not limited to, (i) improper use of "bill and hold" accounting; (ii)recognitionof revenue on a lease agreement subject to a side buy-back agreement; (iii) manipulating reserves and accruals; (iv) improperly delaying and capitalizing expenses; and (v) writing up the value of used inventory.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_dieboldi_aaer3137_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/complaints/2010/comp21543-diebold.pdf|page 1] 1. This action concerns an earnings management fraud by Diebold, Incorporated
("Diebold"), an Ohio corporation that manufactures and sells automated teller machines
("ATMs"), bank security systems, and electronic voting machines. From at least 2002 to 2007,
Diebold engaged in fraudulent accounting practices in order to inflate earnings to meet forecasts.
These practices included (i) improper use of "bill and hold" accounting; (ii) recognition of
revenue on a lease agreement subject to a side buy-back agreement; (iii) manipulating reserves
and accruals; (iv) improperly delaying and capitalizing expenses; and (v) writing up the value of
used inventory.
2. As a result of these practices, Diebold filed at least 40 annual, quarterly, and
current reports with the Commission, and issued dozens of press releases, that contained material
misstatements and omissions concerning the company's financial performance. Diebold's
improper, and in many instances fraudulent, accounting practices misstated the company's
reported pre-tax earnings by at least $127 million. To correct the recent misstatements, on 
September 30, 2008, Diebold restated its financial statements for the years 2003 through 2006,
and the first quarter of 2007, in its Form 10-K for 2007.
3. By engaging in the practices and transactions alleged in this Complaint, Diebold
violated Sections lOeb), 13(a), 13(b)(2)(A) and 13(b)(2)(B) of the Securities Exchange Act of
1934 ("Exchange Act") [15 U.S.c.§§ 78j(b), 78m(a), 78m(b)(2)(A), and 78m(b)(2)(B)] and
Rules lOb-5, 12b-20, 13a-l, 13a-ll, and 13a-13 thereunder [17 C.F.R. §§ 240.lOb-5,
240. 12b-20, 240.13a-l, 240.13a-ll, and 240.13a-13].
4. The Commission seeks entry of a final judgment permanently enjoining Diebold
from further violations of these federal securities laws and imposing a civil monetary penalty.
JURISDICTION AND VENUE
5. This Court has jurisdiction over this matter pursuant to Exchange Act Sections 21
and 27 [15 U.S.C. §§ 78u and 78aa].
- [ev_case_dieboldi_aaer3137_b3_e1|input_source|verified_exact|https://www.sec.gov/files/litigation/complaints/2010/comp21543-diebold.pdf|page 2] During the relevant time period, Diebold regularly manipulated earnings to meet
forecasts. As quarters came to a close, Diebold's financial management received "flash reports,"
2
 
sometimes on a daily basis, comparing Diebold's actual earnings to analyst earnings forecasts,
which certain Diebold management often referred to as "required" or "necessary" earnings.
9. Toward the end of certain quarters,the company's financial management
prepared "opportunity lists" of ways to close the gap between the company's actual financial
results and analyst forecasts. While some items on the "opportunity lists" represented legitimate
business opportunities, others were fraudulent accounting transactions designed to improperly
recognize revenue or otherwise inflate Diebold's financial performance. As described below,
these fraudulent accounting practices included, but were not limited to, (i) improper use of "bill
and hold" accounting; (ii)recognitionof revenue on a lease agreement subject to a side buy-back
agreement; (iii) manipulating reserves and accruals; (iv) improperly delaying and capitalizing
expenses; and (v) writing up the value of used inventory.

## ex_case_federaln_aaer2433_b3_t3_es_09 (task3) - Federal National Mortgage Association (Fannie Mae)
- automated flags: none
- proposed label: `EARNINGS_SMOOTHING` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Outside the preferred 2011-2025 date range. SFAS 91 amortization and hedge accounting misapplied to show stable earnings growth and hit the EPS bonus target. Fannie Mae registered with the SEC in 2003, so FY1998-FY2001 reports are not on EDGAR; the first EDGAR 10-K is FY2002. Restated in the FY2004 10-K filed 2006-12-06 (linked). Quote checked on the sec.gov release page. The release says the violations portrayed stable earnings growth and hit the forecast and bonus targets. The largest stated amount relates to hedge-accounting misapplication.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
On May 23, 2006, the Commission filed a settled enforcement proceeding charging the Federal National Mortgage Association ("Fannie Mae"), a shareholder-owned government-sponsored enterprise, with fraudulent accounting in violation of the anti-fraud, books and records, internal controls and reporting provisions of the Securities Exchange Act of 1934 (the "Exchange Act") and the anti-fraud provisions of the Securities Act of 1933 (the "Securities Act"). In a related proceeding, the Office of Federal Housing Enterprise Oversight ("OFHEO") reached a settlement with Fannie Mae. As a result of its settlement with both OFHEO and the Commission, Fannie Mae will pay a total civil penalty of $400 million to the U.S. government. The Commission filed a lawsuit in the United States District Court for the District of Columbia charging Fannie Mae with violations of Sections 10(b), 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 10b-5, 12b-20, 13a-1, 13a-11, and 13a-13 thereunder; and violations of Sections 17(a)(2) and (3) of the Securities Act. Without admitting or denying the Commission's allegations, Fannie Mae consented to the entry of a final judgment in the Commission's federal lawsuit enjoining Fannie Mae from further violations. In its federal court Complaint, the Commission charged that, between 1998 and 2004, Fannie Mae engaged in a financial fraud involving multiple violations of Generally Accepted Accounting Principles ("GAAP") in connection with the preparation of its annual and quarterly financial statements. These violations had the effect, among other things, of falsely portraying stable earnings growth and reduced income statement volatility, and - for year-ended 1998 - of maximizing bonuses and achieving forecasted earnings.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_federaln_aaer2433_b3_e0|input_source|verified_exact|https://www.sec.gov/enforcement-litigation/litigation-releases/lr-19710|] On May 23, 2006, the Commission filed a settled enforcement proceeding charging the Federal National Mortgage Association ("Fannie Mae"), a shareholder-owned government-sponsored enterprise, with fraudulent accounting in violation of the anti-fraud, books and records, internal controls and reporting provisions of the Securities Exchange Act of 1934 (the "Exchange Act") and the anti-fraud provisions of the Securities Act of 1933 (the "Securities Act"). In a related proceeding, the Office of Federal Housing Enterprise Oversight ("OFHEO") reached a settlement with Fannie Mae. As a result of its settlement with both OFHEO and the Commission, Fannie Mae will pay a total civil penalty of $400 million to the U.S. government.

The Commission filed a lawsuit in the United States District Court for the District of Columbia charging Fannie Mae with violations of Sections 10(b), 13(a), 13(b)(2)(A), and 13(b)(2)(B) of the Exchange Act and Rules 10b-5, 12b-20, 13a-1, 13a-11, and 13a-13 thereunder; and violations of Sections 17(a)(2) and (3) of the Securities Act. Without admitting or denying the Commission's allegations, Fannie Mae consented to the entry of a final judgment in the Commission's federal lawsuit enjoining Fannie Mae from further violations.

In its federal court Complaint, the Commission charged that, between 1998 and 2004, Fannie Mae engaged in a financial fraud involving multiple violations of Generally Accepted Accounting Principles ("GAAP") in connection with the preparation of its annual and quarterly financial statements. These violations had the effect, among other things, of falsely portraying stable earnings growth and reduced income statement volatility, and - for year-ended 1998 - of maximizing bonuses and achieving forecasted earnings.

## ex_case_fluorcor_rel3498292_b3_t3_ed_11 (task3) - Fluor Corporation
- automated flags: none
- proposed label: `EXPENSE_DEFERRAL` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Known project costs left out of cost forecasts, delaying loss recognition. Restated FY2016-Q3 2019 in the FY2019 10-K filed 2020-09-25 (linked). The order says the costs were 'known or should have been known' and the loss was delayed. Cost-to-complete forecasts are estimate inputs.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This matter involves deficiencies in Fluor’s accounting over a period of years for two fixed-price construction projects on which Fluor carried a risk of cost overruns with respect to work within the contract’s scope. Fluor bid on these projects, relying on overly optimistic cost and timing estimates. Following each project’s contract award, Fluor experienced cost overruns that worsened over time. Yet, Fluor failed to maintain a system of internal accounting controls sufficient to account for these contracts in accordance with U.S. Generally Accepted Accounting Principles (“GAAP”). These failings resulted in inaccurate books and records and ultimately in materially misstated financial statements included in periodic reports filed with the SEC. 2. In August 2019, Fluor announced $714 million in pre-tax charges stemming from an “operational and strategic review” of sixteen projects. These included a project requiring Fluor to validate and complete the design and to build a one-of-a-kind U.S. Army facility for manufacturing nitrocellulose, an ammunition propellant, (“Radford” or the “Radford Project”), and a project requiring Fluor to design and build a Floating Production Storage and Offloading (“FPSO”) facility for delivery to the Penguins oil and gas field located in the North Sea (“Penguins” or the “Penguins Project”). [...] Fluor continued to delay reporting the project’s loss this quarter, and the exclusion of costs that were known or should have been known from the forecasts for the Penguins Project led to misstated books and records in the third quarter of 2018. The most likely forecast at the time showed a loss of $19.8 million, as Fluor subsequently amended its financial statements to reflect in the Restatement.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_fluorcor_rel3498292_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2023/34-98292.pdf|page 2] 1. This matter involves deficiencies in Fluor’s accounting over a period of years for
two fixed-price construction projects on which Fluor carried a risk of cost overruns with respect to
work within the contract’s scope.  Fluor bid on these projects, relying on overly optimistic cost and
timing estimates.  Following each project’s contract award, Fluor experienced cost overruns that
worsened over time.  Yet, Fluor failed to maintain a system of internal accounting controls
sufficient to account for these contracts in accordance with U.S. Generally Accepted Accounting
Principles (“GAAP”).  These failings resulted in inaccurate books and records and ultimately in
materially misstated financial statements included in periodic reports filed with the SEC.

2. In August 2019, Fluor announced $714 million in pre-tax charges stemming from an
“operational and strategic review” of sixteen projects.  These included a project requiring Fluor to
validate and complete the design and to build a one-of-a-kind U.S. Army facility for manufacturing
nitrocellulose, an ammunition propellant, (“Radford” or the “Radford Project”), and a project
requiring Fluor to design and build a Floating Production Storage and Offloading (“FPSO”) facility
for delivery to the Penguins oil and gas field located in the North Sea (“Penguins” or the “Penguins
Project”).
- [ev_case_fluorcor_rel3498292_b3_e1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2023/34-98292.pdf|page 7] Fluor continued to delay reporting the project’s loss
this quarter, and the exclusion of costs that were known or should have been known from the
forecasts for the Penguins Project led to misstated books and records in the third quarter of 2018.
The most likely forecast at the time showed a loss of $19.8 million, as Fluor subsequently amended
its financial statements to reflect in the Restatement.

## ex_case_fultonfi_aaer4174_b3_t3_es_01 (task3) - Fulton Financial Corporation
- automated flags: none
- proposed label: `EARNINGS_SMOOTHING` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: SEC EPS Initiative case: an unsupported MSR valuation allowance was held for two quarters and released in Q1 2017, the quarter it lifted EPS to consensus. No restatement (Fulton 8-K). Small amount.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. Fulton Financial Corporation (“Fulton”) is a financial holding company that operates regional banks in the mid-Atlantic. From late 2016 through mid-2017 (the “Relevant Period”), Fulton made material misrepresentations and omissions in its public filings and failed to maintain accurate books and records and sufficient internal accounting controls. Specifically, Fulton’s public filings during the Relevant Period inaccurately described the process that Fulton used to value its mortgage servicing rights (“MSR”) asset and determine its MSR valuation allowance. 2. Over two quarters, Fulton departed from its stated valuation practices and maintained a $1.3 million MSR valuation allowance that was not supported by its publicly disclosed MSR valuation process and then belatedly reversed the allowance in the following quarter, which increased its earnings per share (“EPS”) by a penny at a time when it otherwise would have fallen short of analyst consensus expectations. Taken together, Fulton’s disclosures during the Relevant Period misrepresented both the role played by Fulton’s management and by a third-party expert in valuing the MSRs. The disclosures also inaccurately presented the company’s quarter-over-quarter financial performance. 3. In addition, Fulton failed to devise and maintain a sufficient system of internal accounting controls related to its closing process, use of a third-party valuation expert in its fair value analysis, management’s review for reasonableness of the inputs to a third-party expert’s discounted cash flow analysis, and the documentation and review of proposed but unrecorded accounting adjustments. Fulton also maintained inaccurate books and records that reflected an erroneous valuation allowance over two quarters that was $1.3 million higher than it would have been had Fulton followed its disclosed valuation process.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_fultonfi_aaer4174_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2020/34-90017.pdf|page 2] 1. Fulton Financial Corporation (“Fulton”) is a financial holding company that
operates regional banks in the mid-Atlantic.  From late 2016 through mid-2017 (the “Relevant
Period”), Fulton made material misrepresentations and omissions in its public filings and failed to
maintain accurate books and records and sufficient internal accounting controls.  Specifically,
Fulton’s public filings during the Relevant Period inaccurately described the process that Fulton
used to value its mortgage servicing rights (“MSR”) asset and determine its MSR valuation
allowance.

2. Over two quarters, Fulton departed from its stated valuation practices and
maintained a $1.3 million MSR valuation allowance that was not supported by its publicly
disclosed MSR valuation process and then belatedly reversed the allowance in the following
quarter, which increased its earnings per share (“EPS”) by a penny at a time when it otherwise
would have fallen short of analyst consensus expectations.  Taken together, Fulton’s disclosures
during the Relevant Period misrepresented both the role played by Fulton’s management and by a
third-party expert in valuing the MSRs.  The disclosures also inaccurately presented the company’s
quarter-over-quarter financial performance.

3. In addition, Fulton failed to devise and maintain a sufficient system of internal
accounting controls related to its closing process, use of a third-party valuation expert in its fair
value analysis, management’s review for reasonableness of the inputs to a third-party expert’s
discounted cash flow analysis, and the documentation and review of proposed but unrecorded
accounting adjustments.  Fulton also maintained inaccurate books and records that reflected an
erroneous valuation allowance over two quarters that was $1.3 million higher than it would have
been had Fulton followed its disclosed valuation process.

## ex_case_generalc_aaer3840_b3_t3_ed_16 (task3) - General Cable Corporation
- automated flags: none
- proposed label: `EXPENSE_DEFERRAL` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: False inventory entries at the Brazil subsidiary hid missing copper, so the loss never reached cost of sales; segment executives concealed it once told (known loss not recorded). Restated in March 2013 (10-K/A for FY2011 filed 2013-03-01, linked). Company charges are reporting, books-and-records and controls (no fraud charge). Known losses were hidden in inventory and actively concealed by the segment CEO and CFO. The origin is theft at a subsidiary covered up by local staff, not a company plan to manage earnings.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This matter concerns improper inventory accounting and disclosure violations by GCC, a global manufacturer of copper, aluminum, and fiber optic wire and cable products based in Highland Heights, Kentucky. 2. From 2008 to the second quarter of 2012, GCC materially misstated its financial statements due to improper inventory accounting at its Brazil subsidiary that went undetected due to the company’s internal accounting controls failures. During this period, certain Brazilian accounting employees manipulated the company’s accounting systems, which GCC executives knew were highly manual and presented financial reporting risks, by entering false entries for inventory values to cover up missing copper inventory from the subsidiary’s manufacturing plants. When the improper accounting was reported to GCC’s then-Rest of World (“ROW”) segment Chief Executive Officer and Chief Financial Officer in January 2012, they actively concealed the inventory overstatement from GCC’s executive management. Instead, the ROW CEO and ROW CFO overrode internal accounting controls and issued or passed on directives to employees to destroy documents about the missing inventory, signed false sub-certifications of financial statements, and failed to take corrective action to ensure that the accounting errors did not continue. 3. In October 2012, GCC announced that it had identified these inventory accounting issues, and in March 2013, GCC restated its financial statements from 2008 to the second quarter of 2012. During this period, the missing inventory in Brazil caused GCC to materially overstate its inventory by $46.7 million and overstate its net income available to common shareholders by 21.6%, 11.3%, and 29.8% for the annual periods ended December 31, 2011, 2010, and 2009, and 8.8% and 13.8% for the quarterly periods ended June 30 and March 31, 2012, respectively. Respondent 4. GCC is a publicly traded company headquartered in Highland Heights, Kentucky. [...] For the years ended December 31, 2011, 2010, 2009, and 2008, and for the three months ended March 30, 2012 and six months ended June 29, 2012, cost of sales was understated by $17.9 million, $8.3 million, $5.6 million, $7.1 million, $2.7 million and $6.2 million, respectively. As of December 31, 2011, 2010, 2009 and 2008, March 30, 2012 and June 29, 2012 inventory balances were overstated by $40.0 million, $27.0 million, $17.4 million, $8.7 million, $43.7 million, and $43.5 million, respectively. In addition, due to accounting errors at one of the Brazilian facilities that occurred before GCC’s acquisition of PDIC in 2007, GCC also overstated inventory in its allocation of the purchase price among assets acquired, resulting in an understatement of goodwill. The understated goodwill and overstated inventory associated with the acquisition of PDIC in the fourth quarter of 2007 was $3.4 million.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_generalc_aaer3840_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2016/34-79702.pdf|page 2] 1. This matter concerns improper inventory accounting and disclosure violations by
GCC, a global manufacturer of copper, aluminum, and fiber optic wire and cable products based in
Highland Heights, Kentucky.
2. From 2008 to the second quarter of 2012, GCC materially misstated its financial
statements due to improper inventory accounting at its Brazil subsidiary that went undetected due
to the company’s internal accounting controls failures.  During this period, certain Brazilian
accounting employees manipulated the company’s accounting systems, which GCC executives
knew were highly manual and presented financial reporting risks, by entering false entries for
inventory values to cover up missing copper inventory from the subsidiary’s manufacturing plants.
When the improper accounting was reported to GCC’s then-Rest of World (“ROW”) segment
Chief Executive Officer and Chief Financial Officer in January 2012, they actively concealed the
inventory overstatement from GCC’s executive management.  Instead, the ROW CEO and ROW
CFO overrode internal accounting controls and issued or passed on directives to employees to
destroy documents about the missing inventory, signed false sub-certifications of financial
statements, and failed to take corrective action to ensure that the accounting errors did not
continue.
3. In October 2012, GCC announced that it had identified these inventory accounting
issues, and in March 2013, GCC restated its financial statements from 2008 to the second quarter
of 2012.  During this period, the missing inventory in Brazil caused GCC to materially overstate its
inventory by $46.7 million and overstate its net income available to common shareholders by
21.6%, 11.3%, and 29.8% for the annual periods ended December 31, 2011, 2010, and 2009, and
8.8% and 13.8% for the quarterly periods ended June 30 and March 31, 2012, respectively.
Respondent
4. GCC is a publicly traded company headquartered in Highland Heights, Kentucky.
- [ev_case_generalc_aaer3840_b3_e1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2016/34-79702.pdf|page 3] For the years ended December 31, 2011, 2010, 2009, and
2008, and for the three months ended March 30, 2012 and six months ended June 29, 2012, cost of
sales was understated by $17.9 million, $8.3 million, $5.6 million, $7.1 million, $2.7 million and
$6.2 million, respectively.  As of December 31, 2011, 2010, 2009 and 2008, March 30, 2012 and
June 29, 2012 inventory balances were overstated by $40.0 million, $27.0 million, $17.4 million,
$8.7 million, $43.7 million, and $43.5 million, respectively.  In addition, due to accounting errors
at one of the Brazilian facilities that occurred before GCC’s acquisition of PDIC in 2007, GCC
also overstated inventory in its allocation of the purchase price among assets acquired, resulting in
an understatement of goodwill.  The understated goodwill and overstated inventory associated with
the acquisition of PDIC in the fourth quarter of 2007 was $3.4 million.

## ex_case_generale_aaer4194_b3_t3_nd_02 (task3) - General Electric Company
- automated flags: none
- proposed label: `NARRATIVE_DISTORTION` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: GE described Power earnings and cash growth without disclosing that they came from reduced cost estimates on long-term service agreements and factoring of receivables with GE Capital. No restatement. The charged failure is the misleading description of where earnings came from. The earnings themselves came from reduced cost estimates.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
GE, a large publicly-traded company that operates a number of lines of business, failed to disclose material information to investors related to two of its key reportable segments during the period from 2015 through 2017. First, GE failed to disclose to investors information concerning the nature of its reported profit growth in its power business and $2.5 billion in reported cash collections. Second, from the third quarter of 2015 through the first quarter of 2017, GE failed to disclose to investors worsening trends in its insurance business and the potential for substantial losses. GE’s insurance business ultimately incurred a $9.5 billion pre-tax charge against GE’s earnings for the fourth quarter of 2017 and required capital contributions by GE of approximately $15 billion over seven years to fund expected future insurance claims. GE’s power business (known as GE Power) manufactures gas turbines and earns revenue, among other ways, by selling these power turbines to power plant operators and entering agreements to service the turbines for customers in the future. GE failed to disclose that more than one quarter of GE Power’s reported profits in 2016 and almost half of its reported profits in the first three quarters of 2017 resulted from reductions in estimates of the cost to complete its multi- year agreements to provide repairs and service for customers’ power turbines. Under GE’s accounting method, these reductions in cost estimates resulted in large revenue and earnings increases in the period in which the estimates were changed. In public disclosures, GE misled investors by describing its Power segment profits without explaining that more than $1.4 billion in 2016 and $1.1 billion in the first three quarters of 2017 stemmed from reductions in cost estimates.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_generale_aaer4194_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2020/33-10899.pdf|page 2] GE, a large publicly-traded company that operates a number of lines of business, failed to
disclose material information to investors related to two of its key reportable segments during the
period from 2015 through 2017.  First, GE failed to disclose to investors information concerning
the nature of its reported profit growth in its power business and $2.5 billion in reported cash
collections.  Second, from the third quarter of 2015 through the first quarter of 2017, GE failed to
disclose to investors worsening trends in its insurance business and the potential for substantial
losses.  GE’s insurance business ultimately incurred a $9.5 billion pre-tax charge against GE’s
earnings for the fourth quarter of 2017 and required capital contributions by GE of approximately
$15 billion over seven years to fund expected future insurance claims.

 GE’s power business (known as GE Power) manufactures gas turbines and earns revenue,
among other ways, by selling these power turbines to power plant operators and entering
agreements to service the turbines for customers in the future.  GE failed to disclose that more than
one quarter of GE Power’s reported profits in 2016 and almost half of its reported profits in the
first three quarters of 2017 resulted from reductions in estimates of the cost to complete its multi-
year agreements to provide repairs and service for customers’ power turbines.  Under GE’s
accounting method, these reductions in cost estimates resulted in large revenue and earnings
increases in the period in which the estimates were changed.  In public disclosures, GE misled
investors by describing its Power segment profits without explaining that more than $1.4 billion in
2016 and $1.1 billion in the first three quarters of 2017 stemmed from reductions in cost estimates.

## ex_case_granitec_rel2022150_b3_t3_ed_13 (task3) - Granite Construction Incorporated
- automated flags: none
- proposed label: `EXPENSE_DEFERRAL` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Expected cost increases on construction projects deferred, inflating margins under percentage-of-completion. Restated Q1 2018-Q3 2019 in the FY2019 10-K filed 2021-02-22 (linked). The complaint says known cost increases were deliberately deferred. The vehicle is the estimate of total project cost; the effect is booked as overstated revenue.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This case involves financial reporting and accounting fraud carried out by a former executive at Granite Construction, Incorporated (“Granite”), an infrastructure-construction company based in Watsonville, California. From 2017 until his departure in October 2019, Dale Swanberg served as the group leader and senior vice president for Granite’s largest civil engineering projects, which included the construction of highways, bridges, and mass transit centers. During that time, Swanberg faced demands within Granite to turn around the flagging performance and improve the Case 5:22-cv-04857 Document 1 Filed 08/25/22 Page 1 of 12 [...] Swanberg’s scheme to manipulate profit margins and defer the recognition of expected cost increases led to Granite materially misstating its financial results. In particular, Granite materially overstated its revenue by approximately $62 million over several quarters of 2017 and 2018, and materially understated its revenue in other quarters of 2018 and 2019. After Swanberg’s scheme was publicly disclosed, the price of Granite’s stock cratered. From October 2019 to March 2020, Granite stock price declined from a high of almost $35 per share to a low of approximately $12 per share. 4. Based on the foregoing, Granite, through Swanberg, violated the antifraud provisions of the federal securities laws. Specifically, Granite violated 17(a) of the Securities Act of 1933 (“Securities Act”) [15 U.S.C. § 77q(a)]; Section 10(b) of the Securities Exchange Act of 1934 (“Exchange Act”) [15 U.S.C. § 78j(b)] and Rule 10b-5 thereunder [17 C.F.R. § 240.10b-5]. Granite also violated Sections 13(a), 13(b)(2)(A) and 13(b)(2)(B) of the Exchange Act [15 U.S.C. §§ 78m(a), 78m(b)(2)(A), and 78m(b)(2)(B)] and Rules 12b-20, 13a-1, 13a-11, and 13a-13 thereunder [17 C.F.R.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_granitec_rel2022150_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/complaints/2022/comp-pr2022-150-granite.pdf|page 1] 1. This case involves financial reporting and accounting fraud carried out by a former
executive at Granite Construction, Incorporated (“Granite”), an infrastructure-construction company
based in Watsonville, California.  From 2017 until his departure in October 2019, Dale Swanberg
served as the group leader and senior vice president for Granite’s largest civil engineering projects,
which included the construction of highways, bridges, and mass transit centers.  During that time,
Swanberg faced demands within Granite to turn around the flagging performance and improve the
Case 5:22-cv-04857   Document 1   Filed 08/25/22   Page 1 of 12
- [ev_case_granitec_rel2022150_b3_e1|input_source|verified_exact|https://www.sec.gov/files/litigation/complaints/2022/comp-pr2022-150-granite.pdf|page 2] Swanberg’s scheme to manipulate profit margins and defer the recognition of expected
cost increases led to Granite materially misstating its financial results.  In particular, Granite
materially overstated its revenue by approximately $62 million over several quarters of 2017 and
2018, and materially understated its revenue in other quarters of 2018 and 2019.  After Swanberg’s
scheme was publicly disclosed, the price of Granite’s stock cratered.  From October 2019 to March
2020, Granite stock price declined from a high of almost $35 per share to a low of approximately $12
per share.
4. Based on the foregoing, Granite, through Swanberg, violated the antifraud provisions
of the federal securities laws.  Specifically, Granite violated 17(a) of the Securities Act of 1933
(“Securities Act”) [15 U.S.C. § 77q(a)]; Section 10(b) of the Securities Exchange Act of 1934
(“Exchange Act”) [15 U.S.C. § 78j(b)] and Rule 10b-5 thereunder [17 C.F.R. § 240.10b-5].  Granite
also violated Sections 13(a), 13(b)(2)(A) and 13(b)(2)(B) of the Exchange Act [15 U.S.C. §§ 78m(a),
78m(b)(2)(A), and 78m(b)(2)(B)] and Rules 12b-20, 13a-1, 13a-11, and 13a-13 thereunder [17 C.F.R.

## ex_case_healthca_aaer4244_b3_t3_ed_01 (task3) - Healthcare Services Group, Inc.
- automated flags: none
- proposed label: `EXPENSE_DEFERRAL` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Loss contingency on the Irizarry wage-and-hour cases was probable and estimable no later than Q1 2014 but not accrued (known liability not accrued). No restatement found in EDGAR (no 10-K/A). The booked mechanism is a missing accrual, not a reserve built and released. SEC EPS Initiative case; the order says accruing would have missed consensus EPS.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This matter involves the failure of Healthcare Services Group, Inc. (“HCSG”) to properly accrue for or disclose loss contingencies relating to pending civil litigation in violation of generally accepted accounting principles (“GAAP”), resulting in the reporting of inflated net income and earnings per share (“EPS”) in certain periods. From 2014 to 2015, HCSG was facing a series of large class- and collective-action lawsuits filed on behalf of HCSG employees in state and federal courts, alleging the company had violated state and federal wage-and-hour labor laws. HCSG agreed to seek out-of-court settlements with plaintiffs in these lawsuits, and ultimately submitted settlement agreements to the applicable courts for preliminary and final approval. However, John C. Shea (“Shea”), HCSG’s then-Chief Financial Officer, did not direct the accrual for and disclosure of the loss contingencies for those settlements as required by GAAP, resulting in HCSG’s misstatement of net income and EPS that did not accurately reflect the company’s underlying performance in multiple quarters. 2. Had HCSG properly recorded the financial impact of the loss contingencies at the time they were probable and reasonably estimable, the company would have reported lower EPS and missed research analysts’ consensus EPS estimates in many of the applicable quarters, 2 Rule 102(e)(1)(iii) provides, in pertinent part, that: The Commission may . . . deny, temporarily or permanently, the privilege of appearing or practicing before it . . . to any person who is found…to have willfully violated, or willfully aided and abetted the violation of any provision of the Federal securities laws or the rules and regulations thereunder. [...] HCSG, however, did not accrue for the loss contingency related to the settlement of the Irizarry cases even though the loss was both probable and reasonably estimable no later than Q1 2014. Based on the information available at the time, Shea was aware that, like the other California employment class actions that HCSG had settled in 2013, HCSG intended to settle the Irizarry cases instead of continuing to litigate them. Shea also knew that HCSG would likely incur a liability between $2.5 million and $3 million under the out-of-court settlement, depending on the amount of claims submitted by class members. Shea determined that no amount for this loss contingency was probable or reasonably estimable because the Irizarry settlement claims process was not complete, and the settlement had not received final court approval at the time. Shea also did not maintain any documentation of any purported analysis under ASC 450 of a litigation loss contingency.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_healthca_aaer4244_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2021/33-10967.pdf|page 2] 1. This matter involves the failure of Healthcare Services Group, Inc. (“HCSG”) to
properly accrue for or disclose loss contingencies relating to pending civil litigation in violation of
generally accepted accounting principles (“GAAP”), resulting in the reporting of inflated net
income and earnings per share (“EPS”) in certain periods.  From 2014 to 2015, HCSG was facing a
series of large class- and collective-action lawsuits filed on behalf of HCSG employees in state and
federal courts, alleging the company had violated state and federal wage-and-hour labor laws.
HCSG agreed to seek out-of-court settlements with plaintiffs in these lawsuits, and ultimately
submitted settlement agreements to the applicable courts for preliminary and final approval.
However, John C. Shea (“Shea”), HCSG’s then-Chief Financial Officer, did not direct the accrual
for and disclosure of the loss contingencies for those settlements as required by GAAP, resulting in
HCSG’s misstatement of net income and EPS that did not accurately reflect the company’s
underlying performance in multiple quarters.

2. Had HCSG properly recorded the financial impact of the loss contingencies at the
time they were probable and reasonably estimable, the company would have reported lower EPS
and missed research analysts’ consensus EPS estimates in many of the applicable quarters,

2  Rule 102(e)(1)(iii) provides, in pertinent part, that:

 The Commission may . . . deny, temporarily or permanently, the privilege of appearing or practicing before
it . . . to any person who is found…to have willfully violated, or willfully aided and abetted the violation of
any provision of the Federal securities laws or the rules and regulations thereunder.
- [ev_case_healthca_aaer4244_b3_e1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2021/33-10967.pdf|page 5] HCSG, however, did not accrue for the loss contingency related to the settlement of
the Irizarry cases even though the loss was both probable and reasonably estimable no later than
Q1 2014.  Based on the information available at the time, Shea was aware that, like the other
California employment class actions that HCSG had settled in 2013, HCSG intended to settle the
Irizarry cases instead of continuing to litigate them.  Shea also knew that HCSG would likely incur
a liability between $2.5 million and $3 million under the out-of-court settlement, depending on the
amount of claims submitted by class members.  Shea determined that no amount for this loss
contingency was probable or reasonably estimable because the Irizarry settlement claims process
was not complete, and the settlement had not received final court approval at the time.  Shea also
did not maintain any documentation of any purported analysis under ASC 450 of a litigation loss
contingency.

## ex_case_hpinc_aaer4183_b3_t3_nd_03 (task3) - HP Inc.
- automated flags: none
- proposed label: `NARRATIVE_DISTORTION` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Quarter-end discounts to distributors pulled supplies sales forward to meet targets, and HP described channel inventory with a partial metric without disclosing the practice. No restatement; no booked misstatement named. The finding is the undisclosed known trend and the incomplete channel metric. The practice pulled sales into earlier quarters.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This matter concerns HP’s failure to disclose between November 2015 and June 2016 material information regarding its print supplies channel inventory2 management and sales practices. During that period, certain regional managers at HP undertook undisclosed sales practices to increase quarterly operating profit, leading to an erosion of profit margin and an increase in channel inventory, while failing to disclose known trends and uncertainties associated with the conduct. 2. Beginning in the second fiscal quarter of 2015, certain regional managers at HP used a variety of incentives to accelerate, or “pull-in,” sales that they otherwise expected to materialize in later quarters. In addition to the pull-ins, management in one region sold printing supplies to distributors known to be involved in selling the HP printing supplies outside of their territory (internally described as “gray marketing,” and known in the region as “A-Business”) causing significant margin erosion and cannibalization of HP sales in other regions. 3. Despite the risk that these sales practices could negatively impact HP’s operating profit in future quarters, HP did not disclose to the market during the relevant time period that its use of the pull-ins and A-Business were causing decreased margins and increased channel inventory. HP further failed to disclose facts necessary to make its channel inventory disclosures not misleading, including that the channel inventory metric employed by the company in quarterly earnings calls only included channel inventory held by channel partners to which HP sold directly and not by channel partners further down the distribution chain, thereby disclosing only an incomplete picture of HP’s channel health. 4. In June 2016, HP announced that it was changing its go-to-market model, in part to address the practices described above.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_hpinc_aaer4183_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2020/33-10868.pdf|page 2] 1. This matter concerns HP’s failure to disclose between November 2015 and June
2016 material information regarding its print supplies channel inventory2 management and sales
practices.  During that period, certain regional managers at HP undertook undisclosed sales
practices to increase quarterly operating profit, leading to an erosion of profit margin and an
increase in channel inventory, while failing to disclose known trends and uncertainties associated
with the conduct.
2. Beginning in the second fiscal quarter of 2015, certain regional managers at HP
used a variety of incentives to accelerate, or “pull-in,” sales that they otherwise expected to
materialize in later quarters.  In addition to the pull-ins, management in one region sold printing
supplies to distributors known to be involved in selling the HP printing supplies outside of their
territory (internally described as “gray marketing,” and known in the region as “A-Business”)
causing significant margin erosion and cannibalization of HP sales in other regions.
3. Despite the risk that these sales practices could negatively impact HP’s operating
profit in future quarters, HP did not disclose to the market during the relevant time period that its
use of the pull-ins and A-Business were causing decreased margins and increased channel
inventory.  HP further failed to disclose facts necessary to make its channel inventory disclosures
not misleading, including that the channel inventory metric employed by the company in
quarterly earnings calls only included channel inventory held by channel partners to which HP
sold directly and not by channel partners further down the distribution chain, thereby disclosing
only an incomplete picture of HP’s channel health.
4. In June 2016, HP announced that it was changing its go-to-market model, in part
to address the practices described above.

## ex_case_huroncon_aaer3394_b3_t3_ed_15 (task3) - Huron Consulting Group Inc.
- automated flags: none
- proposed label: `EXPENSE_DEFERRAL` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Payments that selling shareholders of acquired firms redistributed to employees were compensation expense under SAB Topic 5T but were not recorded (expense not recorded). Restated in the 10-K/A filed 2009-08-17 (linked). Company charged with reporting, books-and-records and controls violations only (no fraud charge); the order says the CFO and CAO discussed bonuses while still achieving an acquired unit's gross margin target. The expense was unrecorded and the results were restated. Non-fraud charges; the error is a misapplied SAB rule rather than a concealed deferral.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. Huron Consulting Group Inc. (“Huron” or the “Company”), a provider of financial and operational consulting services, Gary L. Burge (“Burge”), Huron’s former Chief Financial Officer (“CFO”) and Treasurer, and Wayne E. Lipski (“Lipski”), Huron’s former Controller and Chief Accounting Officer (“CAO”), failed to properly record compensation expense for redistributions of sales proceeds by the selling shareholders of four companies that Huron acquired. Due to the improper accounting, Huron’s financial statements for 2006 through 2008 and the first quarter of 2009 were materially misstated. Huron also failed to maintain effective internal controls to ensure the appropriate recording and reporting of those redistributions. Accordingly, Huron violated the reporting, books and records, and internal controls provisions of the Exchange Act, and Burge and Lipski were a cause of Huron’s violations. 2. From May 2005 through July 2008, Huron acquired ten consulting firms, including: Speltz & Weis, LLC (“S&W”); MSGalt & Company, LLC (“Galt”); Wellspring Partners LTD (“WP”); and Callaway Partners, LLC (“Callaway”). The selling shareholders (“SSHs”) of S&W, Galt, WP and Callaway received acquisition sales proceeds from Huron and subsequently redistributed a portion of them to other Huron employees and among themselves (“Redistributions”). Contrary to Generally Accepted Accounting Principles (“GAAP”), Huron did not record compensation expense for these payments. For each of these Redistributions, Huron should have recorded compensation expense because the Redistributions were (1) contingent on the employees’ continued employment with Huron, (2) based on the achievement of personal performance measures, or (3) were not “clearly for a purpose other than compensation.”1
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_huroncon_aaer3394_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2012/34-67472.pdf|page 2] 1. Huron Consulting Group Inc. (“Huron” or the “Company”), a provider of financial
and operational consulting services, Gary L. Burge (“Burge”), Huron’s former Chief Financial
Officer (“CFO”) and Treasurer, and Wayne E. Lipski (“Lipski”), Huron’s former Controller and
Chief Accounting Officer (“CAO”), failed to properly record compensation expense for
redistributions of sales proceeds by the selling shareholders of four companies that Huron acquired.
Due to the improper accounting, Huron’s financial statements for 2006 through 2008 and the first
quarter of 2009 were materially misstated.  Huron also failed to maintain effective internal controls
to ensure the appropriate recording and reporting of those redistributions.  Accordingly, Huron
violated the reporting, books and records, and internal controls provisions of the Exchange Act,
and Burge and Lipski were a cause of Huron’s violations.

2. From May 2005 through July 2008, Huron acquired ten consulting firms, including:
Speltz & Weis, LLC (“S&W”); MSGalt & Company, LLC (“Galt”); Wellspring Partners LTD
(“WP”); and Callaway Partners, LLC (“Callaway”).  The selling shareholders (“SSHs”) of S&W,
Galt, WP and Callaway received acquisition sales proceeds from Huron and subsequently
redistributed a portion of them to other Huron employees and among themselves
(“Redistributions”).  Contrary to Generally Accepted Accounting Principles (“GAAP”), Huron did
not record compensation expense for these payments.  For each of these Redistributions, Huron
should have recorded compensation expense because the Redistributions were (1) contingent on
the employees’ continued employment with Huron, (2) based on the achievement of personal
performance measures, or (3) were not “clearly for a purpose other than compensation.”1

## ex_case_koppersh_aaer4360_b3_t3_nd_01 (task3) - Koppers Holdings Inc.
- automated flags: none
- proposed label: `NARRATIVE_DISTORTION` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Vendor payments delayed past quarter-end so the announced net-debt and leverage targets were met, without disclosing it. No booked expense misstatement is named. The finding is a misleading non-GAAP metric with an undisclosed driver. The action was taken to hit a target, but no reserve or accrual moved.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This matter concerns Koppers’ failure to disclose material information about its debt reduction efforts that rendered statements it made materially misleading during fiscal year 2019. Throughout 2019, Koppers emphasized debt reduction and regularly reported two debt-related non-GAAP financial measures – net debt and net leverage ratio – in its press releases for quarterly earnings which were attached to its Forms 8-K furnished to the Commission at quarterly and year-end, and during its earnings calls.1 In connection with its 2018 year-end press release, Koppers specifically announced that it planned to reduce debt by $80 million during fiscal year 2019. Koppers continued to highlight its debt reduction goal throughout the 2019 fiscal year and announced that it had achieved its goal in its 2019 year-end earnings announcement. 2. As recognized by Koppers, the company’s high debt and leverage were concerning to investors. These measures were also emphasized by analysts who covered Koppers. Koppers itself tracked its debt on a daily basis. 3. However, to achieve its announced debt reduction target, Koppers delayed making material amounts of overdue payments to vendors. For instance, at fiscal year-end 2019, Koppers delayed the payment of approximately $72 million in vendor invoices, which corresponded to over 85% of its reported $81.6 million net debt reduction for 2019. Koppers then paid those past due invoices the week after the end of the reporting period through a drawdown of its revolving line of credit, thereby reversing most of its reported 2019 net debt reduction. Accordingly, Koppers’ net debt reduction was only temporary and was reversed soon after the close of each reporting period of 2019. Without these actions, Koppers would not have achieved the 2019 year-end debt reduction goal it had highlighted to investors.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_koppersh_aaer4360_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2022/33-11129.pdf|page 2] 1. This matter concerns Koppers’ failure to disclose material information about its debt
reduction efforts that rendered statements it made materially misleading during fiscal year 2019.
Throughout 2019, Koppers emphasized debt reduction and regularly reported two debt-related
non-GAAP financial measures – net debt and net leverage ratio – in its press releases for
quarterly earnings which were attached to its Forms 8-K furnished to the Commission at
quarterly and year-end, and during its earnings calls.1 In connection with its 2018 year-end press
release, Koppers specifically announced that it planned to reduce debt by $80 million during
fiscal year 2019. Koppers continued to highlight its debt reduction goal throughout the 2019
fiscal year and announced that it had achieved its goal in its 2019 year-end earnings
announcement.

2. As recognized by Koppers, the company’s high debt and leverage were concerning
to investors. These measures were also emphasized by analysts who covered Koppers. Koppers
itself tracked its debt on a daily basis.

3. However, to achieve its announced debt reduction target, Koppers delayed making
material amounts of overdue payments to vendors. For instance, at fiscal year-end 2019, Koppers
delayed the payment of approximately $72 million in vendor invoices, which corresponded to over
85% of its reported $81.6 million net debt reduction for 2019. Koppers then paid those past due
invoices the week after the end of the reporting period through a drawdown of its revolving line of
credit, thereby reversing most of its reported 2019 net debt reduction. Accordingly, Koppers’ net
debt reduction was only temporary and was reversed soon after the close of each reporting period
of 2019. Without these actions, Koppers would not have achieved the 2019 year-end debt
reduction goal it had highlighted to investors.

## ex_case_logitech_aaer3765_b3_t3_ed_04 (task3) - Logitech International S.A.
- automated flags: none
- proposed label: `EXPENSE_DEFERRAL` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Required Revue inventory write-down postponed out of FY2011 (known loss postponed). Restated FY2011-FY2012 on 2014-11-14 (10-K filed 2014-11-13 for FY2014). Secondary mechanisms: warranty accrual model (ACCOUNTING_ESTIMATE) and unamortized intangibles; the write-down is first-listed and the largest stated amount.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
These proceedings arise out of, and this Order covers, recurring instances of improper accounting in three separate areas at Logitech International, S.A. during a five-year period. The first concerns LOGI’s actions and omissions in fraudulently accounting for the write-down of a failed product in its fiscal year2 2011 (“FY11”) financial statements. The second relates to actions and omissions by LOGI, Michael Doktorczyk, and Sherralyn Bolles concerning the accounting for the Company’s warranty liabilities in the FY12 and FY13 financial statements, and concerning the failure to correct, in the FY13 financial statements, a known error in not amortizing intangibles from a prior acquisition. The third concerns books and records, reporting, and control violations by LOGI pertaining to the Company’s revenue recognition in its Americas region in FY09. Doktorczyk and Bolles, whose employment at LOGI began in July 2011 and July 2012, respectively, were not involved in the first and third areas. [...] At the time it initially filed its FY11 financial statements, LOGI overstated its operating income by $30.7M, i.e., over 27%. If LOGI had properly accounted for Revue- related inventory in May 2011, it would have reported operating income of approximately $112M, far below the lowered guidance of $140M-$150M.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_logitech_aaer3765_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2016/34-77644.pdf|page 2] These proceedings arise out of, and this Order covers, recurring instances of improper
accounting in three separate areas at Logitech International, S.A. during a five-year period.  The first
concerns LOGI’s actions and omissions in fraudulently accounting for the write-down of a failed
product in its fiscal year2 2011 (“FY11”) financial statements.  The second relates to actions and
omissions by LOGI, Michael Doktorczyk, and Sherralyn Bolles concerning the accounting for the
Company’s warranty liabilities in the FY12 and FY13 financial statements, and concerning the
failure to correct, in the FY13 financial statements, a known error in not amortizing intangibles from
a prior acquisition.  The third concerns books and records, reporting, and control violations by
LOGI pertaining to the Company’s revenue recognition in its Americas region in FY09.
Doktorczyk and Bolles, whose employment at LOGI began in July 2011 and July 2012,
respectively, were not involved in the first and third areas.
- [ev_case_logitech_aaer3765_b3_e1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2016/34-77644.pdf|page 7] At the
time it initially filed its FY11 financial statements, LOGI overstated its operating
income by $30.7M, i.e., over 27%.  If LOGI had properly accounted for Revue-
related inventory in May 2011, it would have reported operating income of
approximately $112M, far below the lowered guidance of $140M-$150M.

## ex_case_monsanto_aaer3741_b3_t3_ed_05 (task3) - Monsanto Company
- automated flags: none
- proposed label: `REVENUE_TIMING` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Customer rebate program costs that belonged to the sale period were recorded in a later year. Restated 2009-2010 10-Ks on 2011-11-14 (10-K/A for FY2010 linked). Rebate costs pushed into a later year (known liability not accrued). These are customer rebates, which are contra-revenue under ASC 605-50. The order says 'As a result of the improper accounting, Monsanto met consensus earnings-per-share analyst estimates for fiscal year 2009'.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. Monsanto is an agricultural seed and chemical company that manufactures and sells glyphosate, a herbicide, under the trade name “Roundup.” During fiscal years 2009, 2010, and 2011,2 Monsanto improperly accounted for millions of dollars of rebates offered to Roundup distributors and retailers in the U.S. and Canada to incent them to purchase Roundup. Monsanto also improperly accounted for rebate payments to Roundup customers in Canada, France, and Germany as selling, general, and administrative expenses (“SG&A”) rather than rebates, which boosted Roundup gross profit in those countries. Monsanto did not have sufficient internal accounting controls to identify and properly account for rebate payments promised to customers. 2. As a result, Monsanto materially misstated its consolidated earnings, and its revenues and earnings for its Roundup business lines,3 in its periodic reports filed with the Commission for fiscal years 2009, 2010, and 2011.4 As a result of the improper accounting, Monsanto met consensus earnings-per-share analyst estimates for fiscal year 2009. 3. On November 14, 2011, Monsanto restated its 2009 and 2010 annual reports on Form 10-K and its 2011 quarterly reports on Form 10-Q (collectively “the Restatement”). 4. As a result of the conduct described herein, Monsanto violated Securities Act Sections 17(a)(2) and 17(a)(3), the reporting provisions of Exchange Act Section 13(a) and Rules 12b-20, 13a-1, 13a-11, and 13a-13, the books and records provisions of Exchange Act Section 13(b)(2)(A), and the internal accounting control provisions of Exchange Act Section 13(b)(2)(B). 5. Sara M. Brunnquell, Monsanto’s External Reporting Lead, Anthony P. Hartke, a U.S. Business Analyst at Monsanto, and Jonathan W. Nienas, Monsanto’s former U.S. Strategic Account Lead, caused Monsanto to violate Securities Act Sections 17(a)(2) and 17(a)(3), Exchange Act Sections 13(a) and 13(b)(2)(A), and Rules 12b-20, 13a-1, 13a-11, and 13a-13. [...] In these circumstances, all $48 million of the rebate costs for the “2011” Earnback Program should have been recorded in fiscal year 2010, as Monsanto lacked an appropriate basis under ASC 605-50 to recognize any of these costs to fiscal year 2011.13 The 2010 Loyalty Bonus Program in Canada 37. Low-priced generic glyphosate had the same effect in Canada in early 2009 as it had in the U.S., and Monsanto responded similarly by announcing a price protection program in April 2009 without actually lowering prices. The program was called the Price Risk Protection Program (“PRPP”), and it covered Roundup purchased in Canada through the end of calendar year 2009 (spanning fiscal years 2009 and part of 2010) that remained in a customer’s inventory at the time of any price decrease that year. 38. When Monsanto lowered U.S. prices in September 2009, it did not immediately follow suit in Canada because the PRPP would have triggered significant payment obligations 12 In the Restatement, Monsanto recognized the costs of the 2010 Earnback Program over fiscal years 2009 and 2010, based upon actual and projected sales volume.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_monsanto_aaer3741_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2016/33-10037.pdf|page 2] 1. Monsanto is an agricultural seed and chemical company that manufactures and
sells glyphosate, a herbicide, under the trade name “Roundup.”  During fiscal years 2009, 2010,
and 2011,2 Monsanto improperly accounted for millions of dollars of rebates offered to Roundup
distributors and retailers in the U.S. and Canada to incent them to purchase Roundup.  Monsanto
also improperly accounted for rebate payments to Roundup customers in Canada, France, and
Germany as selling, general, and administrative expenses (“SG&A”) rather than rebates, which
boosted Roundup gross profit in those countries.  Monsanto did not have sufficient internal
accounting controls to identify and properly account for rebate payments promised to customers.
2. As a result, Monsanto materially misstated its consolidated earnings, and its
revenues and earnings for its Roundup business lines,3 in its periodic reports filed with the
Commission for fiscal years 2009, 2010, and 2011.4  As a result of the improper accounting,
Monsanto met consensus earnings-per-share analyst estimates for fiscal year 2009.
3. On November 14, 2011, Monsanto restated its 2009 and 2010 annual reports on
Form 10-K and its 2011 quarterly reports on Form 10-Q (collectively “the Restatement”).
4. As a result of the conduct described herein, Monsanto violated Securities Act
Sections 17(a)(2) and 17(a)(3), the reporting provisions of Exchange Act Section 13(a) and Rules
12b-20, 13a-1, 13a-11, and 13a-13, the books and records provisions of Exchange Act Section
13(b)(2)(A), and the internal accounting control provisions of Exchange Act Section 13(b)(2)(B).
5. Sara M. Brunnquell, Monsanto’s External Reporting Lead, Anthony P. Hartke, a
U.S. Business Analyst at Monsanto, and Jonathan W. Nienas, Monsanto’s former U.S. Strategic
Account Lead, caused Monsanto to violate Securities Act Sections 17(a)(2) and 17(a)(3),
Exchange Act Sections 13(a) and 13(b)(2)(A), and Rules 12b-20, 13a-1, 13a-11, and 13a-13.
- [ev_case_monsanto_aaer3741_b3_e1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2016/33-10037.pdf|page 8] In these circumstances, all $48 million of the rebate costs for the “2011”
Earnback Program should have been recorded in fiscal year 2010, as Monsanto lacked an
appropriate basis under ASC 605-50 to recognize any of these costs to fiscal year 2011.13
The 2010 Loyalty Bonus Program in Canada
37. Low-priced generic glyphosate had the same effect in Canada in early 2009 as it
had in the U.S., and Monsanto responded similarly by announcing a price protection program in
April 2009 without actually lowering prices.  The program was called the Price Risk Protection
Program (“PRPP”), and it covered Roundup purchased in Canada through the end of calendar
year 2009 (spanning fiscal years 2009 and part of 2010) that remained in a customer’s inventory
at the time of any price decrease that year.
38. When Monsanto lowered U.S. prices in September 2009, it did not immediately
follow suit in Canada because the PRPP would have triggered significant payment obligations

12 In the Restatement, Monsanto recognized the costs of the 2010 Earnback Program over fiscal years 2009
and 2010, based upon actual and projected sales volume.

## ex_case_mylannv_aaer4096_b3_t3_ed_10 (task3) - Mylan N.V.
- automated flags: none
- proposed label: `EXPENSE_DEFERRAL` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Probable, estimable DOJ loss (Medicaid rebate classification of EpiPen) not accrued in Q2 2016. AAER-4096 / LR-24621 (from the SEC AAER index). No restatement. Much of the complaint is about non-disclosure; the booked mechanism is the missing accrual.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. Mylan N.V. (“Mylan”) failed to timely disclose to investors a possible loss relating to a nearly two-year Department of Justice (“DOJ”) probe into whether Mylan overcharged Medicaid by hundreds of millions of dollars for sales of EpiPen Auto-Injector (“EpiPen”) by misclassifying EpiPen as a “generic” or “non-innovator” drug. EpiPen is used to treat severe allergic reactions and was Mylan’s largest revenue and profit generating product during the relevant period. 2. When Medicaid patients purchased EpiPen, Mylan was paid from taxpayer-funded Medicaid. Mylan was required to rebate a portion of these revenues to the government. By classifying EpiPen as a generic drug under the Medicaid Drug Rebate Program (“MDRP”), Mylan paid much lower rebates to the government than if it had classified EpiPen as a “branded” or “innovator” drug. In addition, Mylan raised the price of EpiPen more than 500%, but, as a result of Case 1:19-cv-02904 Document 1 Filed 09/27/19 Page 1 of 15 - 2 - the classification of EpiPen as a generic drug, Mylan avoided paying an additional rebate to the government under the MDRP. 3. In November 2014, Mylan received a subpoena from DOJ as part of its civil investigation into whether Mylan misclassified EpiPen products. As the investigation progressed, Mylan responded to multiple subpoenas and investigative demands, signed tolling agreements, provided damages estimates to DOJ, was informed by DOJ that it was prepared to file suit, and made offers of settlement to DOJ. 4. A public company facing a material loss contingency, such as one arising from a lawsuit or government investigation, is required under accounting principles and the securities laws to (1) disclose the loss contingency if a loss is at least reasonably possible, and (2) record an accrual for the estimated loss if a loss is probable and reasonably estimable. [...] As a result of Mylan’s failure to accrue for the loss, Mylan’s reported earnings were materially overstated in the second quarter 2016 Form 10-Q and in its Form 8-K reporting results for the second quarter, both of which were filed on August 9, 2016. 36. Mylan’s books, records and accounts were inaccurate because Mylan failed to timely disclose and accrue for the loss associated with the DOJ investigation. 37. Mylan also failed to devise and maintain a system of internal accounting controls sufficient to timely disclose and accrue for the loss associated with the DOJ investigation and permit preparation of financial statements in conformity with GAAP. For instance, although Mylan’s controls required quarterly discussions of significant contingencies by its financial and legal teams, the controls failed to require material information be provided to the teams. Certain members of the Case 1:19-cv-02904 Document 1 Filed 09/27/19 Page 10 of 15 - 11 - financial team evaluating the loss contingency relating to Mylan’s EpiPen classification were not informed of some material developments concerning the progress of DOJ’s investigation.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_mylannv_aaer4096_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/complaints/2019/comp-pr2019-194.pdf|page 1] 1. Mylan N.V. (“Mylan”) failed to timely disclose to investors a possible loss relating
to a nearly two-year Department of Justice (“DOJ”) probe into whether Mylan overcharged
Medicaid by hundreds of millions of dollars for sales of EpiPen Auto-Injector (“EpiPen”) by
misclassifying EpiPen as a “generic” or “non-innovator” drug.  EpiPen is used to treat severe
allergic reactions and was Mylan’s largest revenue and profit generating product during the relevant
period.
2. When Medicaid patients purchased EpiPen, Mylan was paid from taxpayer-funded
Medicaid.  Mylan was required to rebate a portion of these revenues to the government.  By
classifying EpiPen as a generic drug under the Medicaid Drug Rebate Program (“MDRP”), Mylan
paid much lower rebates to the government than if it had classified EpiPen as a “branded” or
“innovator” drug.  In addition, Mylan raised the price of EpiPen more than 500%, but, as a result of
Case 1:19-cv-02904   Document 1   Filed 09/27/19   Page 1 of 15
- 2 -
the classification of EpiPen as a generic drug, Mylan avoided paying an additional rebate to the
government under the MDRP.
3. In November 2014, Mylan received a subpoena from DOJ as part of its civil
investigation into whether Mylan misclassified EpiPen products.  As the investigation progressed,
Mylan responded to multiple subpoenas and investigative demands, signed tolling agreements,
provided damages estimates to DOJ, was informed by DOJ that it was prepared to file suit, and
made offers of settlement to DOJ.
4. A public company facing a material loss contingency, such as one arising from a
lawsuit or government investigation, is required under accounting principles and the securities laws
to (1) disclose the loss contingency if a loss is at least reasonably possible, and (2) record an accrual
for the estimated loss if a loss is probable and reasonably estimable.
- [ev_case_mylannv_aaer4096_b3_e1|input_source|verified_exact|https://www.sec.gov/files/litigation/complaints/2019/comp-pr2019-194.pdf|page 10] As a result of Mylan’s failure to accrue for the loss, Mylan’s reported earnings were
materially overstated in the second quarter 2016 Form 10-Q and in its Form 8-K reporting results
for the second quarter, both of which were filed on August 9, 2016.
36. Mylan’s books, records and accounts were inaccurate because Mylan failed to
timely disclose and accrue for the loss associated with the DOJ investigation.
37. Mylan also failed to devise and maintain a system of internal accounting controls
sufficient to timely disclose and accrue for the loss associated with the DOJ investigation and permit
preparation of financial statements in conformity with GAAP.  For instance, although Mylan’s
controls required quarterly discussions of significant contingencies by its financial and legal teams,
the controls failed to require material information be provided to the teams.  Certain members of the
Case 1:19-cv-02904   Document 1   Filed 09/27/19   Page 10 of 15
- 11 -
financial team evaluating the loss contingency relating to Mylan’s EpiPen classification were not
informed of some material developments concerning the progress of DOJ’s investigation.

## ex_case_national_aaer4514_b3_t3_ed_02 (task3) - National Energy Services Reunited Corp.
- automated flags: none
- proposed label: `EXPENSE_DEFERRAL` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Accounts payable and accrued liabilities understated, so cost of services too low. Restated in the 20-F filed 2023-12-29 (restated_or_control_filing_url). The restatement reverses unaccrued expenses (expense deferral). The order quotes the independent committee, 'The investigation did not find evidence of fraud, or any practice of earnings management within the Company' (non-fraud charges only).
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This matter involves financial reporting, accounting, and controls failures by National Energy, a former special purpose acquisition company (“SPAC”). National Energy became an operating company in 2018 when it acquired two oilfield-services companies located in the Middle East and North Africa (collectively, the “target companies” or National Energy’s wholly owned “subsidiaries”). Several years later, National Energy identified significant deficiencies in the target companies’ accounting and controls, which led to a multi-year restatement of the Company’s consolidated financial statements concerning, among other things, previously reported accrued liabilities, cost of services, and net income. [...] The restated financial statements generally increased National Energy’s accrued liabilities and cost of services, and significantly decreased net income. As of December 31, 2020, the Company’s total current liabilities increased by approximately 21.3%, from a previously reported balance of $359.4 million to a restated balance of $435.9 million. Additionally, the Company’s retained earnings, as of December 31, 2020, decreased by approximately 75.6%, from a previously reported balance of $117.7 million to a restated balance of $28.7 million.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_national_aaer4514_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2024/34-100845.pdf|page 2] 1. This matter involves financial reporting, accounting, and controls failures by
National Energy, a former special purpose acquisition company (“SPAC”).  National Energy
became an operating company in 2018 when it acquired two oilfield-services companies located
in the Middle East and North Africa (collectively, the “target companies” or National Energy’s
wholly owned “subsidiaries”).  Several years later, National Energy identified significant
deficiencies in the target companies’ accounting and controls, which led to a multi-year
restatement of the Company’s consolidated financial statements concerning, among other things,
previously reported accrued liabilities, cost of services, and net income.
- [ev_case_national_aaer4514_b3_e1|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2024/34-100845.pdf|page 5] The restated financial statements generally increased National Energy’s accrued
liabilities and cost of services, and significantly decreased net income.  As of December 31, 2020,
the Company’s total current liabilities increased by approximately 21.3%, from a previously
reported balance of $359.4 million to a restated balance of $435.9 million.  Additionally, the
Company’s retained earnings, as of December 31, 2020, decreased by approximately 75.6%,
from a previously reported balance of $117.7 million to a restated balance of $28.7 million.

## ex_case_pennwest_aaer4133_b3_t3_ed_08 (task3) - Penn West Petroleum Ltd. (now Obsidian Energy Ltd.)
- automated flags: none
- proposed label: `EXPENSE_DEFERRAL` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Operating expenses moved into capital expenditure and royalty accounts (expenses capitalized); the 'reclass to capital' budget was set so operating cost per barrel met expectations. Restated FY2012, FY2013 and Q1 2014 in September 2014 (40-F/A filed 2014-09-18, linked). Company settled: final judgment, $8.5M penalty (LR-23993).
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This action involves violations of the an tifraud, recordkeeping, internal controls, and reporting provisions of the federal securities laws arising from a multi-year accounting fraud scheme orchestrated and implemented by the Defendants: (i) Penn West Petroleum Ltd., d/b/a Obsidian Energy Ltd. (“Penn West”); and three former senior accounting and finance managers at Penn West, (ii) Todd H. Takeyasu (“Takeyasu”), former Chief Financial Officer; (iii) Jeffery Case 1:17-cv-04866 Document 2 Filed 06/28/17 Page 1 of 81 2 A. Curran (“Curran”), former Vice President of Accounting and Reporting; and (iv) Waldemar Grab (“Grab”), former Operations Controller. 2. Penn West was one of the largest o il producers in Canada, but historically struggled to keep its operating costs—a key financial metric that the investing public looks to when evaluating the financial health of an oil and gas company—under control. As a result, in 2012, 2013, and the first quarter of 2014 (the “Relevant Period”), Defendants executed a scheme to make the annual and quarterly financial reports that Penn West, a publicly traded company, submitted to the SEC and disclosed to investors tell a different story about the company’s financial condition than the one that actually existed. The object of the scheme was to deceive the investing public by understating Penn West’s publicly reported operating expenses and related financial metrics and making the company appear to be managing costs more efficiently than it actually was. In other words, as a resu lt of Defendants’ scheme, it appeared that Penn West was spending less money to get oil out of the ground than it actually was. 3. Takeyasu was Penn West’s Chief Financ ial Officer, a member of Penn West’s Disclosure Committee (the Penn West committee for reviewing the company’s financial disclosures), and a designated accountant, experienced in the oil and gas industry. [...] Specifically, after Penn West’s accounting staff had entered the company’s operating expenses in its financial statements, Defendants intentionally and improperly reclassified hundreds of millions of dollars of operating expenses as capital expenditures or royalties, without adequate documentary support or basis in reality. This fraudulent accounting device artificially reduced Penn West’s operating costs, and, in turn, falsely improved reported metrics for operating efficiency and other measures of profitability and efficiency. Defendants’ accounting devices did not reflect the reality of Penn West’s true economic activity and made no attempt to do so. Instead, the accounting adjustments were aimed at moving large amounts of operating expenses to other parts of the company’s financial statements so that Penn West’s operating cost efficiency looked better than it really was. Defendants each took steps to conceal their scheme from others within Penn West and Penn West’s independent auditor.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_pennwest_aaer4133_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/complaints/2017/comp-pr2017-120.pdf|page 1] 1. This action involves violations of the an tifraud, recordkeeping, internal controls,
and reporting provisions of the federal securities laws arising from a multi-year accounting fraud
scheme orchestrated and implemented by the Defendants: (i) Penn West Petroleum Ltd., d/b/a
Obsidian Energy Ltd. (“Penn West”); and three former senior accounting and finance managers
at Penn West, (ii) Todd H. Takeyasu (“Takeyasu”), former Chief Financial Officer; (iii) Jeffery
Case 1:17-cv-04866   Document 2   Filed 06/28/17   Page 1 of 81
2
A. Curran (“Curran”), former Vice President of Accounting and Reporting; and (iv) Waldemar
Grab (“Grab”), former Operations Controller.
2. Penn West was one of the largest o il producers in Canada, but historically
struggled to keep its operating costs—a key financial metric that the investing public looks to
when evaluating the financial health of an oil and gas company—under control.  As a result, in
2012, 2013, and the first quarter of 2014 (the “Relevant Period”), Defendants executed a scheme
to make the annual and quarterly financial reports that Penn West, a publicly traded company,
submitted to the SEC and disclosed to investors tell a different story about the company’s
financial condition than the one that actually existed. The object of the scheme was to deceive
the investing public by understating Penn West’s publicly reported operating expenses and
related financial metrics and making the company appear to be managing costs more efficiently
than it actually was. In other words, as a resu lt of Defendants’ scheme, it appeared that Penn
West was spending less money to get oil out of the ground than it actually was.
3. Takeyasu was Penn West’s Chief Financ ial Officer, a member of Penn West’s
Disclosure Committee (the Penn West committee for reviewing the company’s financial
disclosures), and a designated accountant, experienced in the oil and gas industry.
- [ev_case_pennwest_aaer4133_b3_e1|input_source|verified_exact|https://www.sec.gov/files/litigation/complaints/2017/comp-pr2017-120.pdf|page 4] Specifically, after Penn West’s accounting staff had entered the
company’s operating expenses in its financial statements, Defendants intentionally and
improperly reclassified hundreds of millions of dollars of operating expenses as capital
expenditures or royalties, without adequate documentary support or basis in reality. This
fraudulent accounting device artificially reduced Penn West’s operating costs, and, in turn,
falsely improved reported metrics for operating efficiency and other measures of profitability and
efficiency. Defendants’ accounting devices did not  reflect the reality of Penn West’s true
economic activity and made no attempt to do so. Instead, the accounting adjustments were
aimed at moving large amounts of operating expenses to other parts of the company’s financial
statements so that Penn West’s operating cost efficiency looked better than it really was.
Defendants each took steps to conceal their scheme from others within Penn West and Penn
West’s independent auditor.

## ex_case_rpminter_rel23639_b3_t3_ed_12 (task3) - RPM International Inc.
- automated flags: none
- proposed label: `EXPENSE_DEFERRAL` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Probable, estimable DOJ loss not accrued or disclosed until later quarters. RPM restated three quarters in August 2014 (10-Q/A for Q1 FY2013 linked). Litigated; final judgment December 2020 (LR-24994). The complaint charges fraud (antifraud provisions) for the missing accrual. RPM's restatement said the errors did not result from intentional misconduct (stated in the 10-Q/A context) and the case settled without admitting or denying.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This is a disclosure and accounting fraud case arising from the failure of RPM International Inc. (“RPM”) to timely disclose a loss contingency, or record an accrual for, an investigation by the U.S. Department of Justice (the “DOJ investigation”). A public company facing a loss contingency, such as a lawsuit or government investigation, is required under accounting principles and the securities laws to (1) disclose the loss contingency if a material loss is reasonably possible, and (2) record an accrual for the loss contingency if a material loss is probable and reasonably estimable. In connection with the DOJ investigation, RPM faced a material loss that was probable and reasonably estimable, but RPM failed to disclose the loss contingency or record an accrual on its books when required to do so. 2. The DOJ investigation began in 2011 in response to a complaint filed under the False Claims Act against RPM and its wholly-owned subsidiary, Tremco, Inc. (“Tremco”), and concerned whether Tremco overcharged the federal government on certain government Case 1:16-cv-01803 Document 1 Filed 09/09/16 Page 1 of 28 2 contracts. In 2013, RPM settled the DOJ investigation and the underlying litigation for nearly $61 million. 3. Defendant Edward W. Moore, RPM’s General Counsel and Chief Compliance Officer, oversaw RPM’s response to the DOJ investigation, but failed to disclose material facts about the investigation to RPM’s Chief Executive Officer, Chief Financial Officer, Audit Committee, and independent auditors (the “Audit Firm”).
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_rpminter_rel23639_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/complaints/2016/comp23639.pdf|page 1] 1. This is a disclosure and accounting fraud case arising from the failure of RPM
International Inc. (“RPM”) to timely disclose a loss contingency, or record an accrual for, an
investigation by the U.S. Department of Justice (the “DOJ investigation”).  A public company
facing a loss contingency, such as a lawsuit or government investigation, is required under
accounting principles and the securities laws to (1) disclose the loss contingency if a material
loss is reasonably possible, and (2) record an accrual for the loss contingency if a material loss is
probable and reasonably estimable.  In connection with the DOJ investigation, RPM faced a
material loss that was probable and reasonably estimable, but RPM failed to disclose the loss
contingency or record an accrual on its books when required to do so.
2. The DOJ investigation began in 2011 in response to a complaint filed under the
False Claims Act against RPM and its wholly-owned subsidiary, Tremco, Inc. (“Tremco”), and
concerned whether Tremco overcharged the federal government on certain government
Case 1:16-cv-01803   Document 1   Filed 09/09/16   Page 1 of 28
 2
contracts.  In 2013, RPM settled the DOJ investigation and the underlying litigation for nearly
$61 million.
3. Defendant Edward W. Moore, RPM’s General Counsel and Chief Compliance
Officer, oversaw RPM’s response to the DOJ investigation, but failed to disclose material facts
about the investigation to RPM’s Chief Executive Officer, Chief Financial Officer, Audit
Committee, and independent auditors (the “Audit Firm”).

## ex_case_sunbeamc_aaer1393_b3_t3_es_12 (task3) - Sunbeam Corporation
- automated flags: none
- proposed label: `EARNINGS_SMOOTHING` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Outside the preferred 2011-2025 date range. Very old (order 2001). Cookie-jar restructuring reserves built in 1996 and released into 1997 income; the order also ties quarters to beating consensus EPS by a penny or two. Other mechanisms: bill-and-hold and guaranteed sales (channel stuffing). Restated FY1997 in the 10-K/A filed 1998-11-12 (filing index linked). The order's summary leads with the cookie-jar reserves. Bill-and-hold and accelerated sales are the other main mechanism and may be larger; the order does not split the $62 million.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
From the last quarter of 1996 until June 1998, Sunbeam Corporation's senior management created the illusion of a successful restructuring of Sunbeam in order to inflate its stock price and thus improve its value as an acquisition target.2 To this end, management employed numerous improper earnings management techniques to falsify the Company's results and conceal its deteriorating financial condition. Specifically, senior management created $35 million in improper restructuring reserves and other "cookie jar" reserves3 as part of a year-end 1996 restructuring, which were reversed into income the following year. Also in 1997, Sunbeam's management engaged in guaranteed sales, improper "bill and hold" sales, and other fraudulent practices. At year-end 1997, at least $62 million of Sunbeam's reported income of $189 million came from accounting fraud. The undisclosed or inadequately disclosed acceleration of sales through "channel-stuffing" also materially distorted the Company's reported results of operations and contributed to the inaccurate picture of a successful turnaround.4 When these measures did not lead to a sale of the Company by year-end 1997, senior management took increasingly desperate measures to conceal Sunbeam's mounting financial problems, meanwhile attempting to finance the acquisition of three other companies in part through the public sale of debt securities. Management engaged in additional accelerated sales and sales for which revenue was improperly recognized, deleted certain corporate records to conceal pending returns of merchandise, and misrepresented the Company's performance and future prospects in press releases and in meetings with analysts and lenders.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_sunbeamc_aaer1393_b3_e0|input_source|verified_exact|https://www.sec.gov/enforcement-litigation/administrative-proceedings/33-7976|] From the last quarter of 1996 until June 1998, Sunbeam Corporation's senior management created the illusion of a successful restructuring of Sunbeam in order to inflate its stock price and thus improve its value as an acquisition target.2 To this end, management employed numerous improper earnings management techniques to falsify the Company's results and conceal its deteriorating financial condition. Specifically, senior management created $35 million in improper restructuring reserves and other "cookie jar" reserves3 as part of a year-end 1996 restructuring, which were reversed into income the following year. Also in 1997, Sunbeam's management engaged in guaranteed sales, improper "bill and hold" sales, and other fraudulent practices. At year-end 1997, at least $62 million of Sunbeam's reported income of $189 million came from accounting fraud. The undisclosed or inadequately disclosed acceleration of sales through "channel-stuffing" also materially distorted the Company's reported results of operations and contributed to the inaccurate picture of a successful turnaround.4

When these measures did not lead to a sale of the Company by year-end 1997, senior management took increasingly desperate measures to conceal Sunbeam's mounting financial problems, meanwhile attempting to finance the acquisition of three other companies in part through the public sale of debt securities. Management engaged in additional accelerated sales and sales for which revenue was improperly recognized, deleted certain corporate records to conceal pending returns of merchandise, and misrepresented the Company's performance and future prospects in press releases and in meetings with analysts and lenders.

## ex_case_thebanco_aaer4081_b3_t3_ed_06 (task3) - The Bancorp, Inc.
- automated flags: none
- proposed label: `EXPENSE_DEFERRAL` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Impairment charges on loans with known distress indicators were not taken (delayed loan impairment). Restated 2015-09-28 in the FY2014 10-K (filed 2015-09-28, linked). Non-fraud charges only. The order stresses overlooked impairment indicators and loans kept at passing ratings. The allowance is an estimate.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. This matter concerns Bancorp’s failures between at least April 2012 and September 2014 to properly classify certain loans and to take appropriate charges for individually impaired loans, resulting in Bancorp materially understating its Allowance for Loan and Lease Losses (“ALLL”) and its Provision for Loan and Lease Losses (“PLLL”) in its requisite periodic reports filed with the Commission. Bancorp failed to assign appropriate risk ratings to certain loans and to identify certain large lending relationships as containing impaired or otherwise substandard loans, repeatedly overlooking indicators of borrowers’ and guarantors’ financial distress. Bancorp also failed to devise or maintain related internal accounting controls, including for credit file maintenance and for identifying and appropriately considering Troubled Debt Restructurings. 2. As a result of these failures, on September 28, 2015, Bancorp restated its financial results and financial statements for certain prior years. Pursuant to the restatement, the aggregate adjustment to the PLLL for its fiscal years 2010 through 2013 was approximately $138.6 million. Pursuant to the adjustments to the historical ALLL set forth in the restatement, Bancorp’s ALLL for 2012 increased by 78.23% from the balance previously reported, and the ALLL for 2013 increased by 73.97%. 3. As a result of the conduct described in this Order, Bancorp violated Sections 13(a), 13(b)(2)(A), and 13(b)(2)(B) and Rules 13a-1 and 13a-13 of the Exchange Act.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_thebanco_aaer4081_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2019/34-87036.pdf|page 2] 1. This matter concerns Bancorp’s failures between at least April 2012 and September
2014 to properly classify certain loans and to take appropriate charges for individually impaired
loans, resulting in Bancorp materially understating its Allowance for Loan and Lease Losses
(“ALLL”) and its Provision for Loan and Lease Losses (“PLLL”) in its requisite periodic reports
filed with the Commission.  Bancorp failed to assign appropriate risk ratings to certain loans and to
identify certain large lending relationships as containing impaired or otherwise substandard loans,
repeatedly overlooking indicators of borrowers’ and guarantors’ financial distress.  Bancorp also
failed to devise or maintain related internal accounting controls, including for credit file
maintenance and for identifying and appropriately considering Troubled Debt Restructurings.
2. As a result of these failures, on September 28, 2015, Bancorp restated its financial
results and financial statements for certain prior years.  Pursuant to the restatement, the aggregate
adjustment to the PLLL for its fiscal years 2010 through 2013 was approximately $138.6 million.
Pursuant to the adjustments to the historical ALLL set forth in the restatement, Bancorp’s ALLL
for 2012 increased by 78.23% from the balance previously reported, and the ALLL for 2013
increased by 73.97%.
3. As a result of the conduct described in this Order, Bancorp violated Sections 13(a),
13(b)(2)(A), and 13(b)(2)(B) and Rules 13a-1 and 13a-13 of the Exchange Act.

## ex_case_thorindu_aaer3280_b3_t3_ed_14 (task3) - Thor Industries, Inc.
- automated flags: none
- proposed label: `EXPENSE_DEFERRAL` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Conduct 2002-2007 (case filed 2011). Subsidiary (Dutchmen) finance VP hid increased cost of goods sold in balance sheet accounts with false entries (expenses moved to the balance sheet). Restated in June 2007 (10-K/A for FY2006 filed 2007-06-11, linked). The complaint names the company as defendant; the scheme was run by one subsidiary officer for bonuses, not for company-level targets.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. From approximately December 2002 to January 2007, Mark C. Schwartzhoff ("Schwartzhoff'), the Vice President of Finance of Dutchmen Manufacturing, Inc. ("Dutchmen") engaged in a fraudulent accounting scheme to understate Dutchmen's cost of goods sold. Dutchmen is a principal operating subsidiary of Thor Industries, Inc. ("Thor" or the "Company"). Instead of properly recording increased cost of goods sold, Schwartzhoff concealed the costs in various balance sheet accounts by making false entries in Dutchmen's books and records and by creating fraudulent documents. Schwartzhoff also made additional improper accounting entries to conceal other expenses during this period. 2. Schwartzhoffs fraud overstated Dutchmen's pre-tax income by nearly $27 million from fiscal year 2003 to the second quarter of fiscal 2007, and allowed him to obtain nearly $300,000 in ill-gotten bonuses. In June 2007, Thor filed restated financial statements for fiscal years 2004 to 2006, each of the quarters of fiscal 2005 and 2006, and the first quarter of fiscal 2007, reducing pre-tax income by approximately $26 million in the aggregate and between 2% to 6% annually and between 2% to 7% in virtually every quarter. 3. Thor's failure to maintain accurate books and records and adequate intemal accounting controls violated a 1999 Commission cease-and-desist order ("Order"). The Order directed Thor to cease and desist from committing future books and records and intemal controls violations of Sections 13(b)(2)(A) and 13(b)(2)(B) of the Securities Exchange Act of 1934 ("Exchange Act"), based on similar misconduct and intemal control deficiencies that occurred over four years at a different Thor subsidiary. 4. Thor's failure to implement adequate intemal controls after the 1999 Order contributed to Schwartzhoffs ability to commit his fraud without detection.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_thorindu_aaer3280_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/complaints/2011/comp21966.pdf|page 1] 1. From approximately December 2002 to January 2007, Mark C. Schwartzhoff
("Schwartzhoff'), the Vice President of Finance of Dutchmen Manufacturing, Inc. ("Dutchmen")
engaged in a fraudulent accounting scheme to understate Dutchmen's cost of goods sold.
Dutchmen is a principal operating subsidiary of Thor Industries, Inc. ("Thor" or the
"Company"). Instead of properly recording increased cost of goods sold, Schwartzhoff
concealed the costs in various balance sheet accounts by making false entries in Dutchmen's
books and records and by creating fraudulent documents. Schwartzhoff also made additional
improper accounting entries to conceal other expenses during this period.
2. Schwartzhoffs fraud overstated Dutchmen's pre-tax income by nearly $27
million from fiscal year 2003 to the second quarter of fiscal 2007, and allowed him to obtain
nearly $300,000 in ill-gotten bonuses. In June 2007, Thor filed restated financial statements for 
fiscal years 2004 to 2006, each of the quarters of fiscal 2005 and 2006, and the first quarter of
fiscal 2007, reducing pre-tax income by approximately $26 million in the aggregate and between
2% to 6% annually and between 2% to 7% in virtually every quarter.
3. Thor's failure to maintain accurate books and records and adequate intemal
accounting controls violated a 1999 Commission cease-and-desist order ("Order"). The Order
directed Thor to cease and desist from committing future books and records and intemal controls
violations of Sections 13(b)(2)(A) and 13(b)(2)(B) of the Securities Exchange Act of 1934
("Exchange Act"), based on similar misconduct and intemal control deficiencies that occurred
over four years at a different Thor subsidiary.
4. Thor's failure to implement adequate intemal controls after the 1999 Order
contributed to Schwartzhoffs ability to commit his fraud without detection.

## ex_case_viewinc_rel3311208_b3_t3_ed_09 (task3) - View, Inc.
- automated flags: none
- proposed label: `EXPENSE_DEFERRAL` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Known installation costs View had decided to pay were left out of the warranty accrual (known liability not accrued). Restated in the FY2021 10-K filed 2022-06-15 (linked). No penalty (self-report). CIK is the post-merger registrant (formerly CF Finance Acquisition Corp II); FY2019-FY2020 were reported before the merger, so the first misstated periodic report on EDGAR under this CIK is the Q1 2021 10-Q.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. View, Inc. (“View”) is a manufacturer of “smart” windows headquartered in Milpitas, California. View was a privately held company until March 2021 when it merged with a subsidiary of special purpose acquisition company CF Finance Acquisition Corp II.2 2. In a series of periodic reports, proxy statements, and registration statements filed with the Commission from December 2020 to May 2021, View accrued and disclosed an estimated warranty liability of $22 million to $25 million, consisting largely of projected costs to manufacture replacements for windows with a particular defect. However, View had also decided to pay to ship and install the replacement windows (the “Installation Costs”). Including those expenses, it was probable and reasonably estimable that View would spend approximately $48 million to $53 million total to repair its windows. Therefore, under generally accepted accounting principles in the United States (“US GAAP”), View should have recognized and disclosed a warranty liability of approximately $48 million to $53 million, rather than the approximately $22 million to $25 million that it recognized and disclosed. 3. As a result, View materially misstated its warranty liability for fiscal years 2019 and 2020 and the first quarter of 2021. 4. Throughout this time, View had insufficient internal accounting and disclosure controls. View also failed to maintain books and records that accurately reflected the liabilities. 5. As a result of the conduct described herein, View violated Sections 17(a)(2) and 17(a)(3) of the Securities Act as well as Sections 13(a), 13(b)(2)(A), 13(b)(2)(B), and 14(a) of the Exchange Act and Rules 12b-20, 13a-11, 13a-13, 13a-15(a), and 14a-9 thereunder. Respondent 6. View, Inc. is a Delaware corporation with its principal place of business in Milpitas, California.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_viewinc_rel3311208_b3_e0|input_source|verified_exact|https://www.sec.gov/files/litigation/admin/2023/33-11208.pdf|page 2] 1. View, Inc. (“View”) is a manufacturer of “smart” windows headquartered in
Milpitas, California. View was a privately held company until March 2021 when it merged with
a subsidiary of special purpose acquisition company CF Finance Acquisition Corp II.2
2. In a series of periodic reports, proxy statements, and registration statements filed
with the Commission from December 2020 to May 2021, View accrued and disclosed an
estimated warranty liability of $22 million to $25 million, consisting largely of projected costs to
manufacture replacements for windows with a particular defect. However, View had also
decided to pay to ship and install the replacement windows (the “Installation Costs”). Including
those expenses, it was probable and reasonably estimable that View would spend approximately
$48 million to $53 million total to repair its windows. Therefore, under generally accepted
accounting principles in the United States (“US GAAP”), View should have recognized and
disclosed a warranty liability of approximately $48 million to $53 million, rather than the
approximately $22 million to $25 million that it recognized and disclosed.
3. As a result, View materially misstated its warranty liability for fiscal years 2019
and 2020 and the first quarter of 2021.
4. Throughout this time, View had insufficient internal accounting and disclosure
controls. View also failed to maintain books and records that accurately reflected the liabilities.
5. As a result of the conduct described herein, View violated Sections 17(a)(2) and
17(a)(3) of the Securities Act as well as Sections 13(a), 13(b)(2)(A), 13(b)(2)(B), and 14(a) of
the Exchange Act and Rules 12b-20, 13a-11, 13a-13, 13a-15(a), and 14a-9 thereunder.
Respondent
6. View, Inc. is a Delaware corporation with its principal place of business in
Milpitas, California.

## ex_case_worldcom_aaer1585_b3_t3_ed_18 (task3) - WorldCom, Inc. (now MCI)
- automated flags: none
- proposed label: `EXPENSE_DEFERRAL` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Outside the preferred 2011-2025 date range. Line costs moved to capital accounts; the release says this was to keep earnings 'in line with estimates by Wall Street analysts'. Restated in the FY2002 10-K filed 2004-03-12 by MCI (linked; restatement content not verified). Quote checked on the sec.gov release page.
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
The Securities and Exchange Commission filed a civil action yesterday in federal district court in New York charging major global communications provider WorldCom, Inc. with a massive accounting fraud totaling more than $3.8 billion. The Commission's complaint alleges that WorldCom fraudulently overstated its income before income taxes and minority interests by approximately $3.055 billion in 2001 and $797 million during the first quarter of 2002. The complaint further alleges that WorldCom falsely portrayed itself as a profitable business during 2001 and the first quarter of 2002 by reporting earnings that it did not have. WorldCom did so by capitalizing (and deferring) rather than expensing (and immediately recognizing) approximately $3.8 billion of its costs: the company transferred these costs to capital accounts in violation of established generally accepted accounting principles ("GAAP"). These actions were intended to mislead investors and manipulate WorldCom's earnings to keep them in line with estimates by Wall Street analysts. The complaint charges WorldCom with violating various antifraud and reporting provisions of the federal securities laws, including Sections 10(b) and 13(a) of the Securities Exchange Act of 1934 ("Exchange Act") and Exchange Act Rules 10b-5, 13a-1, 13a-13 and 12b-20. The Commission is seeking court orders permanently enjoining WorldCom; imposing civil monetary penalties; prohibiting WorldCom and its affiliates, officers, directors, employees, and agents from destroying, altering, or hiding relevant documents; prohibiting WorldCom and its affiliates from making any extraordinary payments to any present or former officer, director, or employee of WorldCom or its affiliates, including but not limited to any severance payments, bonus payments, or indemnification payments; and appointing a corporate monitor to ensure that documents are not destroyed and that no such extraordinary payments are made.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_worldcom_aaer1585_b3_e0|input_source|verified_exact|https://www.sec.gov/enforcement-litigation/litigation-releases/lr-17588|] The Securities and Exchange Commission filed a civil action yesterday in federal district court in New York charging major global communications provider WorldCom, Inc. with a massive accounting fraud totaling more than $3.8 billion. The Commission's complaint alleges that WorldCom fraudulently overstated its income before income taxes and minority interests by approximately $3.055 billion in 2001 and $797 million during the first quarter of 2002.

The complaint further alleges that WorldCom falsely portrayed itself as a profitable business during 2001 and the first quarter of 2002 by reporting earnings that it did not have. WorldCom did so by capitalizing (and deferring) rather than expensing (and immediately recognizing) approximately $3.8 billion of its costs: the company transferred these costs to capital accounts in violation of established generally accepted accounting principles ("GAAP"). These actions were intended to mislead investors and manipulate WorldCom's earnings to keep them in line with estimates by Wall Street analysts.

The complaint charges WorldCom with violating various antifraud and reporting provisions of the federal securities laws, including Sections 10(b) and 13(a) of the Securities Exchange Act of 1934 ("Exchange Act") and Exchange Act Rules 10b-5, 13a-1, 13a-13 and 12b-20. The Commission is seeking court orders permanently enjoining WorldCom; imposing civil monetary penalties; prohibiting WorldCom and its affiliates, officers, directors, employees, and agents from destroying, altering, or hiding relevant documents; prohibiting WorldCom and its affiliates from making any extraordinary payments to any present or former officer, director, or employee of WorldCom or its affiliates, including but not limited to any severance payments, bonus payments, or indemnification payments; and appointing a corporate monitor to ensure that documents are not destroyed and that no such extraordinary payments are made.

## ex_case_wrgracec_aaer1140_b3_t3_es_08 (task3) - W. R. Grace & Co.
- automated flags: none
- proposed label: `EARNINGS_SMOOTHING` (UNREVIEWED draft)
- proposed explanation: BA-1 sourcing note: Outside the preferred 2011-2025 date range. Very old (order 1999). Excess reserves built and drawn down to keep the Health Care Group's reported earnings on target (classic cookie jar, single mechanism). The misstated reports were filed by the New York W. R. Grace & Co., CIK 0000042872 (later renamed Fresenius Medical Care Holdings); the respondent is the Delaware successor, CIK 0001045309. Quote checked on the sec.gov order page. EDGAR has 10-Ks from FY1993 only (linked: filing index).
- drafting notes: none

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
1. Settling Respondent Respondent, W. R. Grace & Co., a Delaware corporation, is the successor registrant to W. R. Grace & Co., a New York corporation that, during the period from 1991 through 1995 (the "relevant period"), had its principal executive offices in Boca Raton, Florida (hereinafter "Grace FL" or "Grace"). During the relevant period, Grace's businesses included, among other things, packaging, specialty chemicals and health care services. At all times relevant hereto, Grace was required to make and file periodic reports with the Commission. After the relevant period, Grace engaged in a series of restructuring transactions that resulted in the formation of the successor company, W. R. Grace & Co., which is the respondent in this Order. [...] to bring the reported earnings of the Health Care Group in line with Grace's targeted earnings. At the direction and/or with the knowledge of former Grace and NMC senior management, Grace deferred reporting income by increasing or establishing reserves not in conformity with generally accepted accounting principles ("GAAP") (hereinafter, the "excess reserves"). Grace, as directed by former Grace senior management and implemented by former NMC senior management, used the reserves to manipulate the reported quarterly and annual earnings of the Health Care Group and Grace.
Classify the case into exactly one dominant fraud pattern category, using the following definitions:
(1) "REVENUE_TIMING": "Assigned when the misconduct primarily involves improper timing or recognition of revenue, such as premature revenue recognition, fictitious sales, bill-and-hold transactions, channel stuffing, or recognizing revenue before required criteria were met.",
(2) "ACCOUNTING_ESTIMATE": "Assigned when the misconduct primarily involves manipulation of accounting estimates or judgments, such as improper reserve releases, allowance manipulation, depreciation or amortization estimate changes, impairment judgments, or other discretionary estimates used to affect reported earnings.",
(3) "EARNINGS_SMOOTHING": "Assigned when the misconduct primarily involves shifting income or expenses across periods to reduce earnings volatility or meet performance targets, including cookie-jar reserves or other practices designed to smooth reported results.",
(4) "EXPENSE_DEFERRAL": "Assigned when the misconduct primarily involves delaying, capitalizing, or otherwise understating expenses or losses, such as improper capitalization of costs, failure to record liabilities, delayed impairment recognition, or deferral of ordinary operating expenses.",
(5) "NARRATIVE_DISTORTION": "Assigned when the misconduct primarily involves misleading disclosures, omission of material information, or deceptive narrative framing intended to distort investors' understanding of the firm's performance, risks, or financial condition."

Task:
Choose the single best category and provide a brief explanation for your choice. The explanation is required.
Return your answer as valid JSON with exactly these keys:
{ "fraud_category": "REVENUE_TIMING" | "ACCOUNTING_ESTIMATE" | "EARNINGS_SMOOTHING" | "EXPENSE_DEFERRAL" | "NARRATIVE_DISTORTION", "explanation": "brief rationale for the selected category" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_wrgracec_aaer1140_b3_e0|input_source|verified_exact|https://www.sec.gov/enforcement-litigation/administrative-proceedings/34-41578|] 1. Settling Respondent

Respondent, W. R. Grace & Co., a Delaware corporation, is the successor registrant to W. R. Grace & Co., a New York corporation that, during the period from 1991 through 1995 (the "relevant period"), had its principal executive offices in Boca Raton, Florida (hereinafter "Grace FL" or "Grace"). During the relevant period, Grace's businesses included, among other things, packaging, specialty chemicals and health care services. At all times relevant hereto, Grace was required to make and file periodic reports with the Commission. After the relevant period, Grace engaged in a series of restructuring transactions that resulted in the formation of the successor company, W. R. Grace & Co., which is the respondent in this Order.
- [ev_case_wrgracec_aaer1140_b3_e1|input_source|verified_exact|https://www.sec.gov/enforcement-litigation/administrative-proceedings/34-41578|] to bring the reported earnings of the Health Care Group in line with Grace's targeted earnings. At the direction and/or with the knowledge of former Grace and NMC senior management, Grace deferred reporting income by increasing or establishing reserves not in conformity with generally accepted accounting principles ("GAAP") (hereinafter, the "excess reserves"). Grace, as directed by former Grace senior management and implemented by former NMC senior management, used the reserves to manipulate the reported quarterly and annual earnings of the Health Care Group and Grace.

