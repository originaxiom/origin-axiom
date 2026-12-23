#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0249 (the refile of Q0214), the weight-3/2 triplet's covariance, reality formula and cusp-growth law. sympy and mpmath.

    python3 relays/claims/banking/code/sm2_Q0249_triplet.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0249_triplet.py --control  # the sign of p's middle component flipped: covariance fails, exit 1

With a, b, c = th2^2, th3^2, th4^2, b^2 = a^2 + c^2, p = (-a(b^2+c^2), c(a^2+b^2), i b(a^2-c^2)), c_vec = p/(24 eta^3), x = a^2/b^2:
  * exact: p(ia, c, b) = M_T p, p(c, b, a) = M_S p, p.p = 9 a^2 b^2 c^2 mod the relation, |p_j|^2 in x, r = 1 at x = 1/2 and e^(i pi/3);
  * mpmath, 50 digits: the theta and eta laws and c_vec(tau+1), c_vec(-1/tau) with the card's phases; t = (eta(tau)/eta(2tau))^24
    = 256(1-x)/x^2 and its values on the three sheets;
  * the space V_delta: orders of c_vec_0 at the cusps (+1/8 in q at infinity, -1/8 in q at 0, width 2), its zero at (1+i)/2, and the
    valence sum 3/8 = (3/2)(3)/12 that makes this zero simple and the only one. An invariant quotient has even order in the local
    coordinate at an order-2 elliptic point, so a pole of order at most 1 there is none: f_0/c_vec_0 is a Laurent polynomial in t. Counting
    k with 1/8 - k >= -1/8 - delta and -1/8 + k/2 >= -1/8 - delta, against the card's formula, on a grid of delta;
  * the 3 x 3 determinant, exactly.
