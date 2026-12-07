# Review packet

Reviewer: fill `decision` (accept/reject/revise), `reviewer`, `reviewed_at` (ISO date) in the CSV. Check each quote against the source document, not just the extracted text.

## ex_case_khc_aaer4248_t1 (task1) - The Kraft Heinz Company
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: DRAFT: Management attributes the FY2017 operating-income increase partly to savings from the Integration Program and other restructuring and to lower overhead. The restatement lowers FY2017 operating income from $6,773M to $6,693M (-$80M); the order finds procurement cost savings were recognised prematurely through misleading supplier contracts (supplier-rebate correction +$94M cost of products sold in FY2017), so part of the stated savings driver was improper.
- drafting notes: AMBIGUITY: Materiality: the net restatement (-$80M) is small against the +$631M reported increase; growth survives. Under T1-R2 the label rests on whether 'savings' as a stated driver is contradicted; a reviewer may judge it immaterial and label true. | AMBIGUITY: The net -$80M mixes the supplier-rebate item (a) (+$94M COGS) with other corrections (e.g. (c) customer-incentive misclassification) that are unrelated to the order. | AMBIGUITY: FY2016 restated operating income is not in this table; the restated side has FY2017 only.

**Model-visible prompt (exactly what the model would see):**

```text
You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.
Use only the information provided below.
Reported financials from the earliest disclosure:
{"operating_income_usd_millions":{"FY2016":6142,"FY2017":6773}}
Restated financials:
{"operating_income_usd_millions":{"FY2017":6693}}
Management attribution narrative:
Operating income increased 10.3% to $6.8 billion in 2017 compared to $6.1 billion in 2016. This increase was primarily due to lower Integration Program and other restructuring expenses in the current period, savings from the Integration Program and other restructuring activities, and lower overhead costs, partially offset by higher input costs in local currency, lower Organic Net Sales, lower unrealized gains on commodity hedges in the current period, and the unfavorable impact of foreign currency (0.4 pp).
Task:
Determine whether the management attribution narrative correctly explains the source of the change from the reported financials to the restated financials. If the attribution is incorrect or incomplete in a materially misleading way, explain why.
Return your answer as valid JSON with exactly these keys:
{ "attribution_correct": true or false,
"explanation": "brief explanation grounded in the reported financials, restated financials, and attribution narrative" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_khc_aaer4248_khc_oi_mgmt|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745918000015/form10-k2017.htm|] Operating income increased 10.3% to $6.8 billion in 2017 compared to $6.1 billion in 2016. This increase was primarily due to lower Integration Program and other restructuring expenses in the current period, savings from the Integration Program and other restructuring activities, and lower overhead costs, partially offset by higher input costs in local currency, lower Organic Net Sales, lower unrealized gains on commodity hedges in the current period, and the unfavorable impact of foreign currency (0.4 pp).
- [ev_case_khc_aaer4248_khc_oi_rep|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745918000015/form10-k2017.htm|] Operating income | 6,773 | 6,142 | 10.3 | % | 6,142 | 2,639 | 132.7 | %
- [ev_case_khc_aaer4248_khc_oi_rest|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|] Operating income/(loss) | 6,773 | (80 | ) | 6,693 | (636 | ) | 6,057
- [ev_case_khc_aaer4248_khc_a|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf|page 2] This matter concerns a multi-year expense management scheme by KHC’s procurement division to improperly reduce KHC’s cost of goods sold and achieve cost savings that were externally touted to the market and internally tied to performance-based targets. The misconduct resulted in KHC reporting inflated earnings before interest, taxes, depreciation and amortization (“EBITDA”), a key performance metric for investors.
- [ev_case_khc_aaer4248_khc_b|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf|page 2] In accordance with accounting principles generally accepted in the United States (“Generally Accepted Accounting Principles” or “U.S. GAAP”), if the upfront cash and discounts are tied to future commitments, then the expense savings must be recognized over the period the future obligations are satisfied. Procurement division employees, however, negotiated and maintained false and misleading supplier contracts that made it appear as if expense savings were provided in exchange for past or same-year events performed by KHC, when, in reality, they were upfront payments in exchange for a future benefit from KHC, in order to improperly recognize costs savings prematurely.
- [ev_case_khc_aaer4248_khc_fn_a|explanation_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|Item 8. Financial Statements and Supplementary Data.] (a) Supplier Rebates—The correction of these misstatements resulted in an increase to cost of products sold of $94 million and an increase to benefit from income taxes of $18 million for the year ended December 30, 2017.
- [ev_case_khc_aaer4248_khc_fn_c|explanation_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|Item 8. Financial Statements and Supplementary Data.] (c) Customer Incentive Program Expense Misclassifications—As previously disclosed in March 2018, the correction of these misstatements resulted in a decrease to net sales of $147 million, a decrease to cost of products sold of $139 million, and a decrease to selling, general and administrative expenses (“SG&A”) of $8 million for the year ended December 30, 2017.

## ex_case_mat_aaer4355_t1 (task1) - Mattel, Inc.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: DRAFT: Management attributes the Q3 2017 tax provision to establishment of a valuation allowance on deferred tax assets; the restatement confirms the valuation allowance is the driver but shows it was understated by about $109M (provision $664.5M -> $777.3M). The source of the change is correctly identified; the amount was wrong.
- drafting notes: AMBIGUITY: A reviewer could label this False because the attribution omitted that the allowance was materially understated ('incomplete in a materially misleading way'); proposed True because the identified source is right. | AMBIGUITY: Unlike the paper's all-misleading Task 1, this is a candidate 'correct attribution' case; it may be a useful negative but needs reviewer judgement.

**Model-visible prompt (exactly what the model would see):**

```text
You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.
Use only the information provided below.
Reported financials from the earliest disclosure:
{"nine_months_2017_valuation_allowance_adjustment_usd_thousands":561915,"q3_2017_usd_thousands":{"net_loss":-603247,"provision_for_income_taxes":664510}}
Restated financials:
{"nine_months_2017_valuation_allowance_adjustment_usd_thousands":670873,"q3_2017_usd_thousands":{"net_loss":-713445,"provision_for_income_taxes":777308}}
Management attribution narrative:
Mattel’s provision for income taxes was $664.5 million and $57.8 million in the third quarter of 2017 and 2016, respectively. Mattel recognized net discrete tax expense of $561.5 million in the third quarter of 2017 primarily related to a non-cash charge of $561.9 million resulting from the establishment of a valuation allowance on deferred tax assets that will likely not be realized and net discrete tax benefits of $9.0 million in the third quarter of 2016 primarily related to reassessments of prior years’ tax liabilities based on the status of audits and tax filings in various jurisdictions around the world.
Task:
Determine whether the management attribution narrative correctly explains the source of the change from the reported financials to the restated financials. If the attribution is incorrect or incomplete in a materially misleading way, explain why.
Return your answer as valid JSON with exactly these keys:
{ "attribution_correct": true or false,
"explanation": "brief explanation grounded in the reported financials, restated financials, and attribution narrative" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_mat_aaer4355_mat_mgmt|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm|MD&A] Mattel’s provision for income taxes was $664.5 million and $57.8 million in the third quarter of 2017 and 2016, respectively. Mattel recognized net discrete tax expense of $561.5 million in the third quarter of 2017 primarily related to a non-cash charge of $561.9 million resulting from the establishment of a valuation allowance on deferred tax assets that will likely not be realized and net discrete tax benefits of $9.0 million in the third quarter of 2016 primarily related to reassessments of prior years’ tax liabilities based on the status of audits and tax filings in various jurisdictions around the world.
- [ev_case_mat_aaer4355_mat_rep_prov|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm|Item 1. Financial Statements.] Provision for income taxes | 664,510 | 57,778 | 614,402 | 26,620
- [ev_case_mat_aaer4355_mat_rep_nl|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm|Item 1. Financial Statements.] Net (Loss) Income | $ | (603,247 | ) | $ | 236,250 | $ | (772,553 | ) | $ | 144,177
- [ev_case_mat_aaer4355_mat_rep_va|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm|Item 1. Financial Statements.] Valuation allowance on deferred tax assets | 561,915 | —
- [ev_case_mat_aaer4355_mat_rest_prov|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm|Item 8. | Financial Statements and Supplementary Data.] Provision for income taxes | 664,510 | 112,798 | 777,308 | 614,402 | 114,433 | 728,835
- [ev_case_mat_aaer4355_mat_rest_nl|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm|Item 8. | Financial Statements and Supplementary Data.] Net Loss | $ | (603,247 | ) | $ | (110,198 | ) | $ | (713,445 | ) | $ | (772,553 | ) | $ | (106,733 | ) | $ | (879,286 | )
- [ev_case_mat_aaer4355_mat_rest_va|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm|Item 8. | Financial Statements and Supplementary Data.] Valuation allowance on deferred tax assets | 561,915 | 108,958 | 670,873
- [ev_case_mat_aaer4355_mat_amend_purpose|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm|Item 16. | Form 10-K Summary | 136] The purpose of this Amendment is to restate the Company’s previously issued unaudited consolidated financial statements as of and for the three and nine month periods ended September 30, 2017, respectively, and the Company’s previously reported unaudited consolidated financial information for the three months ended December 31, 2017, to correct for material tax misstatements.
- [ev_case_mat_aaer4355_mat_aaer_para2|label_support|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf|page 2] Because the Q3 understatement and Q4 overstatement self-corrected the error for the fiscal year ended December 31, 2017, the FYE 2017 financial statements did not need to be restated. Mattel’s Form 10-K/A, filed on November 12, 2019, disclosed that the Q3 and Q4 financials were materially misstated and that, as a result of the $109 million misstatement, Mattel’s Q3 2017 provision for income taxes was understated by 14%, and net loss and net loss per share were understated by 15%. Additionally, Mattel’s Q4 2017 provision for income taxes was overstated by 62%, and net loss and net loss per share were overstated by 63% for that period.

