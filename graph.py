"""Road network from task LP18 (TMO lab 1).

Each road is an undirected edge with a travel time in minutes.
Every road has two lanes (one per direction), so in the model each
edge becomes two directed arcs (lanes): u->v and v->u.

Terminal nodes keep their letters: N, S, W, E.
The other nodes are numbered 0-11 column by column, from left to right,
and from top to bottom within a column:

    column 1: 0 (top), 1 (middle), 2 (bottom)
    column 2: 3
    column 3: 4 (top), 5 (bottom)
    column 4: 6 (center)
    column 5: 7 (top), 8 (bottom)
    column 6: 9 (top), 10 (middle), 11 (bottom)
"""

# Node -> (x, y) position taken from the figure. Used only for plotting.
POS = {
    "W": (160, -295),
    "N": (725, -25),
    "S": (725, -572),
    "E": (1290, -295),
    0: (345, -105),
    1: (343, -295),
    2: (323, -465),
    3: (445, -295),
    4: (585, -170),
    5: (585, -425),
    6: (725, -295),
    7: (865, -170),
    8: (865, -425),
    9: (1105, -105),
    10: (1107, -295),
    11: (1128, -467),
}

NODES = list(POS.keys())

# Roads: (node_a, node_b, travel_time_in_minutes)
EDGES = [
    # around N
    ("N", 0, 53),
    ("N", 4, 35),
    ("N", 7, 10),
    ("N", 9, 53),
    # around W
    ("W", 0, 45),
    ("W", 1, 12),
    ("W", 2, 45),
    # left part
    (0, 1, 10),
    (0, 3, 10),
    (0, 4, 23),
    (1, 3, 5),
    (1, 2, 10),
    (3, 4, 25),
    (3, 5, 25),
    (2, 5, 24),
    # center
    (4, 7, 32),
    (4, 6, 30),
    (4, 5, 33),
    (6, 7, 25),
    (5, 6, 28),
    (6, 8, 35),
    (5, 8, 35),
    (7, 8, 40),
    # right part
    (7, 9, 39),
    (7, 10, 57),
    (8, 10, 30),
    (8, 11, 14),
    (9, 10, 10),
    (10, 11, 10),
    # around E
    (9, "E", 43),
    (10, "E", 10),
    (11, "E", 45),
    # around S
    (2, "S", 53),
    (5, "S", 13),
    (8, "S", 20),
    (11, "S", 53),
]


def lanes():
    """Return a dict {(u, v): time} with both directions of every road."""
    arcs = {}
    for a, b, t in EDGES:
        arcs[(a, b)] = t
        arcs[(b, a)] = t
    return arcs


if __name__ == "__main__":
    arcs = lanes()
    print(f"nodes: {len(NODES)}")
    print(f"roads (undirected edges): {len(EDGES)}")
    print(f"lanes (directed arcs): {len(arcs)}")

    # Degree of each node, handy for checking against the figure.
    degree = {n: 0 for n in NODES}
    for a, b, _ in EDGES:
        degree[a] += 1
        degree[b] += 1
    for n in NODES:
        print(f"  node {n!s:>2}: {degree[n]} roads")