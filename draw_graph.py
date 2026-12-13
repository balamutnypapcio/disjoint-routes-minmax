"""Draw the road network with node numbers and travel times.

Run it directly to check that graph.py matches the figure in the task.
The draw() function can also highlight routes found by the model.
"""

import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.lines import Line2D

from graph import EDGES, POS

ROUTE_COLORS = ["#1f77b4", "#2ca02c"]  # blue, green


def build_nx_graph():
    G = nx.Graph()
    for a, b, t in EDGES:
        G.add_edge(a, b, time=t)
    return G


def draw(G, ax, routes=None):
    """Draw the graph; optionally highlight routes given as {name: [nodes]}."""
    special = {"N", "S", "W", "E"}
    colors = ["#d62728" if n in special else "#ffffff" for n in G.nodes]

    # 1. Plain roads (grey)
    nx.draw_networkx_edges(G, POS, ax=ax, edge_color="#888888", width=1.2)

    # 2. Routes as colored arrows. Arrows are slightly curved, so two routes
    #    using the same road in opposite directions do not hide each other.
    legend = []
    if routes:
        for (name, path), color in zip(routes.items(), ROUTE_COLORS):
            path_edges = list(zip(path[:-1], path[1:]))
            nx.draw_networkx_edges(
                nx.DiGraph(path_edges), POS, ax=ax, edgelist=path_edges,
                edge_color=color, width=3.5, arrows=True, arrowsize=18,
                node_size=600, connectionstyle="arc3,rad=0.12",
            )
            legend.append(Line2D([0], [0], color=color, lw=3.5, label=name))

    # 3. Nodes and labels on top
    nx.draw_networkx_nodes(G, POS, ax=ax, node_color=colors,
                           edgecolors="black", node_size=600)
    nx.draw_networkx_labels(G, POS, ax=ax, font_size=10, font_weight="bold")
    nx.draw_networkx_edge_labels(
        G, POS, ax=ax,
        edge_labels=nx.get_edge_attributes(G, "time"),
        font_size=8, rotate=False,
    )

    if legend:
        ax.legend(handles=legend, loc="lower left")
    ax.set_axis_off()


if __name__ == "__main__":
    G = build_nx_graph()
    fig, ax = plt.subplots(figsize=(12, 6))
    draw(G, ax)
    ax.set_title("LP18 road network (node numbers and travel times in minutes)")
    fig.tight_layout()
    fig.savefig("graph_numbered.png", dpi=150)
    print("saved graph_numbered.png")