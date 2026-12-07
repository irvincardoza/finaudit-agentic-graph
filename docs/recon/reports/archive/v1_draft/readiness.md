# Dataset readiness & exclusion report

Counts: {'cases': 5, 'sources': 15, 'evidence': 53, 'examples': 10, 'reviews': 0, 'split_manifests': 0}

Issues: none
Formal-run ready: **False**

## task1
- examples: 2; eligible (development): 2; eligible (formal, human-reviewed): 0
- review status: {'unreviewed': 2}
- label distribution (eligible): {'False': 1, 'True': 1}
- exclusion reasons: none

## task2
- examples: 3; eligible (development): 3; eligible (formal, human-reviewed): 0
- review status: {'unreviewed': 3}
- label distribution (eligible): {'True': 3}  **(single-class: macro-F1 and binary F1 diverge; see PROTOCOL)**
- exclusion reasons: none

## task3
- examples: 5; eligible (development): 5; eligible (formal, human-reviewed): 0
- review status: {'unreviewed': 5}
- label distribution (eligible): {'REVENUE_TIMING': 1, 'NARRATIVE_DISTORTION': 1, 'ACCOUNTING_ESTIMATE': 1, 'EXPENSE_DEFERRAL': 1, 'EARNINGS_SMOOTHING': 1}
- exclusion reasons: none

## Case x task coverage

| case | task1 | task2 | task3 |
|---|---|---|---|
| case_sncr_aaer4302 | usable | usable | usable |
| case_cmp_aaer4340 | not_constructed: No supported comparison for management's cost-savings explanation: the AAER's only restatement concerns interim salt-inventory costing (quarterly segment results Q1 2019-Q1 2021), for which no management attribution of a performance change was collected and the restated 10-Q/A or later-period documents were not downloaded in this pass. Not constructed (nothing invented); could be revisited by collecting those filings. | not_constructed: The statements charged by the AAER were made on earnings calls (May 2017, Feb 2018, May 2018), which are not SEC filings and were not collected; the FY2017 10-K passage that was downloaded is hedged and is not identified in the AAER as a charged statement. Labeling it misleading merely because of the enforcement action would be unsupported. | usable |
| case_mat_aaer4355 | usable | usable | usable |
| case_khc_aaer4248 | not_constructed: PENDING, not constructed. The restated FY2017 cost of products sold combines several corrections: supplier rebates (+$94M, the AAER's subject) and a customer-incentive misclassification (-$139M), giving a net -$44M. A clean 'management's explanation vs corrected driver' comparison needs the original MD&A cost explanation (none found in the original 10-K text by keyword search) and a decomposition the collected evidence does not isolate. Comparable original/restated rows are collected as explanation_support evidence for a later decision. | not_constructed: Not constructed: no specific misleading disclosure passage identified in the order or located in the filings in this pass. | usable |
| case_rol_aaer4294 | not_constructed: Not constructed: the order does not describe a restatement or corrected financial statements, so there is no corrected financial evidence to compare with management's explanation; none was collected. | usable | usable |

## Validation errors

none
