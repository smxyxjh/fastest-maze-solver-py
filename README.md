# Fastest Python 3.13 Maze Shortest-Path Solver

[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/smxyxjh/fastest-maze-solver-py/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/smxyxjh/fastest-maze-solver-py/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Original entry for the make.fun bounty above.

## Run

```bash
python3 main.py
```

Reads the mazes in `/input/<id>.in` (one empty line between mazes) and
writes one shortest-path length per maze to `/output/<id>.out`, or -1
when the exit is unreachable; with no input files it falls back to
stdin/stdout. The solver is a bidirectional breadth-first search over
a wall-padded byte grid, expanding the smaller frontier one level at
a time, with a Manhattan-distance shortcut for wall-free grids.
Python standard library only.
