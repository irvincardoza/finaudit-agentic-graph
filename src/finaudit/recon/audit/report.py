"""Render the combined audit (deterministic checks + LLM audit recommendations) and apply proposed revisions
to a NEW dataset directory. Nothing here creates a review decision or a gold field."""
from __future__ import annotations

import json
import shutil
from collections import Counter
from pathlib import Path
from typing import Any

from ..datasets.store import TABLES, Dataset, load_dataset, save_dataset
from ..util import atomic_write_text, utc_now_iso
from .checks import audit_dataset

SEV_ORDER = {"error": 0, "warning": 1, "info": 2}


def load_findings(path: Path | str | None) -> dict[str, Any]:
    if not path:
        return {"examples": {}}
    p = Path(path)
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {"examples": {}}


def run_audit(ds: Dataset, findings: dict[str, Any]) -> dict[str, Any]:
    checks = audit_dataset(ds)
    rows = []
    for eid, ex in sorted(ds.examples.items()):
        rec = findings.get("examples", {}).get(eid, {})
        c = sorted(checks[eid], key=lambda f: SEV_ORDER.get(f["severity"], 9))
        rows.append({"example_id": eid, "task": ex.task, "review_status": ex.review_status.value, "proposed_label": ex.proposed_label,
                     "gold_label": ex.gold_label, "checks": c, "n_errors": sum(f["severity"] == "error" for f in c),
                     "n_warnings": sum(f["severity"] == "warning" for f in c), "audit": rec})
    return {"generated_at": utc_now_iso(), "dataset": str(ds.root), "n_examples": len(rows),
            "findings_author": findings.get("author"), "rows": rows,
            "verdicts": dict(Counter((r["audit"] or {}).get("verdict", "not_audited") for r in rows)),
            "check_codes": dict(Counter(f["code"] for r in rows for f in r["checks"] if f["severity"] != "info"))}


def render_markdown(rep: dict[str, Any]) -> str:
    L = ["# Example audit (automated checks + audit recommendations)", "",
         "> **Recommendations only.** Nothing here is a review decision or a gold label; a human decides via `afb review-import`. "
         "Rule IDs refer to `docs/recon/annotation/GUIDELINE.md`.", "",
         f"Dataset `{rep['dataset']}`, {rep['n_examples']} examples; generated {rep['generated_at']}.",
         f"Recommendation author: {rep.get('findings_author') or 'none supplied'}", "",
         "## Summary", "", "| example | task | proposed | verdict | task fit | label vs evidence | errors | warnings |", "|---|---|---|---|---|---|---|---|"]
    for r in rep["rows"]:
        a = r["audit"] or {}
        L.append(f"| {r['example_id']} | {r['task']} | `{r['proposed_label']}` | **{a.get('verdict', 'not audited')}** | {a.get('task_fit', '-')} | "
                 f"{a.get('label_matches_evidence', '-')} | {r['n_errors']} | {r['n_warnings']} |")
    L += ["", "Verdict counts: " + ", ".join(f"{k}={v}" for k, v in rep["verdicts"].items()),
          "Automated issue counts (errors+warnings): " + (", ".join(f"`{k}`={v}" for k, v in sorted(rep["check_codes"].items())) or "none"), ""]
    for r in rep["rows"]:
        a = r["audit"] or {}
        L += [f"## {r['example_id']} ({r['task']})", "",
              f"Proposed label `{r['proposed_label']}`; review status `{r['review_status']}`"
              + (f"; recommended label `{a['recommended_label']}`" if "recommended_label" in a else "")
              + (f"; rules {', '.join(a['rules'])}" if a.get("rules") else ""), ""]
        if a.get("findings"):
            L += ["**Audit findings**", ""] + [f"- {x}" for x in a["findings"]] + [""]
        if a.get("revised_explanation"):
            L += ["**Proposed revised explanation**", "", f"> {a['revised_explanation']}", ""]
        if r["checks"]:
            L += ["**Automated checks**", ""] + [f"- `{f['severity']}` `{f['code']}`: {f['message']}" for f in r["checks"]] + [""]
    return "\n".join(L) + "\n"


