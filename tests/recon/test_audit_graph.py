"""Offline unit & integration tests for the Tiered Neuro-Symbolic Audit Graph (TNS-AuditGraph)."""
from __future__ import annotations

import json

import pytest

from finaudit.recon.cli import main as cli_main
from finaudit.recon.datasets.store import load_dataset
from finaudit.recon.evaluation.metrics import pr_auc, roc_auc
from finaudit.recon.experiments.config import load_config
from finaudit.recon.experiments.evaluate_run import evaluate_rows
from finaudit.recon.experiments.method_runner import build_method_plan, execute_method
from finaudit.recon.graph import (
    build_deterministic_graph,
    extract_contemporaneous_context,
    ground_llm_graph,
    parse_graph_decision,
    run_audit_graph,
    verify_graph_decision,
)
from finaudit.recon.method.pipeline import MethodConfig
from finaudit.recon.models.dryrun import DryRunBackend
from finaudit.recon.schemas import Evidence, EvidenceRole, QuoteStatus, Source, SourceKind, TaskExample
from finaudit.recon.util import read_jsonl, sha256_text
from .conftest import make_response

T1_MISLEADING = {
    "reported_financials": {"net_revenues_usd_thousands": {"FY2015": 428117, "FY2016": 476750}},
    "restated_financials": {"net_revenues_usd_thousands": {"FY2015": 372561, "FY2016": 426294}},
    "management_attribution": "Net revenues increased $48.6 million to $476.8 million driven by new customers.",
}
T1_ZERO_DELTA = {
    "reported_financials": {"net_revenues_usd_thousands": {"FY2019": 1000, "FY2020": 1200}},
    "restated_financials": {"net_revenues_usd_thousands": {"FY2019": 1000, "FY2020": 1200}},
    "management_attribution": "Net revenues rose $200 thousand due to higher unit volume.",
}
T2_BALANCED = {
    "passage": (
        "Net revenues decreased $14.2 million in FY2021 compared to FY2020, partially offset by $3.1 million "
        "in higher service volume. Results remain subject to supply-chain uncertainties and a one-time "
        "restructuring charge of $4.5 million."
    )
}
T2_FRAMED = {
    "passage": (
        "This marks our 40th consecutive quarter of record revenues and earnings, driven primarily by "
        "strong customer demand and cost savings from our Integration Program."
    )
}
T3_OVERLAP = {
    "misconduct_description": (
        "The CFO directed unsupported reductions to corporate accounting reserves at quarter-end in order to "
        "meet analysts' consensus EPS estimates, while also issuing misleading press releases."
    )
}


class StepBackend:
    def __init__(self, by_step):
        self.by_step = by_step
        self.calls = []

    def __call__(self, step, prompt, overrides):
        self.calls.append((step, prompt, overrides))
        val = self.by_step[step]
        out = val(prompt) if callable(val) else val
        return make_response(out)


def test_deterministic_graph_hierarchy_degeneracy_and_symbolic_tiers():
    g1 = build_deterministic_graph("task1", T1_MISLEADING)
    assert not g1.hierarchy_degenerate
    assert len(g1.passages) == 3
    assert any(n.rule_id == "arith_restatement_delta" for n in g1.normalized)
    assert any(n.rule_id == "arith_growth_survives" for n in g1.normalized)
    assert "flowchart TD" in g1.to_mermaid()

    g1_zero = build_deterministic_graph("task1", T1_ZERO_DELTA)
    assert any(n.rule_id == "arith_all_items_unadjusted" for n in g1_zero.normalized)

    g2_bal = build_deterministic_graph("task2", T2_BALANCED)
    assert g2_bal.hierarchy_degenerate is True
    bal_summary = next(n for n in g2_bal.normalized if n.rule_id == "disclosure_balance_summary")
    assert bal_summary.values["profile"] == "balanced_or_cautious"

    g2_fr = build_deterministic_graph("task2", T2_FRAMED)
    fr_summary = next(n for n in g2_fr.normalized if n.rule_id == "disclosure_balance_summary")
    assert fr_summary.values["profile"] == "framing_without_explicit_balance"

    g3 = build_deterministic_graph("task3", T3_OVERLAP)
    assert any(n.rule_id == "category_overlap_conflict" for n in g3.normalized)
    assert any(n.rule_id == "boundary_rule_T3-R2" for n in g3.normalized)


