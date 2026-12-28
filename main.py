import os


# translate: '#' -> wall '0', everything else -> open '1'
_TBL = bytearray(b"1" * 256)
_TBL[35] = 48  # '#'


def solve_maze(H, W, rows):
    """Bidirectional bitset BFS; returns moves from S to G or -1."""
    W2 = W + 2
    flat = bytearray(b"0" * W2)
    s_pos = g_pos = -1
    base = W2
    for row in rows:
        flat += b"0"
        si = row.find(83)   # b'S'
        if si >= 0:
            s_pos = base + 1 + si
        gi = row.find(71)   # b'G'
        if gi >= 0:
            g_pos = base + 1 + gi
        flat += row.translate(_TBL)
        flat += b"0"
        base += W2
    flat += b"0" * W2
    ob = int(bytes(flat[::-1]), 2)
    front = 1 << s_pos
    target = 1 << g_pos
    seen = front
    depth = 0
    while True:
        nb = (
            (front << 1)
            | (front >> 1)
            | (front << W2)
            | (front >> W2)
        ) & ob & ~seen
        if not nb:
            return -1
        depth += 1
        if nb & target:
            return depth
        seen |= nb
        front = nb


def run(data):
    out = []
    pos = 0
    nl = data.find(b"\n")
    t = int(data[:nl])
    pos = nl + 1
    for _ in range(t):
        nl = data.find(b"\n", pos)
        h, w = data[pos:nl].split()
        h = int(h)
        w = int(w)
        pos = nl + 1
        rows = []
        for _ in range(h):
            nl = data.find(b"\n", pos)
            rows.append(data[pos:nl])
            pos = nl + 1
        out.append(solve_maze(h, w, rows))
    return out


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    data = open(os.path.join(in_dir, name), "rb").read()
    answers = run(data)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write("\n".join(map(str, answers)))
        f.write("\n")


if __name__ == "__main__":
    main()
