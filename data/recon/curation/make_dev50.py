"""Assemble data/versions/dev50: a ~50-example DEVELOPMENT set with matched Task 2 controls. LLM-drafted, UNREVIEWED.

    PYTHONPATH=src python -X utf8 curation/make_dev50.py            # LIVE SEC for ~11 cached documents (1 req/s, declared UA)

Steps (every quote is cut from extracted SEC text between anchors, then re-verified by ``collection.build``):
1. Write curation/dev50/spec_t2_pairs.json: new Task 2 passages for four v2_draft issuers, each misleading passage paired
   with a same-issuer, same-form control (guideline T2-R4): Rollins Q2 2017 vs Q1 2019 10-Q (clean_period), Compass FY2017
   vs FY2020 10-K capacity table (corrected_narrative), Kraft Heinz FY2017 consolidated vs FY2021 US-segment Adjusted EBITDA
   (clean_period), Synchronoss FY2021 revenue bridge (clean_period; its positive is already in v2_draft).
2. Build it with the normal builder into data/versions/dev50_t2 (downloads, hashes, quote verification).
3. Take a class-stratified sample of batch_02 Task 3 drafts (seeded): N_PER_CLASS per category.
4. Merge v2_draft (14) + dev50_t2 + the batch_02 sample into data/versions/dev50 (new directory; inputs untouched).
No label is gold: everything stays ``unreviewed`` / ``llm_proposed`` until ``afb review-import``.
"""
from __future__ import annotations

import json
import random
import shutil
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from afbrecon.collection.build import build_from_spec, render_collection_markdown  # noqa: E402
from afbrecon.datasets.merge import merge_datasets  # noqa: E402
from afbrecon.datasets.store import Dataset, load_dataset, save_dataset  # noqa: E402
from afbrecon.extraction.text import extract_bytes  # noqa: E402
from afbrecon.sec.client import SECClient  # noqa: E402
from afbrecon.util import atomic_write_text, load_dotenv  # noqa: E402

SEED = 20261121
N_PER_CLASS = 6  # batch_02 Task 3 drafts per category (5 categories) -> 30; + 5 Task 3 in v2_draft = 35
SPEC = ROOT / "curation" / "dev50" / "spec_t2_pairs.json"
A = "https://www.sec.gov/Archives/edgar/data/"
DOCS = {
    "rol_q2_2017": A + "84839/000117120017000339/i17365_rol-10q.htm",
    "rol_q1_2019": A + "84839/000117120019000188/i19231_rol-10q.htm",
    "rol_aaer": "https://www.sec.gov/files/litigation/admin/2022/33-11052.pdf",
    "cmp_fy2017": A + "1227654/000122765418000031/cmp-20171231x10k.htm",
    "cmp_fy2020": A + "1227654/000122765421000037/cmp-20201231.htm",
    "cmp_aaer": "https://www.sec.gov/files/litigation/admin/2022/33-11107.pdf",
    "khc_fy2017": A + "1637459/000163745918000015/form10-k2017.htm",
    "khc_fy2021": A + "1637459/000163745922000018/khc-20211225.htm",
    "khc_aaer": "https://www.sec.gov/files/litigation/admin/2021/33-10977.pdf",
    "sncr_fy2021": A + "1131554/000113155422000018/sncr-20211231.htm",
}
FORM = {"rol_q2_2017": ("10-Q", "2017-07-28", "10-Q Q2 2017 (relevant period)"), "rol_q1_2019": ("10-Q", "2019-04-26", "10-Q Q1 2019 (clean period)"),
        "cmp_fy2017": ("10-K", "2018-02-27", "10-K FY2017 (charged statement)"), "cmp_fy2020": ("10-K", None, "10-K FY2020 (after the charged period; capacity definition revised)"),
        "khc_fy2017": ("10-K", "2018-02-16", "10-K FY2017 (original)"), "khc_fy2021": ("10-K", "2022-02-17", "10-K FY2021 (clean period)"),
        "sncr_fy2021": ("10-K", None, "10-K FY2021 (clean period)"),
        "rol_aaer": ("AAER", "2022-04-18", "AAER-4294 order"), "cmp_aaer": ("AAER", "2022-09-23", "AAER-4340 order"), "khc_aaer": ("AAER", "2021-09-03", "AAER-4248 order")}

