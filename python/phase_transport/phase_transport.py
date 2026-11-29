# phase_transport.py: Check phase transport consistency on finite graphs
#
# Description:
#   Reconstruct vertex phases along a spanning tree and check non-tree edge
#   residuals. Compare local and global consistency on periodic grids.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
#   From this directory:
#     python3 -B phase_transport.py
#
# Requirements:
#   - Python 3.7 or later
#   - Python standard library only (cmath, collections)

import cmath
from collections import deque


TOL = 1e-12


def unit(z):
    z = complex(z)
    if not cmath.isfinite(z) or abs(abs(z) - 1) > TOL:
        raise ValueError("expected a finite unit phase")
    return z / abs(z)


def build_adjacency(vertices, edges):
    adj = {v: {} for v in vertices}
    if not adj:
        raise ValueError("empty graph")
    for u, v, h in edges:
        if u not in adj or v not in adj or u == v or v in adj[u]:
            raise ValueError("invalid or duplicate edge")
        h = unit(h)
        adj[u][v] = h
        adj[v][u] = h.conjugate()
    return adj


def cycle_product(adj, path):
    if len(path) < 2 or path[0] != path[-1]:
        raise ValueError("expected a closed walk")
    result = 1 + 0j
    for u, v in zip(path, path[1:]):
        result *= adj[u][v]
    return result


def reconstruct_phases(adj, root, initial=1):
    if root not in adj:
        raise ValueError("unknown root")
    phases = {root: unit(initial)}
    tree = set()
    queue = deque([root])
    while queue:
        u = queue.popleft()
        for v, h in adj[u].items():
            if v not in phases:
                phases[v] = h * phases[u]
                tree.add(frozenset((u, v)))
                queue.append(v)
    if len(phases) != len(adj):
        raise ValueError("disconnected graph")
    return phases, tree


def check_consistency(adj, root, initial=1):
    phases, tree = reconstruct_phases(adj, root, initial)
    residuals = {}
    for u, neighbors in adj.items():
        for v, h in neighbors.items():
            if frozenset((u, v)) in tree or (v, u) in residuals:
                continue
            residuals[u, v] = abs(phases[v] - h * phases[u])
    maximum = max(residuals.values(), default=0.0)
    return maximum <= TOL, maximum, residuals


def triangle(consistent=True):
    return build_adjacency("ABC", [
        ("A", "B", 1j), ("B", "C", 1j),
        ("A", "C", -1 if consistent else 1),
    ])


def build_periodic_grid(n=4, twisted=False):
    if n < 3:
        raise ValueError("grid size must be at least 3")
    vertices = [(x, y) for y in range(n) for x in range(n)]
    edges = []
    for x, y in vertices:
        h = -1 if twisted and x == n - 1 else 1
        edges.append(((x, y), ((x + 1) % n, y), h))
        edges.append(((x, y), (x, (y + 1) % n), 1))
    return build_adjacency(vertices, edges)


def plaquette_products(adj, n):
    result = []
    for y in range(n):
        for x in range(n):
            a = (x, y)
            b = ((x + 1) % n, y)
            c = ((x + 1) % n, (y + 1) % n)
            d = (x, (y + 1) % n)
            result.append(cycle_product(adj, [a, b, c, d, a]))
    return result


def winding_products(adj, n):
    horizontal = [(x, 0) for x in range(n)] + [(0, 0)]
    vertical = [(0, y) for y in range(n)] + [(0, 0)]
    return cycle_product(adj, horizontal), cycle_product(adj, vertical)


def gauge_transform(adj, gauge):
    if set(gauge) != set(adj):
        raise ValueError("gauge must cover every vertex")
    gauge = {v: unit(g) for v, g in gauge.items()}
    edges = []
    seen = set()
    for u, neighbors in adj.items():
        for v, h in neighbors.items():
            key = frozenset((u, v))
            if key not in seen:
                seen.add(key)
                edges.append((u, v, gauge[v] * h * gauge[u].conjugate()))
    # Preserve adjacency order so that BFS chooses the same tree.
    transformed = build_adjacency(adj, edges)
    return {u: {v: transformed[u][v] for v in neighbors}
            for u, neighbors in adj.items()}


def main():
    for label, adj in [("triangle", triangle()),
                       ("broken triangle", triangle(False))]:
        ok, maximum, residuals = check_consistency(adj, "A")
        h = cycle_product(adj, ["A", "B", "C", "A"])
        print(f"{label}: H={h.real:g}, non_tree={len(residuals)}, "
              f"max={maximum:.3e}, ok={ok}")
    for twisted in (False, True):
        adj = build_periodic_grid(twisted=twisted)
        products = plaquette_products(adj, 4)
        count = sum(abs(h - 1) <= TOL for h in products)
        hx, hy = winding_products(adj, 4)
        ok, maximum, residuals = check_consistency(adj, (0, 0))
        print(f"twisted={twisted}: plaquettes={count}/{len(products)}, "
              f"Hx={hx.real:g}, Hy={hy.real:g}, non_tree={len(residuals)}, "
              f"max={maximum:.3e}, ok={ok}")


if __name__ == "__main__":
    main()
