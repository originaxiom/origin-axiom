#!/usr/bin/env python3
"""W-G1: does the given group on the sixteen lie, up to scalars, in Spin(10) x U(1) by any matching? The reduction and the expectations are in
relays/cards/CHAT1_W-G1_a_home_for_the_sixteen.md, committed before the input was read. Finite groups only.
    python3 relays/chat1_2026-12-23_wg1/wg1_home.py
"""
import itertools
import json
import math
import pathlib

import numpy as np

Z = np.exp(2j * np.pi * np.arange(8) / 8)


def mat(g):
    p, m = g
    M = np.zeros((len(p), len(p)), complex)
    for i, (j, k) in enumerate(zip(p, m)):
        M[j, i] = Z[k % 8]
    return M


def mul(g, h):
    """g after h"""
    return tuple(g[0][j] for j in h[0]), tuple((k + g[1][j]) % 8 for j, k in zip(h[0], h[1]))


def group(gens):
    n = len(gens[0][0])
    e = (tuple(range(n)), (0,) * n)
    deg, todo, order = {e: 0}, [e], 0
    for g in todo:
        for h in gens:
            x = mul(g, h)
            if x not in deg:
                deg[x] = deg[g] + 1
                todo.append(x)
            else:
                order = math.gcd(order, abs(deg[g] + 1 - deg[x]))            # both generators have degree 1 in the abelian quotient
    return todo, deg, order


def orbits(gens):
    left, out = set(range(len(gens[0][0]))), []
    while left:
        o, todo = set(), [min(left)]
        while todo:
            x = todo.pop()
            if x not in o:
                o.add(x)
                todo += [g[0][x] for g in gens]
        out.append(sorted(o))
        left -= o
    return out


def part(g, O):
    ix = {x: i for i, x in enumerate(O)}
    return tuple(ix[g[0][x]] for x in O), tuple(g[1][x] for x in O)


tr = lambda g: sum(Z[k] for i, (j, k) in enumerate(zip(*g)) if i == j)


def det(g):
    p, m = g
    s = (-1) ** sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p)))
    return s * Z[sum(m) % 8]


def ext2(M):
    P = list(itertools.combinations(range(len(M)), 2))
    return np.array([[M[a, c] * M[b, d] - M[a, d] * M[b, c] for c, d in P] for a, b in P])


def study(gens, wave, name, talk=True):
    n16 = len(gens[0][0])
    # divide by the wave's own phases: then the wave is fixed exactly
    gens = [(g[0], tuple((k - g[1][wave]) % 8 for k in g[1])) for g in gens]
    G, deg, n = group(gens)
    O = [o for o in orbits(gens) if o != [wave]]
    mean = lambda f: sum(f) / len(G)
    chi = {tuple(o): np.array([tr(part(g, o)) for g in G]) for o in O}
    norm = {len(o): [] for o in O}
    for o in O:
        norm[len(o)].append(round(mean(abs(chi[tuple(o)]) ** 2).real, 9))
    ix = {g: i for i, g in enumerate(G)}
    sq = np.array([ix[mul(g, g)] for g in G])
    d = np.array([deg[g] for g in G])
    chars = [np.exp(2j * np.pi * t * d / n) for t in range(n)]
    # irreducible pieces: orbits of size 5 if of norm 1
    fives = [tuple(o) for o in O if len(o) == 5]
    found, loose = [], []
    for F in fives:
        c = np.conj(chi[F])
        L2 = (c ** 2 - c[sq]) / 2
        rest = sum(chi[tuple(o)] for o in O if tuple(o) != F)
        dt = np.array([det(part(g, F)) for g in G])
        for t, s in enumerate(chars):
            if np.abs(L2 * s - rest).max() < 1e-9:
                (found if np.abs(s ** 2 - dt).max() < 1e-9 else loose).append((fives.index(F), t))
    # again without characters: T L2(F*) s = rest T for both generators
    direct = []
    for F in fives:
        R = [x for x in range(n16) if x != wave and x not in F]
        MA = [(np.conj(mat(part(g, F))), mat(part(g, R))) for g in gens]
        for t in range(n):
            s = np.exp(2j * np.pi * t / n)
            K = np.vstack([np.kron(np.eye(10), (s * ext2(E)).T) - np.kron(r, np.eye(10)) for E, r in MA])
            _, sv, vt = np.linalg.svd(K)
            null = vt[np.sum(sv > 1e-9):]
            if len(null) and np.linalg.matrix_rank(sum(np.random.default_rng(1).normal() * v.conj().reshape(10, 10) for v in null), tol=1e-6) == 10:
                direct.append((fives.index(F), t))
    if talk:
        print("%s: order %d (the wave fixed exactly), abelian quotient Z/%d, orbits %s, character norms of the pieces %s" % (
            name, len(G), n, sorted(map(len, orbits(gens))), norm))
        print("   matchings (five, character s) with s^2 = det F: %s ; with s free: %s ; by intertwiners, s free: %s" % (found, loose, direct))
    return dict(G=G, sq=sq, chars=chars, chi=chi, fives=fives, n=n, found=found, loose=loose, direct=direct, gens=gens, O=O, mean=mean)


