"""Exact finite controls for marked relative actions and reciprocal schedules."""
from itertools import product
import sys

I = (1, 0, 0, 1)
L = (1, 1, 0, 1)
R = (1, 0, 1, 1)


def need(ok, msg):
    if not ok:
        sys.exit("FAIL: " + msg)


def red(g, m=5):
    return tuple(x % m for x in g)


def mul(g, h, m):
    a, b, c, d = g
    e, f, j, k = h
    return ((a*e+b*j) % m, (a*f+b*k) % m, (c*e+d*j) % m, (c*f+d*k) % m)


def inv(g):
    a, b, c, d = g
    return d, -b, -c, a


def power(g, n, m):
    h = I
    for _ in range(n):
        h = mul(h, g, m)
    return h


def conj(g, h, m):
    return mul(mul(g, h, m), inv(g), m)


def move(g, q, m):
    return frozenset(conj(g, h, m) for h in q)


def generated(gs, m):
    seen, todo = {I}, [I]
    while todo:
        g = todo.pop()
        for h in gs:
            k = mul(h, g, m)
            if k not in seen:
                seen.add(k)
                todo.append(k)
    return seen


def base(m):
    t, = [a for a in range(2, m, 5) if (a*a+1) % m == 0]
    i, j = (t, 0, 0, -t), (0, 1, -1, 0)
    k = mul(i, j, m)
    w = tuple(sum(row)*pow(2, -1, m) % m for row in zip(I, i, j, k))
    q = frozenset(red(tuple(s*a for a in h), m) for h in (i, j, k) for s in (1, -1))
    normal = generated([i, j, w], m)
    need(len(normal) == 24 and all(move(g, q, m) == q for g in normal), "normalizer")
    return q, normal


def coarse():
    group = generated([L, R], 5)
    o, _ = base(5)
    xs = {move(g, o, 5) for g in group}
    ps = {frozenset(power(g, j, 5) for j in range(5))
          for g in group if g != I and power(g, 5, 5) == I}
    need((len(group), len(xs), len(ps)) == (120, 5, 6), "coarse sizes")
    for p in ps:
        need(sum(move(g, p, 5) == p for g in group) == 20, "direction stabilizer")
    d = {(p, x, move(g, x, 5)): g for p in ps for x in xs for g in p}
    need(len(d) == 150, "regularity")
    for (p, x, y), g in d.items():
        for z in xs:
            need(mul(d[p, y, z], g, 5) == d[p, x, z], "composition")
        for h in (L, R):
            need(d[move(h, p, 5), move(h, x, 5), move(h, y, 5)] ==
                 conj(h, g, 5), "covariance")
    for x, y in product(xs, repeat=2):
        if x == y:
            continue
        hs = [h for h in group if h != I and power(h, 3, 5) == I and
              move(h, x, 5) == x and move(h, y, 5) == y]
        need(hs and all(move(g, x, 5) != y for g in group for h in hs
                        if conj(h, g, 5) == g), "order three obstruction")
    return group, xs, ps, d


def schedules(group, xs, ps, d, plant):
    coords = {}
    for p in ps:
        g = min(p - {I})
        for x in xs:
            row = [move(power(g, j, 5), x, 5) for j in range(5)]
            coords[p, x] = (row, {y: j for j, y in enumerate(row)})
            for y in xs:
                need(power(g, row.index(y), 5) == d[p, x, y], "chart mismatch")
    unrestricted, blank = set(), set()
    for mat in group:
        a, b, c, e = mat
        bad, bad_blank = False, False
        for x, y, z in product(xs, repeat=3):
            results = set()
            for p in ps:
                row, pos = coords[p, x]
                u, v = pos[y], pos[z]
                results.add((row[(a*u+b*v) % 5], row[(c*u+e*v) % 5]))
            if len(results) > 1:
                bad = True
                bad_blank |= z == x
                if plant and mat == L:
                    sys.exit("FAIL: a single shear depends on the direction")
        if not bad:
            unrestricted.add(mat)
        if not bad_blank:
            blank.add(mat)
    need(unrestricted == {I}, "unexpected universal action")
    need(len(blank) == 15 and {(a, c) for a, _, c, _ in blank} ==
         {(1, 0), (1, 1), (0, 1)}, "prepared columns")


def lifted(ps):
    o, _ = base(25)
    g25 = generated([L, R], 25)
    need(len(g25) == 15000, "lifted size")
    matches = {p: {move(g, o, 25): g for g in g25 if red(g) in p} for p in ps}
    need(all(len(row) == 625 for row in matches.values()), "lifted charts")
    universal = set(range(25))
    for y in {move(g, o, 25) for g in g25}:
        images = [set() for _ in range(25)]
        for p in ps:
            u = matches[p][y]
            t = I
            for cell in images:
                cell.add(move(t, o, 25))
                t = mul(t, u, 25)
            need(t == I, "wrong exponent")
            # R copies into a blank. L inverse uses that copy to reset the source.
            v = mul(u, I, 25)
            reset = mul(inv(v), u, 25)
            need(move(v, o, 25) == y and move(reset, o, 25) == o, "copy or transfer")
        universal &= {a for a, cell in enumerate(images) if len(cell) == 1}
    need(universal == {0, 1}, "universal powers")


def twist(u, v, m):
    for _ in range(4):
        u = mul(v, u, m)
        v = mul(inv(u), v, m)
        u = mul(v, u, m)
    return u, v


def central():
    m = 125
    o, normal = base(m)
    a = L
    b, = [mul(L, h, m) for h in normal if red(mul(L, h, m)) in generated([R], 5)]
    v = power(R, 5, m)
    need(move(a, o, m) == move(b, o, m), "different initial sources")
    for s in (a, b):
        comm = mul(inv(mul(v, s, m)), mul(s, v, m), m)
        u1, v1 = s, v
        for k in range(1, 6):
            u1, v1 = twist(u1, v1, m)
            c = power(comm, k, m)
            need((u1, v1) == (conj(c, s, m), conj(c, v, m)), "twist formula")
            if k in (1, 5):
                depth = 25 if k == 1 else 125
                need(red(u1, depth//5) == red(s, depth//5), "early change")
                need((move(u1, o, depth) != move(s, o, depth)) == (s == a),
                     "central witness")


if __name__ == "__main__":
    need(sys.argv[1:] in ([], ["--forget-direction"]), "unknown argument")
    group, xs, ps, d = coarse()
    schedules(group, xs, ps, d, bool(sys.argv[1:]))
    lifted(ps)
    central()
    print("DECISIVE: six directions, stabilizers 20, transports 150, obstructed ordered pairs 20")
    print("DECISIVE: mod 5 direction-independent schedules 1/120 unrestricted, 15/120 initialized")
    print("DECISIVE: mod 25 all 625 targets x 6 directions transfer, universal powers 0 and 1")
    print("DECISIVE: inner twist separates at 25, fifth iterate separates at 125")
