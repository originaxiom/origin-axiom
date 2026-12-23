#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0249 (fam3-v1-high-02; refiles Q0214): the covariance of B1974's weight-3/2 triplet,
its invariant r, and how fast the solution space grows when the cusp bound is relaxed. This seat's own code; nothing of the
producer's, its referee's or the banking seats' was read or run. Data-free. No value of the triplet or of r is printed.

    python3 relays/chat1_2026-12-23_peer_q0249/q0249_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-23_peer_q0249/q0249_check.py --control    # each plant in turn; exits 1 if all are caught

THE CONDITION, written before the first run. The card holds where this seat checks it iff:
  V1. As polynomials, p(i a, c, b) = M_T p and p(c, b, a) = M_S p; M_T^2 = diag(-1, 1, 1); exp(-pi i/4) M_T has the three eigenvalues the
      card lists. At six points of this seat's own choice the triplet itself, from theta series and the eta product, follows
      c(tau + 1) = exp(-pi i/4) M_T c and c(-1/tau) = (-i tau)^(3/2) M_S c to 1e-50.
  V2. p.p = 9 a^2 b^2 c^2 modulo b^2 = a^2 + c^2; the formula for r in x = a^2/b^2 holds as an identity between the squared moduli, and
      numerically to 1e-50 at the six points; it is 1 at x = 1/2 and x = exp(i pi/3).
  V3. t = (eta(tau)/eta(2 tau))^24 = 256 (1 - x)/x^2 at the six points to 1e-50; t is unchanged by x -> x/(x-1) and by S T^2 S; its
      three values under SL(2, Z) are the card's.
  V4. The orders: c_0 begins at q^(1/8) at infinity and at q^(-1/8) at the cusp 0, t at q^(-1) and 4096 q^(1/2) (fitted at Im tau = 12
      and 13, to 1e-12). The valence formula on Gamma_0(2) (weight 3/2, index 3: total 3/8) then leaves 1/2, so exactly one
      simple zero of c_0 at the order-2 point, and c_0 vanishes at (1 + i)/2.
  V5. The dimension, counted another way: vectors f for this representation are the f_0 of weight 3/2 on Gamma_0(2) with c_0's
      multiplier, f_0/c_0 has no pole inside, so Riemann-Roch on genus 0 gives 1 + (allowed pole at infinity) + (allowed pole at
      0). For every delta = n/48, n = 0..240, it equals 1 + floor(delta + 1/4) + floor(2 delta); it is 1 exactly for delta < 1/2.
  V6. The determinant is -(x-2)(x+1)(2x-1)(x^2-x+1)^3 / (x^3 (x-1)^3), and it vanishes in C less {0, 1} only where tau is
      equivalent to i or exp(i pi/3) (j(x) = 1728 or 0).
