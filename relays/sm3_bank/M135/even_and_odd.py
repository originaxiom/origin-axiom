"""M135: at a nought, which bendings close, which does the opening feel, and what is the hook across?  python3 even_and_odd.py [--control]
The control asks at a phase where N(c) is not nought: exit 1."""
import os, sys
CONTROL = "--control" in sys.argv
sys.argv = ["x"]
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, os.pardir, "M133")]
from mpmath import mp, mpf, mpc, matrix, nstr, expjpi, sqrt
from fractions import Fraction as Q
from rooms import room
from words import l
from just_two import act, fox, rank_gap
eta, ok = mp.diag([-1, 1, 1, 1]), True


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


CASES = [((1, 1, 1, 2, 1), (Q(1, 8), Q(3, 8))), ((1, 1, 1, 2, 1), (Q(1, 4), Q(3, 4))), ((1, 1, 1, 2, 2), (Q(1, 4), Q(0))), ((1, 1, 1, 2, 3), (Q(1, 4), Q(3, 4))), ((1, 1, 2, 2, 2), (Q(1, 4), Q(1, 4)))]
if CONTROL:
    CASES = [((1, 1, 1, 2, 1), (Q(1, 16), Q(3, 16)))]
for rows, p in CASES:
    r = room(rows)
    G = {1: r["A"], 2: r["B"]}
    chi = {k: expjpi(2 * mpf(p[k - 1].numerator) / p[k - 1].denominator) for k in (1, 2)}
    X, _ = act(r, chi)
    E = mp.eye(8)
    Zl, ml, _ = fox(l, G, chi)
    # displacements that the opening does not feel: z(l) = l u - u for some u.  Unknown (z, u)
    def both(rowsets):
        n = sum(m.rows for m in rowsets)
        W, i0 = matrix(n, 12), 0
        for m in rowsets:
            for i in range(m.rows):
                for j in range(m.cols):
                    W[i0 + i, j] = m[i, j]
            i0 += m.rows
        return 12 - rank_gap(W)[0]
    feel = matrix(4, 12)
    for i in range(4):
        for j in range(8):
            feel[i, j] = Zl[i, j]
        for j in range(4):
            feel[i, 8 + j] = -(ml - mp.eye(4))[i, j]
    # u is told but for the two directions that l leaves: take 2 off; the empty ones, 4, are felt by nothing: take 4 off (even: 1, odd: 3)
    even = both([X - E, feel]) - 2 - 1
    odd = both([X + E, feel]) - 2 - 3
    closed = 8 - rank_gap(X - E)[0] - 1, 8 - rank_gap(X + E)[0] - 3
    n, v, im = hook(X, G, chi)
    print("%s (%s, %s): closing: even %d, odd %d; of these the opening does not feel: even %d, odd %d; the hook: %d" % (",".join(map(str, rows)), p[0], p[1], *closed, even, odd, n), flush=True)
    ok &= closed == (2, 0) and (even, odd, n) == (1, 0, 1)
    if p == (Q(1, 8), Q(3, 8)):
        m = G[2] * G[1] * G[1] * G[1]
        v = v / sqrt((v.T * eta * v)[0])
        c = chi[2] * chi[1] ** 3
        print("   the word b a a a takes the hook to its opposite, to %s, and has the phase %s" % (nstr(mp.norm(m * v + v), 1), nstr(mp.chop(c), 3)))
print("AT A NOUGHT ONE EVEN BENDING CLOSES THAT THE OPENING DOES NOT FEEL, AND THE ODD ONE IS HOOKED:", bool(ok))
sys.exit(0 if ok else 1)
