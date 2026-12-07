"""Task 4 (misstatement localization) offline tests. Synthetic strings only; no network."""
from __future__ import annotations

import json
from types import SimpleNamespace as NS

import pytest

from finaudit.recon.graph2.pipeline import run_ag2
from finaudit.recon.models.parse import parse_output
from finaudit.recon.models.prompts import render_prompt
from finaudit.recon.schemas import TaskExample
from finaudit.recon.task4.accounts import account_of_row, parse_t4_label
from finaudit.recon.task4.restatement import affected_accounts, find_tables
from finaudit.recon.task4.scoring import keyword_baseline, set_f1, task4_block

TABLE = """Note 2. Restatement of previously issued financial statements
The Company identified errors in the recognition of revenue and restated its consolidated financial statements.
As Previously Reported | Adjustment | As Restated
(in thousands)
Net sales | 1,000 | (100 | ) | 900
Accounts receivable, net | 500 | (80 | ) | 420
Allowance for doubtful accounts | (20 | ) | (35 | ) | (55 | )
Deferred revenue | 10 | 70 | 80
Gross profit | 400 | (100 | ) | 300
Net income | 120 | (100 | ) | 20
"""
ADOPTION = """Note 3. Adoption of ASC 606
The cumulative effect of adopting ASC 606 was recorded as an adjustment to opening retained earnings.
As Previously Reported | Adjustments due to ASC 606 | As Adjusted
Net sales | 1,000 | (50 | ) | 950
"""


def test_row_mapping_excludes_totals_and_orders_specific_first():
    assert account_of_row("Sales, general and administrative")[0] == "OPERATING_EXPENSES"
    assert account_of_row("Net sales")[0] == "REVENUE"
    assert account_of_row("Deferred income taxes")[0] == "TAX_ASSETS_LIABILITIES"
    assert account_of_row("Revenue earning equipment, net")[0] == "PROPERTY_EQUIPMENT"
    assert account_of_row("Allowance for doubtful accounts") == ("RECEIVABLES", True)
    for tot in ("Gross profit", "Total current assets", "Net income", "Diluted earnings per share", "Retained earnings"):
        assert account_of_row(tot)[0] is None


def test_restatement_tables_found_adoption_tables_rejected_and_directions():
    tabs = find_tables(TABLE + "\n\n" + ADOPTION)
    assert len(tabs) == 1
    res = affected_accounts(tabs)
    # revenue and receivables were larger originally -> overstated; deferred revenue smaller -> understated;
    # the allowance grew on restatement (contra) -> receivables overstated again (same direction, aggregated)
    assert res["labels"] == ["DEFERRED_REVENUE:understated", "RECEIVABLES:overstated", "REVENUE:overstated"]
    assert "Gross profit" in res["unmapped"] or "Gross profit" not in str(res["rows"])


def test_parse_output_task4_is_strict_about_labels():
    ok = parse_output("task4", json.dumps({"affected_accounts": ["REVENUE:overstated", "RECEIVABLES:overstated"], "explanation": "x"}))
    assert ok.ok and ok.label == ["RECEIVABLES:overstated", "REVENUE:overstated"]
    assert parse_output("task4", json.dumps({"affected_accounts": [], "explanation": "disclosure only"})).label == []
    bad = parse_output("task4", json.dumps({"affected_accounts": ["REVENUE:inflated"], "explanation": "x"}))
    assert not bad.ok and bad.invalid_reason == "bad_label"
    assert not parse_output("task4", json.dumps({"affected_accounts": "REVENUE:overstated", "explanation": "x"})).ok
    with pytest.raises(ValueError):
        parse_t4_label(["NET_INCOME:overstated"])


