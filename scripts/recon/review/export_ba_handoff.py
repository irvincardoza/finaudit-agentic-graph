"""Export a complete, self-contained Business Analyst (BA) annotation handoff bundle.

Generates plain-language HTML + Markdown packets and v1-compatible CSV review sheets
for:
  1. Batch 1 (`dev50`, 51 items): full adjudication packet/CSV + 20-item stratified
     blind calibration & inter-annotator agreement (Cohen's kappa) subset.
  2. Batch 2 (`batch_02` disjoint from `dev50`, 68 Task 3 test items): split into two
     34-item adjudication batches + an 18-item stratified blind kappa subset.
  3. Batch 3 (`new_case_sourcing`): issuer-exclusion list (dev50 issuers/CIKs that
     must never enter the test split), uncollected candidate leads from the repo
     inventory, and a blank intake template CSV for new SEC cases.

HARD RULES (AGENTS.md):
  - Never fabricates labels, quotes, or review decisions.
  - Every reviewer column in every generated CSV is strictly blank.
  - Blind packets/CSVs never reveal proposed labels, proposed explanations, drafting
    notes, control tags, or automated audit hints.
  - Adjudication CSVs use the exact v1 column names ingested by `afb review-import`.
"""
from __future__ import annotations

import argparse
import csv
import html
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "src"))

from finaudit.recon.audit.checks import audit_dataset  # noqa: E402
from finaudit.recon.datasets.review_packet import (  # noqa: E402
    CSS,
    PROMPT_ORDER,
    TASK_SHORT,
    _doc_label,
    location,
    visibility,
)
from finaudit.recon.datasets.store import Dataset, load_dataset  # noqa: E402
from finaudit.recon.models.prompts import render_prompt  # noqa: E402
from finaudit.recon.util import atomic_write_text  # noqa: E402

# Curated 20-item stratified blind subset for dev50:
# - First 5 items are the live calibration set (covering T1, T2 pos/ctrl, T3 overlap traps).
# - Next 15 items are independent blind double-annotation items for Cohen's kappa.
DEV50_CALIBRATION_5 = [
    "ex_case_sncr_aaer4302_t1",
    "ex_case_rol_aaer4294_t2",
    "ex_case_sncr_aaer4302_t2_ctrl",
    "ex_case_rol_aaer4294_t3",
    "ex_case_khc_aaer4248_t3",
]

DEV50_BLIND_EXTRA_15 = [
    # Remaining 3 Task 1 items (all 4 T1 covered)
    "ex_case_khc_aaer4248_t1",
    "ex_case_mat_aaer4355_t1",
    "ex_case_mat_aaer4355_t1_ctrl",
    # 4 more Task 2 items (6 total: 3 pos, 3 matched controls)
    "ex_case_khc_aaer4248_t2",
    "ex_case_mat_aaer4355_t2",
    "ex_case_khc_aaer4248_x_t2_ctrl_us_fy2021",
    "ex_case_cmp_aaer4340_x_t2_ctrl_cap_fy2020",
    # 8 more Task 3 items (10 total: 2 per category x 5 categories)
    "ex_case_sncr_aaer4302_t3",
    "ex_case_tupperwa_aaer4343_t3",
    "ex_case_borgwarn_aaer4164_t3",
    "ex_case_mat_aaer4355_t3",
    "ex_case_interfac_aaer4175_t3",
    "ex_case_fifththi_aaer3514_t3",
    "ex_case_cmp_aaer4340_t3",
    "ex_case_newellbr_aaer4469_t3",
]

# Read-only informational columns + exact v1 reviewer columns accepted by `afb review-import`.
# Notice: blind columns NEVER contain proposed_label, proposed_explanation, control_type, or automated_flags.
BA_BLIND_COLUMNS = [
    "sheet_type",
    "item_no",
    "calibration_group",
    "example_id",
    "task",
    "case_id",
    "issuer",
    "evidence_ids_in_packet",
    "sec_urls",
    "model_visible_input_json",
    # --- Annotator fills below (blind: no AI proposal shown) ---
    "input_evidence_sufficient",
    "task_fit",
    "reviewer_label",
    "reviewer_explanation",
    "supporting_evidence_ids",
    "reviewer_background",
    "reviewer_comment",
    "reviewer_name",
    "reviewed_at",
]

BA_ADJ_COLUMNS = [
    "sheet_type",
    "item_no",
    "example_id",
    "task",
    "case_id",
    "issuer",
    "control_type",
    "automated_flags",
    "evidence_ids_in_packet",
    "sec_urls",
    "model_visible_input_json",
    "proposed_label",
    "proposed_explanation",
    "known_ambiguities",
    # --- Reviewer fills below (ingested directly by `afb review-import`) ---
    "annotation_supported",
    "task_fit",
    "input_evidence_sufficient",
    "reviewer_label",
    "reviewer_explanation",
    "supporting_evidence_ids",
    "reviewer_decision",
    "reviewer_background",
    "reviewer_comment",
    "reviewer_name",
    "reviewed_at",
]

TASK3_DEFS_PLAIN = [
    ("REVENUE_TIMING", "Premature, delayed, or fictitious revenue recognition (e.g., channel stuffing, bill-and-hold, side agreements, booking unearned licence/hosting revenue upfront)."),
    ("ACCOUNTING_ESTIMATE", "Unsupported, biased, or erroneous subjective accounting estimates (e.g., bad-debt/loan-loss allowances, inventory/asset valuation, impairment assumptions, tax valuation allowances) without a target-driven smoothing pattern."),
    ("EARNINGS_SMOOTHING", "Inter-period earnings management using cookie-jar reserves, unsupported quarter-end manual adjustments, or timing shifts explicitly tied to hitting consensus EPS or internal earnings targets."),
    ("EXPENSE_DEFERRAL", "Improperly capitalizing operating costs, failing to accrue/record known liabilities or losses, delaying required impairment recognition, or prematurely recognizing supplier rebates/cost reductions to understate expenses."),
    ("NARRATIVE_DISTORTION", "False, selective, or misleading qualitative/non-GAAP disclosures (e.g., falsified operational metrics, misleading cost-savings or production claims) where NO specific booked accounting entry is the dominant mechanism."),
]

