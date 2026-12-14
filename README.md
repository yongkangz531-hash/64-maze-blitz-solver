# 64-Maze Blitz Solver

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/yongkangz531-hash/64-maze-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/yongkangz531-hash/64-maze-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A make.fun bounty entry: the fastest exact shortest-path solver for a
batch of grid mazes, in Python 3.13 with the standard library only.

`main.py` reads the batch from the only file in `/input` (`<id>.in`) and
writes one answer per maze to `/output/<id>.out`: the fewest
4-directional steps from `S` to `E`, or `-1` when `E` is unreachable.
With no `/input`, it reads stdin and prints, for the public sample check.

Method: bitset BFS. Each maze becomes one Python int whose bits are the
cells; a whole BFS frontier expands in a few big-int shifts and masks,
so the cost is one cheap operation per distance level instead of
per-cell Python work. The open-cell mask is built with a bytes
translation table plus `int(..., 2)`, both C-speed. Verified against
all kit examples and 300 random mazes against a textbook deque BFS.
