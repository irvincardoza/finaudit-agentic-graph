"""Paired comparison + end-to-end offline rehearsal of conditions A/B/C on the SYNTHETIC fixture with a scripted backend (no network)."""
import json

from finaudit.recon.datasets.store import load_dataset
from finaudit.recon.evaluation.dev_compare import compare_runs, render_compare_markdown
from finaudit.recon.experiments.config import load_config
from finaudit.recon.experiments.runner import build_plan, execute

from .conftest import ScriptedBackend
from .test_runner import CFG


def run(tmp_path, syn_dir, name, method, script):
    p = tmp_path / f"{name}.toml"
    p.write_text(CFG.format(ds=syn_dir, mode="development", out=tmp_path / "runs", maxreq=100, repair="false").replace('mode = "development"', f'mode = "development"\nmethod = "{method}"'))
    cfg, ds = load_config(p), load_dataset(syn_dir)
    execute(cfg, ds, build_plan(cfg, ds, True, False), ScriptedBackend(script), tmp_path / name, dry_run=False)
    return tmp_path / name


def answer(label_t3):
    def f(prompt, n):
        if "fraud_category" in prompt:
            return json.dumps({"fraud_category": label_t3, "explanation": "x"})
        if "attribution_correct" in prompt:
            return json.dumps({"attribution_correct": False, "explanation": "x"})
        return json.dumps({"is_misleading": True, "explanation": "x"})
    return f


def test_paired_counts_tiers_and_separate_sections(tmp_path, syn_dir):
    a = run(tmp_path, syn_dir, "A", "baseline", answer("REVENUE_TIMING"))
    b = run(tmp_path, syn_dir, "B", "structured_facts", answer("ACCOUNTING_ESTIMATE"))
    ids = [json.loads(l)["example_id"] for l in (a / "predictions.jsonl").read_text().splitlines()]
    tiers = {i: ("core_preliminary" if i.endswith("t3") else "boundary") for i in ids}
    c = compare_runs({"A": a, "B": b}, tiers)
    assert c["n_common_examples"] == len(ids) and c["conditions"]["B"]["method"] == "structured_facts" and c["conditions"]["B"]["extra_inference_calls_for_method"] == 0
    pr = c["paired"]["A vs B (fence_tolerant)"]
    assert sum(pr.values()) == len(ids)
    c = compare_runs({"A": a, "B": b}, tiers, ds=load_dataset(syn_dir))
    md = render_compare_markdown(c)
    md = render_compare_markdown(c)
    assert md.startswith("# REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL SCORES")
    for h in ("Format compliance (separate from correctness)", "additional compute", "no significance test", "NOT matched", "Explanations (preserved verbatim", "not human-validated"):
        assert h in md, h
    assert "improv" not in md.lower().replace("no claim of improvement", "").replace("not verified improvement", "")
    assert set(c["tiers"]) >= {"core_preliminary", "boundary", "ALL"}
    assert all("source_spans" in r and "movement" in r for r in c["per_example"]) and set(c["per_example"][0]["movement"]) == {"B vs A"}
    assert c["conditions"]["A"]["latency_s_total_new_calls"] is not None


def test_live_stop_rules_reasoning_and_consecutive_invalid_are_automatic_and_retain_responses(tmp_path, syn_dir):
    import json as _j
    from .conftest import make_response
    from finaudit.recon.models.openrouter import ModelConfig
    # (1) reasoning detected -> HOLD after retaining the response
    cfg_p = tmp_path / "r.toml"
    cfg_p.write_text(CFG.format(ds=syn_dir, mode="development", out=tmp_path / "runs", maxreq=100, repair="false"))
    cfg, ds = load_config(cfg_p), load_dataset(syn_dir)

    class Reasoner(ScriptedBackend):
        def complete(self, prompt, cfg, task=None):
            r = make_response('{"is_misleading": true, "explanation": "x"}', cfg)
            r.raw = {"choices": [{"message": {"content": "x", "reasoning": "thinking..."}}]}
            return r
    m = execute(cfg, ds, build_plan(cfg, ds, True, False), Reasoner([]), tmp_path / "r1", dry_run=False, stop_on_reasoning=True)
    assert "HOLD: reasoning" in m["stop_reason"] and m["n_completed"] == 1
    # (2) three consecutive invalid answers -> stop; nothing repaired
    m2 = execute(cfg, ds, build_plan(cfg, ds, True, False), ScriptedBackend(lambda p, n: "not json"), tmp_path / "r2", dry_run=False, max_consecutive_invalid=3)
    assert "consecutive format-invalid" in m2["stop_reason"] and m2["n_completed"] == 3
    man = _j.loads((tmp_path / "r2" / "manifest.json").read_text())
    assert "git" in man and man["method"] == "baseline"