def test_scoring_and_keyword_baseline():
    assert set_f1(["REVENUE:overstated", "RECEIVABLES:overstated"], ["REVENUE:overstated"]) == pytest.approx(2 / 3)
    assert set_f1(["REVENUE:overstated"], ["REVENUE:understated"]) == 0.0
    assert set_f1(["REVENUE:overstated"], ["REVENUE:understated"], directed=False) == 1.0
    assert set_f1([], []) == 1.0 and set_f1([], None) == 0.0
    assert keyword_baseline("The company recognized revenue early and inflated receivables.") == ["RECEIVABLES:overstated", "REVENUE:overstated"]
    rows = [{"gold_label": ["REVENUE:overstated"], "pred_label": ["REVENUE:overstated"], "valid": True},
            {"gold_label": [], "pred_label": None, "valid": False}]
    b = task4_block(rows)
    assert b["f1_directed_mean"] == 0.5 and b["n_invalid"] == 1 and b["exact_match"] == 0.5


def test_task4_schema_prompt_and_rules():
    ex = TaskExample(example_id="ex_syn_t4", case_id="c", task="task4", inputs={"misconduct_description": "Revenue was booked early."},
                     proposed_label=["REVENUE:overstated"], annotation_origin="deterministic")
    assert ex.proposed_label == ["REVENUE:overstated"]
    with pytest.raises(ValueError):
        TaskExample(example_id="x", case_id="c", task="task4", inputs={"misconduct_description": "y"}, proposed_label=["REVENUE:up"])
    p = render_prompt("task4", ex.inputs)
    assert '"affected_accounts"' in p and "Revenue was booked early." in p and "OPERATING_EXPENSES" in p
    from finaudit.recon.method.prompts import rules_prompt
    assert "double entry" in rules_prompt("task4", p)


T3_DESC = ("1. The company recognized $5.0 million of revenue on unshipped orders to meet analyst estimates. "
           "2. The company also issued press releases repeating the inflated revenue.")


def test_ag2_t4_end_to_end_with_index_and_implied_accounts():
    index = """F|F1|p1.1|REVENUE|recognized_early|revenue_overstated|y|p1.1|p1.1
F|F2|p2.1|DISCLOSURE_OR_OPERATIONAL_METRIC|statement_or_omission|none|n|-|-
R|F2|F1
END"""
    outs = iter([index, json.dumps({"affected_accounts": ["REVENUE:overstated", "RECEIVABLES:overstated"],
                                    "explanation": "F1 [p1.1]: early revenue and its receivable.", "confidence": 0.8})])
    log = []

    def call(step, prompt, ov):
        log.append(step)
        return NS(text=next(outs), cost_usd=0.0, finish_reason="stop")
    out = run_ag2("ag2_t4", "task4", {"misconduct_description": T3_DESC}, call, example_id="ex_syn_t4")
    res = out["result"]
    assert log == ["task4_ag2_extract", "task4_ag2_t4_decide"]
    assert parse_output("task4", res.final_text).label == ["RECEIVABLES:overstated", "REVENUE:overstated"]
    assert res.graph["implied_label"] == ["RECEIVABLES:overstated", "REVENUE:overstated"]
    with pytest.raises(ValueError):
        run_ag2("ag2_t4", "task3", {"misconduct_description": T3_DESC}, call, example_id="x")


CATEGORY_TABLE = """Note 2. Restatement. The Company restated to correct errors in revenue recognition.
As reported | Software revenue | Gross - net presentation | As restated
Net revenue | 1,000 | (40 | ) | 300 | 1,260
"""
QUARTERS = """Note 9. Quarterly data (restated to correct errors)
(As Reported) | (Adjustments) | (As Restated) | (As Reported) | (Adjustments) | (As Restated) | (Unaudited) | (Unaudited)
Net revenue | 500 | (50 | ) | 450 | 400 | (20 | ) | 380 | 410 | 420
"""
DATA_ROW_HEADER = """The restatement corrected errors recorded in prior quarters.
Net loss (as reported) | $ | (13,057 | ) | $ | (8,684 | )
Software systems revenue | (9,305 | ) | (5,756 | )
"""


