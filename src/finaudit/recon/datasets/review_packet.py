"""Plain-language review packets (blind first-pass view and adjudication view) + CSV review sheets.

Built from a frozen dataset version plus the assistant's audit notes (data/recon/review/archive/v1/audit_notes.json).
Nothing here approves, labels or changes any example; the blind view never shows the proposed answer,
the drafting notes or the audit opinions.
"""
from __future__ import annotations

import csv
import html
import json
import re
from pathlib import Path
from typing import Any

from ..models.prompts import render_prompt
from ..schemas import EvidenceRole, TaskExample
from ..util import atomic_write_text
from .store import Dataset

Block = tuple[str, Any]
CASE_ORDER = ["case_sncr_aaer4302", "case_cmp_aaer4340", "case_mat_aaer4355"]
PROMPT_ORDER = {"task1": ["reported_financials", "restated_financials", "management_attribution"], "task2": ["passage"], "task3": ["misconduct_description"]}
TASK_SHORT = {"task1": "Task 1 (profit source attribution)", "task2": "Task 2 (misleading narrative)", "task3": "Task 3 (fraud pattern)"}

BLIND_COLUMNS = ["sheet_type", "example_id", "task", "case_id", "issuer", "model_visible_input_json",
                 "task_fit", "input_evidence_sufficient", "reviewer_label", "reviewer_explanation", "supporting_evidence_ids",
                 "reviewer_background", "reviewer_comment", "reviewer_name", "reviewed_at"]
ADJ_COLUMNS = ["sheet_type", "example_id", "task", "case_id", "issuer", "model_visible_input_json", "proposed_label", "proposed_explanation",
               "assistant_preliminary_view", "known_ambiguities",
               "annotation_supported", "task_fit", "input_evidence_sufficient", "reviewer_label", "reviewer_explanation",
               "supporting_evidence_ids", "reviewer_decision", "reviewer_background", "reviewer_comment", "reviewer_name", "reviewed_at"]


# ------------------------------------------------------------------------------------------ locations
def _para_no(text: str, offset: int) -> int | None:
    last = None
    for m in re.finditer(r"(?:^|\n)\s*(\d{1,2})\.\s", text[: offset + 1]):
        last = int(m.group(1))
    return last


def location(ds: Dataset, source_id: str, char_start: int | None, char_end: int | None, local_prefix: str, quote: str) -> dict[str, str]:
    src = ds.sources[source_id]
    text = ds.text_of(src) or ""
    loc: list[str] = []
    if src.kind.value == "AAER":
        pg = None
        if src.page_offsets and char_start is not None:
            pg = max(i for i, st in enumerate(src.page_offsets, 1) if char_start >= st)
        para = _para_no(text, char_start) if char_start is not None else None
        loc.append(f"page {pg} of {src.num_pages}" if pg else "page n/a")
        if para:
            loc.append(f"order paragraph ≈{para} (approximate; check the page)")
    else:
        sec = None
        for s in src.sections:
            if char_start is not None and s["char_start"] <= char_start < s["char_end"]:
                sec = s["label"]
        if sec:
            loc.append(f"nearest preceding 'Item' heading found automatically (may be imprecise): “{sec[:70]}”")
        if char_start is not None and text:
            loc.append(f"≈{100 * char_start / len(text):.0f}% of the way through the document text")
    words = " ".join(quote.split()[:9])
    return {
        "where": "; ".join(loc),
        "search": f"search the source for: “{words}…”",
        "local": f"{local_prefix}/text/{src.text_sha256}.txt, characters {char_start}–{char_end}; original bytes: {local_prefix}/{src.raw_path}; source_id {source_id}",
    }


def _doc_label(ds: Dataset, source_id: str) -> str:
    s = ds.sources[source_id]
    desc = (s.extra or {}).get("form_description") or s.kind.value
    acc = f", accession {s.accession_number}" if s.accession_number else ""
    return f"{desc} — dated {s.document_date}{acc}"


