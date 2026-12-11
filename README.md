# u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/efrendi111094-crypto/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/efrendi111094-crypto/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum-spanning-tree solver in pure stdlib Python, tuned for raw CPU speed: C-level parsing (`map(int, data.split())`), Timsort over `(weight, u, v)` tuples, and an inlined path-halving union-find that stops the moment `n-1` tree edges are taken. Exact integer weights up to 2^62 − 1 (totals past 2^63 handled exactly, never floats), loops and repeated edges handled, `-1` for disconnected graphs. Timed locally: 7/7 public examples pass; the 17,600-vertex practice test solves in ~0.14 s and a synthetic 50,000-vertex / 100,000-edge graph in ~0.30 s, against a 1.05–1.28 s per-test cap.

## Run it

```sh
python3 main.py
```

Reads the graph from `/input/<id>.in` (first line `n m`, then `m` lines of `u v w`) and writes the MST total weight, or `-1` when disconnected, to `/output/<id>.out`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=tzrh51cg&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
