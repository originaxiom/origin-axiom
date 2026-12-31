"""M133, second program: where N(c) is just nought, and why no pair stands there.  python3 the_noughts.py ROWS... (each as 1,1,1,2,7)
Only phases of order 4 and 8 that the run keeps.  At a nought: the hook, that is the v with z(f f(g)) - z(g) = g v - v, and how many bendings."""
import sys
import numpy as np
argv, sys.argv = sys.argv[1:], ["x"]
from mpmath import mp, mpf, mpc, matrix, nstr, expjpi, sqrt
from rooms import room
from words import l
from just_two import act, classes, kept, order, rank_gap, fox

eta = mp.diag([-1, 1, 1, 1])


def hook(X, G, chi):
    W = matrix(8, 12)
    Y = X * X - mp.eye(8)
    for k in (1, 2):
        m = G[k] * chi[k] - mp.eye(4)
        for i in range(4):
            for j in range(4):
                W[4 * (k - 1) + i, 8 + j] = -m[i, j]
    for i in range(8):
        for j in range(8):
            W[i, j] = Y[i, j]
    E, Q = mp.eighe(W.H * W)
    nul = [Q[:, i] for i in range(12) if abs(E[i]) < mpf(10) ** -40]
    vs = matrix(4, len(nul))
    for c, q in enumerate(nul):
        for i in range(4):
            vs[i, c] = q[8 + i]
    U, S, _ = mp.svd_c(vs)
    n = sum(abs(s) > mpf(10) ** -20 for s in S)
    v = U[:, 0]
    i0 = max(range(4), key=lambda i: abs(v[i]))
    v = v / v[i0]
    return n, v, max(abs(x.imag) for x in v)


bad = 0
for a in argv:
    rows = tuple(int(x) for x in a.split(","))
    r = room(rows)
    if r is None:
        print(a, "no room found", flush=True)
        continue
    G = {1: r["A"], 2: r["B"]}
    H, d, _ = classes(r["f"])
    ks = [p for p in kept(H) if order(p) in (4, 8)]
    print("%s  t = %d, room %.5f, phases of order 4 and 8 kept: %d" % (a, -d, 2 * r["vol"], len(ks)))
    seen = set()
    for p in ks:
        q = tuple((-x) % 1 for x in p)
        if q in seen:
            continue
        seen.add(p)
        chi = {k: expjpi(2 * mpf(p[k - 1].numerator) / p[k - 1].denominator) for k in (1, 2)}
        X, _ = act(r, chi)
        N = sum(X[i, i] for i in range(8))
        note = ""
        if abs(N) < mpf(10) ** -20:
            E = mp.eye(8)
            b = (8 - rank_gap(X - E)[0] - 1, 8 - rank_gap(X + E)[0] - 3)
            n, v, im = hook(X, G, chi)
            sp = (v.T * eta * v)[0].real
            note = "  JUST NOUGHT; bendings %d + %d; the hook: %d, real to %s, a direction in space %s" % (b + (n, nstr(im, 1), sp > 0))
            bad += b != (2, 0)
        print("   %-14s order %d  N = %s%s" % ("(%s, %s)" % p, order(p), nstr(N.real, 12), note), flush=True)
sys.exit(1 if bad else 0)
