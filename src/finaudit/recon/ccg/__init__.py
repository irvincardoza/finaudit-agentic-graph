"""Claim-Check Graph (CCG): a small, explainable graph for Tasks 1 and 2.

Every node is one of a few plain types and every edge is one of a few plain
relations, so a reader can follow the graph from the input text to the answer.
Built by code only (no LLM call); see docs/recon/method/CLAIM_CHECK_GRAPH.md.
"""
from .build import build_task1, build_task2, Graph

__all__ = ["build_task1", "build_task2", "Graph"]
