#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0137, recomputed from the card's own definitions. Standard library only, exact integers.

    python3 relays/claims/banking/code/sm2_Q0137_e8.py            # the four parts
    python3 relays/claims/banking/code/sm2_Q0137_e8.py --control  # plants j^2 = +1 in C_4 (Spin(3) weights 10p): must exit 1

Definitions, as on the card:
  * F_25 = F_5[d]/(d^2 - 2), Tr(a + b d) = 2a.
  * Each pair {+-x} of F_25^* gets the weights (Tr(2 v_1 x^2), Tr(2 v_2 x^2)) mod 5. The pair {+-x} and the pair
    {+-2x} (2 = sqrt(-1) in F_5) carry opposite weights and make one real 2-plane: six planes in all.
  * The 64 Spin(13) weights: sum_k eps_k 4 (3 w_k mod 5) mod 20 in each coordinate. The 16: 0, +-4 w_k, and the SO(3)
    weights.
  * BD_5 commuting pairs:
    - in C_10, h_t = r^a_t j^(2 e_t): Spin(3) weights +-4 a_t + 10 e_t, SO(3) weights (0, +-8 a_t);
    - in C_4 = <r^a j>, h_t = (r^a j)^p_t: Spin(3) weights 5 p_t and 15 p_t, SO(3) weights (0, 10 p_t, 10 p_t).
  * alpha_Z adds 10 s_t to the Spin(3) weights. A spin structure sigma counts the weights equal to sigma, so k_R(sigma)
    is that number within R. The 120 is the pairwise sums of the 16; the 128 is the 64 plus the 2.
  * beta_j(e_t) = p_t mod 2; v_0 is the nonzero class with beta_j(v_0) = 0; the antiperiodic sigma have sigma(v_0) = 1.
  * SL(2, Z): v' = M v, (a, e)' = M (a, e), p' = M p, s' = M s, sigma' = M sigma. Twelve matrices of my own; the card
    does not list its own.
  * Degenerate 1D lattices: (v_1, v_2) F_5-dependent, not both 0. "Spinor modes" is read as the total
    sum_sigma k_128(sigma), the same count part (b) uses.
