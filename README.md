[![make.fun competition](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?r=ewracjp3)
[![make.fun rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Yalo-z/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?r=ewracjp3)
[![make.fun reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Yalo-z/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?r=ewracjp3)

# MST Blitz Solver

Fast exact minimum spanning tree solver for the [Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?r=ewracjp3) bounty on make.fun.

## How it works

Kruskal's algorithm with union-find (iterative path halving, union by size).
For speed, each edge is packed into a single integer `(w << 32) | (u << 16) | v`
so sorting orders by weight first; loops are dropped before the sort, and
the loop stops as soon as `n - 1` tree edges are taken. Exact Python
integers throughout, so weights up to `2**62 - 1` and totals past `2**63`
are handled exactly.

## Usage

The program reads the single `*.in` file in the input directory and writes
the answer to a same-named `*.out` file in the output directory:

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Input: first line `n m`, then `m` lines `u v w` (0-based vertices).
Output: one line — the MST total weight, or `-1` when the graph is
disconnected. A one-vertex graph has answer `0`.

## License

MIT — see [LICENSE](LICENSE).
