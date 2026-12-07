"""Write data/recon/curation/batch_03/spec.json from BA-1's batch 3 sourcing sheets (data/recon/review/ba_returns/batch_3/original/).

Offline: it reads only documents already in the SEC cache (.cache/sec, filled at 1 req/s by a separate fetch step).
Every model-visible input is a verbatim slice of an extracted SEC document; `afb collect build` re-verifies each one.
Labels are BA-1's sourcing labels, entered as PROPOSED labels (annotation_origin "human"); they become gold only through
`afb review-import` of a sheet BA-1 fills in for these exact inputs (docs/recon/benchmark/PROTOCOL.md, 2026-12-06 batch 3 entry).

Cutting rules (mechanical, the same for every lead; BA-1 confirms the result):
* Task 3: the order's or release's opening summary in whole paragraphs, up to 2,000 characters, never ending mid-sentence.
  If BA-1's pointer sentence is not inside it, the paragraph holding the pointer is appended after " [...] ".
* Task 2: from the start of the paragraph holding BA-1's pointer, whole paragraphs until at least 500 characters
  (at most 1,800, ending at a sentence end).
* Task 1: management's paragraph at BA-1's pointer (plus the next paragraph if it is short), and the reported and restated
  figures BA-1 named, each quoted from the restatement table row that shows both.

Leads whose text cannot be located are recorded as unsupported (with the reason), never paraphrased.

Run: PYTHONPATH=src uv run --no-sync python scripts/recon/data/make_batch3_spec.py
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))
from finaudit.recon.extraction.text import extract_bytes  # noqa: E402

CACHE = ROOT / ".cache/sec"
SHEETS = sorted((ROOT / "data/recon/review/ba_returns/batch_3/original").glob("batch3_part*_BA1_2026-11.csv"))
OUT = ROOT / "data/recon/curation/batch_03/spec.json"
REPORT = ROOT / "data/recon/curation/batch_03/CUT_REPORT.md"
# SEC moved these pages; the fetch step followed each redirect once and cached the new address.
MOVED = {
    "https://www.sec.gov/litigation/litreleases/lr-17588": "https://www.sec.gov/enforcement-litigation/litigation-releases/lr-17588",
    "https://www.sec.gov/litigation/admin/2015/33-9901.pdf": "https://www.sec.gov/files/litigation/admin/2015/33-9901.pdf",
    "https://www.sec.gov/litigation/complaints/2021/comp-pr2021-252.pdf": "https://www.sec.gov/files/litigation/complaints/2021/comp-pr2021-252.pdf",
    "https://www.sec.gov/litigation/litreleases/lr-19710": "https://www.sec.gov/enforcement-litigation/litigation-releases/lr-19710",
    "https://www.sec.gov/litigation/litreleases/lr-20206": "https://www.sec.gov/enforcement-litigation/litigation-releases/lr-20206",
}
PRE2011 = "2011"
T3_MAX, T2_MIN, T2_MAX = 2000, 500, 1800

# Task 1: the figures BA-1 named, each with a restatement-table row label. (metric, period, row label, reported, restated, unit)
T1_FIGS: dict[str, list[tuple[str, str, str, str, str, str]]] = {
    "T1-BBSI-01": [("payroll_taxes_and_benefits", "FY2014", "Payroll taxes and benefits", "266,844", "263,100", "USD thousands"),
                   ("payroll_taxes_and_benefits", "FY2013", "Payroll taxes and benefits", "228,903", "222,163", "USD thousands"),
                   ("total_revenues", "FY2014", "Total revenues", "636,184", "636,355", "USD thousands"),
                   ("total_revenues", "FY2013", "Total revenues", "532,844", "536,966", "USD thousands")],
    "T1-CPI-01": [("revenue", "FY2018", "Revenue", "83,929,270", "70,366,016", "USD")],
    "T1-MXWL-01": [("income_loss_from_operations", "FY2011", "Income (loss) from operations", "1,783", "(504", "USD thousands")],
    "T1-PARE-01": [("revenues", "FY2018", "REVENUES", "32,435,736", "20,257,605", "USD")],
    "t1b_gva_2018_transportation_gross_profit": [
        ("transportation_revenue", "FY2018", "Transportation", "1,976,743", "1,946,750", "USD thousands"),
        ("transportation_cost_of_revenue", "FY2018", "Transportation", "1,786,698", "1,809,664", "USD thousands")],
    "t1b_sing_2021_doubtful_accounts": [
        ("recovery_provision_for_doubtful_accounts_net", "FY2021", "Recovery (provision) for doubtful accounts, net", "321,168", "(4,208,638", "USD"),
        ("net_loss", "FY2021", "Net loss", "(6,773,047", "(11,302,853", "USD")],
    "T1-ADM-01": [("nutrition_segment_operating_profit", "FY2021", "Segment operating profit", "691", "632", "USD millions"),
                  ("nutrition_segment_operating_profit", "FY2020", "Segment operating profit", "574", "558", "USD millions")],
    "T1-CPI-02": [("income_loss_from_operations", "FY2018", "Income (loss) from operations", "8,635,380", "(5,569,997", "USD")],
    "T1-BBSI-02": [("staffing_services_revenue", "FY2014", "Staffing services", "165,833", "165,833", "USD thousands")],
    "T1-CPI-03": [("interest_expense", "FY2018", "Interest expense", "(1,989,417", "(1,989,417", "USD")],
    "T1-FLR-02": [("interest_expense", "FY2018", "Interest expense", "77,144", "77,144", "USD thousands"),
                  ("interest_income", "FY2018", "Interest income", "36,252", "36,252", "USD thousands")],
    "T1-PLUG-03": [("fuel_delivered_to_customers_revenue", "FY2019", "Fuel delivered to customers", "29,099", "29,099", "USD thousands")],
    "T1-PLUG-04": [("services_performed_revenue", "FY2019", "Services performed on fuel cell systems", "25,217", "25,217", "USD thousands")],
    "T1-PSI-02": [("amortization_of_intangible_assets", "FY2015", "Amortization of intangible assets", "4,582", "4,582", "USD thousands")],
    "T1-PYX-02": [("restructuring_and_asset_impairment_charges", "FY2015", "Restructuring and asset impairment charges", "9,118", "9,118", "USD thousands")],
    "t1b_gva_2017_materials_revenue": [("materials_revenue", "FY2017", "Materials", "292,776", "292,776", "USD thousands")],
}


def url_of(u: str) -> str:
    return MOVED.get(u, u)


_texts: dict[str, str] = {}


def text_of(url: str) -> str:
    u = url_of(url)
    if u not in _texts:
        h = hashlib.sha256(u.encode()).hexdigest()
        meta = json.loads((CACHE / f"{h}.meta.json").read_text(encoding="utf-8"))
        _texts[u] = extract_bytes((CACHE / f"{h}.body").read_bytes(), meta.get("content_type"), u.rsplit("/", 1)[-1]).text
    return _texts[u]


Q = "[\"'‘’“”]"


def _pat(s: str, n: int) -> re.Pattern:
    toks = [t.strip(".") or t for t in s.split()][:n]
    def tok(t: str) -> str:
        out = ""
        for ch in t:
            if re.fullmatch(Q, ch):
                out += Q
            elif ch in "-\u2013\u2014":
                out += "[\u2013\u2014-]"
            elif ch in ":;,":
                out += r"\s*" + re.escape(ch)  # filings sometimes put a space before a colon or comma
            else:
                out += re.escape(ch)
        return out
    return re.compile(r"[\s.]*".join(tok(t) for t in toks if t), re.I)


def starts(ptr: str) -> list[str]:
    q = re.findall(r'["“]([^"”]{12,})["”]?', ptr)
    if q:
        return q
    for sep in ("starts:", " | ", " — ", "::"):
        if sep in ptr:
            return [ptr.rsplit(sep, 1)[1].strip()]
    return [ptr]


def paragraphs(text: str) -> list[tuple[int, int]]:
    out, pos = [], 0
    for m in re.finditer(r"\n\s*\n", text):
        if m.start() > pos:
            out.append((pos, m.start()))
        pos = m.end()
    if pos < len(text):
        out.append((pos, len(text)))
    return out


def para_index(paras, off: int) -> int:
    for i, (a, b) in enumerate(paras):
        if a <= off < b or off < a:
            return i
    return len(paras) - 1


def heading_like(s: str) -> bool:
    s = s.strip()
    return len(s) < 70 and not re.search(r"[.:;]\s*$", s)


def sentence_cut(text: str, a: int, b: int, cap: int) -> int:
    if b - a <= cap:
        return b
    chunk = text[a:a + cap]
    ends = [m.end() for m in re.finditer(r"[.!?][\"'”’)]?(?=\s)", chunk)]
    return a + (ends[-1] if ends else cap)


NARR = re.compile(r"increase|decrease|compared|for the (?:year|quarter|three|six|nine)|primarily|due to|driven|result", re.I)


def locate(text: str, ptr: str):
    """Offset where BA-1's quoted start text begins. With several matches, prefer narrative over table rows and the
    table of contents: the match followed by prose (no table pipes) that reads like an explanation; ties -> earliest."""
    for s in starts(ptr):
        for n in (12, 8, 6):
            ms = list(_pat(s, n).finditer(text))
            if ms:
                def score(m):
                    after = text[m.start():m.start() + 400]
                    return (" | " not in after[:150]) * 2 + bool(NARR.search(after)) + (len(after.split()) > 50)
                best = max(ms, key=lambda m: (score(m), -m.start()))
                return best.start(), len(ms)
    return None, 0


ENDS = re.compile(r"[.!?:][\"'\u201d\u2019)]?\s*$")


def cut_forward(text: str, off: int, lo: int, hi: int, extra: int = 0) -> tuple[int, int]:
    """From BA-1's start text, whole paragraphs until at least `lo` characters and a sentence end (a paragraph split by a
    page break is continued), plus `extra` paragraphs; at most `hi` characters, ending at a sentence end."""
    paras = paragraphs(text)
    i = para_index(paras, off)
    a, b, j = off, paras[i][1], i + 1
    while j < len(paras) and b - a < hi and ((b - a < lo) or not ENDS.search(text[a:b])):
        nxt = text[paras[j][0]:paras[j][1]]
        if heading_like(nxt) and b - a >= lo and ENDS.search(text[a:b]):
            break
        b = paras[j][1]
        j += 1
    for _ in range(extra):
        if j >= len(paras) or paras[j][1] - a > hi:
            break
        b = paras[j][1]
        j += 1
    return a, trim_tail(text, a, sentence_cut(text, a, b, hi))


BOILER = re.compile(r"deems it appropriate|In anticipation of the institution|Offer of Settlement|UNITED STATES DISTRICT COURT|"
                    r"Case\s*:?\s*\d|Civil Action No|Assign\.? Date|Plaintiff,|Defendants?\.", re.I)


def summary_start(text: str) -> int:
    """Where the misconduct summary begins: after a SUMMARY heading, else the first numbered findings paragraph, else
    the first prose paragraph that is not caption or settlement boilerplate."""
    m = re.search(r"(?m)^\s*(?:[IVX]+\.\s*|[A-Z]\.\s*)?(?:SUMMARY|Summary)(?: OF THE ACTION| OF ALLEGATIONS| OF THE COMPLAINT)?\s*$", text)
    if not m:
        m = re.search(r"\bSUMMARY(?: OF THE ACTION)?\b", text)
    if m:
        n = re.compile(r"\b1\.\s+[A-Z\u201c\"]").search(text, m.end(), m.end() + 400)
        if n:
            return n.start()
        nxt = re.compile(r"\S").search(text, m.end())
        return nxt.start() if nxt else m.end()
    for n in re.finditer(r"(?m)^\s*1\.\s+[A-Z\u201c\"]", text):
        if not re.search(r"deems it appropriate|In anticipation of the institution|UNITED STATES DISTRICT COURT", text[n.start():n.start() + 300], re.I):
            return n.start() + len(n.group(0)) - len(n.group(0).lstrip())
    for a, b in paragraphs(text):  # releases: first real prose paragraph that is not boilerplate
        para = text[a:b]
        if b - a > 250 and para.count(" | ") < 3 and not BOILER.search(para[:300]) and re.search(r"[a-z]{3,} [a-z]{3,} [a-z]{3,}", para):
            return a
    return paragraphs(text)[0][0]


def cut_summary(text: str) -> tuple[int, int]:
    paras = paragraphs(text)
    start = summary_start(text)
    i = para_index(paras, start)
    a, b = start, paras[i][1]
    j = i + 1
    while j < len(paras):
        nxt_a, nxt_b = paras[j]
        if heading_like(text[nxt_a:nxt_b]) or nxt_b - a > T3_MAX:
            break
        b = nxt_b
        j += 1
    b = sentence_cut(text, a, b, T3_MAX)
    return a, trim_tail(text, a, b)


def trim_tail(text: str, a: int, b: int) -> int:
    """Drop a dangling next-paragraph number ("3.", "b.") or footnote digit left at the end of a cut."""
    m = re.search(r"(\s+(?:\d{1,2}|[a-z])\.)+\s*$", text[a:b])
    return a + m.start() if m and m.start() > 0 else b


def find_row(text: str, label: str, rep: str, res: str) -> list[str] | None:
    """The table line(s) that show the reported and the restated figure for this label (one line, or one line each)."""
    lines = [l.strip() for l in text.split("\n")]
    lab = label.lower()
    def has(l: str) -> bool:
        return lab in l.lower()
    if rep == res:
        hits = [l for l in lines if has(l) and l.count(rep) >= 2] or [l for l in lines if has(l) and rep in l]
        return hits[:1] or None
    both = [l for l in lines if has(l) and rep in l and res in l and l.find(rep) < l.rfind(res)]
    if both:
        return both[:1]
    a = [l for l in lines if has(l) and rep in l and ("reported" in l.lower() or "previously" in l.lower())]
    b = [l for l in lines if has(l) and res in l and "restated" in l.lower()]
    return [a[0], b[0]] if a and b else None


def num(s: str) -> int:
    v = int(s.replace("(", "").replace(",", "").strip())
    return -v if s.strip().startswith("(") else v


def slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", name.lower())[:8]


def main() -> None:
    rows = [r for f in SHEETS for r in csv.DictReader(open(f, newline="", encoding="utf-8"))]
    assert len(rows) == 104, len(rows)
    cases: dict[str, dict] = {}
    report, unsupported = [], []

    def case_for(r: dict) -> dict:
        aaer = re.search(r"AAER-(\d+)", r["aaer_number"])
        tag = f"aaer{aaer.group(1)}" if aaer else "rel" + re.sub(r"\D", "", r["aaer_url"].rsplit("/", 1)[-1])[:8]
        cid = f"case_{slug(r['issuer_name'])}_{tag}_b3"
        if cid not in cases:
            cases[cid] = {
                "case_id": cid, "issuer_name": r["issuer_name"], "cik": r["cik"] or None,
                "cik_verification": {"method": "BA-1 sourcing sheet", "status": "as sourced"},
                "event_group_id": f"evt_{cid}",
                "aaer": {"number": aaer.group(0) if aaer else None, "number_note": None if aaer else r["aaer_number"],
                         "date": r["aaer_date"], "url": url_of(r["aaer_url"]), "document_type": "SEC order / release / complaint",
                         "status": "SEC enforcement record named by BA-1 (batch 3 sourcing)."},
                "affected_periods": [], "documents": [], "evidence": [], "examples": [], "unsupported": {},
            }
        return cases[cid]

    def add_doc(c: dict, url: str, kind: str, form: str) -> str:
        u = url_of(url)
        for d in c["documents"]:
            if d["url"] == u:
                return d["key"]
        key = f"d{len(c['documents'])}"
        c["documents"].append({"key": key, "kind": kind, "url": u, "form": form})
        return key

    def add_ev(c: dict, doc: str, quote: str, note: str) -> str:
        key = f"e{len(c['evidence'])}"
        c["evidence"].append({"key": key, "doc": doc, "role": "input_source", "quote": quote, "note": note})
        return key

    def kind_of(form: str) -> str:
        for k in ("10-K/A", "10-Q/A", "10-K", "10-Q", "8-K", "20-F"):
            if k in form:
                return k
        return "other"

    by_lead = {r["lead_id"]: r for r in rows}
    _extra: dict[str, int] = {}

    def pair_extra(pair: str) -> int:
        """Corrected-narrative pairs often share their first paragraph word for word; extend BOTH passages by the same
        number of paragraphs until their words (digits ignored) differ, so the correction is inside the passage."""
        if pair in _extra:
            return _extra[pair]
        pos, ctrl = by_lead.get(pair + "-pos"), by_lead.get(pair + "-ctrl")
        k = 0
        if pos and ctrl and "corrected_narrative" in ctrl["target_label_or_control"]:
            tp, tc = text_of(pos["original_filing_url"]), text_of(ctrl["restated_or_control_filing_url"])
            op, oc = locate(tp, pos["key_passage_or_finding_pointer"])[0], locate(tc, ctrl["key_passage_or_finding_pointer"])[0]
            words = lambda x: re.sub(r"[\d.,$%()]+", "", re.sub(r"\s+", " ", x)).strip()
            if op is not None and oc is not None:
                for k in range(0, 6):
                    ap, bp = cut_forward(tp, op, T2_MIN, T2_MAX, k)
                    ac, bc = cut_forward(tc, oc, T2_MIN, T2_MAX, k)
                    if words(tp[ap:bp]) != words(tc[ac:bc]):
                        break
        _extra[pair] = k
        return k

    for r in rows:
        lid, task, lab = r["lead_id"], r["target_task"], r["target_label_or_control"]
        c = case_for(r)
        pre = r["aaer_date"][:4] < PRE2011
        flags = (["pre2011"] if pre else []) + (["no_aaer_number"] if not r["aaer_number"].startswith("AAER-") else [])
        common = {"annotation_origin": "human", "created_by": "BA-1 sourcing sheet (batch 3); input cut by scripts/recon/data/make_batch3_spec.py",
                  "proposed_explanation": f"BA-1 sourcing note: {r['sourcing_notes']}",
                  "notes": {"ambiguities": [], "alternatives": [], "is_summary": False, "lead_id": lid, "flags": flags,
                            "ba1_expected_input_evidence_sufficient": r["expected_input_evidence_sufficient"],
                            "ba1_pointer": r["key_passage_or_finding_pointer"], "ba1_financial_impact": r["financial_impact_usd"]}}
        ptr = r["key_passage_or_finding_pointer"]
        key = re.sub(r"^b3_", "", re.sub(r"[^a-z0-9]+", "_", lid.lower()).strip("_"))
        if task == "task3":
            t = text_of(r["aaer_url"])
            doc = add_doc(c, r["aaer_url"], "AAER", "SEC order / release / complaint")
            a, b = cut_summary(t)
            evs = [add_ev(c, doc, t[a:b], "opening summary of the order or release")]
            off, occ = locate(t, ptr)
            appended = False
            if off is not None and not (a <= off < b):
                pa, pb = cut_forward(t, off, 1, 1200)
                if not (pa < b and pb > a):
                    evs.append(add_ev(c, doc, t[pa:pb], "paragraph holding BA-1's pointer"))
                    appended = True
            c["examples"].append({"key": key, "task": "task3", "inputs": {"misconduct_from": evs}, "proposed_label": lab,
                                  "evidence": evs, **common})
            report.append((lid, task, lab, off is not None, appended, sum(len(c["evidence"][int(e[1:])]["quote"]) for e in evs), flags))
        elif task.startswith("task2"):
            ctrl = task == "task2_ctrl"
            url = r["restated_or_control_filing_url"] if ctrl else r["original_filing_url"]
            t = text_of(url)
            off, occ = locate(t, ptr)
            if off is None:
                c["unsupported"][f"task2:{lid}"] = "BA-1's pointer text was not found in the cached filing text"
                unsupported.append((lid, "pointer text not found")); report.append((lid, task, lab, False, False, 0, flags))
                continue
            doc = add_doc(c, url, kind_of(r["original_filing_form_and_date"]) if not ctrl else "other",
                          "control filing" if ctrl else r["original_filing_form_and_date"])
            a, b = cut_forward(t, off, T2_MIN, T2_MAX, extra=pair_extra(re.sub(r"-(pos|ctrl)$", "", lid)))
            ev = add_ev(c, doc, t[a:b], "passage at BA-1's pointer")
            pair = re.sub(r"-(pos|ctrl)$", "", lid)
            ex = {"key": key, "task": "task2", "inputs": {"passage_from": [ev]}, "proposed_label": not ctrl, "evidence": [ev], **common}
            if ctrl:
                ex["control"] = lab.split("control recipe:")[-1].strip()
                ex["paired_with"] = re.sub(r"[^a-z0-9]+", "_", (pair + "-pos").lower()).strip("_")
            c["examples"].append(ex)
            report.append((lid, task, lab, True, occ > 1, b - a, flags))
        else:  # task1
            parts = ptr.split("||")
            t0 = text_of(r["original_filing_url"])
            off, occ = locate(t0, parts[0])
            figs = T1_FIGS[lid]
            t1 = text_of(r["restated_or_control_filing_url"])
            rows_q, missing = [], []
            for metric, period, label, rep, res, unit in figs:
                got = find_row(t1, label, rep, res)
                if got:
                    rows_q.extend(got)
                else:
                    missing.append(f"{metric} {period}")
            if off is None or missing:
                why = "management paragraph not found" if off is None else f"restated rows not found: {missing}"
                c["unsupported"][f"task1:{lid}"] = why
                unsupported.append((lid, why)); report.append((lid, task, lab, False, False, 0, flags))
                continue
            d0 = add_doc(c, r["original_filing_url"], kind_of(r["original_filing_form_and_date"]), r["original_filing_form_and_date"])
            d1 = add_doc(c, r["restated_or_control_filing_url"], "other", "restated filing")
            a, b = cut_forward(t0, off, 300, 1800)
            mg = add_ev(c, d0, t0[a:b], "management's explanation at BA-1's pointer")
            rq = [add_ev(c, d1, q, "restatement table row") for q in dict.fromkeys(rows_q)]
            unit = figs[0][5]
            rep_d: dict = {"unit": unit, "source": "as previously reported (restatement table)"}
            res_d: dict = {"unit": unit, "source": "as restated (restatement table)"}
            for metric, period, label, rep, res, _ in figs:
                rep_d.setdefault(metric, {})[period] = num(rep)
                res_d.setdefault(metric, {})[period] = num(res)
            label_bool = {"positive": False, "unrelated_restatement": True, "right_driver_wrong_amount": True}[lab]
            ex = {"key": key, "task": "task1", "inputs": {"management_attribution_from": [mg], "financials_from": {"reported": rep_d, "restated": res_d}},
                  "value_evidence": {"reported": rq, "restated": rq}, "proposed_label": label_bool, "evidence": [mg] + rq, **common}
            ex["notes"]["ba1_target"] = lab
            c["examples"].append(ex)
            report.append((lid, task, lab, True, occ > 1, b - a, flags))

    spec = {"spec_version": 1, "name": "batch_03", "generated_by": "scripts/recon/data/make_batch3_spec.py (deterministic cutting rules)",
            "drafting_agent": "none: labels and pointers are BA-1's; inputs are verbatim slices",
            "xbrl_checks": [], "cases": [c for c in cases.values() if c["examples"] or c["unsupported"]],
            "candidate_log": [], "discovery_http_notes": [], "not_reviewed_listed_only": []}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(spec, indent=1, ensure_ascii=False), encoding="utf-8")
    L = ["# Batch 3 cut report (generated by scripts/recon/data/make_batch3_spec.py)", "",
         f"Leads: {len(rows)}; examples: {sum(len(c['examples']) for c in cases.values())}; unsupported: {len(unsupported)}", "",
         "| lead | task | BA-1 label | located | note | input chars | flags |", "|---|---|---|---|---|---|---|"]
    for lid, task, lab, found, note, n, flags in report:
        nt = ("pointer paragraph appended" if task == "task3" else "pointer text occurs more than once") if note else ""
        L.append(f"| {lid} | {task} | {lab} | {'yes' if found else '**no**'} | {nt} | {n} | {', '.join(flags)} |")
    if unsupported:
        L += ["", "## Unsupported", ""] + [f"- {a}: {b}" for a, b in unsupported]
    REPORT.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(spec['cases'])} cases, {sum(len(c['examples']) for c in spec['cases'])} examples); unsupported {len(unsupported)}")
    for u in unsupported:
        print("  unsupported:", *u)


if __name__ == "__main__":
    main()
