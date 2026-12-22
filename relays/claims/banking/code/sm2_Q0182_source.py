#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0182, recomputed from the card's own definitions. Standard library and sympy.

    python3 relays/claims/banking/code/sm2_Q0182_source.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0182_source.py --control  # the bilinear interaction omitted (b -> 0 in E): the saddle at w = 0 and the threshold fail, exit 1

  * E = (w x^2 + k q^2)/2 - b x q:
    - the origin is stationary, the Hessian determinant is w k - b^2, and relaxing q gives (w - b^2/k) x^2/2;
    - at w = 0 with b != 0 the origin is a saddle;
    - with w > 0 it is a strict minimum exactly when w k > b^2 (degenerate at equality, a saddle below);
    - every strict minimum is the origin, so the source there is zero.
  * General blocks [H, -B; -B^T, K], K > 0:
    - the Schur complement H - B K^-1 B^T is the second variation minimised over q;
    - for H z = 0 and B^T z != 0, the direction (z, K^-1 B^T z) has second variation -z^T B K^-1 B^T z < 0.
    Both are checked symbolically for 2 x 1 and 2 x 2 blocks, and on 200 seeded rational cases with H positive
    semidefinite of rank deficit 1 and K positive definite.
  * Erel = w x^2/2 + k (q - b x)^2/2:
    - its Hessian is positive semidefinite with determinant w k;
    - at w = 0 the shift (x, q) -> (x + t, q + b t) leaves Erel unchanged;
    - d_x Erel - w x = -b d_q Erel identically;
    - relaxing q leaves w x^2/2.
  * H(w) = c(3I - ee^T) + wI:
    - its eigenvalue on e/sqrt 3 is w;
    - n^T H^-1 n = 2/(3c + w) for n = (1, -1, 0), and the limit w -> 0 is 2/(3c), which equals n^T H(0)^+ n.