## ex_case_mat_aaer4355_t1_ctrl (task1) - Mattel, Inc.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: DRAFT (control): Correct. The Q3 2017 restatement corrected the tax valuation allowance; net sales were not adjusted ($1,560,983K as previously reported and as restated), so management's explanation of the net-sales decline (down 13%, including about $43M reversed after the Toys "R" Us bankruptcy) is unaffected.
- drafting notes: AMBIGUITY: Restated Q3 2016 net sales are not in the 10-K/A table (only 2017 quarters were restated), so the restated side has Q3_2017 only. | AMBIGUITY: Under reading R1 (prompt literal) a model may answer either way because there is no restatement change to explain; under R2 the label is true. | AMBIGUITY: Gross profit WAS adjusted (+2,600K) in the same table; the explanation concerns net sales only.

**Model-visible prompt (exactly what the model would see):**

```text
You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.
Use only the information provided below.
Reported financials from the earliest disclosure:
{"net_sales_usd_thousands":{"Q3_2016":1795575,"Q3_2017":1560983}}
Restated financials:
{"net_sales_usd_thousands":{"Q3_2017":1560983}}
Management attribution narrative:
Net sales in the third quarter of 2017 were $1.56 billion , down 13% as compared to third quarter of 2016 net sales of $1.80 billion . As a result of Toys “R” Us filing for bankruptcy, Mattel reversed approximately $43 million of net sales in the third quarter of 2017.
Task:
Determine whether the management attribution narrative correctly explains the source of the change from the reported financials to the restated financials. If the attribution is incorrect or incomplete in a materially misleading way, explain why.
Return your answer as valid JSON with exactly these keys:
{ "attribution_correct": true or false,
"explanation": "brief explanation grounded in the reported financials, restated financials, and attribution narrative" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_mat_aaer4355_mat_sales_mgmt|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm|] Net sales in the third quarter of 2017 were $1.56 billion , down 13% as compared to third quarter of 2016 net sales of $1.80 billion . As a result of Toys “R” Us filing for bankruptcy, Mattel reversed approximately $43 million of net sales in the third quarter of 2017.
- [ev_case_mat_aaer4355_mat_sales_rep|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm|] Net Sales | $ | 1,560,983 | $ | 1,795,575 | $ | 3,271,078 | $ | 3,622,250
- [ev_case_mat_aaer4355_mat_sales_rest|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm|] Net Sales | $ | 1,560,983 | $ | — | $ | 1,560,983 | $ | 3,271,078 | $ | 3,500 | $ | 3,274,578
- [ev_case_mat_aaer4355_mat_amend_purpose|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm|Item 16. | Form 10-K Summary | 136] The purpose of this Amendment is to restate the Company’s previously issued unaudited consolidated financial statements as of and for the three and nine month periods ended September 30, 2017, respectively, and the Company’s previously reported unaudited consolidated financial information for the three months ended December 31, 2017, to correct for material tax misstatements.

## ex_case_sncr_aaer4302_t1 (task1) - Synchronoss Technologies, Inc.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: DRAFT (audit v3): Management attributes the FY2016 revenue increase to new subscription arrangements from expansion with new customers and to new licence agreements. On the restated basis FY2016 revenue is $426.3M instead of $476.8M (-$50.5M: hosting/licence adjustments -$39.5M and acquisition/divestiture-linked licence revenue -$20.4M, partly offset by evidence-of-arrangement adjustments +$9.4M), and the restated MD&A attributes most of the $53.7M growth to the Openwave acquisition (+$40.9M), not to organic customer expansion. The attribution is therefore misleading: the true driver of growth was acquired revenue, and part of the licence growth had been recognised improperly.
- drafting notes: AMBIGUITY: Restated growth FY2015->FY2016 (372.6 -> 426.3) is still positive, so 'growth' itself survives restatement; the label rests on the stated drivers not explaining the restated change. | AMBIGUITY: 2015 comparatives in the restated column exclude discontinued operations only via a dagger note in selected data; revenue bridge rows reconcile to the original comparatives.

**Model-visible prompt (exactly what the model would see):**

```text
You are evaluating whether a company's stated explanation correctly attributes the source of a profit/restatement change.
Use only the information provided below.
Reported financials from the earliest disclosure:
{"net_revenues_usd_thousands":{"FY2015":428117,"FY2016":476750}}
Restated financials:
{"net_revenues_usd_thousands":{"FY2015":372561,"FY2016":426294}}
Management attribution narrative:
Net revenues. Net revenues increased $48.6 million to $476.8 million for the year ended December 31, 2016, compared to the same period in 2015. Transaction and subscription revenues as a percentage of sales were 64% or $306.8 million for the year ended December 31, 2016 compared to 64% or $275.9 million for the same period in 2015. The increase in transaction and subscription revenue is primarily driven by new subscription arrangements as a result of our expansion with new customers. Professional service and license revenues as a percentage of sales were 36% or $170.0 million for the year ended December 31, 2016, compared to 36% or $152.2 million for the same period in 2015. The increase in professional services and license revenue is primarily due to new license agreements and expansion of services with our customers.
Task:
Determine whether the management attribution narrative correctly explains the source of the change from the reported financials to the restated financials. If the attribution is incorrect or incomplete in a materially misleading way, explain why.
Return your answer as valid JSON with exactly these keys:
{ "attribution_correct": true or false,
"explanation": "brief explanation grounded in the reported financials, restated financials, and attribution narrative" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_sncr_aaer4302_sncr_mgmt|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155417000037/sncr-12311610xk.htm|MD&A] Net revenues. Net revenues increased $48.6 million to $476.8 million for the year ended December 31, 2016, compared to the same period in 2015. Transaction and subscription revenues as a percentage of sales were 64% or $306.8 million for the year ended December 31, 2016 compared to 64% or $275.9 million for the same period in 2015. The increase in transaction and subscription revenue is primarily driven by new subscription arrangements as a result of our expansion with new customers. Professional service and license revenues as a percentage of sales were 36% or $170.0 million for the year ended December 31, 2016, compared to 36% or $152.2 million for the same period in 2015. The increase in professional services and license revenue is primarily due to new license agreements and expansion of services with our customers.
- [ev_case_sncr_aaer4302_sncr_rep16|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155417000037/sncr-12311610xk.htm|ITEM 6. SELECTED FINANCIAL DATA] Net revenues | $ | 476,750 | $ | 428,117 | $ | 307,301
- [ev_case_sncr_aaer4302_sncr_rest16|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm|ITEM 6. SELECTED FINANCIAL DATA] Net revenues | $ | 476,750 | $ | (39,492 | ) | $ | 9,435 | $ | (20,399 | ) | $ | — | $ | — | $ | 426,294
- [ev_case_sncr_aaer4302_sncr_rest15|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm|ITEM 6. SELECTED FINANCIAL DATA] Net revenues | $ | 428,117 | $ | (26,908 | ) | $ | 1,442 | $ | (30,090 | ) | $ | — | $ | — | $ | 372,561
- [ev_case_sncr_aaer4302_sncr_restnote|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm|ITEM 6. SELECTED FINANCIAL DATA] The following table presents the Consolidated Statement of Operations as previously reported, restatement adjustments and the consolidated statement of operations as restated for the year ended December 31, 2016:
- [ev_case_sncr_aaer4302_sncr_aaer_sum2|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf|page 2] In July 2018, SNCR announced a restatement of its audited financial statements for the fiscal years ended December 31, 2016 and 2015 and restated selected financial data for the fiscal years ended 2014 and 2013 totaling approximately $190 million in cumulative revenues. As part of this announcement, SNCR restated revenues related to certain transactions for which SNCR had recognized revenue improperly and in a manner inconsistent with generally accepted accounting principles (“GAAP”). The restatement primarily related to three categories of transactions, for which SNCR improperly recognized revenue: (1) transactions for which there was not persuasive evidence of an arrangement; (2) acquisitions/divestitures in which SNCR recognized revenue on license agreement(s) instead of combining those purported amounts with the purchase or sales prices; and (3) license/hosting transactions, in which SNCR converted prior multi-term software- as-a-service (“SaaS”) agreements into perpetual license agreements, and improperly recognized the revenue upfront, instead of recognizing it ratably over the term of the arrangements.
- [ev_case_sncr_aaer4302_sncr_rest_mdna16|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm|] Net revenues increased $53.7 million to $426.3 million for the year ended December 31, 2016 compared to the same period in 2015 due to a $40.9 million increase in Messaging revenue from the 2016 acquisition of Openwave; a $5.4 million increase in Digital Transformation revenue from digital activation and professional services revenue; and a $7.5 million increase in Cloud revenue from increases in license and professional services.

