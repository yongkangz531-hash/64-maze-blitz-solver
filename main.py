"""64-Maze Blitz: fastest exact shortest-path solver for grid mazes.

Reads the batch from the only file in /input (<id>.in) and writes one
answer per maze to /output/<id>.out: fewest 4-directional steps from S
to E, or -1 when E is unreachable.

Method: bitset BFS. Each maze becomes one Python int whose bits are the
cells (1 = open). A whole BFS frontier expands in a few big-int shifts
and masks, so a 120x120 maze costs one cheap operation per distance
level instead of per-cell Python work. The open mask is built with a
bytes translation table plus int(..., 2), both C-speed.
"""
import os
import sys

# '#' -> '0'; '.', 'S', 'E' -> '1' (every other byte is never present).
_TABLE = bytes.maketrans(b"# .SE", b"00111")


def solve(data: bytes) -> list:
    lines = data.split(b"\n")
    t = int(lines[0])
    answers = []
    i = 1
    for _ in range(t):
        r_s, c_s = lines[i].split()
        rows, cols = int(r_s), int(c_s)
        i += 1
        grid = b"".join(lines[i:i + rows])
        i += rows
        n = rows * cols
        open_mask = int(grid.translate(_TABLE), 2)
        start = 1 << (n - 1 - grid.index(83))   # 'S'
        target = 1 << (n - 1 - grid.index(69))  # 'E'
        # Column masks: bit for (row, 0) and (row, cols-1), every row.
        left = 0
        right = 0
        bit = 1 << (n - 1)
        step = 1 << (n - cols)
        for _ in range(rows):
            left |= bit
            right |= step
            bit >>= cols
            step >>= cols
        not_left = ~left
        not_right = ~right
        # Track the still-unvisited open cells instead of the visited
        # set: each level then costs one AND plus one XOR-clear, with
        # no fresh complement of a growing visited mask per level.
        unvisited = open_mask & ~start
        frontier = start
        dist = 0
        while frontier:
            if frontier & target:
                answers.append(dist)
                break
            frontier = (
                ((frontier & not_left) << 1)
                | ((frontier & not_right) >> 1)
                | (frontier << cols)
                | (frontier >> cols)
            ) & unvisited
            unvisited &= ~frontier
            dist += 1
        else:
            answers.append(-1)
    return answers


def main() -> None:
    try:
        name = os.listdir("/input")[0]
    except (FileNotFoundError, IndexError):
        # Local sample check: read stdin, print answers.
        data = sys.stdin.buffer.read()
        sys.stdout.write("\n".join(map(str, solve(data))) + "\n")
        return
    with open(os.path.join("/input", name), "rb") as fh:
        data = fh.read()
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", out_name), "w") as fh:
        fh.write("\n".join(map(str, solve(data))) + "\n")


if __name__ == "__main__":
    main()
