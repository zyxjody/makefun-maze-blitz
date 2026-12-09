from os import listdir

BITS = bytes.maketrans(b".#SE\n", b"10110")
REMAIN = bytes.maketrans(b"10", bytes([0, 1]))


def cell_solve(grid, stride, fa, fb, da, db):
    while fa and fb:
        if len(fa) <= len(fb):
            if len(fa) == 1:
                cell = fa[0]
                while True:
                    da += 1
                    nxt = 0
                    cnt = 0
                    n = cell - 1
                    v = grid[n]
                    if v == 0:
                        nxt = n
                        cnt = 1
                    elif v == 3:
                        return da + db
                    n = cell + 1
                    v = grid[n]
                    if v == 0:
                        nxt = n
                        cnt += 1
                    elif v == 3:
                        return da + db
                    n = cell - stride
                    v = grid[n]
                    if v == 0:
                        nxt = n
                        cnt += 1
                    elif v == 3:
                        return da + db
                    n = cell + stride
                    v = grid[n]
                    if v == 0:
                        nxt = n
                        cnt += 1
                    elif v == 3:
                        return da + db
                    if cnt == 0:
                        return -1
                    if cnt > 1:
                        fa = []
                        for n in (cell - 1, cell + 1, cell - stride, cell + stride):
                            if grid[n] == 0:
                                grid[n] = 2
                                fa.append(n)
                        break
                    cell = nxt
                    grid[cell] = 2
                continue
            da += 1
            new = []
            add = new.append
            for cell in fa:
                n = cell - 1
                v = grid[n]
                if v == 0:
                    grid[n] = 2
                    add(n)
                elif v == 3:
                    return da + db
                n = cell + 1
                v = grid[n]
                if v == 0:
                    grid[n] = 2
                    add(n)
                elif v == 3:
                    return da + db
                n = cell - stride
                v = grid[n]
                if v == 0:
                    grid[n] = 2
                    add(n)
                elif v == 3:
                    return da + db
                n = cell + stride
                v = grid[n]
                if v == 0:
                    grid[n] = 2
                    add(n)
                elif v == 3:
                    return da + db
            fa = new
        else:
            if len(fb) == 1:
                cell = fb[0]
                while True:
                    db += 1
                    nxt = 0
                    cnt = 0
                    n = cell - 1
                    v = grid[n]
                    if v == 0:
                        nxt = n
                        cnt = 1
                    elif v == 2:
                        return da + db
                    n = cell + 1
                    v = grid[n]
                    if v == 0:
                        nxt = n
                        cnt += 1
                    elif v == 2:
                        return da + db
                    n = cell - stride
                    v = grid[n]
                    if v == 0:
                        nxt = n
                        cnt += 1
                    elif v == 2:
                        return da + db
                    n = cell + stride
                    v = grid[n]
                    if v == 0:
                        nxt = n
                        cnt += 1
                    elif v == 2:
                        return da + db
                    if cnt == 0:
                        return -1
                    if cnt > 1:
                        fb = []
                        for n in (cell - 1, cell + 1, cell - stride, cell + stride):
                            if grid[n] == 0:
                                grid[n] = 3
                                fb.append(n)
                        break
                    cell = nxt
                    grid[cell] = 3
                continue
            db += 1
            new = []
            add = new.append
            for cell in fb:
                n = cell - 1
                v = grid[n]
                if v == 0:
                    grid[n] = 3
                    add(n)
                elif v == 2:
                    return da + db
                n = cell + 1
                v = grid[n]
                if v == 0:
                    grid[n] = 3
                    add(n)
                elif v == 2:
                    return da + db
                n = cell - stride
                v = grid[n]
                if v == 0:
                    grid[n] = 3
                    add(n)
                elif v == 2:
                    return da + db
                n = cell + stride
                v = grid[n]
                if v == 0:
                    grid[n] = 3
                    add(n)
                elif v == 2:
                    return da + db
            fb = new
    return -1


def switch_to_cell(seg, stride, remaining, fa, fb, da, db):
    size = len(seg)
    bits = bin(remaining)[2:].zfill(size).encode()
    grid = bytearray(b"\x01" * stride)
    grid += bits.translate(REMAIN)
    grid += b"\x01" * stride
    top = size - 1
    cells_a = []
    while fa:
        bit = (fa & -fa).bit_length() - 1
        cell = top - bit + stride
        grid[cell] = 2
        cells_a.append(cell)
        fa ^= 1 << bit
    cells_b = []
    while fb:
        bit = (fb & -fb).bit_length() - 1
        cell = top - bit + stride
        grid[cell] = 3
        cells_b.append(cell)
        fb ^= 1 << bit
    return cell_solve(grid, stride, cells_a, cells_b, da, db)


def solve(seg, cols):
    stride = cols + 1
    start = seg.find(83)
    goal = seg.find(69)
    diff = start - goal
    if diff == 1 or diff == -1 or diff == stride or diff == -stride:
        return 1
    remaining = int(seg.translate(BITS), 2)
    top = len(seg) - 1
    fa = 1 << (top - start)
    fb = 1 << (top - goal)
    remaining ^= fa | fb
    da = db = 0
    while da < 24:
        raw = (fa << 1) | (fa >> 1) | (fa << stride) | (fa >> stride)
        da += 1
        if raw & fb:
            return da + db
        fa = raw & remaining
        remaining ^= fa
        if not fa:
            return -1
        raw = (fb << 1) | (fb >> 1) | (fb << stride) | (fb >> stride)
        db += 1
        if raw & fa:
            return da + db
        fb = raw & remaining
        remaining ^= fb
        if not fb:
            return -1
        if da == 8:
            if fa.bit_count() <= 1 or fb.bit_count() <= 1:
                return switch_to_cell(seg, stride, remaining, fa, fb, da, db)
        elif da == 24:
            if fa.bit_count() <= 2 or fb.bit_count() <= 2:
                return switch_to_cell(seg, stride, remaining, fa, fb, da, db)
    sr, sc = divmod(start, stride)
    er, ec = divmod(goal, stride)
    if ((sr + sc) & 1) == ((er + ec) & 1):
        raw = (fb << 1) | (fb >> 1) | (fb << stride) | (fb >> stride)
        db += 1
        if raw & fa:
            return da + db
        fb = raw & remaining
        remaining ^= fb
        if not fb:
            return -1
    frontier = fa | fb
    total = da + db
    while frontier:
        raw = (
            (frontier << 1)
            | (frontier >> 1)
            | (frontier << stride)
            | (frontier >> stride)
        )
        if raw & frontier:
            return total + 1
        frontier = raw & remaining
        remaining ^= frontier
        total += 2
    return -1


def main():
    name = listdir("/input")[0]
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    pos = data.find(10)
    count = int(data[:pos])
    pos += 1
    answers = []
    for _ in range(count):
        nl = data.find(10, pos)
        sp = data.find(32, pos, nl)
        rows = int(data[pos:sp])
        cols = int(data[sp + 1:nl])
        pos = nl + 1
        size = rows * (cols + 1)
        answers.append(str(solve(data[pos:pos + size], cols)))
        pos += size
    with open("/output/" + name[:-2] + "out", "w") as fh:
        fh.write("\n".join(answers) + "\n")


main()
