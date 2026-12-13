"""Verify all level-five quaternion frames using only matrices over F5."""
import sys
from collections import Counter
from itertools import product

E = (1, 0, 0, 1)
L = (1, 1, 0, 1)
R = (1, 0, 1, 1)


def require(ok, why):
    if not ok:
        print("FAIL:", why)
        sys.exit(1)


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return ((a*e+b*g) % 5, (a*f+b*h) % 5, (c*e+d*g) % 5, (c*f+d*h) % 5)


def inv(x):
    a, b, c, d = x
    return d, -b % 5, -c % 5, a


def neg(x):
    return tuple(-v % 5 for v in x)


def change(x, g):
    return mul(mul(inv(g), x), g)


def order(x):
    a = E
    for n in range(1, 121):
        a = mul(a, x)
        if a == E:
            return n
    raise ValueError(x)


def support(p):
    a, b = p
    return frozenset(y for x in (E, a, b, mul(a, b)) for y in (x, neg(x)))


def nielsen(p, g):
    a, b = p
    return (a, mul(a, b)) if g == L else (mul(a, b), b)


def step(p, g, active):
    a, b = nielsen(p, g)
    return (change(a, g), change(b, g)) if active else (a, b)


def orbit(p, active):
    seen = {p}
    todo = [p]
    while todo:
        x = todo.pop()
        for g in (L, R):
            y = step(x, g, active)
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return seen


def move(p, word):
    for g in word:
        p = step(p, g, True)
    return p


def comm(p, q):
    x, y = mul(p[0], q[0]), mul(p[1], q[1])
    return mul(mul(x, y), mul(inv(x), inv(y)))


def returned(p, q):
    return all(y in (x, neg(x)) for x, y in zip(p, q))


def main():
    require(sys.argv[1:] in ([], ["--omit-transport"]), "arguments")
    group = {x for x in product(range(5), repeat=4) if (x[0]*x[3]-x[1]*x[2]) % 5 == 1}
    roots = [x for x in group if mul(x, x) == neg(E)]
    frames = {(a, b) for a in roots for b in roots if mul(a, b) == neg(mul(b, a))}
    hs = {p: support(p) for p in frames}
    surfaces = set(hs.values())
    require((len(group), len(frames), len(surfaces)) == (120, 120, 5), "frame set")
    for h in surfaces:
        require(len(h) == 8 and {mul(x, y) for x in h for y in h} == h, "subgroup")
        fibre = {p for p in frames if hs[p] == h}
        require(len(fibre) == 24 and orbit(min(fibre), False) == fibre, "ordinary orbit")
    active = not sys.argv[1:]
    reached = orbit(min(frames), active)
    require(reached == frames, "combined orbit has %d of 120 frames" % len(reached))
    for g in (L, R):
        require({step(p, g, True) for p in frames} == frames, "permutation")
    print("DECISIVE: frames 120 supports 5 ordinary 24 combined 120")

    # Both letter actions have twentieth power one. Positive words implement inverses.
    write = (L,)*4
    probe = (L,)*16 + (R,)*4 + (L,)*16
    table = {}
    for p in frames:
        for g in (L, R):
            require(move(p, (g,)*20) == p, "period")
        row = []
        for t in range(5):
            x = move(p, write*t)
            require(move(x, write*(5-t)) == p, "undo write")
            y = move(x, probe)
            require(move(y, probe) == x, "undo interrogation")
            bit = returned(x, y)
            require(bit == (hs[x] == hs[y]), "endpoint test")
            row.append(bit)
        require(sum(row) == 1, "one return")
        require(table.setdefault(hs[p], row) == row, "frame dependence")
        require(len({hs[move(p, write*t)] for t in range(5)}) == 5, "writer")
    require(len({tuple(row) for row in table.values()}) == 5, "separation")
    for g in group:
        for p in frames:
            # Independently carry the probe matrix as well as the incoming pair.
            h = (0, 1, 4, 0)
            q = tuple(change(x, g) for x in p)
            carried = tuple(change(x, change(h, g)) for x in q)
            require(carried == tuple(change(x, g) for x in move(p, probe)), "carry probe")
            require(returned(q, carried) == returned(p, move(p, probe)), "change of frame")
    print("DECISIVE: writer period 5 return patterns 5 probe square identity")

    classes = {a: min(change(a, g) for g in group) for a in group}
    bins = Counter()
    for p, q in product(frames, repeat=2):
        c = comm(p, q)
        require((c in (E, neg(E))) == (hs[p] == hs[q]), "central criterion")
        bins[classes[c]] += 1
        for g in (L, R):
            after = comm(step(p, g, True), step(q, g, True))
            require(classes[c] == classes[after], "common transport")
    counts = sorted((order(c), n) for c, n in bins.items())
    require(counts == [(1, 1920), (2, 960), (4, 1920), (6, 5760),
                       (10, 1920), (10, 1920)], "conjugacy counts %r" % counts)
    print("DECISIVE: class counts by order", " ".join("%d=%d" % pair for pair in counts))


if __name__ == "__main__":
    main()
