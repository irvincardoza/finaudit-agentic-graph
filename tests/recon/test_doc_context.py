"""Offline tests for the document-grounded track (graph/doc_context.py, rules_doc, audit_graph_doc). No network."""
from __future__ import annotations

import json

import pytest

from finaudit.recon.datasets.store import Dataset, load_dataset
from finaudit.recon.experiments.config import load_config
from finaudit.recon.experiments.method_runner import _DOC_CTX_CACHE, build_method_plan, execute_method
from finaudit.recon.extraction.text import _find_sections
from finaudit.recon.graph.doc_context import (DOC_CONTEXT_FILE, audit_doc_context, build_doc_context, section_spans,
                                        text_checks, to_extra_passages, xbrl_checks)
from finaudit.recon.method.pipeline import MethodConfig
from finaudit.recon.models.dryrun import DryRunBackend
from finaudit.recon.schemas import Evidence, EvidenceRole, QuoteStatus, Source, SourceKind, TaskExample
from finaudit.recon.util import read_jsonl, sha256_text

PAD = " ".join(["Filler sentence about operations."] * 12)
TENK = "\n".join([
    "PART I", "ITEM 1. | Business | 3", "ITEM 1A. | Risk Factors | 9", "ITEM 3. | Legal Proceedings | 20",
    "PART II", "ITEM 7. | Management's Discussion and Analysis | 30", "ITEM 8. | Financial Statements | 50",
    "ITEM 9A. | Controls and Procedures | 90", "",
    "PART I", "ITEM 1. Business", "We sell widgets. " + PAD, "",
    "ITEM 1A. Risk Factors", "Our distributors may return Widget Pro inventory, which could reduce revenue in later periods. " + PAD, "",
    "ITEM 3. Legal Proceedings", "In March we received a subpoena from the Securities and Exchange Commission requesting documents about revenue recognition. " + PAD, "",
    "PART II", "ITEM 7. Management's Discussion and Analysis",
    "Revenue grew 25% due to strong Widget Pro demand.", "",
    "Deferred revenue rose as distributors took longer payment terms on Widget Pro orders during the fourth quarter. " + PAD, "",
    "ITEM 8. Financial Statements",
    "Note 3. Revenue Recognition",
    "Widget Pro sales to distributors carry extended payment terms and return rights of up to 90 days; revenue is recognized on shipment. " + PAD, "",
    "The SEC found that Widget Pro revenue grew via premature bill-and-hold transactions recorded at quarter end. " + PAD, "",
    "ITEM 9A. Controls and Procedures",
    "Management has not identified any material weakness in internal control. Based on this evaluation, our CEO and CFO concluded that our disclosure controls and procedures were effective. " + PAD,
])
LABEL_QUOTE = "Widget Pro revenue grew via premature bill-and-hold transactions recorded at quarter end"


def _ds(tmp_path, text=TENK):
    ds = Dataset(root=tmp_path)
    (tmp_path / "text").mkdir(parents=True, exist_ok=True)
    for name, body, sid, kind, date, url in [
        ("orig.txt", text, "src_orig", SourceKind.f10k, "2021-02-20", "https://www.sec.gov/Archives/edgar/data/123/000012345621000001/x10k.htm"),
        ("aaer.txt", "The SEC found that " + LABEL_QUOTE + ".", "src_aaer", SourceKind.aaer, "2022-05-10", None),
        ("rest.txt", "Form 10-K/A restatement of Widget Pro revenue due to distributor side letters.", "src_rest", SourceKind.f10ka, "2021-08-15", None),
    ]:
        (tmp_path / "text" / name).write_text(body, encoding="utf-8")
        ds.sources[sid] = Source(source_id=sid, case_id="c1", kind=kind, document_date=date, url=url, sha256=sha256_text(body),
                                 text_path=f"text/{name}", text_sha256=sha256_text(body), sections=_find_sections(body))
    ds.evidence["ev_in"] = Evidence(evidence_id="ev_in", case_id="c1", source_id="src_orig", role=EvidenceRole.input_source,
                                    quote="Revenue grew 25% due to strong Widget Pro demand.", quote_status=QuoteStatus.verified_exact)
    ds.evidence["ev_lab"] = Evidence(evidence_id="ev_lab", case_id="c1", source_id="src_aaer", role=EvidenceRole.label_support,
                                     quote=LABEL_QUOTE, quote_status=QuoteStatus.verified_exact)
    ex = TaskExample(example_id="ex1", case_id="c1", task="task2", inputs={"passage": "Revenue grew 25% due to strong Widget Pro demand."},
                     proposed_label=True, proposed_explanation="Widget Pro revenue was overstated via premature bill-and-hold.",
                     evidence_ids=["ev_in", "ev_lab"])
    ds.examples["ex1"] = ex
    return ds, ex


