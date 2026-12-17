[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/ages1982/makefun-maze-solver-20261217/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/ages1982/makefun-maze-solver-20261217/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

# Two Frontiers, One Byte Grid

Fastest Python maze shortest-path solver: bidirectional level BFS over a wall-padded byte grid, smaller frontier first, visited marked in the grid, Manhattan shortcut when a maze has no walls. A dependency-free Python 3.13 program (`main.py`) reads the
mazes of one test file (grids of `#`, `.`, one `S`, one `E`, separated
by one empty line) and writes, per maze, the fewest 4-direction moves
from `S` to `E`, or `-1` when `E` cannot be reached. The search is a
bidirectional level-by-level breadth-first search over a wall-padded
byte grid: the smaller frontier expands each round, visited cells are
marked in the grid itself, and a wall-free maze answers its Manhattan
distance at once.

## Run it

With case files present it reads every `/input/<id>.in` and writes
`/output/<id>.out`. Otherwise it reads stdin:

```sh
printf '#####\n#S.E#\n#####\n\n#####\n#S#E#\n#####\n' | python3 main.py
# 2
# -1
```
