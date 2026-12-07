import importlib.util

import pytest

# tests/recon/ test the afbrecon reconstruction (src/finaudit/recon); they need the optional `recon` packages
collect_ignore = [] if all(importlib.util.find_spec(m) for m in ("pydantic", "httpx", "bs4", "pypdf", "rouge_score")) else ["recon"]

from finaudit.graph.build import build_docgraph

FILING = """ITEM 7. MANAGEMENT'S DISCUSSION AND ANALYSIS

Net revenues increased $120.0 million to $620.0 million in 2016, primarily due to new customers and expansion of services.

Receivables grew because of longer payment terms granted to large customers during the year.

(in thousands)
Year Ended December 31, | 2016 | 2015
Net revenues | 620,000 | 500,000
Cost of revenues | 400,000 | 300,000
Net income | 90,000 | 70,000

ITEM 8. FINANCIAL STATEMENTS AND SUPPLEMENTARY DATA

(in thousands)
December 31, | 2016 | 2015
Accounts receivable, net | 300,000 | 150,000
Inventories | 80,000 | 40,000
Total assets | 900,000 | 700,000
Deferred revenues | 20,000 | 30,000

(in thousands)
Year Ended December 31, | 2016 | 2015
Net cash provided by operating activities | -15,000 | 60,000

1. BUSINESS

The company sells software licenses and services to enterprise customers across the world.

2. Revenue Recognition

We recognize license fees when delivery occurs. During 2016 we changed our method of accounting for license revenue, a change in estimate that raised revenue. The auditors disagreements with management were resolved. We did not identify any material weaknesses in our controls. Management has disclosed a material weakness in revenue controls and received a subpoena from the SEC.
"""


@pytest.fixture(scope="session")
def toy_graph():
    return build_docgraph(FILING, "toy_orig")