def write_audit(data_dir: Path | str, findings_path: Path | str | None, out_dir: Path | str,
                review_sheet: bool = False, example_ids: list[str] | None = None,
                case_ids: list[str] | None = None) -> dict[str, Path]:
    """AUDIT.md + audit_checks.json; with ``review_sheet`` also the batch's review_packet.csv/.md, whose
    ``automated_flags`` column carries the audit's error/warning codes as ``audit:<code>``. ``example_ids`` /
    ``case_ids`` restrict everything to one batch."""
    from ..datasets.review import export_review_packet, select_examples
    ds = load_dataset(data_dir)
    keep = select_examples(ds, example_ids, case_ids)
    rep = run_audit(ds, load_findings(findings_path))
    if keep is not None:
        rep["rows"] = [r for r in rep["rows"] if r["example_id"] in keep]
        rep["n_examples"] = len(rep["rows"])
        rep["verdicts"] = dict(Counter((r["audit"] or {}).get("verdict", "not_audited") for r in rep["rows"]))
        rep["check_codes"] = dict(Counter(f["code"] for r in rep["rows"] for f in r["checks"] if f["severity"] != "info"))
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    jp, mp = out / "audit_checks.json", out / "AUDIT.md"
    atomic_write_text(jp, json.dumps(rep, indent=2, default=str, ensure_ascii=False))
    atomic_write_text(mp, render_markdown(rep))
    paths = {"json": jp, "markdown": mp}
    if review_sheet:
        flags = {r["example_id"]: sorted({f"audit:{f['code']}" for f in r["checks"] if f["severity"] in ("error", "warning")})
                 for r in rep["rows"]}
        ids = {r["example_id"] for r in rep["rows"]}
        paths["csv"], paths["packet"] = export_review_packet(ds, out, example_ids=ids, extra_flags=flags)
    return paths


def apply_audit_revisions(in_dir: Path | str, findings_path: Path | str, out_dir: Path | str) -> dict[str, Any]:
    """Copy a dataset to ``out_dir`` and attach the audit recommendations.

    * ``revised_explanation`` replaces ``proposed_explanation`` (the old text is kept in ``extra.revision_history``);
    * every audited example gets ``extra.audit`` (verdict, task_fit, recommended label, rules);
    * gold fields, review status and reviews are never touched; the input directory is never modified.
    """
    src, out = Path(in_dir), Path(out_dir)
    if out.exists() and any(out.iterdir()):
        raise FileExistsError(f"{out} is not empty")
    ds = load_dataset(src)
    if ds.load_errors:
        raise ValueError(f"load errors: {ds.load_errors[:3]}")
    findings = load_findings(findings_path)
    out.mkdir(parents=True, exist_ok=True)
    for sub in ("raw", "text"):
        if (src / sub).is_dir():
            shutil.copytree(src / sub, out / sub, dirs_exist_ok=True)
    ds.root = out
    n_rev = 0
    for eid, rec in findings.get("examples", {}).items():
        ex = ds.examples.get(eid)
        if ex is None:
            continue
        extra = dict(ex.extra)
        extra["audit"] = {k: rec.get(k) for k in ("verdict", "task_fit", "label_matches_evidence", "recommended_label", "rules")}
        extra["audit"]["source"] = str(findings_path)
        upd: dict[str, Any] = {}
        if rec.get("revised_explanation") and rec["revised_explanation"] != ex.proposed_explanation:
            extra["revision_history"] = [*extra.get("revision_history", []), {
                "field": "proposed_explanation", "old": ex.proposed_explanation, "new": rec["revised_explanation"],
                "by": findings.get("author", "unknown"), "at": utc_now_iso(), "status": "UNREVIEWED proposal"}]
            upd["proposed_explanation"] = rec["revised_explanation"]
            n_rev += 1
        ds.examples[eid] = ex.model_copy(update={**upd, "extra": extra})
    save_dataset(ds)
    return {"out": str(out), "n_examples": len(ds.examples), "n_explanations_revised": n_rev,
            "tables": {n: len(ds.table(n)) for n in TABLES}}
