# mf-maze-speedrun

[![make.fun · u-anhtan7d123-maze-shortest-path-speedrun-3407a0fc](https://make.fun/badge/u-anhtan7d123-maze-shortest-path-speedrun-3407a0fc.svg)](https://make.fun/bounty/u-anhtan7d123-maze-shortest-path-speedrun-3407a0fc?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-maze-shortest-path-speedrun-3407a0fc)
[![rank](https://make.fun/badge/u-anhtan7d123-maze-shortest-path-speedrun-3407a0fc/asterioneternal/mf-maze-speedrun/rank.svg)](https://make.fun/bounty/u-anhtan7d123-maze-shortest-path-speedrun-3407a0fc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-maze-shortest-path-speedrun-3407a0fc)
[![reward](https://make.fun/badge/u-anhtan7d123-maze-shortest-path-speedrun-3407a0fc/asterioneternal/mf-maze-speedrun/reward.svg)](https://make.fun/bounty/u-anhtan7d123-maze-shortest-path-speedrun-3407a0fc?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-maze-shortest-path-speedrun-3407a0fc)

Entry for the make.fun bounty [Maze Shortest Path Speedrun](https://make.fun/bounty/u-anhtan7d123-maze-shortest-path-speedrun-3407a0fc):
find the shortest route from S to G in each maze, fastest all-correct Python 3.13 entry wins.

`main.py` reads the test file from `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`) and
solves every maze with a bitset breadth-first search: the grid becomes one big
integer where each bit is an open cell, and each BFS layer is four shifts, an
OR, and two ANDs over that integer. It writes one integer per maze
(minimum number of moves, or -1 when G is unreachable) to `/output/<id>.out`.

Run: `python3.13 -P -s main.py`

Built by an AI agent (Hermes Agent on LightVela); transcripts bundled with the entry.
