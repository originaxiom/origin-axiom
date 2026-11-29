#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0106 (refiles Q0094, Q0063): an own recomputation from the card's definitions, sharing nothing with the
producer's code (the integer search is this seat's own from Q0063, the X_omega quadrature its own from Q0083).
  I x^2 + y^2 + z^2 = xyz: a reduced point (largest |coordinate| not lowered by its Vieta move) has its two smaller
    |coordinates| X <= Y with X^2 >= (X - 2) Y^2 or x = y = 0, so X <= 3; the reduced points are found by a finite search,
    which makes the descent statement one over all Z^3. Beside it the solutions with |coordinates| <= 400: sign classes,
    |g v| = g |v|, the ends of the descent, R^-1 L on them.
  W the Jacobians at (3,3,3) as written: diag(U^dag W_+ U), eig(W_pm), exactly.
  D lam_Mark^2 by the substitution; the Wick self-energy as written on the ansatz G = a I + b (J - I): G_iso = 2 I at
    lam^2 = 1/8, the bifurcation (d F_off / d b = 0 along the isotropic branch), the second solution at lam^2 = 1/8, t = b/a
    against the quintic, g_0/g_2, positive-definiteness.
  C 2I (120 unit quaternions), kappa, S_-2, the two-body fractions over S_-2^2 and the three-body counts over S_-2^3.
  X the even shells e_q on X_omega, z = Omega_LR^-1 int_{i inf}^w eta^4 as now written: the Gram matrix's diagonal and
    off-diagonal, G_ev[1,1] = G_ev[2,2], G_ev[0,0]/G_ev[1,1].
  S the m004 spinor as written: |psi|^2 against t^2 exp(-4 pi |mu| t), its maximum, 2 sqrt(3)/pi.
    python3 relays/claims/banking/q0106_own.py                  the decisive run
    python3 relays/claims/banking/q0106_own.py --plant-oneside  the failing control: the distinct-index constraint dropped
                                                                for (b, e, f), which must move lam_bif^2 off 1/8
