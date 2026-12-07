"""Build data/recon/reviewed_v1: ONE dataset holding the BA-reviewed dev set (all of dev50, 51 items) and the frozen
issuer-disjoint Task 3 test split (68 items from batch_02, configs/recon/experiments/T3_TEST_SPLIT.json).

Nothing is re-labelled here. dev50 is copied as-is (its reviews.jsonl comes along); the 68 test items are copied from
batch_02 still UNREVIEWED and only become reviewed through `afb review-import` of the BA's returned sheets
(data/recon/review/ba_returns/batch_2_test_t3/). Example records are not edited: the dev/test split lives in SPLIT.json beside the
data, so example hashes stay identical to their sources. Offline; no network.

Run: PYTHONPATH=src uv run --no-sync python scripts/recon/data/make_reviewed_v1.py
"""
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))
from finaudit.recon.datasets.store import TABLES, Dataset, load_dataset, save_dataset  # noqa: E402
from finaudit.recon.util import hash_obj  # noqa: E402

OUT = ROOT / "data" / "recon" / "reviewed_v1"
SPLIT = json.loads((ROOT / "configs/recon/experiments/T3_TEST_SPLIT.json").read_text())


def main() -> None:
    if OUT.exists() and any(OUT.iterdir()):
        raise SystemExit(f"{OUT} exists and is not empty; refusing to overwrite")
    dev, pool = load_dataset(ROOT / "data/recon/dev50"), load_dataset(ROOT / "data/recon/batch_02")
    if dev.load_errors or pool.load_errors:
        raise SystemExit(f"load errors: {dev.load_errors + pool.load_errors}")
    test_ids = sorted(SPLIT["example_ids"])
    missing = [i for i in test_ids if i not in pool.examples]
    if missing:
        raise SystemExit(f"test ids missing from batch_02: {missing[:5]}")
    def keys(case):  # issuer identity: CIK when recorded, plus the normalised issuer name (some cases have no CIK)
        k = {"name:" + "".join(ch for ch in (case.issuer_name or "").lower() if ch.isalnum())}
        return k | ({"cik:" + str(int(case.cik))} if case.cik else set())
    dev_issuers = set().union(*(keys(dev.cases[e.case_id]) for e in dev.examples.values()))
    overlap = sorted(set().union(*(keys(pool.cases[pool.examples[i].case_id]) for i in test_ids)) & dev_issuers)
    if overlap:
        raise SystemExit(f"test split is not issuer-disjoint from dev50: CIKs {overlap}")

    out = Dataset(root=OUT)
    for name in TABLES:  # dev50 in full, including its BA reviews
        out.table(name).update(dev.table(name))
    take_ex = {i: pool.examples[i] for i in test_ids}
    take_ev = {eid: pool.evidence[eid] for ex in take_ex.values() for eid in ex.evidence_ids}
    take_src = {ev.source_id: pool.sources[ev.source_id] for ev in take_ev.values()}
    take_case = {ex.case_id: pool.cases[ex.case_id] for ex in take_ex.values()}
    take_link = {k: l for k, l in pool.links.items() if l.example_id in take_ex}
    for name, part in (("examples", take_ex), ("evidence", take_ev), ("sources", take_src), ("cases", take_case), ("links", take_link)):
        dup = set(part) & set(out.table(name))
        if dup:
            raise SystemExit(f"id collision in {name}: {sorted(dup)[:3]}")
        out.table(name).update(part)
    if any(r.example_id in take_ex for r in pool.reviews.values()):
        raise SystemExit("batch_02 already carries reviews for test items; stop and inspect")

    OUT.mkdir(parents=True)
    for sub in ("raw", "text"):  # dev50 files, then only the files the 68 test items use
        if (dev.root / sub).is_dir():
            shutil.copytree(dev.root / sub, OUT / sub)
    for src in take_src.values():
        for rel in (src.raw_path, src.text_path):
            if rel:
                dst = OUT / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(pool.root / rel, dst)
    save_dataset(out)

    split = {"dataset": "reviewed_v1", "built_from": {"dev": "data/recon/dev50", "test_t3": "data/recon/batch_02"},
             "dev": sorted(dev.examples), "test_t3": test_ids, "test_t3_split_sha256": SPLIT["sha256"],
             "rule": "dev items may be used for development and tuning; test_t3 items are scored once per frozen method and never tuned on",
             "example_hashes": {i: hash_obj(e.model_dump(mode="json")) for i, e in sorted(out.examples.items())}}
    (OUT / "SPLIT.json").write_text(json.dumps(split, indent=1))
    print({n: len(out.table(n)) for n in TABLES}, "| dev", len(split["dev"]), "| test_t3", len(test_ids))


if __name__ == "__main__":
    main()