EXTRA_CSS = CSS + """
.badge{display:inline-block;padding:.15rem .45rem;border-radius:4px;font-size:.78rem;font-weight:700;margin-right:.35rem;vertical-align:middle}
.badge-warn{background:#fff4ce;color:#7a5200;border:1px solid #d4a72c}
.badge-info{background:#ddf4ff;color:#0550ae;border:1px solid #54aeff}
.badge-blind{background:#fbefff;color:#6639ba;border:1px solid #c297ff}
.badge-cal{background:#dafbe1;color:#116329;border:1px solid #4ac26b}
.toc{background:#f6f8fa;border:1px solid #d0d7de;border-radius:6px;padding:.8rem 1rem;margin:1rem 0;max-height:22rem;overflow-y:auto}
.toc ol{margin:.4rem 0 0;padding-left:1.3rem}
.toc li{margin:.15rem 0;font-size:.9rem}
.card{border:1px solid #d0d7de;border-radius:8px;padding:1rem 1.2rem;margin:1.5rem 0}
a{color:#0969da}
@media (prefers-color-scheme:dark){.toc,.card{background:#161b22;border-color:#30363d}a{color:#58a6ff}.badge-warn{background:#3b2f00;color:#f0c05a}.badge-info{background:#0c2d6b;color:#79c0ff}.badge-blind{background:#271052;color:#d2a8ff}.badge-cal{background:#0f2e1a;color:#56d364}}
"""


def _example_sec_urls(ds: Dataset, ex) -> list[str]:
    urls: list[str] = []
    seen: set[str] = set()
    case = ds.cases.get(ex.case_id)
    aaer_url = ((case.extra or {}).get("aaer") or {}).get("url") if case else None
    if aaer_url and aaer_url not in seen:
        seen.add(aaer_url)
        urls.append(aaer_url)
    for eid in ex.evidence_ids:
        ev = ds.evidence.get(eid)
        if not ev:
            continue
        src = ds.sources.get(ev.source_id)
        if src and src.url and src.url not in seen:
            seen.add(src.url)
            urls.append(src.url)
    return urls


def _ambiguity_text(ex) -> str:
    n0 = (ex.extra or {}).get("drafting_notes") or {}
    parts = list(n0.get("ambiguities") or [])
    if n0.get("alternatives"):
        parts.append("Drafter noted alternatives: " + ", ".join(n0["alternatives"]))
    if n0.get("is_summary"):
        parts.append("Input is a summary (original excerpt kept as evidence)")
    return " | ".join(parts)


def _format_label(val: Any) -> str:
    if val is None:
        return ""
    if isinstance(val, bool):
        return str(val).lower()
    return str(val)


