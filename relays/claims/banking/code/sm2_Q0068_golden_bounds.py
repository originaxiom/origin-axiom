#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0068. (1) Golden kernels of W_{6,omega} - phi^{+-2} on the Borel principal series of SL(2, F_p), odd
p <= 251, one character of each exact order d | p - 1 (Galois conjugates of equal order have equal kernels, with phi^2 and phi^-2 possibly
exchanged, so both are counted); (2) the Q-nullities of W^2 - 3W + I on Rays(p) against P^1(F_p) at p = 5, 7, 23, 31; (3) the census by
category of all <L, R>-orbits on (Z/NZ)^3 at N = 49 and 81; (4) the new-fibre top of W_6^2 on H_0 of O_243^- against the bracket, refined
in extended precision. numpy, sympy, the standard library.

    python3 relays/claims/banking/code/sm2_Q0068_golden.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0068_golden.py --control  # W_{6,omega} built from L and R only (no C-conjugates): the census must move
"""
import cmath, math, sys
from collections import Counter
import numpy as np
import scipy.sparse as sps
from sympy import primerange, divisors, totient
CONTROL = "--control" in sys.argv
ok = {}
phi2, phim2 = (3 + 5 ** 0.5) / 2, (3 - 5 ** 0.5) / 2
mm = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
inv = lambda A: ((A[1][1], -A[0][1]), (-A[1][0], A[0][0]))
L, R = ((1, 1), (0, 1)), ((1, 0), (1, 1))
Cw = mm(L, inv(R))
Cp = [((1, 0), (0, 1)), Cw, mm(Cw, Cw)]
gens6 = [mm(mm(Cp[j], M), inv(Cp[j])) for j in range(3) for M in (L, R)] if not CONTROL else [L, R]
def prim_root(p):
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in {q for q in range(2, p) if (p - 1) % q == 0 and all(q % r for r in range(2, q))}): return g
def sector(p, k):
    """W_{6,omega} on functions f with f(lambda v) = chi(lambda) f(v), chi(g^m) = exp(2 pi i k m/(p-1)), in the basis of line representatives"""
    g = prim_root(p); lg = {pow(g, m, p): m for m in range(p - 1)}
    reps = [(1, b) for b in range(p)] + [(0, 1)]
    def rep_of(v):
        if v[0] % p: lam = v[0] % p; return (1, v[1] * pow(lam, -1, p) % p), lam
        return (0, 1), v[1] % p
    ix = {r: i for i, r in enumerate(reps)}; n = len(reps)
    chi = lambda lam: cmath.exp(2j * math.pi * k * lg[lam] / (p - 1))
    W = np.zeros((n, n), dtype=complex)
    for M in gens6:
        Mi = inv(M)
        for i, r in enumerate(reps):
            v = ((Mi[0][0] * r[0] + Mi[0][1] * r[1]) % p, (Mi[1][0] * r[0] + Mi[1][1] * r[1]) % p)   # (M f)(r) = f(M^-1 r)
            rr, lam = rep_of(v); W[i, ix[rr]] += chi(lam)
    return W
def nullity(A, tol=1e-7):
    s = np.linalg.svd(A, compute_uv=False); return int(sum(1 for x in s if x < tol * max(1, s[0])))
hits = []
for p in primerange(3, 252):
    for d in divisors(p - 1):
        k = (p - 1) // d                       # a character of exact order d
        W = sector(p, k); I = np.eye(W.shape[0])
        k1, k2 = nullity(W - phi2 * I), nullity(W - phim2 * I)
        if k1 or k2: hits.append((p, d, k1, k2, int(totient(d)), 1 if k % 2 == 0 else -1))
quad = sorted({h[0] for h in hits if h[1] == 2})
even = sorted({h[0] for h in hits if h[5] == 1 and h[1] > 1})       # pure ray covers: even characters other than the trivial one
print("DECISIVE: (1) principal-series sectors with a golden kernel, (p, d, k_phi^2, k_phi^-2, phi(d), chi(-1)): %s" % hits, flush=True)
print("DECISIVE: (1) primes with a hit at d = 2: %s; primes with a hit on an even character (descending to Rays): %s" % (quad, even))
ok["ps"] = quad == [5] and even == [5, 31]
# (2) Rays(p) against P^1(F_p)
def perm_space(p, kind):
    V = [(a, b) for a in range(p) for b in range(p) if (a, b) != (0, 0)]
    key = (lambda v: min(v, ((-v[0]) % p, (-v[1]) % p))) if kind == "rays" else (lambda v: min(((s * v[0]) % p, (s * v[1]) % p) for s in range(1, p)))
    pts = sorted({key(v) for v in V}); ix = {v: i for i, v in enumerate(pts)}; n = len(pts)
    A = np.zeros((n, n))
    for M in gens6:
        for i, v in enumerate(pts):
            u = ((M[0][0] * v[0] + M[0][1] * v[1]) % p, (M[1][0] * v[0] + M[1][1] * v[1]) % p); A[ix[key(u)], i] += 1
    return A
c0 = []
for p in (5, 7, 23, 31):
    Ar, Ap = perm_space(p, "rays"), perm_space(p, "p1")
    g = lambda A: nullity(A @ A - 3 * A + np.eye(A.shape[0]))
    c0.append(g(Ar) - g(Ap))
print("DECISIVE: (2) dim ker(W^2 - 3W + I) on Rays(p) minus on P^1(F_p) for p = 5, 7, 23, 31: %s" % c0)
ok["rays"] = c0 == [4, 0, 0, 8]
# (4) mod 243: the new-fibre top of W_6^2 on H_0 of O_243^-, refined in extended precision
def moves(N):
    return [lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
            lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]), lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0]),
            lambda v: (v[1], (v[1] * v[2] - v[0]) % N, v[2]), lambda v: ((v[0] * v[2] - v[1]) % N, v[0], v[2])]
def orbit_of(N, s0=(3, 3, 3)):
    f = moves(N)[:4]; O = {s0}; st = [s0]
    while st:
        v = st.pop()
        for h in f:
            u = h(v)
            if u not in O: O.add(u); st.append(u)
    return sorted(O)
O5 = orbit_of(243); ix5 = {v: i for i, v in enumerate(O5)}; n5 = len(O5)
minus = lambda v: ((v[0] * v[1] * v[2]) // 27) % 3 == 2
Om = [v for v in O5 if minus(v)]
Wsp = sps.lil_matrix((n5, n5))
for v in O5:
    for h in moves(243): Wsp[ix5[h(v)], ix5[v]] += 1
Wsp = Wsp.tocsr(); W2 = (Wsp @ Wsp).tocsr()
cyc = []; seen = set()
for v in Om:
    if v in seen: continue
    c = {v, (v[1], v[2], v[0]), (v[2], v[0], v[1])}; seen |= c; cyc.append(sorted(c))
m = len(cyc)
B0 = sps.lil_matrix((n5, m))
for k, c in enumerate(cyc):
    for v in c: B0[ix5[v], k] = 1
B0 = B0.tocsr()
A3 = (B0.T @ W2 @ B0).toarray()           # 3 times the operator on H_0^- in the orthonormal C-orbit basis (integers)
# pullbacks from O_81^-: each base C-orbit of O_81^- gives the indicator of its preimage, a sum of fibre C-orbits
cls = {}
for k, c in enumerate(cyc):
    key = frozenset(tuple(t % 81 for t in v) for v in c)
    cls.setdefault(key, []).append(k)
base = list(cls.values())
Pb = np.zeros((m, m))
for grp in base:
    for i in grp:
        for j in grp: Pb[i, j] = 1 / len(grp)
Pn = np.eye(m) - Pb
Anew = Pn @ (A3 / 3) @ Pn
ev = np.linalg.eigvalsh(Anew)
top = sorted(ev)[-4:]
# extended precision: the matrices are exact rationals with denominators 3 and the fibre sizes; iterate in long double
Al = (Pn.astype(np.longdouble) @ (A3.astype(np.longdouble) / 3) @ Pn.astype(np.longdouble))
w_, V_ = np.linalg.eigh(Anew)
V = V_[:, -6:].astype(np.longdouble)
for _ in range(1500):
    V = Al @ V
    Q = V.copy()
    for i in range(Q.shape[1]):                      # Gram-Schmidt in long double
        for j in range(i):
            Q[:, i] -= (Q[:, j] @ Q[:, i]) * Q[:, j]
        Q[:, i] /= np.sqrt(Q[:, i] @ Q[:, i])
    V = Q
Hs = V.T @ Al @ V
from fractions import Fraction as Fr
def ld_eigs_sym(Hs):
    # Jacobi rotations in long double on the small Ritz matrix
    H = Hs.copy(); n_ = H.shape[0]
    for _ in range(200):
        off = max(abs(H[i, j]) for i in range(n_) for j in range(n_) if i != j)
        if off < np.longdouble(1e-30): break
        for p_ in range(n_):
            for q_ in range(p_ + 1, n_):
                if abs(H[p_, q_]) < np.longdouble(1e-40): continue
                th = (H[q_, q_] - H[p_, p_]) / (2 * H[p_, q_])
                t = np.sign(th) / (abs(th) + np.sqrt(th * th + 1)) if th != 0 else np.longdouble(1)
                c_ = 1 / np.sqrt(t * t + 1); s_ = t * c_
                J = np.eye(n_, dtype=np.longdouble); J[p_, p_] = J[q_, q_] = c_; J[p_, q_] = s_; J[q_, p_] = -s_
                H = J.T @ H @ J
    return sorted(H[i, i] for i in range(n_))
ritz = ld_eigs_sym(Hs)
lo, hi = np.longdouble(321725642458145) / np.longdouble(10 ** 13), np.longdouble(321725642458146) / np.longdouble(10 ** 13)
res = np.max(np.abs(Al @ V - V @ Hs))
cnt_lo = sum(1 for x in ev if x > float(lo) - 1e-9) ; cnt_hi_ld = sum(1 for x in ritz if x >= hi); cnt_lo_ld = sum(1 for x in ritz if x >= lo)
print("DECISIVE: (4) O_243^-: %d points, %d free C-orbits, %d pullback directions, new fibre of dimension %d; top new-fibre eigenvalues of "
      "W_6^2 (double) %s; refined in long double: %s (Ritz residual %s); in [lo, 36]: %d, in [hi, 36]: %d; top sqrt = %.11f"
      % (len(Om), m, len(base), m - len(base), ["%.9f" % x for x in top], ["%.17f" % float(x) for x in ritz[-3:]],
         "below 1e-15" if float(res) < 1e-15 else "%.1e" % float(res),
         cnt_lo_ld, cnt_hi_ld, float(np.sqrt(ritz[-1]))), flush=True)
ok["sturm"] = len(Om) == 2916 and m == 972 and m - len(base) == 864 and cnt_lo_ld == 2 and cnt_hi_ld == 0 and cnt_lo == 2 \
              and float(res) < 1e-15                     # M16: the added bound, met by the sealed run (2.4e-18)
# (3) the census by category, with sparse operators and the two sectors only
def category(O, N):
    ix = {v: i for i, v in enumerate(O)}; n = len(O)
    mv = moves(N) if not CONTROL else moves(N)[:4]
    rows, cols = [], []
    for v in O:
        for h in mv: rows.append(ix[h(v)]); cols.append(ix[v])
    W = sps.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(n, n))
    Cperm = [ix[(v[1], v[2], v[0])] for v in O]
    seen_, cy = set(), []
    for i in range(n):
        if i in seen_: continue
        c = [i]; j = Cperm[i]
        while j != i: c.append(j); j = Cperm[j]
        seen_ |= set(c); cy.append(c)
    omg = cmath.exp(2j * math.pi / 3)
    r0, c0_, v0 = [], [], []; r1, c1, v1 = [], [], []
    k1 = 0
    for k, c in enumerate(cy):
        for i in c: r0.append(i); c0_.append(k); v0.append(1 / math.sqrt(len(c)))
        if len(c) == 3:
            for a_, i in enumerate(c): r1.append(i); c1.append(k1); v1.append(omg ** (-a_) / math.sqrt(3))
            k1 += 1
    d0, d1 = len(cy), k1
    if d1 == 0: return "c"
    B0_ = sps.csr_matrix((v0, (r0, c0_)), shape=(n, d0)); B1_ = sps.csr_matrix((v1, (r1, c1)), shape=(n, d1))
    e0 = np.linalg.eigvalsh((B0_.T @ W @ B0_).toarray())
    H1 = (B1_.conj().T @ W @ B1_).toarray()
    e1 = np.linalg.eigvalsh((H1 + H1.conj().T) / 2)
    r = lambda x: round(float(x), 5) + 0.0
    h = Counter(r(x / 2) for x in e0); s1 = Counter(r(x) for x in e1)
    if h == s1 + Counter([0.0, 3.0, -3.0]): return "a"
    if d0 == d1 and h == s1: return "a'"
    if not (s1 - h): return "b"
    return "c"
def census(N):
    f = moves(N)[:4]; seen_ = set(); counts = Counter()
    for x in range(N):
        for y in range(N):
            for z in range(N):
                s0 = (x, y, z)
                if s0 in seen_: continue
                O = {s0}; st = [s0]
                while st:
                    v = st.pop()
                    for h in f:
                        u = h(v)
                        if u not in O: O.add(u); st.append(u)
                seen_ |= O
                counts[category(sorted(O), N)] += 1
    return [counts[c] for c in ("a", "a'", "b", "c")]
c49 = census(49)
print("DECISIVE: (3) orbit census (a, a', b, c) mod 49: %s" % c49, flush=True)
c81 = census(81)
print("DECISIVE: (3) orbit census (a, a', b, c) mod 81: %s" % c81, flush=True)
ok["census"] = c49 == [0, 0, 0, 149] and c81 == [6, 12, 0, 471]
print("RESULT: %s" % ", ".join("%s %s" % (k, "holds" if v else "fails") for k, v in ok.items()))
sys.exit(0 if all(ok.values()) and not CONTROL else 1)
