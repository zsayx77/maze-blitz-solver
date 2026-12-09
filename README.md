# Maze Blitz — fastest exact shortest-path solver for 64 grid mazes

Entry for make.fun "64-Maze Blitz: Fastest Python Solver Wins"
(`u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142`).

`main.py` (Python 3.13, stdlib only) reads a batch of mazes from
`/input/<id>.in` and writes one minimum-step answer per maze to
`/output/<id>.out` (or stdin/stdout when no `/input` file exists, as in
the brief's sample check).

Per maze it runs a bidirectional breadth-first search over a flat grid
padded with walls, layer by layer, always expanding the smaller
frontier. Walls are pre-marked in the visited maps so each neighbour
test is a single byte lookup; depths live in zero-initialised
unsigned-short arrays. The search stops as soon as the best meeting
distance found can no longer be beaten. That makes it fast on open
grids (about half the cells of a one-sided search) and near-instant on
mazes where one end is shut inside a small walled pocket.

## Measured

- Public examples shipped in the kit: 3/3 PASS, byte-identical to the
  reference outputs; the 40-maze practice test (~212,000 cells) runs in
  ~0.05 s wall on this machine, Python's start included.
- Differential test: 240 generated batches (open grids, random walls,
  serpentine corridors, perfect/braided mazes, rooms, walled pockets,
  edge cases) — all answers identical to a plain reference BFS.

## Run it

```sh
python3 main.py < sample.txt
```

For grading, place the batch at `/input/<id>.in` and read the answers
from `/output/<id>.out`.