# (doc, start anchor, end anchor) ; quotes are text[start : end_of(end anchor)]
QUOTES = {
    "rol_q2_2017": ("rol_q2_2017", "On July 26, 2017, the Company reported its", "for the prior year second quarter."),
    "rol_q1_2019": ("rol_q1_2019", "On April 23,", "for the same period in 2018."),
    "rol_aaer_streak": ("rol_aaer", "Rollins second quarter 2017 earnings release similarly announced", "consecutive quarter of improved revenue and earnings[.]"),
    "cmp_fy2017_cap": ("cmp_fy2017", "The following table shows the annual production capacity", "approximately nine million tons annually."),
    "cmp_fy2020_cap": ("cmp_fy2020", "The following table shows the estimated annual production capacity", "we will update our estimates if necessary."),
    "cmp_aaer_cap": ("cmp_aaer", "Compass also misrepresented the Goderich mine", "was not capable of mining close to that level of salt during this"),
    "khc_fy2017_ebitda": ("khc_fy2017", "Adjusted EBITDA increased 1.9% to $7.9 billion in 2017", "the unfavorable impact of foreign currency (0.4pp)."),
    "khc_fy2021_us": ("khc_fy2021", "Segment Adjusted EBITDA decreased 7.2% to $5.2 billion in 2021", "more than offset higher pricing and efficiency gains."),
    "khc_aaer_sum": ("khc_aaer", "This matter concerns a multi-year expense management scheme", "a key performance metric for investors."),
    "sncr_fy2021_rev": ("sncr_fy2021", "Net revenues decreased $11.1 million to $280.6 million", "professional services revenue in the prior period."),
}


def _cut(text: str, start: str, end: str) -> str:
    a = text.find(start)
    if a < 0:
        raise SystemExit(f"start anchor not found: {start[:60]!r}")
    b = text.find(end, a)
    if b < 0:
        raise SystemExit(f"end anchor not found: {end[:60]!r}")
    return text[a:b + len(end)].strip()


def _case(cid: str, issuer: str, cik: str, event: str, aaer: dict, docs: list[str], ev: list[tuple[str, str, str, str]], examples: list[dict]) -> dict:
    return {"case_id": cid, "issuer_name": issuer, "cik": cik, "event_group_id": event, "aaer": aaer, "affected_periods": [],
            "documents": [{"key": d, "kind": FORM[d][0], "url": DOCS[d], "document_date": FORM[d][1], "form": FORM[d][2]} for d in docs],
            "evidence": [{"key": k, "doc": QUOTES[k][0], "role": role, "quote": q[k], "note": note} for k, role, note, _ in ev for q in [QUOTE_TEXT]],
            "examples": examples}


QUOTE_TEXT: dict[str, str] = {}


def ex(key: str, passage: list[str], label: bool, expl: str, evidence: list[str], control: str | None, paired: str | None, notes: list[str], fit: str) -> dict:
    d = {"key": key, "task": "task2", "inputs": {"passage_from": passage}, "proposed_label": label, "proposed_explanation": expl,
         "evidence": evidence, "notes": {"ambiguities": [f"task_fit suggestion: {fit}", *notes], "alternatives": [], "is_summary": False}}
    if control:
        d.update(control=control, paired_with=paired)
    return d