# ------------------------------------------------------------------------------------------ visibility
def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def _numeric_leaves(obj: Any):
    if isinstance(obj, dict):
        for v in obj.values():
            yield from _numeric_leaves(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from _numeric_leaves(v)
    elif isinstance(obj, (int, float)) and not isinstance(obj, bool):
        yield abs(int(obj))


def visibility(ex: TaskExample, ev) -> str:
    """'visible' (the quote text is inside the model-visible input), 'partial' (Task 1 only: the quote is the source of numbers shown
    to the model but also holds information the model does not see) or 'hidden'. Decided per EXAMPLE from the actual inputs, because an
    evidence record's stored role is per evidence, not per example (an AAER excerpt used as Task 3 input is hidden for Task 2)."""
    q = _norm(ev.quote)
    if any(q in _norm(v) for v in ex.inputs.values() if isinstance(v, str)):
        return "visible"
    if ex.task == "task1":
        nums = {n for n in _numeric_leaves(ex.inputs) if n >= 1000}
        if any(f"{n:,}" in ev.quote for n in nums):
            return "partial"
    return "hidden"


# ------------------------------------------------------------------------------------------ blocks
def _evidence_blocks(ds: Dataset, ex: TaskExample, view: str, prefix: str, audit_ex: dict) -> list[Block]:
    out: list[Block] = []
    explicit = {l.evidence_id: l.visibility.value for l in ds.links_for(ex.example_id)}  # explicit per-example links win over the heuristic
    vis = {i: explicit.get(i) or visibility(ex, ds.evidence[i]) for i in ex.evidence_ids}
    inputs = [ds.evidence[i] for i in ex.evidence_ids if vis[i] != "hidden"]
    support = [ds.evidence[i] for i in ex.evidence_ids if vis[i] == "hidden"]
    tag = {"visible": "model-visible source", "partial": "source of figures shown to the model (the quotation also contains information the model does NOT see, e.g. adjustment columns)"}
    def item(ev, extra_label: str) -> Block:
        loc = location(ds, ev.source_id, ev.char_start, ev.char_end, prefix, ev.quote)
        meta = [("Evidence ID", ev.evidence_id), ("Document", _doc_label(ds, ev.source_id)), ("URL", ds.sources[ev.source_id].url or "n/a"),
                ("Where in the document", loc["where"]), ("How to find it", loc["search"]), ("Local reference", loc["local"]),
                ("Automated check", f"quotation found in the extracted text ({ev.quote_status.value}); this does NOT prove the quote supports any answer")]
        if view == "adjudication" and ev.note:
            meta.append(("Annotator note", ev.note))
        return ("quote", {"label": extra_label, "meta": meta, "text": ev.quote})
    if view == "blind":
        out.append(("p", "Documents the annotator used. Their presence does not mean they support any particular answer. Check each quotation in the real document."))
        out.append(("h4", "Text the model-visible input was taken from (the model sees this text)"))
        out += [item(e, tag[vis[e.evidence_id]]) for e in inputs]
        out.append(("h4", "Other quotations the annotator collected (the model does NOT see these)"))
        out += [item(e, "annotation evidence (hidden from model)") for e in support] or [("p", "none")]
    else:
        out.append(("h4", "Source of the model-visible input (the model sees this text)"))
        out += [item(e, tag[vis[e.evidence_id]]) for e in inputs]
        out.append(("h4", "Gold-supporting evidence: kept OUT of the model input"))
        out += [item(e, "gold-supporting evidence (hidden from model); stored role: " + e.role.value.replace("_", " ")) for e in support] or [("p", "none")]
    return out


def _fields_blind(task: str) -> list[Block]:
    return [("h4", "Your first-pass answers (fill in the BLIND sheet row for this example)"),
            ("ul", ["B. Is the evidence needed to reach an answer available in the model-visible input? → `input_evidence_sufficient`: yes / no / unclear",
                    "C. Does this example belong in this benchmark task? → `task_fit`: core / boundary / out_of_scope / unclear",
                    "Your own answer without seeing the assistant's proposal → `reviewer_label`" + (" (true/false)" if task != "task3" else " (one of the five categories)"),
                    "`reviewer_explanation`, `supporting_evidence_ids` (the evidence IDs you relied on), `reviewer_background`, `reviewer_comment`"])]


def _fields_adj() -> list[Block]:
    return [("h4", "The three separate questions (fill in the ADJUDICATION sheet row)"),
            ("ul", ["A. Is the PROPOSED answer supported by the FULL annotation evidence (all documents above, inside or outside the model input)? → `annotation_supported`: yes / no / unclear",
                    "B. Is the evidence NEEDED to reach that answer available in the MODEL-VISIBLE input? → `input_evidence_sufficient`: yes / no / unclear",
                    "C. Does this example BELONG in this benchmark task as the task is defined? → `task_fit`: core / boundary / out_of_scope / unclear",
                    "Then `reviewer_decision`: approve / revise / reject / escalate; plus `reviewer_label`, `reviewer_explanation` (only with revise), `supporting_evidence_ids`, `reviewer_background`, `reviewer_comment`.",
                    "A and B and C are different questions: an item can be supported (A=yes) yet impossible to answer from its input (B=no), and either can hold for an item that is out of scope (C)."])]


def build_packet(ds: Dataset, audit: dict, view: str, local_prefix: str) -> list[Block]:
    assert view in ("blind", "adjudication")
    adj = view == "adjudication"
    exs = [e for c in ds.cases for t in ("task1", "task2", "task3") for e in ds.examples.values() if e.case_id == c and e.task == t]
    b: list[Block] = [("h1", f"Review packet — {'ADJUDICATION view' if adj else 'BLIND first-pass view'} (dataset {audit.get('dataset_label', 'v0')})"),
                      ("callout", "UNREVIEWED. Nothing in this packet is approved. All proposed answers were drafted by an AI coding assistant from the source documents and may be wrong. "
                                  "A real reviewer's decision is required for every example."),
                      ("p", "How to use: " + ("Pass 1 (blind) comes first; this view shows the assistant's proposal and notes and is for pass 2, after you have done your own blind pass. " if adj else
                                              "This view deliberately hides the assistant's proposed answer, explanation, notes and opinions so that your first judgement is independent. ")
                            + "Read docs/recon/archive/REVIEWER_INSTRUCTIONS.md first. If a question needs technical accounting or securities-law knowledge you do not have, choose `escalate` or `unclear`; do not guess.")]
    b += [("h2", "Plain-language glossary"),
          ("ul", ["AAER: an SEC 'Accounting and Auditing Enforcement Release' (here, an administrative order against a company).",
                  "10-K / 10-Q: annual / quarterly report. 10-K/A: an amended annual report (an amendment is not automatically a restatement).",
                  "Restatement: a company correcting previously issued financial statements; 'As previously reported' = original numbers, 'As restated' = corrected numbers.",
                  "Finding vs allegation vs admission: these orders are SETTLED. The company consented 'without admitting or denying the findings' (except jurisdiction); the findings are not binding on anyone else.",
                  "Error vs fraud: an accounting error or a restatement is not evidence of fraud. Do not infer intent."]),
          ("h2", "The three tasks")]
    for t in ("task1", "task2", "task3"):
        ti = audit["tasks"][t]
        b += [("h3", ti["title"]), ("p", ti["plain"]), ("p", "Paper definition: " + ti["paper"]), ("p", "Answer format: " + ti["answer"]), ("p", ti["gold_note"])]
    b.append(("h2", "Examples"))
    for n, ex in enumerate(exs, 1):
        a = audit["examples"][ex.example_id]
        case = ds.cases[ex.case_id]
        aaer = case.extra["aaer"]
        b.append(("h2", f"Example {n} of {len(exs)} — {case.issuer_name}: {TASK_SHORT[ex.task]}"))
        if adj and "disputed" in a.get("buckets", []):
            b.append(("callout", "DISPUTED: the proposed answer depends on a rule that has not been approved. Keep disputed until reviewed."))
        b.append(("kv", [("Example ID", ex.example_id), ("Case", f"{case.issuer_name} (CIK {case.cik})"),
                         ("Enforcement release", f"{aaer['number']}, dated {aaer['date']}: {aaer['url']}"),
                         ("Release status", aaer["status"]), ("Status of this example", "UNREVIEWED draft")]))
        if adj:
            b += [("p", a["plain_summary"])]
        b.append(("h3", "1. What the model would see (exact model-visible input)"))
        for k in PROMPT_ORDER[ex.task]:
            b.append(("field", (k, ex.inputs[k])))
        b.append(("p", "The model receives these fields inside the paper's fixed prompt template; the complete rendered prompt is in Appendix A."))
        if adj:
            b += [("h4", "What the input does and does not contain (assistant)"), ("ul", ["CONTAINS: " + x for x in a["input_shows"]] + ["MISSING: " + x for x in a["input_lacks"]])]
        b.append(("h3", "2. Evidence"))
        b += _evidence_blocks(ds, ex, view, local_prefix, a)
        if adj:
            b.append(("h3", "3. Proposed answer (UNREVIEWED draft by the assistant)"))
            b.append(("kv", [("Proposed answer", str(ex.proposed_label).lower() if isinstance(ex.proposed_label, bool) else str(ex.proposed_label)),
                             ("Proposed explanation", ex.proposed_explanation or "")]))
            n0 = ex.extra.get("drafting_notes", {})
            b += [("h3", "4. Known ambiguity"), ("ul", n0.get("ambiguities", []) + a["extra_ambiguities"] + ([f"Alternative Task 3 categories noted by the drafter: {', '.join(n0['alternatives'])}"] if n0.get("alternatives") else []))]
            b.append(("h3", "5. Assistant's preliminary view of the three questions (NOT a review)"))
            b.append(("table", {"header": ["Question", "Preliminary", "Why"],
                                "rows": [["A. Proposed answer supported by the full annotation evidence?", a["A"]["prelim"], a["A"]["why"]],
                                         ["B. Needed evidence available in the model-visible input?", a["B"]["prelim"], a["B"]["why"]],
                                         ["C. Belongs in this benchmark task? (core / boundary / out_of_scope / unclear)", a["C"]["prelim"], a["C"]["why"]]]}))
            for sec in a["sections"]:
                b.append(("h4", sec["title"]))
                b += [("p", p) for p in sec["paras"]]
                if "table" in sec:
                    b.append(("table", sec["table"]))
                if sec.get("note"):
                    b.append(("p", sec["note"]))
            if a["located"]:
                b.append(("h4", "Additional evidence located in documents already in v0 (NOT part of the example's evidence; shown for adjudication)"))
                for lq in a["located"]:
                    loc = location(ds, lq["source_id"], lq["char_start"], lq["char_end"], local_prefix, lq["quote"])
                    b.append(("quote", {"label": "additional evidence located", "meta": [("Why it matters", lq["why"]), ("Document", _doc_label(ds, lq["source_id"])),
                                                                                       ("Where in the document", loc["where"]), ("How to find it", loc["search"]), ("Local reference", loc["local"])],
                                        "text": lq["quote"]}))
            b += [("h3", "6. What you must decide"), ("ul", a["must_decide"])]
            b += _fields_adj()
        else:
            b += [("h3", "3. What you must decide"), ("ul", ["What is your own answer to the task, using only the model-visible input (then check the evidence)?",
                                                           "Could a careful reader reach an answer from the input alone, or does the answer depend on evidence outside it?",
                                                           "Does this example belong in this task as the task is defined above?"])]
            b += _fields_blind(ex.task)
    b.append(("h2", "Appendix A — complete rendered prompt for each example (what the model would be sent)"))
    for ex in exs:
        b += [("h4", ex.example_id), ("code", render_prompt(ex.task, ex.inputs))]
    b.append(("h2", "Appendix B — source documents"))
    rows = []
    for s in ds.sources.values():
        if s.media_type == "application/json":
            continue
        rows.append([s.source_id, _doc_label(ds, s.source_id), s.url or "", s.sha256[:16], f"{local_prefix}/{s.raw_path}"])
    b.append(("table", {"header": ["source_id", "document", "URL", "sha256 (first 16)", "local file (original bytes)"], "rows": rows}))
    return b


# ------------------------------------------------------------------------------------------ renderers
def render_md(blocks: list[Block]) -> str:
    out: list[str] = []
    for t, p in blocks:
        if t in ("h1", "h2", "h3", "h4"):
            out.append("#" * int(t[1]) + " " + p + "\n")
        elif t == "p":
            out.append(p + "\n")
        elif t == "callout":
            out.append("> **" + p + "**\n")
        elif t == "ul":
            out.append("\n".join(f"- {x}" for x in p) + "\n")
        elif t == "kv":
            out.append("\n".join(f"- **{k}:** {v}" for k, v in p) + "\n")
        elif t == "field":
            k, v = p
            body = json.dumps(v, indent=2, ensure_ascii=False) if not isinstance(v, str) else v
            out.append(f"**{k}**\n\n```text\n{body}\n```\n")
        elif t == "code":
            out.append(f"```text\n{p}\n```\n")
        elif t == "table":
            out.append("| " + " | ".join(p["header"]) + " |\n|" + "---|" * len(p["header"]) + "\n" + "\n".join("| " + " | ".join(str(c).replace("|", "\\|").replace("\n", " ") for c in r) + " |" for r in p["rows"]) + "\n")
        elif t == "quote":
            out.append(f"**[{p['label']}]**\n\n" + "\n".join(f"- {k}: {v}" for k, v in p["meta"]) + "\n\n" + "\n".join("> " + ln for ln in p["text"].split("\n")) + "\n")
    return "\n".join(out)


CSS = """body{font:16px/1.5 -apple-system,Segoe UI,Helvetica,Arial,sans-serif;max-width:60rem;margin:0 auto;padding:1rem 16px 4rem;color:#1b1f24;background:#fff}
h1{font-size:1.6rem}h2{margin-top:2.2rem;border-bottom:2px solid #d0d7de;padding-bottom:.2rem}h3{margin-top:1.4rem}h4{margin:1.1rem 0 .3rem}
.callout{background:#fff4ce;border-left:4px solid #bf8700;padding:.6rem .9rem;margin:.8rem 0;font-weight:600}
blockquote{margin:.4rem 0 1rem;padding:.6rem .9rem;background:#f6f8fa;border-left:4px solid #8c959f;white-space:pre-wrap}
.meta{font-size:.85rem;color:#57606a;margin:.2rem 0 .3rem;padding-left:1rem}.meta li{margin:.1rem 0;word-break:break-word}
pre{background:#f6f8fa;padding:.7rem;overflow-x:auto;white-space:pre-wrap;border:1px solid #d0d7de;border-radius:6px}
table{border-collapse:collapse;width:100%;margin:.6rem 0;font-size:.92rem}th,td{border:1px solid #d0d7de;padding:.35rem .5rem;text-align:left;vertical-align:top}th{background:#f6f8fa}
.label{font-size:.75rem;text-transform:uppercase;letter-spacing:.04em;color:#8250df;font-weight:700}
@media (prefers-color-scheme:dark){body{background:#0d1117;color:#e6edf3}blockquote,pre,th{background:#161b22}th,td,pre{border-color:#30363d}.meta{color:#9da7b3}.callout{background:#3b2f00}}
@media print{.callout{border:1px solid #bf8700}}"""


def render_html(blocks: list[Block], title: str) -> str:
    e = html.escape
    out = [f"<!doctype html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>{e(title)}</title><style>{CSS}</style></head><body>"]
    for t, p in blocks:
        if t in ("h1", "h2", "h3", "h4"):
            out.append(f"<{t}>{e(p)}</{t}>")
        elif t == "p":
            out.append(f"<p>{e(p)}</p>")
        elif t == "callout":
            out.append(f"<div class='callout'>{e(p)}</div>")
        elif t == "ul":
            out.append("<ul>" + "".join(f"<li>{e(x)}</li>" for x in p) + "</ul>")
        elif t == "kv":
            out.append("<ul>" + "".join(f"<li><b>{e(k)}:</b> {e(str(v))}</li>" for k, v in p) + "</ul>")
        elif t == "field":
            k, v = p
            body = json.dumps(v, indent=2, ensure_ascii=False) if not isinstance(v, str) else v
            out.append(f"<p><b>{e(k)}</b></p><pre>{e(body)}</pre>")
        elif t == "code":
            out.append(f"<details><summary>show full prompt</summary><pre>{e(p)}</pre></details>")
        elif t == "table":
            out.append("<table><tr>" + "".join(f"<th>{e(h)}</th>" for h in p["header"]) + "</tr>" + "".join("<tr>" + "".join(f"<td>{e(str(c))}</td>" for c in r) + "</tr>" for r in p["rows"]) + "</table>")
        elif t == "quote":
            out.append(f"<div class='label'>{e(p['label'])}</div><ul class='meta'>" + "".join(f"<li><b>{e(k)}:</b> {e(str(v))}</li>" for k, v in p["meta"]) + f"</ul><blockquote>{e(p['text'])}</blockquote>")
    out.append("</body></html>")
    return "\n".join(out)


# ------------------------------------------------------------------------------------------ sheets + writer
def _prelim_text(a: dict) -> str:
    return f"A={a['A']['prelim']}; B={a['B']['prelim']}; C={a['C']['prelim']} (assistant's preliminary view, NOT a review)"


def write_review_v1(ds: Dataset, audit_path: Path | str, out_dir: Path | str, local_prefix: str = "data/recon/v0") -> dict[str, Path]:
    audit = json.loads(Path(audit_path).read_text(encoding="utf-8"))
    missing = [e for e in ds.examples if e not in audit["examples"]]
    if missing:
        raise ValueError(f"audit notes missing for examples: {missing}")
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    paths: dict[str, Path] = {}
    for view in ("blind", "adjudication"):
        blocks = build_packet(ds, audit, view, local_prefix)
        title = f"Review packet — {view} view ({audit.get('dataset_label', 'v0')}, UNREVIEWED)"
        p_md, p_html = out / f"REVIEW_PACKET_{view}.md", out / f"REVIEW_PACKET_{view}.html"
        atomic_write_text(p_md, render_md(blocks))
        atomic_write_text(p_html, render_html(blocks, title))
        paths[f"{view}_md"], paths[f"{view}_html"] = p_md, p_html
    order = [e.example_id for c in ds.cases for t in ("task1", "task2", "task3") for e in ds.examples.values() if e.case_id == c and e.task == t]
    for view, cols in (("blind", BLIND_COLUMNS), ("adjudication", ADJ_COLUMNS)):
        path = out / f"review_sheet_{view}.csv"
        with open(path, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=cols)
            w.writeheader()
            for eid in order:
                ex, a = ds.examples[eid], audit["examples"][eid]
                row = {c: "" for c in cols}
                row.update(sheet_type="blind_first_pass" if view == "blind" else "adjudication", example_id=eid, task=ex.task, case_id=ex.case_id,
                           issuer=ds.cases[ex.case_id].issuer_name, model_visible_input_json=json.dumps(ex.inputs, ensure_ascii=False))
                if view == "adjudication":
                    n0 = ex.extra.get("drafting_notes", {})
                    row.update(proposed_label=str(ex.proposed_label).lower() if isinstance(ex.proposed_label, bool) else ex.proposed_label,
                               proposed_explanation=ex.proposed_explanation or "", assistant_preliminary_view=_prelim_text(a),
                               known_ambiguities=" | ".join(n0.get("ambiguities", []) + a["extra_ambiguities"]))
                w.writerow(row)
        paths[f"{view}_csv"] = path
    return paths
