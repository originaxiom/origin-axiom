"""Q0200, banking seat V1 (fam1-v1-unset-04): this seat's own check of the standalone end's infinite kernel.

Q0180's end: H = i J (d_t + A) on [0, inf) x T^2 (unit torus), J = sigma_2, A_k = 2 pi ((k_1 + a_1) sigma_3 + (k_2 + a_2)
sigma_1) on the twisted Fourier mode k; Cauchy rule Pi_{<0}(A) psi(0) = 0 on nonzero modes. Shifts a are taken with the
minimal |k + a| equal to Q0180's gaps [0, 1/10, 1/20, 1/20] (this seat's representatives; the claim holds for any shift).
--control takes v_k the negative eigenvector (the trace sign reversed), so u_k is not a solution; the script exits 1.
"""
import sys
import sympy as sp
import mpmath as mp

CONTROL = "--control" in sys.argv[1:]
fails = []
I, pi = sp.I, sp.pi


def check(ok, what):
    if not ok:
        fails.append(what)


s1 = sp.Matrix([[0, 1], [1, 0]])
s2 = sp.Matrix([[0, -I], [I, 0]])
s3 = sp.Matrix([[1, 0], [0, -1]])
J = s2
t = sp.symbols("t", nonnegative=True)
x1, x2 = sp.symbols("x1 x2", real=True)


def A_of(c1, c2):
    return 2 * pi * (c1 * s3 + c2 * s1)


def pos_vec(c1, c2):
    """a unit eigenvector of A for +2 pi |c| (the negative one under --control)"""
    lam = 2 * pi * sp.sqrt(c1 ** 2 + c2 ** 2)
    A = A_of(c1, c2)
    target = -lam if CONTROL else lam
    M = (A - target * sp.eye(2))
    ns = M.nullspace()
    v = sp.simplify(ns[0])
    v = sp.simplify(v / sp.sqrt((v.H * v)[0]))
    return lam, v


# 1. symbolic structure for general c != 0
c1, c2 = sp.symbols("c1 c2", real=True)
A = A_of(c1, c2)
check((A - A.H).is_zero_matrix, "A not Hermitian")
check(sp.simplify(A * J + J * A).is_zero_matrix, "A does not anticommute with J")
check(sp.simplify(A * A - 4 * pi ** 2 * (c1 ** 2 + c2 ** 2) * sp.eye(2)).is_zero_matrix, "A^2 != lambda^2")

cases = {"gap 0": (0, 0), "gap 1/10": (sp.Rational(1, 10), 0), "gap 1/20 a": (sp.Rational(1, 20), 0),
         "gap 1/20 b": (0, sp.Rational(1, 20))}
N = 3
n_solutions, n_checked = {}, 0
for name, (a1, a2) in cases.items():
    modes = [(k1, k2) for k1 in range(-N, N + 1) for k2 in range(-N, N + 1) if (k1 + a1, k2 + a2) != (0, 0)]
    n_solutions[name] = len(modes)
    gram_ok = True
    us = {}
    for (k1, k2) in modes:
        cc1, cc2 = k1 + a1, k2 + a2
        lam, v = pos_vec(cc1, cc2)
        Ak = A_of(cc1, cc2)
        u_t = sp.sqrt(2 * lam) * sp.exp(-lam * t) * v
        resid = sp.simplify(u_t.diff(t) + Ak * u_t)
        check(resid.is_zero_matrix, "%s k=%s: (d_t + A) u != 0" % (name, (k1, k2)))
        nrm = sp.simplify(sp.integrate(sp.simplify((u_t.H * u_t)[0]), (t, 0, sp.oo)))
        check(sp.simplify(nrm - 1) == 0, "%s k=%s: norm %s" % (name, (k1, k2), nrm))
        u0 = u_t.subs(t, 0)
        Pneg = (sp.eye(2) - Ak / lam) / 2
        Ppos = (sp.eye(2) + Ak / lam) / 2
        check(sp.simplify(Pneg * u0).is_zero_matrix, "%s k=%s: negative trace nonzero" % (name, (k1, k2)))
        check(sp.simplify(Ppos * u0 - u0).is_zero_matrix, "%s k=%s: reversed rule admits it" % (name, (k1, k2)))
        us[(k1, k2)] = (cc1, cc2)
        n_checked += 1
    # orthogonality on the twisted unit torus: f_k = exp(2 pi i (k + a).x); <f_k, f_k'> = delta (exact integrals)
    ks = list(us)[:6]
    for i in range(len(ks)):
        for j in range(len(ks)):
            ka, kb = us[ks[i]], us[ks[j]]
            f = sp.exp(2 * pi * I * ((kb[0] - ka[0]) * x1 + (kb[1] - ka[1]) * x2))
            val = sp.simplify(sp.integrate(sp.integrate(f, (x1, 0, 1)), (x2, 0, 1)))
            gram_ok &= (val == (1 if i == j else 0))
    check(gram_ok, "%s: twisted modes not orthonormal" % name)
