#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0051: an own recomputation from the claim card's definitions, sharing nothing with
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
    python3 relays/claims/banking/q0051_own.py               the decisive run
    python3 relays/claims/banking/q0051_own.py --control     the failing control: 3 + ((kappa + 2)/p) flipped to 3 - ((kappa + 2)/p)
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
        for b_ in ((a_[0], a_[2], (3 * a_[0] * a_[2] - a_[1]) % n_), (a_[2], a_[1], (3 * a_[1] * a_[2] - a_[0]) % n_)):
            if b_ not in ix:
                ix[b_] = len(O); O.append(b_)
    return O, ix
Gk = {}
for k in range(2, 7):
    O, ix = sorb(k); n_ = 3 ** (k - 1)
    gl = np.array([ix[(a_[0], a_[2], (3 * a_[0] * a_[2] - a_[1]) % n_)] for a_ in O]); gr = np.array([ix[(a_[2], a_[1], (3 * a_[1] * a_[2] - a_[0]) % n_)] for a_ in O])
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

# E2 the leaf counts
x_, y_, z_, k_ = sp.symbols("x y z kappa")
conic_id = sp.expand((2 * z_ - x_ * y_) ** 2 - (x_ ** 2 - 4) * (y_ ** 2 - 4) - 4 * (k_ - 2) - 4 * (x_ ** 2 + y_ ** 2 + z_ ** 2 - x_ * y_ * z_ - (k_ + 2))) == 0
def leg(a_, p_):
    a_ %= p_
    return 0 if a_ == 0 else (1 if pow(a_, (p_ - 1) // 2, p_) == 1 else -1)
PR = [p_ for p_ in range(3, 62) if all(p_ % d for d in range(2, int(p_ ** .5) + 1))]
sectors, fails, fail_primes = 0, 0, set()
for p_ in PR:
    r_ = np.arange(p_)
    X, Y, Z = np.meshgrid(r_, r_, r_, indexing="ij")
    cnt = np.bincount(((X * X + Y * Y + Z * Z - X * Y * Z) % p_).ravel(), minlength=p_)
    for kap in range(p_):
        sgn = -1 if CONTROL else 1
        law = p_ * p_ + leg(kap - 2, p_) * (3 + sgn * leg(kap + 2, p_)) * p_ + 1
        sectors += 1
        if int(cnt[(kap + 2) % p_]) != law:
            fails += 1; fail_primes.add(p_)
p3c = int(sum(1 for t in itertools.product(range(3), repeat=3) if (t[0] ** 2 + t[1] ** 2 + t[2] ** 2 - t[0] * t[1] * t[2]) % 3 == 0))
show("E2 conic_id in Z[x, y, z, kappa]; odd primes 3..61 and sectors (p, kappa); sectors where #X_kappa(F_p) differs from "
     "p^2 + ((kappa - 2)/p)(3 + ((kappa + 2)/p)) p + 1, and the primes where; #X_{-2}(F_3)",
     (conic_id, len(PR), sectors, fails, sorted(fail_primes), p3c),
     conic_id and len(PR) == 17 and sectors == 499 and fails == 0 and p3c == 1)

# E3 the walk on O_M and on Q_6 x O_p
w3 = np.exp(2j * np.pi / 3)
def uorb(n, st=None):
    st = st or (3 % n,) * 3
    L_ = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n); R_ = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n)
    O = [st]; ix = {st: 0}; q = deque([st])
    while q:
        v = q.popleft()
        for f in (L_, R_):
            u = f(v)
            if u not in ix:
                ix[u] = len(O); O.append(u); q.append(u)
    return O, ix
def maps(n):
    return {"L": lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n), "Li": lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1]),
            "R": lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n), "C": lambda v: (v[1], v[2], v[0]), "Ci": lambda v: (v[2], v[0], v[1]),
            "tau": lambda v: (v[1], v[0], v[2])}
def perm_of(O, ix, f):
    return np.array([ix[f(v)] for v in O])