def _render_packet(
    ds: Dataset,
    example_ids: list[str],
    checks_map: dict[str, list[dict[str, Any]]],
    view: str,
    title: str,
    subtitle: str,
    local_prefix: str,
    calibration_ids: set[str] | None = None,
) -> tuple[str, str]:
    """Render standalone HTML and Markdown packets for any list of examples."""
    assert view in ("blind", "adjudication")
    adj = view == "adjudication"
    cal = calibration_ids or set()
    e = html.escape

    md: list[str] = [
        f"# {title}",
        "",
        f"> **UNREVIEWED.** {subtitle} All AI-proposed drafts are unreviewed and may be wrong. A human reviewer's independent decision is required for every example.",
        "",
        "## Quick Task Reference",
        "",
        "- **Task 1 (`attribution_correct`: `true`/`false`)**: Under Reading R2, does management's stated driver of the period-over-period change still hold once the restated figures and SEC order are known? (Right driver, wrong amount = `true` + `task_fit=boundary`.)",
        "- **Task 2 (`is_misleading`: `true`/`false`)**: Model sees the **passage ONLY**. Label comes from the SEC record (and matched controls are `false`). Crucially, mark Question B (`input_evidence_sufficient`) = `yes` if a careful analyst could flag the issue from the passage alone, or `no` if external SEC/restatement knowledge is required.",
        "- **Task 3 (`fraud_category`: exact 5 labels)**: Choose the **dominant mechanism** based on the SEC findings and largest stated financial impact:",
    ]
    for code, desc in TASK3_DEFS_PLAIN:
        md.append(f"  - `{code}`: {desc}")
    md += [
        "",
        "## Index",
        "",
    ]

    html_parts: list[str] = [
        f"<!doctype html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
        f"<title>{e(title)}</title><style>{EXTRA_CSS}</style></head><body>",
        f"<h1>{e(title)}</h1>",
        f"<div class='callout'>UNREVIEWED. {e(subtitle)} Nothing in this packet is approved. "
        + (
            "This BLIND view intentionally hides all AI-proposed labels, explanations, control tags, and audit hints so your judgment is 100% independent."
            if not adj
            else "Check each quote against the original SEC filing/order URL (especially table headers, units, and periods). Never accept a draft without verifying the source."
        )
        + "</div>",
        "<h2>Quick Task Reference</h2><ul>"
        "<li><b>Task 1 (<code>attribution_correct</code>: <code>true</code> / <code>false</code>):</b> Does management's stated driver of the performance change still hold after restatement/SEC findings (Reading R2)? Right driver + wrong amount &rarr; <code>true</code> with <code>task_fit=boundary</code>.</li>"
        "<li><b>Task 2 (<code>is_misleading</code>: <code>true</code> / <code>false</code>):</b> Model sees the <b>passage ONLY</b>. Gold label comes from the SEC record (matched controls = <code>false</code>). Always answer Question B (<code>input_evidence_sufficient</code>) honestly: <code>yes</code> only if the passage itself reveals the problem; <code>no</code> if external facts are needed.</li>"
        "<li><b>Task 3 (<code>fraud_category</code>):</b> Exactly five labels (pick the dominant mechanism by largest financial impact):<ul>"
        + "".join(f"<li><code>{e(c)}</code>: {e(d)}</li>" for c, d in TASK3_DEFS_PLAIN)
        + "</ul></li></ul>",
    ]

    # Table of Contents
    toc_li: list[str] = []
    for idx, eid in enumerate(example_ids, 1):
        ex = ds.examples[eid]
        issuer = ds.cases[ex.case_id].issuer_name
        cal_tag = " [LIVE CALIBRATION]" if (not adj and eid in cal) else ""
        md.append(f"{idx}. [{eid}](#{eid}) — **{issuer}** ({TASK_SHORT[ex.task]}){cal_tag}")
        badge = "<span class='badge badge-cal'>LIVE CALIBRATION</span>" if (not adj and eid in cal) else ""
        if adj:
            n_warn = sum(1 for f in checks_map.get(eid, []) if f["severity"] in ("error", "warning"))
            if n_warn:
                badge += f"<span class='badge badge-warn'>{n_warn} audit flag(s)</span>"
        toc_li.append(f"<li>{badge}<a href='#{e(eid)}'><code>{e(eid)}</code></a> — <b>{e(issuer)}</b> ({e(TASK_SHORT[ex.task])})</li>")
    html_parts.append("<div class='toc'><b>Contents (" + str(len(example_ids)) + " items)</b><ol>" + "".join(toc_li) + "</ol></div>")
    md.append("")

    for idx, eid in enumerate(example_ids, 1):
        ex = ds.examples[eid]
        case = ds.cases[ex.case_id]
        aaer = (case.extra or {}).get("aaer") or {}
        aaer_num = aaer.get("number", "n/a")
        aaer_date = aaer.get("date", "n/a")
        aaer_url = aaer.get("url", "")
        aaer_status = aaer.get("status", "SEC enforcement action")

        cal_banner = " [LIVE CALIBRATION ITEM]" if (not adj and eid in cal) else ""
        md += [
            "---",
            f"## <a id='{eid}'></a>Item {idx} of {len(example_ids)} — {case.issuer_name}: {TASK_SHORT[ex.task]}{cal_banner}",
            "",
            f"- **Example ID:** `{eid}`",
            f"- **Case / Issuer:** {case.issuer_name} (CIK `{case.cik or 'n/a'}`)",
            f"- **SEC Release:** {aaer_num} ({aaer_date}) — {aaer_url}",
            f"- **Release Status:** {aaer_status}",
        ]
        if adj and (ex.extra or {}).get("control"):
            md.append(f"- **Draft Control Type:** `{ex.extra['control']}` (verify control condition holds in the SEC filing!)")

        h_badges = ""
        if not adj:
            h_badges += "<span class='badge badge-blind'>BLIND PASS</span>"
            if eid in cal:
                h_badges += "<span class='badge badge-cal'>LIVE CALIBRATION</span>"
        elif (ex.extra or {}).get("control"):
            h_badges += f"<span class='badge badge-info'>DRAFT CONTROL: {e(str(ex.extra['control']))}</span>"

        html_parts.append(f"<div class='card' id='{e(eid)}'>")
        html_parts.append(f"<h2>{h_badges}Item {idx} of {len(example_ids)} — {e(case.issuer_name)}: {e(TASK_SHORT[ex.task])}</h2>")
        aaer_link = f"<a href='{e(aaer_url)}' target='_blank' rel='noopener'>{e(aaer_url)}</a>" if aaer_url else "n/a"
        html_parts.append(
            "<ul>"
            f"<li><b>Example ID:</b> <code>{e(eid)}</code></li>"
            f"<li><b>Issuer / CIK:</b> {e(case.issuer_name)} (CIK <code>{e(case.cik or 'n/a')}</code>)</li>"
            f"<li><b>SEC Release:</b> {e(str(aaer_num))} ({e(str(aaer_date))}) — {aaer_link}</li>"
            f"<li><b>Release Status:</b> {e(str(aaer_status))}</li>"
            "</ul>"
        )

        # 1. Exact model-visible input
        md += ["", "### 1. Model-Visible Input (exact text/JSON the model receives)", ""]
        html_parts.append("<h3>1. Model-Visible Input (exact text/JSON the model receives)</h3>")
        for k in PROMPT_ORDER[ex.task]:
            v = ex.inputs[k]
            body = json.dumps(v, indent=2, ensure_ascii=False) if not isinstance(v, str) else v
            md += [f"**{k}**", "", "```text", body, "```", ""]
            html_parts.append(f"<p><b>{e(k)}</b></p><pre>{e(body)}</pre>")

        # 2. Evidence (split into visible/partial vs hidden)
        vis_map = {evid: visibility(ex, ds.evidence[evid]) for evid in ex.evidence_ids if evid in ds.evidence}
        vis_evs = [ds.evidence[evid] for evid in ex.evidence_ids if evid in ds.evidence and vis_map[evid] != "hidden"]
        hid_evs = [ds.evidence[evid] for evid in ex.evidence_ids if evid in ds.evidence and vis_map[evid] == "hidden"]

        md += ["### 2. Source Evidence (verify quotes & table headers in original SEC URL)", ""]
        html_parts.append("<h3>2. Source Evidence (verify quotes &amp; table headers in original SEC URL)</h3>")

        def emit_ev_group(heading: str, ev_list: list, label_fn) -> None:
            md.append(f"#### {heading}")
            md.append("")
            html_parts.append(f"<h4>{e(heading)}</h4>")
            if not ev_list:
                md.append("_None._\n")
                html_parts.append("<p><i>None.</i></p>")
                return
            for ev in ev_list:
                src = ds.sources[ev.source_id]
                loc = location(ds, ev.source_id, ev.char_start, ev.char_end, local_prefix, ev.quote)
                lbl = label_fn(ev)
                url = src.url or "n/a"
                url_html = f"<a href='{e(url)}' target='_blank' rel='noopener'>{e(url)}</a>" if src.url else "n/a"
                md.extend([
                    f"**[{lbl}]** `Evidence ID: {ev.evidence_id}`",
                    f"- Document: {_doc_label(ds, ev.source_id)}",
                    f"- SEC URL: {url}",
                    f"- Where: {loc['where']}",
                    f"- Find via Ctrl+F: {loc['search']}",
                    f"- Automated quote check: `{ev.quote_status.value}` (confirms substring exists; does NOT prove label!)",
                ])
                if adj and ev.note:
                    md.append(f"- Drafter note: {ev.note}")
                md.extend(["", "\n".join("> " + ln for ln in ev.quote.splitlines()), ""])

                meta_li = [
                    f"<li><b>Evidence ID:</b> <code>{e(ev.evidence_id)}</code></li>",
                    f"<li><b>Document:</b> {e(_doc_label(ds, ev.source_id))}</li>",
                    f"<li><b>SEC URL:</b> {url_html}</li>",
                    f"<li><b>Where:</b> {e(loc['where'])}</li>",
                    f"<li><b>Find via Ctrl+F:</b> {e(loc['search'])}</li>",
                    f"<li><b>Automated quote check:</b> <code>{e(ev.quote_status.value)}</code> (confirms substring exists; does NOT prove label)</li>",
                ]
                if adj and ev.note:
                    meta_li.append(f"<li><b>Drafter note:</b> {e(ev.note)}</li>")
                html_parts.append(
                    f"<div class='label'>{e(lbl)}</div><ul class='meta'>{''.join(meta_li)}</ul><blockquote>{e(ev.quote)}</blockquote>"
                )

        tag_map = {
            "visible": "model-visible source",
            "partial": "source of figures shown to model (quote also contains hidden context/adjustments)",
        }
        emit_ev_group(
            "Model-Visible Source Quotes (the model sees this text/numbers)",
            vis_evs,
            lambda ev: tag_map[vis_map[ev.evidence_id]],
        )
        emit_ev_group(
            "Hidden Annotation / SEC Evidence (model does NOT see these)",
            hid_evs,
            lambda ev: "annotation evidence (hidden from model)"
            if not adj
            else f"gold-supporting evidence (hidden from model; role: {ev.role.value})",
        )

        # 3. Adjudication-only sections (NEVER rendered in blind view!)
        if adj:
            prop_lbl = _format_label(ex.proposed_label)
            prop_exp = ex.proposed_explanation or "(none)"
            amb = _ambiguity_text(ex)
            ex_checks = checks_map.get(eid, [])
            md += [
                "### 3. UNREVIEWED AI Draft Proposal (verify critically — reject or revise if wrong)",
                "",
                f"- **Proposed Label:** `{prop_lbl}`",
                f"- **Proposed Explanation:** {prop_exp}",
                f"- **Known Ambiguities / Drafter Notes:** {amb or 'none'}",
                "",
            ]
            html_parts.append("<h3>3. UNREVIEWED AI Draft Proposal (verify critically &mdash; revise or reject if wrong)</h3>")
            html_parts.append(
                "<ul>"
                f"<li><b>Proposed Label:</b> <code>{e(prop_lbl)}</code></li>"
                f"<li><b>Proposed Explanation:</b> {e(prop_exp)}</li>"
                f"<li><b>Known Ambiguities / Drafter Notes:</b> {e(amb or 'none')}</li>"
                "</ul>"
            )

            md += ["### 4. Automated Audit Flags (deterministic checks — NOT a review)", ""]
            html_parts.append("<h3>4. Automated Audit Flags (deterministic checks &mdash; NOT a review)</h3>")
            if not ex_checks:
                md.append("- No automated warnings flagged.\n")
                html_parts.append("<p><i>No automated warnings flagged.</i></p>")
            else:
                li_h: list[str] = []
                for f in ex_checks:
                    md.append(f"- `{f['severity']}` `{f['code']}`: {f['message']}")
                    cls = "badge-warn" if f["severity"] in ("error", "warning") else "badge-info"
                    li_h.append(
                        f"<li><span class='badge {cls}'>{e(f['severity'].upper())}</span> "
                        f"<code>{e(f['code'])}</code>: {e(f['message'])}</li>"
                    )
                md.append("")
                html_parts.append("<ul>" + "".join(li_h) + "</ul>")

            md += [
                "### 5. What to Fill in `review_sheet_adjudication.csv`",
                "",
                "- **A. `annotation_supported`** (`yes` / `no` / `unclear`): Is the proposed label supported by the full SEC evidence?",
                "- **B. `input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can an analyst reach the answer from the **model-visible input alone**?",
                "- **C. `task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item fit the task definition?",
                "- **`reviewer_decision`**: `approve` (leave `reviewer_label` & `reviewer_explanation` BLANK), `revise` (fill corrected label and/or explanation), `reject`, or `escalate`.",
                "- **`supporting_evidence_ids`**: Comma-separated Evidence ID(s) from Section 2 above.",
                "- **`reviewer_comment`**: Cite rule IDs used (e.g., `T3-R2; secondary_category=ACCOUNTING_ESTIMATE`) and brief note.",
                "",
            ]
            html_parts.append(
                "<h3>5. What to Fill in <code>review_sheet_adjudication.csv</code></h3><ul>"
                "<li><b>A. <code>annotation_supported</code></b> (<code>yes</code> / <code>no</code> / <code>unclear</code>): Is the proposed label supported by the full SEC evidence?</li>"
                "<li><b>B. <code>input_evidence_sufficient</code></b> (<code>yes</code> / <code>no</code> / <code>unclear</code>): Could a careful analyst reach the answer from the <b>model-visible input alone</b>?</li>"
                "<li><b>C. <code>task_fit</code></b> (<code>core</code> / <code>boundary</code> / <code>out_of_scope</code> / <code>unclear</code>): Does this example cleanly fit the task?</li>"
                "<li><b><code>reviewer_decision</code>:</b> <code>approve</code> (leave <code>reviewer_label</code> &amp; <code>reviewer_explanation</code> BLANK), <code>revise</code> (provide corrected label/explanation), <code>reject</code>, or <code>escalate</code>.</li>"
                "<li><b><code>supporting_evidence_ids</code>:</b> Comma-separated Evidence ID(s) from Section 2 above.</li>"
                "<li><b><code>reviewer_comment</code>:</b> Rule IDs applied (e.g., <code>T3-R2; secondary_category=ACCOUNTING_ESTIMATE</code>) + brief reason.</li>"
                "</ul>"
            )
        else:
            md += [
                "### 3. Your Independent Blind Answers (fill in `review_sheet_blind_kappa_subset.csv`)",
                "",
                "- **`input_evidence_sufficient`** (`yes` / `no` / `unclear`): Can a careful analyst reach the answer from Section 1 (model-visible input) alone?",
                "- **`task_fit`** (`core` / `boundary` / `out_of_scope` / `unclear`): Does this item cleanly belong in this task?",
                f"- **`reviewer_label`**: Your independent answer ({'true / false' if ex.task != 'task3' else 'one of the 5 exact Task 3 UPPER_SNAKE_CASE categories'}).",
                "- **`reviewer_explanation`**: 1–2 concise sentences naming the mechanism/driver.",
                "- **`supporting_evidence_ids`**: Evidence ID(s) from Section 2 that justify your label.",
                "- **`reviewer_comment`**: Guideline rule ID(s) applied (and any runner-up category).",
                "",
            ]
            html_parts.append(
                "<h3>3. Your Independent Blind Answers (fill in <code>review_sheet_blind_kappa_subset.csv</code>)</h3><ul>"
                "<li><b><code>input_evidence_sufficient</code></b> (<code>yes</code> / <code>no</code> / <code>unclear</code>): Can a careful analyst reach the answer from Section 1 alone?</li>"
                "<li><b><code>task_fit</code></b> (<code>core</code> / <code>boundary</code> / <code>out_of_scope</code> / <code>unclear</code>): Does this item cleanly belong in this task?</li>"
                f"<li><b><code>reviewer_label</code>:</b> Your independent label ({'<code>true</code> or <code>false</code>' if ex.task != 'task3' else 'one of the 5 exact UPPER_SNAKE_CASE Task 3 categories'}).</li>"
                "<li><b><code>reviewer_explanation</code>:</b> 1&ndash;2 concise sentences naming the accounting mechanism / driver.</li>"
                "<li><b><code>supporting_evidence_ids</code>:</b> Comma-separated Evidence ID(s) from Section 2.</li>"
                "<li><b><code>reviewer_comment</code>:</b> Guideline rule ID(s) used + any runner-up category.</li>"
                "</ul>"
            )

        # Collapsible full prompt (safe for blind too — it is strictly the model-visible prompt!)
        prompt_txt = render_prompt(ex.task, ex.inputs)
        html_parts.append(f"<details><summary>Show exact rendered LLM prompt</summary><pre>{e(prompt_txt)}</pre></details>")
        html_parts.append("</div>")

    html_parts.append("</body></html>")
    return "\n".join(md) + "\n", "\n".join(html_parts)


