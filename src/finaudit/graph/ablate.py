"""Graph ablations for the experiments: take edges away, or rewire them at random, and see if the agents notice.

`shuffled(g, seed)`    keeps every node and every edge TYPE, and keeps the degree of every node (each source node keeps its
                       number of out-edges and each target its number of in-edges), but re-pairs sources and targets at
                       random inside each shuffled relation. If agents do as well on this graph as on the real one, the
                       real edges are not what helps them.
`without(g, rels)`     the same graph with all edges of the named relations removed (e.g. no same_number).

Both return a new graph; the input is not changed. Only edges between content (paragraph / row / hub) nodes are shuffled:
structure edges (contains, next) stay, so a section is still a section.
"""
from __future__ import annotations

import random

from .build import DocGraph

SHUFFLE_RELS = ("same_number", "mentions", "about", "refers_to")


def _copy_nodes(g: DocGraph) -> DocGraph:
    out = DocGraph(g.source_id)
    for n in g.nodes.values():
        out.add(n.id, n.type, n.text, **n.data)
    return out


def without(g: DocGraph, rels: tuple[str, ...]) -> DocGraph:
    out = _copy_nodes(g)
    for a, r, b in g.edges:
        if r not in rels:
            out.link(a, r, b)
    return out


def shuffled(g: DocGraph, seed: int = 0, rels: tuple[str, ...] = SHUFFLE_RELS) -> DocGraph:
    rng = random.Random(seed)
    out = _copy_nodes(g)
    for rel in {r for _, r, _ in g.edges}:
        es = [(a, b) for a, r, b in g.edges if r == rel]
        if rel in rels and len(es) > 1:
            srcs, dsts = [a for a, _ in es], [b for _, b in es]
            for _ in range(50):  # re-draw until no self loop or repeated pair (almost always the first try)
                rng.shuffle(dsts)
                pairs = list(zip(srcs, dsts))
                if len(set(pairs)) == len(pairs) and all(a != b for a, b in pairs):
                    es = pairs
                    break
            else:
                es = list(zip(srcs, dsts))
        for a, b in es:
            out.link(a, rel, b)
    return out