def walk(PL, PLi, PC):
    """W = sum_j C^j (L + L^-1) C^-j, as a dense matrix from permutations (P[x] = image of x)"""
    n_ = len(PL); M = np.zeros((n_, n_))
    PCi = np.argsort(PC)
    for P in (PL, PLi):
        for j in range(3):
            Q = np.arange(n_)
            for _ in range(j):
                Q = PCi[Q]
            Q = P[Q]
            for _ in range(j):
                Q = PC[Q]
            M[Q, np.arange(n_)] += 1
    return M
def pairing(PL, PLi, PC):
    n_ = len(PL); W = walk(PL, PLi, PC)
    Cm = np.zeros((n_, n_)); Cm[PC, np.arange(n_)] = 1
    ev, V = np.linalg.eig(Cm)
    spec = {}
    for q, lam in ((0, 1.0), (1, w3)):
        Q, _ = np.linalg.qr(V[:, np.abs(ev - lam) < 1e-6])
        spec[q] = np.linalg.eigvals(Q.conj().T @ W @ Q)
    left = list(spec[0] / 2); paired = 0; unp = []; pr = []
    for lam in spec[1]:
        hit = [i for i, m_ in enumerate(left) if abs(m_ - lam) < 1e-7]
        if hit:
            left.pop(hit[0]); paired += 1; pr.append(lam)
        else:
            unp.append(lam)
    rnd = lambda L_: sorted(np.round(np.real_if_close(L_), 6).tolist(), key=lambda t: (np.real(t), np.imag(t)))
    return paired, len(spec[1]), rnd(unp), rnd(pr)
def on_orbit(n):
    O, ix = uorb(n); F_ = maps(n)
    return O, ix, perm_of(O, ix, F_["L"]), perm_of(O, ix, F_["Li"]), perm_of(O, ix, F_["C"])
pd = {}
for n in (63, 189):
    O, ix, PL, PLi, PC = on_orbit(n)
    res_ = pairing(PL, PLi, PC); pd[n] = (len(O),) + res_[:2]
    if n == 63:
        pr63 = res_[3]
want63 = sorted([-1.0, -1.0, 1.0, 1.0, round(1 + 2 ** .5, 6), round(1 - 2 ** .5, 6), round(-1 + 2 ** .5, 6), round(-1 - 2 ** .5, 6)])
pr63_ok = len(pr63) == 8 and max(abs(complex(a_) - b_) for a_, b_ in zip(sorted(pr63, key=lambda t: np.real(t)), want63)) < 1e-5
# Q_6 = O_27 / N_3
O27, ix27, PL27, PLi27, PC27 = on_orbit(27)
F27 = maps(27)
PR27 = perm_of(O27, ix27, F27["R"])
G3 = PermutationGroup([Permutation(PL27.tolist()), Permutation(PR27.tolist())])
O9, ix9 = uorb(9)
red9 = np.array([ix9[tuple(t % 9 for t in v)] for v in O27])
signs = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
V4p = [Permutation([ix27[tuple((s_ * t) % 27 for s_, t in zip(sg, v))] for v in O27]) for sg in signs[1:]]
G3l = list(G3.generate())
K3 = [g for g in G3l if all(red9[g.array_form[i]] == red9[i] for i in range(len(O27)))]
VK = PermutationGroup(V4p + K3)
DG3 = G3.derived_subgroup()
N3 = [g for g in VK.generate() if DG3.contains(g)]
N3g = PermutationGroup(N3)
cls = [-1] * len(O27); ncls = 0
for i in range(len(O27)):
    if cls[i] < 0:
        for g in N3:
            cls[g.array_form[i]] = ncls
        ncls += 1
rep6 = [cls.index(c) for c in range(ncls)]
q6 = lambda P: np.array([cls[P[rep6[c]]] for c in range(ncls)])
QL, QLi, QC = q6(PL27), q6(PLi27), q6(PC27)
fixC6 = int(sum(1 for c in range(ncls) if QC[c] == c))
def product(QA, QB):
    n1, n2 = len(QA[0]), len(QB[0])
    return [np.array([QA[t][i] * n2 + QB[t][j] for i in range(n1) for j in range(n2)]) for t in range(3)]
up = {}
for p_ in (5, 7):
    Op, ixp, PLp, PLip, PCp = on_orbit(p_)
    a_, b_, unp_, _ = pairing(*product((QL, QLi, QC), (PLp, PLip, PCp)))
    up[p_] = (b_ - a_, unp_)
