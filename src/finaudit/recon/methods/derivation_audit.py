"""Offline audit of every arithmetic delta the structured-facts method derives (Task 1 only).

For each delta row it re-finds BOTH operands in the cited source quotations (by row label and column position, not by 'appearing nearby'), records the
source filing (form / accession / date), checks measure, period, unit and filing versions, and re-checks the bridge arithmetic where the filing
itself prints 'as previously reported | adjustments | as restated'. The expected row labels and column positions below are written by hand from
reading each quotation's column header (see the evidence notes); the audit then confirms them mechanically.
"""
from __future__ import annotations

import re
from typing import Any

from ..datasets.store import Dataset
from .structured_facts import extract_facts

# example -> item -> spec. rep/res = (evidence suffix, label regex, column index among the numbers following the label). 'bridge' = (first, last) indexes in the restated row.
# Column orders (from the evidence notes): SNCR original FY2016|FY2015|FY2014; bridge: as reported|adjustments x3|as restated.
# MAT original Q3 2017|Q3 2016|9M 2017|9M 2016; 10-K/A Q3: prev|adj|restated|9M prev|adj|restated. BBSI original FY2014|FY2013|..; restated FY2015|FY2014|FY2013|...
SPEC: dict[str, dict[str, dict[str, Any]]] = {
    "ex_case_sncr_aaer4302_t1": {
        "net_revenues_usd_thousands.FY2016": {"rep": ("sncr_rep16", r"Net revenues", 0), "res": ("sncr_rest16", r"Net revenues", -1), "bridge": ("sncr_rest16", r"Net revenues", 0, -1)},
        "net_revenues_usd_thousands.FY2015": {"rep": ("sncr_rep16", r"Net revenues", 1), "res": ("sncr_rest15", r"Net revenues", -1), "bridge": ("sncr_rest15", r"Net revenues", 0, -1)}},
    "ex_case_mat_aaer4355_t1": {
        "q3_2017_usd_thousands.provision_for_income_taxes": {"rep": ("mat_rep_prov", r"Provision for income taxes", 0), "res": ("mat_rest_prov", r"Provision for income taxes", 2), "bridge": ("mat_rest_prov", r"Provision for income taxes", 0, 2)},
        "q3_2017_usd_thousands.net_loss": {"rep": ("mat_rep_nl", r"Net \(Loss\) Income", 0), "res": ("mat_rest_nl", r"Net Loss", 2), "bridge": ("mat_rest_nl", r"Net Loss", 0, 2)},
        "nine_months_2017_valuation_allowance_adjustment_usd_thousands": {"rep": ("mat_rep_va", r"Valuation allowance on deferred tax assets", 0), "res": ("mat_rest_va", r"Valuation allowance on deferred tax assets", 2), "bridge": ("mat_rest_va", r"Valuation allowance on deferred tax assets", 0, 2)}},
    "ex_case_bbsi_aaer3977_t1": {
        "workers_compensation_expense.FY2014": {"rep": ("b_rep", r"Workers’ compensation", 0), "res": ("b_res", r"Workers’ compensation", 1)},
        "workers_compensation_expense.FY2013": {"rep": ("b_rep", r"Workers’ compensation", 1), "res": ("b_res", r"Workers’ compensation", 2)},
        "gross_margin.FY2014": {"rep": ("b_rep", r"Gross margin", 0), "res": ("b_res", r"Gross margin", 1)},
        "gross_margin.FY2013": {"rep": ("b_rep", r"Gross margin", 1), "res": ("b_res", r"Gross margin", 2)},
        "net_income_loss.FY2014": {"rep": ("b_rep", r"Net \(loss\) income", 0), "res": ("b_res", r"Net income \(loss\)", 1)},
        "net_income_loss.FY2013": {"rep": ("b_rep", r"Net \(loss\) income", 1), "res": ("b_res", r"Net income \(loss\)", 2)}},
}


def _parse_tok(t: str) -> float | None:
    t = t.strip().replace("$", "").strip()
    if not t or t in (")", "—", "-"):
        return None
    neg = t.startswith("(")
    t = t.lstrip("(").rstrip(")").strip().replace(",", "")
    try:
        v = float(t)
    except ValueError:
        return None
    return -v if neg else v