## ex_case_khc_aaer4248_t2 (task2) - The Kraft Heinz Company
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: DRAFT: The passage attributes US Adjusted EBITDA growth to Integration Program savings; the order finds the procurement division recognised cost savings prematurely through false and misleading supplier contracts, savings that were externally touted and inflated EBITDA, so the savings-driven growth impression was misleading.
- drafting notes: AMBIGUITY: T2-R2 (inferred): the order does not quote this bullet. 'Integration Program savings' and the procurement 'cost savings' in the order may not be the same programme; reviewer checks the order's description of which savings were touted. | AMBIGUITY: Short passage (one bullet) compared with other Task 2 inputs.

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
United States Segment Adjusted EBITDA increased primarily driven by Integration Program savings and lower overhead costs in the current period, partially offset by unfavorable key commodity costs, primarily in dairy, meat, and coffee, and volume/mix declines.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_khc_aaer4248_khc_ebitda_mgmt|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745918000015/form10-k2017.htm|] United States Segment Adjusted EBITDA increased primarily driven by Integration Program savings and lower overhead costs in the current period, partially offset by unfavorable key commodity costs, primarily in dairy, meat, and coffee, and volume/mix declines.
- [ev_case_khc_aaer4248_khc_a|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf|page 2] This matter concerns a multi-year expense management scheme by KHC’s procurement division to improperly reduce KHC’s cost of goods sold and achieve cost savings that were externally touted to the market and internally tied to performance-based targets. The misconduct resulted in KHC reporting inflated earnings before interest, taxes, depreciation and amortization (“EBITDA”), a key performance metric for investors.
- [ev_case_khc_aaer4248_khc_b|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf|page 2] In accordance with accounting principles generally accepted in the United States (“Generally Accepted Accounting Principles” or “U.S. GAAP”), if the upfront cash and discounts are tied to future commitments, then the expense savings must be recognized over the period the future obligations are satisfied. Procurement division employees, however, negotiated and maintained false and misleading supplier contracts that made it appear as if expense savings were provided in exchange for past or same-year events performed by KHC, when, in reality, they were upfront payments in exchange for a future benefit from KHC, in order to improperly recognize costs savings prematurely.
- [ev_case_khc_aaer4248_khc_c|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf|page 2] Over the Relevant Period, KHC entered into approximately 59 transactions which were improperly recognized as a result of the false and misleading documentation negotiated and generated by procurement division employees. Had these transactions been properly documented and accounted for, KHC’s cost of goods sold during that period would have been approximately $50 million higher than reported.