def test_section_routing_skips_table_of_contents_and_uses_part_for_10q():
    secs = _find_sections(TENK)
    spans = section_spans(TENK, secs, SourceKind.f10k)
    assert set(spans) >= {"MDNA", "FS", "CONTROLS", "RISK", "LEGAL"}
    assert "Deferred revenue rose" in TENK[slice(*spans["MDNA"])]
    assert "Note 3. Revenue Recognition" in TENK[slice(*spans["FS"])]
    tenq = "\n".join(["PART I", "ITEM 1. Financial Statements", "Notes. " + PAD, "ITEM 2. MD&A", "Sales rose. " + PAD,
                      "ITEM 4. Controls and Procedures", "Controls were effective. " + PAD, "PART II",
                      "ITEM 1. Legal Proceedings", "A class action was filed. " + PAD, "ITEM 1A. Risk Factors", "Risks. " + PAD])
    q = section_spans(tenq, _find_sections(tenq), SourceKind.f10q)
    assert "Notes." in tenq[slice(*q["FS"])] and "class action" in tenq[slice(*q["LEGAL"])] and "Risks." in tenq[slice(*q["RISK"])]


def test_context_comes_only_from_the_input_filing_and_never_repeats_label_evidence(tmp_path):
    ds, ex = _ds(tmp_path)
    ctx = build_doc_context(ds, ex, lambda cik: None)
    assert ctx["status"] == "ok" and ctx["source_id"] == "src_orig" and ctx["accession_number"] == "0000123456-21-000001"
    texts = " ".join(p["text"] for p in ctx["passages"])
    assert "Revenue Recognition" in " ".join(p["why"] for p in ctx["passages"]) or "return rights" in texts
    assert "bill-and-hold" not in texts           # shares an 8-word shingle with the label-support quote
    assert "Revenue grew 25%" not in texts        # the target passage itself is excluded
    assert "side letters" not in texts            # 10-K/A text is never read
    assert {p["section"] for p in ctx["passages"]} <= {"FS", "MDNA", "RISK", "LEGAL", "CONTROLS"}
    assert audit_doc_context(ds, ex, ctx) == []
    # tampering is caught: a passage that is not a verbatim slice, or one from label evidence
    bad = json.loads(json.dumps(ctx))
    bad["passages"].append({"section": "FS", "section_title": "x", "char_start": 0, "char_end": 10, "text": "The SEC found that " + LABEL_QUOTE, "why": "x"})
    probs = audit_doc_context(ds, ex, bad)
    assert any("verbatim" in p for p in probs) and any("shingle" in p for p in probs)


def test_icfr_check_ignores_negated_weakness_and_flags_not_effective():
    spans = {"CONTROLS": (0, 200)}
    ok = "Management has not identified any material weakness. Our CEO concluded that our disclosure controls were effective."
    assert text_checks(ok.ljust(200), spans)[0]["value"] == "effective"
    bad = "Our CEO concluded that our disclosure controls were not effective because of a material weakness that existed."
    c = text_checks(bad.ljust(200), spans)[0]
    assert c["value"] == "not_effective" and c["flag"] is True


def _cf(accn):
    def fact(start, end, val, a=accn):
        return {"start": start, "end": end, "val": val, "accn": a, "form": "10-K", "filed": "2021-02-20"}
    return {"facts": {"us-gaap": {
        "Revenues": {"units": {"USD": [fact("2020-01-01", "2020-12-31", 200.0), fact("2019-01-01", "2019-12-31", 100.0),
                                       fact("2020-01-01", "2020-12-31", 999.0, a="0000123456-22-000009")]}},
        "AccountsReceivableNetCurrent": {"units": {"USD": [fact(None, "2020-12-31", 80.0), fact(None, "2019-12-31", 20.0)]}},
        "GrossProfit": {"units": {"USD": [fact("2020-01-01", "2020-12-31", 50.0), fact("2019-01-01", "2019-12-31", 40.0)]}},
        "NetIncomeLoss": {"units": {"USD": [fact("2020-01-01", "2020-12-31", 30.0), fact("2019-01-01", "2019-12-31", 10.0)]}},
        "NetCashProvidedByUsedInOperatingActivities": {"units": {"USD": [fact("2020-01-01", "2020-12-31", -5.0), fact("2019-01-01", "2019-12-31", 8.0)]}},
        "Assets": {"units": {"USD": [fact(None, "2020-12-31", 500.0)]}},
    }}}


