# Minimum Spanning Tree Blitz — Fastest Exact Solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/HasanAsgap/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/HasanAsgap/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact MST solver for the make.fun bounty
`u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa`.
Python 3.13, standard library only, one file: `main.py`.

Bounty page: https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa

## Task

Read one undirected weighted graph from `/input/<id>.in` and write the exact
total weight of its minimum spanning tree to `/output/<id>.out`, or `-1` when
the graph is not connected. A single vertex is connected with weight `0`.

Input: first line `n m`; then `m` lines `u v w` (0-based vertices,
`0 <= w < 2^62`). The answer is a full integer and can pass 2^63.

## Algorithm

Kruskal's algorithm with an iterative union-find (path halving + union by
size). No recursion, so long chains cannot hit Python's recursion limit.
All arithmetic is exact Python integers — no floats anywhere (weights reach
2^62, where floats lose precision).

## Speed notes

The constant factors are the whole game here (n ≤ 50,000, m ≤ 100,000,
~1.05–1.28 s wall per hidden test, Python start included):

- **Parse:** one `bytes.split()` + a lazy `map(int, ...)` stream. The
  iterator feeds `zip` three at a time, so no materialised list of all
  ~300,000 integers is ever built.
- **Sort:** edges sorted by weight with `list.sort(key=itemgetter(2))` —
  the key function is C, so the decoration pass is cheap.
- **Union-find:** the find loops are inlined (no per-edge function calls),
  path halving, union by size, and the loop breaks as soon as `n - 1`
  edges are taken.
- A single vertex short-circuits to `0` without parsing the edges.

Local timings (Python 3.12, this machine, in-process CPU, median of 5):

| case | edges | CPU |
| --- | --- | --- |
| random 50k vertices / 100k edges | 100,000 | ~0.22 s |
| long chain 49.8k vertices | 59,000 | ~0.10 s |
| repeated weights (1–3) 27.7k / 87k | 87,120 | ~0.09 s |
| dense 390 vertices | 77,865 | ~0.10 s |
| disconnected 49.8k vertices | 59,000 | ~0.12 s |
| practice p1 (17,600 / 50,600) | 50,600 | ~0.12 s wall incl. start |

## Run

The grader runs `main.py` once per test case. To run locally on an example:

```
mkdir -p /input /output
cp kit/examples/input/p1-practice.in /input/
python3 repo/main.py
cat /output/p1-practice.out   # 16852277187083699135348
```

## Files

- `main.py` — the solver (the whole entry).
- `LICENSE` — MIT.
- `README.md` — this file.
