#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0200, the standalone Dirac end's zero modes, recomputed from the card's definitions. Standard library and sympy.

    python3 relays/claims/banking/code/sm2_Q0200_zeromodes.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0200_zeromodes.py --control  # the trace space E_<0 used for E_>0: the displayed modes are not admitted, exit 1

  * For shifts alpha in {0, (1/2, 1/2), (1/3, 1/5), (sqrt 2/7, 1/3)} and frequencies k with |k_i| <= 2 and k + alpha != 0:
    - A_k = 2 pi ((k_1 + alpha_1) sigma_3 + (k_2 + alpha_2) sigma_1) has A_k^2 = lambda_k^2 I with lambda_k = 2 pi |k + alpha|;
    - v_k is its unit eigenvector for +lambda_k;
    - u_k = sqrt(2 lambda_k) e^(-lambda_k t) f_k v_k (f_k = e^(2 pi i (k + alpha) . x)) satisfies (d_t + A) u_k = 0 exactly, so H u_k = 0 for any J;
    - int_0^oo int_T |u_k|^2 = 1, and <u_k, u_k'> = 0 for k != k' (exact torus integrals);
    - the trace u_k(0) lies in E_>0 (its E_<0 part is zero) and is orthogonal to ker A_k (which is 0 here), so to any W_0 there.
  * The norm identity ||(d_t + A) u||^2 = ||u'||^2 + ||A u||^2 - <u(0), A u(0)>, symbolically:
    - u = g(t) w with g = (a + b t) e^(-c t), w a general complex 2-vector, A hermitian;
    - and with H = i J (d_t + A) for J unitary, ||H u|| = ||(d_t + A) u||.
  * Non-closure:
    - for k_j = (j, 0) at alpha = (1/3, 1/5), sum ||u_j/j||^2_graph = sum 1/j^2 converges (H u_j = 0);
    - sum ||d_t u_j/j||^2 = sum lambda_j^2/j^2 diverges (the terms tend to 4 pi^2, not to 0).
  * Reversed sign: every solution of (d_t + A) u = 0 with trace in E_<0 is e^(+lambda t) times the trace, not square integrable, and
    u_k(0) has zero E_<0 part.
  * The zero channel (k + alpha = 0, A = 0): for the bump u = phi((t - 2R)/R) w with phi(s) = (1 - s^2)^4 on |s| < 1,
    ||H u||^2/||u||^2 = C/R^2 exactly (C = 34/7 here), tending to 0.
