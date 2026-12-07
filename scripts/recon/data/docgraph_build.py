"""Build the document graph of one original filing and print what is in it. Code only: no model calls, no network.

  PYTHONPATH=src uv run --no-sync python scripts/recon/data/docgraph_build.py data/recon/irvin_t1_v2 case_irv_aaer3932
  PYTHONPATH=src uv run --no-sync python scripts/recon/data/docgraph_build.py data/recon/irvin_t1_v2 case_irv_aaer3932 --json graph.json

Arguments: a dataset folder and a case id. The graph is built from that case's ORIGINAL filing only (source id ending
`_orig` or `_filing`). --json also writes every node and edge to a file.
"""
from __future__ import annotations

import argparse
import json
import sys

from finaudit.recon.docgraph.build import build_docgraph, original_source


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("dataset_dir")
    ap.add_argument("case_id")
    ap.add_argument("--json", help="write all nodes and edges to this file")
    a = ap.parse_args()
    sid, text = original_source(a.dataset_dir, a.case_id)
    g = build_docgraph(text, sid)
    st = g.stats()
    print(f"{sid}: {len(text):,} characters -> {st['nodes']:,} nodes, {st['edges']:,} edges")
    print("nodes:", ", ".join(f"{k} {v}" for k, v in sorted(st["node_types"].items(), key=lambda kv: -kv[1])))
    print("edges:", ", ".join(f"{k} {v}" for k, v in sorted(st["edge_types"].items(), key=lambda kv: -kv[1])))
    print("sections:", " | ".join(n.text[:40] for n in g.nodes.values() if n.type == "SECTION"))
    if a.json:
        with open(a.json, "w") as f:
            json.dump(g.to_json(), f, ensure_ascii=False)
        print("written:", a.json)
    return 0


if __name__ == "__main__":
    sys.exit(main())
