"""Draw docs/img/graph_overview.png: one real filing's graph (left) with its node and edge counts (right).

Optional tool, not part of the package: needs `pip install matplotlib networkx`.
    python scripts/make_overview.py example:ex_case_sncr_aaer4302_t2 docs/img/graph_overview.png
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from finaudit.cli import load_graph  # noqa: E402
from finaudit.viz.html3d import COLORS  # noqa: E402

src = sys.argv[1] if len(sys.argv) > 1 else "example:ex_case_sncr_aaer4302_t2"
out = sys.argv[2] if len(sys.argv) > 2 else "docs/img/graph_overview.png"
label = sys.argv[3] if len(sys.argv) > 3 else "Synchronoss Technologies, original 10-K"
g = load_graph(src)
st = g.stats()
G = nx.Graph()
for n in g.nodes.values():
    G.add_node(n.id, t=n.type)
for a, r, b in g.edges:
    G.add_edge(a, b, r=r)
pos = nx.spring_layout(G, seed=7, k=0.09, iterations=120)

BG, FG = "#0b0f19", "#dfe6f2"
fig = plt.figure(figsize=(14, 7.2), facecolor=BG)
ax = fig.add_axes([0.0, 0.0, 0.62, 1.0], facecolor=BG)
ax.axis("off")
EDGE = {"contains": ("#2a3652", 0.25), "next": ("#3b4a6b", 0.3), "mentions": ("#6b7a99", 0.35),
        "about": ("#d0021b", 0.9), "refers_to": ("#ffd60a", 0.9), "same_number": ("#ff2d55", 0.9)}
for rel in ("contains", "next", "mentions", "about", "refers_to", "same_number"):
    es = [(a, b) for a, b, d in G.edges(data=True) if d["r"] == rel]
    nx.draw_networkx_edges(G, pos, edgelist=es, ax=ax, edge_color=EDGE[rel][0], alpha=EDGE[rel][1],
                           width=1.2 if rel in ("same_number", "refers_to", "about") else 0.3)
size = {"FILING": 160, "SECTION": 60, "ACCOUNT": 70, "ENTITY": 40, "TABLE": 14, "PARAGRAPH": 8, "ROW": 6}
for t, c in COLORS.items():
    ns = [n for n, d in G.nodes(data=True) if d["t"] == t]
    nx.draw_networkx_nodes(G, pos, nodelist=ns, ax=ax, node_color=c, node_size=size[t], linewidths=0)

ax2 = fig.add_axes([0.66, 0.08, 0.31, 0.84], facecolor=BG)
ax2.axis("off")
y = 0.97
ax2.text(0, y, "One 10-K = one graph", color=FG, fontsize=17, weight="bold", va="top", transform=ax2.transAxes)
y -= 0.075
ax2.text(0, y, label, color="#8fa3c7", fontsize=9, va="top", transform=ax2.transAxes)
y -= 0.09
ax2.text(0, y, f"{st['nodes']:,}", color=FG, fontsize=30, weight="bold", va="top", transform=ax2.transAxes)
ax2.text(0.36, y - 0.03, "nodes", color="#8fa3c7", fontsize=13, va="top", transform=ax2.transAxes)
y -= 0.11
ax2.text(0, y, f"{st['edges']:,}", color=FG, fontsize=30, weight="bold", va="top", transform=ax2.transAxes)
ax2.text(0.36, y - 0.03, "links", color="#8fa3c7", fontsize=13, va="top", transform=ax2.transAxes)
y -= 0.12
for t, c in COLORS.items():
    k = st["node_types"].get(t, 0)
    ax2.scatter([0.015], [y - 0.012], s=60, color=c, transform=ax2.transAxes)
    ax2.text(0.06, y, f"{t.title():<10}", color=FG, fontsize=11, va="top", transform=ax2.transAxes)
    ax2.text(0.62, y, f"{k:,}", color=FG, fontsize=11, va="top", ha="right", transform=ax2.transAxes)
    y -= 0.045
y -= 0.02
for rel in ("contains", "next", "mentions", "same_number", "refers_to", "about"):
    k = st["edge_types"].get(rel, 0)
    ax2.plot([0.0, 0.03], [y - 0.012] * 2, color=EDGE[rel][0], lw=3, transform=ax2.transAxes, clip_on=False)
    ax2.text(0.06, y, rel.replace("_", " "), color=FG, fontsize=11, va="top", transform=ax2.transAxes)
    ax2.text(0.62, y, f"{k:,}", color=FG, fontsize=11, va="top", ha="right", transform=ax2.transAxes)
    y -= 0.047
fig.savefig(out, dpi=130, facecolor=BG)
print("wrote", out, st["nodes"], st["edges"])
