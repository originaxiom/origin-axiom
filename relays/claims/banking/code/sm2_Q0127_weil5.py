#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0127, the parts its definitions fix, recomputed exactly. Standard library and numpy (numpy
only for eigenvalue multiplicities of a 12 x 12 permutation-with-phase matrix, rounded to integers).

    python3 relays/claims/banking/code/sm2_Q0127_weil5.py            # the defined parts
    python3 relays/claims/banking/code/sm2_Q0127_weil5.py --control  # Gauss sum taken with the wrong sign (G_r -> -G_r): must exit 1

Q(zeta_5) is exact: polynomials in z mod 1 + z + z^2 + z^3 + z^4, with rational coefficients; sqrt 5 = 1 + 2 (z + z^4).
  * SL(2, F_5): for every C with C^3 = I and every L, set X = C L C^-1 and R^-1 = C X C^-1 (the C-equivariance).
    The lifts of the PSL(2, F_5) relation are the triples with X R^-1 = +-C; among them, the bosonic ones have
    X R^-1 = +C and the faithful ones have |<L, R>| = 120. Triples with X R^-1 not +-C are counted, not judged.
  * Weil(5, r), exactly as on the card:
    - G_r, L_5, S_5 and P_inv = S_5^2;
    - L_fib = L_5, R_fib = S_5 L_5^-1 S_5^-1, C_fib = L_5^-1 S_5^-1, X_fib = C L C^2;
    - W_+- are the +-1 eigenspaces of P_inv (traces taken with the projectors (I +- P_inv)/2).
  * Weyl: X_sh |j> = |j + 1>, Z_cl |j> = z^j |j>, D(a, b) = z^(3ab) X_sh^a Z_cl^b. Ad(g) D(v) is matched to a D(w) and
    its phase.
  * Ext^even: tr on Lambda^0 + Lambda^2 + Lambda^4 = e_0 + e_2 + e_4 of the eigenvalues, from exact traces by Newton's
    identities.