"""
import sys
from fractions import Fraction as F

import mpmath as mp
import sympy as sp

mp.mp.dps = 70
a, b, c = sp.symbols("a b c")
x = sp.symbols("x")
EPS = mp.mpf(10) ** -50
PTS = [mp.mpc("0.13", "0.91"), mp.mpc("-0.37", "1.21"), mp.mpc("0.44", "1.7"), mp.mpc("0.02", "0.77"), mp.mpc("-0.21", "2.3"), mp.mpc("0.31", "1.05")]


def pv(a, b, c, plant=None, i=sp.I):
    return [-a * (b ** 2 + c ** 2), c * (a ** 2 + (-b ** 2 if plant == "p" else b ** 2)), i * b * (a ** 2 - c ** 2)]


def th(t):
    q = lambda e: mp.exp(1j * mp.pi * t * e)
    N = int(mp.sqrt(80 * mp.log(10) / (mp.pi * mp.im(t)))) + 3
    return (2 * sum(q(mp.mpf(2 * n + 1) ** 2 / 4) for n in range(N)), 1 + 2 * sum(q(n * n) for n in range(1, N)),
            1 + 2 * sum((-1) ** n * q(n * n) for n in range(1, N)))


def eta(t):
    q = mp.exp(2j * mp.pi * t)
    N = int(80 * mp.log(10) / (2 * mp.pi * mp.im(t))) + 3
    r = mp.exp(2j * mp.pi * t / 24)
    for n in range(1, N):
        r *= 1 - q ** n
    return r


def cvec(t, plant=None):
    s = [v ** 2 for v in th(t)]
    return [v / (24 * eta(t) ** 3) for v in pv(*s, plant, 1j)]


def close(u, v):
    return max(abs(m - n) for m, n in zip(u, v)) < EPS * max(1, max(abs(m) for m in u))


def run(plant=None):
    r = {}
    MT = sp.Matrix([[sp.I, 0, 0], [0, 0, sp.I], [0, -sp.I, 0]])
    MS = sp.Matrix([[0, -1, 0], [-1, 0, 0], [0, 0, -1]])
    P = lambda *v: sp.Matrix(pv(*v, plant))
    zero = lambda M: all(sp.expand(e) == 0 for e in M)
    ok = zero(P(sp.I * a, c, b) - MT * P(a, b, c)) and zero(P(c, b, a) - MS * P(a, b, c)) and MT ** 2 == sp.diag(-1, 1, 1)
    w = sp.exp(sp.I * sp.pi / 4)
    ev = [sp.simplify(k / w) for k, m in MT.eigenvals().items() for _ in range(m)]
    num = lambda e: mp.mpc(*[mp.mpf(str(v)) for v in sp.N(e, 60).as_real_imag()])
    ok &= len(ev) == 3 and all(sum(abs(num(e) - num(f)) < EPS for e in ev) == 1 for f in (w, 1 / w, -1 / w))
    nT, nS = ([[num(M[i, j]) for j in range(3)] for i in range(3)] for M in (MT, MS))
    act = lambda M, v: [sum(M[i][j] * v[j] for j in range(3)) for i in range(3)]
    for t in PTS:
        v = cvec(t, plant)
        ok &= close(cvec(t + 1, plant), [mp.exp(-1j * mp.pi / 4) * e for e in act(nT, v)])
        ok &= close(cvec(-1 / t, plant), [mp.exp(1.5 * mp.log(-1j * t)) * e for e in act(nS, v)])
    r["V1"] = bool(ok)
    if plant == "p":
        return r
    p = pv(a, b, c)
    ok = sp.rem(sp.expand(sum(e ** 2 for e in p) - 9 * a ** 2 * b ** 2 * c ** 2), b ** 2 - a ** 2 - c ** 2, b) == 0
    # p_0^2, p_1^2, p_2^2 over b^6 with a^2 = x b^2, c^2 = (1 - x) b^2: the squared moduli follow factor by factor
    sub = [sp.simplify(sp.expand(e ** 2).subs({a: sp.sqrt(x), c: sp.sqrt(1 - x), b: 1}) - g) for e, g in zip(
        p, (x * (2 - x) ** 2, (1 - x) * (1 + x) ** 2, -(2 * x - 1) ** 2))]
    ok &= all(e == 0 for e in sub)
    rx = lambda X: 9 * abs(X * (1 - X)) / (abs(X) * abs(2 - X) ** 2 + abs(1 - X) * abs(1 + X) ** 2 + abs(2 * X - 1) ** 2)
    for t in PTS:
        v, s = cvec(t), th(t)
        ok &= abs(abs(sum(e * e for e in v)) / sum(abs(e) ** 2 for e in v) - rx((s[0] / s[1]) ** 4)) < EPS
    ok &= abs(rx(mp.mpf(1) / 2) - 1) < EPS and abs(rx(mp.expjpi(mp.mpf(1) / 3)) - 1) < EPS
    r["V2"] = bool(ok)
    tt = lambda X: 256 * (1 - X) / X ** 2
    T, S = lambda X: X / (X - 1), lambda X: 1 - X
    same = lambda u, v: sp.simplify(u - v) == 0
    ok = same(tt(T(x)), tt(x)) and same(tt(S(T(T(S(x))))), tt(x)) and same(tt(S(x)), 256 * x / (x - 1) ** 2) and same(tt(S(T(x))), 256 * x * (x - 1))
    X = lambda t: (th(t)[0] / th(t)[1]) ** 4
    h = lambda t: (eta(t) / eta(2 * t)) ** 24
    for t in PTS:
        ok &= close([h(t)], [tt(X(t))]) and close([X(t + 1), X(-1 / t)], [T(X(t)), S(X(t))]) and close([h(-1 / t), h(-1 / (t + 1))], [tt(S(X(t))), tt(S(T(X(t))))])
    r["V3"] = bool(ok)
    fit = lambda f: mp.log(abs(f(mp.mpc(0, 13)) / f(mp.mpc(0, 12)))) / (-2 * mp.pi)
    e = [fit(lambda t: cvec(t)[0]), fit(lambda t: cvec(-1 / t)[0] / mp.exp(1.5 * mp.log(-1j * t))), fit(h), fit(lambda t: h(-1 / t))]
    ok = max(abs(u - mp.mpf(v)) for u, v in zip(e, (0.125, -0.125, -1, 0.5))) < 1e-12
    ok &= abs(h(-1 / mp.mpc(0, 13)) / mp.exp(-13 * mp.pi) - 4096) < 1e-10
    rest = F(3, 2) * 3 / 12 - F(1, 8) - 2 * F(-1, 8)                         # width 2 at the cusp 0
    ok &= rest == F(1, 2) and abs(cvec(mp.mpc(0.5, 0.5))[0]) < EPS
    r["V4"] = bool(ok)
    fl = lambda q: q.numerator // q.denominator
    good = one = True
    for n in range(0, 241):
        d = F(n, 48)
        poles = lambda lead, step: max(k for k in range(0, 40) if lead - k * step >= -F(1, 8) - d)
        dim = 1 + poles(F(1, 8), F(1)) + poles(-F(1, 8), F(1, 2))
        good &= dim == 1 + fl(d + (F(1, 2) if plant == "dim" else F(1, 4))) + fl(2 * d)
        one &= (dim == 1) == (d < F(1, 2))
    r["V5"] = good and one
    ts = [tt(x), 256 * x / (x - 1) ** 2, 256 * x * (x - 1)]
    det = sp.Matrix([[1, u, 1 / u] for u in ts]).det()
    claim = -(x - 2) * (x + 1) * (2 * x - 1) * (x ** 2 - x + 1) ** 3 / (x ** 3 * (x - 1) ** 3) * (-1 if plant == "det" else 1)
    j = 256 * (x ** 2 - x + 1) ** 3 / (x ** 2 * (x - 1) ** 2)
    r["V6"] = same(sp.factor(det), claim) and all(sp.simplify(j.subs(x, v)) == 1728 for v in (2, -1, sp.Rational(1, 2)))
    return r


def main():
    if "--control" in sys.argv:
        got = {p: not run(p)[k] for p, k in (("p", "V1"), ("dim", "V5"), ("det", "V6"))}
        print("CONTROL: each planted fault fails its line:", all(got.values()), got)
        return 1 if all(got.values()) else 0
    r = run()
    for k, v in r.items():
        print("DECISIVE: %s holds: %s" % (k, bool(v)))
    print("DECISIVE: VERDICT: the card holds where this seat checks it (V1 to V6): %s" % all(r.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
