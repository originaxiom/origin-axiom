#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0030: an own recomputation from the claim card's definitions, sharing nothing with
the producer's code. Derivation only: no value is compared with a measured one. Numerical where the card is exact
(eigenvalues matched to 1e-7, integers exact).
  E1 scaled coordinates: |G_k| for k = 2..7 (random Schreier-Sims on numpy permutations), the layer dimensions, log_3 |K_k|,
     L_k elementary abelian, the cubing ranks; wake, naive_wake, gaps; the section S_k; the Hensel series Phi_eps mod 3^30 to
     degree 8 and v_3 of its coefficients.
  E2 O_{3^k} (x) Weil(3^m, 1) dims by traces on the grid; O_27 (x) Weil(N, r): commutators, dims, moments.
  E3 the Moser maps at the fixed points of RL, RRLL, RRRLLL: tr J and the Wirtinger mixed derivatives of V_per o Phi_lin and
     V_per o Phi at 0, exactly through a xi-eta jet.
  (E4, the neck fits, is not computed: see the verdict.)
    python3 relays/claims/banking/q0030_own.py               the decisive run
    python3 relays/claims/banking/q0030_own.py --control     the failing control: Phi_{1,1} = 0, so Phi = Phi_lin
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

# E1 scaled coordinates
def sorbit(k):
    n = 3 ** (k - 1); st = (1 % n,) * 3
    Ls = lambda a: (a[0], a[2], (3 * a[0] * a[2] - a[1]) % n); Rs = lambda a: (a[2], a[1], (3 * a[1] * a[2] - a[0]) % n)
    O = [st]; ix = {st: 0}; q = deque([st])
    while q:
        v = q.popleft()
        for f in (Ls, Rs):
            u = f(v)
            if u not in ix:
                ix[u] = len(O); O.append(u); q.append(u)
    return O, ix, Ls, Rs
orb = {k: sorbit(k) for k in range(2, 8)}
def combined(k, which):
    """L_s or R_s on O_{3^k}, then on O_{3^(k-1)} and O_{3^(k-2)}, as one permutation"""
    out = []; off = 0
    for kk in (k, k - 1, k - 2):
        if kk < 2:
            continue
        O, ix, Ls, Rs = orb[kk]; f = Ls if which == "L" else Rs
        out += [off + ix[f(v)] for v in O]; off += len(O)
    return np.array(out)
Gord, layer_gens, bases = {}, {}, {}
def own_perm(k, which):
    O, ix, Ls, Rs = orb[k]; f = Ls if which == "L" else Rs
    return np.array([ix[f(v)] for v in O])
for k in range(2, 8):
    ch0 = Chain([own_perm(k, "L"), own_perm(k, "R")], len(orb[k][0]), seed=100 + k)
    bases[k] = list(ch0.base); Gord[k] = ch0.order()
for k in range(3, 8):
    gl, gr = combined(k, "L"), combined(k, "R"); n_ = len(gl); nk = len(orb[k][0])
    ib = [nk + b_ for b_ in bases[k - 1]]                       # a base of G_{k-1}'s action, in the second block
    ch = Chain([gl, gr], n_, seed=k, init_base=ib)
    layer_gens[k] = (ch, len(ib), nk, len(orb[k - 1][0]))
    assert ch.order() == Gord[k]
dims = [round(np.log(Gord[k] / Gord[k - 1]) / np.log(3)) for k in range(3, 8)]
log3K = [round(np.log(Gord[k] / 24) / np.log(3)) for k in range(3, 8)]
def elementary(k):
    ch, lev, nk, nk1 = layer_gens[k]; gs = ch.level_gens(lev)
    comm_ok = all(np.array_equal(a_[b_], b_[a_]) for a_ in gs for b_ in gs)
    cube_ok = all(np.array_equal(g[g[g]], np.arange(len(g))) for g in gs)
    return comm_ok and cube_ok