Not computed: everything on B_{m, c_2} over Q_216 = O_243 / K_27 and on O_27, which the card names but does not
construct. That covers the dims, the H_1 and H_2 spectra, the cubic and net K_skew traces, the singular-value counts,
the scramblings, and the curved K_skew^k.
"""
import itertools, sys
from fractions import Fraction as Fr
import numpy as np

CONTROL = "--control" in sys.argv
# ---------------------------------------------------------------- Q(zeta_5)
class Z5:
    __slots__ = ("c",)
    def __init__(self, c): self.c = tuple(Fr(x) for x in c)
    @staticmethod
    def zp(k):
        k %= 5
        if k == 4: return Z5((-1, -1, -1, -1))
        v = [0, 0, 0, 0]; v[k] = 1; return Z5(v)
    def __add__(s, o): return Z5([a + b for a, b in zip(s.c, o.c)])
    def __neg__(s): return Z5([-a for a in s.c])
    def __sub__(s, o): return s + (-o)
    def __mul__(s, o):
        if not isinstance(o, Z5): return Z5([a * o for a in s.c])
        r = [Fr(0)] * 7
        for i, a in enumerate(s.c):
            if a:
                for j, b in enumerate(o.c): r[i + j] += a * b
        for k in (6, 5, 4):                      # z^4 = -(1 + z + z^2 + z^3)
            v = r[k]; r[k] = Fr(0)
            for t in range(4): r[k - 4 + t] -= v
        return Z5(r[:4])
    def __eq__(s, o): return s.c == o.c
    def __hash__(s): return hash(s.c)
    def frob2(s):                                 # z -> z^2, the Galois element sending sqrt5 -> -sqrt5
        out = Z5((0, 0, 0, 0))
        for k, a in enumerate(s.c): out = out + Z5.zp(2 * k) * a
        return out
ZERO, ONE = Z5((0, 0, 0, 0)), Z5((1, 0, 0, 0))
SQ5 = ONE + (Z5.zp(1) + Z5.zp(4)) * 2
def q5(x):
    """u + v sqrt5 if x lies in Q(sqrt5), else None"""
    for v in [x.c[2] / SQ5.c[2]]:
        u = x - SQ5 * v
        if u.c[1:] == (0, 0, 0): return (u.c[0], v)
    return None
def fmt(p): return "%s %s %s sqrt5" % (p[0], "+" if p[1] >= 0 else "-", abs(p[1])) if p else "not in Q(sqrt5)"
def mz(n): return [[ZERO] * n for _ in range(n)]
def mid(n):
    M = mz(n)
    for i in range(n): M[i][i] = ONE
    return M
def mmul(A, B):
    n = len(A); R = mz(n)
    for i in range(n):
        for k in range(n):
            a = A[i][k]
            if a == ZERO: continue
            for j in range(n):
                if B[k][j] != ZERO: R[i][j] = R[i][j] + a * B[k][j]
    return R
def madd(A, B, s=1): return [[a + (b if s == 1 else -b) for a, b in zip(ra, rb)] for ra, rb in zip(A, B)]
def mscal(A, x): return [[a * x for a in r] for r in A]
def tr(A):
    t = ZERO
    for i in range(len(A)): t = t + A[i][i]
    return t
# ---------------------------------------------------------------- SL(2, F_5)
def m2(A, B): return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) % 5 for j in range(2)) for i in range(2))
def i2(A): (a, b), (c, d) = A; return ((d % 5, -b % 5), (-c % 5, a % 5))
SL2 = [((a, b), (c, d)) for a, b, c, d in itertools.product(range(5), repeat=4) if (a * d - b * c) % 5 == 1]
E2 = ((1, 0), (0, 1)); MINUS = ((4, 0), (0, 4))
def span(gens):
    S = {E2}; fr = [E2]
    while fr:
        nx = []
        for x in fr:
            for g in gens:
                y = m2(x, g)
                if y not in S: S.add(y); nx.append(y)
        fr = nx
    return len(S)
Cs = [C for C in SL2 if m2(m2(C, C), C) == E2]
bos_max, faithful, lifts, faithful_lifts, faithful_minus = 0, 0, 0, 0, 0
for C in Cs:
    for L in SL2:
        X = m2(m2(C, L), i2(C)); Rinv = m2(m2(C, X), i2(C)); R = i2(Rinv)
        assert m2(m2(C, Rinv), i2(C)) == L
        n = span([L, R]); XR = m2(X, Rinv)
        if XR == C: bos_max = max(bos_max, n)
        faithful += n == 120
        if XR in (C, m2(MINUS, C)):                       # the lifts of the PSL(2, F_5) relation X R^-1 = C
            lifts += 1
            if n == 120: faithful_lifts += 1; faithful_minus += XR == m2(MINUS, C)
print("SL(2, F_5): %d elements, %d with C^3 = I; C-equivariant triples: %d faithful (|<L, R>| = 120) in all; %d lift the PSL"
      " relation (X R^-1 = +-C); those with +C generate order at most %d; the faithful lifts number %d, with X R^-1 = -C on %d"
      % (len(SL2), len(Cs), faithful, lifts, bos_max, faithful_lifts, faithful_minus))
ok = {}
ok["2I"] = bos_max <= 6 and faithful_lifts == 240 and faithful_minus == 240
# ---------------------------------------------------------------- Weil(5, r)
def weil(r):
    G = ZERO
    for b in range(5): G = G + Z5.zp(-3 * r * b * b)
    if CONTROL: G = -G
    L = mz(5); S = mz(5)
    for j in range(5): L[j][j] = Z5.zp(3 * r * j * j)
    for a in range(5):
        for c in range(5): S[a][c] = Z5.zp(r * a * c) * G * Fr(1, 5)
    Li = mz(5)
    for j in range(5): Li[j][j] = Z5.zp(-3 * r * j * j)
    Si = mz(5)
    for a in range(5):
        for c in range(5): Si[a][c] = Z5.zp(-r * a * c) * G * Fr(1, 5)
    return G, L, Li, S, Si
P = mz(5)
for a in range(5): P[a][(-a) % 5] = ONE
PP, PM = mscal(madd(mid(5), P), Fr(1, 2)), mscal(madd(mid(5), P, -1), Fr(1, 2))
def newton_e(p):
    """elementary symmetric e_0..e_5 from power sums p_1..p_5 (exact, in Q(zeta_5))"""
    e = [ONE]
    for k in range(1, 6):
        s = ZERO
        for i in range(1, k + 1):
            term = e[k - i] * p[i - 1]
            s = s + term if i % 2 == 1 else s - term
        e.append(s * Fr(1, k))
    return e
def ext_even(M):
    p, A = [], mid(5)
    for k in range(5): A = mmul(A, M); p.append(tr(A))
    e = newton_e(p); return e[0] + e[2] + e[4]
INV = {}
rel_ok = True
for r in (1, 2, 3, 4):
    G, L, Li, S, Si = weil(r)
    I5 = mid(5)
    SL_ = mmul(S, L)
    rel = mmul(mmul(SL_, SL_), SL_) == I5 and mmul(S, S) == P and mmul(S, Si) == I5 and G * G == ONE * 5
    R = mmul(mmul(S, Li), Si); Rinv = mmul(mmul(S, L), Si)
    C = mmul(Li, Si); X = mmul(mmul(C, L), mmul(C, C))
    rel = rel and mmul(mmul(C, C), C) == I5 and mmul(X, Rinv) == mmul(P, C) and mmul(R, Rinv) == I5
    Ci = mmul(C, C)
    rel = rel and mmul(mmul(C, L), Ci) == X and mmul(mmul(C, X), Ci) == Rinv and mmul(mmul(C, Rinv), Ci) == L
    rel = rel and q5(tr(PP)) == (3, 0) and q5(tr(PM)) == (2, 0)
    rel_ok &= rel
    LR = mmul(L, R); L2 = mmul(L, L)
    inv = dict(G=q5(G), trL=q5(tr(L)), ratio=None,
               trL_Wp=q5(tr(mmul(L, PP))), trL_Wm=q5(tr(mmul(L, PM))), trLR_Wp=q5(tr(mmul(LR, PP))), trLR_Wm=q5(tr(mmul(LR, PM))),
               ext_L=q5(ext_even(L)), ext_LR=q5(ext_even(LR)), raw=(tr(L), tr(L2), tr(mmul(L, PP)), tr(mmul(L, PM)), ext_even(L), ext_even(LR)))
    tl, tl2 = q5(tr(L)), q5(tr(L2))
    if tl and tl2 and tl != (0, 0):
        # (u + v s)/(a + b s)^2, computed in Q(sqrt5)
        a, b = tl; den = (a * a + 5 * b * b, 2 * a * b); u, v = tl2
        nrm = den[0] ** 2 - 5 * den[1] ** 2
        inv["ratio"] = ((u * den[0] - 5 * v * den[1]) / nrm, (v * den[0] - u * den[1]) / nrm)
    INV[r] = inv
    print("   r = %d: relations (S L)^3 = I, S^2 = P_inv, G^2 = 5, C^3 = I, C-equivariance, X R^-1 = P_inv C, dims 3 + 2: %s;"
          " G_r = %s; tr L = %s; tr(L^2)/(tr L)^2 = %s; on W_+: tr L = %s, tr LR = %s; on W_-: tr L = %s, tr LR = %s;"
          " Ext^even: tr L = %s, tr LR = %s" % (r, rel, fmt(inv["G"]), fmt(inv["trL"]), fmt(inv["ratio"]), fmt(inv["trL_Wp"]),
          fmt(inv["trLR_Wp"]), fmt(inv["trL_Wm"]), fmt(inv["trLR_Wm"]), fmt(inv["ext_L"]), fmt(inv["ext_LR"])))
def conj(p): return (p[0], -p[1]) if p else None
keys = ["G", "trL", "ratio", "trL_Wp", "trL_Wm", "trLR_Wp", "trLR_Wm", "ext_L", "ext_LR"]
gal = all(INV[1][k] == INV[4][k] and INV[2][k] == INV[3][k] and INV[2][k] == conj(INV[1][k]) for k in keys) \
    and all(INV[2]["raw"][i] == INV[1]["raw"][i].frob2() for i in range(6))
ok["weil"] = rel_ok and INV[1]["G"] == (0, -1) and INV[2]["G"] == (0, 1) and INV[1]["ratio"] == (0, Fr(1, 5)) \
    and INV[2]["ratio"] == (0, Fr(-1, 5)) and INV[1]["ext_L"] == (Fr(7, 2), Fr(-3, 2)) and INV[1]["ext_LR"] == (Fr(5, 2), Fr(-1, 2)) \
    and INV[2]["ext_L"] == (Fr(7, 2), Fr(3, 2)) and INV[2]["ext_LR"] == (Fr(5, 2), Fr(1, 2)) and gal
print("Galois z -> z^2 (sqrt5 -> -sqrt5) carries every r = 1 invariant to r = 2's, and r = 4 equals r = 1, r = 3 equals r = 2: %s" % gal)
# ---------------------------------------------------------------- Weyl-24 (r = 1)
G, L, Li, S, Si = weil(1)
Xs, Zc = mz(5), mz(5)
for j in range(5): Xs[(j + 1) % 5][j] = ONE; Zc[j][j] = Z5.zp(j)
def mpow(A, k):
    R = mid(5)
    for _ in range(k): R = mmul(R, A)
    return R
V = [(a, b) for a in range(5) for b in range(5) if (a, b) != (0, 0)]
D = {v: mscal(mmul(mpow(Xs, v[0]), mpow(Zc, v[1])), Z5.zp(3 * v[0] * v[1])) for v in V}
tot = mz(5)
for v in V: tot = madd(tot, D[v])
sum_ok = tot == mscal(madd(mid(5), mscal(P, 5), -1), -1)
def ad(g, gi, v):
    M = mmul(mmul(g, D[v]), gi)
    for w in V:
        for ph in range(5):
            if M == mscal(D[w], Z5.zp(ph)): return w, ph
    return None
R = mmul(mmul(S, Li), Si); Ri = mmul(mmul(S, L), Si); C = mmul(Li, Si); Ci = mmul(C, C)
gens = [(L, Li), (S, Si)]
perm_ok = all(ad(g, gi, v) is not None and ad(g, gi, v)[1] == 0 for g, gi in gens for v in V)
orb = {V[0]}; fr = [V[0]] if perm_ok else []
while fr:
    nx = []
    for v in fr:
        for g, gi in gens:
            w = ad(g, gi, v)[0]
            if w not in orb: orb.add(w); nx.append(w)
    fr = nx
LR, LRi = mmul(L, R), mmul(Ri, Li)
lr = {v: ad(LR, LRi, v) or ((None, None), None) for v in V}
fixed = [v for v in V if lr[v][0] == v]
anti = sorted(v for v in V if lr[v][0] == ((-v[0]) % 5, (-v[1]) % 5))
line = all((b - 3 * a) % 5 == 0 for a, b in anti)
cperm = {v: ad(C, Ci, v) for v in V}
def split(sign):
    pairs = sorted({tuple(sorted([v, ((-v[0]) % 5, (-v[1]) % 5)])) for v in V})
    idx = {p: i for i, p in enumerate(pairs)}; Mx = np.zeros((12, 12), dtype=complex)
    for p in pairs:
        w, ph = cperm[p[0]]; w2, ph2 = cperm[p[1]]
        q = tuple(sorted([w, w2])); assert q in idx
        # D(p0) + sign D(p1) -> z^ph D(w) + sign z^ph2 D(w2); expressed on the basis D(q0) + sign D(q1)
        c0 = np.exp(2j * np.pi * ph / 5) if w == q[0] else sign * np.exp(2j * np.pi * ph2 / 5)
        Mx[idx[q], idx[p]] = c0
    ev = np.linalg.eigvals(Mx)
    return [int(sum(1 for e in ev if abs(e - np.exp(2j * np.pi * k / 3)) < 1e-9)) for k in range(3)]
cdims = [split(1), split(-1)] if all(cperm[v] is not None for v in V) else None
ok["weyl"] = sum_ok and perm_ok and len(orb) == 24 and fixed == [] and anti == [(1, 3), (2, 1), (3, 4), (4, 2)] and line \
    and cdims == [[4, 4, 4], [4, 4, 4]]
print("Weyl-24: sum_{v != 0} D(v) = -(I - 5 P_inv): %s; Ad(L), Ad(S) permute the 24 with phase 1: %s; orbit %d; L R fixes %d,"
      " sends to -v exactly %s (on b = 3a: %s); Ad(C_fib) eigenvalue multiplicities (1, w, w^2) on even and odd: %s"
      % (sum_ok, perm_ok, len(orb), len(fixed), anti, line, cdims))
print("DECISIVE: the C-equivariant triples of SL(2, F_5) with X R^-1 = +C generate order <= 6, and all 240 faithful lifts of X R^-1 = +-C have"
      " X R^-1 = -C: %s" % ok["2I"])
print("DECISIVE: Weil(5, r) relations, G_r = -+ sqrt5 and tr(L^2)/(tr L)^2 = +- sqrt5/5 for r in {1, 4} / {2, 3}, Ext^even"
      " tr L = (7 -+ 3 sqrt5)/2, tr LR = (5 -+ sqrt5)/2, Galois-conjugate on W_+, W_- and Ext^even: %s" % ok["weil"])
print("DECISIVE: Weyl-24: the sum identity, the transitive phase-1 action, L R antipodal on (1, 3), (2, 1), (3, 4), (4, 2), [4, 4, 4]"
      " twice: %s" % ok["weyl"])
good = all(ok.values()) and not CONTROL
print("NOT COMPUTED: E1, E4 and the curved K_skew^k, on B_{m, c_2} over Q_216 = O_243 / K_27 and on O_27, which the card does not"
      " construct and main does not define")
print("RESULT: %s" % ("RETURN: the defined parts hold; the block parts are not decidable from the card" if good else "the defined parts do not reproduce"))
sys.exit(0 if good else 1)
