# makefun-u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Xutep/makefun-u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Xutep/makefun-u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Bitset BFS maze blitz: the fastest Python solver for batches of 2D mazes.
It reads a batch of mazes from `/input/<id>.in` and writes one line per maze
to `/output/<id>.out`: the minimum number of 4-way steps from `S` to `E`,
or `-1` when `E` cannot be reached.

## How it works

- **Bidirectional BFS, lockstep.** Two searches grow one layer at a time,
  S first, sharing a single flat distance array (positive = reached from
  S, negative = reached from E, 1 = wall). The first meeting is exact:
  with both sides expanded layer by layer, any meeting found in a round
  has value equal to the true shortest distance.
- **Flat padded grid.** Each maze is laid out once as a single bytes
  object padded with `#`, so neighbour lookups need no bounds checks.
- **C-speed setup.** The distance array is built with `bytes.translate`
  (walls → 1, open → 0), and input is tokenised with one `bytes.split()`.
- **No dependencies.** Python 3.13 standard library only, deterministic,
  no network, no randomness.

## Run it

File mode (as the grader runs it):

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Standard input/output (sample check):

```sh
python3 main.py < sample.txt
```

## Input / output

Input: first line `T` (1–64), then per maze a line `R C` followed by `R`
rows of `C` characters (`.`, `#`, `S`, `E`). Output: one integer per
maze, the fewest steps from `S` to `E`, or `-1` if unreachable.

---

<sub>Entered on [make.fun](https://make.fun/?ref=ws5xj46w&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