def write_spec(client: SECClient, v2: Dataset) -> None:
    texts = {}
    for k, u in DOCS.items():
        r = client.get(u)
        texts[k] = extract_bytes(r.body, r.content_type, u.rsplit("/", 1)[-1]).text
    for k, (doc, s, e) in QUOTES.items():
        QUOTE_TEXT[k] = _cut(texts[doc], s, e)
    aaer = {c.case_id: c.extra["aaer"] for c in v2.cases.values()}
    cases = [
        _case("case_rol_aaer4294_x", "Rollins, Inc.", "0000084839", v2.cases["case_rol_aaer4294"].event_group_id, aaer["case_rol_aaer4294"],
              ["rol_q2_2017", "rol_q1_2019", "rol_aaer"],
              [("rol_q2_2017", "input_source", "10-Q Q2 2017 MD&A overview", ""), ("rol_q1_2019", "input_source", "10-Q Q1 2019 MD&A overview", ""),
               ("rol_aaer_streak", "label_support", "order quotes the 45th-consecutive-quarter claim (T2-R1)", "")],
              [ex("t2_q2_2017", ["rol_q2_2017"], True,
                  "DRAFT: Favourable framing: the passage presents Q2 2017 as the 45th consecutive quarter of improved revenue and earnings; "
                  "the order finds the CFO reduced corporate reserves at quarter-end so reported EPS met consensus, so the streak claim rested on managed earnings.",
                  ["rol_q2_2017", "rol_aaer_streak"], None, None, ["Strong positive under T2-R1: the order quotes the 45th-quarter claim (from the earnings release; the 10-Q repeats it)."], "core"),
               ex("t2_ctrl_q1_2019", ["rol_q1_2019"], False,
                  "DRAFT (control): Not misleading: same section and form as the positive, outside the relevant period; it reports revenue growth with its "
                  "acquisition share and discloses that net income and EPS decreased.",
                  ["rol_q1_2019"], "clean_period", "ex_case_rol_aaer4294_x_t2_q2_2017", ["T2-R4(b) clean period: Q1 2019 is outside Q1 2016-Q2 2017 and no restatement covers it."], "core")]),
        _case("case_cmp_aaer4340_x", "Compass Minerals International, Inc.", "0001227654", v2.cases["case_cmp_aaer4340"].event_group_id, aaer["case_cmp_aaer4340"],
              ["cmp_fy2017", "cmp_fy2020", "cmp_aaer"],
              [("cmp_fy2017_cap", "input_source", "FY2017 10-K capacity table and footnotes", ""), ("cmp_fy2020_cap", "input_source", "FY2020 10-K capacity table and footnote (a)", ""),
               ("cmp_aaer_cap", "label_support", "order ¶31-32: the 8 million ton capacity statements in the FY2016-FY2018 10-Ks were materially false", "")],
              [ex("t2_cap_fy2017", ["cmp_fy2017_cap"], True,
                  "DRAFT: The capacity table states Goderich can produce 8 million tons a year on a historical-production-rate definition; the order finds this "
                  "materially false because the new continuous-mining system could not mine close to that level, so the passage overstates capacity.",
                  ["cmp_fy2017_cap", "cmp_aaer_cap"], None, None, ["Strong positive under T2-R1 (order ¶31 quotes the capacity definition), but the falsity is not detectable from the passage alone: report as input-insufficient."], "core"),
               ex("t2_ctrl_cap_fy2020", ["cmp_fy2020_cap"], False,
                  "DRAFT (control): Not misleading on the record: after the charged period the 10-K restates capacity as a design-capacity estimate that "
                  "assumes optimisation and warns incremental costs may be required; the order charges only the FY2016-FY2018 statements.",
                  ["cmp_fy2020_cap"], "corrected_narrative", "ex_case_cmp_aaer4340_x_t2_cap_fy2017",
                  ["HARD control: the 8.0 million figure is unchanged; only the definition changed. Reviewer must decide whether the revised definition is complete (else exclude)."], "boundary")]),
        _case("case_khc_aaer4248_x", "The Kraft Heinz Company", "0001637459", v2.cases["case_khc_aaer4248"].event_group_id, aaer["case_khc_aaer4248"],
              ["khc_fy2017", "khc_fy2021", "khc_aaer"],
              [("khc_fy2017_ebitda", "input_source", "FY2017 10-K consolidated Adjusted EBITDA paragraph", ""), ("khc_fy2021_us", "input_source", "FY2021 10-K US segment paragraph", ""),
               ("khc_aaer_sum", "label_support", "order summary: improperly recognised savings inflated EBITDA, savings touted to the market", "")],
              [ex("t2_ebitda_fy2017", ["khc_fy2017_ebitda"], True,
                  "DRAFT: The passage credits 2017 Adjusted EBITDA growth to Integration Program savings; the order finds procurement savings were recognised "
                  "prematurely through false supplier contracts, inflating EBITDA, so the savings-driven growth claim was misleading.",
                  ["khc_fy2017_ebitda", "khc_aaer_sum"], None, None, ["Inferred positive (T2-R2): the order does not quote this paragraph; claim and finding are both concrete."], "core"),
               ex("t2_ctrl_us_fy2021", ["khc_fy2021_us"], False,
                  "DRAFT (control): Not misleading: a clean-period discussion of the same metric that quantifies the divestiture effect and names cost "
                  "drivers of the decline.",
                  ["khc_fy2021_us"], "clean_period", "ex_case_khc_aaer4248_x_t2_ebitda_fy2017", ["T2-R4(b): FY2021 is after the 2015-2018 relevant period and not restated."], "core")]),
        _case("case_sncr_aaer4302_x", "Synchronoss Technologies, Inc.", "0001131554", v2.cases["case_sncr_aaer4302"].event_group_id, aaer["case_sncr_aaer4302"],
              ["sncr_fy2021"], [("sncr_fy2021_rev", "input_source", "FY2021 10-K net revenues bridge", "")],
              [ex("t2_ctrl_rev_fy2021", ["sncr_fy2021_rev"], False,
                  "DRAFT (control): Not misleading: the revenue change is bridged by segment with quantified drivers, including non-recurring items.",
                  ["sncr_fy2021_rev"], "clean_period", "ex_case_sncr_aaer4302_t2", ["T2-R4(b): FY2021 is outside the 2013-2016 relevant period."], "core")]),
    ]
    spec = {"spec_version": 1, "name": "dev50_t2_pairs", "generated_by": "curation/make_dev50.py (Claude Code draft; quotes cut from SEC text by anchors)",
            "drafting_agent": "Claude Code (claude-opus-5-5), no API call", "xbrl_checks": [], "cases": cases, "candidate_log": [], "discovery_http_notes": [],
            "not_reviewed_listed_only": []}
    SPEC.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_text(SPEC, json.dumps(spec, indent=1, ensure_ascii=False))