def lift(P):
    """1 + L2 E + L4 E for E = a permutation of five axes, as signed monomials on the even subsets"""
    S = [s for r in (0, 2, 4) for s in itertools.combinations(range(5), r)]
    p, m = [], []
    for s in S:
        im = [P[i] for i in s]
        p.append(S.index(tuple(sorted(im))))
        m.append(4 * (sum(im[i] > im[j] for i in range(len(im)) for j in range(i + 1, len(im))) % 2))
    return tuple(p), tuple(m)


def main():
    d = json.loads(pathlib.Path(__file__).with_name("wg1_input.json").read_text())
    A, B = (tuple(zip(*d[k])) for k in "AB")
    inv = lambda g: (lambda q: (tuple(q), tuple((-g[1][q[j]]) % 8 for j in range(16))))(sorted(range(16), key=lambda i: g[0][i]))
    # the knot's relation, up to a scalar, in one of the forms A w = w B with w = B^-1 A B A^-1 or its variants
    rel = []
    for x, y in ((A, B), (A, inv(B)), (inv(A), B)):
        for w in (mul(mul(mul(inv(y), x), y), inv(x)), mul(mul(mul(y, inv(x)), inv(y)), x), mul(mul(mul(x, inv(y)), inv(x)), y)):
            for l, r in ((mul(x, w), mul(w, y)), (mul(w, x), mul(y, w))):
                rel.append(l[0] == r[0] and len({(u - v) % 8 for u, v in zip(l[1], r[1])}) == 1)
    print("input: the figure-eight's relation holds up to a scalar in one of its forms:", any(rel), "| odd lines", len(d["odd"]))
    R = study([A, B], d["wave"], "the knot's group")
    P, Q = tuple((-i) % 5 for i in range(5)), tuple((1 - i) % 5 for i in range(5))
    C = [lift(P), lift(Q)]
    c = study(C, 0, "CONTROL, the bare lift")
    bad = [(C[0][0], tuple((k + (2 if i == 3 else 0)) % 8 for i, k in enumerate(C[0][1]))), C[1]]
    b = study(bad, 0, "PLANT, one phase of the control turned by a quarter")
    print("the control passes: %s ; the plant fails: %s" % (bool(c["found"]) and bool(c["direct"]), not b["found"] and not b["direct"]))
    # question 2: the pieces among themselves
    names = ["odd five" if set(F) <= set(d["odd"]) else "even five" for F in R["fives"]]
    print("the fives:", names)
    m = R["mean"]
    for i, F in enumerate(R["fives"]):
        x = R["chi"][F]
        real = [t for t, s in enumerate(R["chars"]) if abs(m(x * x * s) - 1) < 1e-9]
        print("   %d: equal to its own dual times a character: %s" % (i, real), end="")
        for j, H in enumerate(R["fives"]):
            if j > i:
                same = [t for t, s in enumerate(R["chars"]) if abs(m(x * np.conj(R["chi"][H]) * s) - 1) < 1e-9]
                dual = [t for t, s in enumerate(R["chars"]) if abs(m(x * R["chi"][H] * s) - 1) < 1e-9]
                print(" ; against %d: the same up to a character %s, dual up to a character %s" % (j, same, dual), end="")
        img = {part(g, F) for g in R["G"]}
        sc = {tuple((k - g[1][0]) % 8 for k in g[1]) + g[0] for g in img}
        dets = {int(round(np.angle(det(g)) / (2 * np.pi) * 8)) % 8 for g in img}
        print(" ; image of order %d, %d up to scalars, determinants (eighths of a turn) %s" % (len(img), len(sc), sorted(dets)))
    full = sum(R["chi"].values()) + 1
    sym = [(t, round(m((full ** 2 + full[R["sq"]]) / 2 * s).real), round(m((full ** 2 - full[R["sq"]]) / 2 * s).real)) for t, s in enumerate(R["chars"])]
    print("invariant bilinear forms on the sixteen, by character (symmetric, antisymmetric):", [x for x in sym if x[1] or x[2]])


if __name__ == "__main__":
    main()