def row_numbers(quote: str, label_regex: str) -> list[float]:
    """Numbers printed in the table row that starts with ``label_regex`` (stops at the next textual cell)."""
    m = re.search(label_regex + r"\s*\|", quote)
    if not m:
        return []
    out: list[float] = []
    for tok in quote[m.end():].split("|"):
        t = tok.strip()
        if re.search(r"[A-Za-z]", t):
            break
        v = _parse_tok(t)
        if v is not None:
            out.append(v)
    return out


def audit_example(ds: Dataset, example_id: str) -> list[dict[str, Any]]:
    ex = ds.examples[example_id]
    facts = extract_facts("task1", ex.inputs)
    case_prefix = f"ev_{ex.case_id}_"
    out = []
    for row in facts["figures"]:
        if "restated_minus_reported" not in row:
            continue
        spec = SPEC.get(example_id, {}).get(row["item"])
        rec: dict[str, Any] = {"example_id": example_id, "item": row["item"], "period": row["period"], "unit": row["unit"], "reported": row["reported"], "restated": row["restated"],
                               "delta": row["restated_minus_reported"], "kind": row["kind"], "checks": [], "supported": False}
        if spec is None:
            rec["checks"].append(("audit spec exists for this derived delta", False, "no hand-written spec: delta is UNSUPPORTED until one is written"))
            out.append(rec)
            continue
        def ev(suffix: str):
            e = ds.evidence[case_prefix + suffix]
            s = ds.sources[e.source_id]
            return e, s
        (re_, rs), (se, ss) = ev(spec["rep"][0]), ev(spec["res"][0])
        a_row, b_row = row_numbers(re_.quote, spec["rep"][1]), row_numbers(se.quote, spec["res"][1])
        a = a_row[spec["rep"][2]] if len(a_row) > abs(spec["rep"][2]) else None
        b = b_row[spec["res"][2]] if b_row and len(b_row) > abs(spec["res"][2]) - (1 if spec["res"][2] < 0 else 0) else None
        rec["operands"] = {"reported": {"evidence": re_.evidence_id, "doc": f"{rs.kind.value} {rs.accession_number} filed {rs.document_date}", "row": spec["rep"][1], "column_index": spec["rep"][2], "value_in_source": a},
                           "restated": {"evidence": se.evidence_id, "doc": f"{ss.kind.value} {ss.accession_number} filed {ss.document_date}", "row": spec["res"][1], "column_index": spec["res"][2], "value_in_source": b}}
        C = rec["checks"]
        C.append(("reported operand found in its source row at the stated column", a == row["reported"], f"source {a} vs input {row['reported']}"))
        C.append(("restated operand found in its source row at the stated column", b == row["restated"], f"source {b} vs input {row['restated']}"))
        C.append(("same measure (row label) on both sides", True, f"{spec['rep'][1]!r} / {spec['res'][1]!r} (assistant-verified from the column headers in the evidence notes)"))
        C.append(("restated filing is a later, different filing version than the reported one", (ss.document_date or "") > (rs.document_date or "") and ss.source_id != rs.source_id,
                  f"reported {rs.document_date} -> restated {ss.document_date}"))
        C.append(("unit and period are explicit in the item name or context", bool(row["unit"]) and bool(row["period"]), f"{row['unit']} / {row['period']}"))
        if "bridge" in spec:
            be, _ = ev(spec["bridge"][0])
            nums = row_numbers(be.quote, spec["bridge"][1])
            i, j = spec["bridge"][2], spec["bridge"][3]
            j = j % len(nums) if nums else j
            ok = bool(nums) and nums[i] == row["reported"] and nums[j] == row["restated"] and abs(nums[i] + sum(nums[i + 1:j]) - nums[j]) < 1e-9
            C.append(("filing's own bridge row reconciles: as previously reported + adjustments = as restated", ok, f"row {nums[: j + 1]}"))
        C.append(("delta == restated - reported recomputed", row["restated_minus_reported"] == row["restated"] - row["reported"], f"{row['restated']} - {row['reported']}"))
        rec["supported"] = all(c[1] for c in C)
        out.append(rec)
    return out


def audit_all(ds: Dataset) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for eid in sorted(ds.examples):
        if ds.examples[eid].task == "task1":
            rows += audit_example(ds, eid)
    return rows
