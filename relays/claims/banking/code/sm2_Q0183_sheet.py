#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0183, recomputed from the card's own definitions. Standard library and sympy.

    python3 relays/claims/banking/code/sm2_Q0183_sheet.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0183_sheet.py --control  # the decaying mode taken in the sigma_3 = +1 eigenspace whatever the sign of a: the zero overlap fails, exit 1

  * The sheet root: conjugation by D = diag(i, -i) multiplies E_12 by -1 (and E_21 by -1).
  * The end equation (d_t + 2 pi g a sigma_3) psi = 0, for g = 1 and g = e^t:
    - the sigma_3 = s component is c exp(-2 pi a s G(t)), with G = int_0^t g;
    - it solves the equation exactly (sympy);
    - it decays (G -> oo) if and only if a s > 0, so the L^2 mode is the sign(a) eigenspace, with amplitude
      exp(-2 pi |a| G).
  * The current j = psi_-^* psi_+ with the identity on the spinor index is e_{sign q}^T e_{sign p} times the amplitudes,
    so it vanishes for all t if and only if sign p != sign q. At (p, q) = (1/4, -1/4) it vanishes, while p - q = 1/2.
  * p = m + 1/4, q = n - 1/4 (exact Fractions), for m, n in -60..60:
    - p - q = 1/2 holds only for n = m. The overlap is nonzero exactly for m != 0, with |p| + |q| = 2|m|, so the least
      nonzero value is 2.
    - p - q = -1/2 holds only for n = m + 1. The overlap is nonzero for every m, with |p| + |q| = |2m + 1|, so the least
      value is 1.
    - Proof for all integers: for m >= 1, p and q > 0; for m <= -1, p and q < 0; m = 0 gives (1/4, -1/4). In the second
      family, q = m + 3/4 and p = m + 1/4 share their sign for every integer m.
"""
import sys
from fractions import Fraction as Fr
import sympy as sp

CONTROL = "--control" in sys.argv
ok = {}
I = sp.I
D = sp.diag(I, -I); E12 = sp.Matrix([[0, 1], [0, 0]]); E21 = E12.T
ok["root phase"] = sp.simplify(D * E12 * D.inv() + E12) == sp.zeros(2, 2) and sp.simplify(D * E21 * D.inv() + E21) == sp.zeros(2, 2)
t, a = sp.symbols("t a", real=True)
s3 = sp.diag(1, -1)
def decaying_s(av):
    return 1 if CONTROL else (1 if av > 0 else -1)
ode_ok = True; decay_ok = True
for g in (sp.Integer(1), sp.exp(t)):
    G = sp.integrate(g.subs(t, sp.Symbol("u")), (sp.Symbol("u"), 0, t))
    for s in (1, -1):
        comp = sp.exp(-2 * sp.pi * a * s * G)
        psi = sp.Matrix([comp, 0]) if s == 1 else sp.Matrix([0, comp])
        ode_ok &= sp.simplify(psi.diff(t) + 2 * sp.pi * g * a * s3 * psi) == sp.zeros(2, 1)
        for av in (sp.Rational(1, 4), sp.Rational(-1, 4), sp.Rational(5, 4), sp.Rational(-7, 4)):
            lim = sp.limit(comp.subs(a, av), t, sp.oo)
            decay_ok &= (lim == 0) == (av * s > 0)
            if av * s > 0: decay_ok &= sp.simplify(comp.subs(a, av) - sp.exp(-2 * sp.pi * abs(av) * G)) == 0
ok["end equation"] = ode_ok and decay_ok
def evec(av):
    s = decaying_s(av); return sp.Matrix([1, 0]) if s == 1 else sp.Matrix([0, 1])
def overlap(p, q): return (evec(sp.Rational(q.numerator, q.denominator)).T * evec(sp.Rational(p.numerator, p.denominator)))[0, 0]
ok["(1/4, -1/4)"] = overlap(Fr(1, 4), Fr(-1, 4)) == 0 and Fr(1, 4) - Fr(-1, 4) == Fr(1, 2)
R = range(-60, 61)
plus = [(m, n) for m in R for n in R if (m + Fr(1, 4)) - (n - Fr(1, 4)) == Fr(1, 2)]
minus = [(m, n) for m in R for n in R if (m + Fr(1, 4)) - (n - Fr(1, 4)) == Fr(-1, 2)]
def fam(pairs):
    nz = [(m, n, abs(m + Fr(1, 4)) + abs(n - Fr(1, 4))) for m, n in pairs if overlap(m + Fr(1, 4), n - Fr(1, 4)) != 0]
    return nz
fp, fm = fam(plus), fam(minus)
ok["p - q = 1/2"] = (all(n == m for m, n in plus) and len(plus) == len(R) and {m for m, n, _ in fp} == set(R) - {0}
                     and all(w == 2 * abs(m) for m, n, w in fp) and min(w for _, _, w in fp) == 2)
ok["p - q = -1/2"] = (all(n == m + 1 for m, n in minus) and {m for m, n, _ in fm} == {m for m, n in minus}
                      and all(w == abs(2 * m + 1) for m, n, w in fm) and min(w for _, _, w in fm) == 1)
print("root phase -1 under diag(i, -i): %s; end equation solved, decaying mode = sign(a) eigenspace, amplitude exp(-2 pi |a| G), for g = 1"
      " and e^t: %s; overlap at (1/4, -1/4): %s" % (ok["root phase"], ok["end equation"], overlap(Fr(1, 4), Fr(-1, 4))))
print("p - q = 1/2: %d pairs, nonzero overlaps at m != 0, least |p| + |q| %s; p - q = -1/2: %d pairs, all nonzero, least |p| + |q| %s"
      % (len(plus), min(w for _, _, w in fp) if fp else None, len(minus), min(w for _, _, w in fm) if fm else None))
print("DECISIVE: the decaying modes of the end equation are the sign(a) sigma_3 eigenspaces (g = 1 and e^t), so the identity-overlap current"
      " of (p, q) = (1/4, -1/4) vanishes for all t while p - q = 1/2, and the root has phase -1: %s"
      % (ok["root phase"] and ok["end equation"] and ok["(1/4, -1/4)"]))
print("DECISIVE: at fixed root, p - q = 1/2 needs n = m with least nonzero |p| + |q| = 2 (m = +-1), and p - q = -1/2 needs n = m + 1 with"
      " least |p| + |q| = 1 (m = 0, -1): %s" % (ok["p - q = 1/2"] and ok["p - q = -1/2"]))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every computed claim reproduces" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
