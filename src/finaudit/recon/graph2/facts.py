"""AuditGraph v2 deterministic quantities and edges (all arithmetic is done by code, never by the LLM).

Task 1: restatement deltas, year-over-year changes per basis and direction survival come from
``audit.financials.analyze_task1`` (ids F1..Fk, unchanged); AG2 adds the driver-line decomposition the v1 graph never
computed: DRIVER_SHARE (driver-line change / total change, per basis) and DRIVER_SURVIVAL (restated driver-line change /
reported driver-line change). Doc track: SIGN_CHANGE / change on aligned table rows.
Nothing here suggests a label: no edge is computed differently for either answer.
"""
from __future__ import annotations

import re
from typing import Any

from ..audit.financials import analyze_task1, flatten, is_period_token, unit_of

_TOTAL_RE = re.compile(r"^(total_)?(net_)?(revenues?|sales|net_sales|operating_income|net_income|income|earnings|ebitda|gross_profit)", re.I)


def _series(fin: dict[str, Any]) -> dict[tuple[str, ...], dict[str, float]]:
    """metric path (without the period token) -> {period: value}."""
    out: dict[tuple[str, ...], dict[str, float]] = {}
    for p, v in flatten(fin or {}).items():
        if p and is_period_token(p[-1]):
            out.setdefault(p[:-1], {})[p[-1]] = v
    return out


def _fmt(v: float) -> str:
    return f"{v:,.2f}".rstrip("0").rstrip(".") if abs(v) < 1e6 else f"{v:,.0f}"


def task1_facts(inputs: dict[str, Any]) -> list[dict[str, Any]]:
    """Deterministic quantity/edge lines for Task 1: [{id, kind, metric, text, values}]."""
    a = analyze_task1(inputs)
    out = [{"id": f.fact_id, "kind": f.kind, "text": f.text, "values": f.values, "metric": "/".join(f.values.get("path") or [])}
           for f in a.facts]
    n = len(out)
    rep, rest = _series(inputs.get("reported_financials") or {}), _series(inputs.get("restated_financials") or {})
    metrics = [m for m in rep if len(rep[m]) >= 2]
    if len(metrics) < 2:
        return out
    by_unit: dict[str | None, list[tuple[str, ...]]] = {}
    for m in metrics:
        by_unit.setdefault(unit_of(m)[0], []).append(m)
    for unit, ms in by_unit.items():
        if len(ms) < 2:
            continue
        named = [m for m in ms if _TOTAL_RE.search(m[-1])]
        total = max(named or ms, key=lambda m: max(abs(v) for v in rep[m].values()))
        pers = sorted(rep[total])
        p0, p1 = pers[0], pers[-1]
        d_tot_rep = rep[total][p1] - rep[total][p0]
        d_tot_rest = (rest.get(total, {}).get(p1, rep[total][p1]) - rest.get(total, {}).get(p0, rep[total][p0])) if total in rest else None
        for m in ms:
            if m == total or p0 not in rep[m] or p1 not in rep[m]:
                continue
            d_rep = rep[m][p1] - rep[m][p0]
            d_rest = (rest[m].get(p1, rep[m][p1]) - rest[m].get(p0, rep[m][p0])) if m in rest else None
            parts = []
            vals: dict[str, Any] = {"line": "/".join(m), "total": "/".join(total), "p0": p0, "p1": p1, "unit": unit}
            if d_tot_rep:
                vals["share_reported"] = d_rep / d_tot_rep
                parts.append(f"reported {d_rep:+,.2f} of {d_tot_rep:+,.2f} = {100 * d_rep / d_tot_rep:.1f}%")
            if d_rest is not None and d_tot_rest:
                vals["share_restated"] = d_rest / d_tot_rest
                parts.append(f"restated {d_rest:+,.2f} of {d_tot_rest:+,.2f} = {100 * d_rest / d_tot_rest:.1f}%")
            if parts:
                n += 1
                out.append({"id": f"F{n}", "kind": "DRIVER_SHARE", "metric": vals["line"], "values": vals,
                            "text": f"DRIVER_SHARE {m[-1]} / {total[-1]} {p0}->{p1}: " + "; ".join(parts) + (f" [{unit}]" if unit else "")})
            if d_rest is not None and d_rep:
                n += 1
                out.append({"id": f"F{n}", "kind": "DRIVER_SURVIVAL", "metric": "/".join(m),
                            "values": {"line": "/".join(m), "survival": d_rest / d_rep, "reported_change": d_rep, "restated_change": d_rest},
                            "text": f"DRIVER_SURVIVAL {m[-1]} {p0}->{p1}: restated change {d_rest:+,.2f} is "
                                    f"{100 * d_rest / d_rep:.1f}% of the reported change {d_rep:+,.2f}" + (f" [{unit}]" if unit else "")})
    return out


def row_edges(units: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """SIGN_CHANGE / change between adjacent period columns of aligned table rows (doc track)."""
    out: list[dict[str, Any]] = []
    for u in units:
        v = u.get("values") or {}
        if not (u.get("row") and v.get("aligned")):
            continue
        cols = v["cols"]
        step = 2 if (len(cols) > 2 and len(cols) % 2 == 0) else 1
        for i in range(0, len(cols) - 1, step):
            (pa, va), (pb, vb) = cols[i], cols[i + 1]
            if pa == pb or not pa.isdigit() or not pb.isdigit() or abs(int(pa) - int(pb)) != 1:
                continue
            cur, prev = (va, vb) if int(pa) > int(pb) else (vb, va)
            hi, lo = max(pa, pb), min(pa, pb)
            kind = "SIGN_CHANGE" if (cur * prev < 0) else "CHANGE"
            pct = f" ({100 * (cur - prev) / abs(prev):+.1f}%)" if prev and cur * prev > 0 else ""
            out.append({"kind": kind, "unit": u["id"], "text": f"{kind} {v.get('label', '')[:70]}: {lo} {_fmt(prev)} -> {hi} {_fmt(cur)}; "
                                                               f"change {cur - prev:+,.2f}{pct}", "accts": u["accts"]})
    return out
