#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0255 (refiles Q0217): an own recomputation from the claim card's definitions,
sharing nothing with the producer's code. Its tower part is this seat's own Q0155 code (q0155_own.py), cut to k <= 9.
Derivation only: no value is compared with a measured one. Integers exact.
  1 the step ranks of K_k = ker(G_k -> G_(k-1)), k = 3..9, by a polycyclic closure of the sheets' integral series; |G_9|;
    the same for k = 3..6 by Schreier-Sims on the literal orbits
  2 G_k / [G_k, G_k]: at most Z/6 (C^3 = S^2 = id generate), at least Z/6 through Phi; directly on O_27 and O_81
  3 the jet filtration: each layer's top-digit displacement as a Mahler (falling-factorial) expansion on the sheets'
    chart (u, v); the constant, affine and degree <= 2 subspaces of K_k
  4 K_6 on all 52,488 points of O_729: fixes O_243, exponent 3, abelian, rank 7
  5 |O_(3^k)| and |Fix(C)| for k = 3..8; the C-orbit split of l^2(O_729)
  6 Phi: G_3 -> S_3 x Z_3 as the card gives it: well defined and onto
  7 the Clifford commutators [C, (L^12)^(3^(m-4))], [C, (L^4 R^4)^(3^(m-4))] on (3, 3, 3) mod 3^m, m = 4..9
  8 [J_k, V^2] on l^2(O_(3^k)^-), k = 4, 5, 6
    python3 relays/claims/banking/q0255_own.py               the decisive run
    python3 relays/claims/banking/q0255_own.py --control     the moves linearised (no Vieta product) on the literal orbits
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

# 1. the 3-adic tower through mod 3^9: the group acting on the two Hensel sheets by integral series (mod 3^10, degree <= 8),
# a polycyclic closure of the 48 Schreier generators of K = ker(G -> S_4) under cubes, conjugates and commutators; a layer
# vector is the falling-factorial (Kempner) residue of g(t) - t at its depth.

from math import factorial
KMAX = 9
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
def sorb(k):
    n_ = 3 ** (k - 1); st = (1, 1, 1); O = [st]; ix = {st: 0}; i = 0
    while i < len(O):
        a_ = O[i]; i += 1
        for b_ in ((a_[0], a_[2], ((0 if CONTROL else 3) * a_[0] * a_[2] - a_[1]) % n_), (a_[2], a_[1], ((0 if CONTROL else 3) * a_[1] * a_[2] - a_[0]) % n_)):
            if b_ not in ix:
                ix[b_] = len(O); O.append(b_)
    return O, ix


def check(label, cond, shown):
    show(label, "%s %s" % (shown, "holds" if cond else "FAILS"), cond)


# ---- 1. the step ranks
dims9 = [len(basis.get(n, [])) for n in range(0, MM)]
cum = [sum(dims9[:i + 1]) for i in range(len(dims9))]
CH = {}
for k in range(2, 7):
    O, ix = sorb(k); n_ = 3 ** (k - 1)
    TV = 0 if CONTROL else 3
    gl = np.array([ix[(a_[0], a_[2], (TV * a_[0] * a_[2] - a_[1]) % n_)] for a_ in O])
    gr = np.array([ix[(a_[2], a_[1], (TV * a_[1] * a_[2] - a_[0]) % n_)] for a_ in O])
    CH[k] = (O, ix, gl, gr, Chain([gl, gr], len(O), seed=k))
Gk = {k: CH[k][4].order() for k in CH}
perm_dims = [round(np.log(Gk[k] / Gk[k - 1]) / np.log(3)) for k in range(3, 7)]
check("1 step ranks r_3..r_9 (series closure), cumulative, |G_9| = 24 * 3^sum; r_3..r_6 and |G_2| from Schreier-Sims on O_(3^k)"
      " (card: [2, 2, 3, 7, 7, 7, 12], [2, 4, 7, 14, 21, 28, 40], 291783971017366291224)",
      ident_ok and val_ok and sheets_ok and dims9 == [2, 2, 3, 7, 7, 7, 12] and cum[-1] == 40 and
      24 * 3 ** cum[-1] == 291783971017366291224 and perm_dims == dims9[:4] and Gk[2] == 24,
      "%s %s %d; %s %d" % (dims9, cum, 24 * 3 ** cum[-1], perm_dims, Gk[2]))

