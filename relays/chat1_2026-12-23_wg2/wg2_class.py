#!/usr/bin/env python3
"""W-G2: the five points of the knot, and the class between the theta phases and the Fock phases. Conditions and expectations:
relays/cards/CHAT1_W-G2_two_lifts_of_one_action.md, committed before any run. Finite groups only; phases are integers modulo 8.
    python3 relays/chat1_2026-12-23_wg2/wg2_class.py
"""
import itertools
import json
import math
import pathlib

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
G1 = json.loads((HERE.parent / "chat1_2026-12-23_wg1" / "wg1_input.json").read_text())
G2 = json.loads((HERE / "wg2_input.json").read_text())
I16 = (tuple(range(16)), (0,) * 16)


def mul(g, h):
    return tuple(g[0][j] for j in h[0]), tuple((k + g[1][j]) % 8 for j, k in zip(h[0], h[1]))


def inv(g):
    q = sorted(range(len(g[0])), key=lambda i: g[0][i])
    return tuple(q), tuple((-g[1][j]) % 8 for j in q)


def word(w, A, B):
    d = {"a": A, "A": inv(A), "b": B, "B": inv(B)}
    out = I16
    for c in w:
        out = mul(out, d[c])
    return out


def fock(p):
    """the bare permutation of the five on the even subsets, on main's lines"""
    st = [tuple(s) for s in G2["state"]]
    im, ph = [], []
    for s in st:
        t = [p[i] for i in s]
        im.append(st.index(tuple(sorted(t))))
        ph.append(4 * (sum(t[i] > t[j] for i in range(len(t)) for j in range(i + 1, len(t))) % 2))
    return tuple(im), tuple(ph)


