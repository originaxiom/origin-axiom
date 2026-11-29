#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0093: an own recomputation from the claim card's definitions, sharing nothing with
the producer's code. Derivation only: no value is compared with a measured one. mpmath at 80 digits; series in exact integers.
  E1 the four spin lifts, Phi's equivariance and the group on the mixed lifts; the theta characteristics' parities; the descent
     lemmas, a brute-force count of the solutions of x^2 + y^2 + z^2 = x y z in [-3000, 3000]^3 and the descent of each.
  E2 the thetas, mu_L, eta and the Chowla-Selberg value at omega; the 432 cube; the systole and nome brackets; the p-series
     identity theta_00^4 theta_01^4 theta_10^4 = 16 p prod (1 - p^(2n))^12 through p^60.
  E3 the y^1 coefficient of c_0(2; y)^2 as the card writes c_0; E_2(omega), E_2_hat(omega); theta_00^4 - theta_01^4 -
     theta_10^4 through p^60.
  E4 det J_Theta through u^180; the 16 cube; the singular-value brackets; five bi-unitary scramblings.
    python3 relays/claims/banking/q0093_own.py               the decisive run
    python3 relays/claims/banking/q0093_own.py --control     the failing control: E_2_hat without -3/(pi Im tau), and the
                                                             spin lift with tr(A B) of the wrong sign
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
import numpy as np
import sympy as sp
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
mp.mp.dps = 80
EPS = mp.mpf(10) ** -70
def tiny(x):
    return "below 10^-70" if abs(x) < EPS else mp.nstr(abs(x), 3)

# E1
L, R = sp.Matrix([[1, 1], [0, 1]]), sp.Matrix([[1, 0], [1, 1]])
A0, B0 = L * R, (R * L).inv()
K = A0 * B0 * A0.inv() * B0.inv()
lifts = {}
for e1 in (1, -1):
    for e2 in (1, -1):
        A, B = e1 * A0, e2 * B0
        x, y, z = A.trace(), B.trace(), (A * B).trace()
        if CONTROL and (e1, e2) == (1, -1):
            z = -z
        lifts[(e1, e2)] = ((A * B * A.inv() * B.inv()).trace(), (int(x), int(y), int(z)), int(x * x + y * y + z * z - x * y * z))
Phi = {(1, 1): (1, 1), (1, -1): (1, 0), (-1, 1): (0, 1), (-1, -1): (0, 0)}
nL = lambda e: (e[0], e[0] * e[1])
nR = lambda e: (e[0] * e[1], e[1])
thL = lambda c: (c[0], (c[1] + c[0] + 1) % 2)
thR = lambda c: ((c[0] + c[1] + 1) % 2, c[1])
equiv = all(Phi[nL(e)] == thL(Phi[e]) and Phi[nR(e)] == thR(Phi[e]) for e in Phi)
mixed = [(1, -1), (-1, 1), (-1, -1)]
gens = [tuple(mixed.index(f(e)) for e in mixed) for f in (nL, nR)]
grp = {(0, 1, 2)}; frontier = [(0, 1, 2)]
while frontier:
    g = frontier.pop()
    for h in gens:
        k_ = tuple(h[g[i]] for i in range(3))
        if k_ not in grp:
            grp.add(k_); frontier.append(k_)
tau_w = (-1 + mp.sqrt(3) * 1j) / 2
def theta_ab(a, b, zz, tau, nmax=40):
    return mp.fsum(mp.exp(mp.pi * 1j * (n + mp.mpf(a) / 2) ** 2 * tau + 2j * mp.pi * (n + mp.mpf(a) / 2) * (zz + mp.mpf(b) / 2))
                   for n in range(-nmax, nmax + 1))
z0 = mp.mpf(1) / 7 + 2j / mp.mpf(11)
par = {c: (abs(theta_ab(*c, 0, tau_w)) < EPS,
           abs(theta_ab(*c, -z0, tau_w) + theta_ab(*c, z0, tau_w)) < EPS, abs(theta_ab(*c, -z0, tau_w) - theta_ab(*c, z0, tau_w)) < EPS)
       for c in Phi.values()}
