# makefun-64-maze-blitz

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/yurry-leo/makefun-64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/yurry-leo/makefun-64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast, exact Python solver for batches of mazes. For each maze it finds the fewest steps from `S` to `E` (or `-1` if `E` cannot be reached) with a bidirectional breadth-first search over a flat wall-padded grid, always expanding the smaller frontier first. It reads the batch from `/input/<id>.in` and writes one answer per line to `/output/<id>.out`; standard input and output are not used. Pure Python 3.13 standard library, no dependencies.

## Run it

```sh
python3 main.py
```

## Performance

The search is a bidirectional BFS over a flat wall-padded grid (no bounds
checks, no coordinate pairs). The two distance arrays of the first version
were merged into one signed array (`+d` from `S`, `-d` from `E`), and the
four neighbours are unrolled instead of built as a tuple per cell. On the
kit practice test (`p1-practice`, ~212,000 cells) the solver-only time
dropped from 33.0 ms to 29.3 ms median (in-process, same machine), about
11% faster; the whole process including interpreter start takes about
91–117 ms, well inside the 0.75 s per-test cap. A worst-case batch of 17
open 120×120 grids (244,800 cells, the hidden-test ceiling) takes about
185–190 ms end to end.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