"""
import itertools, math, sys
from collections import Counter

CONTROL = "--control" in sys.argv
F = [(a, b) for a in range(5) for b in range(5)]
def mul(p, q): return ((p[0] * q[0] + 2 * p[1] * q[1]) % 5, (p[0] * q[1] + p[1] * q[0]) % 5)
def tr(p): return (2 * p[0]) % 5
def neg(x): return ((-x[0]) % 5, (-x[1]) % 5)
def add(p, q): return ((p[0] + q[0]) % 5, (p[1] + q[1]) % 5)
def smul(c, p): return ((c * p[0]) % 5, (c * p[1]) % 5)
NZ = [x for x in F if x != (0, 0)]
PAIRS, seen = [], set()
for x in NZ:
    if x not in seen: seen |= {x, neg(x)}; PAIRS.append(x)
PLANES, seen = [], set()
for x in PAIRS:
    if x in seen: continue
    y = mul((2, 0), x); y = y if y in PAIRS else neg(y); seen |= {x, y}; PLANES.append(x)
assert len(PAIRS) == 12 and len(PLANES) == 6
def indep(v1, v2): return (v1[0] * v2[1] - v1[1] * v2[0]) % 5 != 0
BASES = [(v1, v2) for v1 in NZ for v2 in NZ if indep(v1, v2)]
def wts(v1, v2):
    return [(tr(mul((2, 0), mul(v1, mul(x, x)))), tr(mul((2, 0), mul(v2, mul(x, x))))) for x in PLANES]
def w64(W):
    return Counter(tuple(sum(e * 4 * ((3 * w[t]) % 5) for e, w in zip(eps, W)) % 20 for t in range(2))
                   for eps in itertools.product((1, -1), repeat=6))
SIG = [(0, 0), (0, 1), (1, 0), (1, 1)]
ALPH = [(0, 1), (1, 0), (1, 1)]
PL = [("C10", (a1, e1), (a2, e2)) for a1, e1, a2, e2 in itertools.product(range(5), range(2), range(5), range(2))]
PL += [("C4", a, (p1, p2)) for a in range(5) for p1, p2 in itertools.product(range(4), repeat=2) if p1 % 2 or p2 % 2]
def htype(P):
    if P[0] == "C4": return "C4"
    (a1, e1), (a2, e2) = P[1], P[2]
    return {(0, 0): "C1", (0, 1): "C2", (1, 0): "C5", (1, 1): "C10"}[(int(math.gcd(a1, a2) % 5 != 0), int(bool(e1 or e2)))]
def spin3(P, s):
    if P[0] == "C10":
        (a1, e1), (a2, e2) = P[1], P[2]
        return [((g * 4 * a1 + 10 * e1 + 10 * s[0]) % 20, (g * 4 * a2 + 10 * e2 + 10 * s[1]) % 20) for g in (1, -1)]
    p1, p2 = P[2]
    m1, m2 = (10, 10) if CONTROL else (5, 15)
    return [((m1 * p1 + 10 * s[0]) % 20, (m1 * p2 + 10 * s[1]) % 20), ((m2 * p1 + 10 * s[0]) % 20, (m2 * p2 + 10 * s[1]) % 20)]
def so3(P):
    if P[0] == "C10":
        (a1, _), (a2, _) = P[1], P[2]
        return [(0, 0), ((8 * a1) % 20, (8 * a2) % 20), ((-8 * a1) % 20, (-8 * a2) % 20)]
    p1, p2 = P[2]; return [(0, 0), ((10 * p1) % 20, (10 * p2) % 20), ((10 * p1) % 20, (10 * p2) % 20)]
def k128(c64, P, s):
    return tuple(sum(c64[((10 * g[0] - w[0]) % 20, (10 * g[1] - w[1]) % 20)] for w in spin3(P, s)) for g in SIG)
def c120(W, P):
    L = [(0, 0)] + [tuple((g * 4 * w[t]) % 20 for t in range(2)) for w in W for g in (1, -1)] + so3(P)
    return Counter(((x[0] + y[0]) % 20, (x[1] + y[1]) % 20) for x, y in itertools.combinations(L, 2))

C64 = {b: w64(wts(*b)) for b in BASES}
ok = {}
# (a) the 64 weights
hist = Counter(tuple(sorted(Counter(c.values()).items())) for c in C64.values())
print("ordered F_5-bases of F_25: %d; multiplicity histograms of the 64 weights: %s" % (len(BASES), dict(hist)))
ok["a"] = len(BASES) == 480 and hist == Counter({((2, 12), (3, 12), (4, 1)): 480})
# (b) k_128 by peripheral image
tot = {}
for b in BASES:
    for P in PL:
        for s in ALPH: tot.setdefault(htype(P), set()).add(sum(k128(C64[b], P, s)))
print("commuting pairs in BD_5: %d; sum over the 4 spin structures of k_128, by <h_1, h_2>, over all bases and the 3 alpha_Z: %s"
      % (len(PL), {h: sorted(v) for h, v in sorted(tot.items())}))
ok["b"] = len(PL) == 160 and tot == {"C1": {8}, "C2": {8}, "C4": {0}, "C5": {4, 6}, "C10": {4, 6}}
# (c) C_4: the 120, beta_j, v_0, the iff
c_rows = Counter(); iff = True
for b in BASES:
    W = wts(*b)
    for P in PL:
        if P[0] != "C4": continue
        beta = (P[2][0] % 2, P[2][1] % 2)
        v0 = [v for v in SIG[1:] if (beta[0] * v[0] + beta[1] * v[1]) % 2 == 0][0]
        anti = [g for g in SIG[1:] if (g[0] * v0[0] + g[1] * v0[1]) % 2 == 1]
        c1 = c120(W, P); k1 = tuple(c1[(10 * g[0], 10 * g[1])] for g in [(0, 0), beta] + anti)
        for al in ALPH:
            kk = dict(zip(SIG, k128(C64[b], P, al)))
            collapse = all(c1[(10 * g[0], 10 * g[1])] == 0 and kk[g] == 0 for g in [al] + anti)
            iff &= collapse == (al != beta)
            c_rows[(al == beta, k1, tuple(kk.values()))] += 1
print("C_4 rows (alpha_Z == beta_j, k_120 on (0, beta_j, sigma_1, sigma_2), k_128 on the 4): %s; the iff holds: %s"
      % (dict(c_rows), iff))
ok["c"] = iff and set(k[1] for k in c_rows) == {(8, 4, 0, 0)} and set(k[2] for k in c_rows) == {(0, 0, 0, 0)}
# SL(2, Z) invariance
MATS = [((0, -1), (1, 0)), ((1, 1), (0, 1)), ((1, 0), (1, 1)), ((2, 1), (1, 1)), ((1, 2), (1, 3)), ((3, 2), (1, 1)),
        ((-1, 0), (0, -1)), ((2, 3), (1, 2)), ((5, 2), (2, 1)), ((1, -1), (0, 1)), ((4, 3), (5, 4)), ((0, 1), (-1, -2))]
assert all(m[0][0] * m[1][1] - m[0][1] * m[1][0] == 1 for m in MATS)
def act(m, u, mod): return tuple((m[i][0] * u[0] + m[i][1] * u[1]) % mod for i in range(2))
inv_ok = True
for m in MATS:
    for b in BASES:
        nb = (add(smul(m[0][0] % 5, b[0]), smul(m[0][1] % 5, b[1])), add(smul(m[1][0] % 5, b[0]), smul(m[1][1] % 5, b[1])))
        for P in PL:
            if P[0] == "C10":
                (a1, e1), (a2, e2) = P[1], P[2]; A, E = act(m, (a1, a2), 5), act(m, (e1, e2), 2)
                Q = ("C10", (A[0], E[0]), (A[1], E[1]))
            else: Q = ("C4", P[1], act(m, P[2], 4))
            inv_ok &= htype(Q) == htype(P)
            for s in ALPH:
                old = dict(zip(SIG, k128(C64[b], P, s))); new = dict(zip(SIG, k128(C64[nb], Q, act(m, s, 2))))
                inv_ok &= all(new[act(m, g, 2)] == old[g] for g in SIG)
print("twelve SL(2, Z) basis changes of my own: k_128 per spin structure and the type of <h_1, h_2> invariant: %s" % inv_ok)
ok["b"] = ok["b"] and inv_ok
# (d) degenerate 1D lattices
DEG = [(v1, v2) for v1 in F for v2 in F if not indep(v1, v2) and (v1, v2) != ((0, 0), (0, 0))]
SQ = {mul(x, x) for x in NZ}
dtab = Counter()
for b in DEG:
    c = w64(wts(*b)); line = b[0] if b[0] != (0, 0) else b[1]
    for P in PL:
        for s in ALPH: dtab[(htype(P), line in SQ, sum(k128(c, P, s)))] += 1
print("degenerate 1D lattices: %d; (type, direction a square in F_25^*, total k_128): %s" % (len(DEG), sorted(dtab)))
d_c4 = {k[2] for k in dtab if k[0] == "C4"} == {0}
d_triv = {(k[1], k[2]) for k in dtab if k[0] in ("C1", "C2")}
ok["d finding"] = d_c4 and d_triv == {(True, 24), (False, 32)}

print("DECISIVE: (a) all 480 bases give {2: 12, 3: 12, 4: 1}; (b) over the 160 pairs and 3 alpha_Z, k_128 = 0 on all 4"
      " spin structures exactly for C_4, total 8 for C_1 and C_2, 4 or 6 for C_5 and C_10, invariant under 12 SL(2, Z)"
      " changes; (c) on C_4, k_120 = (8, 4, 0, 0), the 128 silent, and the 248 collapses on alpha_Z and both"
      " v_0-antiperiodic structures iff alpha_Z != beta_j: %s" % (ok["a"] and ok["b"] and ok["c"]))
print("DECISIVE: (d) on degenerate 1D lattices C_4 gives 0, but C_1 and C_2 give 24 only when the line is spanned by a"
      " square of F_25^* (12 of the 24 directions) and 32 when by a non-square: %s" % ok["d finding"])
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("RETURN: (a) to (c) hold; (d) 'degenerate 1D lattices yield 24' holds on half the lines only"
                      if good else "the findings do not reproduce"))
sys.exit(0 if good else 1)
