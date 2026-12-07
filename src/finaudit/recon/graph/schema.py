"""Typed data model for the Tiered Neuro-Symbolic Audit Graph (TNS-AuditGraph).

Strict three-tier provenance separation (never merged across tiers):
  Tier 1 — ``stated``:     directly quoted verbatim from a versioned source passage (must verify).
  Tier 2 — ``normalized``: deterministic symbolic derivations over stated facts / structured financials
                           (arithmetic deltas, YoY changes, balance ratios, mechanism cues; zero LLM).
  Tier 3 — ``hypothesis``: inferred or implicit connections (challenge / mitigating / mechanism),
                           grounded in stated/normalized IDs, bounded by <= K, and explicitly tagged
                           as unverified inferences that MAY NOT be cited as source facts.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Literal

GRAPH_SCHEMA_VERSION = "tns-audit-graph-v1.0"

ENTITY_TYPES: tuple[str, ...] = (
    "Person",
    "Organization",
    "Subsidiary",
    "Account",
    "Transaction",
    "Amount",
    "Date",
    "ReportingPeriod",
    "Policy",
    "Disclosure",
)

Tier = Literal["stated", "normalized", "hypothesis"]
Polarity = Literal["challenge", "mitigating", "mechanism"]
ConfidenceLevel = Literal["low", "med", "high"]
HypothesisStatus = Literal["open", "supported", "rejected"]


@dataclass
class DocumentNode:
    node_id: str
    source_id: str
    title: str
    kind: str
    text_sha256: str | None = None
    is_augmented: bool = False


@dataclass
class SectionNode:
    node_id: str
    parent_id: str
    heading: str
    char_start: int | None = None
    char_end: int | None = None


@dataclass
class PassageNode:
    node_id: str
    parent_id: str
    source_id: str
    text: str
    label: str = ""
    char_start: int | None = None
    char_end: int | None = None
    is_table: bool = False
    is_augmented: bool = False


@dataclass
class EntityNode:
    entity_id: str
    entity_type: str
    surface: str
    passage_id: str
    quote: str
    char_start: int | None = None
    char_end: int | None = None
    verified: bool = False
    quote_status: str = "unchecked"
    origin: Literal["deterministic", "llm"] = "deterministic"


@dataclass
class StatedRelation:
    rel_id: str
    subj: str
    pred: str
    obj: str
    quote: str
    passage_id: str
    char_start: int | None = None
    char_end: int | None = None
    verified: bool = False
    quote_status: str = "unchecked"
    origin: Literal["deterministic", "llm"] = "deterministic"
    tier: Literal["stated"] = "stated"


@dataclass
class NormalizedRelation:
    rel_id: str
    rule_id: str
    inputs: list[str]
    subj: str
    pred: str
    obj: str
    summary: str
    values: dict[str, Any] = field(default_factory=dict)
    tier: Literal["normalized"] = "normalized"


@dataclass
class HypothesisNode:
    hyp_id: str
    polarity: Polarity
    claim: str
    supporting_ids: list[str]
    rationale: str
    confidence: ConfidenceLevel = "med"
    status: HypothesisStatus = "open"
    rejection_reason: str | None = None
    tier: Literal["hypothesis"] = "hypothesis"


@dataclass
class AuditGraph:
    """Container for a single example's hierarchical, three-tier audit graph."""

    task: str
    schema_version: str = GRAPH_SCHEMA_VERSION
    evidence_augmented: bool = False
    hierarchy_degenerate: bool = False
    documents: list[DocumentNode] = field(default_factory=list)
    sections: list[SectionNode] = field(default_factory=list)
    passages: list[PassageNode] = field(default_factory=list)
    entities: list[EntityNode] = field(default_factory=list)
    stated: list[StatedRelation] = field(default_factory=list)
    normalized: list[NormalizedRelation] = field(default_factory=list)
    hypotheses: list[HypothesisNode] = field(default_factory=list)
    # Audit trail of dropped / rejected LLM proposals (never hidden)
    dropped_unverified_entities: list[dict[str, Any]] = field(default_factory=list)
    dropped_unverified_relations: list[dict[str, Any]] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)

    def passage_by_id(self, pid: str) -> PassageNode | None:
        return next((p for p in self.passages if p.node_id == pid), None)

    def stated_by_id(self) -> dict[str, StatedRelation]:
        return {r.rel_id: r for r in self.stated}

    def normalized_by_id(self) -> dict[str, NormalizedRelation]:
        return {r.rel_id: r for r in self.normalized}

    def hypothesis_by_id(self) -> dict[str, HypothesisNode]:
        return {h.hyp_id: h for h in self.hypotheses}

    def valid_evidence_ids(self) -> dict[str, Tier]:
        """IDs eligible to be cited as factual evidence (Tier 1 verified stated + Tier 2 normalized ONLY)."""
        out: dict[str, Tier] = {}
        for r in self.stated:
            if r.verified:
                out[r.rel_id] = "stated"
        for n in self.normalized:
            out[n.rel_id] = "normalized"
        return out

    def diagnostics(self) -> dict[str, Any]:
        llm_ent = [e for e in self.entities if e.origin == "llm"]
        n_ent_prop = len(llm_ent) + len(self.dropped_unverified_entities)
        llm_rel = [r for r in self.stated if r.origin == "llm"]
        n_rel_prop = len(llm_rel) + len(self.dropped_unverified_relations)
        rejected_h = [h for h in self.hypotheses if h.status == "rejected"]
        return {
            "schema_version": self.schema_version,
            "evidence_augmented": self.evidence_augmented,
            "hierarchy_degenerate": self.hierarchy_degenerate,
            "n_documents": len(self.documents),
            "n_sections": len(self.sections),
            "n_passages": len(self.passages),
            "n_augmented_passages": sum(1 for p in self.passages if p.is_augmented),
            "n_entities_total": len(self.entities),
            "n_entities_llm_verified": len(llm_ent),
            "n_entities_llm_dropped": len(self.dropped_unverified_entities),
            "entity_grounding_rate": (len(llm_ent) / n_ent_prop) if n_ent_prop else None,
            "n_stated_total": len(self.stated),
            "n_stated_llm_verified": len(llm_rel),
            "n_stated_llm_dropped": len(self.dropped_unverified_relations),
            "stated_grounding_rate": (len(llm_rel) / n_rel_prop) if n_rel_prop else None,
            "n_normalized": len(self.normalized),
            "n_hypotheses_total": len(self.hypotheses),
            "n_hypotheses_open": sum(1 for h in self.hypotheses if h.status != "rejected"),
            "n_hypotheses_rejected": len(rejected_h),
            "hypotheses_by_polarity": {
                pol: sum(1 for h in self.hypotheses if h.polarity == pol and h.status != "rejected")
                for pol in ("challenge", "mitigating", "mechanism")
            },
        }

    def render_tiered_context(
        self,
        *,
        include_hierarchy: bool = True,
        include_stated: bool = True,
        include_normalized: bool = True,
        include_hypotheses: bool = True,
    ) -> str:
        """Render the graph into a strictly tier-separated textual block for an LLM step."""
        blocks: list[str] = []
        if include_hierarchy:
            hdr = "DOCUMENT HIERARCHY (degenerate single-passage)" if self.hierarchy_degenerate else "DOCUMENT HIERARCHY"
            lines = [f"[{hdr}]"]
            sec_by_id = {s.node_id: s for s in self.sections}
            for p in self.passages:
                sec = sec_by_id.get(p.parent_id)
                sec_lbl = f" > {sec.heading}" if sec else ""
                aug = " [AUGMENTED CONTEMPORANEOUS FILING CONTEXT]" if p.is_augmented else ""
                kind = "table" if p.is_table else "passage"
                loc = f" chars {p.char_start}-{p.char_end}" if p.char_start is not None else ""
                preview = p.text if len(p.text) <= 220 else p.text[:217] + "..."
                lines.append(f"- {p.node_id} ({kind}{loc}{aug}){sec_lbl}: {p.label or preview}")
            blocks.append("\n".join(lines))

        if include_stated:
            lines = ["[TIER 1: STATED FACTS — verified verbatim quotes from the source; eligible as evidence]"]
            verified_stated = [r for r in self.stated if r.verified]
            if not verified_stated:
                lines.append("(none extracted)")
            for r in verified_stated:
                q = r.quote if len(r.quote) <= 180 else r.quote[:177] + "..."
                lines.append(f'- {r.rel_id} [{r.passage_id}]: ({r.subj}) --{r.pred}--> ({r.obj}) | quote: "{q}"')
            blocks.append("\n".join(lines))

        if include_normalized:
            lines = ["[TIER 2: NORMALIZED DERIVATIONS — deterministic symbolic rules (zero LLM); eligible as evidence]"]
            if not self.normalized:
                lines.append("(none)")
            for n in self.normalized:
                inp = f" from {','.join(n.inputs)}" if n.inputs else ""
                lines.append(f"- {n.rel_id} [rule={n.rule_id}{inp}]: {n.summary}")
            blocks.append("\n".join(lines))

        if include_hypotheses:
            lines = [
                "[TIER 3: HYPOTHESES — UNVERIFIED INFERENCES (NOT SOURCE FACTS; MAY NOT BE CITED IN evidence_used)]"
            ]
            active_h = [h for h in self.hypotheses if h.status != "rejected"]
            if not active_h:
                lines.append("(none)")
            for h in active_h:
                sup = ",".join(h.supporting_ids) if h.supporting_ids else "none"
                lines.append(
                    f"- {h.hyp_id} [HYPOTHESIS | {h.polarity} | conf={h.confidence} | supports={sup}]: "
                    f"{h.claim} — Rationale: {h.rationale}"
                )
            blocks.append("\n".join(lines))

        return "\n\n".join(blocks)

    def to_dict(self) -> dict[str, Any]:
        return {
            "task": self.task,
            "schema_version": self.schema_version,
            "evidence_augmented": self.evidence_augmented,
            "hierarchy_degenerate": self.hierarchy_degenerate,
            "documents": [asdict(d) for d in self.documents],
            "sections": [asdict(s) for s in self.sections],
            "passages": [asdict(p) for p in self.passages],
            "entities": [asdict(e) for e in self.entities],
            "stated": [asdict(r) for r in self.stated],
            "normalized": [asdict(n) for n in self.normalized],
            "hypotheses": [asdict(h) for h in self.hypotheses],
            "dropped_unverified_entities": self.dropped_unverified_entities,
            "dropped_unverified_relations": self.dropped_unverified_relations,
            "notes": self.notes,
            "diagnostics": self.diagnostics(),
        }

    def to_mermaid(self) -> str:
        """Render the graph as a Mermaid flowchart suitable for papers and audit inspection."""
        def esc(s: str, n: int = 56) -> str:
            s = " ".join(s.replace('"', "'").replace("[", "(").replace("]", ")").split())
            return s if len(s) <= n else s[: n - 3] + "..."

        lines = ["flowchart TD"]
        lines.append('  subgraph HIER["Hierarchy (Document > Section > Passage)"]')
        for d in self.documents:
            lines.append(f'    {d.node_id}["{esc(d.title)} ({d.kind})"]')
        for s in self.sections:
            lines.append(f'    {s.node_id}["{esc(s.heading)}"]')
            lines.append(f"    {s.parent_id} --> {s.node_id}")
        for p in self.passages:
            tag = " [E]" if p.is_augmented else ""
            lines.append(f'    {p.node_id}["{p.node_id}{tag}: {esc(p.label or p.text, 40)}"]')
            lines.append(f"    {p.parent_id} --> {p.node_id}")
        lines.append("  end")

        lines.append('  subgraph T1["Tier 1: Stated (Verified Quotes)"]')
        for r in self.stated:
            if r.verified:
                lines.append(f'    {r.rel_id}["{r.rel_id}: {esc(r.subj + " " + r.pred + " " + r.obj)}"]')
                lines.append(f"    {r.passage_id} --> {r.rel_id}")
        lines.append("  end")

        lines.append('  subgraph T2["Tier 2: Normalized (Deterministic Symbolic)"]')
        for n in self.normalized:
            lines.append(f'    {n.rel_id}["{n.rel_id} ({n.rule_id}): {esc(n.summary)}"]')
            for inp in n.inputs:
                if any(r.rel_id == inp for r in self.stated) or any(p.node_id == inp for p in self.passages):
                    lines.append(f"    {inp} --> {n.rel_id}")
        lines.append("  end")

        lines.append('  subgraph T3["Tier 3: Hypotheses (Unverified Inference)"]')
        for h in self.hypotheses:
            if h.status == "rejected":
                continue
            lines.append(f'    {h.hyp_id}["{h.hyp_id} [{h.polarity}]: {esc(h.claim)}"]')
            for sid in h.supporting_ids:
                lines.append(f"    {sid} -.-> {h.hyp_id}")
        lines.append("  end")
        return "\n".join(lines) + "\n"