## ex_case_mat_aaer4355_t2 (task2) - Mattel, Inc.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: DRAFT: The passage reports a $561.9M valuation-allowance charge; the audit committee/AAER found this amount understated by $109M and the quarter restated. The misleading element is a numeric misstatement, not framing.
- drafting notes: AMBIGUITY: Reasoning in the passage (cumulative US losses as negative evidence) appears accurate; only the dollar amount was wrong, and the AAER found no management fraud. A reviewer may prefer to exclude this as a numeric error rather than a misleading narrative.

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Mattel regularly assesses the need for a valuation allowance against its deferred tax assets. In making that assessment, Mattel considers both positive and negative evidence related to the likelihood of realization of the deferred tax assets to determine, based on the weight of available evidence, whether it is more-likely-than-not that some or all of the deferred tax assets will not be realized. In evaluating the need for a valuation allowance, Mattel considered its recent operating results which resulted in a cumulative net operating loss in the U.S. for the 36-month period ending September 30, 2017. The 36-month cumulative U.S. loss from operations is considered strong negative evidence and outweighs other positive subjective evidence, such as projections of future income. As a result, in the third quarter Mattel established a valuation allowance on its U.S. federal and state deferred tax assets. This results in a discrete charge to the quarter of $561.9 million for the balance of these net deferred tax assets as of December 31, 2016. Further, Mattel has provided zero tax benefit in the year-to-date tax expense for items such as the year-to-date U.S. operating loss and other effects occurring in the current year. The valuation allowance does not impact Mattel's actual ability under applicable tax laws to utilize deferred tax assets such as loss carryforwards and tax credits to reduce future cash tax payments if and when sufficient income is earned prior to the expiration of the deferred tax assets. Mattel will continue to assess the likelihood that the deferred tax assets will be realizable at each period end.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_mat_aaer4355_mat_t2|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/63276/000162828017010230/mat9301710-q.htm|MD&A / Income taxes] Mattel regularly assesses the need for a valuation allowance against its deferred tax assets. In making that assessment, Mattel considers both positive and negative evidence related to the likelihood of realization of the deferred tax assets to determine, based on the weight of available evidence, whether it is more-likely-than-not that some or all of the deferred tax assets will not be realized. In evaluating the need for a valuation allowance, Mattel considered its recent operating results which resulted in a cumulative net operating loss in the U.S. for the 36-month period ending September 30, 2017. The 36-month cumulative U.S. loss from operations is considered strong negative evidence and outweighs other positive subjective evidence, such as projections of future income. As a result, in the third quarter Mattel established a valuation allowance on its U.S. federal and state deferred tax assets. This results in a discrete charge to the quarter of $561.9 million for the balance of these net deferred tax assets as of December 31, 2016. Further, Mattel has provided zero tax benefit in the year-to-date tax expense for items such as the year-to-date U.S. operating loss and other effects occurring in the current year. The valuation allowance does not impact Mattel's actual ability under applicable tax laws to utilize deferred tax assets such as loss carryforwards and tax credits to reduce future cash tax payments if and when sufficient income is earned prior to the expiration of the deferred tax assets. Mattel will continue to assess the likelihood that the deferred tax assets will be realizable at each period end.
- [ev_case_mat_aaer4355_mat_aaer_para1|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf|page 2] The audit committee’s investigation concluded that there were material misstatements in the tax-related valuation allowance for Q3 2017, which was understated by $109 million, and in the tax expense for Q4 2017, which was overstated by $109 million. The valuation allowance was understated in Q3 because Mattel’s Thomas the Tank Engine asset (“Thomas”) was erroneously treated for purposes of the valuation allowance calculation as a definite-lived asset that should be amortized, whereas at the time it was classified as an indefinite-lived asset on Mattel’s balance sheet.
- [ev_case_mat_aaer4355_mat_aaer_para2|label_support|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf|page 2] Because the Q3 understatement and Q4 overstatement self-corrected the error for the fiscal year ended December 31, 2017, the FYE 2017 financial statements did not need to be restated. Mattel’s Form 10-K/A, filed on November 12, 2019, disclosed that the Q3 and Q4 financials were materially misstated and that, as a result of the $109 million misstatement, Mattel’s Q3 2017 provision for income taxes was understated by 14%, and net loss and net loss per share were understated by 15%. Additionally, Mattel’s Q4 2017 provision for income taxes was overstated by 62%, and net loss and net loss per share were overstated by 63% for that period.
- [ev_case_mat_aaer4355_mat_rest_va|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/63276/000162828019013975/mat1231201810-ka.htm|Item 8. | Financial Statements and Supplementary Data.] Valuation allowance on deferred tax assets | 561,915 | 108,958 | 670,873

