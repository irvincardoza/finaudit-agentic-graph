# Batch 3 quick check (25 rows)

Fill `decision`, `reviewer` (BA-1) and `reviewed_at` in quick_check.csv. See README.md.


**What to check:** Are the reported and restated figures taken from the right rows of the restatement table you named? Is the management paragraph the one you meant? Does your label still hold?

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



**What to check:** Are the reported and restated figures taken from the right rows of the restatement table you named? Is the management paragraph the one you meant? Does your label still hold?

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



**What to check:** Are the reported and restated figures taken from the right rows of the restatement table you named? Is the management paragraph the one you meant? Does your label still hold?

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



**What to check:** Are the reported and restated figures taken from the right rows of the restatement table you named? Is the management paragraph the one you meant? Does your label still hold?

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



**What to check:** Are the reported and restated figures taken from the right rows of the restatement table you named? Is the management paragraph the one you meant? Does your label still hold?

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



**What to check:** Are the reported and restated figures taken from the right rows of the restatement table you named? Is the management paragraph the one you meant? Does your label still hold?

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



**What to check:** Are the reported and restated figures taken from the right rows of the restatement table you named? Is the management paragraph the one you meant? Does your label still hold?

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



**What to check:** Are the reported and restated figures taken from the right rows of the restatement table you named? Is the management paragraph the one you meant? Does your label still hold?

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



**What to check:** Are the reported and restated figures taken from the right rows of the restatement table you named? Is the management paragraph the one you meant? Does your label still hold?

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



**What to check:** Are the reported and restated figures taken from the right rows of the restatement table you named? Is the management paragraph the one you meant? Does your label still hold?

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



**What to check:** Are the reported and restated figures taken from the right rows of the restatement table you named? Is the management paragraph the one you meant? Does your label still hold?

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



**What to check:** Are the reported and restated figures taken from the right rows of the restatement table you named? Is the management paragraph the one you meant? Does your label still hold? A PDF page header (e.g. 'Case 1:21-cv-...') sits inside the passage. Is the passage still usable, and is it the one you meant? Does your label still hold?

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



**What to check:** Are the reported and restated figures taken from the right rows of the restatement table you named? Is the management paragraph the one you meant? Does your label still hold?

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



**What to check:** Are the reported and restated figures taken from the right rows of the restatement table you named? Is the management paragraph the one you meant? Does your label still hold? A PDF page header (e.g. 'Case 1:21-cv-...') sits inside the passage. Is the passage still usable, and is it the one you meant? Does your label still hold?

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



**What to check:** Are the reported and restated figures taken from the right rows of the restatement table you named? Is the management paragraph the one you meant? Does your label still hold?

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



**What to check:** Are the reported and restated figures taken from the right rows of the restatement table you named? Is the management paragraph the one you meant? Does your label still hold?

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



**What to check:** A PDF page header (e.g. 'Case 1:21-cv-...') sits inside the passage. Is the passage still usable, and is it the one you meant? Does your label still hold?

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



**What to check:** A PDF page header (e.g. 'Case 1:21-cv-...') sits inside the passage. Is the passage still usable, and is it the one you meant? Does your label still hold?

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



**What to check:** A PDF page header (e.g. 'Case 1:21-cv-...') sits inside the passage. Is the passage still usable, and is it the one you meant? Does your label still hold?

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



**What to check:** A PDF page header (e.g. 'Case 1:21-cv-...') sits inside the passage. Is the passage still usable, and is it the one you meant? Does your label still hold?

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



**What to check:** A PDF page header (e.g. 'Case 1:21-cv-...') sits inside the passage. Is the passage still usable, and is it the one you meant? Does your label still hold?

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



**What to check:** The passage stops mid-sentence. Is it still usable, and is it the one you meant? Does your label still hold?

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



**What to check:** A PDF page header (e.g. 'Case 1:21-cv-...') sits inside the passage. Is the passage still usable, and is it the one you meant? Does your label still hold?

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



**What to check:** A PDF page header (e.g. 'Case 1:21-cv-...') sits inside the passage. Is the passage still usable, and is it the one you meant? Does your label still hold?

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



**What to check:** A PDF page header (e.g. 'Case 1:21-cv-...') sits inside the passage. Is the passage still usable, and is it the one you meant? Does your label still hold?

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