elem = [elementary(k) for k in range(3, 8)]
def cubing_rank(j):
    """rank in L_{j+1} of the cubes of the elements of G_{j+1} that are trivial on O_{3^(j-1)}"""
    k = j + 1
    gl, gr = combined(k, "L"), combined(k, "R"); n_ = len(gl)
    nk = len(orb[k][0]); nk1 = len(orb[k - 1][0]); nk2 = len(orb[k - 2][0])
    ib = [nk + nk1 + b_ for b_ in bases[k - 2]]                # a base of G_{j-1}'s action, in the third block
    ch = Chain([gl, gr], n_, seed=50 + j, init_base=ib)
    gs = ch.level_gens(len(ib)); rr = _rr.Random(j)
    cubes = Chain([g[g[g]] for g in gs], n_, seed=60 + j)
    pool = [g.copy() for g in gs] + [g.copy() for g in gs]
    for _ in range(200):
        a_, b_ = rr.sample(range(len(pool)), 2); pool[a_] = pool[a_][pool[b_]]
        h = pool[a_]; c3 = h[h[h]]
        if not cubes.contains(c3):
            cubes = Chain(cubes.level_gens(0) + [c3], n_, seed=61 + j)
    return round(np.log(cubes.order()) / np.log(3))
cub = (cubing_rank(3), cubing_rank(6))
v3 = lambda m_: sum(m_ // 3 ** i for i in range(1, 20))
wake = [2 * d + 1 - v3(d) for d in range(1, 7)]
naive = [2 * d + 1 for d in range(1, 7)]
gaps = [k for k in range(3, 10) if k not in wake]
sec = {}
for k in range(3, 8):
    O = orb[k][0]
    sec[k] = sum(1 for a_ in O if a_[0] % 3 == 1 and a_[1] % 3 == 1) == 2 * 9 ** (k - 2)
MOD, DEG = 3 ** 30, 8
def smul(f, g):
    out = {}
    for (i, j), a_ in f.items():
        for (k_, l_), b_ in g.items():
            if i + j + k_ + l_ <= DEG:
                out[(i + k_, j + l_)] = (out.get((i + k_, j + l_), 0) + a_ * b_) % MOD
    return out
def sadd(*fs):
    out = {}
    for f in fs:
        for k_, a_ in f.items():
            out[k_] = (out.get(k_, 0) + a_) % MOD
    return out
def sc(c_, f):
    return {k_: (c_ * a_) % MOD for k_, a_ in f.items()}
def sinv(f):
    a0 = f[(0, 0)]; ia = pow(a0, -1, MOD); g = {(0, 0): ia}
    for _ in range(DEG + 1):
        g = sadd(sc(2, g), sc(-1, smul(smul(g, g), f)))
    return g
a1 = {(0, 0): 1, (1, 0): 3}; a2 = {(0, 0): 1, (0, 1): 3}
val_ok = {}
for eps in (1, -1):
    a3 = {(0, 0): eps % MOD}
    c0 = sadd(smul(a1, a1), smul(a2, a2))
    for _ in range(40):
        fv = sadd(smul(a3, a3), sc(-3, smul(smul(a1, a2), a3)), c0)
        fp = sadd(sc(2, a3), sc(-3, smul(a1, a2)))
        a3 = sadd(a3, sc(-1, smul(fv, sinv(fp))))
    phi = {k_: (a_ - (eps % MOD if k_ == (0, 0) else 0)) % MOD for k_, a_ in a3.items()}
    phi3 = {}
    for k_, a_ in phi.items():
        assert a_ % 3 == 0
        phi3[k_] = (a_ // 3)
    def v3m(x_):
        x_ %= MOD
        if x_ == 0:
            return 99
        v_ = 0
        while x_ % 3 == 0:
            x_ //= 3; v_ += 1
        return v_
    val_ok[eps] = all(v3m(phi3.get((i, j), 0)) >= i + j - 1 for i in range(DEG + 1) for j in range(DEG + 1 - i) if i + j >= 1)
    resid = sadd(smul(a3, a3), sc(-3, smul(smul(a1, a2), a3)), c0)
    val_ok[eps] = (val_ok[eps], all(v_ == 0 for v_ in resid.values()))
show("E1 scaled coordinates: |G_k| for k = 2..7; layer dims d_3..d_7; log_3 |K_k|; L_k elementary abelian; cubing ranks (L_3 -> L_4, "
     "L_6 -> L_7); wake, naive_wake, gaps; |S_k| = 2 * 9^(k-2) for k = 3..7; Phi_eps (eps = +1, -1) mod 3^30 to degree 8: "
     "(v_3(coeff) >= |alpha| - 1, the series solves the scaled equation)",
     (Gord, dims, log3K, elem, cub, wake, naive, gaps, sec, val_ok),
     Gord[2] == 24 and dims == [2, 2, 3, 7, 7] and Gord[7] == 24 * 3 ** 21 and all(elem) and cub == (2, 7) and
     wake == [3, 5, 6, 8, 10, 11] and all(sec.values()) and all(a_ and b_ for a_, b_ in val_ok.values()))

# E2 the diagonal Weil bundles
w3 = np.exp(2j * np.pi / 3)
def weil(N, r):
    if r % N == 0:
        I_ = np.eye(N, dtype=complex); return I_, I_, I_
    z = np.exp(2j * np.pi / N); h = (N + 1) // 2; j = np.arange(N)
    Lw = np.diag(z ** ((r * h * j * j) % N)); G_ = np.sum(z ** ((-r * h * j * j) % N))
    Sw = z ** ((r * np.outer(j, j)) % N) / G_
    Rw = Sw @ Lw.conj().T @ Sw.conj().T
    g3 = Sw @ Sw @ Rw.conj().T @ Lw
    return Lw, Rw, g3
def uorbit(n):
    st = (3, 3, 3); O = [st]; ix = {st: 0}; q = deque([st])
    L_ = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n); R_ = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n)
    while q:
        v = q.popleft()
        for f in (L_, R_):
            u = f(v)
            if u not in ix:
                ix[u] = len(O); O.append(u); q.append(u)
    return O, ix, L_, R_
