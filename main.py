# Minimum Spanning Tree Blitz solver.
# Reads one graph from $MAKEFUN_INPUT_DIR/<id>.in (default /input) and writes
# the exact MST total weight, or -1 when disconnected, to
# $MAKEFUN_OUTPUT_DIR/<id>.out (default /output).
# Kruskal + iterative union-find (path halving, union by size, no recursion).
# Exact Python integers throughout; weights go up to 2**62 - 1 and the total
# can exceed 2**63, so floats are never used.

import os
from operator import itemgetter

INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    in_name = os.listdir(INPUT_DIR)[0]
    in_path = os.path.join(INPUT_DIR, in_name)
    stem = in_name[:-3] if in_name.endswith(".in") else in_name
    out_path = os.path.join(OUTPUT_DIR, stem + ".out")

    with open(in_path, "rb") as f:
        data = f.read()

    it = map(int, data.split())
    n = next(it)
    m = next(it)

    if n == 1:
        answer = 0
    else:
        # Lazy triples from the single shared iterator: no 300k-int list is
        # ever materialised. list(zip(...)) builds the edge list in C and
        # measured ~39% faster than a list comprehension here
        # (12.4 ms vs 20.3 ms median of 5, random 50k/100k graph).
        edges = list(zip(it, it, it))
        edges.sort(key=itemgetter(2))

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1

        for u, v, w in edges:
            # Inline find with path halving (no function call per edge).
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            if u != v:
                if size[u] < size[v]:
                    u, v = v, u
                parent[v] = u
                size[u] += size[v]
                total += w
                taken += 1
                if taken == need:
                    break

        answer = total if taken == need else -1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(out_path, "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()
