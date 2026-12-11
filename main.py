#!/usr/bin/env python3
"""64-Maze Blitz: fastest exact solver for batches of mazes.

Reads a batch of mazes from /input/<id>.in and writes one shortest-path
length per maze to /output/<id>.out (file I/O is the primary path; when
/input is absent it falls back to stdin/stdout for local testing, and
explicit input/output paths may be passed as argv[1]/argv[2]).

Algorithm: bidirectional breadth-first search over a flat grid padded
with walls.  Both frontiers expand level by level, always expanding the
smaller frontier first; the search stops as soon as the two frontiers
touch (a shortest path is then known) or as soon as either frontier is
exhausted (unreachable -- and the side that dies first ends the search,
so a start or exit sealed in a small pocket costs only the pocket).
The padded grid removes all bounds checks: every neighbour index is
valid and a wall cell simply blocks the step.
"""

import os
import sys

WALL = 35  # ord('#')
START = 83  # ord('S')
EXIT = 69  # ord('E')


def solve_maze(grid, w, n, s, e):
    """Shortest path length from s to e on flat padded grid, or -1.

    One signed distance array: 0 = unvisited, +d = reached from S at
    distance d - 1, -d = reached from E at distance d - 1.  Neighbours
    are unrolled (no per-cell tuple) and the wall test comes first so
    already-visited neighbours cost a single list lookup.
    """
    dist = [0] * n
    dist[s] = 1
    dist[e] = -1
    front_s = [s]
    front_e = [e]
    # Level-synchronous bidirectional BFS, smaller frontier first.
    while front_s and front_e:
        if len(front_s) <= len(front_e):
            nxt = []
            append = nxt.append
            for u in front_s:
                du = dist[u]
                nd = du + 1
                v = u - 1
                if grid[v] != WALL:
                    dv = dist[v]
                    if dv == 0:
                        dist[v] = nd
                        append(v)
                    elif dv < 0:
                        return du - dv - 1
                v = u + 1
                if grid[v] != WALL:
                    dv = dist[v]
                    if dv == 0:
                        dist[v] = nd
                        append(v)
                    elif dv < 0:
                        return du - dv - 1
                v = u - w
                if grid[v] != WALL:
                    dv = dist[v]
                    if dv == 0:
                        dist[v] = nd
                        append(v)
                    elif dv < 0:
                        return du - dv - 1
                v = u + w
                if grid[v] != WALL:
                    dv = dist[v]
                    if dv == 0:
                        dist[v] = nd
                        append(v)
                    elif dv < 0:
                        return du - dv - 1
            front_s = nxt
        else:
            nxt = []
            append = nxt.append
            for u in front_e:
                du = dist[u]
                nd = du - 1
                v = u - 1
                if grid[v] != WALL:
                    dv = dist[v]
                    if dv == 0:
                        dist[v] = nd
                        append(v)
                    elif dv > 0:
                        return dv - du - 1
                v = u + 1
                if grid[v] != WALL:
                    dv = dist[v]
                    if dv == 0:
                        dist[v] = nd
                        append(v)
                    elif dv > 0:
                        return dv - du - 1
                v = u - w
                if grid[v] != WALL:
                    dv = dist[v]
                    if dv == 0:
                        dist[v] = nd
                        append(v)
                    elif dv > 0:
                        return dv - du - 1
                v = u + w
                if grid[v] != WALL:
                    dv = dist[v]
                    if dv == 0:
                        dist[v] = nd
                        append(v)
                    elif dv > 0:
                        return dv - du - 1
            front_e = nxt
    return -1


def solve_all(data):
    lines = data.split(b"\n")
    pos = 0
    t = int(lines[pos])
    pos += 1
    out = []
    append_out = out.append
    for _ in range(t):
        r, c = lines[pos].split()
        pos += 1
        r = int(r)
        c = int(c)
        w = c + 2
        n = (r + 2) * w
        grid = bytearray(b"#" * n)
        s = e = -1
        base = w + 1
        for row in range(r):
            line = lines[pos]
            pos += 1
            grid[base + row * w: base + row * w + c] = line
            si = line.find(START)
            if si >= 0:
                s = base + row * w + si
            ei = line.find(EXIT)
            if ei >= 0:
                e = base + row * w + ei
        append_out(str(solve_maze(grid, w, n, s, e)))
    return ("\n".join(out) + "\n").encode()


def main():
    in_path = out_path = None
    if len(sys.argv) >= 3:
        in_path, out_path = sys.argv[1], sys.argv[2]
    elif os.path.isdir("/input"):
        for name in os.listdir("/input"):
            if name.endswith(".in"):
                in_path = os.path.join("/input", name)
                stem = name[:-3]
                break
        if in_path is not None:
            os.makedirs("/output", exist_ok=True)
            out_path = os.path.join("/output", stem + ".out")
    if in_path is None:
        data = sys.stdin.buffer.read()
        sys.stdout.buffer.write(solve_all(data))
        return
    with open(in_path, "rb") as f:
        data = f.read()
    result = solve_all(data)
    with open(out_path, "wb") as f:
        f.write(result)


if __name__ == "__main__":
    main()
