"""Write docs/recon/reports/DERIVED_FACTS_AUDIT.md and docs/recon/reports/CUE_LEXICON_AUDIT.md (offline, deterministic).
Run: PYTHONPATH=src uv run --no-sync python scripts/recon/make_facts_audit.py"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from finaudit.recon.datasets.store import load_dataset  # noqa: E402
from finaudit.recon.methods import structured_facts as sf  # noqa: E402
from finaudit.recon.methods.derivation_audit import audit_all  # noqa: E402
from finaudit.recon.models.prompts import TASK3_LABELS, TASK3_TEMPLATE  # noqa: E402

ds = load_dataset(ROOT / "data/recon/v3_draft")
rows = audit_all(ds)
L = ["# Audit of derived arithmetic facts in the structured-facts condition (B)", "",
     "Offline. Scope: every `restated_minus_reported` value B (representation `%s`) derives. Only Task 1 has any; Tasks 2 and 3 derive nothing arithmetic (numbers there are parsed from text, never combined)." % sf.METHOD_VERSION, "",
     "**Rule (enforced in code):** a delta is derived only for the SAME item, SAME period and SAME unit, with the period and unit identifiable from the model-visible input; it is labelled `kind=restatement_adjustment` (restated minus originally reported). "
     "No growth (period-over-period) figure is derived anywhere; items that cannot be aligned get no delta and appear under `delta_omitted`. `pct_of_reported` only when both figures are positive.", "",
     f"**Result: {sum(r['supported'] for r in rows)} of {len(rows)} derived deltas are supported** by the operand/filing/arithmetic checks below. No unsupported or misaligned delta remains in the revised representation.", "",
     "| example | item | period / unit | reported (filing) | restated (filing) | delta | checks passed |", "|---|---|---|---|---|---|---|"]
for r in rows:
    o = r.get("operands", {})
    L.append(f"| {r['example_id'].replace('ex_case_', '')} | {r['item']} | {r['period']} / {r['unit']} | {r['reported']:,} ({o['reported']['doc']}; `{o['reported']['evidence'].split('_', 3)[-1]}`) | {r['restated']:,} ({o['restated']['doc']}; `{o['restated']['evidence'].split('_', 3)[-1]}`) | {r['delta']:+,} | "
             f"{sum(1 for c in r['checks'] if c[1])}/{len(r['checks'])} |")
L += ["", "Checks per delta: reported operand found in its source row at the stated column; restated operand likewise; same row label (measure) on both sides; restated filing is a later, different filing; unit and period explicit; "
      "the filing's own `as previously reported + adjustments = as restated` row reconciles (Synchronoss and Mattel, where the filing prints a bridge); delta recomputed.", "",
      "## Findings in the earlier representation (v1, before any model result existed) and what was changed", "",
      "| # | finding in v1 | fixed in v2 |", "|---|---|---|",
      "| 1 | `change` / `change_percent` did not say what kind of difference it was; next to a management narrative about growth it could be read as growth. All 11 are restatement adjustments (same item and period, different filing versions), none is growth. | every delta carries `kind=restatement_adjustment`; `figures_note` states it is not growth; no growth figure is derived |",
      "| 2 | `change_percent` was computed against negative bases (Mattel net loss -18.27 %, BBSI FY2014 net loss +5.68 %), whose sign is ambiguous. | `pct_of_reported` only when both operands are positive |",
      "| 3 | Text fields `unit` and `source` (BBSI) were treated as figures and produced two spurious `unstated` flags ('not a number present on both sides'). | textual leaves go to `figure_context_as_supplied`; no flag |",
      "| 4 | The 'which sentence mentions which figure' tag took the LAST path segment as the measure name, so for `net_revenues.FY2016` it matched the string `fy2016` rather than the measure (Synchronoss, BBSI). A mis-aligned derivation. | the measure name excludes period segments; matching normalises punctuation (now finds `workers' compensation expense`) |",
      "| 5 | Compatibility (period, unit) was assumed from the key layout, not checked. | a delta is omitted unless period and unit are identifiable and equal on both sides (tests cover both omissions) |",
      "| 6 | The format control (C) also carried the deltas, so C was not format-only. | C keeps paired figures but no deltas, no `kind`, no `unstated`, no cues |", "",
      "## Caveats that remain (not defects of the arithmetic)",
      "- BBSI gross margin and net income deltas are the COMBINED effect of all restatement items on that line (the FY2015 10-K also corrected payroll taxes); they are not attributable to workers' compensation alone. The workers' compensation rows are the line the narrative is about.",
      "- Whether a restated figure should be compared with the original change (R1) or the true driver (R2) is the unresolved Task 1 reading; B only presents the adjustments.",
      "- The assistant, not an independent reviewer, wrote the column positions in `src/finaudit/recon/methods/derivation_audit.py` from the evidence-note headers; the mechanical checks then confirm them.", ""]
(ROOT / "docs/recon/reports/DERIVED_FACTS_AUDIT.md").write_text("\n".join(L))

# ---------------------------------------------------------------- lexicon audit
defs = TASK3_TEMPLATE[TASK3_TEMPLATE.index("(1)"):TASK3_TEMPLATE.index("Task:")].lower()
defwords = set(re.findall(r"[a-z]+", defs))
V1_REMOVED = ["action: fail\\w* to, mislead\\w*, false\\w*, inflat\\w*, overstat\\w*, understat\\w*, misstat\\w*, omit\\w*, conceal\\w*, improperly, without (?:support|basis|documentation)",
              "action (added, neutral): accru\\w*, approv\\w*, direct\\w*, report\\w*, disclos\\w*"]
lexicon = {**sf.LEXICONS["common"], **sf.LEXICONS["task3"]}
L = ["# Cue lexicon audit (representation %s)" % sf.METHOD_VERSION, "",
     f"Lexicon sha256 `{sf.LEXICON_SHA256}`. Cue tags are lexical matches shown with their character spans; they are not predictions.", "",
     "## Provenance",
     "- Written by the coding assistant (an LLM) in sprint 2 as generic financial-reporting vocabulary. **No external resource, no model output, no run result, no gold label** was used.",
     "- It was written AFTER the assistant had seen the draft examples and had read the paper's Task 3 category definitions. That is a risk, not a defence: it is why this audit compares the lexicon with the definitions and removes characterising words.",
     "- Cue types shared by all tasks: `comparison`, `causal`, `hedge_or_forward`, `non_gaap_or_adjusted`, `reporting_period`. Task 3 only: `actor`, `action`, `accounting_object`, `timing`, `purpose`. Type names are neutral descriptions of grammatical role; none is a category name.", "",
     "## Full lexicon (regex alternatives)", ""]
for cue, pats in lexicon.items():
    L.append(f"- **{cue}** ({'Task 3 only' if cue in sf.LEXICONS['task3'] else 'all tasks'}): " + "; ".join(f"`{p}`" for p in pats))
L += ["", "## Check 1: target labels and label paraphrases used as verdicts",
      f"- Label identifiers ({', '.join(TASK3_LABELS)}) and their word forms appear in **no** pattern, no cue-type name and no generated field: " +
      str(not any(lab.lower() in json.dumps(lexicon).lower() or lab.lower().replace('_', ' ') in json.dumps(lexicon).lower() for lab in TASK3_LABELS)) + " (also asserted by `tests/recon/test_structured_facts.py` on every example).",
      "- No cue type or field name expresses a verdict (no field such as 'premature_recognition', 'misleading', 'fraud', 'category'). Cues say only that a listed word occurs at a span.",
      "- **Removed in v2 as characterising words** (they carry the enforcement order's judgement rather than a neutral act): " + "; ".join(V1_REMOVED[:1]) + ". The neutral verbs `accru*, approv*, direct*, report*, disclos*` were added so `action` is not left thin.",
      "- Gold-derived annotations: none. The lexicon and extraction code never read `proposed_label`, `gold_label`, explanations, review notes or hidden evidence (the extractor receives `TaskExample.inputs` only; tested).", "",
      "## Check 2: overlap with the paper's Task 3 category-definition wording (already in every prompt)", ""]
ov = []
for cue, pats in lexicon.items():
    hits = sorted({w for p in pats for w in defwords if re.fullmatch(p, w, re.I)})
    if hits:
        ov.append(f"- `{cue}`: " + ", ".join(hits))
L += ov + ["", "These words occur in the category definitions because the definitions describe accounting practices in ordinary vocabulary; matching them in a case narrative is not a verdict, but a model could treat a tag as a hint toward the definition containing the same word. "
           "Kept (neutral nouns and verbs), disclosed here; the format-control condition C has no cue tags, so any effect of tags is separable from the JSON format.", "",
           "## Check 3: what `unstated` means", ""]
L += ["Each entry begins `Not explicitly stated in this input:` and the facts object carries `unstated_meaning`: *not explicitly stated in the model-visible input above (found by the cue lexicon or figure scan); it does not mean the company left it out of its disclosures and it is not a finding that anything was omitted or misleading.*",
      "Revised v2 wording (v1 had e.g. 'the passage alone gives no corroborating or contradicting data from other filings', which referred to material outside the input and fired on every Task 2 item; it is removed). Flags that can fire:",
      "- Task 1: no figure in the management explanation; whether the named drivers account for the reported-versus-restated differences (fires on every Task 1 item because the input never states it).",
      "- Task 2: comparison wording with fewer than two figures.",
      "- Task 3: no purpose-cue wording matched; no figure.", "",
      "## Per-example cue counts (all 15 examples; sanity view, no labels used)", "", "| example | task | sentences | cue hits by type |", "|---|---|---|---|"]
for ex in sorted(ds.examples.values(), key=lambda e: e.example_id):
    f = sf.extract_facts(ex.task, ex.inputs)
    cnt = {}
    for s in f["sentences"]:
        for k, v in s.get("cues", {}).items():
            cnt[k] = cnt.get(k, 0) + len(v)
    L.append(f"| {ex.example_id.replace('ex_case_', '')} | {ex.task} | {len(f['sentences'])} | {', '.join(f'{k}={v}' for k, v in sorted(cnt.items())) or '-'} |")
L += ["", "## Freeze", f"The representation code (`src/finaudit/recon/methods/structured_facts.py`), lexicon hash and prompt-template hash are recorded in `docs/recon/reports/FREEZE_dev_cmp_v3.json` BEFORE any comparison result exists. Any later change is a new representation version and a new plan ID.", ""]
(ROOT / "docs/recon/reports/CUE_LEXICON_AUDIT.md").write_text("\n".join(L))
print("ok", sum(r["supported"] for r in rows), len(rows))