Added for the refile: the threshold from both sides (1 below 1/2, 2 at 1/2), t(-1/tau) = 4096 q^(1/2) (1 + O(q^(1/2))), and that the three
evaluations at delta = 3/4 are the values of (f_0, f_1, f_2): f_1 and f_2 are f_0 slashed by S and S T, where t takes the values t_1, t_2.
"""
import sys
from fractions import Fraction as Fr
from math import floor
import sympy as sp
import mpmath as mp

CONTROL = "--control" in sys.argv
ok = {}; I = sp.I
a, b, c = sp.symbols("a b c"); X = sp.symbols("x")
sg = -1 if CONTROL else 1
def p(a, b, c): return sp.Matrix([-a * (b ** 2 + c ** 2), sg * c * (a ** 2 + b ** 2), I * b * (a ** 2 - c ** 2)])
MT = sp.Matrix([[I, 0, 0], [0, 0, I], [0, -I, 0]]); MS = sp.Matrix([[0, -1, 0], [-1, 0, 0], [0, 0, -1]])
Z3 = sp.zeros(3, 1)
ok["covariance"] = (p(I * a, c, b) - MT * p(a, b, c)).expand() == Z3 and (p(c, b, a) - MS * p(a, b, c)).expand() == Z3 and MT ** 2 == sp.diag(-1, 1, 1)
P = p(a, b, c)
ok["p.p"] = sp.rem(sp.expand((P.T * P)[0] - 9 * a ** 2 * b ** 2 * c ** 2), b ** 2 - a ** 2 - c ** 2, b) == 0
# with b = 1, a^2 = x, c^2 = 1 - x: p_0^2 = x(2 - x)^2, p_1^2 = (1 - x)(1 + x)^2, p_2^2 = -(2x - 1)^2
sq = [sp.expand(P[j] ** 2) for j in range(3)]
sub = lambda e: sp.expand(sp.Poly(e.subs(b, 1), a, c).as_expr().subs({a: sp.sqrt(X), c: sp.sqrt(1 - X)}))
ok["squares in x"] = all(sp.expand(sub(s) - t) == 0 for s, t in zip(sq, (X * (2 - X) ** 2, (1 - X) * (1 + X) ** 2, -(2 * X - 1) ** 2)))
def r(x): return 9 * sp.Abs(x * (1 - x)) / (sp.Abs(x) * sp.Abs(2 - x) ** 2 + sp.Abs(1 - x) * sp.Abs(1 + x) ** 2 + sp.Abs(2 * x - 1) ** 2)
ok["r = 1"] = r(sp.Rational(1, 2)) == 1 and sp.simplify(r(sp.Rational(1, 2) + I * sp.sqrt(3) / 2)) == 1
# ---------------------------------------------------------------- numerics
mp.mp.dps = 50; J = mp.mpc(0, 1); EPS = mp.mpf(10) ** -42
def abc(t):
    q = mp.exp(J * mp.pi * t)
    th2 = 2 * mp.fsum(mp.exp(J * mp.pi * t * (n + mp.mpf(1) / 2) ** 2) for n in range(40))
    return th2 ** 2, mp.jtheta(3, 0, q) ** 2, mp.jtheta(4, 0, q) ** 2
def eta(t): return mp.exp(J * mp.pi * t / 12) * mp.qp(mp.exp(2 * J * mp.pi * t))
def cv(t):
    A, B, C = abc(t); e = 24 * eta(t) ** 3
    return [-A * (B * B + C * C) / e, sg * C * (A * A + B * B) / e, J * B * (A * A - C * C) / e]
def lam(t): A, B, C = abc(t); return A * A / (B * B)
def ap(M, v, f): return [f * sum(mp.mpc(*[mp.mpf(int(z)) for z in sp.Matrix([M[i, j]]).as_real_imag()[0].tolist()[0] + sp.Matrix([M[i, j]]).as_real_imag()[1].tolist()[0]]) * v[j] for j in range(3)) for i in range(3)]
def close(u, v): return max(abs(s - w) / (1 + abs(w)) for s, w in zip(u, v)) < EPS
pts = [mp.mpc(mp.mpf(x) / 100, mp.mpf(y) / 100) for x, y in ((23, 137), (-31, 95), (10, 80), (45, 110), (-7, 160), (50, 87))]
num = True
for t in pts:
    num &= close(cv(t + 1), ap(MT, cv(t), mp.exp(-J * mp.pi / 4))) and close(cv(-1 / t), ap(MS, cv(t), (-J * t) ** mp.mpf(1.5)))
    x = lam(t); T = lambda s: (eta(s) / eta(2 * s)) ** 24
    v = cv(t); n2 = sum(abs(z) ** 2 for z in v)
    rr = 9 * abs(x * (1 - x)) / (abs(x) * abs(2 - x) ** 2 + abs(1 - x) * abs(1 + x) ** 2 + abs(2 * x - 1) ** 2)
    sheets = [256 * (1 - x) / x ** 2, 256 * x / (x - 1) ** 2, 256 * x * (x - 1)]
    num &= all(abs(m / w - 1) < EPS for m, w in ((T(t), sheets[0]), (T(-1 / t), sheets[1]), (T(-1 / (t + 1)), sheets[2]))) and abs(abs(sum(z * z for z in v)) / n2 - rr) < EPS
ok["numerics"] = bool(num)
# ---------------------------------------------------------------- the space
def order(f, y1=12, y2=14):                                # exponent of q = exp(2 pi i tau) as Im tau grows
    return (mp.log(abs(f(mp.mpc(0, y2)))) - mp.log(abs(f(mp.mpc(0, y1))))) / (-2 * mp.pi * (y2 - y1))
o_inf = order(lambda t: cv(t)[0]); o_0 = order(lambda t: cv(t)[1])       # c_0 at the cusp 0 is c_1 at infinity
near = lambda u, w: abs(u - w) < mp.mpf(10) ** -15
zero = abs(cv(mp.mpc(0.5, 0.5))[0]) < EPS and abs(mp.diff(lambda t: cv(t)[0], mp.mpc(0.5, 0.5))) > 0.01
valence = Fr(1, 8) + 2 * Fr(-1, 8) + Fr(1, 2) == Fr(3, 2) * 3 / 12
tq = near(order(lambda t: (eta(t) / eta(2 * t)) ** 24), -1) and near(order(lambda t: (eta(-1 / t) / eta(-2 / t)) ** 24), mp.mpf(1) / 2)
def dim(d): return sum(1 for k in range(-60, 61) if Fr(1, 8) - k >= -Fr(1, 8) - d and -Fr(1, 8) + Fr(k, 2) >= -Fr(1, 8) - d)
law = all(dim(Fr(n, 40)) == 1 + floor(Fr(n, 40) + Fr(1, 4)) + floor(2 * Fr(n, 40)) for n in range(0, 401))
table = [dim(d) for d in (Fr(0), Fr(1, 4), Fr(1, 2), Fr(3, 4), Fr(1), Fr(3, 2), Fr(2), Fr(3))]
ok["space"] = bool(near(o_inf, mp.mpf(1) / 8) and near(o_0, -mp.mpf(1) / 8) and zero and valence and tq) and law and table == [1, 1, 2, 3, 4, 5, 7, 10]
below = all(dim(Fr(n, 400)) == 1 for n in range(0, 200)) and dim(Fr(1, 2)) == 2
lead = lambda y: abs((eta(-1 / mp.mpc(0.13, y)) / eta(-2 / mp.mpc(0.13, y))) ** 24 / (4096 * mp.exp(J * mp.pi * mp.mpc(0.13, y))) - 1)
ok["t at the cusp 0"] = bool(lead(4) < 1e-3 and lead(12) < 1e-13)
ts = [256 * (1 - X) / X ** 2, 256 * X / (X - 1) ** 2, 256 * X * (X - 1)]
det = sp.Matrix([[1, t, 1 / t] for t in ts]).det()
ok["determinant"] = sp.cancel(sp.together(det + (X - 2) * (X + 1) * (2 * X - 1) * (X ** 2 - X + 1) ** 3 / (X ** 3 * (X - 1) ** 3))) == 0
print("exact: covariance %s, p.p = 9 a^2 b^2 c^2 %s, squares in x %s, r = 1 at x = 1/2 and exp(i pi/3) %s; numerics at six points within 1e-42 %s"
      % (ok["covariance"], ok["p.p"], ok["squares in x"], ok["r = 1"], ok["numerics"]))
print("space: orders +1/8 and -1/8, simple zero at (1+i)/2, valence 3/8, law on delta in [0, 10] in steps 1/40: %s; table %s; determinant %s" % (ok["space"], table, ok["determinant"]))
print("the dimension is 1 for every delta in [0, 1/2) (steps 1/400) and 2 at 1/2: %s" % below)
print("DECISIVE: the T and S covariance matrices, p.p = 9 a^2 b^2 c^2 and the closed formula for r hold: %s" % all(ok[k] for k in ("covariance", "p.p", "squares in x", "r = 1", "numerics")))
print("DECISIVE: dim V_delta = 1 + floor(delta + 1/4) + floor(2 delta), and the determinant is as printed: %s" % (ok["space"] and ok["determinant"]))
print("DECISIVE: the uniqueness survives every relaxation delta < 1/2, and fails at 1/2 (dimension 2), so it needs q-exponents above -5/8 and no more; t(-1/tau) ~ 4096 q^(1/2): %s" % (below and ok["t at the cusp 0"]))
good = all(ok.values()) and below and not CONTROL
print("RESULT: %s" % ("ACCEPT: every statement reproduces, with the threshold delta = 1/2 as filed" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