grid, g3ok = {}, True
for k in (3, 4, 5):
    O, ix, L_, R_ = uorbit(3 ** k)
    Ri_ = lambda v, n=3 ** k: ((v[0] * v[1] - v[2]) % n, v[1], v[0])
    Cfix = sum(1 for v in O if (v[1], v[2], v[0]) == v)
    ctr_ok = all(Ri_(L_(v)) == (v[1], v[2], v[0]) for v in O)
    for m in (1, 2, 3):
        Lw, Rw, g3 = weil(3 ** m, 1)
        g3ok &= np.allclose(np.linalg.matrix_power(g3, 3), np.eye(3 ** m))
        trg = [np.trace(np.linalg.matrix_power(g3, a_)) for a_ in range(3)]
        fix = [len(O), Cfix, Cfix]
        d = [round(float(np.real(sum(w3 ** (-q * a_) * fix[a_] * trg[a_] for a_ in range(3)) / 3))) for q in range(3)]
        base = 8 * 3 ** (2 * k + m - 5)
        grid[(k, m)] = (ctr_ok, Cfix, len(O) == 8 * 3 ** (2 * k - 4), d == [base, base + 3, base - 3])
def bundle27(N, r):
    O, ix, L_, R_ = uorbit(27); n_ = len(O)
    P = lambda f: np.array([[1.0 if ix[f(v)] == i else 0.0 for v in O] for i in range(n_)])
    PL, PR, PC = P(L_), P(R_), P(lambda v: (v[1], v[2], v[0]))
    Lw, Rw, g3 = weil(N, r)
    Lt, Rt, G = np.kron(PL, Lw), np.kron(PR, Rw), np.kron(PC, g3)
    Gi = np.linalg.inv(G)
    conj = lambda A_: sum(np.linalg.matrix_power(G, j) @ A_ @ np.linalg.matrix_power(Gi, j) for j in range(3))
    Wp, WmR, WmLi = conj(Lt), conj(Rt), conj(Lt.conj().T)
    W6 = Wp + WmLi
    comm = max(np.abs(Wp @ WmR - WmR @ Wp).max(), np.abs(Wp @ WmLi - WmLi @ Wp).max(), np.abs(W6 @ G - G @ W6).max())
    ev, V = np.linalg.eig(G); dims_, mom = [], []
    for q in range(3):
        idx = np.abs(ev - w3 ** q) < 1e-6
        Q, _ = np.linalg.qr(V[:, idx]); dims_.append(Q.shape[1])
        Wq = Q.conj().T @ W6 @ Q
        mom.append([complex(np.round(np.trace(np.linalg.matrix_power(Wq, n)), 6)) for n in range(1, 5)])
    fmt = lambda z_: "%.6f%+.6fi" % (z_.real + 0.0, z_.imag + 0.0)
    return "%.0e" % comm, dims_, [[fmt(z_) for z_ in m_] for m_ in mom]
