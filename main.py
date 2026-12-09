import os
import sys

# '#' -> 1 (wall), every other byte -> 0 (open). Used to build the
# distance/visited arrays at C speed via bytes.translate.
_TAB = bytes(1 if i == 35 else 0 for i in range(256))


def _solve_one(grid, s, e, W):
    """Shortest 4-way path from s to e on a padded flat grid.

    grid: bytes of length (R+2)*(C+2), padded with '#'.
    W: padded row width (C+2).
    dist encoding: 0 = unvisited open, 1 = wall,
    >1 = reached from S (value is distance + 2),
    <0 = reached from E (value is -(distance + 2)).

    Bidirectional BFS, one layer per side per round, S first.
    Returning on the first meeting is exact here: with both sides
    expanded layer by layer in lockstep, any meeting found in a
    round has value equal to the true shortest distance (a shorter
    path's middle node would have been met in an earlier round).
    """
    dist = list(grid.translate(_TAB))
    dist[s] = 2
    dist[e] = -2
    fs = [s]
    fe = [e]
    ds = 0
    de = 0
    while fs and fe:
        # Expand S one layer: new cells are at distance ds + 1.
        nxt = []
        ap = nxt.append
        nd = ds + 3
        for cur in fs:
            nb = cur - 1
            dv = dist[nb]
            if dv < 1:
                if dv:
                    return ds - dv - 1
                dist[nb] = nd
                ap(nb)
            nb = cur + 1
            dv = dist[nb]
            if dv < 1:
                if dv:
                    return ds - dv - 1
                dist[nb] = nd
                ap(nb)
            nb = cur - W
            dv = dist[nb]
            if dv < 1:
                if dv:
                    return ds - dv - 1
                dist[nb] = nd
                ap(nb)
            nb = cur + W
            dv = dist[nb]
            if dv < 1:
                if dv:
                    return ds - dv - 1
                dist[nb] = nd
                ap(nb)
        fs = nxt
        ds += 1
        if not fs:
            break
        # Expand E one layer: new cells are at distance de + 1.
        nxt = []
        ap = nxt.append
        nd = -(de + 3)
        for cur in fe:
            nb = cur - 1
            dv = dist[nb]
            if dv == 0:
                dist[nb] = nd
                ap(nb)
            elif dv > 1:
                return de + dv - 1
            nb = cur + 1
            dv = dist[nb]
            if dv == 0:
                dist[nb] = nd
                ap(nb)
            elif dv > 1:
                return de + dv - 1
            nb = cur - W
            dv = dist[nb]
            if dv == 0:
                dist[nb] = nd
                ap(nb)
            elif dv > 1:
                return de + dv - 1
            nb = cur + W
            dv = dist[nb]
            if dv == 0:
                dist[nb] = nd
                ap(nb)
            elif dv > 1:
                return de + dv - 1
        fe = nxt
        de += 1
    return -1


def solve(data):
    toks = data.split()
    if not toks:
        return b""
    t = int(toks[0])
    out = []
    ap = out.append
    i = 1
    n = len(toks)
    for _ in range(t):
        if i + 1 >= n:
            break
        R = int(toks[i])
        C = int(toks[i + 1])
        i += 2
        rows = toks[i:i + R]
        i += R
        W = C + 2
        pad = b"#" * W
        grid = pad + b"".join(b"#" + r + b"#" for r in rows) + pad
        s = grid.find(b"S")
        e = grid.find(b"E")
        if s < 0 or e < 0:
            ap("-1")
        else:
            ap(str(_solve_one(grid, s, e, W)))
    return ("\n".join(out) + "\n").encode() if out else b""


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        res = solve(data)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
            f.write(res)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
