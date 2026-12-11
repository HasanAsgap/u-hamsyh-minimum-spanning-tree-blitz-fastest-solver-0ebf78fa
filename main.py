import os
from operator import itemgetter

def main():
    # The grader sets these; /input and /output are the defaults.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    # First token is n. A single vertex is connected: MST weight 0.
    j = data.find(b" ")
    if j < 0:
        j = data.find(b"\n")
    n = int(data[:j])
    if n == 1:
        ans = 0
    else:
        # Lazy int stream: no materialised list of all ints. The same
        # iterator feeds zip three at a time, giving (u, v, w) triples
        # in file order; sort by weight with a C key function.
        it = map(int, data.split())
        next(it)
        next(it)
        edges = list(zip(it, it, it))
        edges.sort(key=itemgetter(2))
        # Iterative union-find: path halving + union by size. No
        # recursion, so long chains cannot hit the recursion limit.
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for u, v, w in edges:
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
        ans = total if taken == need else -1
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(str(ans))
        f.write("\n")

main()