b3, b5, b30, b32 = bundle27(3, 1), bundle27(5, 1), bundle27(3, 0), bundle27(3, 2)
show("E2 O_{3^k} (x) Weil(3^m, 1), (k, m) in {3, 4, 5} x {1, 2, 3}: (C_tr = R_tr^-1 L_tr, |Fix C_tr|, |O| = 8 * 3^(2k-4), dims "
     "= (b, b + 3, b - 3) with b = 8 * 3^(2k+m-5)); g_3^3 = I; O_27 (x) Weil(N, r) for (N, r) = (3, 1), (5, 1), (3, 0), (3, 2): "
     "(largest commutator, [dim H_0, dim H_1, dim H_2], moments M_q = tr(W_{6,H}|_q^n), n = 1..4)",
     (grid, bool(g3ok), b3, b5, b30, b32),
     all(v == (True, 3, True, True) for v in grid.values()) and g3ok and float(b3[0]) < 1e-9 and float(b5[0]) < 1e-9 and
     b3[1] == [72, 75, 69] and b5[1] == [118, 121, 121] and b30[1] == [78, 69, 69] and b32[1] == [72, 69, 75] and
     b32[2][1] == b3[2][2] and b32[2][2] == b3[2][1])

# E3 the curved Moser maps
mp.mp.dps = 60
class Jt:
    """f = a + b xi + c eta + d xi eta (holomorphic jet; enough for the mixed second derivative)"""
    def __init__(s, a, b=0, c=0, d=0): s.a, s.b, s.c, s.d = mp.mpc(a), mp.mpc(b), mp.mpc(c), mp.mpc(d)
    def __add__(s, o): o = o if isinstance(o, Jt) else Jt(o); return Jt(s.a+o.a, s.b+o.b, s.c+o.c, s.d+o.d)
    __radd__ = __add__
    def __sub__(s, o): o = o if isinstance(o, Jt) else Jt(o); return Jt(s.a-o.a, s.b-o.b, s.c-o.c, s.d-o.d)
    def __mul__(s, o):
        o = o if isinstance(o, Jt) else Jt(o)
        return Jt(s.a*o.a, s.a*o.b+s.b*o.a, s.a*o.c+s.c*o.a, s.a*o.d+s.d*o.a+s.b*o.c+s.c*o.b)
    __rmul__ = __mul__
    def inv(s):
        a = s.a; return Jt(1/a, -s.b/a**2, -s.c/a**2, 2*s.b*s.c/a**3 - s.d/a**2)
    def __truediv__(s, o): o = o if isinstance(o, Jt) else Jt(o); return s * o.inv()
def FL(z): u, v = z; d = v*v + 1; return (u/d, u*v/d), v*v/d
def FR(z): u, v = z; d = u*u + 1; return (u*v/d, v/d), Jt(1)/d
Fm = {"L": FL, "R": FR}
def run(word, z):
    ws = []
    for c in word:                      # left to right: z_{r+1} = F_{s_r}(z_r)
        z, w = Fm[c](z); ws.append(w)
    return z, ws
