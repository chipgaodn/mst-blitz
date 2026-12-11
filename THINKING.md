# Thinking — Minimum Spanning Tree Blitz

## The task

Read one undirected weighted graph and write the total weight of its
minimum spanning tree (MST), or `-1` if the graph is disconnected.
The program runs once per test case under a tight wall-clock cap
(1.05–1.28 s per hidden test, interpreter start included), so both
correctness and raw speed matter: among entries that pass all 8 hidden
tests, the fastest CPU time wins.

## I/O contract

- The graph lives in `/input/<id>.in` — the only file in `/input`.
  The program finds it with `os.listdir`, never hardcodes a name,
  never reads stdin, and never prints the answer to stdout.
- The answer goes to `/output/<id>.out` (same id stem), exactly one
  line: the integer, or `-1`.
- Input format: first line `n m`, then `m` lines `u v w`, vertices
  numbered 0 to `n-1`, weights `0 <= w < 2^62`.

## Algorithm choice: Kruskal

Kruskal's algorithm fits this problem exactly:

1. Sort all edges by weight.
2. Walk the edges lightest-first, taking an edge whenever its two
   endpoints sit in different components (union-find), and stop as
   soon as `n-1` edges have been taken.

Why Kruskal over Prim or Boruvka here:

- The limits are edge-heavy but modest: `n <= 50,000`,
  `m <= 100,000`. Sorting 100k triples with CPython's Timsort is
  fast (well under 0.1 s), and the union-find pass is near-linear.
- Prim needs a heap and per-vertex adjacency lists; building those
  costs more Python-level work than sorting one flat list of
  triples. Boruvka needs several passes over the edge list.
- Kruskal's correctness is the classic cut argument: the lightest
  edge crossing any cut belongs to some MST, and processing edges in
  increasing order while skipping cycle-forming ones builds exactly
  such a tree.

The hidden tests are adversarial for naive implementations (long
chains, stars, many equal weights, loops, repeated edges, weights up
to `2^62 - 1`, answers past `2^63`), but none of that changes
Kruskal: sorting by weight is total and exact, loops are skipped
because both ends share a root, and repeated edges are harmless —
the first (lightest) copy that connects two components is taken and
later copies are skipped as cycles.

## Edge cases

- `n == 1`: the graph is connected by definition; answer `0`
  (even with `m == 0`, and any loops are ignored).
- `m == 0` with `n > 1`: disconnected; answer `-1`.
- A vertex on no edge: the union-find pass can never take `n-1`
  edges, so the answer is `-1` — no special-casing needed, but the
  early exit must not fire before all edges are considered.
- Loops (`u == v`): both endpoints have the same root, so the edge
  is skipped naturally.
- Repeated edges: handled by the same skip rule.
- Equal weights: any MST has the same total weight, so tie order
  does not matter.
- Huge weights and totals: Python ints are exact and unbounded, so
  weights up to `2^62 - 1` and totals past `2^63` are safe. No
  floats anywhere — float parsing or ordering would silently corrupt
  weights above `2^53`.

## Speed reasoning

The reference is a plain Kruskal at ~0.23–0.32 s per hidden test on
the graders; the caps are 1.05–1.28 s, so there is headroom, but the
final is a race, so every hot-path cost counts:

- **Parsing:** one `read()` of the whole file as bytes, then a single
  `map(int, data.split())`. This is the fastest pure-Python way to
  turn ~1–2 MB of ASCII numbers into ints; per-line parsing or
  regex would be several times slower.
- **Edge list:** built with one list comprehension producing
  `(w, u, v)` triples, so the built-in `list.sort()` (Timsort, in C)
  orders by weight directly — no key function, no per-edge Python
  comparisons in the sort itself.
- **Union-find:** iterative `find` with path halving, inlined into
  the main loop (no function-call overhead per lookup), union by
  size so trees stay shallow. Path halving keeps `find` effectively
  constant time even on the hidden long-chain test, where a
  recursive find would blow Python's recursion limit and a naive
  find would degrade to linear per lookup.
- **Early exit:** the loop breaks the moment `n-1` edges are taken,
  so on connected graphs the tail of the sorted list (often the
  heaviest edges) is never even examined.
- **Minimal imports:** only `os` is imported; no `sys`, no `heapq`,
  no `numpy` (stdlib only anyway). Output is a single `write` of
  the answer string.

Memory is one flat list of triples plus two `n`-sized arrays — far
below the 1024 MB limit.

## Correctness check

Tested locally against all 7 public examples (including the practice
test with 17,600 vertices / 50,600 edges) and a self-generated
near-limit random graph (50,000 vertices / 100,000 edges, weights up
to `2^62 - 1`), verifying exact output matches and timing well
inside the caps.

### Measured local timings (this VM, Python 3.12.3, bwrap sandbox)

| case | time | cap |
| --- | --- | --- |
| ex1–ex6 (small examples) | 0.031–0.045 s | 1.0 s |
| p1-practice (17,600 v / 50,600 e) | 0.150 s | 1.5 s |
| self-generated limit test (50,000 v / 100,000 e) | 0.301 s | 1.05–1.28 s (hidden) |

The limit test's answer was cross-checked against an independent
heap-based Prim implementation — identical totals. The grader's
sandbox (gVisor, shared nodes) runs slower than this VM and counts
interpreter start-up, so the ~3–4× margin on the largest test is
what matters: the biggest cost is parsing + sorting, both in C, and
the union-find pass is a thin Python loop that exits early once
`n-1` edges are taken.

## Why the `n == 1` fast path is safe

With one vertex there are no edges to consider and the empty set is
a spanning tree of weight 0. Skipping the sort entirely also avoids
the degenerate case where `m` is large but consists only of loops on
that single vertex — Kruskal would skip them all anyway, but the
fast path never even builds the edge list. For `n > 1` and `m == 0`
the loop simply never takes an edge and the answer is `-1`, which
also covers the hidden "disconnected by one vertex" test: a vertex
on no edge can never be joined, so `taken` stays below `n-1`.
