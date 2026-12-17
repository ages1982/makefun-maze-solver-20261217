# Fastest maze shortest-path solver (Python 3.13, standard library only).
# Bidirectional level-by-level BFS over a wall-padded byte grid: the
# smaller frontier expands each round, visited cells are marked in the
# grid itself (1 from S, 2 from E), and per-side distance lists let a
# meeting edge price the whole path. No deque, no tuples, no bounds
# checks -- the padding is the bounds check. A wall-free maze answers
# its Manhattan distance at once.
import os


def solve(data):
    out = []
    append = out.append
    for maze in data.split(b"\n\n"):
        if not maze:
            continue
        rows = maze.split(b"\n")
        if not rows[-1]:
            rows.pop()
        c = len(rows[0])
        s = maze.find(83)  # S
        e = maze.find(69)  # E
        sr, sc = divmod(s, c + 1)
        er, ec = divmod(e, c + 1)
        if 35 not in maze:  # no walls: Manhattan distance
            append(str(abs(sr - er) + abs(sc - ec)))
            continue
        w = c + 2
        grid = bytearray(b"#") * ((len(rows) + 2) * w)
        pos = w + 1
        for row in rows:
            grid[pos:pos + c] = row
            pos += w
        start = (sr + 1) * w + sc + 1
        goal = (er + 1) * w + ec + 1
        grid[start] = 1
        grid[goal] = 2
        n = len(grid)
        dist_s = [0] * n
        dist_e = [0] * n
        front_s = [start]
        front_e = [goal]
        ds = de = 0
        best = n + 1
        while front_s and front_e and ds + de + 1 < best:
            if len(front_s) <= len(front_e):
                ds += 1
                new = []
                add = new.append
                for p in front_s:
                    for q in (p - 1, p + 1, p - w, p + w):
                        v = grid[q]
                        if v == 46:  # '.'
                            grid[q] = 1
                            dist_s[q] = ds
                            add(q)
                        elif v == 2:
                            cand = ds + dist_e[q]
                            if cand < best:
                                best = cand
                front_s = new
            else:
                de += 1
                new = []
                add = new.append
                for p in front_e:
                    for q in (p - 1, p + 1, p - w, p + w):
                        v = grid[q]
                        if v == 46:
                            grid[q] = 2
                            dist_e[q] = de
                            add(q)
                        elif v == 1:
                            cand = de + dist_s[q]
                            if cand < best:
                                best = cand
                front_e = new
        append(str(best) if best <= n else "-1")
    return ("\n".join(out) + "\n").encode()


def main():
    names = []
    try:
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
    except OSError:
        pass
    if names:
        os.makedirs("/output", exist_ok=True)
        for name in names:
            with open("/input/" + name, "rb") as fh:
                data = fh.read()
            with open("/output/" + name[:-3] + ".out", "wb") as fh:
                fh.write(solve(data))
    else:
        import sys
        data = sys.stdin.buffer.read()
        if data:
            sys.stdout.buffer.write(solve(data))


if __name__ == "__main__":
    main()