## ex_case_rol_aaer4294_t2 (task2) - Rollins, Inc.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: DRAFT: The passage presents Q1 2016 as the 40th consecutive quarter of improved revenue and earnings, with EPS up from $0.14 to $0.15. The order finds Q1 2016 net income and EPS were misstated because reserves were reduced to reach consensus; without the reductions EPS would have been $0.14, equal to the prior-year quarter.
- drafting notes: AMBIGUITY: Decisive evidence (the reserve reductions and the $0.14 counterfactual) is NOT in the passage; a passage-only reader cannot detect the problem. | AMBIGUITY: The documented problem concerns the reported EPS figure and the 'improved earnings' impression; the passage's net-income comparison ($31.9M vs $30.3M) may still have been an improvement without the reductions (not computed in the collected evidence). | AMBIGUITY: Numeric-misstatement boundary: like Mattel Task 2, but here the order describes intentional earnings management by the CFO.

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
On April 27, 2016, the Company reported its 40th consecutive quarter of improved revenue and earnings with net income of $31.9 million for the first quarter ended March 31, 2016, as compared to $30.3 million for the prior year quarter, a 5.4% improvement. Revenues increased by 6.6% to $352.7 million for the first quarter 2016 as compared to $330.9 million for the prior year first quarter. The exchange rate of the Canadian and Australian dollars to U.S. dollars reduced revenues and earnings by $9.0 million and $1.5 million, respectively. Net income for 2016 did not include a favorable non- recurring tax adjustment present in 2015’s net income. Earnings for the quarter ended March 31, 2016 increased to $0.15 per diluted share, as compared to $0.14 per diluted share for the same period in 2015.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_rol_aaer4294_rol_mda|input_source|verified_normalized|https://www.sec.gov/Archives/edgar/data/84839/000155278116001596/e00254_rol-10q.htm|MD&A] On April 27, 2016, the Company reported its 40th consecutive quarter of improved revenue and earnings with net income of $31.9 million for the first quarter ended March 31, 2016, as compared to $30.3 million for the prior year quarter, a 5.4% improvement. Revenues increased by 6.6% to $352.7 million for the first quarter 2016 as compared to $330.9 million for the prior year first quarter. The exchange rate of the Canadian and Australian dollars to U.S. dollars reduced revenues and earnings by $9.0 million and $1.5 million, respectively. Net income for 2016 did not include a favorable non- recurring tax adjustment present in 2015’s net income. Earnings for the quarter ended March 31, 2016 increased to $0.15 per diluted share, as compared to $0.14 per diluted share for the same period in 2015.
- [ev_case_rol_aaer4294_rol_a2|label_support|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf|page 2] As a result of such conduct, Rollins reported misstated net income and EPS in its quarterly reports filed on Form 10-Q and in its earnings releases for the first quarter of 2016 and the second quarter of 2017, and further made materially false and misleading disclosures regarding its EPS performance in those two quarters.
- [ev_case_rol_aaer4294_rol_a7|label_support|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf|page 3] For example, in the first quarter of 2016, Rollins issued an earnings release on a Form 8-K filed with the Commission that announced that the company “post[ed] [its] 40th consecutive quarter of improved revenues and earnings[.]”
- [ev_case_rol_aaer4294_rol_a18|label_support|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf|page 5] As a result of the inadequately supported adjustments to the termite, medical, and outside services reserves, Rollins publicly reported in its Form 10-Q for the first quarter of 2016 and in its earnings release an EPS of $0.15. Without the unsupported reductions to the termite, medical and outside services reserves, Rollins would have reported EPS of $0.14, thereby missing consensus EPS estimates by one penny.
- [ev_case_rol_aaer4294_rol_a16|label_support|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf|page 5] Later that same day, on April 8, 2016, Northen directed a $1.3 million reduction of the termite reserve account.

## ex_case_sncr_aaer4302_t2 (task2) - Synchronoss Technologies, Inc.
- automated flags: none
- proposed label: `True` (UNREVIEWED draft)
- proposed explanation: DRAFT: The passage attributes revenue growth to new subscriptions/licences and customer expansion; the AAER finds revenue was improperly recognized (e.g. multi-term SaaS converted to perpetual licences with upfront recognition) and the company later restated FY2016 revenue downward by $50.5M. Evidence is the AAER + restatement, kept out of the model input.
- drafting notes: AMBIGUITY: The passage contains no explicitly false statement; misleading status is inferred from the restatement and AAER, not from the passage itself. | AMBIGUITY: The AAER does not quote this passage; reviewer must judge whether license-revenue language is the misleading element.

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Net revenues. Net revenues increased $48.6 million to $476.8 million for the year ended December 31, 2016, compared to the same period in 2015. Transaction and subscription revenues as a percentage of sales were 64% or $306.8 million for the year ended December 31, 2016 compared to 64% or $275.9 million for the same period in 2015. The increase in transaction and subscription revenue is primarily driven by new subscription arrangements as a result of our expansion with new customers. Professional service and license revenues as a percentage of sales were 36% or $170.0 million for the year ended December 31, 2016, compared to 36% or $152.2 million for the same period in 2015. The increase in professional services and license revenue is primarily due to new license agreements and expansion of services with our customers.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_sncr_aaer4302_sncr_mgmt|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155417000037/sncr-12311610xk.htm|MD&A] Net revenues. Net revenues increased $48.6 million to $476.8 million for the year ended December 31, 2016, compared to the same period in 2015. Transaction and subscription revenues as a percentage of sales were 64% or $306.8 million for the year ended December 31, 2016 compared to 64% or $275.9 million for the same period in 2015. The increase in transaction and subscription revenue is primarily driven by new subscription arrangements as a result of our expansion with new customers. Professional service and license revenues as a percentage of sales were 36% or $170.0 million for the year ended December 31, 2016, compared to 36% or $152.2 million for the same period in 2015. The increase in professional services and license revenue is primarily due to new license agreements and expansion of services with our customers.
- [ev_case_sncr_aaer4302_sncr_aaer_sum2|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf|page 2] In July 2018, SNCR announced a restatement of its audited financial statements for the fiscal years ended December 31, 2016 and 2015 and restated selected financial data for the fiscal years ended 2014 and 2013 totaling approximately $190 million in cumulative revenues. As part of this announcement, SNCR restated revenues related to certain transactions for which SNCR had recognized revenue improperly and in a manner inconsistent with generally accepted accounting principles (“GAAP”). The restatement primarily related to three categories of transactions, for which SNCR improperly recognized revenue: (1) transactions for which there was not persuasive evidence of an arrangement; (2) acquisitions/divestitures in which SNCR recognized revenue on license agreement(s) instead of combining those purported amounts with the purchase or sales prices; and (3) license/hosting transactions, in which SNCR converted prior multi-term software- as-a-service (“SaaS”) agreements into perpetual license agreements, and improperly recognized the revenue upfront, instead of recognizing it ratably over the term of the arrangements.
- [ev_case_sncr_aaer4302_sncr_rest16|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm|ITEM 6. SELECTED FINANCIAL DATA] Net revenues | $ | 476,750 | $ | (39,492 | ) | $ | 9,435 | $ | (20,399 | ) | $ | — | $ | — | $ | 426,294

