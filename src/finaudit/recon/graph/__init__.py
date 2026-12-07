"""Tiered Neuro-Symbolic Audit Graph (TNS-AuditGraph): standalone, reusable package.

Public API for researchers and financial-audit practitioners:
  * ``AuditGraph``, ``GRAPH_SCHEMA_VERSION``, ``ENTITY_TYPES``
  * ``build_deterministic_graph`` — hierarchy + Tier-1 stated figures + Tier-2 symbolic derivations (zero LLM)
  * ``ground_llm_graph`` — verbatim quote grounding + Tier-3 hypothesis structural validation
  * ``extract_contemporaneous_context`` — leakage-guarded contemporaneous original-filing retrieval (E-mode only)
  * ``parse_graph_decision``, ``verify_graph_decision`` — mechanical anti-hypothesis-laundering & grounding verifier
  * ``run_audit_graph`` — C1 (``graph_facts``) / C2 (``graph_hierarchy``) / C3 (``audit_graph``) / E-C3 (``audit_graph_ext``)
  * ``graph_template_hash`` — version hash of the TNS-AuditGraph prompt templates
"""
from .builder import build_deterministic_graph, extract_contemporaneous_context, ground_llm_graph
from .pipeline import run_audit_graph
from .prompts import graph_template_hash
from .schema import (
    ENTITY_TYPES,
    GRAPH_SCHEMA_VERSION,
    AuditGraph,
    DocumentNode,
    EntityNode,
    HypothesisNode,
    NormalizedRelation,
    PassageNode,
    SectionNode,
    StatedRelation,
)
from .verifier import ParsedGraphDecision, parse_graph_decision, verify_graph_decision

__all__ = [
    "AuditGraph",
    "DocumentNode",
    "ENTITY_TYPES",
    "EntityNode",
    "GRAPH_SCHEMA_VERSION",
    "HypothesisNode",
    "NormalizedRelation",
    "ParsedGraphDecision",
    "PassageNode",
    "SectionNode",
    "StatedRelation",
    "build_deterministic_graph",
    "extract_contemporaneous_context",
    "graph_template_hash",
    "ground_llm_graph",
    "parse_graph_decision",
    "run_audit_graph",
    "verify_graph_decision",
]
