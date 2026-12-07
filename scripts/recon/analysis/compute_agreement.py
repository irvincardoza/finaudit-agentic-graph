"""Compute inter-annotator agreement (Cohen's kappa, raw agreement, disagreements)
between two independently filled BLIND review CSV sheets.

Usage:
    PYTHONPATH=src uv run --no-sync python scripts/recon/analysis/compute_agreement.py \
        sheet_annotator_a.csv sheet_annotator_b.csv \
        --out docs/recon/reports/agreement_dev50.md

Never fabricates labels; ignores rows where either annotator left the field blank and
reports exact blank/overlap counts honestly.
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any


def cohen_kappa(y_a: list[str], y_b: list[str]) -> float | None:
    """Exact unweighted Cohen's kappa. Returns None if n == 0 or chance agreement == 1.0."""
    n = len(y_a)
    if n == 0:
        return None
    p_o = sum(a == b for a, b in zip(y_a, y_b)) / n
    ca, cb = Counter(y_a), Counter(y_b)
    labels = set(ca) | set(cb)
    p_e = sum((ca[k] / n) * (cb[k] / n) for k in labels)
    if abs(1.0 - p_e) < 1e-12:
        return 1.0 if abs(1.0 - p_o) < 1e-12 else None
    return (p_o - p_e) / (1.0 - p_e)


def _norm_val(field: str, raw: str | None) -> str:
    v = (raw or "").strip()
    if not v:
        return ""
    if field == "reviewer_label":
        if v.lower() in ("true", "false"):
            return v.lower()
        return v.upper()
    return v.lower()


def _load_sheet(path: Path) -> tuple[dict[str, dict[str, str]], str]:
    rows: dict[str, dict[str, str]] = {}
    names: set[str] = set()
    with open(path, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            eid = (r.get("example_id") or "").strip()
            if not eid:
                continue
            rows[eid] = r
            nm = (r.get("reviewer_name") or "").strip()
            if nm:
                names.add(nm)
    who = ", ".join(sorted(names)) if names else path.stem
    return rows, who


def compute_agreement_report(path_a: Path, path_b: Path, exclude_calibration: bool = False) -> dict[str, Any]:
    rows_a, who_a = _load_sheet(path_a)
    rows_b, who_b = _load_sheet(path_b)
    shared = sorted(set(rows_a) & set(rows_b))
    if exclude_calibration:
        shared = [
            eid for eid in shared
            if (rows_a[eid].get("calibration_group") or "").strip() != "LIVE_CALIBRATION_5"
        ]

    fields = ("reviewer_label", "input_evidence_sufficient", "task_fit")
    by_field: dict[str, Any] = {}
    disagreements: list[dict[str, str]] = []

    for fld in fields:
        overall_a, overall_b = [], []
        task_pairs: dict[str, tuple[list[str], list[str]]] = defaultdict(lambda: ([], []))
        for eid in shared:
            va = _norm_val(fld, rows_a[eid].get(fld))
            vb = _norm_val(fld, rows_b[eid].get(fld))
            if not (va and vb):
                continue
            task = (rows_a[eid].get("task") or rows_b[eid].get("task") or "unknown").strip()
            overall_a.append(va)
            overall_b.append(vb)
            task_pairs[task][0].append(va)
            task_pairs[task][1].append(vb)
            if fld == "reviewer_label" and va != vb:
                disagreements.append({
                    "example_id": eid,
                    "task": task,
                    "issuer": (rows_a[eid].get("issuer") or "").strip(),
                    "annotator_a": va,
                    "annotator_b": vb,
                    "comment_a": (rows_a[eid].get("reviewer_comment") or "").strip(),
                    "comment_b": (rows_b[eid].get("reviewer_comment") or "").strip(),
                })

        per_task = {}
        for t, (ta, tb) in sorted(task_pairs.items()):
            per_task[t] = {
                "n": len(ta),
                "raw_agreement": round(sum(x == y for x, y in zip(ta, tb)) / len(ta), 4) if ta else None,
                "cohen_kappa": round(k, 4) if (k := cohen_kappa(ta, tb)) is not None else None,
            }
        k_all = cohen_kappa(overall_a, overall_b)
        by_field[fld] = {
            "n_scored_by_both": len(overall_a),
            "n_missing_one_or_both": len(shared) - len(overall_a),
            "raw_agreement": round(sum(x == y for x, y in zip(overall_a, overall_b)) / len(overall_a), 4) if overall_a else None,
            "cohen_kappa": round(k_all, 4) if k_all is not None else None,
            "by_task": per_task,
        }

    return {
        "annotator_a": who_a,
        "annotator_b": who_b,
        "n_shared_examples": len(shared),
        "exclude_calibration": exclude_calibration,
        "fields": by_field,
        "label_disagreements": disagreements,
    }


def render_markdown(rep: dict[str, Any]) -> str:
    lines = [
        "# Inter-Annotator Agreement Report (Blind First-Pass)",
        "",
        f"- **Annotator A:** {rep['annotator_a']}",
        f"- **Annotator B:** {rep['annotator_b']}",
        f"- **Shared examples compared:** {rep['n_shared_examples']} (calibration items excluded: `{rep['exclude_calibration']}`)",
        "",
        "## Summary Metrics",
        "",
        "| Field | Scope | n (both scored) | Raw Agreement | Cohen's κ |",
        "|---|---|---:|---:|---:|",
    ]
    for fld, d in rep["fields"].items():
        ra = f"{d['raw_agreement']:.3f}" if d["raw_agreement"] is not None else "n/a"
        kp = f"{d['cohen_kappa']:.3f}" if d["cohen_kappa"] is not None else "n/a"
        lines.append(f"| `{fld}` | **Overall** | {d['n_scored_by_both']} | {ra} | {kp} |")
        for t, td in d["by_task"].items():
            tra = f"{td['raw_agreement']:.3f}" if td["raw_agreement"] is not None else "n/a"
            tkp = f"{td['cohen_kappa']:.3f}" if td["cohen_kappa"] is not None else "n/a"
            lines.append(f"| `{fld}` | `{t}` | {td['n']} | {tra} | {tkp} |")

    lines += ["", "## Label Disagreements to Adjudicate", ""]
    if not rep["label_disagreements"]:
        lines.append("_No label disagreements on mutually scored items._")
    else:
        lines += [
            "| Example ID | Task | Issuer | Annotator A | Annotator B | Notes A | Notes B |",
            "|---|---|---|---|---|---|---|",
        ]
        for d in rep["label_disagreements"]:
            lines.append(
                f"| `{d['example_id']}` | {d['task']} | {d['issuer']} | `{d['annotator_a']}` | `{d['annotator_b']}` | "
                f"{d['comment_a'].replace('|', '/')} | {d['comment_b'].replace('|', '/')} |"
            )
    return "\n".join(lines) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sheet_a", type=Path)
    ap.add_argument("sheet_b", type=Path)
    ap.add_argument("--exclude-calibration", action="store_true", help="Exclude LIVE_CALIBRATION_5 items from kappa")
    ap.add_argument("--out", type=Path, help="Optional Markdown output path (also writes .json alongside)")
    args = ap.parse_args(argv)

    rep = compute_agreement_report(args.sheet_a, args.sheet_b, exclude_calibration=args.exclude_calibration)
    md = render_markdown(rep)
    print(md)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(md, encoding="utf-8")
        args.out.with_suffix(".json").write_text(json.dumps(rep, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
