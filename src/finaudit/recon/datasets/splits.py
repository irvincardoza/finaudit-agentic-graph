"""Group-aware splits. Cases are linked into a group when they share an issuer (CIK), an
``event_group_id`` or an AAER number (transitively, via union-find). All examples of a group
must land in the same split; ``validate_splits`` fails otherwise."""
from __future__ import annotations

from collections import defaultdict

from ..schemas import SplitManifest
from ..util import make_id, sha256_text, utc_now_iso
from .issues import Issue
from .store import Dataset


def case_groups(ds: Dataset) -> dict[str, str]:
    """case_id -> group id (stable: smallest case_id in the connected component)."""
    parent = {c: c for c in ds.cases}

    def find(x: str) -> str:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a: str, b: str) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[max(ra, rb)] = min(ra, rb)

    for attr in ("cik", "event_group_id", "aaer_number"):
        seen: dict[str, str] = {}
        for cid, c in sorted(ds.cases.items()):
            v = getattr(c, attr)
            if v:
                if v in seen:
                    union(cid, seen[v])
                else:
                    seen[v] = cid
    return {cid: f"grp_{find(cid)}" for cid in ds.cases}


def make_splits(ds: Dataset, fractions: dict[str, float], seed: int, example_ids: list[str] | None = None) -> SplitManifest:
    if not fractions or abs(sum(fractions.values()) - 1.0) > 1e-6:
        raise ValueError("split fractions must sum to 1.0")
    groups = case_groups(ds)
    ids = sorted(example_ids if example_ids is not None else ds.examples)
    by_group: dict[str, list[str]] = defaultdict(list)
    for eid in ids:
        by_group[groups[ds.examples[eid].case_id]].append(eid)
    order = sorted(by_group, key=lambda g: sha256_text(f"{seed}:{g}"))
    total = len(ids)
    names = list(fractions)
    targets = {n: fractions[n] * total for n in names}
    counts = {n: 0 for n in names}
    assign: dict[str, str] = {}
    for g in order:
        # place the group in the split currently furthest below its target
        name = max(names, key=lambda n: (targets[n] - counts[n], -names.index(n)))
        for eid in by_group[g]:
            assign[eid] = name
        counts[name] += len(by_group[g])
    status = "development_pilot_not_heldout" if len(names) == 1 else "grouped_split"
    note = ("Single development split: NOT a validated held-out study." if status != "grouped_split"
            else "Grouped by issuer/event; held-out validity still depends on review status and sample size.")
    return SplitManifest(
        split_id=make_id("split", seed, sorted(fractions.items()), total), created_at=utc_now_iso(), seed=seed,
        group_rule="union-find over cik, event_group_id, aaer_number", assignments=assign, status=status, notes=note,
    )


def validate_splits(ds: Dataset, manifest: SplitManifest) -> list[Issue]:
    issues: list[Issue] = []
    groups = case_groups(ds)
    seen: dict[str, set[str]] = defaultdict(set)
    for eid, split in manifest.assignments.items():
        ex = ds.examples.get(eid)
        if ex is None:
            issues.append(Issue("error", "split_unknown_example", manifest.split_id, f"{eid} not in dataset"))
            continue
        seen[groups[ex.case_id]].add(split)
    for g, splits in seen.items():
        if len(splits) > 1:
            issues.append(Issue("error", "split_group_leakage", manifest.split_id,
                                f"related group {g} spans splits {sorted(splits)}"))
    for eid in ds.examples:
        if eid not in manifest.assignments:
            issues.append(Issue("warning", "split_unassigned_example", manifest.split_id, f"{eid} has no split"))
    return issues