"""
import sys, itertools
import sympy as sp

CONTROL = "--control" in sys.argv
ok = {}
t, x1, x2 = sp.symbols("t x1 x2", real=True)
s1 = sp.Matrix([[0, 1], [1, 0]]); s3 = sp.Matrix([[1, 0], [0, -1]])
ALPHAS = [(0, 0), (sp.Rational(1, 2), sp.Rational(1, 2)), (sp.Rational(1, 3), sp.Rational(1, 5)), (sp.sqrt(2) / 7, sp.Rational(1, 3))]
modes_ok = True; orth_ok = True; trace_ok = True; count = 0
for al in ALPHAS:
    U = []
    for k in itertools.product(range(-2, 3), repeat=2):
        p = (k[0] + al[0], k[1] + al[1])
        if p == (0, 0): continue
        A = 2 * sp.pi * (p[0] * s3 + p[1] * s1); lam = 2 * sp.pi * sp.sqrt(p[0] ** 2 + p[1] ** 2)
        modes_ok &= sp.simplify(A * A - lam ** 2 * sp.eye(2)) == sp.zeros(2, 2)
        # unit eigenvector for +lam: (lam + 2 pi p0, 2 pi p1) normalised, or (0, 1) direction when it vanishes
        v = sp.Matrix([lam + 2 * sp.pi * p[0], 2 * sp.pi * p[1]])
        if sp.simplify(v.norm()) == 0: v = sp.Matrix([0, 1])
        v = v / sp.sqrt(sp.simplify((v.H * v)[0, 0]))
        sgn = -1 if CONTROL else 1
        modes_ok &= sp.simplify(A * v - sgn * lam * v) == sp.zeros(2, 1)
        u = sp.sqrt(2 * lam) * sp.exp(-lam * t) * v
        modes_ok &= sp.simplify(sp.diff(u, t) + A * u) == sp.zeros(2, 1)
        modes_ok &= sp.simplify(sp.integrate(sp.simplify((u.H * u)[0, 0]), (t, 0, sp.oo)) - 1) == 0
        Pm = (sp.eye(2) - A / lam) / 2                       # the projector on E_<0
        trace_ok &= sp.simplify(Pm * u.subs(t, 0)) == sp.zeros(2, 1)
        U.append(p); count += 1
    # the torus integral of f_k conj(f_k') is 1 if k = k', else 0 (frequencies differ by a nonzero integer vector)
    for p, q in itertools.combinations(U, 2):
        d = (sp.nsimplify(p[0] - q[0]), sp.nsimplify(p[1] - q[1]))
        I_ = sp.integrate(sp.integrate(sp.exp(2 * sp.pi * sp.I * (d[0] * x1 + d[1] * x2)), (x1, 0, 1)), (x2, 0, 1))
        orth_ok &= sp.simplify(I_) == 0
ok["modes"] = modes_ok; ok["orthogonal"] = orth_ok; ok["positive trace"] = trace_ok
# the norm identity
a, b = sp.symbols("a b"); c = sp.symbols("c", positive=True)
w1, w2 = sp.symbols("w1 w2"); h11, h22 = sp.symbols("h11 h22", real=True); h12 = sp.Symbol("h12")
A = sp.Matrix([[h11, h12], [sp.conjugate(h12), h22]]); w = sp.Matrix([w1, w2]); g = (a + b * t) * sp.exp(-c * t)
u = g * w
def nrm2(f): return sp.integrate(sp.expand((f.H * f)[0, 0]), (t, 0, sp.oo))
lhs = nrm2(sp.diff(u, t) + A * u); rhs = nrm2(sp.diff(u, t)) + nrm2(A * u) - (u.subs(t, 0).H * A * u.subs(t, 0))[0, 0]
ok["norm identity"] = sp.simplify(sp.expand(lhs - rhs)) == 0
th = sp.Symbol("theta", real=True); J = sp.Matrix([[sp.cos(th), -sp.sin(th)], [sp.sin(th), sp.cos(th)]]) * sp.diag(1, sp.I)
ok["J unitary"] = sp.simplify(J.H * J) == sp.eye(2)
# non-closure
j = sp.Symbol("j", positive=True, integer=True); al = ALPHAS[2]
lam_j = 2 * sp.pi * sp.sqrt((j + al[0]) ** 2 + al[1] ** 2)
ok["non-closure"] = (sp.summation(1 / j ** 2, (j, 1, sp.oo)) == sp.pi ** 2 / 6 and sp.limit(sp.simplify(lam_j ** 2 / j ** 2), j, sp.oo) == 4 * sp.pi ** 2)
# reversed sign: (d_t + A) u = 0 with A u(0) = -lam u(0) gives u = e^(lam t) u(0)
lam = sp.Symbol("lambda", positive=True)
ok["reversed"] = sp.simplify(sp.diff(sp.exp(lam * t), t) - lam * sp.exp(lam * t)) == 0 and sp.integrate(sp.exp(2 * lam * t), (t, 0, sp.oo)) == sp.oo
# the zero channel
R = sp.Symbol("R", positive=True); s = sp.Symbol("s", real=True); phi = (1 - s ** 2) ** 4
num = sp.integrate(sp.diff(phi, s) ** 2, (s, -1, 1)) / R          # int |d_t phi((t - 2R)/R)|^2 dt = (1/R) int phi'^2 ds
den = sp.integrate(phi ** 2, (s, -1, 1)) * R
ratio = sp.simplify(num / den)
ok["zero channel"] = sp.simplify(ratio * R ** 2).is_number and sp.limit(ratio, R, sp.oo) == 0
print("modes: %d frequencies over 4 shifts; A_k^2 = lambda^2, (d_t + A) u_k = 0, norm 1 %s; distinct frequencies orthogonal %s; traces in E_>0 %s"
      % (count, ok["modes"], ok["orthogonal"], ok["positive trace"]))
print("norm identity ||(d_t + A) u||^2 = ||u'||^2 + ||A u||^2 - <u(0), A u(0)> %s (J unitary %s); non-closure: sum 1/j^2 = pi^2/6, lambda_j^2/j^2 -> 4 pi^2 %s;"
      " reversed sign grows %s; zero channel ||H u||^2/||u||^2 = %s" % (ok["norm identity"], ok["J unitary"], ok["non-closure"], ok["reversed"], ratio))
print("DECISIVE: every displayed u_k is a normalized, mutually orthogonal solution of H u = 0 with positive spectral trace and no W_0 component, at 4 shifts: %s"
      % (ok["modes"] and ok["orthogonal"] and ok["positive trace"]))
print("DECISIVE: the norm identity holds, the graph-norm partial sums of u_(j,0)/j converge while their radial derivative norms diverge, and the reversed trace sign excludes them: %s"
      % (ok["norm identity"] and ok["J unitary"] and ok["non-closure"] and ok["reversed"]))
print("DECISIVE: on a zero tangential channel slow bumps have ||H u||^2/||u||^2 = C/R^2 -> 0: %s" % ok["zero channel"])
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every claim reproduces" if good else "the checks do not reproduce: %s" % [k_ for k_, v in ok.items() if not v]))
sys.exit(0 if good else 1)