def sample_batch02(src: Path, out: Path) -> list[str]:
    b = load_dataset(src)
    by: dict[str, list] = defaultdict(list)
    for e in sorted(b.examples.values(), key=lambda e: e.example_id):
        if e.task == "task3" and not e.exclusion_reason:
            core = any("task_fit suggestion: core" in a for a in (e.extra.get("drafting_notes") or {}).get("ambiguities", []))
            by[e.proposed_label].append((not core, e.example_id))  # prefer core
    rng = random.Random(SEED)
    keep = []
    for lab in sorted(by):
        pool = by[lab]
        rng.shuffle(pool)
        pool.sort(key=lambda t: t[0])  # stable: core first, random within
        keep += [eid for _, eid in pool[:N_PER_CLASS]]
    sub = Dataset(root=out)
    for eid in keep:
        e = b.examples[eid]
        sub.examples[eid] = e
        sub.cases[e.case_id] = b.cases[e.case_id]
        for ev in e.evidence_ids:
            sub.evidence[ev] = b.evidence[ev]
            sub.sources[b.evidence[ev].source_id] = b.sources[b.evidence[ev].source_id]
    for s in sub.sources.values():
        for p in (s.raw_path, s.text_path):
            if p:
                (out / p).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src / p, out / p)
    save_dataset(sub)
    return keep


def main() -> None:
    load_dotenv(ROOT / ".env")
    v2 = load_dataset(ROOT / "data/versions/v2_draft")
    client = SECClient(cache_dir=ROOT / ".cache/sec")
    write_spec(client, v2)
    t2 = ROOT / "data/versions/dev50_t2"
    rep = build_from_spec(SPEC, t2, client, force=True)
    (ROOT / "reports/collection/dev50").mkdir(parents=True, exist_ok=True)
    atomic_write_text(ROOT / "reports/collection/dev50/collection_report_t2.md", render_collection_markdown(rep, load_dataset(t2)))
    tmp = ROOT / "data/versions/_dev50_b02"
    shutil.rmtree(tmp, ignore_errors=True)
    keep = sample_batch02(ROOT / "data/versions/batch_02", tmp)
    tmp2 = ROOT / "data/versions/_dev50_ab"
    out = ROOT / "data/versions/dev50"
    for d in (tmp2, out):
        shutil.rmtree(d, ignore_errors=True)
    merge_datasets(ROOT / "data/versions/v2_draft", t2, tmp2)
    counts = merge_datasets(tmp2, tmp, out)
    shutil.rmtree(tmp, ignore_errors=True)
    shutil.rmtree(tmp2, ignore_errors=True)
    ds = load_dataset(out)
    lab = Counter((e.task, json.dumps(e.proposed_label)) for e in ds.examples.values())
    manifest = {"name": "dev50", "seed": SEED, "n_per_class_batch02": N_PER_CLASS, "batch02_selected": keep, "counts": counts,
                "labels": {f"{t}={l}": n for (t, l), n in sorted(lab.items())},
                "status": "DEVELOPMENT; every label is an LLM-drafted proposal (unreviewed)", "built_by": "curation/make_dev50.py"}
    atomic_write_text(out / "DEV50_MANIFEST.json", json.dumps(manifest, indent=2))
    print(json.dumps(manifest["labels"], indent=1), counts)


if __name__ == "__main__":
    main()