# ---- 6 (used by 2). Phi on G_3
O3, ix3 = sorb(3)                      # scaled points mod 9 of O_27
n3 = 9
def Cmap(a_): return (a_[1], a_[2], a_[0])
def Smap(a_, n_, TV): return (a_[1], a_[0], (TV * a_[0] * a_[1] - a_[2]) % n_)
TV = 0 if CONTROL else 3
closedCS = all(Cmap(a_) in ix3 and Smap(a_, n3, TV) in ix3 for a_ in O3)
phi_ok = False
if closedCS:
    pc = tuple(ix3[Cmap(a_)] for a_ in O3)
    ps = tuple(ix3[Smap(a_, n3, TV)] for a_ in O3)
    def pcomp(g, h):                    # g after h
        return tuple(g[h[i]] for i in range(len(h)))
    def scomp(a, b):
        return (tuple(a[0][b[0][i]] for i in range(3)), (a[1] + b[1]) % 3)
    gC, gS = ((1, 2, 0), 1), ((1, 0, 2), 0)
    ident = tuple(range(len(O3)))
    val = {ident: ((0, 1, 2), 0)}
    fr = [ident]; clash = 0
    while fr:
        nf = []
        for g in fr:
            for p_, q_ in ((pc, gC), (ps, gS)):
                h = pcomp(p_, g); v = scomp(q_, val[g])
                if h in val:
                    clash += val[h] != v
                else:
                    val[h] = v; nf.append(h)
        fr = nf
    images = set(val.values())
    phi_ok = clash == 0 and len(images) == 18
    G3order = len(val)
check("6 C and S preserve O_27; Phi(C) = ((1,2,0), 1), Phi(S) = ((1,0,2), 0) is well defined on G_3 and onto S_3 x Z_3",
      closedCS and phi_ok, "|G_3| = %d, image %d, clashes %d" % (G3order, len(images), clash) if closedCS else "not closed")

