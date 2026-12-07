"""Build <dataset>/doc_context.jsonl for the document-grounded track (rules_doc / audit_graph_doc). LIVE SEC (cached).

For every Task 1 / Task 2 example: section-routed passages from the SAME original filing that supplied the model-visible
input, deterministic text checks (ICFR conclusion, auditor change, regulatory mentions) and XBRL forensic checks from
that filing's own accession (SEC companyfacts API through SECClient: declared SEC_USER_AGENT, <=1 req/s, disk cache).
Then re-audits every context against the anti-leakage contract (graph/doc_context.py) and refuses to write the file
if any context fails, unless --allow-audit-failures is given (failures are then listed in the summary).

Also writes <dataset>/doc_context_summary.md: per example, which sections were found, which passages were routed and
which checks fired, so the context can be reviewed by a human BEFORE any paid run.

Run:  PYTHONPATH=src python scripts/recon/data/build_doc_context.py data/recon/irvin_t2 [data/recon/irvin_t1_v2 ...]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))
from finaudit.recon.datasets.store import load_dataset  # noqa: E402
from finaudit.recon.graph.doc_context import (DOC_CONTEXT_FILE, audit_doc_context, build_doc_context,  # noqa: E402
                                        doc_context_hash, render_doc_block)
from finaudit.recon.sec.client import SECClient, SECRequestFailed  # noqa: E402
from finaudit.recon.util import load_dotenv  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("datasets", nargs="+")
    ap.add_argument("--allow-audit-failures", action="store_true")
    ap.add_argument("--no-xbrl", action="store_true", help="skip companyfacts (offline; XBRL checks become 'unavailable')")
    a = ap.parse_args()
    load_dotenv(".env")
    client = None if a.no_xbrl else SECClient(cache_dir=ROOT / ".cache" / "sec")
    cf_cache: dict[str, dict | None] = {}

    def get_cf(cik: str) -> dict | None:
        if client is None:
            return None
        if cik not in cf_cache:
            try:
                cf_cache[cik] = client.get_companyfacts(cik)
            except SECRequestFailed as exc:  # e.g. 404: company has no XBRL facts at all
                print(f"    companyfacts CIK {cik}: {exc}")
                cf_cache[cik] = None
        return cf_cache[cik]

    if client is not None:
        print("LIVE SEC ACCESS (companyfacts): declared UA from SEC_USER_AGENT, <=1 req/s, cached.")
    try:
        for d in a.datasets:
            ds = load_dataset(d)
            rows, failures = [], {}
            for ex in sorted(ds.examples.values(), key=lambda e: e.example_id):
                if ex.task not in ("task1", "task2"):
                    continue
                ctx = build_doc_context(ds, ex, get_cf)
                ctx["config_hash"] = doc_context_hash()
                probs = audit_doc_context(ds, ex, ctx)
                ctx["audit"] = {"ok": not probs, "problems": probs}
                if probs:
                    failures[ex.example_id] = probs
                rows.append(ctx)
            if failures and not a.allow_audit_failures:
                raise SystemExit(f"{d}: leakage audit failed for {len(failures)} example(s):\n" + json.dumps(failures, indent=1))
            out = Path(d) / DOC_CONTEXT_FILE
            out.write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in rows), encoding="utf-8")
            write_summary(ds, rows, Path(d) / "doc_context_summary.md")
            ok = [r for r in rows if r.get("status") == "ok"]
            xb = sum(1 for r in ok if r["xbrl"]["status"] == "ok")
            fl = sum(1 for r in ok for c in r["checks"] if c.get("flag"))
            print(f"{d}: {len(rows)} contexts ({len(ok)} ok, XBRL ok for {xb}), {sum(len(r['passages']) for r in ok)} passages, "
                  f"{fl} flags, audit failures {len(failures)} -> {out}")
    finally:
        if client is not None:
            client.close()


def write_summary(ds, rows: list[dict], path: Path) -> None:
    L = [f"# Document-grounded context: {path.parent.name}", "",
         "Built by `scripts/recon/data/build_doc_context.py` from the SAME original filing as each example's input "
         "(see `src/finaudit/recon/graph/doc_context.py` for the routing rules and the anti-leakage contract). "
         "Labels are shown here for review only; they are never model-visible.", "",
         "| example | gold | sections found | passages | XBRL | flags |", "|---|---|---|---|---|---|"]
    for r in rows:
        ex = ds.examples[r["example_id"]]
        card = (ex.extra or {}).get("card", "")
        if r.get("status") != "ok":
            L.append(f"| {card} `{r['example_id']}` | {ex.gold_label} | – | – | – | {r.get('status')} |")
            continue
        flags = ", ".join(c["id"] for c in r["checks"] if c.get("flag")) or "–"
        L.append(f"| {card} `{r['example_id']}` | {ex.gold_label} | {', '.join(r['sections_found'])} | "
                 f"{', '.join(p['section'] for p in r['passages']) or '–'} | {r['xbrl']['status']} | {flags} |")
    L += ["", "## Model-visible context per example", ""]
    for r in rows:
        ex = ds.examples[r["example_id"]]
        L += [f"### {(ex.extra or {}).get('card', '')} {r['example_id']}", "", "```", render_doc_block(r), "```", ""]
    path.write_text("\n".join(L), encoding="utf-8")


if __name__ == "__main__":
    main()