def test_quote_grounding_drops_hallucinated_items_and_rejects_bad_hypotheses():
    g = build_deterministic_graph("task2", T2_FRAMED)
    extracted = {
        "entities": [
            {"type": "Disclosure", "surface": "40th consecutive quarter", "passage_id": "P1", "quote": "40th consecutive quarter"},
            {"type": "Amount", "surface": "$999 million", "passage_id": "P1", "quote": "$999 million fabricated"},
            {"type": "BogusType", "surface": "record revenues", "passage_id": "P1", "quote": "record revenues"},
        ],
        "stated_relations": [
            {"id": "R1", "subj": "Company", "pred": "claims", "obj": "40th consecutive quarter of record revenues",
             "passage_id": "P1", "quote": "40th consecutive quarter of record revenues"},
            {"id": "R2", "subj": "Company", "pred": "committed", "obj": "accounting fraud",
             "passage_id": "P1", "quote": "committed massive accounting fraud"},
        ],
        "hypotheses": [
            {"polarity": "challenge", "claim": "Unquantified drivers behind streak claim.", "supporting_ids": ["R1", "N2"],
             "rationale": "Streak is highlighted without quantifying drivers.", "confidence": "med"},
            {"polarity": "mitigating", "claim": "Brief summary may reflect routine reporting.", "supporting_ids": ["N1"],
             "rationale": "Single-sentence excerpt cannot include full tables.", "confidence": "low"},
            {"polarity": "challenge", "claim": "Dangling support should be rejected.", "supporting_ids": ["S999"],
             "rationale": "Bad ID.", "confidence": "high"},
            {"polarity": "challenge", "claim": "Hypothesis citing hypothesis should be rejected.", "supporting_ids": ["H1"],
             "rationale": "Laundered chain.", "confidence": "high"},
        ],
    }
    ground_llm_graph(g, extracted, max_hypotheses=6)
    diag = g.diagnostics()
    assert diag["n_entities_llm_verified"] == 1
    assert diag["n_entities_llm_dropped"] == 2
    assert diag["entity_grounding_rate"] == pytest.approx(1 / 3)
    assert diag["n_stated_llm_verified"] == 1
    assert diag["n_stated_llm_dropped"] == 1
    assert diag["stated_grounding_rate"] == pytest.approx(0.5)
    assert diag["n_hypotheses_open"] == 2
    assert diag["n_hypotheses_rejected"] == 2
    # Tier-3 rendering explicitly warns that hypotheses are NOT source facts
    rendered = g.render_tiered_context()
    assert "UNVERIFIED INFERENCES" in rendered
    assert "Dangling support should be rejected" not in rendered


def test_anti_hypothesis_laundering_triggers_bounded_revision_and_fixes_defect():
    bad_decide = json.dumps({
        "is_misleading": True,
        "explanation": "The 40th consecutive quarter claim omits $88 million of adjustments in 2019.",
        "evidence_used": [{"id": "H1", "tier": "stated"}],
        "unsupported_hypotheses": [],
        "confidence": 0.85,
    })
    good_revise = json.dumps({
        "is_misleading": True,
        "explanation": "The passage emphasizes a 40th consecutive quarter of record revenues and Integration Program savings without quantifying drivers.",
        "evidence_used": [{"id": "S1", "tier": "stated"}, {"id": "N2", "tier": "normalized"}],
        "unsupported_hypotheses": ["H1", "H2"],
        "confidence": 0.78,
    })
    extract = json.dumps({
        "entities": [{"type": "Disclosure", "surface": "40th consecutive quarter", "passage_id": "P1", "quote": "40th consecutive quarter"}],
        "stated_relations": [{"id": "R1", "subj": "Company", "pred": "claims", "obj": "record revenues",
                              "passage_id": "P1", "quote": "40th consecutive quarter of record revenues"}],
        "hypotheses": [
            {"polarity": "challenge", "claim": "Unquantified drivers.", "supporting_ids": ["R1"], "rationale": "No numbers.", "confidence": "med"},
            {"polarity": "mitigating", "claim": "High-level highlight.", "supporting_ids": ["N1"], "rationale": "Summary text.", "confidence": "low"},
        ],
    })
    be = StepBackend({"task2_graph_extract": extract, "task2_graph_decide": bad_decide, "task2_graph_revise_r1": good_revise})
    out = run_audit_graph("audit_graph", "task2", T2_FRAMED, be, max_revision_rounds=1)
    res = out["result"]
    assert [c[0] for c in be.calls] == ["task2_graph_extract", "task2_graph_decide", "task2_graph_revise_r1"]
    assert res.graph["laundering_before"] is True
    assert res.graph["laundering_after"] is False
    assert res.revision["accepted"] is True
    assert res.revision["label_flipped"] is False
    # Final output is projected cleanly to the paper's exact 2-key JSON schema
    assert set(json.loads(res.final_text).keys()) == {"is_misleading", "explanation"}
    assert out["confidence_positive"] == pytest.approx(0.78)


