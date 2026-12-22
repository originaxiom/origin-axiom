#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0203, the complete-core Gauss problems, recomputed where the card makes it checkable. Standard library and sympy.

    python3 relays/claims/banking/code/sm2_Q0203_gauss.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0203_gauss.py --control  # the axis-reversing element omitted from the joined action: the joined fixed space is 1, not 0, exit 1

  * The tail, v = e^(-t) u (sympy, general u):
    - e^(-2t)|u'|^2 = |v'|^2 + |v|^2 + (|v|^2)' and e^(-2t)|u|^2 = |v|^2, with w^2 |u|^2 = w^2 e^(2t) |v|^2;
    - on a compactly supported zero-trace profile the total derivative integrates to 0, so the form is
      int (|v'|^2 + |v|^2 + w^2 e^(2t)|v|^2) >= int |v|^2 = the norm (checked on profiles at w = 0, 1/2, 3);
    - the bound is reached in the limit at w = 0 by slow bumps (ratio 1 + c/R^2): the scalar threshold is 1.
  * Fixed spaces on so(3) = R^3 (the adjoint, exact rotations with rational entries):
    - the identity fixes 3;
    - a rotation about n (axis (1, 2, 2)/3, angle with cos = 3/5) fixes span(n), dimension 1;
    - adding the rotation by pi about a perpendicular axis (reversing n) leaves 0.
  * The nullity bound: for PSD S of nullity k and injective T (seeded integer cases), nullity(T^T S T) = dim(T^-1 ker S) <= k,
    with equality when ker S lies in the image of T. So a form of nullity 12 or 8 (Q0180's) is not the injective pullback of
    a form of nullity 3 or 0, and the gaps are 12 - 3 = 9 and 8 - 0 = 8.
  * The bump: for phi = (1 - |x|^2)^2 on the unit ball and a constant (parallel, in a flat framing) X != 0,
    <phi X, X> = |X|^2 int phi > 0, so the source has a component along K and is inadmissible there.
Premises, not recomputed: Q0008's holonomies (centralizer so(3) of the geometric G, and the joint sheet action as rotation plus
inversion), and Q0180's nullities 12 and 8. The Poincare, Riesz and matching steps are the card's hand proof.
"""
import sys, random
import sympy as sp

CONTROL = "--control" in sys.argv
ok = {}
t, w = sp.symbols("t w", real=True)
v = sp.Function("v")(t)
u = sp.exp(t) * v
ok["half-density"] = (sp.simplify(sp.exp(-2 * t) * sp.diff(u, t) ** 2 - (sp.diff(v, t) ** 2 + v ** 2 + sp.diff(v ** 2, t))) == 0
                      and sp.simplify(sp.exp(-2 * t) * u ** 2 - v ** 2) == 0 and sp.simplify(w ** 2 * u ** 2 - w ** 2 * sp.exp(2 * t) * v ** 2) == 0)
coer = True
for prof in ((t - 1) ** 2 * (3 - t) ** 2, (t - 1) ** 3 * (4 - t) * sp.Rational(1, 7)):
    for ww in (0, sp.Rational(1, 2), 3):
        lo, hi = (1, 3) if sp.simplify(prof.subs(t, 3)) == 0 else (1, 4)
        uu = sp.exp(t) * prof
        form = sp.integrate(sp.exp(-2 * t) * sp.diff(uu, t) ** 2 + ww ** 2 * uu ** 2, (t, lo, hi))
        vform = sp.integrate(sp.diff(prof, t) ** 2 + prof ** 2 + ww ** 2 * sp.exp(2 * t) * prof ** 2, (t, lo, hi))
        norm = sp.integrate(sp.exp(-2 * t) * uu ** 2, (t, lo, hi))
        coer &= sp.simplify(form - vform) == 0 and (form - norm).evalf(30) > 0
R = sp.Symbol("R", positive=True); x = sp.Symbol("x", real=True); ph = (1 - x ** 2) ** 2
thr = sp.simplify((sp.integrate(sp.diff(ph, x) ** 2, (x, -1, 1)) / R ** 2 + sp.integrate(ph ** 2, (x, -1, 1))) / sp.integrate(ph ** 2, (x, -1, 1)))
ok["coercive"] = coer and sp.limit(thr, R, sp.oo) == 1
# fixed spaces
n_ = sp.Matrix([1, 2, 2]) / 3
def rot(axis, c, s):
    K = sp.Matrix([[0, -axis[2], axis[1]], [axis[2], 0, -axis[0]], [-axis[1], axis[0], 0]])
    return sp.eye(3) + s * K + (1 - c) * K * K
Rg = rot(n_, sp.Rational(3, 5), sp.Rational(4, 5))
m_ = sp.Matrix([2, -2, 1]) / 3                     # perpendicular to n
Rp = rot(m_, -1, 0)
def fixed(gens): return 3 - sp.Matrix.vstack(*[g - sp.eye(3) for g in gens]).rank() if gens else 3
ok["rotations"] = Rg.T * Rg == sp.eye(3) and Rg.det() == 1 and Rp.T * Rp == sp.eye(3) and Rp * n_ == -n_ and m_.dot(n_) == 0
joined = [Rg] if CONTROL else [Rg, Rp]
fx = (fixed([]), fixed([Rg]), fixed(joined))
ok["fixed spaces"] = fx == (3, 1, 0)
# the nullity bound
rng = random.Random(20261222); bound = True; eq_seen = False
for _ in range(40):
    N = rng.randint(5, 9); k = rng.randint(0, 3); m = rng.randint(k + 1, N)
    B = sp.Matrix(N - k, N, lambda i, j: rng.randint(-3, 3)); S = B.T * B
    if S.rank() != N - k: continue
    T = sp.Matrix(N, m, lambda i, j: rng.randint(-3, 3))
    if T.rank() != m: continue
    null_pb = m - (T.T * S * T).rank(); null_S = N - S.rank()
    bound &= null_pb <= null_S
    # equality when ker S lies in the image of T: T = [ker S | others]
    if k > 0 and not eq_seen:
        T2 = sp.Matrix.hstack(*S.nullspace(), sp.Matrix(N, max(m - k, 1), lambda i, j: rng.randint(-3, 3)))
        if T2.rank() == T2.cols: eq_seen = T2.cols - (T2.T * S * T2).rank() == k
ok["nullity bound"] = bound and eq_seen and (12 - 3, 8 - 0) == (9, 8)
# the bump
r = sp.Symbol("r", nonnegative=True); X = sp.Matrix([1, -2, 2])
bump = (X.T * X)[0, 0] * sp.integrate((1 - r ** 2) ** 2 * 4 * sp.pi * r ** 2, (r, 0, 1))
ok["bump"] = bump > 0
print("tail: e^(-2t)|u'|^2 = |v'|^2 + |v|^2 + (|v|^2)' %s; form >= norm on zero-trace profiles at w = 0, 1/2, 3 and threshold 1 %s"
      % (ok["half-density"], ok["coercive"]))
print("so(3) fixed spaces (identity, rotation, joined): %s %s; nullity of injective pullbacks <= original (equality reachable) %s; bump pairing %s > 0 %s"
      % (fx, ok["fixed spaces"] and ok["rotations"], ok["nullity bound"], bump, ok["bump"]))
print("DECISIVE: v = e^(-t) u turns the weighted tail form into int (|v'|^2 + |v|^2 + w^2 e^(2t)|v|^2), which bounds the norm (threshold 1): %s"
      % (ok["half-density"] and ok["coercive"]))
print("DECISIVE: on so(3) the identity fixes 3, a rotation fixes its axis, and adding an axis-reversing element fixes 0, so the counts are 3 and 0 given Q0008's holonomies: %s"
      % (ok["fixed spaces"] and ok["rotations"]))
print("DECISIVE: an injective pullback of a positive semidefinite form has nullity at most the original's, so nullities 12 and 8 exceed 3 and 0 by 9 and 8, and the bump source is not perpendicular to the parallel scalars: %s"
      % (ok["nullity bound"] and ok["bump"]))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every claim reproduces" if good else "the checks do not reproduce: %s" % [k_ for k_, v in ok.items() if not v]))
sys.exit(0 if good else 1)
