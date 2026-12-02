#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0155 (the E1 part of this seat's own q0051_own.py, Q0155 refiling Q0051's Statement 1): an own recomputation from the claim card's definitions, sharing nothing with
the producer's code. Derivation only: no value is compared with a measured one. Numerical where the card is exact
(eigenvalues matched to 1e-7, integers exact).
  E1 the sheets' integral series (mod 3^12, degree <= 10) for L_s, R_s and their inverses; a polycyclic closure of the 48
     Schreier generators of K = ker(G -> S_4) under cubes, conjugates and commutators, with Kempner residues as layer
     vectors: the layer dimensions d_3..d_11 and cubing ranks; d_3..d_6 checked by Schreier-Sims on the orbits.
  E2 conic_id; #X_kappa(F_p) for every kappa and odd prime p <= 61 against the branchless law.
  E3 paired_deg on O_63, O_189; Q_6 = O_27 / N_3; unpaired_deg on Q_6 x O_5, Q_6 x O_7; the Goursat sizes, |Gamma_p / Gamma_p'|;
     L_4's translations on S_4; the fixed-point equalities; O_189's unpaired factor against Q_6 x O_7's.
  E4 K_4 on O_81: order, regularity on the fibres, S_4-orbits on Dual(K_4), p12_prod, the inversion-closed order-9 orbits and
     dim ker Q_r(W_+) on their blocks, the Mackey double cosets.
    python3 relays/claims/banking/q0155_own.py               the decisive run
    python3 relays/claims/banking/q0155_own.py --control     the failing control: the moves linearised (no Vieta product) on the permutation cross-check
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
import re as _re
_print = print
def _stable(s):
    """decisive lines free of machine noise: a number at or below 1e-9 in scientific notation prints as ~0, and a decimal
    with nine or more places as nine significant digits"""
    s = _re.sub(r"(?<![<>=] )-?\d+(?:\.\d+)?e([-+])(\d+)",
                lambda m: "~0" if float(m.group(0)) == 0 or (m.group(1) == "-" and int(m.group(2)) >= 9) else m.group(0), s)
    return _re.sub(r"-?\d+\.\d{9,}", lambda m: "%.9g" % float(m.group(0)), s)
def print(*a, **k):
    if a and isinstance(a[0], str) and a[0].startswith("DECISIVE:"):
        a = (_stable(a[0]),) + a[1:]
    _print(*a, **k)