odd = sorted(c for c, v in par.items() if v[0] and v[1]); even = sorted(c for c, v in par.items() if (not v[0]) and v[2])
mod3 = sorted({(a, b, c) for a in range(3) for b in range(3) for c in range(3) if (a * a + b * b + c * c - a * b * c) % 3 == 0})
a_, b_ = sp.symbols("a b")
ident = sp.expand((3 * a_ - 2) * (9 * b_ ** 2 - 3 * a_ - 2) - (27 * a_ * b_ ** 2 - 9 * a_ ** 2 - 18 * b_ ** 2 + 4)) == 0
tie = sorted({(a, b) for d in (1, 2, 4) for a in [sp.Rational(d + 2, 3)] if a.is_integer for b in range(1, 50)
              if b >= a and (3 * a - 2) * (9 * b * b - 3 * a - 2) == 4})
Pb = a_ ** 2 + (2 - 3 * a_) * b_ ** 2
Pbound = sp.expand(Pb - (3 - 3 * a_) * b_ ** 2) == sp.expand(a_ ** 2 - b_ ** 2)
Pneg = all(int(Pb.subs({a_: a, b_: b})) < 0 for a in range(1, 120) for b in range(a, 120) if (a, b) != (1, 1))
sols = set()
Ys = np.arange(-3000, 3001, dtype=np.int64)
for X in range(-3000, 3001):
    if X == 0:
        continue
    disc = (X * Ys) ** 2 - 4 * (X * X + Ys * Ys)
    good = disc >= 0
    s = np.zeros_like(disc); s[good] = np.round(np.sqrt(disc[good].astype(np.float64))).astype(np.int64)
    sq = good & (s * s == disc)
    for Y, S_ in zip(Ys[sq], s[sq]):
        for Z2 in (X * Y + S_, X * Y - S_):
            if Z2 % 2 == 0 and abs(Z2 // 2) <= 3000:
                sols.add((X, int(Y), int(Z2 // 2)))
pos = [t for t in sols if min(t) > 0]
term = {(3, 3, 3), (3, -3, -3), (-3, 3, -3), (-3, -3, 3)}
def descend(t):
    while True:
        x, y, z = t
        cands = [(y * z - x, y, z), (x, x * z - y, z), (x, y, x * y - z)]
        best = min(cands, key=lambda u: max(map(abs, u)))
        if max(map(abs, best)) >= max(map(abs, t)):
            return t
        t = best
ends = {descend(t) for t in sols}
allin = ends <= term and all((descend(t) == (3, 3, 3)) == (min(t) > 0) for t in sols)
vL = lambda t: (t[0], t[2], t[0] * t[2] - t[1])
vRi = lambda t: (t[0] * t[1] - t[2], t[1], t[0])
Ccyc = [vRi(vL(t)) for t in [(3, -3, -3), (-3, -3, 3), (-3, 3, -3)]]
show("E1 K_bdry; the four lifts: (tr[A, B], (tr A, tr B, tr AB), x^2 + y^2 + z^2 - xyz); Phi equivariant under (L, R); order on "
     "the mixed lifts; odd and even characteristics (theta(0) = 0, parity at z_0); mod-3 solutions; the tie identity and its "
     "solutions 1 <= a <= b; P(b) - (3 - 3a) b^2 = a^2 - b^2 and P < 0 for 1 <= a <= b < 120 but (1, 1); box solutions "
     "(positive, mixed, all); every one descends into (3, 3, 3) or the mixed three, positive ones to (3, 3, 3); C on the mixed three",
     (K.tolist(), {k: (int(v[0]), v[1], v[2]) for k, v in lifts.items()}, equiv, len(grp), odd, even, mod3, ident, tie, Pbound, Pneg,
      (len(pos), len(sols) - len(pos), len(sols)), allin, Ccyc),
     K.tolist() == [[-1, -6], [0, -1]] and all(v[0] == -2 and v[2] == 0 for v in lifts.values()) and equiv and len(grp) == 6
     and odd == [(1, 1)] and even == [(0, 0), (0, 1), (1, 0)] and mod3 == [(0, 0, 0)] and ident and tie == [(1, 1)] and Pbound
     and Pneg and (len(pos), len(sols)) == (70, 280) and allin and sorted(Ccyc) == sorted([(3, -3, -3), (-3, -3, 3), (-3, 3, -3)]))

# E2
p = mp.exp(mp.pi * 1j * tau_w)
t00, t01, t10 = theta_ab(0, 0, 0, tau_w), theta_ab(0, 1, 0, tau_w), theta_ab(1, 0, 0, tau_w)
eta = mp.exp(mp.pi * 1j * tau_w / 12) * mp.fprod(1 - p ** (2 * n) for n in range(1, 200))
mu = (t10 / t00) ** 4
cs = mp.mpf(3) ** (mp.mpf(1) / 8) * mp.gamma(mp.mpf(1) / 3) ** (mp.mpf(3) / 2) / (2 * mp.pi)
cube = ((abs(t00) ** 4 + abs(t01) ** 4 + abs(t10) ** 4) / abs(eta) ** 4) ** 3
lsys = 2 * mp.acosh(mp.mpf(3) / 2)
es, qn = mp.exp(-lsys), abs(p ** 2)
br = lambda v: [int(mp.floor(v * 10 ** 6)), int(mp.floor(v * 10 ** 6)) + 1]
DEG = 60
def ser_mul(f, g, deg):
    out = [0] * (deg + 1)
    for i, a in enumerate(f):
        if a:
            for j in range(0, deg + 1 - i):
                if g[j]:
                    out[i + j] += a * g[j]
    return out
def ser_pow(f, k, deg):
    out = [1] + [0] * deg
    for _ in range(k):
        out = ser_mul(out, f, deg)
    return out
th00 = [0] * (DEG + 1); th01 = [0] * (DEG + 1); th10r = [0] * (DEG + 1)
for n in range(-10, 11):
    if n * n <= DEG:
        th00[n * n] += 1; th01[n * n] += (-1) ** abs(n)
for n in range(0, 10):
    if n * (n + 1) <= DEG:
        th10r[n * (n + 1)] += 1
th10_4 = [0] + [16 * c for c in ser_pow(th10r, 4, DEG - 1)]          # theta_10^4 = 16 p (sum p^(n(n+1)))^4
prod12 = [1] + [0] * DEG
for n in range(1, DEG // 2 + 1):
    f = [0] * (DEG + 1); f[0] = 1; f[2 * n] = -1
    prod12 = ser_mul(prod12, ser_pow(f, 12, DEG), DEG)
lhs = ser_mul(ser_mul(ser_pow(th00, 4, DEG), ser_pow(th01, 4, DEG), DEG), th10_4, DEG)
rhs = [0] + [16 * c for c in prod12[:DEG]]
show("E2 at omega: max ||theta_ab| - |theta_00||; |mu_L^2 - mu_L + 1|; ||eta| - 3^(1/8) Gamma(1/3)^(3/2) / (2 pi)|; the cube "
     "((|t00|^4 + |t01|^4 + |t10|^4) / |eta|^4)^3 against 432; 10^6 brackets of exp(-l_sys), against (7 - 3 sqrt 5)/2, of "
     "|q_mod| = exp(-pi sqrt 3), and their ratio's floor; coefficients p^0..p^60 matched in theta_00^4 theta_01^4 theta_10^4 = "
     "16 p prod (1 - p^(2n))^12",
     (tiny(max(abs(abs(t01) - abs(t00)), abs(abs(t10) - abs(t00)))), tiny(mu ** 2 - mu + 1), tiny(abs(eta) - cs),
      tiny(cube - 432), br(es), tiny(es - (7 - 3 * mp.sqrt(5)) / 2), br(qn), tiny(qn - mp.exp(-mp.pi * mp.sqrt(3))),
      int(mp.floor(es / qn)), sum(1 for a, b in zip(lhs, rhs) if a == b)),
     max(abs(abs(t01) - abs(t00)), abs(abs(t10) - abs(t00))) < EPS and abs(mu ** 2 - mu + 1) < EPS and abs(abs(eta) - cs) < EPS
     and abs(cube - 432) < EPS and br(es) == [145898, 145899] and br(qn) == [4333, 4334] and int(mp.floor(es / qn)) == 33
     and lhs == rhs)

# E3
yy = sp.symbols("y", positive=True)
c0 = 2 * sp.zeta(4) * (yy / sp.pi) ** 2 + (sp.pi / 2) * (sp.zeta(3) / sp.pi ** 2) / yy
y1 = sp.simplify(sp.expand(c0 ** 2).coeff(yy, 1))
q = p ** 2
E2 = 1 - 24 * mp.fsum(mp.fsum(d for d in range(1, n + 1) if n % d == 0) * q ** n for n in range(1, 120))
E2h = E2 if CONTROL else E2 - 3 / (mp.pi * mp.im(tau_w))
jac = [a - b - c for a, b, c in zip(ser_pow(th00, 4, DEG), ser_pow(th01, 4, DEG), th10_4)]
show("E3 the y^1 coefficient of c_0(2; y)^2 with c_0 as written, and its ratio to 2 pi zeta(3) / 45; |E_2(omega) - 2 sqrt 3 / pi|; "
     "|E_2_hat(omega)|; non-zero coefficients p^0..p^60 of theta_00^4 - theta_01^4 - theta_10^4",
     (str(y1), str(sp.nsimplify(sp.simplify(y1 / (2 * sp.pi * sp.zeta(3) / 45)))), tiny(E2 - 2 * mp.sqrt(3) / mp.pi), tiny(E2h),
      sum(1 for c in jac if c)),
     y1 != 0 and abs(E2 - 2 * mp.sqrt(3) / mp.pi) < EPS and abs(E2h) < EPS and not any(jac))

# E4
UD = 180
def Jser(m, r):
    out = [0] * (UD + 1)
    for k in range(-20, 21):
        if k % 3 == m and k * k <= UD:
            out[k * k] += k ** r
    return out
J = [[Jser(m, r) for r in range(3)] for m in range(3)]
from itertools import permutations
def sgn(pm):
    s = 1
    for i in range(3):
        for j in range(i + 1, 3):
            if pm[i] > pm[j]:
                s = -s
    return s
det = [0] * (UD + 1)
for pm in permutations(range(3)):
    t = ser_mul(ser_mul(J[0][pm[0]], J[1][pm[1]], UD), J[2][pm[2]], UD)
    det = [d + sgn(pm) * c for d, c in zip(det, t)]
t00u = [0] * (UD + 1)
for n in range(-10, 11):
    if 3 * n * n <= UD:
        t00u[3 * n * n] += 1
pr8 = [1] + [0] * UD
for n in range(1, UD // 6 + 1):
    f = [0] * (UD + 1); f[0] = 1; f[6 * n] = -1
    pr8 = ser_mul(pr8, ser_pow(f, 8, UD), UD)
rhs4 = [0, 0] + [2 * c for c in ser_mul(t00u, pr8, UD)[:UD - 1]]
u = mp.exp(mp.pi * 1j * tau_w / 3)
Jw = mp.matrix(3, 3)
for m in range(3):
    for r in range(3):
        Jw[m, r] = mp.fsum(mp.mpf(k) ** r * u ** (k * k) for k in range(-40, 41) if k % 3 == m)
dw = mp.det(Jw)
c16 = (abs(dw) / abs(eta) ** 9) ** 3
sv = sorted([abs(x) for x in mp.svd_c(Jw, compute_uv=False)], reverse=True)
r2, r3 = sv[1] / sv[0], sv[2] / sv[0]
mp.mp.dps = 80
rs = np.random.default_rng(93)
def haar():
    M = mp.matrix([[mp.mpf(float(rs.normal())) + 1j * mp.mpf(float(rs.normal())) for _ in range(3)] for _ in range(3)])
    Q, Rr = mp.qr(M)
    return Q
drift = mp.mpf(0)
for _ in range(5):
    UL, UR = haar(), haar()
    s2 = sorted([abs(x) for x in mp.svd_c(UL * Jw * UR.H, compute_uv=False)], reverse=True)
    drift = max(drift, max(abs(a - b) for a, b in zip(s2, sv)))
show("E4 coefficients u^0..u^180 matched in det J_Theta = 2 u^2 theta_00(u^3) prod (1 - u^(6n))^8; (|det J(omega)| / |eta|^9)^3 "
     "against 16; 10^6 brackets of sigma_2 / sigma_1 and sigma_3 / sigma_1; the largest singular-value drift under five random "
     "bi-unitary scramblings",
     (sum(1 for a, b in zip(det, rhs4) if a == b), tiny(c16 - 16), br(r2), br(r3), tiny(drift)),
     det == rhs4 and abs(c16 - 16) < EPS and br(r2) == [481251, 481252] and br(r3) == [412668, 412669] and drift < EPS)
sys.exit(0 if not CONTROL else (1 if not ok else 0))
