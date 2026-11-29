#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0106 (the refiling of Q0063 through Q0080 and Q0094). The sign equivariance and descent on x^2 + y^2 + z^2 = xyz; the
Jacobian sums W_+ and W_pm at (3,3,3); lam_Mark; the one-loop Wick self-energy and the S_4 -> S_3 ansatz; the 2I two- and three-body
collision distributions; the m004 zero-mode peak; the X_omega even-shell Gram matrix with I(w) from i infinity. numpy, sympy, mpmath, the standard library.

    python3 relays/claims/banking/code/sm2_Q0106_natural.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0106_natural.py --control  # the collision kappa shifted by +1: the channels must move
"""
import itertools, math, sys
from collections import Counter
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
import mpmath as mp
CONTROL = "--control" in sys.argv
ok = {}
# ---- descent
B = 400
L = lambda v: (v[0], v[2], v[0] * v[2] - v[1]); R = lambda v: (v[2], v[1], v[1] * v[2] - v[0])
Li = lambda v: (v[0], v[0] * v[1] - v[2], v[1]); Ri = lambda v: (v[0] * v[1] - v[2], v[1], v[0])
sols = set()
for x in range(-B, B + 1):
    for y in range(-B, B + 1):
        d = (x * y) ** 2 - 4 * (x * x + y * y)
        if d < 0: continue
        r = math.isqrt(d)
        if r * r != d or (x * y + r) % 2: continue
        for z in ((x * y + r) // 2, (x * y - r) // 2):
            if abs(z) <= B: sols.add((x, y, z))
sols.discard((0, 0, 0))
ab = lambda v: tuple(abs(t) for t in v)
errs = sum(1 for v in sols for g in (L, R, Li, Ri) if ab(g(v)) != g(ab(v)))
l1 = lambda v: sum(map(abs, v))
def descend(v):
    while True:
        u = min((g(v) for g in (L, R, Li, Ri)), key=l1)
        if l1(u) >= l1(v): return v
        v = u
ends = sorted({descend(v) for v in sols if any(t < 0 for t in v)})
cyc = [Ri(L(v)) for v in [(3, -3, -3), (-3, 3, -3), (-3, -3, 3)]]
print("DECISIVE: box %d: %d nonzero solutions, |g v| != g |v| %d times; mixed-sign descents end at %s, cycled by R^-1 L: %s"
      % (B, len(sols), errs, ends, sorted(cyc) == ends))
ok["descent"] = errs == 0 and ends == [(-3, -3, 3), (-3, 3, -3), (3, -3, -3)] and sorted(cyc) == ends
# ---- Jacobians at (3,3,3)
x, y, z = 3, 3, 3
dL = np.array([[1, 0, 0], [0, 0, 1], [z, -1, x]], float); dR = np.array([[0, 0, 1], [0, 1, 0], [-1, z, y]], float)
dLi = np.array([[1, 0, 0], [y, x, -1], [0, 1, 0]], float); dRi = np.array([[y, x, -1], [0, 1, 0], [1, 0, 0]], float)
w = complex(-0.5, math.sqrt(3) / 2)
U = np.array([[1, 1, 1], [1, w, w * w], [1, w * w, w]]) / math.sqrt(3)
dp = np.diag(U.conj().T @ (dL + dR) @ U).real
epm = sorted(np.linalg.eigvals(dL + dR + dLi + dRi).real)
print("DECISIVE: diag(U^dag W_+(3,3,3) U) = %s; eig W_pm(3,3,3) = %s" % ([round(t, 12) for t in dp], [round(t, 12) for t in epm]))
ok["jacobians"] = np.allclose(dp, [14 / 3, 5 / 3, 5 / 3]) and np.allclose(epm, [2, 6, 8])
# ---- lam_Mark and the Wick self-energy
a_, b_, lam2 = sp.symbols("a b lam2", real=True)
G = sp.Matrix(3, 3, lambda i, j: a_ if i == j else b_)
def Sigma(G):
    S = sp.zeros(3, 3)
    for A in range(3):
        for Bq in range(3):
            tot = 0
            for c, d in itertools.permutations([t for t in range(3) if t != A], 2):
                for e, f in itertools.permutations([t for t in range(3) if t != Bq], 2):
                    tot += G[c, e] * G[d, f]
            S[A, Bq] = lam2 / 2 * tot
    return S
lamM2 = sp.nsimplify((1 / sp.sqrt(2)) ** 6)
Sg = Sigma(G)
eqs = sp.simplify(G.inv() - (sp.eye(3) - Sg))
eq_d, eq_o = sp.simplify(eqs[0, 0]), sp.simplify(eqs[0, 1])
iso = [sp.simplify(e.subs({a_: 2, b_: 0, lam2: sp.Rational(1, 8)})) for e in (eq_d, eq_o)]
# linearise in b at the isotropic branch a(lam2): the bifurcation where d(eq_o)/db = 0
dob = sp.simplify(sp.diff(eq_o, b_).subs(b_, 0))
def iso_a(l2):      # the isotropic branch through G = 2 I: 1/a = 1 - l2 a^2
    return mp.findroot(lambda A: 1 / A - 1 + l2 * A ** 2, 2)
dob_f = sp.lambdify((a_, lam2), dob, "mpmath")
bif_at = abs(dob_f(2, mp.mpf(1) / 8)) < 1e-20
bif_near = min(abs(dob_f(iso_a(l2), l2)) for l2 in (mp.mpf("0.12"), mp.mpf("0.124"))) > 1e-4
bif = [sp.Rational(1, 8)] if bif_at and bif_near else []
# the broken branch at lam2 = 1/8
mp.mp.dps = 30
fd = sp.lambdify((a_, b_), eq_d.subs(lam2, sp.Rational(1, 8)), "mpmath"); fo = sp.lambdify((a_, b_), eq_o.subs(lam2, sp.Rational(1, 8)), "mpmath")
sol = None
for a0 in (1.5, 1.8, 2.2, 2.6):
    for b0 in (0.2, 0.3, 0.5):
        try:
            s_ = mp.findroot([lambda A, Bq: fd(A, Bq), lambda A, Bq: fo(A, Bq)], (a0, b0))
            if abs(s_[1]) > 1e-6 and s_[0] - s_[1] > 0 and s_[0] + 2 * s_[1] > 0: sol = s_; break
        except Exception:
            pass
    if sol is not None: break
t = sol[1] / sol[0] if sol is not None else None
quint = lambda t: 3 * t ** 5 + t ** 4 - 13 * t ** 3 - 15 * t ** 2 - 4 * t + 1
troot = mp.findroot(quint, 0.15)
print("DECISIVE: lam_Mark^2 = %s; G = 2 I solves G^-1 = I - Sigma(G) at lam^2 = 1/8: %s; the S_4 -> S_3 direction bifurcates off the "
      "isotropic branch at lam^2 = %s; the broken positive-definite solution at lam^2 = 1/8 has t = b/a = %s (quintic root %s), "
      "g_0/g_2 = %s" % (lamM2, all(e == 0 for e in iso), bif, mp.nstr(t, 13) if t is not None else None, mp.nstr(troot, 13),
      mp.nstr((1 + 2 * t) / (1 - t), 7) if t is not None else None))
ok["wick"] = lamM2 == sp.Rational(1, 8) and all(e == 0 for e in iso) and sp.Rational(1, 8) in bif and t is not None \
             and abs(t - troot) < 1e-12 and abs(troot - mp.mpf("0.1520597126166451")) < 1e-15 and abs((1 + 2 * t) / (1 - t) - mp.mpf("1.537985")) < 5e-7
# ---- 2I
phi = (1 + 5 ** 0.5) / 2
qs = set()
for s in itertools.product((1, -1), repeat=4):
    qs.add(tuple(0.5 * c for c in s))
for i in range(4):
    for s in (1, -1):
        q = [0, 0, 0, 0]; q[i] = s; qs.add(tuple(q))
even = [p for p in itertools.permutations(range(4)) if sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j]) % 2 == 0]
for s1, s2, s3 in itertools.product((1, -1), repeat=3):
    base = (0, s1 * 1, s2 * phi, s3 / phi)
    for p in even: qs.add(tuple(round(base[p[i]] / 2, 12) for i in range(4)))
Q = np.array(sorted(qs))
def qmul(p, q):
    a1, b1, c1, d1 = p; a2, b2, c2, d2 = q
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2, a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)
key = {tuple(np.round(q, 9)): i for i, q in enumerate(Q)}
n = len(Q)
T = np.array([[key[tuple(np.round(qmul(Q[i], Q[j]), 9))] for j in range(n)] for i in range(n)])
tr = 2 * Q[:, 0]                                      # trace in SU(2) = 2 Re q
def kappa(i, j):
    k = tr[i] ** 2 + tr[j] ** 2 + tr[T[i, j]] ** 2 - tr[i] * tr[j] * tr[T[i, j]]
    return k - 2
pairs = [(i, j) for i in range(n) for j in range(n) if abs(kappa(i, j) + 2) < 1e-9]
labels = {"-2": -2, "-phi": -phi, "-1": -1, "-1/phi": -1 / phi, "0": 0, "+1/phi": 1 / phi, "+1": 1, "+phi": phi, "+2": 2}
def lab(v):
    for k_, x_ in labels.items():
        if abs(v - x_) < 1e-9: return k_
    return "other"
P = np.array(pairs)
A1, B1 = P[:, 0], P[:, 1]
two = Counter()
k2 = tr[T[A1[:, None], A1[None, :]]] ** 2 + tr[T[B1[:, None], B1[None, :]]] ** 2
AB = T[T[A1[:, None], A1[None, :]], T[B1[:, None], B1[None, :]]]
kv = k2 + tr[AB] ** 2 - tr[T[A1[:, None], A1[None, :]]] * tr[T[B1[:, None], B1[None, :]]] * tr[AB] - (1 if CONTROL else 2)
for v in kv.ravel(): two[lab(v)] += 1
tot = sum(two.values())
two_fr = {k_: str(Fr(two.get(k_, 0), tot)) for k_ in labels}
three = Counter()
A01 = T[A1[:, None], A1[None, :]]; B01 = T[B1[:, None], B1[None, :]]
for c in range(len(P)):
    A3 = T[A01, A1[c]]; B3 = T[B01, B1[c]]
    kv3 = tr[A3] ** 2 + tr[B3] ** 2 + tr[T[A3, B3]] ** 2 - tr[A3] * tr[B3] * tr[T[A3, B3]] - (1 if CONTROL else 2)
    for v in kv3.ravel(): three[lab(v)] += 1
t3 = sum(three.values())
three225 = [Fr(three.get(k_, 0) * 225, t3) for k_ in labels]
print("DECISIVE: 2I has %d elements; |S_-2| = %d; two-body fractions %s; three-body counts out of 225 %s"
      % (n, len(pairs), two_fr, [str(x_) for x_ in three225]))
want2 = {'-2': '1/15', '-phi': '0', '-1': '0', '-1/phi': '2/15', '0': '2/15', '+1/phi': '0', '+1': '2/5', '+phi': '2/15', '+2': '2/15'}
ok["2I"] = n == 120 and len(pairs) == 120 and two_fr == want2 and [int(x_) for x_ in three225] == [18, 12, 6, 41, 38, 12, 51, 41, 6]
# ---- m004 zero mode
mu = 1 / (4 * mp.sqrt(3))
amp = lambda tt: tt ** 3 * mp.besselk(-mp.mpf(1) / 2, 2 * mp.pi * mu * tt) ** 2
tpk = mp.findroot(lambda tt: mp.diff(amp, tt), 1.0)
print("DECISIVE: m004 zero mode: |psi|^2 = 2 t^3 K_{-1/2}(2 pi |mu| t)^2 peaks at t = %s; 2 sqrt 3/pi = %s" % (mp.nstr(tpk, 10), mp.nstr(2 * mp.sqrt(3) / mp.pi, 10)))
ok["peak"] = abs(tpk - 2 * mp.sqrt(3) / mp.pi) < 1e-12
# ---- X_omega: the even shells
Mt = 38
cc = np.zeros(Mt + 1); cc[0] = 1
for nn in range(1, Mt + 1):
    for _ in range(4):
        new = cc.copy(); new[nn:] -= cc[:-nn]; cc = new
def Iw(w):
    m = np.arange(Mt + 1); k = 2j * np.pi * (6 * m + 1) / 6
    return np.sum(cc * np.exp(np.outer(np.atleast_1d(w), k)) / k, axis=1)
Om_ = (Iw((2j + 1) / (1j + 1)) - Iw(1j))[0]
Om2 = (Iw((2 * (0.3 + 1.1j) + 1) / (0.3 + 1.1j + 1)) - Iw(0.3 + 1.1j))[0]
s3_ = math.sqrt(3); omg = complex(-0.5, s3_ / 2)
def shells(w):
    zz = Iw(w) / Om_
    tt = (2 / s3_) * zz.imag; ss = zz.real - tt / 2
    ph = np.stack([2 * np.pi * ss, 2 * np.pi * tt, -2 * np.pi * (ss + tt)])
    return np.array([np.sum(np.array([omg ** (q * a) for a in range(3)])[:, None] * np.cos(ph), axis=0) / s3_ for q in range(3)])
gx, gw = np.polynomial.legendre.leggauss(28)
pan = lambda a, b: ((b - a) / 2 * gx + (a + b) / 2, (b - a) / 2 * gw)
Gev = np.zeros((3, 3), dtype=complex)
xs, xw = pan(-0.5, 0.5)
for k in range(6):
    for x, wx in zip(xs, xw):
        lo = math.sqrt(1 - x * x)
        P_, W_ = [], []
        for a, b in ((lo, 2.0), (2.0, 6.0)):
            vs, vw = pan(a, b); P_.append(k + x + 1j * vs); W_.append(wx * vw / vs ** 2)
        ts, tw = pan(0.0, 1 / 6); P_.append(k + x + 1j / ts); W_.append(wx * tw)
        wpts = np.concatenate(P_); wts = np.concatenate(W_)
        E = shells(wpts)
        Gev += (E.conj() * wts) @ E.T
offd = max(abs(Gev[i, j]) for i in range(3) for j in range(3) if i != j)
ratio_ev = (Gev[0, 0] / Gev[1, 1]).real
print("DECISIVE: X_omega: Omega_LR = %.14f + %.14fi (another base point: difference %.1e); G_ev diagonal %s, largest off-diagonal %.1e, "
      "|G_ev[1,1] - G_ev[2,2]| = %.1e, G_ev[0,0]/G_ev[1,1] = %.6f" % (Om_.real, Om_.imag, abs(Om_ - Om2), ["%.12f" % Gev[i, i].real for i in range(3)],
      offd, abs(Gev[1, 1] - Gev[2, 2]), ratio_ev))
ok["X_omega"] = abs(Om_ - complex(0.57979763348196418289, 0.33474631976631999715)) < 1e-12 and abs(Om_ - Om2) < 1e-12 and offd < 1e-10 \
                and abs(Gev[1, 1] - Gev[2, 2]) < 1e-10 and abs(Gev[0, 0].real - 9.04528562275560) < 1e-8 and abs(Gev[1, 1].real - 1.76282026429815) < 1e-8 \
                and abs(ratio_ev - 5.131145) < 5e-7
print("RESULT: %s" % ", ".join("%s %s" % (k_, "holds" if v else "fails") for k_, v in ok.items()))
sys.exit(0 if all(ok.values()) and not CONTROL else 1)
