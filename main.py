"""Minimum spanning tree solver (Kruskal + union-find).

Reads the single ``*.in`` file in the input directory and writes the MST
total weight (or -1 when the graph is disconnected) to a same-named ``*.out``
file in the output directory.

Input format: first line ``n m``, then ``m`` lines ``u v w`` (0-based
vertices, ``0 <= w < 2**62``). Loops and repeated edges are allowed.
A one-vertex graph has MST weight 0.

Speed notes: edges are packed into one integer each, ``(w << 32) |
(u << 16) | v``, so sorting orders by weight first (``n <= 50000 < 2**16``,
so 16 bits hold a vertex id). Sorting plain ints is measurably faster
than sorting ``(w, u, v)`` tuples, and packing also skips loops before
the sort. The union-find loop uses iterative path halving and union by
size, and stops as soon as ``n - 1`` tree edges are taken.
"""

import os

INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def solve(data):
    it = iter(map(int, data.split()))
    n = next(it)
    if n == 1:
        return 0
    next(it)  # m: the stream itself tells us how many triples follow
    # Pack each edge into a single int; loops can never join a spanning
    # tree, so drop them before sorting.
    edges = []
    append = edges.append
    for u, v, w in zip(it, it, it):
        if u != v:
            append((w << 32) | (u << 16) | v)
    if len(edges) < n - 1:
        return -1
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        u = (e >> 16) & 0xFFFF
        v = e & 0xFFFF
        # Find u with path halving.
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        # Find v with path halving.
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if u != v:
            # Union by size.
            if size[u] < size[v]:
                u, v = v, u
            parent[v] = u
            size[u] += size[v]
            total += e >> 32
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    in_name = None
    for name in os.listdir(INPUT_DIR):
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        raise FileNotFoundError("no .in file in %s" % INPUT_DIR)
    with open(os.path.join(INPUT_DIR, in_name), "rb") as f:
        data = f.read()
    answer = solve(data)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_name = in_name[:-3] + ".out"
    with open(os.path.join(OUTPUT_DIR, out_name), "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()
