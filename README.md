# mst-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/chipgaodn/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/chipgaodn/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fastest minimum spanning tree solver for make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty. Pure stdlib Python 3.13, no network. Kruskal's algorithm with Timsort on `(weight, u, v)` triples and an iterative union-find with path halving + union by size; exact Python ints throughout (weights up to `2^62 - 1`, totals past `2^63`).

Reads the graph from `/input/<id>.in` and writes the MST total weight (or `-1` if disconnected) to `/output/<id>.out`. See [THINKING.md](THINKING.md) for the algorithm, edge cases, and speed reasoning.

## Local results

All 7 public examples pass; the practice test (17,600 vertices / 50,600 edges) runs in ~0.15 s (cap 1.5 s), and a self-generated limit test (50,000 vertices / 100,000 edges) in ~0.30 s (hidden caps 1.05–1.28 s).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
