#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0252 (the refile of Q0216), invariant quadratic forms on Q0008's bundles and the sectors P_2, P_6, P_10. Standard library and
numpy (integers, integers mod 1201; floats only for D_5's golden-ratio characters and one comparison of lengths, with a margin).

    python3 relays/claims/banking/code/sm2_Q0252_forms.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0252_forms.py --control  # the wrong sign of the Gauss constant: no representation, exit 1

  * SL(2, F_25), F_25 = F_5[d]/(d^2 - 2), all 15600 elements. The Weil representation as 25 x 25 matrices mod 1201, U(b): psi(b x^2),
    w = [[0, -1], [1, 0]]: -(1/5) sum psi(-2 x y), built along the generators and tested against every right multiplication by a generator, so it is a
    representation; its trace against the card's closed formula on every element.
  * W_13 (even functions) and Lambda^2 W_13: norms, Frobenius-Schur indicators; P_k induced from psi_k, their norms, indicators
    and multiplicities in Lambda^2 W_13.
  * V = Lambda^2(W_13 + R^3), dimension 120: <V, V> and the average of Sym^2 V, with R^3 = 3 trivial and R^3 = sgn + V_2 of D_5.
  * The 14,400 trace pairs on the half-spin 128: T_ij = (i/2) e_i e_j, traces from words in the Clifford generators, of which only the empty word (and
    the full one, never reached by at most four letters) has a trace on S+.
  * Riley's a, b over Z[omega], omega -> 3 + 3d: a w = w b, the longitude, surjectivity; the spectra on U(F_25); G/ker(psi_k) as nonzero
    vectors modulo the scalars xi^j with kj = 0 mod 24, its size and its orbits under <a, longitude>.
  * chi_2 + chi_10 - 2 chi_6: value counts; and, off trace +-2, its dependence on the trace alone, so the search over Z[omega] traces t with
    4 cosh L = |t|^2 + |t^2 - 4| is complete (|t|^2 >= 9 gives at least 14).
"""
import sys, itertools
from collections import Counter
from math import gcd, sqrt
import numpy as np

CONTROL = "--control" in sys.argv
ok = {}; p = 1201
# ---------------------------------------------------------------- F_25 and the group
add = np.array([[(x % 5 + y % 5) % 5 + 5 * ((x // 5 + y // 5) % 5) for y in range(25)] for x in range(25)])
mul = np.array([[((x % 5) * (y % 5) + 2 * (x // 5) * (y // 5)) % 5 + 5 * (((x % 5) * (y // 5) + (x // 5) * (y % 5)) % 5) for y in range(25)] for x in range(25)])
neg = np.array([next(y for y in range(25) if add[x, y] == 0) for x in range(25)])
Tr = np.array([2 * (x % 5) % 5 for x in range(25)])
def order(x):
    k, y = 1, x
    while y != 1: y = mul[y, x]; k += 1
    return k
xi = next(x for x in range(2, 25) if order(x) == 24)
log = {}; y = 1
for k in range(24): log[int(y)] = k; y = mul[y, xi]
eta = np.array([0] + [1 if log[x] % 2 == 0 else -1 for x in range(1, 25)])
def mmul(A, B):                                             # arrays (..., 4) of a, b, c, d
    a, b, c, d = np.moveaxis(A, -1, 0); e, f, g, h = np.moveaxis(B, -1, 0)
    return np.stack([add[mul[a, e], mul[b, g]], add[mul[a, f], mul[b, h]], add[mul[c, e], mul[d, g]], add[mul[c, f], mul[d, h]]], -1)
G = np.array([g for g in itertools.product(range(25), repeat=4) if add[mul[g[0], g[3]], neg[mul[g[1], g[2]]]] == 1])
code = lambda A: ((A[..., 0] * 25 + A[..., 1]) * 25 + A[..., 2]) * 25 + A[..., 3]
IDX = -np.ones(25 ** 4, dtype=np.int64); IDX[code(G)] = np.arange(len(G)); n = len(G)
idx = lambda g: int(IDX[code(np.array(g))])
sq = IDX[code(mmul(G, G))]; minus = IDX[code(np.stack([neg[G[:, i]] for i in range(4)], -1))]
# ---------------------------------------------------------------- the Weil representation mod 1201
g0 = next(g for g in range(2, p) if all(pow(g, (p - 1) // q, p) != 1 for q in (2, 3, 5)))
z5, z24 = pow(g0, (p - 1) // 5, p), pow(g0, (p - 1) // 24, p)
psi = np.array([pow(z5, int(Tr[x]), p) for x in range(25)])
def rhoU(b): return np.diag([int(psi[mul[b, mul[x, x]]]) for x in range(25)])
c5 = pow(5, -1, p) * (1 if CONTROL else -1) % p
rhow = np.array([[c5 * int(psi[neg[mul[2, mul[x, y]]]]) % p for y in range(25)] for x in range(25)])
gens = [((1, 1, 0, 1), rhoU(1)), ((1, 5, 0, 1), rhoU(5)), ((0, neg[1], 1, 0), None)]
gens[2] = ((0, int(neg[1]), 1, 0), rhow)
REP = np.zeros((n, 25, 25), dtype=np.int64); seen = np.zeros(n, dtype=bool)
e = idx((1, 0, 0, 1)); REP[e] = np.eye(25, dtype=np.int64); seen[e] = True; fr = np.array([e])
right = [IDX[code(mmul(G, np.array(g)[None, :]))] for g, _ in gens]
while len(fr):
    nx = []
    for r, (_, M) in zip(right, gens):
        t = r[fr]; new = ~seen[t]
        if new.any(): REP[t[new]] = REP[fr[new]] @ M % p; seen[t[new]] = True; nx.append(t[new])
    fr = np.concatenate(nx) if nx else np.array([], dtype=int)
hom = bool(seen.all()) and all((REP[r] == REP @ M % p).all() for r, (_, M) in zip(right, gens))
lift = lambda v: np.where(v > p // 2, v - p, v)
chi = lift(np.trace(REP, axis1=1, axis2=2) % p)
inv = np.array([0] + [next(y for y in range(25) if mul[x, y] == 1) for x in range(1, 25)])
def closed(g):                                              # the card's formula
    a, b, c, d = g
    if c == 0:
        if a != 1: return eta[a]
        return 25 if b == 0 else -5 * eta[mul[2, b]]
    t = mul[mul[2, add[add[a, d], 3]], inv[c]]              # 2 (a + d - 2) / c
    s = 25 if t == 0 else -5 * eta[t]
    return -eta[c] * s // 5
ok["Weil"] = n == 15600 and hom and all(closed(g) == x for g, x in zip(G.tolist(), chi.tolist()))
del REP
# ---------------------------------------------------------------- characters
W = (chi + chi[minus]) // 2; L2 = (W * W - W[sq]) // 2
avg = lambda v: (int(v.sum()) // n) if int(v.sum()) % n == 0 else None
ok["W_13"] = W[e] == 13 and avg(W * W) == 1 and avg(W[sq]) == 1 and L2[e] == 78 and avg(L2 * L2) == 3 and avg(L2[sq]) == 3
def induced(k):                                             # sum over the lines [1 : m], [0 : 1] fixed by g of psi_k(eigenvalue), mod p
    pw = np.array([0] + [pow(z24, k * log[x] % 24, p) for x in range(1, 25)])
    a, b, c, d = G.T; out = np.zeros(n, dtype=np.int64)
    # g (1, m)^T = (a + b m, c + d m): fixed when c + d m = m (a + b m), eigenvalue a + b m; g (0, 1)^T = (b, d): fixed when b = 0
    for m in range(25):
        ev = add[a, mul[b, m]]; fix = add[c, mul[d, m]] == mul[m, ev]; out += np.where(fix, pw[ev], 0)
    out += np.where(b == 0, pw[d], 0)
    return out % p
P = {k: induced(k) for k in (2, 4, 6, 8, 10)}; Pbar = {k: induced(-k) for k in P}
ninv = pow(n, -1, p); mavg = lambda v: int((v % p).sum() % p * ninv % p)
ok["P_k"] = all(mavg(P[k] * Pbar[j] % p) == int(k == j) for k in P for j in P) and all(mavg(P[k][sq]) == 1 for k in P) \
    and ((P[2] + P[6] + P[10] - L2) % p == 0).all()
frob = np.array([mul[mul[mul[mul[x, x], x], x], x] for x in range(25)]); fidx = IDX[code(frob[G])]
ok["Frobenius"] = all((P[k][fidx] == P[j]).all() for k, j in ((2, 10), (6, 6), (10, 2)))
# ---------------------------------------------------------------- invariant forms on V = Lambda^2 (W + R^3)
def form_dims(classes):                                     # classes: (weight, chi_{R3}(h), chi_{R3}(h^2)[, h^4]) of the finite group acting on R^3
    comm = sym = 0.0
    for w, c1, c2, c4 in classes:
        v = L2 + W * c1 + (c1 * c1 - c2) / 2                # chi_V(g, h)
        v2 = L2[sq] + W[sq] * c2 + (c2 * c2 - c4) / 2       # chi_V(g^2, h^2)
        comm += w * (v * v).sum() / n; sym += w * ((v * v + v2) / 2).sum() / n
    return comm, sym
trivial = [(1.0, 3, 3, 3)]
g5 = (sqrt(5) - 1) / 2; h5 = (-sqrt(5) - 1) / 2             # 2 cos(2 pi/5), 2 cos(4 pi/5)
D5 = [(0.1, 3, 3, 3), (0.2, 1 + g5, 1 + h5, 1 + g5), (0.2, 1 + h5, 1 + g5, 1 + h5), (0.5, -1.0, 3, 3)]
geo, joi = form_dims(trivial), form_dims(D5)
ok["forms"] = all(abs(x - y) < 1e-6 for x, y in zip(geo + joi, (21, 15, 7, 7)))
print("invariant (commutant, symmetric forms): geometric (%d, %d), joined (%d, %d)" % (round(geo[0]), round(geo[1]), round(joi[0]), round(joi[1])))
def word(ls):                                               # a product of distinct-or-repeated generators, e_i^2 = 1: sign and sorted support
    s, o = 1, []
    for x in ls:
        k = sum(1 for y in o if y > x); s *= (-1) ** k
        if x in o: o.remove(x)
        else: o = sorted(o + [x])
    return s, tuple(o)
prs = list(itertools.combinations(range(16), 2)); trS = {}
for A_ in prs:
    for B_ in prs: s_, o_ = word(A_ + B_); trS[A_, B_] = -s_ * 128 // 4 if not o_ else 0      # (i/2)^2 = -1/4; dim S+ = 128
ok["trace pairs"] = len(trS) == 14400 and all(v == (32 if k[0] == k[1] else 0) for k, v in trS.items())
# ---------------------------------------------------------------- Riley
class Zw:                                                   # x + y omega, omega^2 = omega - 1
    def __init__(s, x, y=0): s.x, s.y = x, y
    def __add__(s, o): return Zw(s.x + o.x, s.y + o.y)
    def __mul__(s, o): return Zw(s.x * o.x - s.y * o.y, s.x * o.y + s.y * o.x + s.y * o.y)
    def __eq__(s, o): return (s.x, s.y) == (o.x, o.y)
def zm(A, B): return [[A[i][0] * B[0][j] + A[i][1] * B[1][j] for j in range(2)] for i in range(2)]
def zi(A): m = Zw(-1); return [[A[1][1], m * A[0][1]], [m * A[1][0], A[0][0]]]
one, zero, om = Zw(1), Zw(0), Zw(0, 1)
a, b = [[one, one], [zero, one]], [[one, zero], [om, one]]; ai, bi = zi(a), zi(b)
prod = lambda *Ms: Ms[0] if len(Ms) == 1 else zm(Ms[0], prod(*Ms[1:]))
w = prod(b, ai, bi, a); lam = prod(w, a, bi, ai, b)
w25 = 3 + 5 * 3
def red(z): return int(add[(z.x % 5), mul[z.y % 5, w25]])
def r4(A): return tuple(red(A[i][j]) for i in range(2) for j in range(2))
A4, B4, L4 = r4(a), r4(b), r4(lam)
seen = np.zeros(n, dtype=bool); seen[e] = True; fr = np.array([e])
ra, rb = (IDX[code(mmul(G, np.array(g)[None, :]))] for g in (A4, B4))
while len(fr):
    t = np.unique(np.concatenate([ra[fr], rb[fr]])); t = t[~seen[t]]; seen[t] = True; fr = t
ok["Riley"] = prod(a, w) == prod(w, b) and prod(a, lam) == prod(lam, a) and bool(seen.all()) and L4 == (4, int(neg[15]), 0, 4) and add[mul[w25, w25], add[neg[w25], 1]] == 0
U = [idx((1, x, 0, 1)) for x in range(25)]
ok["peripheral"] = all([int(P[k][u]) for u in U] == [26] + [1] * 24 for k in (2, 6, 10))
def cover(k):
    H = [x for x in range(1, 25) if k * log[x] % 24 == 0]
    pts = {frozenset((int(mul[h, u]), int(mul[h, v])) for h in H) for u in range(25) for v in range(25) if (u, v) != (0, 0)}
    act = lambda g, s: frozenset((int(add[mul[g[0], u], mul[g[1], v]]), int(add[mul[g[2], u], mul[g[3], v]])) for u, v in s)
    left, orb = set(pts), 0
    while left:
        st = [left.pop()]; orb += 1
        while st:
            s = st.pop()
            for g in (A4, L4):
                q = act(g, s)
                if q in left: left.remove(q); st.append(q)
    return len(pts), orb
cov = [cover(k) for k in (2, 6, 10)]
ok["covers"] = cov == [(312, 24), (104, 8), (312, 24)]
# ---------------------------------------------------------------- the relative character
D = lift((P[2] + P[10] - 2 * P[6]) % p); cnt = dict(sorted(Counter(D.tolist()).items()))
tr = add[G[:, 0], G[:, 3]]; bytr = {t: set(D[tr == t].tolist()) for t in range(25)}
ok["relative character"] = cnt == {-6: 1300, 0: 13000, 6: 1300} and all(len(v) == 1 for v in bytr.values()) and all(D[u] == 0 for u in U)
best = {}
for x in range(-6, 7):
    for y in range(-6, 7):
        t = Zw(x, y); N = x * x + x * y + y * y; q = t * t + Zw(-4); M = q.x ** 2 + q.x * q.y + q.y ** 2
        if y == 0 and abs(x) <= 2: continue                 # elliptic, parabolic, central
        best[(x, y)] = (N + sqrt(M), next(iter(bytr[red(t)])))
star = 7 + sqrt(21); ab = prod(a, b); tab = ab[0][0] + ab[1][1]
short = sorted((v, k) for k, v in best.items() if v[0] < star - 1e-9)
ok["geodesic"] = (tab.x, tab.y) == (2, 1) and abs(best[(2, 1)][0] - star) < 1e-9 and best[(2, 1)][1] == 6 and int(D[idx(r4(ab))]) == 6 \
    and all(v[1] == 0 for v, _ in short) and all(x * x + x * y + y * y <= 7 for _, (x, y) in short) and len(short) > 0
print("sectors: Lambda^2 W_13 = P_2 + P_6 + P_10, all real and distinct %s; covers (index, cusps) %s; relative character %s" % (ok["P_k"] and ok["W_13"], cov, cnt))
print("hyperbolic traces in Z[omega] shorter than 4 cosh L = 7 + sqrt 21: %d, all with relative character 0: %s" % (len(short), ok["geodesic"]))
print("DECISIVE: the Weil character on all 15600 elements, Lambda^2 W_13 = P_2 + P_6 + P_10 real and distinct, and 15 and 7 invariant symmetric forms (commutants 21 and 7); Tr(T_a T_b) = 32 delta on 14,400 pairs: %s"
      % (ok["trace pairs"] and ok["Weil"] and ok["W_13"] and ok["P_k"] and ok["forms"]))
print("DECISIVE: Riley's a, b generate SL(2, F_25); the three sectors have equal peripheral spectra 1 + reg, exchanged by Frobenius as 2 <-> 10, with covers 312, 104, 312 and cusps 24, 8, 24: %s"
      % (ok["Riley"] and ok["peripheral"] and ok["Frobenius"] and ok["covers"]))
print("DECISIVE: chi_2 + chi_10 - 2 chi_6 takes -6, 0, 6 on 1300, 13000, 1300 elements, and ab with 4 cosh L = 7 + sqrt 21 is the shortest hyperbolic element where it is nonzero: %s"
      % (ok["relative character"] and ok["geodesic"]))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every number reproduces, and the effect names the freedom it proves" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
