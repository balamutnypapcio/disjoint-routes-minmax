"""Draw the road network with node numbers and travel times.

Use it to check that graph.py matches the figure in the task.
"""

import matplotlib.pyplot as plt
import networkx as nx

from graph import EDGES, POS


def build_nx_graph():
    G = nx.Graph()
    for a, b, t in EDGES:
        G.add_edge(a, b, time=t)
    return G


def draw(G, ax, routes=None):
    """Draw the graph; optionally highlight routes given as {name: [nodes]}."""
    special = {"N", "S", "W", "E"}
    colors = ["#d62728" if n in special else "#ffffff" for n in G.nodes]

    nx.draw_networkx_edges(G, POS, ax=ax, edge_color="#888888", width=1.2)
    nx.draw_networkx_nodes(G, POS, ax=ax, node_color=colors,
                           edgecolors="black", node_size=600)
    nx.draw_networkx_labels(G, POS, ax=ax, font_size=10, font_weight="bold")
    nx.draw_networkx_edge_labels(
        G, POS, ax=ax,
        edge_labels=nx.get_edge_attributes(G, "time"),
        font_size=8, rotate=False,
    )

    if routes:
        styles = ["#1f77b4", "#2ca02c"]
        for (name, path), color in zip(routes.items(), styles):
            path_edges = list(zip(path[:-1], path[1:]))
            nx.draw_networkx_edges(
                nx.DiGraph(path_edges), POS, ax=ax, edgelist=path_edges,
                edge_color=color, width=3.5, arrows=True, arrowsize=18,
                label=name, node_size=600,
            )
        ax.legend(loc="lower left")

    ax.set_axis_off()


if __name__ == "__main__":
    G = build_nx_graph()
    fig, ax = plt.subplots(figsize=(12, 6))
    draw(G, ax)
    ax.set_title("LP18 road network (node numbers and travel times in minutes)")
    fig.tight_layout()
    fig.savefig("img/graph_numbered.png", dpi=150)
    print("saved graph_numbered.png")