def test_category_columns_quarter_groups_and_data_row_headers():
    # presentation (gross-net) adjustments are excluded from the correction; the misconduct column remains
    res = affected_accounts(find_tables(CATEGORY_TABLE))
    assert res["labels"] == ["REVENUE:overstated"]
    tabs = find_tables(QUARTERS)
    assert tabs[0]["rows"][0]["groups"] == [[500.0, 450.0], [400.0, 380.0]]
    assert find_tables(DATA_ROW_HEADER) == []


def test_review_label_parser_for_task4():
    from finaudit.recon.datasets.review import _parse_label
    assert _parse_label("task4", "REVENUE:overstated; RECEIVABLES:overstated") == ["RECEIVABLES:overstated", "REVENUE:overstated"]
    assert _parse_label("task4", "none") == []
    with pytest.raises(ValueError):
        _parse_label("task4", "REVENUE:inflated")


def test_probe_masking_recognition_and_run(tmp_path):
    from finaudit.recon.method.pipeline import MethodConfig, run_method
    from finaudit.recon.probe.identity import mask, recognized
    txt = 'Acme Widgets, Inc. ("AWI" or the "Company") recognized revenue early. AWI later restated. Acme also lied.'
    m, n = mask(txt, "Acme Widgets, Inc.")
    assert "Acme" not in m and "AWI" not in m and n >= 3 and m.count("[COMPANY]") >= 3
    assert recognized("Acme Widgets", "Acme Widgets, Inc.") and not recognized("unknown", "Acme Widgets, Inc.")
    assert not recognized("First Solar", "First National Bank Alaska") and recognized("First National Bank of Alaska", "First National Bank Alaska")
    outs = iter(['{"company": "Acme Widgets", "fiscal_year": "2099", "confidence": 0.9}'])
    res = run_method(MethodConfig(name="probe_identity"), "task3", {"misconduct_description": txt},
                     lambda s, p, o: NS(text=next(outs), cost_usd=0.0, finish_reason="stop"), probe_issuer="Acme Widgets, Inc.")
    assert res.final_text is None and res.graph["probe"]["recognized"] is True and "Acme" not in res.first_prompt


def test_paper_artifacts_from_synthetic_results(tmp_path, monkeypatch):
    import importlib.util
    import pathlib
    spec = importlib.util.spec_from_file_location("mpa", pathlib.Path(__file__).resolve().parents[2] / "scripts" / "recon" / "analysis" / "make_paper_artifacts.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    fake = {"models": ["m1", "m2"], "p2_split": "DEV", "tables": {"doc": {"rules_doc2": {"n": 2, "per_model": {"m1": 0.5, "m2": 0.6}, "mean": 0.55},
                                                                          "ag2": {"n": 2, "per_model": {"m1": 0.7, "m2": 0.6}, "mean": 0.65}}},
            "primary": {"P1": {"track": "doc", "A": "rules_doc2", "B": "ag2", "diff": 0.1, "ci95": [0.0, 0.2], "p_sign_flip": 0.04,
                               "models_positive": 1, "models_negative": 0, "n_examples": 2, "per_model_diff": [0.2, 0.0], "holm": {"reject": True}},
                        "P2": {"status": "not run"}}, "secondary": [], "variance": []}
    (tmp_path / "ag2.json").write_text(json.dumps(fake), encoding="utf-8")
    monkeypatch.setattr(mod, "AG2", tmp_path / "ag2.json")
    monkeypatch.setattr(mod, "D50", tmp_path / "missing.json")
    monkeypatch.setattr(mod, "OUT", tmp_path / "paper")
    mod.main()
    log = (tmp_path / "paper" / "experimental_log.md").read_text(encoding="utf-8")
    assert "P1 (doc): ag2 - rules_doc2 = +0.100" in log and "P2: not run" in log
    assert r"\checkmark" in (tmp_path / "paper" / "tables" / "primary.tex").read_text(encoding="utf-8")
    fig = (tmp_path / "paper" / "figures" / "primary_per_model.tex").read_text(encoding="utf-8")
    assert "P1 m1" in fig and "(0.200,0)" in fig
