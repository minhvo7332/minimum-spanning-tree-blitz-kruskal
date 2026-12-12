# Union-Find Kruskal MST Blitz v1: fast-I/O exact solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/minhvo7332/minimum-spanning-tree-blitz-kruskal/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/minhvo7332/minimum-spanning-tree-blitz-kruskal/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)


Minimum spanning tree solver for the make.fun bounty
`u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa`
("Minimum Spanning Tree Blitz: Fastest Solver Wins").

## What it does

Reads one undirected weighted graph and writes the exact total weight of
its minimum spanning tree, or `-1` when the graph is not connected.

- Grading channel (per the kit's `RULES.txt`): the graph is read from
  `/input/<id>.in` and the answer is written to `/output/<id>.out`.
  The directories come from `MAKEFUN_INPUT_DIR` /
  `MAKEFUN_OUTPUT_DIR` when set (the process driver's host mounts),
  defaulting to `/input` / `/output` in the container.
  A stdin/stdout fallback is kept in `main.py` for local testing only.
- Input: first line `n m`, then `m` lines `u v w` (0-based vertices,
  `0 <= w < 2**62`). `n` is at least 1; a one-vertex graph scores `0`.
- Output: one line, the exact MST total (full integer, may pass 2**63),
  or `-1` if disconnected.

## Algorithm

Kruskal with union-find (path halving + union by size), exact Python
integers throughout — never floats, so weights near 2**62 lose no
precision. Fast I/O: one `read()`, C-speed `map(int, data.split())`,
and `(weight, u, v)` triples built with `zip` over slices so a plain
Timsort orders by weight. Two cheap early exits skip parsing/sorting
entirely: `n == 1` answers `0`, and `m < n - 1` can never be connected
(answers `-1`). Loops (`u == v`) and duplicate edges are handled
correctly; the loop stops as soon as `n - 1` tree edges are taken.

A heap-Prim variant was A/B-tested on synthetic dense / repeated-weight
/ long-chain / star / disconnected cases and lost on every shape, so
Kruskal is the shipped solver.

## Local results (this VM, Python 3.12; grader uses Python 3.13)

- Public examples: 7/7 pass (`ex1`–`ex6`, `p1-practice`).
- Practice test (`p1-practice`, 17,600 vertices / 50,600 edges): correct,
  ~0.20 s wall including interpreter start.
- Synthetic hidden-shape cases (dense 78k edges, repeated weights 87k,
  chain 59k, star 58k, disconnected 59k): all agree with an independent
  heap-Prim implementation; Kruskal faster on every shape.
- Fuzz: 600 random graphs (loops, duplicate edges, weights 0 / 2**62-1)
  agree with Prim; 200 tiny graphs agree with brute-force enumeration.

## Files

- `main.py` — the solver (Python 3.13, standard library only).
- `LICENSE` — MIT.
