#!/usr/bin/env python3
"""64-Maze Blitz: fastest exact shortest-path solver for batches of grid mazes.

Reads the batch from /input/<id>.in and writes one shortest-path length per
maze to /output/<id>.out. When no /input file exists (the brief's sample
check), it reads stdin and writes stdout instead.

Method: bidirectional breadth-first search over a flat grid padded with
walls, layer by layer, always expanding the smaller frontier. Walls are
pre-marked in the visited maps, so each neighbour test is a single byte
lookup; depths live in zero-initialised unsigned-short arrays. The search
stops as soon as the best meeting distance found can no longer be beaten:
any meeting not yet seen joins a node at least as deep as the current
frontier on each side, so it is at least d_s + d_e + 1 long.
"""

import os
import sys
from array import array

_WALL = bytes(1 if i == 35 else 0 for i in range(256))  # ord('#') == 35
_INF = 1 << 30


def _solve_maze(rows, R, C):
    W = C + 1
    g = b'#' * W + b'#' + b'#'.join(rows) + b'#' * W
    s = g.index(83)  # 'S'
    e = g.index(69)  # 'E'
    N = (R + 2) * W
    walls = g.translate(_WALL)
    vis_s = bytearray(walls)
    vis_e = bytearray(walls)
    vis_s[s] = 1
    vis_e[e] = 1
    dist_s = array('H', bytes(2 * N))
    dist_e = array('H', bytes(2 * N))
    f_s = [s]
    f_e = [e]
    d_s = 0
    d_e = 0
    best = _INF
    while f_s and f_e:
        if len(f_s) <= len(f_e):
            nxt = []
            append = nxt.append
            d = d_s + 1
            for u in f_s:
                v = u - 1
                if not vis_s[v]:
                    vis_s[v] = 1
                    dist_s[v] = d
                    if vis_e[v]:
                        b = d + dist_e[v]
                        if b < best:
                            best = b
                    append(v)
                v = u + 1
                if not vis_s[v]:
                    vis_s[v] = 1
                    dist_s[v] = d
                    if vis_e[v]:
                        b = d + dist_e[v]
                        if b < best:
                            best = b
                    append(v)
                v = u - W
                if not vis_s[v]:
                    vis_s[v] = 1
                    dist_s[v] = d
                    if vis_e[v]:
                        b = d + dist_e[v]
                        if b < best:
                            best = b
                    append(v)
                v = u + W
                if not vis_s[v]:
                    vis_s[v] = 1
                    dist_s[v] = d
                    if vis_e[v]:
                        b = d + dist_e[v]
                        if b < best:
                            best = b
                    append(v)
            f_s = nxt
            d_s = d
        else:
            nxt = []
            append = nxt.append
            d = d_e + 1
            for u in f_e:
                v = u - 1
                if not vis_e[v]:
                    vis_e[v] = 1
                    dist_e[v] = d
                    if vis_s[v]:
                        b = d + dist_s[v]
                        if b < best:
                            best = b
                    append(v)
                v = u + 1
                if not vis_e[v]:
                    vis_e[v] = 1
                    dist_e[v] = d
                    if vis_s[v]:
                        b = d + dist_s[v]
                        if b < best:
                            best = b
                    append(v)
                v = u - W
                if not vis_e[v]:
                    vis_e[v] = 1
                    dist_e[v] = d
                    if vis_s[v]:
                        b = d + dist_s[v]
                        if b < best:
                            best = b
                    append(v)
                v = u + W
                if not vis_e[v]:
                    vis_e[v] = 1
                    dist_e[v] = d
                    if vis_s[v]:
                        b = d + dist_s[v]
                        if b < best:
                            best = b
                    append(v)
            f_e = nxt
            d_e = d
        if best <= d_s + d_e + 1:
            break
    return -1 if best == _INF else best


def solve(data):
    toks = data.split()
    t = int(toks[0])
    pos = 1
    out = []
    append = out.append
    for _ in range(t):
        R = int(toks[pos])
        C = int(toks[pos + 1])
        pos += 2
        rows = toks[pos:pos + R]
        pos += R
        append(str(_solve_maze(rows, R, C)))
    return '\n'.join(out) + '\n'


def main():
    in_path = None
    try:
        for name in os.listdir('/input'):
            if name.endswith('.in'):
                in_path = '/input/' + name
                break
    except OSError:
        pass
    if in_path is not None:
        with open(in_path, 'rb') as f:
            data = f.read()
        res = solve(data)
        os.makedirs('/output', exist_ok=True)
        out_path = '/output/' + os.path.basename(in_path)[:-3] + '.out'
        with open(out_path, 'wb') as f:
            f.write(res.encode())
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == '__main__':
    main()
