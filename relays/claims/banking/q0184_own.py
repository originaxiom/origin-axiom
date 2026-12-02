#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0184: an own recomputation of the card's displayed finite functional, sharing
nothing with the producer's code; sympy, exact.
    python3 relays/claims/banking/q0184_own.py             the decisive run
    python3 relays/claims/banking/q0184_own.py --control   the failing control: the Coulomb sign flipped
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
import sympy as sp

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True
SIGN = -1 if CONTROL else 1


def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False


c, w = sp.symbols("c w", positive=True)
e = sp.Matrix([1, 1, 1]); I3 = sp.eye(3)
B = sp.Matrix([[1, 0, -1], [-1, 1, 0], [0, -1, 1]])               # columns (1,-1,0), (0,1,-1), (-1,0,1)
BBT = B * B.T == 3 * I3 - e * e.T
D = sp.Matrix.hstack(sp.sqrt(c) * B, sp.sqrt(w) * I3)
H = sp.simplify(D * D.T)
Hform = sp.simplify(H - (c * (3 * I3 - e * e.T) + w * I3)) == sp.zeros(3, 3)
checks = []
for cv, wv in ((sp.Rational(3, 2), 0), (sp.Rational(3, 2), sp.Rational(2, 5)), (2, 1)):
    Dv = sp.Matrix.hstack(sp.sqrt(cv) * B, sp.sqrt(wv) * I3) if wv else sp.sqrt(cv) * B
    Hv = Dv * Dv.T
    kerH = Hv.nullspace(); kerDT = Dv.T.nullspace()
    same_ker = len(kerH) == len(kerDT) and all((Dv.T * v).is_zero_matrix for v in kerH)
    same_rng = Hv.rank() == Dv.rank() and sp.Matrix.hstack(Hv, Dv).rank() == Hv.rank()
    Hp = Hv.pinv()
    adm = (lambda r: (e.T * r)[0] == 0) if wv == 0 else (lambda r: True)
    pos, gauss, least, unif = True, True, True, True
    rhos = [sp.Matrix([1, -2, 1]), sp.Matrix([3, -1, -2]), sp.Matrix([1, 1, 1]), sp.Matrix([2, 0, 5])]
    for r in rhos:
        inrange = sp.Matrix.hstack(Hv, r).rank() == Hv.rank()
        if adm(r) != inrange:
            gauss = False
        if not inrange:
            continue
        Es = Dv.T * Hp * r
        gauss &= sp.simplify(Dv * Es - r) == sp.zeros(3, 1)
        V = SIGN * sp.Rational(1, 2) * (r.T * Hp * r)[0]
        pos &= sp.simplify(V) > 0
        for kv in Dv.nullspace():                                  # any other solution E_* + k has a larger norm
            least &= sp.simplify((Es.T * kv)[0]) == 0
        if wv:
            ru = (e.T * r)[0] / 3 * e                              # the uniform part of rho
            unif &= sp.simplify(sp.Rational(1, 2) * (ru.T * Hp * ru)[0] - (e.T * r)[0] ** 2 / (6 * wv)) == 0
    checks.append((str(wv), same_ker, same_rng, gauss, least, pos, unif))
lam, u1, u2 = sp.symbols("lam u1 u2")
rho = sp.Matrix([u1 ** 2 - u2 ** 2, u1 * u2 - u1 ** 2, u2 ** 2 - u1 * u2])   # a homogeneous quadratic density, e^T rho = 0
Hp = (c * (3 * I3 - e * e.T) + w * I3).pinv()
V = sp.Rational(1, 2) * (rho.T * Hp * rho)[0]
Vl = V.subs({u1: lam * u1, u2: lam * u2}, simultaneous=True)
quart = sp.simplify(Vl - lam ** 4 * V) == 0
der = sp.simplify(sp.diff(Vl, lam).subs(lam, 1) - 4 * V) == 0
F2 = u1 ** 2 + 3 * u2 ** 2
der2 = sp.simplify(sp.diff(F2.subs({u1: lam * u1, u2: lam * u2}, simultaneous=True) + Vl, lam).subs(lam, 1) - (2 * F2 + 4 * V)) == 0
show("B B^T = 3I - e e^T; D D^T = c(3I - e e^T) + w I; per w (w, ker H = ker D^T, range H = range D, Gauss solvable "
     "exactly on the admissible densities and E_* solves it, E_* least-norm, V > 0, uniform part (e^T rho)^2 / (6w))",
     (BBT, Hform, checks), BBT and Hform and all(all(x[1:]) for x in checks))
show("quadratic rho: V(lambda u) = lambda^4 V(u); dV/dlambda at 1 = 4V; with F_2 quadratic, 2 F_2 + 4V", (quart, der, der2),
     quart and der and der2)
sys.exit((1 if not ok else 0) if CONTROL else 0)