def test_task1_zero_adjustment_contradiction_caught_by_verifier():
    g = build_deterministic_graph("task1", T1_ZERO_DELTA)
    dec = parse_graph_decision(
        "task1",
        json.dumps({
            "attribution_correct": False,
            "explanation": "Net revenues rose $200 thousand due to higher unit volume.",
            "evidence_used": [{"id": "N1", "tier": "normalized"}],
            "unsupported_hypotheses": [],
            "confidence": 0.9,
        }),
    )
    ver = verify_graph_decision("task1", T1_ZERO_DELTA, g, dec)
    assert any("arith_zero_adjustment_contradiction" in d for d in ver["defects"])


def test_strict_parse_fairness_never_silently_repairs_fenced_decision():
    fenced = '```json\n{"is_misleading": true, "explanation": "ok", "evidence_used": [{"id": "N1", "tier": "normalized"}], "unsupported_hypotheses": [], "confidence": 0.7}\n```'
    be = StepBackend({"task2_graph_extract": "{}", "task2_graph_decide": fenced})
    out_strict = run_audit_graph("audit_graph", "task2", T2_FRAMED, be, parse_mode="strict")
    assert out_strict["result"].graph["decision_parse_ok"] is False
    assert out_strict["result"].final_text == fenced  # raw fenced text passed through to strict parser

    be2 = StepBackend({"task2_graph_extract": "{}", "task2_graph_decide": fenced})
    out_lenient = run_audit_graph("audit_graph", "task2", T2_FRAMED, be2, parse_mode="lenient")
    assert out_lenient["result"].graph["decision_parse_ok"] is True
    assert json.loads(out_lenient["result"].final_text)["is_misleading"] is True


def test_e_mode_contemporaneous_context_blocks_aaer_and_restatement_leakage(tmp_path):
    """E-mode must ONLY retrieve contemporaneous original-filing context, never AAER or 10-K/A text."""
    from finaudit.recon.datasets.store import Dataset

    ds = Dataset(root=tmp_path)
    orig_txt = (
        "Item 7 MD&A Overview.\n\n"
        "Revenue grew 25% due to strong Widget Pro demand.\n\n"
        "Footnote 3 Revenue Recognition: Widget Pro sales totaled $125 million in FY2020 with extended payment terms "
        "and distributor return rights of up to 90 days affecting revenue recognition.\n\n"
        "As restated in Item 4.02, previously issued financials had an enforcement action."
    )
    aaer_txt = "The SEC found that Widget Pro revenue grew via premature bill-and-hold transactions."
    rest_txt = "Form 10-K/A restatement of Widget Pro revenue due to distributor side letters."

    (tmp_path / "text").mkdir(parents=True, exist_ok=True)
    for name, body, sid, kind, date in [
        ("orig.txt", orig_txt, "src_orig", SourceKind.f10k, "2021-02-20"),
        ("aaer.txt", aaer_txt, "src_aaer", SourceKind.aaer, "2022-05-10"),
        ("rest.txt", rest_txt, "src_rest", SourceKind.f10ka, "2021-08-15"),
    ]:
        (tmp_path / "text" / name).write_text(body, encoding="utf-8")
        ds.sources[sid] = Source(
            source_id=sid, case_id="c1", kind=kind, document_date=date,
            sha256=sha256_text(body), text_path=f"text/{name}", text_sha256=sha256_text(body),
        )
    ds.evidence["ev_in"] = Evidence(
        evidence_id="ev_in", case_id="c1", source_id="src_orig", role=EvidenceRole.input_source,
        quote="Revenue grew 25% due to strong Widget Pro demand.", quote_status=QuoteStatus.verified_exact,
    )
    ds.evidence["ev_lab"] = Evidence(
        evidence_id="ev_lab", case_id="c1", source_id="src_aaer", role=EvidenceRole.label_support,
        quote=aaer_txt, quote_status=QuoteStatus.verified_exact,
    )
    ex = TaskExample(
        example_id="ex1", case_id="c1", task="task2",
        inputs={"passage": "Revenue grew 25% due to strong Widget Pro demand."},
        proposed_label=True, proposed_explanation="Widget Pro revenue was overstated via premature bill-and-hold.",
        evidence_ids=["ev_in", "ev_lab"],
    )
    ctx = extract_contemporaneous_context(ds, ex, max_passages=3)
    assert len(ctx) == 1
    assert ctx[0]["source_id"] == "src_orig"
    assert "Footnote 3 Revenue Recognition" in ctx[0]["text"]
    assert "As restated" not in ctx[0]["text"]
    assert "bill-and-hold" not in ctx[0]["text"]


