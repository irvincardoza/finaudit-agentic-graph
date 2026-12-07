"""Build review/archive/v2/audit_notes.json = v1 audit notes (7 examples, unchanged) + assistant audit notes for the 3 examples added in v1_draft.
ASSISTANT'S PRELIMINARY ANALYSIS; not a review; nothing approved. Run: PYTHONPATH=src uv run --no-sync python review/archive/v2/make_audit_notes_v2.py"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))
base = json.loads((ROOT / "review/archive/v1/audit_notes.json").read_text())
base["audit_version"] = "v2-audit-0"
base["dataset_version"] = "v1_draft (v0 + 2 added cases; v0 frozen)"
K, R = "case_khc_aaer4248", "case_rol_aaer4294"
E = base["examples"]
E[f"ex_{K}_t3"] = {
    "short_title": "Kraft Heinz: premature recognition of procurement cost savings",
    "plain_summary": "The model reads that procurement staff documented supplier deals so upfront payments tied to future commitments looked like same-year savings, so cost of goods sold was understated. Proposed: EXPENSE_DEFERRAL.",
    "input_shows": ["AAER ¶1-3: a multi-year expense management scheme by the procurement division; supplier contracts written to appear as savings for past/same-year events; about 59 transactions improperly recognized, cost of goods sold about $50M higher if properly accounted."],
    "input_lacks": ["The restatement scope ($208M of cost savings across 295 transactions) and the legal findings are evidence, not input."],
    "A": {"prelim": "yes", "why": "The order describes a coherent mechanism (cost savings recognized too early, cost of goods sold understated). Mapping to a paper category is the judgement."},
    "B": {"prelim": "yes", "why": "The input states the mechanism."},
    "C": {"prelim": "core", "why": "Clear single mechanism; closest category is EXPENSE_DEFERRAL ('understating expenses'). Ambiguity: this is early recognition of cost SAVINGS rather than deferral of an ordinary expense."},
    "must_decide": ["Is EXPENSE_DEFERRAL the right category for premature recognition of cost savings, or NARRATIVE_DISTORTION (falsified supplier documentation)?"],
    "extra_ambiguities": ["Task 1 for this case is PENDING (see below): restated FY2017 cost of products sold is LOWER than reported overall (−$44M) because a different correction offsets the supplier-rebate item."],
    "sections": [{"title": "Why Task 1 is pending (not manufactured)", "paras": [
        "Original FY2017 10-K: cost of products sold $16,529M. Restated (FY2018 10-K): $16,485M (net −$44M; −$44M is the sum of several restatement items). Footnote (a) supplier rebates: +$94M to cost of products sold (the subject of the AAER). Footnote (c) customer-incentive misclassification: −$139M to cost of products sold and −$147M to net sales (a different correction).",
        "A clean comparison of management's explanation with a single corrected driver is therefore not available from the collected evidence; no management explanation of FY2017 cost of products sold was found in the original 10-K by keyword search. The comparable rows and both footnotes are stored as explanation_support evidence for a later decision."]}],
    "located": [], "buckets": ["core_candidate", "task1_pending"]}
E[f"ex_{R}_t2"] = {
    "short_title": "Rollins: Q1 2016 10-Q 'consecutive quarter of improved earnings' paragraph",
    "plain_summary": "The model reads the 10-Q overview touting a 40th consecutive quarter of improved revenue and earnings and EPS of $0.15 vs $0.14. The order finds Q1 2016 EPS was reached by reducing reserves; without them EPS would have been $0.14.",
    "input_shows": ["One MD&A overview paragraph: net income $31.9M vs $30.3M (+5.4%), revenue +6.6%, EPS $0.15 vs $0.14, '40th consecutive quarter of improved revenue and earnings'."],
    "input_lacks": ["Any hint that reserves were reduced at quarter-end, the $0.14 counterfactual, or the analyst-consensus target."],
    "A": {"prelim": "unclear", "why": "Strong for 'reported EPS and the improvement impression were affected by unsupported reserve reductions'. The order does not say the streak claim is false for net income; without the reductions EPS equals the prior year's $0.14, but net income may still have exceeded $30.3M (not computed)."},
    "B": {"prelim": "no", "why": "The decisive facts are outside the passage."},
    "C": {"prelim": "boundary", "why": "Documented misleading impression (consistent earnings growth) but the decisive evidence is a hidden number; similar to Mattel Task 2 except that the order describes intentional earnings management."},
    "must_decide": ["Is the 'consecutive improvement' framing the misleading impression, or only the misstated EPS figure?", "Is an item whose decisive evidence is outside the passage acceptable?"],
    "extra_ambiguities": [], "sections": [], "located": [], "buckets": ["boundary", "needs_domain_adjudication"]}
E[f"ex_{R}_t3"] = {
    "short_title": "Rollins: CFO-directed reserve reductions to meet EPS consensus",
    "plain_summary": "The model reads that the CFO reduced corporate-level reserves at quarter-end in two quarters so EPS would match analyst consensus. Proposed: EARNINGS_SMOOTHING; ACCOUNTING_ESTIMATE is an equally explicit alternative.",
    "input_shows": ["AAER ¶1: improper earnings management; reserve reductions directed by the CFO for the purpose of reporting EPS in line with consensus; without them EPS would have missed by one penny in both quarters."],
    "input_lacks": ["The order's footnote defining 'cookie jar' reserve accounting and the specific reserve amounts (evidence, not input)."],
    "A": {"prelim": "unclear", "why": "Coherent mechanism, but two of the five definitions name it explicitly: 'cookie-jar reserves ... meet performance targets' (EARNINGS_SMOOTHING) and 'improper reserve releases ... used to affect reported earnings' (ACCOUNTING_ESTIMATE)."},
    "B": {"prelim": "yes", "why": "The input states the mechanism."},
    "C": {"prelim": "boundary", "why": "Real overlap between two categories; dominant mechanism is a reviewer judgement. Do not force one."},
    "must_decide": ["Which is the dominant mechanism: target-driven earnings management via reserves (EARNINGS_SMOOTHING) or improper reserve releases (ACCOUNTING_ESTIMATE)?", "Is the item in scope if reviewers cannot agree on one label?"],
    "extra_ambiguities": ["The order describes releases in two separate quarters to hit targets; it does not describe income being moved between periods as in classic smoothing."],
    "sections": [], "located": [], "buckets": ["boundary", "needs_domain_adjudication"]}
(ROOT / "review/archive/v2/audit_notes.json").write_text(json.dumps(base, indent=2, ensure_ascii=False) + "\n")
print("wrote review/archive/v2/audit_notes.json:", len(E), "examples")