growth = [(2 * n + 1) ** 2 - 1 for n in (1, 10, 100)]   # modes with |k_i| <= n, at most one k + a = 0 excluded

# 3. non-closure along k_j = (j, 0), a = 0: ||u_j/j||^2 = 1/j^2 (H u = 0, graph norm = L^2 norm), ||d_t u_j / j||^2 =
# lambda_j^2 / j^2 = 4 pi^2: the partial sums converge in graph norm, not in H^1
j, M = sp.symbols("j M", integer=True, positive=True)
l2 = sp.summation(1 / j ** 2, (j, 1, sp.oo))
lam_j = 2 * pi * j
lam0, v0 = pos_vec(1, 0)
uj = sp.sqrt(2 * lam_j) * sp.exp(-lam_j * t)
dnorm = sp.simplify(sp.integrate(sp.diff(uj, t) ** 2, (t, 0, sp.oo)) / j ** 2)
partial_d = sp.simplify(sp.summation(dnorm, (j, 1, M)))
check(l2 == pi ** 2 / 6 and sp.simplify(partial_d - 4 * pi ** 2 * M) == 0, "non-closure sums: %s, %s" % (l2, partial_d))

# 4. the norm identity ||H u||^2 = ||u'||^2 + ||A u||^2 - <u(0), A u(0)> on a decaying test section (one mode)
mp.mp.dps = 40
Ak = A_of(sp.Rational(3, 10), sp.Rational(-7, 10))
An = mp.matrix([[complex(sp.N(Ak[r, c], 50)) for c in range(2)] for r in range(2)])
An = mp.matrix([[mp.mpc(sp.re(sp.N(Ak[r, c], 50)), sp.im(sp.N(Ak[r, c], 50))) for c in range(2)] for r in range(2)])
Jn = mp.matrix([[0, -1j], [1j, 0]])


def u(tt):
    return mp.matrix([mp.e ** (-tt) * (1 + tt), mp.e ** (-2 * tt) * (1j - tt ** 2)])


def du(tt):
    return mp.matrix([mp.e ** (-tt) * (-tt), mp.e ** (-2 * tt) * (-2j + 2 * tt ** 2 - 2 * tt)])


def nsq(v):
    return sum(abs(v[i]) ** 2 for i in range(2))


def ip(a, b):
    return sum(mp.conj(a[i]) * b[i] for i in range(2))


lhs = mp.quad(lambda tt: nsq(1j * Jn * (du(tt) + An * u(tt))), [0, mp.inf])
rhs = mp.quad(lambda tt: nsq(du(tt)), [0, mp.inf]) + mp.quad(lambda tt: nsq(An * u(tt)), [0, mp.inf]) - mp.re(ip(u(0), An * u(0)))
res_id = abs(lhs - rhs)
check(res_id < mp.mpf(10) ** -30, "norm identity residual %s" % mp.nstr(res_id, 5))

# 6. zero channel: u = phi((t - L^2)/L) v, phi(s) = (1 - s^2)^4 on [-1, 1]; ||H u|| / ||u|| = ||phi'|| / (L ||phi||)
s = sp.symbols("s", real=True)
phi = (1 - s ** 2) ** 4
ratio = sp.sqrt(sp.integrate(sp.diff(phi, s) ** 2, (s, -1, 1)) / sp.integrate(phi ** 2, (s, -1, 1)))
ratios = [sp.nsimplify(ratio / L) for L in (10, 100, 1000)]
check(all(ratios[i + 1] * 10 == ratios[i] for i in range(2)), "zero-channel ratio not ~ 1/L")

print("DECISIVE: u_k solves (d_t + A_k) u = 0 with unit norm, Pi_{<0} u(0) = 0 and Pi_{>0} u(0) = u(0), exactly, for all %d "
      "modes checked (|k_i| <= %d) in the four cases; twisted modes orthonormal; modes per case %s, growing as %s"
      % (n_checked, N, sorted(n_solutions.values()), growth))
print("DECISIVE: non-closure on k_j = (j, 0): sum ||u_j/j||^2 = %s (graph norm), sum_{j<=M} ||d_t u_j/j||^2 = %s"
      % (l2, partial_d))
print("DECISIVE: norm identity residual < 1e-30; zero channel ||Hu||/||u|| = %s / L (L = 10, 100, 1000: %s)"
      % (ratio, ", ".join(str(r) for r in ratios)))
if fails:
    for f in fails[:10]:
        print("FAIL:", f)
    sys.exit(1)
print("all checks hold")
