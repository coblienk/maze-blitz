"""64-Maze Blitz solver: fewest steps from 'S' to 'E' per maze, or -1.

Reads the batch from /input/<id>.in, writes answers to /output/<id>.out.
Standard input/output are not used (the grader closes stdin).

Algorithm: bidirectional breadth-first search. Two frontiers expand one
layer at a time, strictly alternating, over one flat grid padded with
walls; a bytearray holds one bit per side (1 = reached from 'S', 2 = reached
from 'E'). The first time a generated cell is already reached from the
other side, the answer is the sum of the two sides' current depths:
with strictly alternating layers no shorter path can still be undiscovered,
so that sum is the shortest distance. If either frontier empties, 'E'
cannot be reached. Flat indices only (no (row, col) pairs, no dicts or
sets), so the inner loop stays cheap.
"""

import os

# Under the docker/server sandbox /input and /output are real mounts; under
# the process driver (grade-local --driver process) they are passed as env
# vars pointing at per-case temp dirs. The server sets both vars to the
# mount paths on every driver, so reading them with a fallback is exact.
INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
WALL = 35  # ord('#')


def solve_maze(rows, r_count, c_count):
    """rows: list of bytes, each exactly c_count long. Returns min steps or -1."""
    w = c_count + 2
    # Flat grid padded with walls on all sides, so neighbours never leave it.
    g = bytearray(b"#" * ((r_count + 2) * w))
    for r in range(r_count):
        row = rows[r]
        g[(r + 1) * w + 1:(r + 1) * w + 1 + c_count] = row
    start = g.index(83)  # ord('S')
    goal = g.index(69)   # ord('E')

    seen = bytearray(len(g))
    seen[start] = 1
    seen[goal] = 2
    fs = [start]
    fe = [goal]
    ds = 0
    de = 0
    while fs and fe:
        ds += 1
        nxt = []
        append = nxt.append
        for cell in fs:
            n = cell - w
            v = seen[n]
            if v == 0:
                if g[n] != WALL:
                    seen[n] = 1
                    append(n)
            elif v & 2:
                return ds + de
            n = cell + w
            v = seen[n]
            if v == 0:
                if g[n] != WALL:
                    seen[n] = 1
                    append(n)
            elif v & 2:
                return ds + de
            n = cell - 1
            v = seen[n]
            if v == 0:
                if g[n] != WALL:
                    seen[n] = 1
                    append(n)
            elif v & 2:
                return ds + de
            n = cell + 1
            v = seen[n]
            if v == 0:
                if g[n] != WALL:
                    seen[n] = 1
                    append(n)
            elif v & 2:
                return ds + de
        fs = nxt
        if not fs:
            break
        de += 1
        nxt = []
        append = nxt.append
        for cell in fe:
            n = cell - w
            v = seen[n]
            if v == 0:
                if g[n] != WALL:
                    seen[n] = 2
                    append(n)
            elif v & 1:
                return ds + de
            n = cell + w
            v = seen[n]
            if v == 0:
                if g[n] != WALL:
                    seen[n] = 2
                    append(n)
            elif v & 1:
                return ds + de
            n = cell - 1
            v = seen[n]
            if v == 0:
                if g[n] != WALL:
                    seen[n] = 2
                    append(n)
            elif v & 1:
                return ds + de
            n = cell + 1
            v = seen[n]
            if v == 0:
                if g[n] != WALL:
                    seen[n] = 2
                    append(n)
            elif v & 1:
                return ds + de
        fe = nxt
    return -1


def main():
    in_files = [f for f in os.listdir(INPUT_DIR) if f.endswith(".in")]
    in_files.sort()
    in_path = os.path.join(INPUT_DIR, in_files[0])
    case_id = in_files[0][:-3]
    with open(in_path, "rb") as fh:
        data = fh.read()
    lines = data.split(b"\n")
    t = int(lines[0])
    pos = 1
    answers = []
    for _ in range(t):
        r_count, c_count = lines[pos].split()
        r_count = int(r_count)
        c_count = int(c_count)
        pos += 1
        rows = lines[pos:pos + r_count]
        pos += r_count
        answers.append(str(solve_maze(rows, r_count, c_count)))
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, case_id + ".out"), "w") as fh:
        fh.write("\n".join(answers))
        fh.write("\n")


if __name__ == "__main__":
    main()