def test_xbrl_checks_use_only_the_filing_accession_and_compute_beneish_ratios():
    accn = "0000123456-21-000001"
    out = xbrl_checks(_cf(accn), accn)
    c = {x["id"]: x for x in out["checks"]}
    assert out["status"] == "ok"
    assert c["SGI"]["value"] == pytest.approx(2.0) and c["SGI"]["flag"] is True          # 200/100, later 999 ignored
    assert c["DSRI"]["value"] == pytest.approx((80 / 200) / (20 / 100)) and c["DSRI"]["flag"] is True
    assert c["GMI"]["value"] == pytest.approx((40 / 100) / (50 / 200))
    assert c["OCF_VS_NI"]["flag"] is True                                                  # NI > 0, OCF < 0
    assert c["TATA"]["value"] == pytest.approx((30 - (-5)) / 500) and c["TATA"]["flag"] is True
    assert all(f["accn"] == accn for f in out["facts_used"])
    assert xbrl_checks(_cf(accn), "0000000000-00-000000")["status"] == "unavailable"
    assert xbrl_checks(None, accn)["status"] == "unavailable"


def test_method_config_for_doc_conditions():
    assert MethodConfig(name="rules_doc").evidence_augmented is True
    assert MethodConfig(name="rules_doc").max_calls_per_example("task2") == 1
    assert MethodConfig(name="audit_graph_doc", max_revision_rounds=1).max_calls_per_example("task1") == 3
    with pytest.raises(ValueError):
        MethodConfig(name="rules", evidence_augmented=True)


def test_dry_run_doc_conditions_are_bannered_and_passage_only_prompts_unchanged(tmp_path, syn_dir):
    ds = load_dataset(syn_dir)
    toml = """
[experiment]
name = "d_{name}"
dataset_dir = '{ds}'
mode = "development"
output_dir = '{out}'
[method]
name = "{name}"
[model]
model = "test/model"
max_tokens = 300
[limits]
max_requests = 400
max_cost_usd = 2.0
[pricing]
prompt_per_mtok = 1.0
completion_per_mtok = 2.0
"""

    def cfg_for(name):
        p = tmp_path / f"{name}.toml"
        p.write_text(toml.format(name=name, ds=syn_dir, out=tmp_path / "runs"), encoding="utf-8")
        return load_config(p)

    _DOC_CTX_CACHE.clear()
    with pytest.raises(FileNotFoundError):       # never runs without the frozen, audited context
        build_method_plan(cfg_for("rules_doc"), ds, allow_unreviewed_dev=True, dry_run=True)
    rows = [build_doc_context(ds, ex, lambda cik: None) for ex in ds.examples.values() if ex.task in ("task1", "task2")]
    (syn_dir / DOC_CONTEXT_FILE).write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    _DOC_CTX_CACHE.clear()
    prompts = {}
    for name in ("rules", "rules_doc", "audit_graph_doc"):
        cfg = cfg_for(name)
        if name != "rules":
            cfg.tasks = ["task1", "task2"]
        plan = build_method_plan(cfg, ds, allow_unreviewed_dev=True, dry_run=True)
        assert any("EVIDENCE-AUGMENTED" in b for b in plan.banners) == (name != "rules")
        if name != "rules":
            assert plan.estimate.get("doc_context_sha256")
        run_dir = tmp_path / f"run_{name}"
        m = execute_method(cfg, ds, plan, DryRunBackend(), run_dir, dry_run=True)
        assert m["n_completed"] == len(plan.examples)
        prompts[name] = {o["example_id"]: o["prompt"] for _, o in read_jsonl(run_dir / "method_prompts.jsonl")}
    assert not any("ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING" in p for p in prompts["rules"].values())
    assert all("ADDITIONAL CONTEXT FROM THE SAME ORIGINAL FILING" in p for p in prompts["rules_doc"].values())
    # gold / proposed explanations never reach a prompt
    for ex in ds.examples.values():
        for p in list(prompts["rules_doc"].values()) + list(prompts["audit_graph_doc"].values()):
            assert not (ex.proposed_explanation and ex.proposed_explanation in p)
    _DOC_CTX_CACHE.clear()


def test_to_extra_passages_carries_checks_as_a_passage():
    ctx = {"status": "ok", "source_id": "s", "kind": "10-K", "document_date": "2021-01-01", "text_sha256": "x",
           "passages": [{"section": "FS", "section_title": "Financial statements and notes", "char_start": 5, "char_end": 9, "text": "abcd", "why": ""}],
           "checks": [{"id": "SGI", "name": "Sales growth index", "value": 1.2, "threshold": 1.607, "flag": False}],
           "xbrl": {"status": "ok", "reason": "", "facts_used": []}}
    ex = to_extra_passages(ctx)
    assert len(ex) == 2 and "SGI" in ex[1]["text"] and "1.607" in ex[1]["text"]
