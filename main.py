import os
import sys

_CODE_TABLE = bytes(1 if i == 35 else 0 for i in range(256))  # "#" -> 1


def solve_maze(data):
    # data: bytes of one maze, rows joined by b"\n", no trailing newline.
    nl = data.find(b"\n")
    cols = nl if nl >= 0 else len(data)
    rows = data.count(b"\n") + 1
    s_pos = data.find(b"S")
    e_pos = data.find(b"E")
    s_row, s_col = divmod(s_pos, cols + 1)
    e_row, e_col = divmod(e_pos, cols + 1)
    if b"#" not in data:
        return abs(s_row - e_row) + abs(s_col - e_col)

    # Padded grid: one wall border all round, so neighbour offsets
    # never wrap and need no bounds checks. Cell codes in the bytearray:
    # 1 = wall, 0 = open and unvisited, 2 = reached from S, 3 = from E.
    stride = cols + 2
    grid = bytearray(b"\x01" * (stride * (rows + 2)))
    # One C-speed translate turns the whole maze into 1/0 cell codes
    # (newlines become 0 too and are skipped by the row slicing).
    coded = data.translate(_CODE_TABLE)
    src = 0
    for r in range(rows):
        base = (r + 1) * stride + 1
        grid[base:base + cols] = coded[src:src + cols]
        src += cols + 1

    start = (s_row + 1) * stride + s_col + 1
    goal = (e_row + 1) * stride + e_col + 1
    dist = [[-1] * len(grid), [-1] * len(grid)]
    grid[start] = 2
    grid[goal] = 3
    dist[0][start] = 0
    dist[1][goal] = 0
    frontiers = [[start], [goal]]
    depths = [0, 0]
    offsets = (-stride, stride, -1, 1)

    # Bidirectional BFS, one level at a time, always expanding the
    # smaller frontier. A meeting is found when a step lands on a cell
    # the other side has already reached; the first level that meets
    # gives the shortest path because levels grow in distance order
    # and the other side's recorded distance is exact.
    while frontiers[0] and frontiers[1]:
        side = 0 if len(frontiers[0]) <= len(frontiers[1]) else 1
        other = 1 - side
        mark = side + 2
        other_mark = other + 2
        depth = depths[side] + 1
        depths[side] = depth
        dist_side = dist[side]
        dist_other = dist[other]
        nxt = []
        append = nxt.append
        best = -1
        for cell in frontiers[side]:
            for off in offsets:
                nb = cell + off
                code = grid[nb]
                if code == 0:
                    grid[nb] = mark
                    dist_side[nb] = depth
                    append(nb)
                elif code == other_mark:
                    total = depth + dist_other[nb]
                    if best < 0 or total < best:
                        best = total
        if best >= 0:
            return best
        frontiers[side] = nxt
    return -1


def main():
    in_dir = "/input"
    names = []
    if os.path.isdir(in_dir):
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    if names:
        os.makedirs("/output", exist_ok=True)
        for name in names:
            with open(os.path.join(in_dir, name), "rb") as fh:
                raw = fh.read()
            answers = [str(solve_maze(m)) for m in raw.strip().split(b"\n\n")]
            out_name = name[:-3] + ".out"
            with open(os.path.join("/output", out_name), "w") as fh:
                fh.write("\n".join(answers) + "\n")
    else:
        raw = sys.stdin.buffer.read()
        if raw.strip():
            answers = [str(solve_maze(m)) for m in raw.strip().split(b"\n\n")]
            sys.stdout.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
