# Maze Shortest Path Speedrun

Entry for make.fun bounty `u-anhtan7d123-maze-shortest-path-speedrun-3407a0fc`.

`main.py` solves every maze in the test file with a bitset breadth-first
search: the grid becomes one big integer where each bit is an open cell, and
each BFS layer is four shifts, an OR, and two ANDs. Returns the minimum
number of moves from S to G, or -1 when unreachable.

MIT licensed. Runs on Python 3.13, standard library only.