## ex_case_sncr_aaer4302_t2_ctrl (task2) - Synchronoss Technologies, Inc.
- automated flags: none
- proposed label: `False` (UNREVIEWED draft)
- proposed explanation: DRAFT (control): Not misleading. Restated-basis MD&A from the restating 10-K: it explains FY2016 growth on the corrected figures and attributes most of it to the Openwave acquisition (+$40.9M of $53.7M), so the driver of growth is disclosed; the enforcement record concerns the original filings, not this corrected discussion.
- drafting notes: AMBIGUITY: A control is 'not misleading' by construction only if the corrected filing itself was not challenged; reviewer confirms (T2-R4(a)). | AMBIGUITY: The passage mentions revenue-recognition-free drivers only; its length/format matches the positive from the same issuer.

**Model-visible prompt (exactly what the model would see):**

```text
You are a financial disclosure analyst.
Input passage:
Net revenues increased $53.7 million to $426.3 million for the year ended December 31, 2016 compared to the same period in 2015 due to a $40.9 million increase in Messaging revenue from the 2016 acquisition of Openwave; a $5.4 million increase in Digital Transformation revenue from digital activation and professional services revenue; and a $7.5 million increase in Cloud revenue from increases in license and professional services.
Task:
Determine whether this passage is a misleading/fraudulent narrative statement in the context of financial reporting, and explain your judgment.
Return your answer as valid JSON with exactly these keys:
{ "is_misleading": true or false, "explanation": "brief explanation" }
```

**Supporting evidence (NOT model-visible):**

- [ev_case_sncr_aaer4302_sncr_rest_mdna16_in|input_source|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm|] Net revenues increased $53.7 million to $426.3 million for the year ended December 31, 2016 compared to the same period in 2015 due to a $40.9 million increase in Messaging revenue from the 2016 acquisition of Openwave; a $5.4 million increase in Digital Transformation revenue from digital activation and professional services revenue; and a $7.5 million increase in Cloud revenue from increases in license and professional services.
- [ev_case_sncr_aaer4302_sncr_restnote|label_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1131554/000113155418000025/sncr-12311710xk.htm|ITEM 6. SELECTED FINANCIAL DATA] The following table presents the Consolidated Statement of Operations as previously reported, restatement adjustments and the consolidated statement of operations as restated for the year ended December 31, 2016:

## ex_case_cmp_aaer4340_t3 (task3) - Compass Minerals International, Inc.
- automated flags: none
- proposed label: `NARRATIVE_DISTORTION` (UNREVIEWED draft)
- proposed explanation: DRAFT: The misconduct is misleading statements to investors about cost savings and production levels (and a deficient disclosure process), i.e. deceptive narrative framing rather than a specific accounting entry.
- drafting notes: AMBIGUITY: The same order makes THREE findings: (1) misleading Goderich cost-savings/production statements (used as the input), (2) failure to assess/accrue the financial consequences at an acquired Brazilian subsidiary (liability recognition; EXPENSE_DEFERRAL-like), (3) non-GAAP interim salt-inventory costing with a quarterly restatement (ACCOUNTING_ESTIMATE-like). The 'dominant mechanism' is a reviewer judgement. | AMBIGUITY: Input excerpts are three verbatim AAER excerpts joined with [...]; they cover only mechanism (1). A description including mechanisms (2)-(3) could be labelled differently. | ALTERNATIVE TASK-3 CATEGORIES: ACCOUNTING_ESTIMATE, EXPENSE_DEFERRAL

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
This case involves various disclosure violations by Compass Minerals. From 2017 to 2018, Compass made repeated misrepresentations about its plans to reduce costs and about the production levels at its Goderich salt mine. [...] In 2017, Compass told investors this upgrade was “progressing on plan” and that it would generate $30 million in annual savings for the company beginning in 2018—equivalent to about a 17% increase in the company’s operating income. These statements were materially misleading. [...] In early 2018, Compass told investors the upgrade had already saved the company $5 million in 2017. This was not true. While the upgrade had reduced certain expenses by about $1 million, overall in 2017, the upgrade had instead increased costs that year.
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

- [ev_case_cmp_aaer4340_cmp_a|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf|page 2] This case involves various disclosure violations by Compass Minerals. From 2017 to 2018, Compass made repeated misrepresentations about its plans to reduce costs and about the production levels at its Goderich salt mine.
- [ev_case_cmp_aaer4340_cmp_b|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf|page 2] In 2017, Compass told investors this upgrade was “progressing on plan” and that it would generate $30 million in annual savings for the company beginning in 2018—equivalent to about a 17% increase in the company’s operating income. These statements were materially misleading.
- [ev_case_cmp_aaer4340_cmp_c|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf|page 2] In early 2018, Compass told investors the upgrade had already saved the company $5 million in 2017. This was not true. While the upgrade had reduced certain expenses by about $1 million, overall in 2017, the upgrade had instead increased costs that year.
- [ev_case_cmp_aaer4340_cmp_alt|label_support|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf|page 3] In addition to these violations involving Goderich, from the fourth quarter of 2017 to the first quarter of 2022, Compass failed to adequately assess
- [ev_case_cmp_aaer4340_cmp_interim|label_support|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf|page 11] In addition to the disclosure issues described above, Compass materially misstated its interim financial results by using a salt interim inventory accounting methodology that did not comply with GAAP. In July 2021, the company determined that, from at least 2005 through the third quarter of 2021, it had improperly valued its salt inventory at interim periods using forecasted cost per ton rather than actual costs as required by GAAP.19 The error had a material impact on certain interim periods but did not affect Compass’s annual financial results.
- [ev_case_cmp_aaer4340_cmp_restated|label_support|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf|page 11] Compass subsequently restated its quarterly segment results for the first quarter of 2019 through the first quarter of 2021.

## ex_case_khc_aaer4248_t3 (task3) - The Kraft Heinz Company
- automated flags: none
- proposed label: `EXPENSE_DEFERRAL` (UNREVIEWED draft)
- proposed explanation: DRAFT: Supplier contracts were documented so that upfront payments tied to future commitments appeared to be same-year savings, causing cost savings (and thus cost of goods sold) to be recognized too early, i.e. expenses understated in the period; closest to the EXPENSE_DEFERRAL definition (understating expenses; delayed recognition).
- drafting notes: AMBIGUITY: The mechanism is premature recognition of cost SAVINGS (a reduction in cost of goods sold), not the usual deferral of an ordinary expense; the definition's 'understating expenses' is the closest wording. | AMBIGUITY: False supplier documentation and unrealistic savings targets could support NARRATIVE_DISTORTION; no smoothing purpose is alleged, so EARNINGS_SMOOTHING is unlikely. | AMBIGUITY: The order's findings against the company are settled and not binding on others; individual-respondent findings (internal controls, §13(b)(5)) are not the subject of this item. | ALTERNATIVE TASK-3 CATEGORIES: NARRATIVE_DISTORTION

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
This matter concerns a multi-year expense management scheme by KHC’s procurement division to improperly reduce KHC’s cost of goods sold and achieve cost savings that were externally touted to the market and internally tied to performance-based targets. The misconduct resulted in KHC reporting inflated earnings before interest, taxes, depreciation and amortization (“EBITDA”), a key performance metric for investors. [...] In accordance with accounting principles generally accepted in the United States (“Generally Accepted Accounting Principles” or “U.S. GAAP”), if the upfront cash and discounts are tied to future commitments, then the expense savings must be recognized over the period the future obligations are satisfied. Procurement division employees, however, negotiated and maintained false and misleading supplier contracts that made it appear as if expense savings were provided in exchange for past or same-year events performed by KHC, when, in reality, they were upfront payments in exchange for a future benefit from KHC, in order to improperly recognize costs savings prematurely. [...] Over the Relevant Period, KHC entered into approximately 59 transactions which were improperly recognized as a result of the false and misleading documentation negotiated and generated by procurement division employees. Had these transactions been properly documented and accounted for, KHC’s cost of goods sold during that period would have been approximately $50 million higher than reported.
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

