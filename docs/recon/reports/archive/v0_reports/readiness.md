# Dataset readiness & exclusion report

Counts: {'cases': 3, 'sources': 10, 'evidence': 34, 'examples': 7, 'reviews': 0, 'split_manifests': 0}

Issues: none
Formal-run ready: **False**

## task1
- examples: 2; eligible (development): 2; eligible (formal, human-reviewed): 0
- review status: {'unreviewed': 2}
- label distribution (eligible): {'False': 1, 'True': 1}
- exclusion reasons: none

## task2
- examples: 2; eligible (development): 2; eligible (formal, human-reviewed): 0
- review status: {'unreviewed': 2}
- label distribution (eligible): {'True': 2}  **(single-class: macro-F1 and binary F1 diverge; see PROTOCOL)**
- exclusion reasons: none

## task3
- examples: 3; eligible (development): 3; eligible (formal, human-reviewed): 0
- review status: {'unreviewed': 3}
- label distribution (eligible): {'REVENUE_TIMING': 1, 'NARRATIVE_DISTORTION': 1, 'ACCOUNTING_ESTIMATE': 1}
- exclusion reasons: none

## Case x task coverage

| case | task1 | task2 | task3 |
|---|---|---|---|
| case_sncr_aaer4302 | usable | usable | usable |
| case_cmp_aaer4340 | not_constructed: No supported comparison for management's cost-savings explanation: the AAER's only restatement concerns interim salt-inventory costing (quarterly segment results Q1 2019-Q1 2021), for which no management attribution of a performance change was collected and the restated 10-Q/A or later-period documents were not downloaded in this pass. Not constructed (nothing invented); could be revisited by collecting those filings. | not_constructed: The statements charged by the AAER were made on earnings calls (May 2017, Feb 2018, May 2018), which are not SEC filings and were not collected; the FY2017 10-K passage that was downloaded is hedged and is not identified in the AAER as a charged statement. Labeling it misleading merely because of the enforcement action would be unsupported. | usable |
| case_mat_aaer4355 | usable | usable | usable |

## Validation errors

none