"""
import sys, random
import sympy as sp

CONTROL = "--control" in sys.argv
ok = {}
x, q, w, k, b, c, t = sp.symbols("x q w k b c t", real=True)
kp, cp, wp = sp.symbols("k c w", positive=True)
bb = 0 if CONTROL else b
E = (w * x ** 2 + k * q ** 2) / 2 - bb * x * q
Hs = sp.hessian(E, (x, q))
ok["stationary"] = all(sp.diff(E, v).subs({x: 0, q: 0}) == 0 for v in (x, q))
ok["det"] = sp.simplify(Hs.det() - (w * k - b ** 2)) == 0
qs = sp.solve(sp.diff(E, q), q)[0]
ok["relaxed"] = sp.simplify(E.subs(q, qs) - (w - b ** 2 / k) * x ** 2 / 2) == 0
# w = 0, b != 0: a saddle (eigenvalues of opposite sign for k > 0)
H0 = Hs.subs(w, 0)
ok["saddle at w = 0"] = sp.simplify(H0.det().subs(k, kp)) != 0 and all(sp.simplify(H0.det().subs({k: kp, b: bv}) < 0) == True for bv in (1, -2, sp.Rational(1, 3)))
# threshold: positive definite iff w k > b^2 (k > 0)
thr = True
for wv, kv, bv in [(2, 3, 2), (2, 3, sp.sqrt(6)), (2, 3, 3), (1, 1, sp.Rational(1, 2)), (5, 2, 4)]:
    Hn = Hs.subs({w: wv, k: kv, b: bv}); ev = [sp.nsimplify(e) for e in Hn.eigenvals()]
    want = (wv * kv > bv ** 2, wv * kv == bv ** 2)
    thr &= (all(sp.simplify(e > 0) == True for e in ev) == want[0]) and ((Hn.det() == 0) == want[1])
ok["threshold"] = thr
# every strict minimum has zero source: with det > 0 the unique stationary point is the origin
sol = sp.solve([sp.diff(E, x), sp.diff(E, q)], [x, q], dict=True)
ok["zero source"] = sol == [{x: 0, q: 0}]
# general blocks
def schur_checks(n, m, rng):
    good = True
    for _ in range(100):
        Z = sp.Matrix(n, n - 1, lambda i, j: rng.randint(-3, 3))
        H = Z * Z.T                                   # PSD, kernel of dimension >= 1
        Kz = sp.Matrix(m, m, lambda i, j: rng.randint(-2, 2)); K = Kz * Kz.T + sp.eye(m)
        B = sp.Matrix(n, m, lambda i, j: rng.randint(-3, 3))
        J = sp.BlockMatrix([[H, -B], [-B.T, K]]).as_explicit()
        u = sp.Matrix(sp.symbols("u0:%d" % n)); qv = sp.Matrix(sp.symbols("v0:%d" % m))
        V = (sp.Matrix.vstack(u, qv).T * J * sp.Matrix.vstack(u, qv))[0, 0]
        qmin = sp.solve([sp.diff(V, s) for s in qv], list(qv), dict=True)[0]
        good &= sp.expand(V.subs(qmin) - (u.T * (H - B * K.inv() * B.T) * u)[0, 0]) == 0
        for zv in H.nullspace():
            if (B.T * zv).norm() == 0: continue
            d = sp.Matrix.vstack(zv, K.inv() * B.T * zv)
            val = (d.T * J * d)[0, 0]
            good &= val == -(zv.T * B * K.inv() * B.T * zv)[0, 0] and val < 0
    return good
rng = random.Random(20261222)
ok["blocks"] = schur_checks(3, 1, rng) and schur_checks(3, 2, rng)
# the reciprocal form
Er = w * x ** 2 / 2 + k * (q - bb * x) ** 2 / 2
Hr = sp.hessian(Er, (x, q))
ok["Erel"] = (sp.simplify(Hr.det() - w * k) == 0 and sp.simplify(Er.subs(w, 0).subs({x: x + t, q: q + b * t}, simultaneous=True) - Er.subs(w, 0)) == 0
              and sp.simplify(sp.diff(Er, x) - w * x + b * sp.diff(Er, q)) == 0
              and sp.simplify(Er.subs(q, sp.solve(sp.diff(Er, q), q)[0]) - w * x ** 2 / 2) == 0
              and all(sp.simplify(e) >= 0 for e in Hr.subs({w: 1, k: 2, b: 3}).eigenvals()))
# the seam
e = sp.Matrix([1, 1, 1]); Hw = cp * (3 * sp.eye(3) - e * e.T) + wp * sp.eye(3); nvec = sp.Matrix([1, -1, 0])
comp = sp.simplify((nvec.T * Hw.inv() * nvec)[0, 0])
H0s = cp * (3 * sp.eye(3) - e * e.T)
ok["seam"] = (sp.simplify(Hw * e - wp * e) == sp.zeros(3, 1) and sp.simplify(comp - 2 / (3 * cp + wp)) == 0
              and sp.simplify(sp.limit(comp, wp, 0) - (nvec.T * H0s.pinv() * nvec)[0, 0]) == 0)
print("E: stationary %s, det w k - b^2 %s, relaxed (w - b^2/k) x^2/2 %s, saddle at w = 0 %s, threshold w k > b^2 %s, unique stationary point the origin %s"
      % (ok["stationary"], ok["det"], ok["relaxed"], ok["saddle at w = 0"], ok["threshold"], ok["zero source"]))
print("blocks: Schur complement and the negative direction (z, K^-1 B^T z) on 200 seeded cases %s; Erel %s; seam: H e = w e, n^T H^-1 n = %s %s" % (ok["blocks"], ok["Erel"], comp, ok["seam"]))
print("DECISIVE: E has a saddle at w = 0 for b != 0, a strict minimum exactly when w k > b^2 (degenerate at equality), and its only stationary point is the source-free origin: %s"
      % all(ok[k_] for k_ in ("stationary", "det", "relaxed", "saddle at w = 0", "threshold", "zero source")))
print("DECISIVE: relaxing a positive-definite source block leaves H - B K^-1 B^T, and H z = 0 with B^T z != 0 gives a strictly negative direction, so stability needs B^T ker H = 0: %s" % ok["blocks"])
print("DECISIVE: Erel has a positive semidefinite Hessian with determinant w k, the zero-cost shift at w = 0, d_x Erel - w x = -b d_q Erel, relaxed energy w x^2/2,"
      " and the seam compliance is 2/(3c + w) with the quotient's limit at w = 0: %s" % (ok["Erel"] and ok["seam"]))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every claim reproduces" if good else "the checks do not reproduce: %s" % [k_ for k_, v in ok.items() if not v]))
sys.exit(0 if good else 1)