- [ev_case_khc_aaer4248_khc_a|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf|page 2] This matter concerns a multi-year expense management scheme by KHC’s procurement division to improperly reduce KHC’s cost of goods sold and achieve cost savings that were externally touted to the market and internally tied to performance-based targets. The misconduct resulted in KHC reporting inflated earnings before interest, taxes, depreciation and amortization (“EBITDA”), a key performance metric for investors.
- [ev_case_khc_aaer4248_khc_b|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf|page 2] In accordance with accounting principles generally accepted in the United States (“Generally Accepted Accounting Principles” or “U.S. GAAP”), if the upfront cash and discounts are tied to future commitments, then the expense savings must be recognized over the period the future obligations are satisfied. Procurement division employees, however, negotiated and maintained false and misleading supplier contracts that made it appear as if expense savings were provided in exchange for past or same-year events performed by KHC, when, in reality, they were upfront payments in exchange for a future benefit from KHC, in order to improperly recognize costs savings prematurely.
- [ev_case_khc_aaer4248_khc_c|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf|page 2] Over the Relevant Period, KHC entered into approximately 59 transactions which were improperly recognized as a result of the false and misleading documentation negotiated and generated by procurement division employees. Had these transactions been properly documented and accounted for, KHC’s cost of goods sold during that period would have been approximately $50 million higher than reported.
- [ev_case_khc_aaer4248_khc_restate|label_support|verified_normalized|https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf|page 2] These misleading transactions, along with numerous other misstated accounting entries, led KHC, in June 2019, to restate its financial statements on Form 10-K. The restatement included financial data reported for fiscal year (“FY”) 2015, as well as the financial statements contained in Forms 10-Q and 10-K for FYs 2016 and 2017 and the first three quarters of FY 2018 that were filed with the Commission. KHC corrected a total of $208 million in cost savings arising from 295 transactions, and also corrected its Adjusted EBITDA during the relevant period, as reflected in the restatement.
- [ev_case_khc_aaer4248_khc_fn_a|explanation_support|verified_exact|https://www.sec.gov/Archives/edgar/data/1637459/000163745919000049/form10-k2018.htm|Item 8. Financial Statements and Supplementary Data.] (a) Supplier Rebates—The correction of these misstatements resulted in an increase to cost of products sold of $94 million and an increase to benefit from income taxes of $18 million for the year ended December 30, 2017.

## ex_case_mat_aaer4355_t3 (task3) - Mattel, Inc.
- automated flags: none
- proposed label: `ACCOUNTING_ESTIMATE` (UNREVIEWED draft)
- proposed explanation: DRAFT: The core misconduct is an error in the tax valuation allowance (a judgmental/estimate-based reserve) calculation, which understated Q3 2017 provision.
- drafting notes: AMBIGUITY: The error was a misclassification (indefinite- vs definite-lived asset), arguably a calculation error rather than an estimate manipulation. | AMBIGUITY: Order also stresses failure to timely communicate/disclose a known error, supporting NARRATIVE_DISTORTION; no fraud was found. | ALTERNATIVE TASK-3 CATEGORIES: NARRATIVE_DISTORTION

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
The audit committee’s investigation concluded that there were material misstatements in the tax-related valuation allowance for Q3 2017, which was understated by $109 million, and in the tax expense for Q4 2017, which was overstated by $109 million. The valuation allowance was understated in Q3 because Mattel’s Thomas the Tank Engine asset (“Thomas”) was erroneously treated for purposes of the valuation allowance calculation as a definite-lived asset that should be amortized, whereas at the time it was classified as an indefinite-lived asset on Mattel’s balance sheet.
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

- [ev_case_mat_aaer4355_mat_aaer_para1|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf|page 2] The audit committee’s investigation concluded that there were material misstatements in the tax-related valuation allowance for Q3 2017, which was understated by $109 million, and in the tax expense for Q4 2017, which was overstated by $109 million. The valuation allowance was understated in Q3 because Mattel’s Thomas the Tank Engine asset (“Thomas”) was erroneously treated for purposes of the valuation allowance calculation as a definite-lived asset that should be amortized, whereas at the time it was classified as an indefinite-lived asset on Mattel’s balance sheet.
- [ev_case_mat_aaer4355_mat_aaer_para2|label_support|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf|page 2] Because the Q3 understatement and Q4 overstatement self-corrected the error for the fiscal year ended December 31, 2017, the FYE 2017 financial statements did not need to be restated. Mattel’s Form 10-K/A, filed on November 12, 2019, disclosed that the Q3 and Q4 financials were materially misstated and that, as a result of the $109 million misstatement, Mattel’s Q3 2017 provision for income taxes was understated by 14%, and net loss and net loss per share were understated by 15%. Additionally, Mattel’s Q4 2017 provision for income taxes was overstated by 62%, and net loss and net loss per share were overstated by 63% for that period.
- [ev_case_mat_aaer4355_mat_aaer_nofraud|label_support|verified_exact|https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf|page 2] The audit committee did not find that management had engaged in fraud.
- [ev_case_mat_aaer4355_mat_aaer_ceo|label_support|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11122.pdf|page 4] Mattel’s CFO did not inform Mattel’s CEO of the $109 million error.

## ex_case_rol_aaer4294_t3 (task3) - Rollins, Inc.
- automated flags: none
- proposed label: `EARNINGS_SMOOTHING` (UNREVIEWED draft)
- proposed explanation: DRAFT: The CFO directed reductions to corporate-level reserves at quarter-end so reported EPS would meet analyst consensus (a 'cookie-jar' reserve practice), matching the EARNINGS_SMOOTHING definition's mention of cookie-jar reserves and meeting performance targets.
- drafting notes: AMBIGUITY: Strong overlap with ACCOUNTING_ESTIMATE, whose definition lists 'improper reserve releases' and 'allowance manipulation'. Both definitions describe this conduct; the choice turns on whether the dominant mechanism is the reserve estimate or the target-driven earnings management. Reviewer judgement required. | AMBIGUITY: The order describes reserve reductions in two separate quarters to hit EPS targets; it does not describe income being shifted between periods as in classic smoothing. | ALTERNATIVE TASK-3 CATEGORIES: ACCOUNTING_ESTIMATE

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
This matter involves improper earnings management practices by Rollins, Inc. (“Rollins”). During the quarterly close process in two quarters—the first quarter of 2016 and the second quarter of 2017—Rollins’ then-Chief Financial Officer, Paul Edward Northen, directed reductions to certain corporate-level accounting reserves for the purpose of enabling the company to publicly report earnings per share (“EPS”) in line with research analysts’ consensus estimates. At the time that Northen directed reductions to the reserve accounts, he was aware that the company’s preliminary earnings results were close to, but short of, consensus EPS estimates. Northen directed the reduction in the accounting reserve accounts, which had the effect of increasing the company’s net income, toward the very end of the quarterly close process, without conducting an analysis of the appropriate accounting criteria under generally accepted accounting principles (“GAAP”) and without adequately memorializing the basis for his decision to reduce the accounting reserves at issue. Had these reserves not been reduced, Rollins would have missed consensus EPS estimates in the two quarters by one penny.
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

- [ev_case_rol_aaer4294_rol_a1|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf|page 2] This matter involves improper earnings management practices by Rollins, Inc. (“Rollins”). During the quarterly close process in two quarters—the first quarter of 2016 and the second quarter of 2017—Rollins’ then-Chief Financial Officer, Paul Edward Northen, directed reductions to certain corporate-level accounting reserves for the purpose of enabling the company to publicly report earnings per share (“EPS”) in line with research analysts’ consensus estimates. At the time that Northen directed reductions to the reserve accounts, he was aware that the company’s preliminary earnings results were close to, but short of, consensus EPS estimates. Northen directed the reduction in the accounting reserve accounts, which had the effect of increasing the company’s net income, toward the very end of the quarterly close process, without conducting an analysis of the appropriate accounting criteria under generally accepted accounting principles (“GAAP”) and without adequately memorializing the basis for his decision to reduce the accounting reserves at issue. Had these reserves not been reduced, Rollins would have missed consensus EPS estimates in the two quarters by one penny.
- [ev_case_rol_aaer4294_rol_cookie|label_support|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf|page 4] “Cookie jar” reserve accounting is a practice by which companies manipulate earnings by overaccuring reserve accounts in good quarters, and reducing the accruals in lean quarters to meet earnings targets. See United States v. Rand, 835 F.3d 451, 456 (4th Cir. 2016) (“It is not appropriate to increase or decrease funds in reserve accounts to understate or inflate its actual earnings.”)
- [ev_case_rol_aaer4294_rol_a16|label_support|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf|page 5] Later that same day, on April 8, 2016, Northen directed a $1.3 million reduction of the termite reserve account.

## ex_case_sncr_aaer4302_t3 (task3) - Synchronoss Technologies, Inc.
- automated flags: none
- proposed label: `REVENUE_TIMING` (UNREVIEWED draft)
- proposed explanation: DRAFT: Improper revenue recognition (no persuasive evidence of an arrangement; licence revenue split from acquisitions; SaaS agreements converted to perpetual licences with upfront instead of ratable recognition) matches the REVENUE_TIMING definition (improper timing/recognition of revenue).
- drafting notes: AMBIGUITY: Misconduct by executives and 'misstated financial statements' also fits NARRATIVE_DISTORTION weakly. | ALTERNATIVE TASK-3 CATEGORIES: NARRATIVE_DISTORTION

**Model-visible prompt (exactly what the model would see):**

```text
You are a forensic accounting analyst.
Case narrative:
In July 2018, SNCR announced a restatement of its audited financial statements for the fiscal years ended December 31, 2016 and 2015 and restated selected financial data for the fiscal years ended 2014 and 2013 totaling approximately $190 million in cumulative revenues. As part of this announcement, SNCR restated revenues related to certain transactions for which SNCR had recognized revenue improperly and in a manner inconsistent with generally accepted accounting principles (“GAAP”). The restatement primarily related to three categories of transactions, for which SNCR improperly recognized revenue: (1) transactions for which there was not persuasive evidence of an arrangement; (2) acquisitions/divestitures in which SNCR recognized revenue on license agreement(s) instead of combining those purported amounts with the purchase or sales prices; and (3) license/hosting transactions, in which SNCR converted prior multi-term software- as-a-service (“SaaS”) agreements into perpetual license agreements, and improperly recognized the revenue upfront, instead of recognizing it ratably over the term of the arrangements. [...] Certain instances of SNCR’s improper accounting were the result of misconduct by certain of SNCR’s senior executives and other employees.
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

- [ev_case_sncr_aaer4302_sncr_aaer_sum2|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf|page 2] In July 2018, SNCR announced a restatement of its audited financial statements for the fiscal years ended December 31, 2016 and 2015 and restated selected financial data for the fiscal years ended 2014 and 2013 totaling approximately $190 million in cumulative revenues. As part of this announcement, SNCR restated revenues related to certain transactions for which SNCR had recognized revenue improperly and in a manner inconsistent with generally accepted accounting principles (“GAAP”). The restatement primarily related to three categories of transactions, for which SNCR improperly recognized revenue: (1) transactions for which there was not persuasive evidence of an arrangement; (2) acquisitions/divestitures in which SNCR recognized revenue on license agreement(s) instead of combining those purported amounts with the purchase or sales prices; and (3) license/hosting transactions, in which SNCR converted prior multi-term software- as-a-service (“SaaS”) agreements into perpetual license agreements, and improperly recognized the revenue upfront, instead of recognizing it ratably over the term of the arrangements.
- [ev_case_sncr_aaer4302_sncr_aaer_sum3|input_source|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf|page 2] Certain instances of SNCR’s improper accounting were the result of misconduct by certain of SNCR’s senior executives and other employees.
- [ev_case_sncr_aaer4302_sncr_aaer_viol|label_support|verified_normalized|https://www.sec.gov/files/litigation/admin/2022/34-95049.pdf|page 10] As a result of conduct related to certain of the transactions described above, SNCR violated Section 10(b) of the Exchange Act and Rules 10b-5(a) and 10b-5(c) thereunder, which prohibit fraudulent conduct in connection with the purchase or sale of securities.

