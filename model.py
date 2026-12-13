import pulp

from graph import lanes, NODES

ROUTES = {"NS": ("N", "S"), "WE": ("W", "E")}

# Small penalty on total length, removes useless loops from the solution
EPS = 0.001

arcs = lanes()  # {(i, j): time}

prob = pulp.LpProblem("disjoint_routes_minmax", pulp.LpMinimize)

# x[k, i, j] = 1 if route k uses lane i->j
x = {}
for k in ROUTES:
    for (i, j) in arcs:
        x[k, i, j] = prob.add_variable(f"x_{k}_{i}_{j}", cat="Binary")

# T = upper bound on both route times (equals the bigger one at optimum)
T = prob.add_variable("T", lowBound=0)

# Travel time of each route: sum of times of the lanes it uses
route_time = {
    k: pulp.lpSum(t * x[k, i, j] for (i, j), t in arcs.items())
    for k in ROUTES
}

# Objective: minimize T (+ tiny penalty on total length)
prob += T + EPS * (route_time["NS"] + route_time["WE"])

for k in route_time:
    prob += T >= route_time[k], f"minmax_{k}"

for (i,j) in arcs:
    prob += x["NS", i, j] + x["WE", i, j] <= 1, f"disjoint_{i}_{j}"

for k in ROUTES:
    start_node = ROUTES[k][0]
    goal_node = ROUTES[k][1]
    for n in NODES:
        ins = []
        outs = []
        for (i,j) in arcs:
            if n == i:
                outs.append(x[k, i, j])
            if n == j:
                ins.append(x[k, i, j])
        value = 0
        if n == start_node:
            value = 1
        elif n == goal_node:
            value = -1
        prob += pulp.lpSum(outs) - pulp.lpSum(ins) == value, f"flow_{k}_{n}"

# Solve with the CBC solver installed on the system
result = prob.solve(pulp.COIN_CMD(msg=False))
print("status:", result.status.name)
print("T (bigger route time):", pulp.value(T))


def extract_path(k):
    """Follow used lanes of route k from its start node to its goal node."""
    start_node, goal_node = ROUTES[k]
    path = [start_node]
    current = start_node
    while current != goal_node:
        for (i, j) in arcs:
            if i == current and x[k, i, j].varValue > 0.5:
                current = j
                break
        path.append(current)
    return path


for k in ROUTES:
    path = extract_path(k)
    print(f"{k}: {' -> '.join(str(n) for n in path)}  time = {pulp.value(route_time[k])}")


# Draw the solution
import matplotlib.pyplot as plt
from draw_graph import build_nx_graph, draw

routes = {k: extract_path(k) for k in ROUTES}
fig, ax = plt.subplots(figsize=(12, 6))
draw(build_nx_graph(), ax, routes=routes)
ax.set_title(f"Optimal routes, T = {pulp.value(T):.0f} min")
fig.tight_layout()
fig.savefig("img/solution.png", dpi=150)
plt.show()
