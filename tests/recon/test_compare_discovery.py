"""Paired comparison, offline ensembles, candidate discovery parsing (mocked) and passage finding."""
import json

import pytest

from finaudit.recon.collection.discovery import cross_reference, normalize_name, parse_fts
from finaudit.recon.collection.aaer_index import AAERRow
from finaudit.recon.collection.passages import find_passages
from finaudit.recon.evaluation.compare import compare_runs, ensemble_runs, mcnemar_exact
from finaudit.recon.util import append_jsonl, atomic_write_text


def fake_run(d, preds, gold, dry=False, name="r", method="baseline"):
    d.mkdir(parents=True)
    for i, (p, g) in enumerate(zip(preds, gold)):
        append_jsonl(d / "predictions.jsonl", {
            "example_id": f"e{i}", "task": "task3", "gold_label": g, "gold_explanation": "revenue recognised early",
            "gold_source": "x", "valid": p is not None, "pred_label": p, "pred_explanation": "revenue recognised early" if p else None,
            "invalid_reason": None if p else "not_json", "response": {"cost_usd": 0.01, "n_calls": 1}, "repair": None,
            "explanation_check": {"n_amounts": 0, "unsupported_amounts": [], "unsupported_years": [], "defects": []} if p else None})
    atomic_write_text(d / "manifest.json", json.dumps({"run_name": name, "dry_run": dry, "banner": ["B"], "method": {"name": method},
                                                       "requested_model": "m/x"}))
    atomic_write_text(d / "metrics.json", json.dumps({"settings": {"invalid_policy": "count_as_wrong", "class_universe": "declared",
                                                                    "rouge_primary_stemmer": False, "rouge_stemmer_settings": [False], "parse_mode": "strict"}}))
    return d


def test_mcnemar_exact_values():
    assert mcnemar_exact(0, 0) == 1.0
    assert mcnemar_exact(0, 6) == pytest.approx(2 / 64)
    assert mcnemar_exact(3, 3) == 1.0


def test_compare_is_paired_and_refuses_mixed_or_mismatched_runs(tmp_path):
    g = ["REVENUE_TIMING"] * 6
    a = fake_run(tmp_path / "a", ["REVENUE_TIMING", None, "ACCOUNTING_ESTIMATE", "ACCOUNTING_ESTIMATE", "REVENUE_TIMING", "ACCOUNTING_ESTIMATE"], g)
    b = fake_run(tmp_path / "b", ["REVENUE_TIMING"] * 6, g, method="procedure")
    c = compare_runs(a, b, n_boot=200)
    t = c["tasks"]["task3"]
    assert t["accuracy"]["a"] == pytest.approx(2 / 6) and t["accuracy"]["b"] == 1.0
    assert t["mcnemar"] == {"only_a_correct": 0, "only_b_correct": 4, "p_value_exact": pytest.approx(2 / 16)}
    assert "too few examples" in t["verdict"] and t["invalid"]["a"] == 1
    assert t["rougeL_gated"]["b"] == pytest.approx(1.0)
    with pytest.raises(ValueError, match="dry-run"):
        compare_runs(a, fake_run(tmp_path / "d", g, g, dry=True))
    with pytest.raises(ValueError, match="gold label differs"):
        compare_runs(a, fake_run(tmp_path / "e", g, ["ACCOUNTING_ESTIMATE"] * 6))


def test_ensemble_majority_vote_without_new_calls(tmp_path):
    g = ["REVENUE_TIMING"] * 3
    r1 = fake_run(tmp_path / "1", ["REVENUE_TIMING", "ACCOUNTING_ESTIMATE", None], g)
    r2 = fake_run(tmp_path / "2", ["REVENUE_TIMING", "REVENUE_TIMING", None], g)
    r3 = fake_run(tmp_path / "3", ["ACCOUNTING_ESTIMATE", "REVENUE_TIMING", None], g)
    res = ensemble_runs([r1, r2, r3], tmp_path / "ens")
    rows = [json.loads(line) for line in (tmp_path / "ens" / "predictions.jsonl").read_text(encoding="utf-8").splitlines()]
    assert [r["pred_label"] for r in rows] == ["REVENUE_TIMING", "REVENUE_TIMING", None]
    assert rows[2]["invalid_reason"] == "all_members_invalid"
    assert rows[0]["response"]["cost_usd"] == pytest.approx(0.03)
    assert res["metrics"]["tasks"]["task3"]["classification"]["accuracy"] == pytest.approx(2 / 3)


FTS = {"hits": {"total": {"value": 2}, "hits": [
    {"_id": "0001131554-18-000020:ex.htm", "_source": {"ciks": ["0001131554"], "display_names": ["SYNCHRONOSS TECHNOLOGIES INC  (SNCR)  (CIK 0001131554)"],
                                                        "file_date": "2018-02-01", "form": "8-K", "items": ["4.02", "9.01"], "sics": ["7371"]}},
    {"_id": "0000000001-19-000001:x.htm", "_source": {"ciks": ["1"], "display_names": ["Clean Co"], "file_date": "2019-01-01", "form": "8-K", "items": ["2.02"]}}]}}


def test_full_text_search_parsing_and_cross_reference():
    hits, total = parse_fts(FTS)
    assert total == 2 and hits[0].accession == "0001131554-18-000020" and hits[0].ciks == ["1131554"] and hits[0].items == ["4.02", "9.01"]
    assert normalize_name("Synchronoss Technologies, Inc. (SNCR)") == normalize_name("SYNCHRONOSS TECHNOLOGIES INC")
    aaer = AAERRow(date="2022-06-07", respondent="Synchronoss Technologies, Inc.", url="u", release_numbers="AAER-4302", aaer_number="AAER-4302")
    c = cross_reference([hits[0]], [aaer])
    assert c[0]["has_aaer"] and c[0]["has_restatement"] and c[0]["aaers"][0]["aaer"] == "AAER-4302"
    assert c[0]["status"].startswith("CANDIDATE")


def test_find_passages_returns_exact_substrings_with_cues():
    text = ("Item 7. Management's Discussion and Analysis\n"
            "Net revenues increased $48.6 million to $476.8 million, primarily driven by new subscription arrangements with new customers.\n"
            "Net sales | $ | 1,560,983 | $ | 1,795,575\n"
            "We reported our 40th consecutive quarter of improved revenue and earnings, a record quarter for the Company overall.\n")
    recs = find_passages(text)
    assert len(recs) == 2 and all(text[r["char_start"]:r["char_end"]].strip() == r["quote"] for r in recs)
    assert {k for r in recs for k in r["kinds"]} == {"attribution", "performance_claim"}
    assert all(r["in_mdna"] for r in recs)