def cycles(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i not in seen:
            c = []
            while i not in seen:
                seen.add(i)
                c.append(i)
                i = p[i]
            out.append(c)
    return out


def ratio(g, f):
    """for each cycle of the common permutation: (its lines, the ratio of the phase products, in eighths of a turn)"""
    assert g[0] == f[0]
    return [(tuple(c), (sum(g[1][i] for i in c) - sum(f[1][i] for i in c)) % 8) for c in cycles(g[0])]


def trivial(r):
    """is there t with every ratio = t^(length)? (t a root of unity of order dividing 8 * 5!: exponents modulo 960)"""
    return [t for t in range(960) if all((t * len(c) - 120 * x) % 960 == 0 for c, x in r)]


# ------------------------------------------------------------------------------------------------ (a)
def part_a():
    ADD = lambda x, y: x ^ y
    M = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
    TR = [0, 0, 1, 1]
    V = list(itertools.product(range(4), repeat=2))
    SL = [g for g in itertools.product(range(4), repeat=4) if ADD(M[g[0]][g[3]], M[g[1]][g[2]]) == 1]
    app = lambda g, v: (ADD(M[g[0]][v[0]], M[g[1]][v[1]]), ADD(M[g[2]][v[0]], M[g[3]][v[1]]))
    B = lambda u, v: TR[ADD(M[u[0]][v[1]], M[u[1]][v[0]])]
    basis = [(1, 0), (2, 0), (0, 1), (0, 2)]
    forms = []
    for vals in itertools.product((0, 1), repeat=4):
        q = {}
        for c in itertools.product((0, 1), repeat=4):
            v, s = (0, 0), 0
            for k in range(4):
                if c[k]:
                    s ^= vals[k] ^ B(v, basis[k])
                    v = (v[0] ^ basis[k][0], v[1] ^ basis[k][1])
            q[v] = s
        forms.append(tuple(q[v] for v in V))
    odd = [q for q in forms if sum(q) == 10]
    ix = {v: i for i, v in enumerate(V)}
    act = lambda g: tuple(odd.index(tuple(q[ix[app((g[3], g[1], g[2], g[0]), v)]] for v in V)) for q in odd)
    perms = {act(g) for g in SL}
    # Moebius maps of the line over F_5, the point 5 standing for infinity
    inv5 = {1: 1, 2: 3, 3: 2, 4: 4}

    def mob(a, b, c, d):
        out = []
        for x in range(6):
            n, m = (a, c) if x == 5 else ((a * x + b) % 5, (c * x + d) % 5)
            out.append(5 if m % 5 == 0 else n * inv5[m % 5] % 5)
        return tuple(out)
    psl = {mob(a, b, c, d) for a, b, c, d in itertools.product(range(5), repeat=4) if (a * d - b * c) % 5 in (1, 4)}
    lab = [s for s in itertools.permutations(range(6)) if all(tuple(s[p[s.index(x)]] for x in range(6)) in psl for p in perms)]
    print("(a) SL(2, F_4) on the six odd lines: %d permutations; labellings by the projective line over F_5 that carry it into PSL(2, 5) (%d elements): %d" % (len(perms), len(psl), len(lab)))
    s = lab[0]
    st = {tuple(s[p[s.index(x)]] for x in range(5)) for p in perms if s[p[s.index(5)]] == 5}
    print("    the stabiliser of the point at infinity is x -> +-x + b: %s" % (st == {tuple((e * x + b) % 5 for x in range(5)) for e in (1, 4) for b in range(5)}))
    # the knot's generators, on main's lines
    wave, five = G1["wave"], [i for i in G1["odd"] if i != G1["wave"]]
    pa, pb = ({i: G1[k][i][0] for i in five} for k in "AB")
    found = []
    for lb in itertools.permutations(range(5)):
        L = dict(zip(five, lb))
        ca, cb = ({(L[i] + L[p[i]]) % 5 for i in five} for p in (pa, pb))
        if len(ca) == len(cb) == 1:
            found.append((ca.pop() * 3 % 5, cb.pop() * 3 % 5))
    print("    A and B as x -> 2c - x on the other five: %d labellings, pairs of c %s" % (len(found), sorted(set(found))))
    # the same pair inside SL(2, F_4): two transvections with product of order 5
    T = [(1, 1, 0, 1), (1, 0, 2, 1)]
    q = [act(g) for g in T]
    w = next(x for x in range(6) if all(p[x] == x for p in q))
    same = any(all(m[pa[i]] == q[0][m[i]] and m[pb[i]] == q[1][m[i]] for i in five) for m in (dict(zip(five, z)) for z in itertools.permutations([x for x in range(6) if x != w])))
    print("    main's A and B are the images of [[1, 1], [0, 1]] and [[1, 0], [w, 1]] modulo 2, up to relabelling: %s" % same)


# ------------------------------------------------------------------------------------------------ (b)
def longitude(A, B):
    """words of length 8, exponent sum 0, that commute with a in SL(2, Z[w]) and are not trivial; both units u of the lower entry with the knot's relation"""
    def m2(x, y):
        z = lambda p, q: (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0] + p[1] * q[1])   # w^2 = w - 1
        s = lambda p, q: (p[0] + q[0], p[1] + q[1])
        return tuple(s(z(x[2 * i], y[j]), z(x[2 * i + 1], y[2 + j])) for i in (0, 1) for j in (0, 1))
    one, zero = (1, 0), (0, 0)
    out = []
    for u in ((0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1), (1, 0)):
        g = {"a": (one, one, zero, one), "A": (one, (-1, 0), zero, one), "b": (one, zero, u, one), "B": (one, zero, (-u[0], -u[1]), one)}
        lv = {(one, zero, zero, one): [""]}
        words = [("", (one, zero, zero, one))]
        for _ in range(8):
            words = [(w + c, m2(m, g[c])) for w, m in words for c in "aAbB" if not (w and w[-1] == c.swapcase())]
        for w, m in words:
            if m[2] == zero and m[0] == m[3] and m[1] != zero and w.count("a") + w.count("b") == w.count("A") + w.count("B") and w[0] not in "aA":
                L = word(w, A, B)
                if mul(L, A) == mul(A, L):
                    out.append((u, w, m[0][0], m[1]))
    return out


