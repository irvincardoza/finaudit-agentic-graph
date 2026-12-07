import json
import shutil

from finaudit.recon.datasets.fixtures import write_synthetic_fixture
from finaudit.recon.datasets.store import load_dataset
from finaudit.recon.ingestion.packet import import_packet
from finaudit.recon.ingestion.store import register_document
from finaudit.recon.schemas import SourceKind


def make_packet(tmp_path, drop_bad=True, handoff=True):
    """Build a packet-shaped directory from the SYNTHETIC fixture (the real packet is not available)."""
    pk = tmp_path / "packet"
    write_synthetic_fixture(pk)
    (pk / "README_SYNTHETIC.txt").unlink()
    if handoff:
        (pk / "HANDOFF.md").write_text("# SYNTHETIC HANDOFF (test packet)\n")
    if drop_bad:
        for fname, key in (("task_examples.jsonl", "example_id"), ("evidence.jsonl", "evidence_id")):
            rows = [json.loads(l) for l in (pk / fname).read_text(encoding="utf-8").splitlines()]
            rows = [r for r in rows if "badquote" not in r[key]]
            (pk / fname).write_text("".join(json.dumps(r) + "\n" for r in rows))
    return pk


def test_import_ok_preserves_ids_and_review_statuses(tmp_path):
    pk = make_packet(tmp_path)
    src_ds = load_dataset(pk)
    res = import_packet(pk, tmp_path / "out")
    assert res.ok, res.errors
    out = load_dataset(tmp_path / "out")
    assert set(out.examples) == set(src_ds.examples) and set(out.evidence) == set(src_ds.evidence) and set(out.cases) == set(src_ds.cases)
    assert all(e.review_status.value == "unreviewed" and e.packet_review_status == "unreviewed" for e in out.examples.values())
    assert out.reviews == {}                                           # importer never creates reviews
    assert (tmp_path / "out" / "HANDOFF.md").is_file() and (tmp_path / "out" / "packet_validation_report.md").is_file()
    assert all((tmp_path / "out" / s.raw_path).is_file() for s in out.sources.values())
    assert all(e.quote_status.value.startswith("verified") for e in out.evidence.values())
    assert all(e.extra["packet_quote_status"] for e in out.evidence.values())  # packet's own claim kept for audit


def test_import_fails_without_handoff(tmp_path):
    pk = make_packet(tmp_path, handoff=False)
    res = import_packet(pk, tmp_path / "out")
    assert not res.ok and "HANDOFF.md" in res.errors[0] and not (tmp_path / "out" / "cases.jsonl").exists()


def test_import_rejects_sha_mismatch_and_writes_no_dataset(tmp_path):
    pk = make_packet(tmp_path)
    s = next(iter(load_dataset(pk).sources.values()))
    (pk / s.raw_path).write_bytes(b"corrupted")
    res = import_packet(pk, tmp_path / "out")
    assert not res.ok and any("SHA-256 mismatch" in e for e in res.errors)
    assert not (tmp_path / "out" / "cases.jsonl").exists() and not (tmp_path / "out" / "raw").exists()
    assert (tmp_path / "out" / "packet_validation_report.json").is_file()


def test_import_rejects_unknown_review_status_and_unverifiable_quotes(tmp_path):
    pk = make_packet(tmp_path, drop_bad=False)
    rows = [json.loads(l) for l in (pk / "task_examples.jsonl").read_text(encoding="utf-8").splitlines()]
    rows[0]["review_status"] = "approved_by_computer"
    (pk / "task_examples.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    res = import_packet(pk, tmp_path / "out")
    assert not res.ok
    assert any("review_status" in e for e in res.errors) and any("quote not_found" in e for e in res.errors)


def test_import_rejects_missing_required_tables(tmp_path):
    pk = make_packet(tmp_path)
    (pk / "evidence.jsonl").unlink()
    res = import_packet(pk, tmp_path / "out")
    assert not res.ok and any("missing required file evidence.jsonl" in e for e in res.errors)


def test_manual_file_import_preserves_bytes_hash_and_provenance(tmp_path):
    ds = load_dataset(write_synthetic_fixture(tmp_path / "d").root)
    data = b"<html><body>" + b"Manual document body text. " * 20 + b"</body></html>"
    s = register_document(ds, data, case_id="case_syn_A", kind=SourceKind.f10k, url="https://www.sec.gov/Archives/edgar/data/1/x.htm",
                          accession_number="0000000001-24-000001", document_date="2024-02-01", filename="x.htm")
    import hashlib
    assert s.sha256 == hashlib.sha256(data).hexdigest() and (ds.root / s.raw_path).read_bytes() == data
    assert s.retrieval_method == "manual_import" and s.retrieved_at and s.parser_version and s.accession_number and s.document_date
    assert s.text_sha256 and s.extraction_status.value == "ok"