O7, _, PL7, PLi7, PC7 = on_orbit(7)
O189, _, PL189, PLi189, PC189 = on_orbit(189)
_, _, unp189, _ = pairing(PL189, PLi189, PC189)
same189 = unp189 == up[7][1]
sizes = {n: len(uorb(n)[0]) for n in (5, 7, 15, 45, 63, 189)}
gours = (sizes[15] == sizes[5], sizes[45] == 8 * sizes[5], sizes[63] == 8 * sizes[7], sizes[189] == 72 * sizes[7])
def abel(p_):
    O, ix = uorb(p_); F_ = maps(p_)
    G = PermutationGroup([Permutation(perm_of(O, ix, F_["L"]).tolist()), Permutation(perm_of(O, ix, F_["R"]).tolist())])
    return G.order() // G.derived_subgroup().order()
ab = (abel(5), abel(7))
# fixed points: G_3 minus N_3 on O_27 against Q_6
N3set = {tuple(g.array_form) for g in N3}
fixeq3 = True; fix3 = 0; outside = 0
for g in G3l:
    if tuple(g.array_form) in N3set:
        continue
    outside += 1
    f27 = sum(1 for i in range(len(O27)) if g.array_form[i] == i)
    f6 = sum(1 for c in range(ncls) if cls[g.array_form[rep6[c]]] == c)
    fixeq3 &= f27 == f6
    fix3 += f6 == 3
Cg = Permutation(PC27.tolist())
cC = {tuple((h * Cg * ~h).array_form) for h in G3l} | {tuple((h * ~Cg * ~h).array_form) for h in G3l}
fix3_class = {tuple(g.array_form) for g in G3l if tuple(g.array_form) not in N3set and
              sum(1 for c in range(ncls) if cls[g.array_form[rep6[c]]] == c) == 3} == cC
O81, ix81 = uorb(81); F81 = maps(81)
red27 = np.array([ix27[tuple(t % 27 for t in v)] for v in O81])
G4 = PermutationGroup([Permutation(perm_of(O81, ix81, F81["L"]).tolist()), Permutation(perm_of(O81, ix81, F81["R"]).tolist())])
G4l = list(G4.generate())
fixeq4 = True; out4 = 0
for g in G4l:
    af = g.array_form
    img = [None] * len(O27)
    for i in range(len(O81)):
        img[red27[i]] = red27[af[i]]
    if tuple(img) in N3set:
        continue
    out4 += 1
    f81 = sum(1 for i in range(len(O81)) if af[i] == i)
    f6 = sum(1 for c in range(ncls) if cls[img[rep6[c]]] == c)
    fixeq4 &= f81 == f6
show("E3 (|O_M|, paired_deg, deg p_1) on O_63 and O_189; O_63's paired roots are those of (x^2 - 1)^2 (x^2 - 2x - 1) (x^2 + 2x - 1); |N_3|, |Q_6|, |Fix C| on Q_6; unpaired_deg on Q_6 x O_5 and Q_6 x O_7; "
     "O_189's unpaired roots equal Q_6 x O_7's; |O_15| = |O_5|, |O_45| = 8|O_5|, |O_63| = 8|O_7|, |O_189| = 72|O_7|; "
     "|Gamma_p / Gamma_p'| for p = 5, 7; |Fix_{O_27}(g)| = |Fix_{Q_6}(g)| on G_3 minus N_3 (count), its fix-3 elements are the "
     "class of {C, C^-1} (count), the same on G_4 minus pi^-1(N_3) with O_81 (count)",
     (pd, pr63_ok, N3g.order(), ncls, fixC6, {p_: up[p_][0] for p_ in up}, same189, gours, ab, (bool(fixeq3), outside), (fix3_class, fix3),
      (bool(fixeq4), out4)),
     pd[63][1:] == (8, 74) and pr63_ok and pd[189] == (2016, 663, 671) and N3g.order() == 12 and ncls == 6 and fixC6 == 3 and
     up[5][0] == 10 and up[7][0] == 8 and same189 and all(gours) and ab == (2, 2) and fixeq3 and outside == 204 and
     fix3_class and fix3 == 48 and fixeq4 and out4 == 1836)