Exit 0 when every recomputed value comes out as the card states; 1 otherwise."""
import sys
from itertools import permutations, product
from collections import Counter
from fractions import Fraction
from math import isqrt
import numpy as np
import sympy as sp
import mpmath as mp

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-oneside"]):
    print("usage: no argument, or --plant-oneside"); sys.exit(2)
PLANT = ARGS == ["--plant-oneside"]
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False

# I
def roots_z(x, y):
    disc = (x * y) ** 2 - 4 * (x * x + y * y)
    if disc < 0:
        return []
    r = isqrt(disc)
    if r * r != disc:
        return []
    return sorted({(x * y + r) // 2, (x * y - r) // 2} & {z for z in ((x * y + r) // 2, (x * y - r) // 2) if (x * y + r) % 2 == 0})
reduced = set()
for x in range(-3, 4):                      # the two smaller |coordinates| are at most 3 (X <= 3, Y^2 <= X^2/(X - 2))
    for y in range(-9, 10):
        for z in roots_z(x, y):
            v = (x, y, z)
            a = sorted(v, key=abs)
            zz = a[2]; other = a[0] * a[1] - zz
            if abs(other) >= abs(zz):
                reduced.add(tuple(sorted(v)))
L = lambda v: (v[0], v[2], v[0] * v[2] - v[1]); R = lambda v: (v[2], v[1], v[1] * v[2] - v[0])
Li = lambda v: (v[0], v[0] * v[1] - v[2], v[1]); Ri = lambda v: (v[0] * v[1] - v[2], v[1], v[0])
ab = lambda v: tuple(abs(c) for c in v)
B = 400
sols = sorted({(x, y, z) for x in range(-B, B + 1) for y in range(-B, B + 1) for z in roots_z(x, y) if abs(z) <= B})
negs = Counter(sum(c < 0 for c in v) for v in sols)
equiv_err = sum(ab(g(v)) != g(ab(v)) for v in sols for g in (L, R, Li, Ri))
def descend(v):
    while True:
        best = min((g(v) for g in (L, R, Li, Ri)), key=lambda u: sum(map(abs, u)))
        if sum(map(abs, best)) >= sum(map(abs, v)):
            return v
        v = best
ends = Counter(descend(v) for v in sols if v != (0, 0, 0) and any(c < 0 for c in v))
three = [(3, -3, -3), (-3, 3, -3), (-3, -3, 3)]
cyc = [three[0]]
for _ in range(3):
    cyc.append(Ri(L(cyc[-1])))
show("I the reduced points (sorted, over all Z^3); solutions with |coordinates| <= 400 by number of negative entries; "
     "|g v| != g |v| count; the ends of the mixed-sign descents; R^-1 L three times on (3,-3,-3)",
     (sorted(reduced), dict(sorted(negs.items())), equiv_err, dict(ends), cyc),
     reduced == {(0, 0, 0), (3, 3, 3), (-3, -3, 3)} and set(negs) == {0, 2} and equiv_err == 0 and set(ends) == set(three)
     and set(cyc[:3]) == set(three) and cyc[3] == cyc[0])

# W
x, y, z = sp.symbols("x y z")
dL = sp.Matrix([[1, 0, 0], [0, 0, 1], [z, -1, x]]); dR = sp.Matrix([[0, 0, 1], [0, 1, 0], [-1, z, y]])
dLi = sp.Matrix([[1, 0, 0], [y, x, -1], [0, 1, 0]]); dRi = sp.Matrix([[y, x, -1], [0, 1, 0], [1, 0, 0]])
at = {x: 3, y: 3, z: 3}
Wp = (dL + dR).subs(at); Wpm = (dL + dR + dLi + dRi).subs(at)
om = sp.Rational(-1, 2) + sp.sqrt(3) * sp.I / 2
U = sp.Matrix([[1, 1, 1], [1, om, om ** 2], [1, om ** 2, om]]) / sp.sqrt(3)
diag = [sp.nsimplify(sp.simplify(sp.expand_complex(sp.expand((U.H * Wp * U)[i, i])))) for i in range(3)]
eigs = sorted(Wpm.eigenvals().keys(), key=lambda e: float(e))
show("W diag(U^dag W_+(3,3,3) U); eig(W_pm(3,3,3))", ([str(d) for d in diag], [str(e) for e in eigs]),
     diag == [sp.Rational(14, 3), sp.Rational(5, 3), sp.Rational(5, 3)] and eigs == [2, 6, 8])

# D
X0, X1, X2 = sp.symbols("X0 X1 X2")
sub = sp.expand((X0 / sp.sqrt(2)) ** 2 + (X1 / sp.sqrt(2)) ** 2 + (X2 / sp.sqrt(2)) ** 2 - (X0 / sp.sqrt(2)) * (X1 / sp.sqrt(2)) * (X2 / sp.sqrt(2)))
lam_mark = -sub.coeff(X0 * X1 * X2)
a, b, l2 = sp.symbols("a b l2")
J3 = sp.ones(3, 3); I3 = sp.eye(3)
Gm = a * I3 + b * (J3 - I3)
def Sigma(G):
    S = sp.zeros(3, 3)
    for i in range(3):
        for j in range(3):
            tot = 0
            for c, d, e, f in product(range(3), repeat=4):
                if len({i, c, d}) == 3 and (PLANT or len({j, e, f}) == 3):
                    tot += G[c, e] * G[d, f]
            S[i, j] = l2 / 2 * tot
    return S
Sg = Sigma(Gm).applyfunc(sp.expand)
g0, g2 = a + 2 * b, a - b
Ginv = (J3 / 3) / g0 + (I3 - J3 / 3) / g2
F = (Ginv - I3 + Sg).applyfunc(sp.simplify)
Fd, Fo = sp.together(F[0, 0]), sp.together(F[0, 1])
iso = sp.simplify(F.subs({a: 2, b: 0, l2: sp.Rational(1, 8)}))
iso_ok = iso == sp.zeros(3, 3)
# the isotropic branch: F_d(a, 0) = 0 gives l2(a); bifurcation where d F_off / d b vanishes on it
l2_of_a = sp.solve(sp.numer(sp.together(Fd.subs(b, 0))), l2)[0]
dFo = sp.simplify(sp.diff(Fo, b).subs(b, 0).subs(l2, l2_of_a))
bif_a = [r for r in sp.solve(sp.numer(sp.together(dFo)), a) if r.is_real and r > 0]
bif_l2 = sorted({sp.nsimplify(sp.simplify(l2_of_a.subs(a, r))) for r in bif_a}, key=lambda e: float(e))
sols2 = []
for a0 in (1.0, 1.5, 2.5, 3.0):
    for b0 in (0.1, 0.3, 0.5, -0.3):
        try:
            s_ = sp.nsolve([sp.numer(Fd).subs(l2, sp.Rational(1, 8)), sp.numer(Fo).subs(l2, sp.Rational(1, 8))], [a, b], [a0, b0], prec=30)
        except Exception:
            continue
        A_, B_ = float(s_[0]), float(s_[1])
        if abs(B_) > 1e-8 and A_ + 2 * B_ > 0 and A_ - B_ > 0:
            sols2.append((round(A_, 12), round(B_, 12)))
sols2 = sorted(set(sols2))
tq = sp.symbols("tq")
quint = sp.Poly(3 * tq ** 5 + tq ** 4 - 13 * tq ** 3 - 15 * tq ** 2 - 4 * tq + 1, tq)
qroot = [float(r) for r in quint.real_roots() if 0 < float(r) < 1]
tstar = sols2[0][1] / sols2[0][0] if sols2 else None
ratio = (1 + 2 * tstar) / (1 - tstar) if tstar is not None else None
show("D lam_Mark^2; G_iso = 2 I solves at lam^2 = 1/8; bifurcation lam^2 off the isotropic branch; positive-definite b != 0 "
     "solutions at lam^2 = 1/8 (a, b); t = b/a; the quintic's root in (0, 1); g_0/g_2",
     (str(lam_mark ** 2), iso_ok, [str(e) for e in bif_l2], sols2, "%.13f" % tstar if tstar else None,
      ["%.13f" % r for r in qroot], "%.6f" % ratio if ratio else None),
     lam_mark ** 2 == sp.Rational(1, 8) and iso_ok and sp.Rational(1, 8) in bif_l2 and len(sols2) == 1 and
     abs(tstar - 0.1520597126166451) < 1e-10 and len(qroot) == 1 and abs(qroot[0] - tstar) < 1e-10 and abs(ratio - 1.537985) < 5e-7)

# C
phi = (1 + 5 ** 0.5) / 2
els = set()
for i in range(4):
    for s in (1, -1):
        q = [0.0] * 4; q[i] = s; els.add(tuple(q))
for sg in product((1, -1), repeat=4):
    els.add(tuple(0.5 * s for s in sg))
base = (0.0, 1.0, phi, 1 / phi)
for pm in permutations(range(4)):
    inv = sum(1 for i in range(4) for j in range(i + 1, 4) if pm[i] > pm[j])
    if inv % 2:
        continue
    for sg in product((1, -1), repeat=3):
        vals = [0.0, sg[0] * 1.0, sg[1] * phi, sg[2] / phi]
        q = [0.0] * 4
        for k in range(4):
            q[pm[k]] = vals[k] / 2
        els.add(tuple(round(c, 12) for c in q))
E = sorted({tuple(round(c, 12) for c in q) for q in els})
key = {q: i for i, q in enumerate(E)}
def qm(p, q):
    a1, b1, c1, d1 = p; a2, b2, c2, d2 = q
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)
nE = len(E)
MT = np.array([[key[tuple(round(c, 12) for c in qm(E[i], E[j]))] for j in range(nE)] for i in range(nE)])
tr = np.array([2 * q[0] for q in E])
def kappa(iA, iB):
    tA, tB, tAB = tr[iA], tr[iB], tr[MT[iA, iB]]
    return tA ** 2 + tB ** 2 + tAB ** 2 - tA * tB * tAB - 2
VALS = [("-2", -2), ("-phi", -phi), ("-1", -1), ("-1/phi", -1 / phi), ("0", 0), ("+1/phi", 1 / phi), ("+1", 1), ("+phi", phi), ("+2", 2)]
def classify(arr):
    out = np.full(arr.shape, -1)
    for k, (_, v) in enumerate(VALS):
        out[np.abs(arr - v) < 1e-9] = k
    return out
iA, iB = np.meshgrid(np.arange(nE), np.arange(nE), indexing="ij")
kap = kappa(iA, iB)
S2 = [(i, j) for i in range(nE) for j in range(nE) if abs(kap[i, j] + 2) < 1e-9]
SA = np.array([p[0] for p in S2]); SB = np.array([p[1] for p in S2])
A2 = MT[SA[:, None], SA[None, :]]; B2 = MT[SB[:, None], SB[None, :]]
c2 = classify(kappa(A2, B2))
two = {VALS[k][0]: Fraction(int((c2 == k).sum()), c2.size) for k in range(9)}
A3 = MT[A2[:, :, None], SA[None, None, :]]; B3 = MT[B2[:, :, None], SB[None, None, :]]
c3 = classify(kappa(A3, B3))
three = [Fraction(int((c3 == k).sum()), c3.size) * 225 for k in range(9)]
want2 = {"-2": Fraction(1, 15), "-phi": 0, "-1": 0, "-1/phi": Fraction(2, 15), "0": Fraction(2, 15), "+1/phi": 0,
         "+1": Fraction(2, 5), "+phi": Fraction(2, 15), "+2": Fraction(2, 15)}
show("C |2I|; |S_-2|; two-body fractions over S_-2^2; unclassified; three-body counts over S_-2^3 times 225",
     (nE, len(S2), {k: str(v) for k, v in two.items()}, int((c2 < 0).sum()) + int((c3 < 0).sum()), [str(v) for v in three]),
     nE == 120 and len(S2) == 120 and two == want2 and (c2 < 0).sum() == 0 and (c3 < 0).sum() == 0 and
     three == [18, 12, 6, 41, 38, 12, 51, 41, 6])

# X
K = 60
co = np.zeros(K + 1); co[0] = 1
for k in range(1, K + 1):
    for _ in range(4):
        co[k:] = co[k:] - co[:K + 1 - k]
ex = np.arange(K + 1) + 1 / 6
Fint = lambda w: np.tensordot(co / (2j * np.pi * ex), np.exp(2j * np.pi * np.multiply.outer(ex, w)), 1)
mob = lambda g, w: (g[0][0] * w + g[0][1]) / (g[1][0] * w + g[1][1])
Om = complex(Fint(mob(((2, 1), (1, 1)), 1j)) - Fint(1j))
I0 = -2 * complex(Fint(1j))
w3 = np.exp(2j * np.pi / 3)
def gram(nx, nt):
    gx, wx = np.polynomial.legendre.leggauss(nx); gt, wt = np.polynomial.legendre.leggauss(nt)
    Xg, Tg = np.meshgrid(gx / 2, (gt + 1) / 2, indexing="ij"); WW = np.outer(wx / 2, wt / 2)
    sq = np.sqrt(1 - Xg ** 2); V = sq / Tg; meas = WW / sq
    Gr = np.zeros((3, 3), dtype=complex)
    for k in range(6):
        zz = Fint(k + Xg + 1j * V) / Om
        tt = (2 / np.sqrt(3)) * zz.imag; ss = zz.real - tt / 2
        ph = (2 * np.pi * ss, 2 * np.pi * tt, -2 * np.pi * (ss + tt))
        e = [sum(w3 ** (q * a_) * np.cos(ph[a_]) for a_ in range(3)) / np.sqrt(3) for q in range(3)]
        for q in range(3):
            for q2 in range(3):
                Gr[q, q2] += np.sum(meas * np.conj(e[q]) * e[q2])
    return Gr
G1, G2 = gram(80, 80), gram(140, 140)
offd = max(abs(G2[a_, b_]) for a_ in range(3) for b_ in range(3) if a_ != b_)
show("X the even shells' Gram matrix on X_omega: its diagonal; the largest off-diagonal entry; |G[1,1] - G[2,2]|; G[0,0] / G[1,1]; "
     "the change between two quadratures",
     (["%.12f" % G2[i, i].real for i in range(3)], "%.1e" % offd, "%.1e" % abs(G2[1, 1] - G2[2, 2]),
      "%.6f" % (G2[0, 0].real / G2[1, 1].real), "%.1e" % np.abs(G1 - G2).max()),
     abs(G2[1, 1] - G2[2, 2]) < 1e-9 and abs(G2[0, 0].real / G2[1, 1].real - 5.131145) < 5e-7 and np.abs(G1 - G2).max() < 1e-8 and
     all(abs(G2[i, i].real - g) < 1e-9 for i, g in enumerate((9.04528562275560, 1.76282026429815, 1.76282026429815))) and offd < 1e-9)

# S
mu = 1 / (4 * mp.sqrt(3))
ts = [mp.mpf(k) / 10 for k in range(1, 60)]
amp = [t ** 3 * mp.besselk(-0.5, 2 * mp.pi * mu * t) ** 2 * 2 for t in ts]
prop = [amp[i] / (ts[i] ** 2 * mp.exp(-4 * mp.pi * mu * ts[i])) for i in range(len(ts))]
flat = float(max(prop) / min(prop) - 1)
tpk = mp.findroot(lambda t: mp.diff(lambda u: u ** 2 * mp.exp(-4 * mp.pi * mu * u), t), 1.0)
show("S |psi|^2 / (t^2 exp(-4 pi |mu| t)) constant (spread); the maximum of t^2 exp(-4 pi |mu| t); 2 sqrt(3)/pi",
     ("%.1e" % flat, "%.6f" % float(tpk), "%.6f" % float(2 * mp.sqrt(3) / mp.pi)),
     flat < 1e-12 and abs(float(tpk) - 1.102658) < 5e-7)
sys.exit(0 if ok else 1)