def report(name, A, B, FA, FB, lon):
    rA, L, FL = ratio(A, FA), word(lon, A, B), word(lon, FA, FB)
    print("%s" % name)
    print("   meridian: ratios round its cycles, by the size of the cycle and the kind of line %s ; vanishes: %s" % (kinds(rA), bool(trivial(rA))))
    rL = ratio(L, FL)
    print("   longitude %s: moves no line %s ; ratios %s ; vanishes on it alone: %s" % (lon, L[0] == I16[0], kinds(rL), bool(trivial(rL))))
    both = [t for t in trivial(rA)] and [t for t in trivial(rL)]
    print("   cusp group: vanishes: %s" % bool(both))
    pw, fw = I16, I16
    van = []
    for k in range(1, 17):
        pw, fw = mul(pw, A), mul(fw, FA)
        if trivial(ratio(pw, fw)):
            van.append(k)
    print("   powers of A, to 16, on which it vanishes:", van)
    return rA


def kinds(r):
    out = {}
    for c, x in r:
        k = "wave" if c == (G1["wave"],) else ("odd" if c[0] in G1["odd"] else "even")
        out.setdefault("%s %d" % (k, len(c)), []).append(x)
    return {k: sorted(v) for k, v in sorted(out.items())}


def main():
    part_a()
    A, B = (tuple(zip(*G1[k])) for k in "AB")
    norm = lambda g: (g[0], tuple((k - g[1][G1["wave"]]) % 8 for k in g[1]))
    A, B = norm(A), norm(B)
    FA, FB = fock(G2["A_on_five"]), fock(G2["B_on_five"])
    print("(b) the two lifts have the same permutations:", A[0] == FA[0] and B[0] == FB[0])
    lon = longitude(A, B)
    print("    longitudes found (lower entry, word, sign, upper entry):", lon[:4], "of", len(lon))
    w = lon[0][1]
    odd = set(G1["odd"])
    flip = lambda g: (g[0], tuple((k + (0 if i in odd else 4)) % 8 for i, k in enumerate(g[1])))
    report("the lift that keeps the wave", A, B, FA, FB, w)
    report("the other lift (the even lines turned by -1)", flip(A), flip(B), FA, FB, w)
    # the class on the whole group: characters of the line stabilisers. A set of loops generating each stabiliser: the Schreier generators
    for name, X, Y in (("the lift that keeps the wave", A, B), ("the other lift", flip(A), flip(B))):
        cls = {}
        seen = set()
        for base in range(16):
            if base in seen:
                continue
            path = {base: (I16, I16)}
            todo = [base]
            for i in todo:
                for g, f in ((X, FA), (Y, FB)):
                    j = g[0][i]
                    if j not in path:
                        path[j] = (mul(g, path[i][0]), mul(f, path[i][1]))
                        todo.append(j)
            seen |= set(path)
            loops = []
            for i in path:
                for g, f in ((X, FA), (Y, FB)):
                    j = g[0][i]
                    a, b = mul(inv(path[j][0]), mul(g, path[i][0])), mul(inv(path[j][1]), mul(f, path[i][1]))
                    assert a[0][base] == base
                    loops.append((a[1][base] - b[1][base]) % 8)
            k = "wave" if base == G1["wave"] else ("odd" if base in odd else "even")
            cls.setdefault(k, []).append(sorted(loops))
        flat = [x for v in cls.values() for l in v for x in l]
        g = 8
        for x in flat:
            g = math.gcd(g, x)
        print("whole group, %s: ratios on Schreier loops of each orbit %s ; order of the class %d ; vanishes: %s" % (name, cls, 8 // g, all(x == 0 for x in flat)))
    # control and plant
    rng = np.random.default_rng(5)
    d = [int(x) for x in rng.integers(0, 8, 16)]
    t = 3
    gauge = lambda f: (f[0], tuple((k + d[f[0][i]] - d[i] + t) % 8 for i, k in enumerate(f[1])))
    CA, CB = gauge(FA), gauge(FB)
    ok = bool(trivial(ratio(CA, FA))) and bool(trivial(ratio(word(w, CA, CB), word(w, FA, FB))))
    pl = (CB[0], tuple((k + (2 if i == 3 else 0)) % 8 for i, k in enumerate(CB[1])))
    print("control vanishes on the meridian and the longitude: %s ; plant vanishes on B: %s" % (ok, bool(trivial(ratio(pl, FB)))))


if __name__ == "__main__":
    main()
