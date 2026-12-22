#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0219 (the refile of Q0177), from the card's definitions and main's frozen census
presentations: my own Q0177 code, with parts (3) and (4) added. Standard library, numpy and sympy.

    python3 relays/claims/banking/code/sm2_Q0219_registers.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0219_registers.py --control  # omega_{1,0} read as +exp(-u) dx_1: the torsion is non-zero, exit 1

(1) The collar, symbolically: the torsion-free Cartan forms solved as a linear system (unique), Gamma_u = 0,
    Gamma_a = -(1/2) exp(-u) sigma_a sigma_3, D_cusp = i(sigma_3(d_u - 1) + exp(u) sigma.d) applied to a generic spinor,
    D_cusp(exp(u) Phi) = exp(u) D_flat Phi, the Lagrange identity for generic Phi_1, Phi_2, and on a torus mode k != 0
    the transfer matrix A = -2 pi i sigma_3 (k_1 sigma_1 + k_2 sigma_2) with A^2 = (2 pi |k|)^2, so the solutions are
    exp(+-2 pi |k| exp(u)), one of them L^2.
(2) The registers: the presentations inlined on the card against data/census/census_le6_one_cusped.json (main, SHA-256
    217e996c...); every parabolic surjection pi_1 -> SL(2, F_25), F_25 = F_5[d]/(d^2 - 2), found by taking a over the
    conjugacy-class representatives of SL(2, F_25) and b over all 15600 elements (vectorised); surjectivity by closure
    past 600 elements (the largest proper subgroup, a Borel, has order 600); m_hom = mer^x lon^y with Bezout winding 1,
    l_hom = mer^(-w_lon) lon^(w_mer); (eps_m, eps_l, v) and the card's d_0 on sheet 0 and sheet 1, from its recipe
    (weil_weights, planes, spin_weights, periph, odd, d_0 = max(#(0, 10), #(10, 10))). D_5 surjections are counted
    by every pair of elements of D_5 that satisfies the relator and generates D_5.
(3) O_27: the 72-point orbit of (1, 1, 1) mod 9 under C(x,y,z) = (y,z,x), sigma(x,y,z) = (3yz - x, z, y); G_3 of order 216; H_3 = Stab(1,1,1)
    of order 3, fixing Fix(C) pointwise. W_6(B_j) e_x = sum chi_j(r(gx)^-1 g r(x)) e_gx over the six steps, for three seeded random coset sections
    and both generators of H_3; 7 I - W_6(B_j), exactly over Q(omega) (Fractions): hermitian, 3 x 3 Schur complement on Fix(C) after eliminating the
    69 others, leading minors positive, W_tri = S_01 S_12 S_20. (The card's "r(p) = id on Fix(C)" cannot hold at (4,4,4) and (7,7,7), where
    r(p)(1,1,1) = p; W_tri does not depend on the section, so nothing rests on it.)
(4) The model collar -i sigma_3 (x) I_8 d_u on [0, 1], psi_-(0) = psi_+(0), psi_-(1) = U_k psi_+(1): zero modes are constants, kernel dimension 8 - rank(U_k - I).
"""
import json, hashlib, pathlib, sys
from itertools import product
import numpy as np
import sympy as sp

CONTROL = "--control" in sys.argv
ok = {}
# ---------------------------------------------------------------- (1) the collar
u, x1, x2 = sp.symbols("u x1 x2", real=True)
X = (u, x1, x2)
E = [sp.Matrix([1, 0, 0]), sp.Matrix([0, sp.exp(-u), 0]), sp.Matrix([0, 0, sp.exp(-u)])]       # e^a in (du, dx1, dx2)
def d1(al): return sp.Matrix(3, 3, lambda i, j: sp.diff(al[j], X[i]) - sp.diff(al[i], X[j]))
def wedge(al, be): return sp.Matrix(3, 3, lambda i, j: al[i] * be[j] - al[j] * be[i])
w = {}
unk = []
for a_ in range(3):
    for b_ in range(a_ + 1, 3):
        cs = sp.symbols("w%d%d_0:3" % (a_, b_)); unk += cs; w[(a_, b_)] = sp.Matrix(cs); w[(b_, a_)] = -sp.Matrix(cs)
for a_ in range(3): w[(a_, a_)] = sp.zeros(3, 1)
eqs = []
for a_ in range(3):
    T = d1(E[a_]) + sum((wedge(w[(a_, b_)], E[b_]) for b_ in range(3)), sp.zeros(3, 3))
    eqs += [T[i, j] for i in range(3) for j in range(i + 1, 3)]
sol = sp.solve(eqs, unk, dict=True)
card = {(1, 0): sp.Matrix([0, (1 if CONTROL else -1) * sp.exp(-u), 0]), (2, 0): sp.Matrix([0, 0, -sp.exp(-u)]), (1, 2): sp.zeros(3, 1)}
def wsol(a_, b_):
    return w[(a_, b_)].subs(sol[0]) if len(sol) == 1 else None
ok["Cartan"] = len(sol) == 1 and all(sp.simplify(wsol(a_, b_) - card[(a_, b_)]) == sp.zeros(3, 1) for a_, b_ in card)
s1, s2, s3 = sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])
sig = [s3, s1, s2]
om = {}
for a_ in range(3):
    for b_ in range(3):
        om[(a_, b_)] = card[(a_, b_)] if (a_, b_) in card else (-card[(b_, a_)] if (b_, a_) in card else sp.zeros(3, 1))
Gam = [sum((om[(a_, b_)][mu] * sig[a_] * sig[b_] for a_ in range(3) for b_ in range(3)), sp.zeros(2, 2)) / 4 for mu in range(3)]
ok["Gamma"] = (sp.simplify(Gam[0]) == sp.zeros(2, 2) and sp.simplify(Gam[1] + sp.exp(-u) * s1 * s3 / 2) == sp.zeros(2, 2)
               and sp.simplify(Gam[2] + sp.exp(-u) * s2 * s3 / 2) == sp.zeros(2, 2))
f, g = sp.Function("f")(u, x1, x2), sp.Function("g")(u, x1, x2)
Psi = sp.Matrix([f, g]); Einv = [1, sp.exp(u), sp.exp(u)]
def Dcusp(P): return sp.I * sum((sig[a_] * Einv[a_] * (P.diff(X[a_]) + Gam[a_] * P) for a_ in range(3)), sp.zeros(2, 1))
def Dcard(P): return sp.I * (s3 * (P.diff(u) - P) + sp.exp(u) * (s1 * P.diff(x1) + s2 * P.diff(x2)))
def Dflat(P): return sp.I * (s3 * P.diff(u) + sp.exp(u) * (s1 * P.diff(x1) + s2 * P.diff(x2)))
ok["D_cusp"] = sp.simplify(Dcusp(Psi) - Dcard(Psi)) == sp.zeros(2, 1)
ok["flattening"] = sp.simplify(Dcard(sp.exp(u) * Psi) - sp.exp(u) * Dflat(Psi)) == sp.zeros(2, 1)
ph = [sp.Function(n)(u, x1, x2) for n in ("p1", "q1", "p2", "q2", "p3", "q3", "p4", "q4")]
P1 = sp.Matrix([ph[0] + sp.I * ph[1], ph[2] + sp.I * ph[3]]); P2 = sp.Matrix([ph[4] + sp.I * ph[5], ph[6] + sp.I * ph[7]])
ip = lambda A, B: (A.H * B)[0, 0]
lhs = ip(Dflat(P1), P2) - ip(P1, Dflat(P2))
rhs = (-sp.I * sp.diff(ip(P1, s3 * P2), u) - sp.I * sp.exp(u) * (sp.diff(ip(P1, s1 * P2), x1) + sp.diff(ip(P1, s2 * P2), x2)))
ok["Lagrange"] = sp.expand(lhs - rhs) == 0
k1, k2 = sp.symbols("k1 k2", real=True)
A = -2 * sp.pi * sp.I * s3 * (k1 * s1 + k2 * s2)
ok["modes"] = sp.simplify(A * A - 4 * sp.pi ** 2 * (k1 ** 2 + k2 ** 2) * sp.eye(2)) == sp.zeros(2, 2) and sp.simplify(A.trace()) == 0
print("(1) collar: unique torsion-free solution and the card's omega: %s; Gamma_u = 0, Gamma_a = -(1/2) e^-u sigma_a sigma_3: %s; D_cusp as the card: %s;"
      " D_cusp(e^u Phi) = e^u D_flat Phi: %s; Lagrange identity: %s; A^2 = (2 pi |k|)^2, trace 0: %s"
      % (ok["Cartan"], ok["Gamma"], ok["D_cusp"], ok["flattening"], ok["Lagrange"], ok["modes"]))
# ---------------------------------------------------------------- (2) the registers
ROOT = pathlib.Path(__file__).resolve().parents[4]
raw = (ROOT / "data" / "census" / "census_le6_one_cusped.json").read_bytes()
sha_ok = hashlib.sha256(raw).hexdigest() == "217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d"
MAN = {m["name"]: m for m in json.loads(raw)["manifolds"] if m["name"] in ("m004", "m015", "s447")}
inline = {"m004": ("aaabABBAb", "ab", "aBAbABab"), "m015": ("abbAAbbaBBB", "bA", "abbAAAbb"), "s447": ("aabbbbaabbbbABBBAbbbb", "Ba", "bbbaaabbbb")}
ok["inputs"] = sha_ok and all((MAN[n]["relators"][0], MAN[n]["meridian"], MAN[n]["longitude"]) == inline[n] for n in inline)
def letters(wd): return [(c.lower(), 1 if c.islower() else -1) for c in wd]
# F_25 = F_5[d]/(d^2 - 2): element (a0, a1) <-> a0 + 5 a1
def kmul(a, b): return ((a[0] * b[0] + 2 * a[1] * b[1]) % 5, (a[0] * b[1] + a[1] * b[0]) % 5)
els = [(i % 5, i // 5) for i in range(25)]
enc = lambda a: a[0] + 5 * a[1]
MT = np.array([[enc(kmul(a, b)) for b in els] for a in els], dtype=np.int64)
AT = np.array([[enc(((a[0] + b[0]) % 5, (a[1] + b[1]) % 5)) for b in els] for a in els], dtype=np.int64)
NEG = np.array([enc(((-a[0]) % 5, (-a[1]) % 5)) for a in els], dtype=np.int64)
ONE, ZERO = enc((1, 0)), 0
SL = np.array([m for m in product(range(25), repeat=4) if AT[MT[m[0], m[3]], NEG[MT[m[1], m[2]]]] == ONE], dtype=np.int64)
assert len(SL) == 15600
def mmul(X, Y):    # rows (a, b, c, d), broadcast
    return np.stack([AT[MT[X[..., 0], Y[..., 0]], MT[X[..., 1], Y[..., 2]]], AT[MT[X[..., 0], Y[..., 1]], MT[X[..., 1], Y[..., 3]]],
                     AT[MT[X[..., 2], Y[..., 0]], MT[X[..., 3], Y[..., 2]]], AT[MT[X[..., 2], Y[..., 1]], MT[X[..., 3], Y[..., 3]]]], axis=-1)
def minv(X): return np.stack([X[..., 3], NEG[X[..., 1]], NEG[X[..., 2]], X[..., 0]], axis=-1)
key = lambda m: int(m[0]) * 15625 + int(m[1]) * 625 + int(m[2]) * 25 + int(m[3])
# conjugacy classes, by conjugating with all of SL
seen = np.zeros(25 ** 4, dtype=bool); reps = []
SLinv = minv(SL)
for m in SL:
    if seen[key(m)]: continue
    C = mmul(mmul(SL, np.broadcast_to(m, SL.shape)), SLinv)
    seen[C[:, 0] * 15625 + C[:, 1] * 625 + C[:, 2] * 25 + C[:, 3]] = True; reps.append(m)
def evalw(wd, A_, B_):
    R = np.broadcast_to(np.array([ONE, ZERO, ZERO, ONE]), B_.shape).copy()
    Ai, Bi = minv(A_), minv(B_)
    for c, s in letters(wd):
        R = mmul(R, (A_ if s == 1 else Ai) if c == "a" else (B_ if s == 1 else Bi))
    return R
def mpow(Mx, n):
    R = np.array([ONE, ZERO, ZERO, ONE]); B_ = Mx if n >= 0 else minv(Mx)
    for _ in range(abs(n)): R = mmul(R, B_)
    return R
def surjective(gs):
    G = {key(np.array([ONE, ZERO, ZERO, ONE]))}; fr = [np.array([ONE, ZERO, ZERO, ONE])]
    while fr and len(G) <= 600:
        nx = []
        for x_ in fr:
            for g_ in gs:
                y_ = mmul(x_, g_); ky = key(y_)
                if ky not in G: G.add(ky); nx.append(y_)
        fr = nx
    return len(G) > 600
def tr(Mx): return AT[Mx[0], Mx[3]]
TWO, MTWO = enc((2, 0)), enc((3, 0))
def winding(m):
    R = m["relators"][0]; ra = sum(e for c, e in letters(R) if c == "a"); rb = sum(e for c, e in letters(R) if c == "b")
    al = {"a": -rb, "b": ra}
    aw = lambda wd: sum(al[c] * e for c, e in letters(wd))
    if aw(m["meridian"]) < 0: al = {k: -v for k, v in al.items()}
    return aw(m["meridian"]), aw(m["longitude"])
def bezout(p, q):
    for x_ in range(-abs(q) - 1, abs(q) + 2):
        for y_ in range(-abs(p) - 1, abs(p) + 2):
            if p * x_ + q * y_ == 1: return x_, y_
# the card's recipe
def neg(a): return ((-a[0]) % 5, (-a[1]) % 5)
w_reps = sorted({min(x_, neg(x_)) for x_ in els})
weil = [((2 * kmul(x_, x_)[0]) % 5, (2 * kmul(x_, x_)[1]) % 5) for x_ in w_reps]
planes = sorted({min(y_, neg(y_)) for y_ in weil if y_ != (0, 0)})
spin_w = [((3 * sum(s_ * y_[0] for s_, y_ in zip(sv, planes))) % 5, (3 * sum(s_ * y_[1] for s_, y_ in zip(sv, planes))) % 5)
          for sv in product((-1, 1), repeat=6)]
recipe_ok = (w_reps == [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (2, 0), (2, 1), (2, 2), (2, 3), (2, 4)]
             and weil == [(0, 0), (4, 0), (1, 0), (2, 0), (1, 4), (3, 3), (3, 2), (1, 1), (3, 0), (2, 3), (4, 1), (4, 4), (2, 2)]
             and planes == [(1, 0), (1, 1), (1, 4), (2, 0), (2, 2), (2, 3)] and len(spin_w) == 64)
def d0(eps_m, eps_l, v, sheet):
    periph = lambda y_: ((8 * y_[0]) % 20, (8 * (v[0] * y_[0] + 2 * v[1] * y_[1])) % 20)
    smz, slz = (10 if eps_m == -1 else 0), (10 if eps_l == -1 else 0)
    odd = [((pm + smz + sg * 5 * sheet) % 20, (pl + slz) % 20) for y_ in spin_w for (pm, pl) in [periph(y_)] for sg in (-1, 1)]
    return max(odd.count((0, 10)), odd.count((10, 10))), len(odd)
D5 = [p for p in product(range(5), repeat=5) if sorted(p) == list(range(5))]
D5 = [p for p in D5 if all(((p[(i + 1) % 5] - p[i]) % 5) == ((p[1] - p[0]) % 5) for i in range(5)) or
      all(((p[(i + 1) % 5] - p[i]) % 5) == ((p[0] - p[1]) % 5) for i in range(5))]
pm_ = lambda p, q: tuple(q[p[i]] for i in range(5))
pinv = lambda p: tuple(sorted(range(5), key=lambda i: p[i]))
def gen_d5(g_, h_):
    G = {tuple(range(5))}; fr = [tuple(range(5))]
    while fr:
        nx = [pm_(x_, y_) for x_ in fr for y_ in (g_, h_) if pm_(x_, y_) not in G]
        for y_ in nx: G.add(y_)
        fr = list(set(nx))
    return len(G)
reg = {}
for name in ("m004", "m015", "s447"):
    m = MAN[name]; R = m["relators"][0]
    nd5 = 0
    for g_ in D5:
        for h_ in D5:
            x_ = tuple(range(5))
            for c, s in letters(R): y_ = g_ if c == "a" else h_; x_ = pm_(x_, y_ if s == 1 else pinv(y_))
            if x_ == tuple(range(5)) and gen_d5(g_, h_) == 10: nd5 += 1
    wm, wl = winding(m); bx, by = bezout(wm, wl)
    found = {}; nsurj = 0
    for a_ in reps:
        Aa = np.broadcast_to(a_, SL.shape)
        Rv = evalw(R, Aa, SL)
        hit = np.nonzero((Rv[:, 0] == ONE) & (Rv[:, 1] == ZERO) & (Rv[:, 2] == ZERO) & (Rv[:, 3] == ONE))[0]
        for i in hit:
            b_ = SL[i]
            Mm = evalw(m["meridian"], a_[None, :], b_[None, :])[0]; Ll = evalw(m["longitude"], a_[None, :], b_[None, :])[0]
            mh = mmul(mpow(Mm, bx), mpow(Ll, by)); lh = mmul(mpow(Mm, -wl), mpow(Ll, wm))
            if tr(mh) not in (TWO, MTWO) or tr(lh) not in (TWO, MTWO): continue
            if not surjective([a_, b_]): continue
            nsurj += 1
            em = 1 if tr(mh) == TWO else -1; el = 1 if tr(lh) == TWO else -1
            Nm = np.array([AT[MT[enc((em % 5, 0)), mh[j]], NEG[[ONE, ZERO, ZERO, ONE][j]]] for j in range(4)])
            Nl = np.array([AT[MT[enc((el % 5, 0)), lh[j]], NEG[[ONE, ZERO, ZERO, ONE][j]]] for j in range(4)])
            j0 = next(j for j in range(4) if Nm[j] != ZERO)
            v = next(els[c] for c in range(25) if all(MT[c, Nm[j]] == Nl[j] for j in range(4)))
            key_ = (em, el, v)
            found[key_] = found.get(key_, 0) + 1
    regs = {}
    for (em, el, v), n in found.items():
        regs[(em, el, v)] = (n, d0(em, el, v, 0), d0(em, el, v, 1) if nd5 else None)
    reg[name] = dict(nd5=nd5, wind=(wm, wl), nsurj=nsurj, regs=regs)
    print("(2) %s: winding %s; D_5 surjections %d; parabolic SL(2, F_25) surjections (a over %d class representatives) %d; by (eps_m, eps_l, v):"
          " (count, (d_0, #odd) on sheet 0, on sheet 1) %s" % (name, (wm, wl), nd5, len(reps), nsurj,
                                                               {k: v_ for k, v_ in sorted(regs.items())}))
def dset(name, sheet): return sorted({r[1 + sheet][0] for r in reg[name]["regs"].values()}) if reg[name]["regs"] else []
ok["recipe"] = recipe_ok and all(r[1][1] == 128 for n in reg for r in reg[n]["regs"].values())
ok["D_5"] = reg["m004"]["nd5"] > 0 and reg["s447"]["nd5"] > 0 and reg["m015"]["nd5"] == 0
ok["[8] -> [0]"] = (all(reg[n]["nsurj"] > 0 for n in reg) and dset("m004", 0) == [8] and dset("s447", 0) == [8] and dset("m015", 0) == [8]
                    and dset("m004", 1) == [0] and dset("s447", 1) == [0])
print("DECISIVE: (1) the collar's Cartan connection is the unique torsion-free one and is the card's, Gamma_u = 0, Gamma_a = -(1/2) e^-u"
      " sigma_a sigma_3, the half-density flattening, the Lagrange identity and the +-2 pi |k| e^u branches: %s"
      % all(ok[k] for k in ("Cartan", "Gamma", "D_cusp", "flattening", "Lagrange", "modes")))
print("DECISIVE: (2) the inlined presentations are main's: %s; D_5 surjections on m004 and s447, none on m015: %s; the card's recipe"
      " gives d_0 = 8 on sheet 0 for every parabolic SL(2, F_25) surjection of m004, m015, s447 and d_0 = 0 on sheet 1 for m004, s447: %s"
      % (ok["inputs"] and ok["recipe"], ok["D_5"], ok["[8] -> [0]"]))
# ---------------------------------------------------------------- (3) the Schur complement on Fix(C)
import random
from fractions import Fraction as Fr
C_ = lambda v: (v[1], v[2], v[0]); sg_ = lambda v: ((3 * v[1] * v[2] - v[0]) % 9, v[2], v[1])
O27 = {(1, 1, 1)}; st_ = [(1, 1, 1)]
while st_:
    v_ = st_.pop()
    for f_ in (C_, sg_):
        u_ = f_(v_)
        if u_ not in O27: O27.add(u_); st_.append(u_)
O27 = sorted(O27); ix_ = {v_: i for i, v_ in enumerate(O27)}
cp, sp_ = (tuple(ix_[f_(v_)] for v_ in O27) for f_ in (C_, sg_))
o_ = lambda p_, q_: tuple(p_[i] for i in q_)                             # p after q
inv_ = lambda p_: tuple(int(i) for i in np.argsort(p_))
E_ = tuple(range(len(O27))); G3 = {E_}; st_ = [E_]
while st_:
    g_ = st_.pop()
    for f_ in (cp, sp_):
        h_ = o_(f_, g_)
        if h_ not in G3: G3.add(h_); st_.append(h_)
o1 = ix_[(1, 1, 1)]; H3 = [g_ for g_ in G3 if g_[o1] == o1]
FIX = [ix_[v_] for v_ in ((1, 1, 1), (4, 4, 4), (7, 7, 7))]
Lp, Rp, Xp = o_(sp_, o_(cp, cp)), o_(sp_, cp), o_(cp, o_(sp_, cp)); WG = [Lp, inv_(Lp), Rp, inv_(Rp), Xp, inv_(Xp)]
ok["O_27"] = (len(O27) == 72 and len(G3) == 216 and len(H3) == 3 and cp in H3 and all(g_[f_] == f_ for g_ in H3 for f_ in FIX) and len(set(WG)) == 6
              and sorted(i for i in range(72) if cp[i] == i) == sorted(FIX) and all((x_ * x_ + y_ * y_ + z_ * z_ - 3 * x_ * y_ * z_) % 9 == 0 for x_, y_, z_ in O27))
# Q(omega): pairs (p, q) = p + q omega, omega^2 = -1 - omega
qm = lambda a_, b_: (a_[0] * b_[0] - a_[1] * b_[1], a_[0] * b_[1] + a_[1] * b_[0] - a_[1] * b_[1])
qs = lambda a_, b_: (a_[0] - b_[0], a_[1] - b_[1])
qc = lambda a_: (a_[0] - a_[1], -a_[1])
def qi(a_): n_ = a_[0] ** 2 - a_[0] * a_[1] + a_[1] ** 2; c_ = qc(a_); return (c_[0] / n_, c_[1] / n_)
OM = [(Fr(1), Fr(0)), (Fr(0), Fr(1)), (Fr(-1), Fr(-1))]; Q0 = (Fr(0), Fr(0))
def schur(j_, h_, seed_):
    rng_ = random.Random(seed_); by = [[] for _ in O27]
    for g_ in sorted(G3): by[g_[o1]].append(g_)
    r_ = [rng_.choice(b_) for b_ in by]; ri = [inv_(g_) for g_ in r_]; ex = {E_: 0, h_: 1, o_(h_, h_): 2}
    M_ = [[(Fr(7), Fr(0)) if a_ == b_ else Q0 for b_ in range(72)] for a_ in range(72)]
    for x_ in range(72):
        for g_ in WG:
            y_ = g_[x_]; M_[y_][x_] = qs(M_[y_][x_], OM[j_ * ex[o_(ri[y_], o_(g_, r_[x_]))] % 3])
    herm = all(M_[a_][b_] == qc(M_[b_][a_]) for a_ in range(72) for b_ in range(72))
    order_ = [i for i in range(72) if i not in FIX] + FIX; M_ = [[M_[a_][b_] for b_ in order_] for a_ in order_]; pos = True
    for k_ in range(69):
        pv = M_[k_][k_]; pos &= pv[1] == 0 and pv[0] > 0; iv = qi(pv)       # pivots of the hermitian elimination
        for a_ in range(k_ + 1, 72):
            if M_[a_][k_] != Q0:
                f_ = qm(M_[a_][k_], iv); M_[a_] = [qs(M_[a_][b_], qm(f_, M_[k_][b_])) if b_ > k_ and M_[k_][b_] != Q0 else M_[a_][b_] for b_ in range(72)]
    S_ = [row[69:] for row in M_[69:]]
    m1 = S_[0][0]; m2 = qs(qm(S_[0][0], S_[1][1]), qm(S_[0][1], S_[1][0])); add_ = lambda a_, b_: (a_[0] + b_[0], a_[1] + b_[1])
    T_ = qm(qm(S_[0][1], S_[1][2]), S_[2][0])
    d3 = qs(add_(qm(m2, S_[2][2]), add_(T_, qc(T_))), add_(qm(S_[0][0], qm(S_[1][2], S_[2][1])), qm(S_[1][1], qm(S_[0][2], S_[2][0]))))
    return herm, pos and all(x_[1] == 0 and x_[0] > 0 for x_ in (m1, m2, d3)), T_
hgen = [g_ for g_ in H3 if g_ != E_]
RES = {(j_, a_, sd): schur(j_, hgen[a_], sd) for j_ in (0, 1, 2) for a_, sd in ((0, 1), (0, 2), (1, 3))}
TRI = {j_: {RES[k_][2] for k_ in RES if k_[0] == j_} for j_ in (0, 1, 2)}
ok["Schur"] = all(v_[0] and v_[1] for v_ in RES.values()) and all(len(TRI[j_]) == 1 for j_ in TRI)
ok["W_tri"] = TRI[1] == TRI[2] and all(next(iter(TRI[j_]))[1] == 0 and next(iter(TRI[j_]))[0] != 0 for j_ in TRI)
print("(3) O_27: 72 points, |G_3| = 216, |H_3| = 3 %s; W_tri(B_j), three sections each: %s" % (ok["O_27"], {j_: ["%.6e, omega part %s" % (float(t_[0]), t_[1]) for t_ in TRI[j_]] for j_ in TRI}))
# ---------------------------------------------------------------- (4) the model collar
kers = [8 - sp.Matrix(sp.diag(*[e_ - 1 for e_ in U_])).rank() for U_ in ([1] * 8, [1] * 4 + [-1] * 4, [-1] * 8)]
ok["model collar"] = kers == [8, 4, 0]
print("(4) the model collar's kernels: %s" % kers)
print("DECISIVE: (3) 7 I - W_6(B_j) has a positive definite Schur complement on Fix(C) for j = 0, 1, 2, and W_tri is rational, non-zero, independent of the section and the same for B_1 and B_2: %s"
      % (ok["O_27"] and ok["Schur"] and ok["W_tri"]))
print("DECISIVE: (4) the model collar's zero modes number 8, 4, 0: %s" % ok["model collar"])
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every claim reproduces" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