def Dw(w): return 1j/2*(mp.log(abs(1-w))/w + mp.log(abs(w))/(1-w))
def Dww(w): return 1j/2*(-mp.log(abs(1-w))/w**2 + mp.log(abs(w))/(1-w)**2)
def Dwwb(w): return -mp.im(w)/(2*abs(w)**2*abs(1-w)**2)
def moser(word, p, unit=False, curved=True):
    z, _ = run(word, (Jt(p[0], 1, 0), Jt(p[1], 0, 1)))
    J = [[z[0].b, z[0].c], [z[1].b, z[1].c]]
    tr = J[0][0] + J[1][1]; sq = mp.sqrt(tr*tr - 4); lp, lm = (tr + sq)/2, (tr - sq)/2
    ep = [J[0][1], lp - J[0][0]]; em = [J[0][1], lm - J[0][0]]
    if unit:
        ep = [t / mp.sqrt(abs(ep[0])**2 + abs(ep[1])**2) for t in ep]; em = [t / mp.sqrt(abs(em[0])**2 + abs(em[1])**2) for t in em]
    lin = (Jt(p[0], ep[0], em[0]), Jt(p[1], ep[1], em[1]))
    zl, _ = run(word, lin)
    D2 = mp.matrix([zl[0].d, zl[1].d])
    IJ = mp.matrix([[1 - J[0][0], -J[0][1]], [-J[1][0], 1 - J[1][1]]])
    phi11 = mp.lu_solve(IJ, D2) if curved else mp.matrix([0, 0])
    Phi = (Jt(p[0], ep[0], em[0], phi11[0]), Jt(p[1], ep[1], em[1], phi11[1]))
    zf, ws = run(word, Phi)
    M = mp.fsum(Dww(w.a)*w.b*w.c + Dw(w.a)*w.d for w in ws)
    Mb = mp.fsum(Dwwb(w.a)*w.b*mp.conj(w.c) for w in ws)
    fixed = max(abs(zf[0].a - p[0]), abs(zf[1].a - p[1]))
    return tr, M, Mb, fixed, [w.a for w in ws]

pRL = ((1 - 1j * mp.sqrt(3)) / 2, mp.mpf(1))
z2 = mp.sqrt(2) * (1 + 1j); y2 = mp.sqrt(2 + 2j); x2 = -y2 * z2 ** 3 / 8
pRRLL = (x2 / z2, y2 / z2)
def cycle_point(word, seed):
    """the Im w > 0 cycle of a left-to-right word, by Newton from random starts (mpmath findroot)"""
    import random as rr_
    rr_.seed(seed)
    for _ in range(400):
        st = [mp.mpc(rr_.gauss(0, 1), rr_.gauss(0, 1)) for _ in range(2)]
        def f(u, v):
            z = (Jt(u), Jt(v))
            out, _ = run(word, z)
            return [out[0].a - u, out[1].a - v]
        try:
            s_ = mp.findroot(f, st, tol=mp.mpf(10) ** -55, maxsteps=80)
        except Exception:
            continue
        _, ws = run(word, (Jt(s_[0]), Jt(s_[1])))
        if all(mp.im(w.a) > 0 for w in ws) and all(abs(w.a) > 1e-10 and abs(1 - w.a) > 1e-10 for w in ws):
            return (s_[0], s_[1])
    return None
def Fs(c, z):
    u, v = z
    if c == "L":
        d = v * v + 1; return (u / d, u * v / d), v * v / d, ((1 / d, -2 * u * v / d ** 2), (v / d, u * (1 - v * v) / d ** 2))
    d = u * u + 1; return (u * v / d, v / d), 1 / d, ((v * (1 - u * u) / d ** 2, u / d), (-2 * u * v / d ** 2, 1 / d))
def DBW(w):
    return mp.im(mp.polylog(2, w)) + mp.arg(1 - w) * mp.log(abs(w))
def resid(st, zs):
    n = len(st); r = []
    for j in range(n):
        nz = Fs(st[j], zs[j])[0]; t_ = zs[(j + 1) % n]; r += [nz[0] - t_[0], nz[1] - t_[1]]
    return mp.matrix(r)