# E4 K_4 on O_81
nb81 = len(O81)
red9_81 = np.array([ix9[tuple(t % 9 for t in v)] for v in O81])
K4 = [g for g in G4l if all(red9_81[g.array_form[i]] == red9_81[i] for i in range(nb81))]
K4arr = [np.array(g.array_form) for g in K4]
fib0 = [i for i in range(nb81) if red9_81[i] == red9_81[0]]
regular = all(sorted(int(k_[i]) for k_ in K4arr) == sorted(i_ for i_ in range(nb81) if red9_81[i_] == red9_81[i]) for i in range(0, nb81, 81) for _ in [0]) \
    and all(len({int(k_[i]) for k_ in K4arr}) == 81 for i in range(nb81))
abelian = all(np.array_equal(a_[b_], b_[a_]) for a_ in K4arr[:12] for b_ in K4arr[:12])
key = {tuple(k_): i for i, k_ in enumerate(K4arr)}
def kpow(k_, e):
    out = np.arange(nb81)
    for _ in range(e):
        out = k_[out]
    return out
order_of = lambda k_: next(e for e in range(1, 82) if np.array_equal(kpow(k_, e), np.arange(nb81)))
a9 = next(k_ for k_ in K4arr if order_of(k_) == 9)
span_a = {tuple(kpow(a9, e)) for e in range(9)}
b9 = next(k_ for k_ in K4arr if order_of(k_) == 9 and not any(tuple(kpow(k_, e)) in span_a for e in range(1, 9)) and
          len({tuple(kpow(a9, s1)[kpow(k_, s2)]) for s1 in range(9) for s2 in range(9)}) == 81)
coord = {}
for s1 in range(9):
    for s2 in range(9):
        coord[tuple(kpow(a9, s1)[kpow(b9, s2)])] = (s1, s2)
z9 = np.exp(2j * np.pi / 9)
PL81, PR81 = perm_of(O81, ix81, F81["L"]), perm_of(O81, ix81, F81["R"])
def conj_coords(Pg):
    """g^-1 k g in K_4 coordinates for k = a, b (maps compose right to left: (g^-1 k g)(x) = g^-1(k(g(x))))"""
    Pgi = np.argsort(Pg)
    return [coord[tuple(Pgi[k_[Pg]])] for k_ in (a9, b9)]
CL, CR = conj_coords(PL81), conj_coords(PR81)
def act(Cg, ch):
    """(g . chi)(k) = chi(g^-1 k g): chi = (i, j) means chi(a^s b^t) = z9^(i s + j t)"""
    i, j = ch
    return ((i * Cg[0][0] + j * Cg[0][1]) % 9, (i * Cg[1][0] + j * Cg[1][1]) % 9)
chars = [(i, j) for i in range(9) for j in range(9)]
seen, orbs4 = set(), []
for ch in chars:
    if ch in seen:
        continue
    o = {ch}; q = deque([ch])
    while q:
        u = q.popleft()
        for Cg in (CL, CR):
            t_ = act(Cg, u)
            if t_ not in o:
                o.add(t_); q.append(t_)
    seen |= o; orbs4.append(sorted(o))
ordc = lambda ch: 9 // np.gcd(np.gcd(ch[0], ch[1]), 9) if ch != (0, 0) else 1
inv9 = [o for o in orbs4 if len(o) == 6 and all(ordc(c) == 9 for c in o) and all(((-c[0]) % 9, (-c[1]) % 9) in o for c in o)]
xq = sp.symbols("x")
zz = sp.exp(2 * sp.pi * sp.I / 9)
prod12 = sp.expand(sp.prod([xq ** 4 - (1 - 2 * (zz ** r + zz ** (-r))) * xq ** 2 + 4 for r in (1, 2, 4)]))
p12_target = xq ** 12 - 3 * xq ** 10 + 3 * xq ** 8 - 21 * xq ** 6 + 12 * xq ** 4 - 48 * xq ** 2 + 64
p12_ok = all(abs(complex(sp.N(c_, 30))) < 1e-20 for c_ in sp.Poly(prod12 - p12_target, xq).all_coeffs())
Wp = np.zeros((nb81, nb81)); Wp[PL81, np.arange(nb81)] += 1; Wp[PR81, np.arange(nb81)] += 1
Kmats = {coord[tuple(k_)]: k_ for k_ in K4arr}
def proj(o):
    P = np.zeros((nb81, nb81), complex)
    for ch in o:
        for (s1, s2), k_ in Kmats.items():
            P[k_, np.arange(nb81)] += np.conj(z9 ** (ch[0] * s1 + ch[1] * s2)) / 81
    return P
