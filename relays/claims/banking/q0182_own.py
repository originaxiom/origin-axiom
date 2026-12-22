#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0182: an own recomputation from the claim card's definitions (a freely varying
source on the lifted seam; stability threshold and the reciprocal countermodel), sharing nothing with the producer's code.
Exact throughout (sympy rationals and symbols). --control drops the reaction term from the relaxed energy."""
import sys
import random
import sympy as sp

CONTROL = "--control" in sys.argv
fails = []


def check(name, ok):
    if not ok:
        fails.append(name)
    return ok


c, w, k, b, x, q, t = sp.symbols("c w k b x q t", real=True)
e = sp.Matrix([1, 1, 1])
H = lambda ww: c * (3 * sp.eye(3) - e * e.T) + ww * sp.eye(3)

# 1. the uniform direction and its complement
ok1 = True
for ww in (0, sp.pi):
    Hw = H(ww)
    ok1 &= sp.simplify(Hw * e - ww * e) == sp.zeros(3, 1)
    for v in (sp.Matrix([1, -1, 0]), sp.Matrix([1, 1, -2])):
        ok1 &= sp.simplify(Hw * v - (3 * c + ww) * v) == sp.zeros(3, 1)
check("item1", ok1)

# 2. E = (w x^2 + k q^2)/2 - b x q
E = (w * x**2 + k * q**2) / 2 - b * x * q
grad0 = [sp.diff(E, v).subs({x: 0, q: 0}) for v in (x, q)]
Hess = sp.hessian(E, (x, q))
det = sp.expand(Hess.det())
qstar = sp.solve(sp.diff(E, q), q)[0]
relaxed = sp.simplify(E.subs(q, qstar))
reaction = 0 if CONTROL else 1
want_relaxed = (w - reaction * b**2 / k) * x**2 / 2
ok2 = grad0 == [0, 0] and sp.simplify(det - (w * k - b**2)) == 0 and sp.simplify(relaxed - want_relaxed) == 0


def classify(Hm):
    ev = [sp.nsimplify(v) for v in Hm.eigenvals(multiple=True)]
    if all(v > 0 for v in ev):
        return "min"
    if any(v < 0 for v in ev) and any(v > 0 for v in ev):
        return "saddle"
    return "degenerate"


rng = random.Random(182)
grid_ok, ngrid = True, 0
for _ in range(60):
    kk = sp.Rational(rng.randint(1, 40), rng.randint(1, 9))
    bb = sp.Rational(rng.randint(-40, 40), rng.randint(1, 9))
    if bb == 0:
        bb = sp.Rational(1, 3)
    # w = 0 with b != 0: saddle
    H0 = Hess.subs({w: 0, k: kk, b: bb})
    grid_ok &= classify(H0) == "saddle"
    # w = pi: the threshold by the relaxed coefficient, compared with the Hessian's class
    Hp = Hess.subs({w: sp.pi, k: kk, b: bb})
    coef = sp.simplify(want_relaxed.subs({w: sp.pi, k: kk, b: bb}) / x**2 * 2)
    predicted = "min" if coef > 0 else ("degenerate" if coef == 0 else "saddle")
    grid_ok &= classify(Hp) == predicted
    ngrid += 2
# the equality case b^2 = pi k
kk = sp.Integer(3)
bb = sp.sqrt(sp.pi * kk)
grid_ok &= classify(Hess.subs({w: sp.pi, k: kk, b: bb})) == "degenerate"
# a strict minimum of a homogeneous quadratic is the origin: the only stationary point when det != 0 is (0, 0)
sol = sp.solve([sp.diff(E, x), sp.diff(E, q)], [x, q], dict=True)
ok_zero = sol == [{x: 0, q: 0}]
check("item2", ok2 and grid_ok and ok_zero)

# 3. the bordered Hessian: Schur complement and the negative direction
ok3, nblk = True, 0
for n, m in ((2, 1), (3, 1), (3, 2), (2, 2)):
    for trial in range(8):
        # H symmetric PSD and singular: H = A A^T with A of rank n-1
        A = sp.Matrix(n, n - 1, lambda i, j: rng.randint(-3, 3))
        Hn = A * A.T
        Lm = sp.Matrix(m, m, lambda i, j: rng.randint(-2, 2))
        Km = Lm * Lm.T + sp.eye(m)
        Bm = sp.Matrix(n, m, lambda i, j: rng.randint(-3, 3))
        M = sp.BlockMatrix([[Hn, -Bm], [-Bm.T, Km]]).as_explicit()
        z = Hn.nullspace()
        if not z:
            continue
        z = z[0]
        if Bm.T * z == sp.zeros(m, 1):
            continue
        dirv = sp.Matrix.vstack(z, Km.inv() * Bm.T * z)
        second = (dirv.T * M * dirv)[0]
        expect = -(z.T * Bm * Km.inv() * Bm.T * z)[0]
        # relaxing the source: min over s of [y; s]^T M [y; s] equals y^T (H - B K^-1 B^T) y
        y = sp.Matrix(n, 1, lambda i, j: rng.randint(-3, 3))
        s = Km.inv() * Bm.T * y
        full = (sp.Matrix.vstack(y, s).T * M * sp.Matrix.vstack(y, s))[0]
        schur = (y.T * (Hn - Bm * Km.inv() * Bm.T) * y)[0]
        ok3 &= sp.simplify(second - expect) == 0 and expect < 0 and sp.simplify(full - schur) == 0
        nblk += 1
check("item3", ok3 and nblk >= 20)

# 4. the reciprocal countermodel
Erel = w * x**2 / 2 + k * (q - b * x)**2 / 2
Hr = sp.hessian(Erel, (x, q))
ok4 = sp.simplify(Hr.det() - w * k) == 0
ok4 &= sp.simplify(Erel.subs({w: 0}).subs({x: x + t, q: q + b * t}, simultaneous=True) - Erel.subs({w: 0})) == 0
ok4 &= sp.simplify(sp.diff(Erel, x) - w * x + b * sp.diff(Erel, q)) == 0
qr = sp.solve(sp.diff(Erel, q), q)[0]
ok4 &= sp.simplify(Erel.subs(q, qr) - w * x**2 / 2) == 0
# PSD for w >= 0, k > 0: trace and determinant non-negative (symbolic, positive symbols)
wp, kp = sp.symbols("wp kp", nonnegative=True)
Hrp = Hr.subs({w: wp, k: kp})
ok4 &= sp.simplify(Hrp.trace()).is_nonnegative is not False and sp.simplify(Hrp.det() - wp * kp) == 0
check("item4", ok4)

# 5. the neutral compliance
nvec = sp.Matrix([1, -1, 0])
cp, wpos = sp.symbols("cp wpos", positive=True)
comp = sp.simplify((nvec.T * H(wpos).subs(c, cp).inv() * nvec)[0])
ok5 = sp.simplify(comp - 2 / (3 * cp + wpos)) == 0
comp0 = sp.simplify((nvec.T * H(0).subs(c, cp).pinv() * nvec)[0])
ok5 &= sp.simplify(comp0 - 2 / (3 * cp)) == 0 and sp.limit(comp, wpos, 0) == 2 / (3 * cp)
check("item5", ok5)

print("DECISIVE: Q0182 item1 H(w) e = w e and complement eigenvalue 3c + w at w = 0, pi: %s" % ("holds" if ok1 else "FAILS"))
print("DECISIVE: Q0182 item2 det = wk - b^2, relaxed (w - b^2/k) x^2/2, threshold on %d grid cases plus equality, strict minima at zero source: %s" % (ngrid, "holds" if "item2" not in fails else "FAILS"))
print("DECISIVE: Q0182 item3 bordered Hessian Schur complement and negative direction on %d random singular blocks: %s" % (nblk, "holds" if "item3" not in fails else "FAILS"))
print("DECISIVE: Q0182 item4 reciprocal Erel: det wk, zero-cost shift at w = 0, off-shell identity, relaxed w x^2/2: %s" % ("holds" if ok4 else "FAILS"))
print("DECISIVE: Q0182 item5 n^T H^-1 n = 2/(3c + w), quotient value 2/(3c) at w = 0: %s" % ("holds" if ok5 else "FAILS"))
if fails:
    print("FAILED:", ", ".join(fails))
    sys.exit(1)