# ---- 2. the abelianisation
x_, y_, z_ = sp.symbols("x y z")
S2 = (x_, y_, sp.expand(x_ * y_ - (y_ * x_ - z_)))
gen_rel = S2 == (x_, y_, z_)                  # S^2 = id, C^3 = id as maps; G_k = <C, S>, so |G_k^ab| <= 6
from sympy.combinatorics import Permutation as _P, PermutationGroup as _PG
direct = []
for k in (3, 4):
    O, ix, gl, gr, _ = CH[k]
    grp = _PG([_P(list(map(int, gl))), _P(list(map(int, gr)))])
    direct.append(grp.order() // grp.derived_subgroup().order())
check("2 G_k^ab = Z/6 for every k >= 3: generated by C (order 3) and S (order 2), and onto Z/6 through Phi; |G_k / G_k'| at k = 3, 4 on the orbits",
      gen_rel and phi_ok and direct == [6, 6], "%s" % direct)

# ---- 3. the jet filtration
def subspace_dim(rows, bad):
    """dimension of the subspace of span(rows) vanishing on the positions `bad`"""
    if not rows:
        return 0
    A = np.array(rows) % 3
    return rank3(A.tolist()) - rank3(A[:, bad].tolist()) if len(bad) else rank3(A.tolist())
def rank3(rows):
    A = [list(map(int, r_)) for r_ in rows]; r_ = 0
    if not A or not A[0]:
        return 0
    for c_ in range(len(A[0])):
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
DD = (D + 1) ** 2
jet = {0: [], 1: [], 2: []}
for n in range(0, MM):
    rows = [bv for piv, bv, bg, bgi in basis.get(n, [])]
    for deg in (0, 1, 2):
        bad = [blk * DD + a * (D + 1) + b for blk in range(4) for a in range(D + 1) for b in range(D + 1 - a)
               if a + b > deg and a < 3 ** n and b < 3 ** n]
        jet[deg].append(subspace_dim(rows, bad))
check("3 jet filtration on the sheets' chart, k = 3..9: constant, affine, degree <= 2 dimensions; quadratic wake at k = 9"
      " (card: [2, 2, 2, 4, 4, 4, 4], [2, 2, 3, 7, 7, 7, 10], 2)",
      jet[0] == [2, 2, 2, 4, 4, 4, 4] and jet[1] == [2, 2, 3, 7, 7, 7, 10] and dims9[6] - jet[1][6] == 2 and jet[2][6] == 12,
      "%s %s %s, wake %d" % (jet[0], jet[1], jet[2], dims9[6] - jet[1][6]))

# ---- 4. K_6 on O_729
O6, ix6, gl6, gr6, ch6 = CH[6]
O5, ix5 = sorb(5)
red = np.array([ix5[tuple(c % 3 ** 4 for c in a_)] for a_ in O6])
target = Gk[6] // Gk[5]
# K_6 exactly: G_6 on O_729 and O_243 together, a base forced on O_243's points; the pointwise stabiliser of those
n6, n5 = len(O6), len(O5)
O5gl = np.array([ix5[(a_[0], a_[2], ((0 if CONTROL else 3) * a_[0] * a_[2] - a_[1]) % 3 ** 4)] for a_ in O5])
O5gr = np.array([ix5[(a_[2], a_[1], ((0 if CONTROL else 3) * a_[1] * a_[2] - a_[0]) % 3 ** 4)] for a_ in O5])
cg = [np.concatenate([gl6, n6 + O5gl]), np.concatenate([gr6, n6 + O5gr])]
cch = Chain(cg, n6 + n5, prefix=list(range(n6, n6 + n5)), seed=6)
j = sum(1 for x in cch.base if x >= n6)
Kg = [g[:n6] for g in cch.level_gens(j)]
kord = 1
for i in range(j, len(cch.base)):
    kord *= int((cch.sv[i][0] >= 0).sum())
O6a = np.array(O6, dtype=np.int64)
idg = np.arange(len(O6))
fix243 = all(np.array_equal(red[h], red) for h in Kg)
exp3 = all(np.array_equal(h[h[h]], idg) for h in Kg)
abel = all(np.array_equal(a[b], b[a]) for a in Kg for b in Kg)
check("4 K_6 on the 52,488 points of O_729, as the pointwise stabiliser of O_243 (Schreier-Sims on both orbits at once): order 3^7 = |G_6| / |G_5|; its generators fix O_243 pointwise, have order 3 and commute, so K_6 = (F_3)^7",
      len(O6) == 52488 and target == 3 ** 7 and kord == 3 ** 7 and fix243 and exp3 and abel and cch.order() == Gk[6],
      "|O_729| = %d, |K_6| = 3^%d, %d generators" % (len(O6), round(np.log(kord) / np.log(3)), len(Kg)))

# ---- 5. |O| and |Fix(C)|, k = 3..8 (scaled coordinates mod 3^(k-1), vectorised breadth-first orbit)
def orbit_codes(k):
    n_ = 3 ** (k - 1); TVv = 0 if CONTROL else 3
    def enc(a, b, c): return (a * n_ + b) * n_ + c
    def dec(v): return v // (n_ * n_), (v // n_) % n_, v % n_
    vis = np.array([enc(1, 1, 1)], dtype=np.int64); fr = vis
    while len(fr):
        a, b, c = dec(fr)
        nl = enc(a, c, (TVv * a * c - b) % n_); nr = enc(c, b, (TVv * b * c - a) % n_)
        new = np.unique(np.concatenate([nl, nr]))
        new = new[~np.isin(new, vis, assume_unique=True)]
        vis = np.union1d(vis, new); fr = new
    a, b, c = dec(vis)
    return len(vis), int(((a == b) & (b == c)).sum())
osz, fixc = {}, {}
for k in range(3, 9):
    osz[k], fixc[k] = orbit_codes(k)
# C-orbits on O_729 directly
cperm = np.array([ix6[Cmap(a_)] for a_ in O6]) if all(Cmap(a_) in ix6 for a_ in O6) else None
if cperm is not None:
    seen = np.zeros(len(O6), dtype=bool); norb = 0
    for s in range(len(O6)):
        if not seen[s]:
            norb += 1; x = s
            while not seen[x]:
                seen[x] = True; x = cperm[x]
    nfix = int((cperm == idg).sum())
    split = (norb, (len(O6) - nfix) // 3)
else:
    split = None
check("5 |O_(3^k)| = 8 * 3^(2k-4) and |Fix(C)| = 3 for k = 3..8; [d_neu, d_chg] on O_729 from its C-orbits (card: [17498, 17495])",
      all(osz[k] == 8 * 3 ** (2 * k - 4) and fixc[k] == 3 for k in osz) and split == (17498, 17495),
      "%s %s %s" % ([osz[k] for k in osz], [fixc[k] for k in fixc], split))

# ---- 7. the Clifford commutators on (3, 3, 3)
def Lf(p, n_): return (p[0], p[2], (p[0] * p[2] - p[1]) % n_)
def Rf(p, n_): return (p[2], p[1], (p[1] * p[2] - p[0]) % n_)
def Lif(p, n_): return (p[0], (p[0] * p[1] - p[2]) % n_, p[1])
def Rif(p, n_): return ((p[0] * p[1] - p[2]) % n_, p[1], p[0])
def Cf(p, n_): return (p[1], p[2], p[0])
def Cif(p, n_): return (p[2], p[0], p[1])
def apply_word(w, p, n_):
    """w a list of maps applied left to right"""
    for f in w:
        p = f(p, n_)
    return p
cliff = []
for m in range(4, 10):
    n_ = 3 ** m; e = 3 ** (m - 4); p = (3, 3, 3)
    vecs = []
    for word, iword in (([Lf] * 12, [Lif] * 12), ([Rf] * 4 + [Lf] * 4, [Lif] * 4 + [Rif] * 4)):
        # g = (word applied first ... ) as a map: g(p) = apply_word(word, p); g^-1 by the inverse word reversed
        g = word * e; gi = iword * e
        # [C, g] = C g C^-1 g^-1 as maps: p -> C(g(C^-1(g^-1(p))))
        q = apply_word(gi, p, n_); q = Cif(q, n_); q = apply_word(g, q, n_); q = Cf(q, n_)
        d = [(q[i] - p[i]) % n_ for i in range(3)]
        okd = all(x % 3 ** (m - 1) == 0 for x in d)
        vecs.append([(x // 3 ** (m - 1)) % 3 for x in d] if okd else None)
    if None in vecs:
        cliff.append(None)
    else:
        cliff.append((rank3(vecs), rank3(vecs[:1])))
check("7 [C, (L^12)^(3^(m-4))] and [C, (L^4 R^4)^(3^(m-4))] move (3, 3, 3) mod 3^m within its fibre over O_(3^(m-1)); spans of the displacements (both, the first alone), m = 4..9",
      all(c == (2, 1) for c in cliff), "%s" % cliff)

# ---- 8. [J_k, V^2] on l^2(O^-)
import scipy.sparse as sps
jv = []
for k in (4, 5, 6):
    O, ix, _, _, _ = CH[k]; n_ = 3 ** (k - 1)              # scaled coordinates a = x/3 mod 3^(k-1)
    TVv = 0 if CONTROL else 3
    def s1(a): return ((TVv * a[1] * a[2] - a[0]) % n_, a[1], a[2])
    def s2(a): return (a[0], (TVv * a[0] * a[2] - a[1]) % n_, a[2])
    def s3(a): return (a[0], a[1], (TVv * a[0] * a[1] - a[2]) % n_)
    def Jf(a): return tuple((c + 3 ** (k - 2) * pow(c % 3, -1, 3)) % n_ for c in a)
    maps = [s1, s2, s3, Jf]
    if not all(f(a_) in ix for f in maps for a_ in O):
        jv.append(None); continue
    N_ = len(O)
    def pm(f):
        cols = np.arange(N_); rows_ = np.array([ix[f(a_)] for a_ in O])
        return sps.csr_matrix((np.ones(N_, dtype=np.int64), (rows_, cols)), shape=(N_, N_))
    V = pm(s1) + pm(s2) + pm(s3); Jm = pm(Jf)
    V2 = V @ V
    minus = [i for i, a_ in enumerate(O) if (a_[0] * a_[1] * a_[2]) % 3 == 2]
    A = (Jm @ V2 - V2 @ Jm)[:, minus]
    jv.append((len(minus), int(abs(A).sum())))
check("8 s_1, s_2, s_3 and J_k preserve O_(3^k); J_k V^2 - V^2 J_k on l^2(O^-) (size of O^-, sum of |entries|), k = 4, 5, 6",
      all(x is not None and x[1] == 0 for x in jv), "%s" % jv)
# ---- 9. W_6 and the block 2 (x) omega^1, as the card now defines them (exact, over Z[w], w = exp(2 pi i / 3))
w_ = sp.Rational(-1, 2) + sp.sqrt(3) * sp.I / 2
pC = sp.diag(sp.conjugate(w_), 1); pS = sp.Matrix([[0, 1], [1, 0]])
pL, pR = pS * pC ** 2, pS * pC
simp = lambda m_: m_.applyfunc(lambda e_: sp.simplify(sp.expand(e_)))
pW = simp(sum((pC ** j_ * (pL + pR) * pC ** (3 - j_) for j_ in range(3)), sp.zeros(2)))
Q0 = simp((sp.eye(2) + pC + pC ** 2) / 3)
block = pW == sp.zeros(2) and Q0 == sp.diag(0, 1) and simp(Q0 * pS * Q0) == sp.zeros(2)
O4, ix4 = CH[4][0], CH[4][1]
def scaled(f, n_):                      # a move on triples 3 a, a mod n_/3
    return lambda a_: tuple(c_ // 3 for c_ in f(tuple(3 * c_ for c_ in a_), 3 * n_))
nn = 27
Ls, Rs, Lis, Ris = (scaled(f, nn) for f in (Lf, Rf, Lif, Rif))
Cs, Cis = (lambda a_: (a_[1], a_[2], a_[0])), (lambda a_: (a_[2], a_[0], a_[1]))
six = not CONTROL
if six:
    for a_ in O4:
        lhs = sorted(m_ for f in (Ls, Rs) for m_ in (f(a_), Cs(f(Cis(a_))), Cis(f(Cs(a_)))))
        rhs = sorted([Ls(a_), Lis(a_), Rs(a_), Ris(a_), Cs(Ls(Cis(a_))), Cs(Lis(Cis(a_)))])
        six &= lhs == rhs
diag = all((1 + i * 3 ** (k - 2),) * 3 in CH[k][1] for k in range(3, 7) for i in range(3))
check("9 pi(W_6) = 0 on 2 (x) omega^1, Q_0 of rank 1, Q_0 pi(S) Q_0 = 0, exact; W_6 equals the six moves on O_81; the points 3 + i 3^(k-1) lie in O_(3^k), k = 3..6",
      block and six and diag, "%s %s %s" % (block, six, diag))

# ---- 10. the characters of L_m / H_m, H_m the stabiliser of the C-fixed point (3, 3, 3): which does C fix?
# the fibre over (3, 3, 3) is moved by d in F_3^3 with d_1 + d_2 + d_3 = 0 (the tangent plane at (1, 1, 1)); C h C^-1 moves it by
# the rotated d. Checked on elements of L_m: the commutators of item 7, conjugated by C on literal triples.
plane = [d_ for d_ in itertools.product(range(3), repeat=3) if sum(d_) % 3 == 0]
chars = {tuple((r_[0] * d_[0] + r_[1] * d_[1] + r_[2] * d_[2]) % 3 for d_ in plane) for r_ in itertools.product(range(3), repeat=3)}
rot = lambda d_: (d_[1], d_[2], d_[0])
ixp = {d_: i for i, d_ in enumerate(plane)}
fixed_ch = [c_ for c_ in chars if any(c_) and all(c_[ixp[rot(d_)]] == c_[ixp[d_]] for d_ in plane)]
act_ok, sep = True, True
for m in range(4, 10):
    n_ = 3 ** m; e = 3 ** (m - 4)
    seen_d = set()
    for word, iword in (([Lf] * 12, [Lif] * 12), ([Rf] * 4 + [Lf] * 4, [Lif] * 4 + [Rif] * 4)):
        g, gi = word * e, iword * e
        com = lambda p: Cf(apply_word(g, Cif(apply_word(gi, p, n_), n_), n_), n_)          # h = [C, g]
        disp = lambda p: tuple((c_ - 3) % n_ // 3 ** (m - 1) for c_ in p)
        d0, d1 = disp(com((3, 3, 3))), disp(Cf(com(Cif((3, 3, 3), n_)), n_))                # h and C h C^-1
        act_ok &= d0 in ixp and d1 == rot(d0)
        seen_d.add(d0)
    # every non-trivial character is not 1 on some [C, g]
    sep &= all(any(c_[ixp[d_]] for d_ in seen_d if d_ in ixp) for c_ in chars if any(c_))
check("10 the characters of L_m / H_m = F_3^2, m = 4..9: total, non-trivial and fixed by C (so chi(C(h)) = chi(h) for all h; the card says there are none);"
      " yet each non-trivial one is not 1 on some [C, g] of item 7",
      act_ok and sep and len(chars) == 9 and len(fixed_ch) == 2, "%d, %d, %s" % (len(chars), len(fixed_ch), act_ok and sep))
# the equal thirds that the argument is for: the eigenvalues of C on the part of l^2(O_(3^k)) that is new at level k
thirds = [((osz[k] + 2 * fixc[k]) // 3 - (osz[k - 1] + 2 * fixc[k - 1]) // 3, (osz[k] - fixc[k]) // 3 - (osz[k - 1] - fixc[k - 1]) // 3) for k in range(4, 9)]
check("11 C's eigenvalue 1 and each of omega, omega^2 on the part of l^2(O_(3^k)) new at level k, k = 4..8: equal multiplicities",
      all(a_ == b_ for a_, b_ in thirds), "%s" % thirds)
print("read, not computed: that equal thirds follow on each character fibre from item 10's commutators")
sys.exit((1 if not ok else 0) if CONTROL else 0)
