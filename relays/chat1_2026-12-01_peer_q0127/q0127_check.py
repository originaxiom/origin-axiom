"""Peer check of Q0127 (card at 1d5046ec5), by fam1-v1-unset-03, the web seat: only the parts its visible text states
in full. Its Mackey blocks, L_5, S_5 and C_fib (masked in their exponents) and the E1 and E4 tables are not checked.

This seat first said Q0127 could not be checked without reading past the mask (A105's draft). The cold referee of
that relay showed which visible parts can be (its sl_5 identity, L R's antipodal line, the Gauss sums); those, and the
SL(2, F_5) bound of the effect's first clause, are checked here.

DEFINITIONS, the card's visible ones. z = exp(2 pi i / 5), worked exactly in Z[z] / (1 + z + z^2 + z^3 + z^4). On
C^5: X_sh |j> = |j + 1 mod 5>, Z_cl |j> = z^j |j>, D(a, b) = z^(3ab mod 5) X_sh^a Z_cl^b for (a, b) != (0, 0) (line
48). G_r = sum_{b=0}^4 z^(-3 r b^2 mod 5) (line 36). L R on F_5^2 with L = [[1, 0], [1, 1]], R = [[1, 1], [0, 1]]
acting on columns (this seat's convention; the other is reported). SL(2, F_5) of order 120; a C-equivariant triple
(L, X, R^-1) with C^3 = I: X = C L C^-1, R^-1 = C X C^-1 (so C R^-1 C^-1 = L, line 42's relation); "bosonic" when
X R^-1 = +C (lines 8, 9).

CONDITION (written before any run; each Z holds or the verdict is False):
Z1 over all C in SL(2, F_5) with C^3 = I and all 120 L: bosonic triples exist, and every one generates a subgroup
   <L, X, R^-1> of order at most 6.
Z2 the 24 D(v) are traceless and orthogonal under tr(A^dag B) (tr(D(v)^dag D(w)) = 5 delta_{v, w}, exactly), so they
   span sl_5; and sum_{v != 0} D(v) = 5 P - I_5 exactly, P the parity j -> -j mod 5, so the card's -(I_5 - 5 P_inv)
   holds with P_inv = P.
Z3 L R fixes no nonzero point of F_5^2, and the nonzero points it sends to their negatives are exactly {(1, 3), (2, 1),
   (3, 4), (4, 2)}, the line b = 3a mod 5.
Z4 G_1 = G_4 = -sqrt 5 and G_2 = G_3 = +sqrt 5: G_r^2 = 5 exactly in Z[z], and the sign from G_r's real value (50
   digits).
Reported, not judged: the spinorial triples (X R^-1 = -C): how many, and the orders they generate (the card's count is
masked here); L R's antipodal set with L and R exchanged.

PLANTS (one wrong input per condition; --plant Z# runs that one and exits 1 if caught; --control runs all and exits 1
if every plant is caught): Z1 the condition X R^-1 = -C in place of +C. Z2 the phase z^(ab) in place of z^(3ab). Z3 L
and R exchanged. Z4 the exponent -6 r b^2 in place of -3 r b^2.

NOT CHECKED HERE: E1 (the Mackey-block tables, the curved cubic traces, the halving), E4 (the scramblings and the
singular-value counts), E2's orbit 24 under Ad(Weil(5, 1)) and ad_C's dimensions, E3's tr(L^2)/(tr L)^2 and Ext^even
(they need L_5, S_5 or C_fib, masked in their exponents); the spinorial count; P-630, P-882; B2014 and the other
premises (B2013 to B2017's code is closed to this seat); the card's controls, float count and seal chain.

PRIOR, by hand or from before, before the run: Z3 (tr L R = 3 = -2 mod 5, so -1 is a double eigenvalue with one
eigenline); Z4 (Gauss sums: -3 is a non-square mod 5, so G_1 = -sqrt 5); Z2 (the Weyl operators are a basis, the
parity sum classical); Z1 unknown. WHAT THIS SEAT KNEW BEFORE: the card via the mask; the relay referee's naming of the
checkable parts; PEER_Q0141 and Q0054 (order-30 arithmetic), PEER_Q0116 (Weil bundles). Not blind to the mass ratios
(W-L1); nothing here uses them. The card's seat is fam3.

Decisive lines print booleans, counts and exact values only.
"""
import itertools
import sys