from collections import deque
import itertools
import numpy as np
import mpmath as mp

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False
import random as _rr
class Chain:
    """random Schreier-Sims on permutations given as numpy int arrays; base prefix forced"""
    def __init__(self, gens, n, prefix=(), seed=0, init_base=()):
        self.n = n; self.rng = _rr.Random(seed)
        self.base, self.gens, self.sv = list(init_base), [[] for _ in init_base], [None for _ in init_base]
        self.prefix = list(prefix)
        self.idg = np.arange(n)
        for i in range(len(self.base)):
            self._orbit(i)
        for g in gens: self._insert(g, 0)
        self._random_fill(gens)
    def _orbit(self, i):
        b = self.base[i]; gens = self.gens[i]
        par = -np.ones(self.n, dtype=np.int64); gi = -np.ones(self.n, dtype=np.int64)
        par[b] = b; frontier = np.array([b]) if gens else np.array([], dtype=np.int64)
        while len(frontier):
            new = []
            for k, g in enumerate(gens):
                img = g[frontier]; fresh = par[img] < 0
                img_f = img[fresh]; src = frontier[fresh]
                img_f, ui = np.unique(img_f, return_index=True)
                par[img_f] = src[ui]; gi[img_f] = k; new.append(img_f)
            frontier = np.unique(np.concatenate(new)) if new else np.array([], dtype=np.int64)
            frontier = frontier[par[frontier] >= 0] if len(frontier) else frontier
        self.sv[i] = (par, gi)
    def rep(self, i, x):
        """u with u[base[i]] = x, as a product along the Schreier tree"""
        par, gi = self.sv[i]; u = self.idg; path = []
        while x != self.base[i]:
            path.append(gi[x]); x = par[x]
        for k in reversed(path):
            u = self.gens[i][k][u]
        return u
    def sift(self, g):
        for i in range(len(self.base)):
            x = g[self.base[i]]
            if self.sv[i][0][x] < 0: return g, i
            u = self.rep(i, x); uinv = np.empty_like(u); uinv[u] = self.idg
            g = uinv[g]
        return g, len(self.base)
    def _insert(self, g, level):
        h, i = self.sift(g)
        if np.array_equal(h, self.idg): return False
        if i == len(self.base):
            moved = np.nonzero(h != self.idg)[0]
            cand = [p for p in self.prefix if p not in self.base and h[p] != p]
            self.base.append(cand[0] if cand else int(moved[0])); self.gens.append([]); self.sv.append(None)
        for j in range(i + 1):
            if not any(np.array_equal(h, q) for q in self.gens[j]):
                self.gens[j].append(h)
            self._orbit(j)
        return True
    def _random_fill(self, gens, stop=40):
        pool = [g.copy() for g in gens] * 2 + [self.idg.copy()]
        acc = self.idg.copy(); hits = 0
        for _ in range(60):
            self._prod(pool)
        while hits < stop:
            g = self._prod(pool)
            if self._insert(g, 0): hits = 0
            else: hits += 1
    def _prod(self, pool):
        i, j = self.rng.sample(range(len(pool) - 1), 2)
        if self.rng.random() < .5: pool[i] = pool[i][pool[j]]
        else: pool[i] = pool[j][pool[i]]
        pool[-1] = pool[-1][pool[i]]
        return pool[-1].copy()
    def order(self):
        o = 1
        for i in range(len(self.base)): o *= int((self.sv[i][0] >= 0).sum())
        return o
    def contains(self, g):
        h, _ = self.sift(g); return np.array_equal(h, self.idg)
    def level_gens(self, i):
        """generators of the pointwise stabilizer of base[:i]"""
        out = []
        for j in range(i, len(self.base)): out += self.gens[j]
        return out

import sympy as sp
import itertools
import random as _rr
from sympy.combinatorics import Permutation, PermutationGroup

# E1 the 3-adic tower through mod 3^11: the group acting on the two Hensel sheets by integral series (mod 3^12, degree <= 10),
# a polycyclic closure of the 48 Schreier generators of K = ker(G -> S_4) under cubes, conjugates and commutators; a layer
# vector is the falling-factorial (Kempner) residue of g(t) - t at its depth.

from math import factorial
KMAX = 11
MM = KMAX - 2                  # maps mod 3^MM on (Z/3^MM)^2
D = MM + 1                     # degree kept
M = MM + 3                     # working precision 3^M
MOD = 3 ** M
Z = lambda: np.zeros((D + 1, D + 1), dtype=np.int64)
def mul(a, b):
    out = Z()
    for i in range(D + 1):
        ai = a[i]
        if not ai.any(): continue
        for j in range(D + 1 - i):
            if ai[j]:
                out[i:, j:] += (ai[j] * b[:D + 1 - i, :D + 1 - j])
        out %= MOD
    # truncate total degree > D
    for i in range(D + 1):
        out[i, D + 1 - i:] = 0
    return out % MOD
def const(c):
    o = Z(); o[0, 0] = c % MOD; return o
T1 = Z(); T1[1, 0] = 1
T2 = Z(); T2[0, 1] = 1
def inv_series(f):
    a0 = int(f[0, 0]); ia = pow(a0, -1, MOD); g = const(ia)
    for _ in range(2 * D + 6):
        g = (2 * g - mul(mul(g, g), f)) % MOD
    return g
def sqrt_free_a3(eps, A1, A2):
    """a3 = eps + 3 Phi: the root of a3^2 - 3 a1 a2 a3 + a1^2 + a2^2 = 0 near eps (Newton)"""
    a3 = const(eps); c0 = (mul(A1, A1) + mul(A2, A2)) % MOD; p12 = mul(A1, A2)
    for _ in range(3 * D + 10):
        f = (mul(a3, a3) - 3 * mul(p12, a3) + c0) % MOD
        fp = (2 * a3 - 3 * p12) % MOD
        a3 = (a3 - mul(f, inv_series(fp))) % MOD
    return a3