def cycle(word, zs, iters=60):
    st = list(reversed(word)); n = len(st); zs = [tuple(p) for p in zs]
    r = resid(st, zs); nr = mp.norm(r)
    for _ in range(iters):
        if nr < mp.mpf(10) ** (-mp.mp.dps + 8):
            break
        J_ = mp.zeros(2 * n, 2 * n)
        for j in range(n):
            jc = Fs(st[j], zs[j])[2]; k_ = (j + 1) % n
            for a in range(2):
                for b in range(2):
                    J_[2 * j + a, 2 * j + b] += jc[a][b]
                J_[2 * j + a, 2 * k_ + a] -= 1
        dx = mp.lu_solve(J_, -r); lam = mp.mpf(1)
        while lam > 1e-6:
            new = [(zs[j][0] + lam * dx[2 * j], zs[j][1] + lam * dx[2 * j + 1]) for j in range(n)]
            try:
                rn = resid(st, new); nn = mp.norm(rn)
            except ZeroDivisionError:
                nn = mp.inf
            if nn < nr:
                zs, r, nr = new, rn, nn; break
            lam /= 2
        else:
            raise ValueError("stalled")
    if nr > mp.mpf(10) ** (-mp.mp.dps + 12):
        raise ValueError("no convergence")
    return zs, [Fs(st[j], zs[j])[1] for j in range(n)], nr
import random as _rnd
def geometric_cycle(word, tries, seed):
    _rnd.seed(seed); best = None
    for _ in range(tries):
        pts = [(mp.mpc(_rnd.gauss(0, 1), _rnd.gauss(0, 1)), mp.mpc(_rnd.gauss(0, 1), _rnd.gauss(0, 1))) for _ in word]
        try:
            zs, ws, nr = cycle(word, pts, iters=50)
        except Exception:
            continue
        if all(mp.im(w) > 0 for w in ws):
            V = mp.fsum(DBW(w) for w in ws)
            if best is None or V > best[0] + mp.mpf(10) ** -30:
                best = (V, zs, ws, nr)
    return best
gB = geometric_cycle("LLLRRR", 300, 1)                     # right to left LLLRRR is left to right RRRLLL
pB = gB[1][0]
out3 = {}
for nm, word, p, unit in (("gold", "RL", pRL, False), ("silver", "RRLL", pRRLL, False), ("bronze", "RRRLLL", pB, True)):
    tl, Ml, Mbl, fx, ws = moser(word, p, unit=unit, curved=False)
    tc, Mc, Mbc, _, _ = moser(word, p, unit=unit, curved=not CONTROL)
    out3[nm] = (mp.nstr(mp.re(tl), 12), fx, all(mp.im(w) > 0 for w in ws), Ml, Mbl, Mc, Mbc)
small = lambda z_, e: abs(z_) < mp.mpf(10) ** (-e)
tiny = lambda z_: "below 10^-45" if small(z_, 45) else mp.nstr(z_, 12)
show("E3 at the Im w > 0 fixed points of RL, RRLL, RRRLLL (Wirtinger mixed derivatives at 0, xi-eta jet; RRRLLL in the unit-norm "
     "basis): tr J; fixed (residual below 1e-50); d^2/(dxi deta) and d^2/(dxi deta-bar) of V_per o Phi_lin; the same for "
     "V_per o Phi; and sil_lin against ln 2 (276 - 52 i)",
     {nm: (v[0], bool(v[1] < 1e-50), v[2], tiny(v[3]), tiny(v[4]), tiny(v[5]), tiny(v[6])) for nm, v in out3.items()} | {
      "sil_lin - ln2 (276 - 52i)": tiny(out3["silver"][3] - mp.log(2) * (276 - 52j))},
     out3["gold"][0] == "5.0" and out3["silver"][0] == "18.0" and all(small(out3["gold"][i], 45) for i in (5, 6)) and
     small(out3["silver"][3] - mp.log(2) * (276 - 52j), 45) and all(small(out3["silver"][i], 45) for i in (5, 6)) and
     max(abs(out3["bronze"][3]), abs(out3["bronze"][4])) > 1 and all(small(out3["bronze"][i], 45) for i in (5, 6)))
sys.exit(0 if not CONTROL else (1 if not ok else 0))