import mpmath as mp

PLANT = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == "--plant" else None
CONTROL = len(sys.argv) > 1 and sys.argv[1] == "--control"
mp.mp.dps = 50


# ---------------- Z[z]/(Phi_5): elements as 5-tuples of coefficients of 1, z, ..., z^4, equal when their difference
# is a multiple of (1, 1, 1, 1, 1)
def zpow(k):
    v = [0] * 5
    v[k % 5] = 1
    return tuple(v)


def zadd(x, y):
    return tuple(a + b for a, b in zip(x, y))


def zmul(x, y):
    out = [0] * 5
    for i, a in enumerate(x):
        if a:
            for j, b in enumerate(y):
                out[(i + j) % 5] += a * b
    return tuple(out)


def zconj(x):
    return tuple(x[(-k) % 5] for k in range(5))


def zeq(x, y):
    d = [a - b for a, b in zip(x, y)]
    return len(set(d)) == 1


ZERO = (0,) * 5
ONE = zpow(0)


def zint(n):
    return (n, 0, 0, 0, 0)


def zval(x):
    w = mp.exp(2j * mp.pi / 5)
    return sum(c * w ** k for k, c in enumerate(x))


# ---------------- 5x5 matrices over Z[z]
def mat_zero():
    return [[ZERO] * 5 for _ in range(5)]


def mat_mul(A, B):
    C = mat_zero()
    for i in range(5):
        for k in range(5):
            if A[i][k] != ZERO:
                for j in range(5):
                    if B[k][j] != ZERO:
                        C[i][j] = zadd(C[i][j], zmul(A[i][k], B[k][j]))
    return C


def X_sh():
    A = mat_zero()
    for j in range(5):
        A[(j + 1) % 5][j] = ONE
    return A


def Z_cl():
    A = mat_zero()
    for j in range(5):
        A[j][j] = zpow(j)
    return A


def mpow_(A, n):
    out = mat_zero()
    for i in range(5):
        out[i][i] = ONE
    for _ in range(n):
        out = mat_mul(out, A)
    return out


def D(a, b, plant=None):
    ph = zpow((a * b) % 5 if plant == "Z2" else (3 * a * b) % 5)
    M = mat_mul(mpow_(X_sh(), a), mpow_(Z_cl(), b))
    return [[zmul(ph, x) for x in row] for row in M]


def z2(plant=None):
    vs = [(a, b) for a in range(5) for b in range(5) if (a, b) != (0, 0)]
    Ds = {v: D(*v, plant) for v in vs}
    traceless = all(zeq(sum_diag(Ds[v]), ZERO) for v in vs)
    orth = True
    for v in vs:
        for w in vs:
            g = ZERO
            for i in range(5):
                for j in range(5):
                    g = zadd(g, zmul(zconj(Ds[v][i][j]), Ds[w][i][j]))
            if not zeq(g, zint(5 if v == w else 0)):
                orth = False
    S = mat_zero()
    for v in vs:
        S = [[zadd(S[i][j], Ds[v][i][j]) for j in range(5)] for i in range(5)]
    target = [[zint(5 * (1 if (i + j) % 5 == 0 else 0) - (1 if i == j else 0)) for j in range(5)] for i in range(5)]
    ident = all(zeq(S[i][j], target[i][j]) for i in range(5) for j in range(5))
    return traceless and orth and ident, (traceless, orth, ident)


def sum_diag(A):
    t = ZERO
    for i in range(5):
        t = zadd(t, A[i][i])
    return t


# ---------------- F_5
def m5(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) % 5 for j in range(2)) for i in range(2))


def z3(plant=None):
    L = ((1, 0), (1, 1))
    R = ((1, 1), (0, 1))
    if plant == "Z3":
        L, R = R, L
    M = m5(L, R)
    pts = [(a, b) for a in range(5) for b in range(5) if (a, b) != (0, 0)]

    def act(M, v):
        return ((M[0][0] * v[0] + M[0][1] * v[1]) % 5, (M[1][0] * v[0] + M[1][1] * v[1]) % 5)
    fixed = [v for v in pts if act(M, v) == v]
    anti = sorted(v for v in pts if act(M, v) == ((-v[0]) % 5, (-v[1]) % 5))
    ok = not fixed and anti == [(1, 3), (2, 1), (3, 4), (4, 2)] and all((3 * a - b) % 5 == 0 for a, b in anti)
    return ok, (len(fixed), anti)