qh = []
for o in inv9:
    P = proj(o); U, sv, _ = np.linalg.svd(P); B = U[:, sv > 0.5]
    Wb = B.conj().T @ Wp @ B
    row = []
    for r in (1, 2, 4):
        cr = 1 - 2 * (z9 ** r + z9 ** (-r))
        Q = np.linalg.matrix_power(Wb, 4) - cr * np.linalg.matrix_power(Wb, 2) + 4 * np.eye(len(Wb))
        row.append((r, len(Wb) - int(np.linalg.matrix_rank(Q, tol=1e-7))))
    qh.append((B.shape[1], row))
others = [o for o in orbs4 if o not in inv9]
other_null = 0
for o in others:
    P = proj(o); U, sv, _ = np.linalg.svd(P); B = U[:, sv > 0.5]
    if B.shape[1] == 0:
        continue
    Wb = B.conj().T @ Wp @ B
    for r in (1, 2, 4):
        cr = 1 - 2 * (z9 ** r + z9 ** (-r))
        Q = np.linalg.matrix_power(Wb, 4) - cr * np.linalg.matrix_power(Wb, 2) + 4 * np.eye(len(Wb))
        other_null += len(Wb) - int(np.linalg.matrix_rank(Q, tol=1e-7))
# Mackey: S = Stab_{S_4}(x_0) on O_9, H = Stab_{S_4}(chi), double cosets S \ S_4 / H
PL9, PR9 = perm_of(O9, ix9, maps(9)["L"]), perm_of(O9, ix9, maps(9)["R"])
S4 = PermutationGroup([Permutation(PL9.tolist()), Permutation(PR9.tolist())])
S4l = list(S4.generate())
def lift_conj(g9):
    """conjugation action on K_4 of any lift of g9 in G_4 (K_4 is abelian, so the lift does not matter)"""
    for g in G4l:
        af = np.array(g.array_form)
        if all(red9_81[af[i]] == g9.array_form[red9_81[i]] for i in range(nb81)):
            return conj_coords(af)
lc = {tuple(g.array_form): lift_conj(g) for g in S4l}
chi0 = inv9[0][0] if inv9 else (1, 0)
Sst = [g for g in S4l if g.array_form[ix9[(3, 3, 3)]] == ix9[(3, 3, 3)]]
Hst = [g for g in S4l if act(lc[tuple(g.array_form)], chi0) == chi0]
dcs = set()
for g in S4l:
    dcs.add(frozenset(tuple((s_ * g * h_).array_form) for s_ in Sst for h_ in Hst))
show("E4 K_4 = ker(G_4 -> G_2) on O_81: order, abelian, regular on each fibre of O_81 -> O_9; S_4-orbits on Dual(K_4) (count); "
     "p12_prod over Q(zeta_9); inversion-closed order-9 size-6 orbits (count); on each, (block dim, [(r, dim ker Q_r(W_+))]: one r "
     "each, nullity 8 = 4 roots x multiplicity 2); "
     "the nullity of Q_1, Q_2, Q_4 summed over all other orbits; |S|, |H_chi|, double cosets S \\ S_4 / H_chi",
     (len(K4), abelian, regular, len(orbs4), p12_ok, len(inv9), qh, other_null, (len(Sst), len(Hst), len(dcs))),
     len(K4) == 81 and abelian and regular and len(orbs4) == 19 and p12_ok and len(inv9) == 3 and
     all(b_ == 48 and sorted(n_ for _, n_ in row) == [0, 0, 8] for b_, row in qh) and
     sorted(next(r_ for r_, n_ in row if n_ == 8) for _, row in qh) == [1, 2, 4] and other_null == 0 and (len(Sst), len(Hst), len(dcs)) == (3, 4, 2))
sys.exit(0 if not CONTROL else (1 if not ok else 0))