def test_roc_auc_and_pr_auc_exact_math():
    assert roc_auc([True, True, False, False], [0.9, 0.8, 0.2, 0.1]) == pytest.approx(1.0)
    assert roc_auc([True, True, False, False], [0.1, 0.2, 0.8, 0.9]) == pytest.approx(0.0)
    assert roc_auc([True, False, True, False], [0.5, 0.5, 0.5, 0.5]) == pytest.approx(0.5)
    assert roc_auc([True, True], [0.9, 0.1]) is None
    assert pr_auc([True, True, False, False], [0.9, 0.8, 0.2, 0.1]) == pytest.approx(1.0)
    assert pr_auc([False, False], [0.9, 0.1]) is None


def test_method_config_validation_for_graph_conditions():
    assert MethodConfig(name="graph_facts").max_calls_per_example("task2") == 1
    assert MethodConfig(name="graph_hierarchy").max_calls_per_example("task2") == 2
    assert MethodConfig(name="audit_graph", max_revision_rounds=1).max_calls_per_example("task2") == 3
    assert MethodConfig(name="audit_graph", max_revision_rounds=2).max_calls_per_example("task2") == 4
    assert MethodConfig(name="audit_graph_ext").evidence_augmented is True
    with pytest.raises(ValueError):
        MethodConfig(name="audit_graph", evidence_augmented=True)
    with pytest.raises(ValueError):
        MethodConfig(name="audit_graph", max_revision_rounds=3)


def test_end_to_end_dry_run_all_graph_conditions_and_cli_inspect(tmp_path, syn_dir, capsys):
    ds = load_dataset(syn_dir)
    base_toml = """
[experiment]
name = "g_{name}"
dataset_dir = '{ds}'
mode = "development"
output_dir = '{out}'
[method]
name = "{name}"
{extra}
[model]
model = "test/model"
max_tokens = 300
[limits]
max_requests = 200
max_cost_usd = 2.0
[pricing]
prompt_per_mtok = 1.0
completion_per_mtok = 2.0
"""
    plan_ids = set()
    for name, extra, expected_calls in [
        ("graph_facts", "", 1),
        ("graph_hierarchy", "", 2),
        ("audit_graph", "max_hypotheses = 6\nmax_revision_rounds = 1", 3),
        ("audit_graph_ext", "evidence_augmented = true\nmax_revision_rounds = 1", 3),
    ]:
        p = tmp_path / f"{name}.toml"
        p.write_text(base_toml.format(name=name, ds=syn_dir, out=tmp_path / "runs", extra=extra), encoding="utf-8")
        cfg = load_config(p)
        plan = build_method_plan(cfg, ds, allow_unreviewed_dev=True, dry_run=True)
        plan_ids.add(plan.plan_id)
        assert plan.estimate["n_requests_planned"] == len(plan.examples) * expected_calls
        if name == "audit_graph_ext":
            assert any("EVIDENCE-AUGMENTED" in b for b in plan.banners)
        else:
            assert not any("EVIDENCE-AUGMENTED" in b for b in plan.banners)
        run_dir = tmp_path / f"run_{name}"
        m = execute_method(cfg, ds, plan, DryRunBackend(), run_dir, dry_run=True)
        assert m["n_completed"] == len(plan.examples)
        rows = [o for _, o in read_jsonl(run_dir / "predictions.jsonl")]
        if name in ("audit_graph", "audit_graph_ext"):
            assert any(r.get("confidence_positive") is not None for r in rows)
            ev = evaluate_rows(rows, cfg.eval_settings())
            assert "graph_diagnostics" in ev["tasks"]["task2"]
            assert "threshold_free" in ev["tasks"]["task2"]
        # Gold explanation never leaks into any prompt
        prompts = [o["prompt"] for _, o in read_jsonl(run_dir / "method_prompts.jsonl")]
        for ex in plan.examples:
            if ex.proposed_explanation:
                assert not any(ex.proposed_explanation in pr for pr in prompts)
    assert len(plan_ids) == 4

    # CLI graph-inspect smoke test
    ex_id = sorted(ds.examples)[0]
    rc = cli_main(["graph-inspect", str(syn_dir), ex_id, "--mermaid"])
    assert rc == 0
    captured = capsys.readouterr().out
    assert "flowchart TD" in captured
