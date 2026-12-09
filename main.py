"""64-Maze Blitz: fastest Python BFS maze solver.

Reads a batch of mazes (stdin, or /input/<id>.in under the grader) and
writes the minimum 4-directional step count from 'S' to 'E' per maze,
or -1 when unreachable. One line per maze.

Speed: flat padded grid (wall border kills bounds checks), BFS over a
list queue with visited cells marked as walls in the grid itself,
level-by-level step counting. Pure stdlib, no network, deterministic.
"""

import os
import sys

WALL = 35  # ord('#')


def solve_batch(data):
    """Solve one batch (bytes) -> list of ints, one per maze."""
    toks = data.split()
    if not toks:
        return []
    t = int(toks[0])
    pos = 1
    out = []
    for _ in range(t):
        r = int(toks[pos])
        c = int(toks[pos + 1])
        pos += 2
        rows = toks[pos:pos + r]
        pos += r
        out.append(_solve_maze(rows, r, c))
    return out


def _solve_maze(rows, r, c):
    w = c + 2
    # Padded grid: wall border, so neighbour lookups never leave the grid
    # and never wrap across a row edge.
    grid = bytearray(b'#' * w)
    for row in rows:
        grid += b'#'
        grid += row
        grid += b'#'
    grid += b'#' * w
    grid = bytes(grid)

    start = grid.find(b'S')
    end = grid.find(b'E')
    if start < 0 or end < 0:
        return -1
    if start == end:
        return 0

    grid = bytearray(grid)
    grid[start] = WALL  # mark visited in the grid itself: one check per move
    q = [start]
    append = q.append
    head = 0
    steps = 0
    n = len(q)
    while head < n:
        level_end = n
        while head < level_end:
            cur = q[head]
            head += 1
            if cur == end:
                return steps
            nxt = cur - 1
            if grid[nxt] != WALL:
                grid[nxt] = WALL
                append(nxt)
                n += 1
            nxt = cur + 1
            if grid[nxt] != WALL:
                grid[nxt] = WALL
                append(nxt)
                n += 1
            nxt = cur - w
            if grid[nxt] != WALL:
                grid[nxt] = WALL
                append(nxt)
                n += 1
            nxt = cur + w
            if grid[nxt] != WALL:
                grid[nxt] = WALL
                append(nxt)
                n += 1
        steps += 1
    return -1


def main():
    in_dir = '/input'
    try:
        names = sorted(n for n in os.listdir(in_dir) if n.endswith('.in'))
    except OSError:
        names = []
    if names:
        # Grader mode: one .in per test, answers to /output/<id>.out.
        os.makedirs('/output', exist_ok=True)
        for name in names:
            with open(os.path.join(in_dir, name), 'rb') as fh:
                answers = solve_batch(fh.read())
            out_id = name[:-3] + '.out'
            with open(os.path.join('/output', out_id), 'w') as fh:
                fh.write('\n'.join(str(a) for a in answers))
                fh.write('\n')
    else:
        # Pipe mode: stdin in, answers on stdout (public sample check).
        answers = solve_batch(sys.stdin.buffer.read())
        sys.stdout.write('\n'.join(str(a) for a in answers))
        if answers:
            sys.stdout.write('\n')


if __name__ == '__main__':
    main()
