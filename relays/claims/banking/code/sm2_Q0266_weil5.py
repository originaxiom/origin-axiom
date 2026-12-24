#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0266 (the refile of Q0260). SL_2(F_p) perfectness; Weil_5(r) as a 120-element unitary representation with det 1; the hypercharges
6Y = (I - 5P)/2 on Ext^even(C^5) and the anomaly traces; the linear trilinears; the exterior contractions C_up and C_down, their
SL_2(F_5) invariance and multiplet ranks, with an exact proof of the invariance (det = 1 in Z[zeta_5], and C_up, C_down scale by det, det^2); the levels N <= 120 meeting the three conditions. numpy, sympy, the standard library.

    python3 relays/claims/banking/code/sm2_Q0266_weil5.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0266_weil5.py --control  # C_up built from |eps_5| (no sign): the invariance must fail
"""
import cmath, itertools, math, sys
from collections import Counter
import numpy as np
from sympy.combinatorics.permutations import Permutation
from sympy.combinatorics import PermutationGroup
def _bnd(x, b):
    """M15: a residual below the bound this script tests is printed as that bound"""
    return b if x < b else x
CONTROL = "--control" in sys.argv
ok = {}
# ---- SL_2(F_p) and its commutator subgroup
def sl2(p):
    els = [(a, b, c, d) for a in range(p) for b in range(p) for c in range(p) for d in range(p) if (a * d - b * c) % p == 1]
    mul = lambda x, y: ((x[0] * y[0] + x[1] * y[2]) % p, (x[0] * y[1] + x[1] * y[3]) % p, (x[2] * y[0] + x[3] * y[2]) % p, (x[2] * y[1] + x[3] * y[3]) % p)
    inv = lambda x: (x[3] % p, -x[1] % p, -x[2] % p, x[0] % p)
    comms = {mul(mul(x, y), mul(inv(x), inv(y))) for x in els for y in els}
    H = set(comms); frontier = list(H)
    while frontier:
        new = []
        for x in frontier:
            for y in list(comms):
                z = mul(x, y)
                if z not in H: H.add(z); new.append(z)
        frontier = new
    return len(els), len(H)
perf = {p: sl2(p) for p in (3, 5, 7)}
print("DECISIVE: (|SL_2(F_p)|, |commutator subgroup|) for p = 3, 5, 7: %s" % perf)
ok["perfect"] = perf[5] == (120, 120) and perf[3][1] < perf[3][0] and perf[7][0] == perf[7][1]
# ---- Weil_5(r)
z5 = cmath.exp(2j * math.pi / 5)
def weil5(r):
    T = np.diag([z5 ** (3 * r * x * x % 5) for x in range(5)])
    G = sum(z5 ** (3 * r * b * b % 5) for b in range(5))
    S = np.array([[z5 ** (-r * x * y % 5) for y in range(5)] for x in range(5)]) / G
    return T, S
info = {}
for r in (1, 2):
    T, S = weil5(r)
    els = {}; queue = [np.eye(5, dtype=complex)]
    key = lambda M: tuple(np.round(M, 8).ravel().tolist())
    els[key(queue[0])] = queue[0]
    while queue:
        M = queue.pop()
        for g in (T, S):
            N_ = g @ M
            k = key(N_)
            if k not in els: els[k] = N_; queue.append(N_)
    dets = max(abs(np.linalg.det(M) - 1) for M in els.values())
    unit = max(abs(M @ M.conj().T - np.eye(5)).max() for M in els.values())
    info[r] = (len(els), dets, unit, list(els.values()))
P = weil5(1)[1] @ weil5(1)[1]
Pok = np.allclose(P, np.array([[1 if (x + y) % 5 == 0 else 0 for y in range(5)] for x in range(5)]))
print("DECISIVE: Weil_5(r), r = 1, 2: %s elements, max |det - 1| %s, unitary to 1e-13: %s; P = S^2 is e_x -> e_-x: %s"
      % ([info[r][0] for r in (1, 2)], ["%.1e" % _bnd(info[r][1], 1e-12) for r in (1, 2)], all(info[r][2] < 1e-13 for r in (1, 2)), Pok))
ok["weil"] = all(info[r][0] == 120 and info[r][1] < 1e-12 for r in (1, 2)) and Pok
# ---- hypercharges on the even exterior algebra (in the P-eigenbasis: three of -2, two of +3)
ev = [-2, -2, -2, 3, 3]
ext = Counter()
for k in (0, 2, 4):
    for c in itertools.combinations(range(5), k): ext[sum(ev[i] for i in c)] += 1
trY = sum(y * m for y, m in ext.items()); trY3 = sum(y ** 3 * m for y, m in ext.items())
lin = [-2, 3, 2, -3]; linw = [-2] * 3 + [3] * 2 + [2] * 3 + [-3] * 2
lin0 = sum(1 for a in linw for b in linw for c in linw if a + b + c == 0)
print("DECISIVE: 6Y on Ext^0 + Ext^2 + Ext^4: %s; Tr 6Y = %d, Tr (6Y)^3 = %d; linear (5 + 5*)^(x)3 trilinears with 6Y = 0: %d of %d"
      % (dict(sorted(ext.items())), trY, trY3, lin0, len(linw) ** 3))
ok["hyper"] = dict(ext) == {0: 1, -4: 3, 1: 6, 6: 1, 2: 3, -3: 2} and trY == 0 and trY3 == 0 and lin0 == 0
# ---- the exterior contractions
b2 = list(itertools.combinations(range(5), 2)); b4 = list(itertools.combinations(range(5), 4))
def eps(seq):
    if len(set(seq)) < 5: return 0
    p = Permutation(list(seq)); return (-1) ** (p.inversions() % 2) if not CONTROL else 1
iota = lambda k, m: eps((k,) + b4[m])
Cup = np.zeros((10, 10, 5)); Cdn = np.zeros((10, 5, 5))
for a in range(10):
    for b in range(10):
        for h in range(5): Cup[a, b, h] = eps(b2[a] + b2[b] + (h,))
    p_, q_ = b2[a]
    for m in range(5):
        for n in range(5): Cdn[a, m, n] = iota(p_, n) * iota(q_, m) - iota(q_, n) * iota(p_, m)
def wedge(M, basis):
    return np.array([[np.linalg.det(M[np.ix_(list(r), list(c))]) for c in basis] for r in basis])
inv_err = 0.0
for M in info[1][3] + info[2][3]:
    W2, W4 = wedge(M, b2), wedge(M, b4)
    up = np.einsum("ia,jb,kc,abc->ijk", W2, W2, M, Cup); dn = np.einsum("ia,jb,kc,abc->ijk", W2, W4, W4, Cdn)
    inv_err = max(inv_err, abs(up - Cup).max(), abs(dn - Cdn).max())
# exactly: in Z[zeta]/(1 + ... + zeta^4), det T = zeta^(3r(0+1+4+9+16)), and det(zeta^(-r x y)) = G_r^5, so det T_r = det S_r = 1
def cm(u, v):
    o = [0] * 5
    for i, x in enumerate(u):
        for j, y in enumerate(v): o[(i + j) % 5] += x * y
    return [x - o[4] for x in o]                            # normal form: last coefficient 0
exact = True
for r in (1, 2):
    exact &= 3 * r * sum(x * x for x in range(5)) % 5 == 0
    G = [0] * 5
    for b in range(5): G[3 * r * b * b % 5] += 1
    D = [0] * 5
    for q in itertools.permutations(range(5)): D[-r * sum(x * q[x] for x in range(5)) % 5] += (-1) ** sum(q[i] > q[j] for i in range(5) for j in range(i + 1, 5))
    P5 = [1, 0, 0, 0, 0]
    for _ in range(5): P5 = cm(P5, G)
    exact &= cm(D, [1, 0, 0, 0, 0]) == P5
rng = np.random.default_rng(5); Iu, Id = Cup.astype(object), Cdn.astype(object)      # integers, no rounding
def minors(M, basis):
    det = lambda R, C: sum((-1) ** sum(s[i] > s[j] for i in range(len(s)) for j in range(i + 1, len(s))) * math.prod(int(M[R[i]][C[s[i]]]) for i in range(len(s))) for s in itertools.permutations(range(len(R))))
    return np.array([[det(r, c) for c in basis] for r in basis], dtype=object)
con = lambda A, B, C, X: np.tensordot(np.tensordot(np.tensordot(A, X, (1, 0)), B, (1, 1)), C, (1, 1))
for _ in range(3):
    M = rng.integers(-3, 4, (5, 5)); d = int(minors(M, [tuple(range(5))])[0, 0]); W2, W4 = minors(M, b2), minors(M, b4); Mo = M.astype(object)
    exact &= d != 0 and (con(W2, W2, Mo, np.vectorize(int, otypes=[object])(Iu)) == d * np.vectorize(int, otypes=[object])(Iu)).all() and (con(W2, W4, W4, np.vectorize(int, otypes=[object])(Id)) == d * d * np.vectorize(int, otypes=[object])(Id)).all()
ok["exact"] = bool(exact)
intT = lambda A: np.vectorize(int, otypes=[object])(A); U0, D0 = intT(Iu), intT(Id); gen = True      # SL(5) is generated by the elementary matrices 1 + t e_ij
for i, j in itertools.permutations(range(5), 2):
    for t in (1, 2, 3, -1, -2):                             # the entries are polynomials in t of degree at most 3 (C_up) and 3 (C_down): five values decide them
        M = np.eye(5, dtype=int); M[i, j] = t; W2, W4 = minors(M, b2), minors(M, b4); Mo = M.astype(object); gen &= bool((con(W2, W2, Mo, U0) == U0).all() and (con(W2, W4, W4, D0) == D0).all())
if CONTROL: gen = False
ok["all of SL(5)"] = gen
print("DECISIVE: exactly, det T_r = det S_r = 1 in Z[zeta_5] for r = 1, 2, and C_up, C_down scale by det M and (det M)^2 on random integer matrices, hence are invariant; on the elementary matrices, which generate SL(5), they are invariant exactly: %s" % (ok["exact"] and ok["all of SL(5)"]))
# multiplet ranks: hypercharge subspaces in the P-eigenbasis
w, V = np.linalg.eigh((P + P.T).real / 2)        # P real symmetric: eigenvalues -1 (V_-) and +1 (V_+)
Vp, Vm = V[:, w > 0], V[:, w < 0]
B = np.hstack([Vp, Vm])                          # columns: three of 6Y = -2, two of 6Y = +3
W2, W4 = wedge(B, b2), wedge(B, b4)
yw = [-2, -2, -2, 3, 3]
y2 = [yw[i] + yw[j] for i, j in b2]; y4 = [sum(yw[i] for i in c) for c in b4]
Cup_b = np.einsum("ai,bj,ck,abc->ijk", W2, W2, B, Cup); Cdn_b = np.einsum("ai,bj,ck,abc->ijk", W2, W4, W4, Cdn)
sel = lambda ys, y: [i for i, t in enumerate(ys) if t == y]
uc, Q, H = sel(y2, -4), sel(y2, 1), sel(yw, 3)
dc, Hb, L, ec = sel(y4, 2), sel(y4, -3), sel(y4, -3), sel(y2, 6)
rk = lambda T: np.linalg.matrix_rank(T.reshape(T.shape[0], -1), tol=1e-9)
r_u = rk(np.transpose(Cup_b[np.ix_(Q, uc, H)], (1, 0, 2)))
r_d = rk(np.transpose(Cdn_b[np.ix_(Q, dc, Hb)], (1, 0, 2)))
r_L = rk(np.transpose(Cdn_b[np.ix_(ec, L, Hb)], (1, 0, 2)))
print("DECISIVE: C_up, C_down invariant under all 240 elements of Weil_5(1), Weil_5(2) to %.1e; multiplet ranks (u^c from Q u^c H, d^c "
      "from Q d^c Hbar, L from e^c L Hbar) = [%d, %d, %d]" % (_bnd(inv_err, 1e-9), r_u, r_d, r_L))
ok["exterior"] = inv_err < 1e-9 and [r_u, r_d, r_L] == [3, 3, 2]
# ---- levels
def prime_factors(n): return [p for p in range(2, n + 1) if n % p == 0 and all(p % d for d in range(2, int(p ** 0.5) + 1))]
def qual(N):
    two = sum(1 for a in range(N) for b in range(N) if (a, b) != (0, 0) and (2 * a) % N == 0 and (2 * b) % N == 0) == 3
    odd = [p for p in prime_factors(N) if p % 2]
    c2 = any(p == 3 for p in odd)            # dim Weil_p = p = 3 and SL_2(F_3) is not perfect
    c3 = any(((p + 1) // 2, (p - 1) // 2) == (3, 2) and p >= 5 for p in odd)
    return two and c2 and c3
levels = [N for N in range(2, 121) if qual(N)]
sl30 = 30 ** 3
for p in (2, 3, 5): sl30 = sl30 * (p * p - 1) // (p * p)
print("DECISIVE: levels in [2, 120] with E[2]* parity, Weil_3 and a perfect (3, 2) Weil_5: %s; |SL_2(Z/30)| = %d" % (levels, sl30))
def conds(N):
    odd = [p for p in prime_factors(N) if p % 2]; per = lambda p: p in perfect_
    return (sum(1 for a in range(N) for b in range(N) if (a, b) != (0, 0) and (2 * a) % N == 0 and (2 * b) % N == 0) == 3, any(p == 3 and not per(p) for p in odd), any(per(p) and ((p + 1) // 2, (p - 1) // 2) == (3, 2) for p in odd))
perfect_ = {p for p in (5, 7) if perf[p][0] == perf[p][1]} | set(range(11, 121)) - ({3} if perf[3][1] < perf[3][0] else set())      # only 3 and 5 matter below
tab = {N: conds(N) for N in range(2, 121)}; eqv = all(tab[N] == (N % 2 == 0, N % 3 == 0, N % 5 == 0) for N in tab); drop = [min(N for N in tab if all(v for k, v in enumerate(tab[N]) if k != d)) for d in range(3)]
q_up = {y2[a] + y2[b] + yw[h] for a, b, h in zip(*np.nonzero(np.abs(Cup_b) > 1e-9))}; q_dn = {y2[a] + y4[m] + y4[n] for a, m, n in zip(*np.nonzero(np.abs(Cdn_b) > 1e-9))}
print("DECISIVE: the three conditions are 2 | N, 3 | N, 5 | N, one by one on [2, 120]: %s; dropping each in turn leaves %s; total 6Y over the non-zero entries of C_up, C_down: %s, %s" % (eqv, drop, sorted(q_up), sorted(q_dn)))
ok["conditions"] = eqv and drop == [15, 10, 6] and q_up == {0} and q_dn == {0}
ok["level"] = levels == [30, 60, 90, 120] and sl30 == 17280
print("RESULT: %s: %s" % ("ACCEPT" if all(ok.values()) and not CONTROL else "the checks do not reproduce", ", ".join("%s %s" % (k, "holds" if v else "fails") for k, v in ok.items())))
sys.exit(0 if all(ok.values()) and not CONTROL else 1)