def write_batch_bundle(
    ds: Dataset,
    example_ids: list[str],
    checks_map: dict[str, list[dict[str, Any]]],
    out_dir: Path,
    view: str,
    title: str,
    subtitle: str,
    local_prefix: str,
    calibration_ids: set[str] | None = None,
) -> dict[str, Path]:
    """Write HTML packet, MD packet, and blank CSV sheet for one batch/view."""
    out_dir.mkdir(parents=True, exist_ok=True)
    cal = calibration_ids or set()
    md_text, html_text = _render_packet(ds, example_ids, checks_map, view, title, subtitle, local_prefix, cal)

    stem = "blind_kappa_subset" if view == "blind" else "adjudication"
    p_md = out_dir / f"PACKET_{stem}.md"
    p_html = out_dir / f"PACKET_{stem}.html"
    p_csv = out_dir / f"review_sheet_{stem}.csv"

    atomic_write_text(p_md, md_text)
    atomic_write_text(p_html, html_text)

    cols = BA_BLIND_COLUMNS if view == "blind" else BA_ADJ_COLUMNS
    with open(p_csv, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for idx, eid in enumerate(example_ids, 1):
            ex = ds.examples[eid]
            case = ds.cases[ex.case_id]
            row = {c: "" for c in cols}
            row.update(
                sheet_type="blind_first_pass" if view == "blind" else "adjudication",
                item_no=str(idx),
                example_id=eid,
                task=ex.task,
                case_id=ex.case_id,
                issuer=case.issuer_name,
                evidence_ids_in_packet=", ".join(ex.evidence_ids),
                sec_urls=" | ".join(_example_sec_urls(ds, ex)),
                model_visible_input_json=json.dumps(ex.inputs, ensure_ascii=False),
            )
            if view == "blind":
                row["calibration_group"] = "LIVE_CALIBRATION_5" if eid in cal else "INDEPENDENT_BLIND_KAPPA"
            else:
                flags = sorted({f"audit:{f['code']}" for f in checks_map.get(eid, []) if f["severity"] in ("error", "warning")})
                row.update(
                    control_type=str((ex.extra or {}).get("control") or ""),
                    automated_flags=";".join(flags) if flags else "none",
                    proposed_label=_format_label(ex.proposed_label),
                    proposed_explanation=ex.proposed_explanation or "",
                    known_ambiguities=_ambiguity_text(ex),
                )
            w.writerow(row)
    return {"md": p_md, "html": p_html, "csv": p_csv}


def _select_disjoint_batch02_splits(b02: Dataset, dev: Dataset) -> tuple[list[str], list[str], list[str]]:
    """Return (part1_34, part2_34, blind_kappa_18) strictly disjoint from dev50 (by case_id and CIK)."""
    dev_cases = set(dev.cases.keys())
    dev_ciks = {c.cik for c in dev.cases.values() if c.cik}
    disjoint = [
        ex
        for ex in sorted(b02.examples.values(), key=lambda x: x.example_id)
        if ex.case_id not in dev_cases and (b02.cases[ex.case_id].cik not in dev_ciks)
    ]

    by_cat: dict[str, list[str]] = defaultdict(list)
    for ex in disjoint:
        by_cat[str(ex.proposed_label)].append(ex.example_id)

    # Interleave across categories so Part 1 and Part 2 each have balanced category mixes
    interleaved: list[str] = []
    cats = ["EXPENSE_DEFERRAL", "NARRATIVE_DISTORTION", "ACCOUNTING_ESTIMATE", "REVENUE_TIMING", "EARNINGS_SMOOTHING"]
    max_len = max((len(v) for v in by_cat.values()), default=0)
    for i in range(max_len):
        for c in cats:
            if i < len(by_cat[c]):
                interleaved.append(by_cat[c][i])

    mid = len(interleaved) // 2
    part1 = interleaved[:mid]
    part2 = interleaved[mid:]

    # Stratified ~26% blind kappa subset: all ED (3), 4 ND, 5 AE, 6 RT = 18 items
    quotas = {"EXPENSE_DEFERRAL": 3, "NARRATIVE_DISTORTION": 4, "ACCOUNTING_ESTIMATE": 5, "REVENUE_TIMING": 6, "EARNINGS_SMOOTHING": 3}
    blind_18: list[str] = []
    for c in cats:
        pool = by_cat.get(c, [])
        q = min(quotas[c], len(pool))
        if q == len(pool):
            blind_18.extend(pool)
        elif q > 0:
            step = len(pool) / q
            blind_18.extend(pool[int(i * step)] for i in range(q))
    return part1, part2, blind_18


def _export_sourcing_files(dev: Dataset, b02: Dataset, out_dir: Path, inv_csv: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)

    # 1. Issuer exclusion list (all 39 dev50 issuers/CIKs that MUST stay out of Test!)
    excl_path = out_dir / "dev50_issuer_exclusion_list.csv"
    with open(excl_path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["case_id", "issuer_name", "cik", "aaer_number", "tasks_in_dev50", "rule"])
        w.writeheader()
        for cid, c in sorted(dev.cases.items()):
            tasks = sorted({e.task for e in dev.examples.values() if e.case_id == cid})
            aaer_num = ((c.extra or {}).get("aaer") or {}).get("number", "")
            w.writerow({
                "case_id": cid,
                "issuer_name": c.issuer_name,
                "cik": c.cik or "",
                "aaer_number": aaer_num,
                "tasks_in_dev50": ",".join(tasks),
                "rule": "DEV_ONLY — DO NOT USE THIS ISSUER IN TEST SET",
            })

    # 2. Existing uncollected candidate leads (filtered to exclude anything already in dev50 or batch_02)
    existing_aaers = {
        ((c.extra or {}).get("aaer") or {}).get("number", "").upper()
        for c in list(dev.cases.values()) + list(b02.cases.values())
    }
    existing_ciks = {c.cik for c in list(dev.cases.values()) + list(b02.cases.values()) if c.cik}

    leads_out = out_dir / "existing_uncollected_leads.csv"
    lead_cols = [
        "priority_target",
        "issuer_name",
        "cik",
        "aaer_or_release_id",
        "date",
        "sec_url",
        "source_flags_or_mechanism",
        "suggested_tasks",
        "verification_status",
        "notes",
    ]
    rows_out: list[dict[str, str]] = []
    if inv_csv.is_file():
        with open(inv_csv, newline="", encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                aaers = {a.strip().upper() for a in (r.get("AAER_ID") or "").split(";") if a.strip()}
                cik = (r.get("CIK") or "").strip().lstrip("0")
                cik_pad = (r.get("CIK") or "").strip()
                if (aaers & existing_aaers) or (cik_pad in existing_ciks) or (cik in existing_ciks):
                    continue
                flags = r.get("source_flags_unmapped", "")
                fl_low = flags.lower()
                if any(k in fl_low for k in ("expense", "cogs", "cost of goods", "capitalized", "liabilities", "payables")):
                    prio = "P1_EXPENSE_DEFERRAL_OR_T1_T2"
                elif "reserve" in fl_low:
                    prio = "P1_EARNINGS_SMOOTHING_CHECK"
                else:
                    prio = "P2_T1_T2_OR_T3"
                rows_out.append({
                    "priority_target": prio,
                    "issuer_name": r.get("issuer_name", ""),
                    "cik": cik_pad,
                    "aaer_or_release_id": r.get("AAER_ID", ""),
                    "date": r.get("aaer_dates", ""),
                    "sec_url": r.get("SEC_URL", ""),
                    "source_flags_or_mechanism": flags,
                    "suggested_tasks": r.get("potential_tasks", ""),
                    "verification_status": r.get("verification_status", "unverified_lead"),
                    "notes": (r.get("available_description", "")[:240] + ("..." if len(r.get("available_description", "")) > 240 else "")),
                })

    # Also append verified press-release leads from LEADS_VERIFIED.md not already present
    seen_issuers = {r["issuer_name"].lower() for r in rows_out}
    extra_leads = [
        {
            "priority_target": "P1_T1_T2_AND_ESTIMATE",
            "issuer_name": "Fluor Corporation",
            "cik": "0001124198",
            "aaer_or_release_id": "SEC 2023-170 / Release 34-98292 (verify AAER#)",
            "date": "2023-09-06",
            "sec_url": "https://www.sec.gov/news/press-release/2023-170",
            "source_flags_or_mechanism": "Optimistic estimates on fixed-price projects; omitted known costs; FY2016-FY2018 restated in 2020",
            "suggested_tasks": "task1 (restated), task2 (pair), task3 (ACCOUNTING_ESTIMATE or EXPENSE_DEFERRAL)",
            "verification_status": "press_release_confirmed_order_not_downloaded",
            "notes": "Strong issuer-disjoint candidate for Task 1 + Task 2 pair.",
        },
        {
            "priority_target": "P1_T1_T2_SEGMENT_PAIR",
            "issuer_name": "Archer-Daniels-Midland Company (ADM)",
            "cik": "0000007084",
            "aaer_or_release_id": "2026 SEC settlement (verify exact AAER# & order URL)",
            "date": "2026-01",
            "sec_url": "https://www.sec.gov/edgar/browse/?CIK=0000007084",
            "source_flags_or_mechanism": "Nutrition segment performance inflated FY2021-FY2022 via intersegment transactions; 2023 10-K/A restatement",
            "suggested_tasks": "task1 (segment attribution + restatement bridge), task2 (pair), task3",
            "verification_status": "unverified_lead_find_exact_order",
            "notes": "Verify exact SEC order URL & 10-K/A before drafting.",
        },
    ]
    for el in extra_leads:
        if el["issuer_name"].lower() not in seen_issuers:
            rows_out.append(el)

    with open(leads_out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=lead_cols)
        w.writeheader()
        w.writerows(rows_out)

    # 3. Blank new-case sourcing intake template CSV
    tmpl_path = out_dir / "new_case_sourcing_template.csv"
    tmpl_cols = [
        "lead_id",
        "target_task",
        "target_label_or_control",
        "issuer_name",
        "cik",
        "verified_not_in_dev50",
        "aaer_number",
        "aaer_date",
        "aaer_url",
        "original_filing_form_and_date",
        "original_filing_url",
        "restated_or_control_filing_url",
        "affected_period",
        "key_passage_or_finding_pointer",
        "expected_input_evidence_sufficient",
        "financial_impact_usd",
        "sourcing_notes",
        "sourced_by",
        "sourced_at",
    ]
    with open(tmpl_path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=tmpl_cols)
        w.writeheader()


def _md_inline(s: str) -> str:
    s = html.escape(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\*([^*]+)\*", r"<i>\1</i>", s)
    s = s.replace("&lt;br&gt;", "<br>")
    return s


def _render_simple_md_to_html(md_text: str, title: str) -> str:
    lines = md_text.splitlines()
    out = [
        f"<!doctype html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
        f"<title>{html.escape(title)}</title><style>{EXTRA_CSS}</style></head><body>"
    ]
    i = 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1
            continue
        if ln.strip() == "---":
            out.append("<hr>")
            i += 1
            continue
        if ln.startswith("#"):
            lvl = min(4, len(ln) - len(ln.lstrip("#")))
            out.append(f"<h{lvl}>{_md_inline(ln[lvl:].strip())}</h{lvl}>")
            i += 1
            continue
        if ln.startswith("> "):
            q = []
            while i < len(lines) and lines[i].startswith(">"):
                q.append(_md_inline(lines[i].lstrip(">").strip()))
                i += 1
            out.append(f"<div class='callout'>{'<br>'.join(q)}</div>")
            continue
        if ln.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[i + 1].strip()):
            hdr = [c.strip() for c in ln.strip().strip("|").split("|")]
            i += 2
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            out.append(
                "<table><tr>"
                + "".join(f"<th>{_md_inline(c)}</th>" for c in hdr)
                + "</tr>"
                + "".join("<tr>" + "".join(f"<td>{_md_inline(c)}</td>" for c in r) + "</tr>" for r in rows)
                + "</table>"
            )
            continue
        if re.match(r"^\s*[-*]\s+", ln):
            items = []
            while i < len(lines) and re.match(r"^\s*[-*]\s+", lines[i]):
                items.append(_md_inline(re.sub(r"^\s*[-*]\s+", "", lines[i])))
                i += 1
            out.append("<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>")
            continue
        if re.match(r"^\s*\d+\.\s+", ln):
            items = []
            while i < len(lines) and re.match(r"^\s*\d+\.\s+", lines[i]):
                items.append(_md_inline(re.sub(r"^\s*\d+\.\s+", "", lines[i])))
                i += 1
            out.append("<ol>" + "".join(f"<li>{x}</li>" for x in items) + "</ol>")
            continue
        para = []
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(("#", ">", "|", "---")) and not re.match(r"^\s*([-*]|\d+\.)\s+", lines[i]):
            para.append(_md_inline(lines[i]))
            i += 1
        out.append("<p>" + " ".join(para) + "</p>")
    out.append("</body></html>")
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dev50", default="data/recon/dev50")
    ap.add_argument("--batch02", default="data/recon/batch_02")
    ap.add_argument("--inventory", default="data/recon/curation/candidates/candidate_inventory.csv")
    ap.add_argument("--guide", default="docs/recon/annotation/BA_GUIDE.md")
    ap.add_argument("--out", default="data/recon/review/ba_handoff")
    args = ap.parse_args(argv)

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    guide_src = Path(args.guide)
    if guide_src.is_file():
        guide_md = guide_src.read_text(encoding="utf-8")
        atomic_write_text(out / "00_START_HERE_BA_GUIDE.md", guide_md)
        atomic_write_text(out / "00_START_HERE_BA_GUIDE.html", _render_simple_md_to_html(guide_md, "Business Analyst Annotation Guide"))
    dev = load_dataset(args.dev50)
    b02 = load_dataset(args.batch02)
    if dev.load_errors or b02.load_errors:
        raise RuntimeError(f"dataset load errors: dev={dev.load_errors[:2]} b02={b02.load_errors[:2]}")

    dev_checks = audit_dataset(dev)
    b02_checks = audit_dataset(b02)

    # 1. Batch 1: dev50 (51 items adjudication + 20 items blind calibration/kappa)
    dev_all_order = [
        e.example_id
        for e in sorted(dev.examples.values(), key=lambda x: (x.task, x.example_id))
    ]
    blind_20 = [eid for eid in (DEV50_CALIBRATION_5 + DEV50_BLIND_EXTRA_15) if eid in dev.examples]
    cal_5 = set(DEV50_CALIBRATION_5)

    b1_dir = out / "batch_1_dev50"
    write_batch_bundle(
        dev,
        blind_20,
        dev_checks,
        b1_dir,
        view="blind",
        title="Batch 1 (dev50) — BLIND First-Pass & Calibration Packet (20 items)",
        subtitle="Items 1-5 are for LIVE calibration during the kickoff meeting; Items 6-20 are independent blind items for inter-annotator agreement (Cohen's kappa).",
        local_prefix=args.dev50,
        calibration_ids=cal_5,
    )
    write_batch_bundle(
        dev,
        dev_all_order,
        dev_checks,
        b1_dir,
        view="adjudication",
        title="Batch 1 (dev50) — Full Adjudication Packet (51 items: T1=4, T2=12, T3=35)",
        subtitle="Complete Pass 1 (BLIND) on the 20-item subset FIRST, then adjudicate all 51 dev50 items here.",
        local_prefix=args.dev50,
    )

    # 2. Batch 2: 68 disjoint batch_02 Task 3 test items (Part 1 = 34, Part 2 = 34, Blind kappa = 18)
    part1, part2, blind_18 = _select_disjoint_batch02_splits(b02, dev)
    write_batch_bundle(
        b02,
        blind_18,
        b02_checks,
        out / "batch_2_test_t3_blind_kappa",
        view="blind",
        title="Batch 2 (Test Pool Task 3) — BLIND Inter-Annotator Agreement Packet (18 items)",
        subtitle="Stratified ~26% blind subset across the 68 issuer-disjoint Task 3 test items. Complete BEFORE opening Part 1 / Part 2 adjudication packets.",
        local_prefix=args.batch02,
    )
    write_batch_bundle(
        b02,
        part1,
        b02_checks,
        out / "batch_2a_test_t3_part1",
        view="adjudication",
        title=f"Batch 2A (Test Pool Task 3, Part 1) — Adjudication Packet ({len(part1)} items)",
        subtitle="Issuer-disjoint from dev50 (0 overlapping issuers/CIKs). Importable directly into data/recon/batch_02.",
        local_prefix=args.batch02,
    )
    write_batch_bundle(
        b02,
        part2,
        b02_checks,
        out / "batch_2b_test_t3_part2",
        view="adjudication",
        title=f"Batch 2B (Test Pool Task 3, Part 2) — Adjudication Packet ({len(part2)} items)",
        subtitle="Issuer-disjoint from dev50 (0 overlapping issuers/CIKs). Importable directly into data/recon/batch_02.",
        local_prefix=args.batch02,
    )

    # 3. Batch 3: New-case sourcing helper files
    _export_sourcing_files(dev, b02, out / "batch_3_new_case_sourcing", Path(args.inventory))

    summary = {
        "batch_1_dev50_total": len(dev_all_order),
        "batch_1_dev50_blind": len(blind_20),
        "batch_2a_test_t3_part1": len(part1),
        "batch_2b_test_t3_part2": len(part2),
        "batch_2_test_t3_blind": len(blind_18),
        "total_existing_items_ready_for_review": len(dev_all_order) + len(part1) + len(part2),
        "total_blind_kappa_items": len(blind_20) + len(blind_18),
    }
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