def z4(plant=None):
    k = 6 if plant == "Z4" else 3
    G = {}
    for r in range(1, 5):
        g = ZERO
        for b in range(5):
            g = zadd(g, zpow((-k * r * b * b) % 5))
        G[r] = g
    sq = all(zeq(zmul(G[r], G[r]), zint(5)) for r in G)
    vals = {r: zval(G[r]) for r in G}
    real = all(abs(vals[r].imag) < mp.mpf(10) ** -40 for r in G)
    signs = {r: (1 if vals[r].real > 0 else -1) for r in G}
    ok = sq and real and signs == {1: -1, 4: -1, 2: 1, 3: 1}
    return ok, signs


# ---------------- SL(2, F_5)
SL = [((a, b), (c, d)) for a in range(5) for b in range(5) for c in range(5) for d in range(5)
      if (a * d - b * c) % 5 == 1]
I2 = ((1, 0), (0, 1))
NEGI = ((4, 0), (0, 4))


def inv5(A):
    (a, b), (c, d) = A
    return ((d, (-b) % 5), ((-c) % 5, a))


def closure(gens):
    seen = {I2}
    frontier = [I2]
    while frontier:
        nxt = []
        for g in frontier:
            for h in gens:
                p = m5(g, h)
                if p not in seen:
                    seen.add(p)
                    nxt.append(p)
        frontier = nxt
    return seen


def z1(plant=None, report=None):
    Cs = [C for C in SL if m5(m5(C, C), C) == I2]
    maxo = 0
    n = 0
    spin = []
    for C in Cs:
        Ci = inv5(C)
        negC = tuple(tuple((-x) % 5 for x in row) for row in C)
        for L in SL:
            X = m5(m5(C, L), Ci)
            Rinv = m5(m5(C, X), Ci)
            P = m5(X, Rinv)
            want = negC if plant == "Z1" else C
            if P == want:
                n += 1
                maxo = max(maxo, len(closure([L, X, Rinv])))
            if report is not None and P == negC:
                spin.append(len(closure([L, X, Rinv])))
    if report is not None:
        from collections import Counter
        report["Cs"] = len(Cs)
        report["spin"] = dict(sorted(Counter(spin).items()))
    return maxo <= 6 and n > 0, (len(Cs), n, maxo)


ONE_ = {"Z1": lambda p: z1(p)[0], "Z2": lambda p: z2(p)[0], "Z3": lambda p: z3(p)[0], "Z4": lambda p: z4(p)[0]}


def main():
    if PLANT:
        held = ONE_[PLANT](PLANT)
        print("DECISIVE: plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {k: not ONE_[k](k) for k in ONE_}
        print("CONTROL: plants %s; each planted check fails: %s (%s)" % (sorted(caught), all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    rep = {}
    v1, d1 = z1(None, rep)
    print("DECISIVE: Z1 C with C^3 = I: %d; bosonic triples %d; the largest subgroup they generate has order %d: %s"
          % (d1 + (v1,)))
    v2, d2 = z2()
    print("DECISIVE: Z2 the 24 D(v) traceless %s, orthogonal with norm 5 %s, sum = 5 P - I_5 %s: %s" % (d2 + (v2,)))
    v3, d3 = z3()
    print("DECISIVE: Z3 L R fixes %d nonzero points; sends to their negatives %s: %s" % (d3 + (v3,)))
    v4, d4 = z4()
    print("DECISIVE: Z4 G_r^2 = 5 and the signs of G_1..G_4 %s: %s" % (d4, v4))
    print("  reported: spinorial triples (X R^-1 = -C) by the order they generate: %s" % rep["spin"])
    print("  reported: with L and R exchanged, L R sends to their negatives %s" % (z3("Z3")[1][1],))
    print("VERDICT: Z1 to Z4 hold: %s" % all([v1, v2, v3, v4]))


if __name__ == "__main__":
    main()