A1 = (const(1) + 3 * T1) % MOD; A2 = (const(1) + 3 * T2) % MOD
PHI = {e: sqrt_free_a3(e, A1, A2) for e in (1, -1)}
def compose(P, Q1, Q2):
    """P(Q1, Q2) with P a series in (t1, t2)"""
    out = Z()
    pw2 = [const(1)]
    for _ in range(D): pw2.append(mul(pw2[-1], Q2))
    p1 = const(1)
    for i in range(D + 1):
        row = P[i]
        if row.any():
            acc = Z()
            for j in range(D + 1 - i):
                if row[j]: acc = (acc + row[j] * pw2[j]) % MOD
            out = (out + mul(p1, acc)) % MOD
        p1 = mul(p1, Q1)
    return out
# a map on S: {eps: (eps', T1', T2')}, each T a series in (t1, t2) on sheet eps
def from_move(mv):
    out = {}
    for e in (1, -1):
        a = (A1, A2, PHI[e])
        if mv == "L": b = (a[0], a[2], (3 * mul(a[0], a[2]) - a[1]) % MOD)
        elif mv == "R": b = (a[2], a[1], (3 * mul(a[1], a[2]) - a[0]) % MOD)
        elif mv == "Li": b = (a[0], (3 * mul(a[0], a[1]) - a[2]) % MOD, a[1])
        else: b = ((3 * mul(a[0], a[1]) - a[2]) % MOD, a[1], a[0])
        s1 = 1 if int(b[0][0, 0]) % 3 == 1 else -1
        s2 = 1 if int(b[1][0, 0]) % 3 == 1 else -1
        s3 = s1 * s2
        b3 = (s3 * b[2]) % MOD; e2 = 1 if int(b3[0, 0]) % 3 == 1 else -1
        n1 = (s1 * b[0] - const(1)) % MOD; n2 = (s2 * b[1] - const(1)) % MOD
        assert (n1 % 3 == 0).all() and (n2 % 3 == 0).all()
        out[e] = (e2, n1 // 3, n2 // 3)
    return out
def comp(g, h):
    """(g o h)(t) = g(h(t))"""
    out = {}
    for e in (1, -1):
        e1, h1, h2 = h[e]; e2, g1, g2 = g[e1]
        out[e] = (e2, compose(g1, h1, h2), compose(g2, h1, h2))
    return out
ID = {e: (e, T1.copy(), T2.copy()) for e in (1, -1)}
GEN = {m: from_move(m) for m in ("L", "R", "Li", "Ri")}
# Stirling numbers of the second kind, factorials
STIR = [[0] * (D + 1) for _ in range(D + 1)]; STIR[0][0] = 1
for r in range(1, D + 1):
    for a in range(1, r + 1):
        STIR[r][a] = STIR[r - 1][a - 1] + a * STIR[r - 1][a]
SM = np.array(STIR, dtype=object)
FAC = np.array([factorial(a) for a in range(D + 1)], dtype=object)
def binom_coeffs(P):
    """E_ab = a! b! e_ab, e the falling-factorial coefficients of P (exact integers from P's residues)"""
    Pc = np.array(P, dtype=object)
    e = SM.T.dot(Pc).dot(SM)            # e_ab = sum_rs S(r, a) c_rs S(s, b)
    return (FAC[:, None] * e * FAC[None, :])
def v3(x):
    x = int(x) % MOD
    if x == 0: return 99
    v = 0
    while x % 3 == 0: x //= 3; v += 1
    return v
def diffs(g):
    out = []
    for e in (1, -1):
        e2, P1, P2 = g[e]
        if e2 != e: return None
        out += [binom_coeffs((P1 - T1) % MOD), binom_coeffs((P2 - T2) % MOD)]
    return out
def depth_vec(g):
    ds = diffs(g)
    if ds is None: return -1, None
    n = min(v3(x) for E in ds for x in E.ravel())
    if n >= MM: return MM, None
    vec = np.array([(int(x) % MOD) // 3 ** n % 3 if v3(x) >= n else 0 for E in ds for x in E.ravel()], dtype=np.int64)
    return n, vec
def g_inv_pow(b_inv, c):
    out = ID
    for _ in range(c): out = comp(out, b_inv)
    return out
# S_4 on the 8 points of O_9 (scaled coordinates mod 3)
P8 = [p for p in itertools.product((1, 2), repeat=3)]
mv3 = {"L": lambda a: (a[0], a[2], (-a[1]) % 3), "R": lambda a: (a[2], a[1], (-a[0]) % 3),
       "Li": lambda a: (a[0], (-a[2]) % 3, a[1]), "Ri": lambda a: ((-a[2]) % 3, a[1], a[0])}
perm8 = {m: tuple(P8.index(mv3[m](p)) for p in P8) for m in mv3}
pc8 = lambda x, y: tuple(x[y[i]] for i in range(8))                 # x after y
reps = {tuple(range(8)): (ID, ID)}; frontier = [tuple(range(8))]
while frontier:
    nxt = []
    for x in frontier:
        u, ui = reps[x]
        for s, si in (("L", "Li"), ("R", "Ri")):
            y = pc8(perm8[s], x)
            if y not in reps:
                reps[y] = (comp(GEN[s], u), comp(ui, GEN[si])); nxt.append(y)
    frontier = nxt
sch = []
for x, (u, ui) in reps.items():
    for s in ("L", "R"):
        y = pc8(perm8[s], x); uy, uyi = reps[y]
        sch.append(comp(uyi, comp(GEN[s], u)))
basis = {}          # level n -> list of (pivot, vec, g, ginv)
def sift(g, gi):
    while True:
        n, v = depth_vec(g)
        if n < 0: raise RuntimeError("left the kernel")
        if v is None: return None
        B = basis.setdefault(n, [])
        changed = False
        for piv, bv, bg, bgi in B:
            c = int(v[piv]) % 3
            if c:
                # g <- g o b^(-c) so that the pivot entry vanishes
                for _ in range(c):
                    g = comp(g, bgi); gi = comp(bg, gi)
                v = (v - c * bv) % 3
                changed = True
        if v.any():
            piv = int(np.nonzero(v)[0][0]); inv_p = 1 if v[piv] == 1 else 2
            v = (v * inv_p) % 3
            if inv_p == 2:
                g, gi = comp(g, g), comp(gi, gi)          # g^2 has twice the layer vector
            B.append((piv, v, g, gi)); return (n, g, gi)
        n2, _ = depth_vec(g)
        if n2 == n and not changed: raise RuntimeError("no progress")
sch_pairs = []
for x, (u, ui) in reps.items():
    for s, si in (("L", "Li"), ("R", "Ri")):
        y = pc8(perm8[s], x); uy, uyi = reps[y]
        sch_pairs.append((comp(uyi, comp(GEN[s], u)), comp(ui, comp(GEN[si], uy))))
queue = list(sch_pairs)
added = []
steps = 0
while queue:
    g, gi = queue.pop()
    r = sift(g, gi); steps += 1
    if r is None: continue
    n, b, bi = r; added.append((b, bi))
    queue.append((comp(b, comp(b, b)), comp(bi, comp(bi, bi))))
    for s, si in (("L", "Li"), ("R", "Ri")):
        queue.append((comp(GEN[s], comp(b, GEN[si])), comp(GEN[s], comp(bi, GEN[si]))))
    for (c, ci) in added[:-1]:
        queue.append((comp(b, comp(c, comp(bi, ci))), comp(c, comp(b, comp(ci, bi)))))

dims = [len(basis.get(n, [])) for n in range(0, MM)]
ident_ok = all(all(c_[e][0] == e and np.array_equal(c_[e][1] % 3 ** MM, T1) and np.array_equal(c_[e][2] % 3 ** MM, T2) for e in (1, -1))
               for c_ in (comp(GEN["L"], GEN["Li"]), comp(GEN["Li"], GEN["L"]), comp(GEN["R"], GEN["Ri"]), comp(GEN["Ri"], GEN["R"])))
def vmin(P, shift):
    return all(v3(P[r_, s_]) >= r_ + s_ - shift for r_ in range(D + 1) for s_ in range(D + 1 - r_) if r_ + s_ >= 1)
val_ok = all(vmin(GEN[m_][e][i], 1) for m_ in GEN for e in (1, -1) for i in (1, 2))
sheets_ok = all(depth_vec(g)[0] >= 0 for g, _ in sch_pairs) and len(sch_pairs) == 48 and len(reps) == 24
cub = []
for n in range(0, MM - 1):
    vecs = []
    for piv, bv, bg, bgi in basis.get(n, []):
        c3 = comp(bg, comp(bg, bg)); n3, v_ = depth_vec(c3)
        if n3 == n + 1:
            vecs.append(v_)
    cub.append(int(sp.Matrix(vecs).rank(iszerofunc=lambda x: x % 3 == 0)) if False else (len(vecs) and int(np.linalg.matrix_rank(np.array(vecs) % 3))))
def rank3(rows):
    A = [list(map(int, r_)) for r_ in rows]; r_ = 0
    if not A:
        return 0
    ncol = len(A[0])
    for c_ in range(ncol):
        piv = next((i for i in range(r_, len(A)) if A[i][c_] % 3), None)
        if piv is None:
            continue
        A[r_], A[piv] = A[piv], A[r_]
        inv_ = 1 if A[r_][c_] % 3 == 1 else 2
        A[r_] = [(x * inv_) % 3 for x in A[r_]]
        for i in range(len(A)):
            if i != r_ and A[i][c_] % 3:
                f_ = A[i][c_]; A[i] = [(a_ - f_ * b_) % 3 for a_, b_ in zip(A[i], A[r_])]
        r_ += 1
    return r_
cub = []
for n in range(0, MM - 1):
    vecs = []
    for piv, bv, bg, bgi in basis.get(n, []):
        n3, v_ = depth_vec(comp(bg, comp(bg, bg)))
        if n3 == n + 1:
            vecs.append(v_)
    cub.append(rank3(vecs))
# cross-check with permutations for k <= 6
def sorb(k):
    n_ = 3 ** (k - 1); st = (1, 1, 1); O = [st]; ix = {st: 0}; i = 0
    while i < len(O):
        a_ = O[i]; i += 1
        for b_ in ((a_[0], a_[2], ((0 if CONTROL else 3) * a_[0] * a_[2] - a_[1]) % n_), (a_[2], a_[1], ((0 if CONTROL else 3) * a_[1] * a_[2] - a_[0]) % n_)):
            if b_ not in ix:
                ix[b_] = len(O); O.append(b_)
    return O, ix
Gk = {}
for k in range(2, 7):
    O, ix = sorb(k); n_ = 3 ** (k - 1)
    TV = 0 if CONTROL else 3
    gl = np.array([ix[(a_[0], a_[2], (TV * a_[0] * a_[2] - a_[1]) % n_)] for a_ in O]); gr = np.array([ix[(a_[2], a_[1], (TV * a_[1] * a_[2] - a_[0]) % n_)] for a_ in O])
    Gk[k] = Chain([gl, gr], len(O), seed=k).order()
perm_dims = [round(np.log(Gk[k] / Gk[k - 1]) / np.log(3)) for k in range(3, 7)]
log3K11 = sum(dims)
show("E1 the sheets' series (mod 3^12, degree <= 10): L_s^-1 L_s = L_s L_s^-1 = R_s^-1 R_s = R_s R_s^-1 = id; v_3(c_{r,s}) >= r + s - 1 "
     "for the generators; 24 cosets of K and 48 Schreier generators, all sheet-preserving; dims d_3..d_11 by the polycyclic "
     "closure; the same for k = 3..6 from |G_k| on the orbits (Schreier-Sims, |G_2|); cubing ranks rk(L_j^3 in L_(j+1)), "
     "j = 3..10; log_3 |K_11|, |G_11| = 24 * 3^log3K11, and the number of basis-pair commutators",
     (ident_ok, val_ok, sheets_ok, dims, (perm_dims, Gk[2]), cub, log3K11, 24 * 3 ** log3K11, log3K11 * (log3K11 - 1) // 2),
     ident_ok and val_ok and sheets_ok and dims == [2, 2, 3, 7, 7, 7, 12, 14, 14] and perm_dims == dims[:4] and Gk[2] == 24 and
     cub[0] == 2 and cub[3] == 7 and log3K11 == 68 and 24 * 3 ** 68 == 6675081346648644270174858629562264)

show("E1 the card's outcome: d_3..d_11, the cubing ranks, |G_11|, 2278 commutators, and the O_729 ranks k = 3..6", ok, ok)
sys.exit((1 if not ok else 0) if CONTROL else 0)
