"""Q0249 (refiles Q0214), banking seat V1 (fam1-v1-unset-04): own recomputation of B1974's triplet covariance, p . p, r(tau), the X_0(2)
Hauptmodul, the cusp-growth dimension law and the 3x3 Vandermonde determinant.
--control sets M_S's last entry to +1, which must fail the exact covariance check (exit 1)."""
import sys
from fractions import Fraction as F
from math import floor

import mpmath as mp
import sympy as sp

CONTROL = "--control" in sys.argv[1:]
fails = []


def check(ok, what):
    if not ok:
        fails.append(what)


a, b, c, x = sp.symbols("a b c x")
I = sp.I
rel = b**2 - a**2 - c**2


def red(e):
    """reduce a polynomial in a, b, c modulo b^2 - a^2 - c^2 (as a polynomial in b)"""
    return sp.expand(sp.rem(sp.expand(e), rel, b))


p = sp.Matrix([-a * (b**2 + c**2), c * (a**2 + b**2), I * b * (a**2 - c**2)])
MT = sp.Matrix([[I, 0, 0], [0, 0, I], [0, -I, 0]])
MS = sp.Matrix([[0, -1, 0], [-1, 0, 0], [0, 0, 1 if CONTROL else -1]])

# 1. exact covariance. T: (a, b, c) -> (i a, c, b); eta^3 -> exp(pi i/4) eta^3, so c_vec(tau+1) = exp(-pi i/4) M_T c_vec
#    requires p(i a, c, b) = M_T p. S: (a, b, c) -> L (c, b, a), L = -i tau; p has degree 3 and eta^3 -> L^{3/2} eta^3, so
#    c_vec(-1/tau) = L^{3/2} M_S c_vec requires p(c, b, a) = M_S p.
pT = p.subs({a: I * a, b: c, c: b}, simultaneous=True)
pS = p.subs({a: c, c: a}, simultaneous=True)
resT = [red(e) for e in (pT - MT * p)]
resS = [red(e) for e in (pS - MS * p)]
cov_exact = all(e == 0 for e in resT + resS)
check(cov_exact, "exact covariance")
MT2 = MT * MT
teig = [complex(sp.N(sp.exp(-I * sp.pi / 4) * ev, 30)) for ev in MT.eigenvals()]
want_eig = [complex(sp.N(e, 30)) for e in (sp.exp(I * sp.pi / 4), sp.exp(-I * sp.pi / 4), -sp.exp(-I * sp.pi / 4))]
eig_ok = len(teig) == 3 and all(min(abs(u - v) for v in want_eig) < 1e-14 for u in teig) and all(
    min(abs(u - v) for u in teig) < 1e-14 for v in want_eig)
check(MT2 == sp.diag(-1, 1, 1) and eig_ok, "M_T^2 or T-eigenvalues")
# Gamma_0(2) = <T, S T^2 S> stabilises component 0 (row and column 0 of each matrix have only the diagonal entry)
G2 = MS * MT2 * MS
stab = all(m[0, 1] == 0 and m[0, 2] == 0 and m[1, 0] == 0 and m[2, 0] == 0 for m in (MT, G2))
check(stab, "component 0 stabilised by Gamma_0(2)")

# 2. p . p = 9 a^2 b^2 c^2 modulo the Jacobi relation
pp = red(sum(e * e for e in p) - 9 * a**2 * b**2 * c**2)
check(pp == 0, "p . p")

# numerics at 40 digits
mp.mp.dps = 40


def th(tau, N=60):
    """theta_2, theta_3, theta_4 at z = 0 from their series in tau itself (theta_2's branch transported with tau, as the
    card defines it: 2 sum exp(pi i tau (n + 1/2)^2))"""
    t2 = 2 * mp.fsum(mp.exp(mp.pi * 1j * tau * (n + mp.mpf(1) / 2) ** 2) for n in range(N))
    t3 = 1 + 2 * mp.fsum(mp.exp(mp.pi * 1j * tau * n * n) for n in range(1, N))
    t4 = 1 + 2 * mp.fsum((-1) ** n * mp.exp(mp.pi * 1j * tau * n * n) for n in range(1, N))
    return t2, t3, t4


def eta(tau):
    q = mp.exp(2 * mp.pi * 1j * tau)
    return mp.exp(2 * mp.pi * 1j * tau / 24) * mp.qp(q)


def cvec(tau):
    t2, t3, t4 = th(tau)
    A, Bv, C = t2**2, t3**2, t4**2
    e3 = eta(tau) ** 3
    return [(-A * (Bv**2 + C**2)) / (24 * e3), (C * (A**2 + Bv**2)) / (24 * e3), (1j * Bv * (A**2 - C**2)) / (24 * e3)]


def num(m):
    return [[complex(m[i, j]) for j in range(3)] for i in range(3)]


MTn, MSn = num(MT), num(MS)
taus = [mp.mpc(0, 1), mp.mpc(0.3, 1.1), mp.mpc(-0.2, 0.8), mp.mpc(0.45, 0.95), mp.mpc(0.1, 1.7), mp.mpc(-0.45, 0.95)]
covn = 0
rerr = 0
herr = 0
for tau in taus:
    v, vT, vS = cvec(tau), cvec(tau + 1), cvec(-1 / tau)
    L = -1j * tau
    for i in range(3):
        covn = max(covn, abs(vT[i] - mp.exp(-mp.pi * 1j / 4) * sum(MTn[i][j] * v[j] for j in range(3))))
        covn = max(covn, abs(vS[i] - L ** mp.mpf(1.5) * sum(MSn[i][j] * v[j] for j in range(3))))
    cc = sum(e * e for e in v)
    r_direct = abs(cc) / sum(abs(e) ** 2 for e in v)
    t2, t3, t4 = th(tau)
    X = t2**4 / t3**4
    r_closed = 9 * abs(X * (1 - X)) / (abs(X) * abs(2 - X) ** 2 + abs(1 - X) * abs(1 + X) ** 2 + abs(2 * X - 1) ** 2)
    rerr = max(rerr, abs(r_direct - r_closed))
    herr = max(herr, abs((eta(tau) / eta(2 * tau)) ** 24 - 256 * (1 - X) / X**2) / abs(256 * (1 - X) / X**2))
check(covn < mp.mpf(10) ** -30, "numeric covariance %s" % mp.nstr(covn, 3))
check(rerr < mp.mpf(10) ** -30, "r closed form")
check(herr < mp.mpf(10) ** -30, "Hauptmodul")


def r_of(X):
    return sp.nsimplify(9 * sp.Abs(X * (1 - X)) / (sp.Abs(X) * sp.Abs(2 - X) ** 2 + sp.Abs(1 - X) * sp.Abs(1 + X) ** 2
                                                       + sp.Abs(2 * X - 1) ** 2))


r_half = sp.simplify(r_of(sp.Rational(1, 2)))
r_rho = sp.N(r_of(sp.exp(I * sp.pi / 3)), 40)
check(r_half == 1 and abs(r_rho - 1) < 1e-35, "r = 1 at x = 1/2 and exp(pi i/3)")

# 3. Hauptmodul invariance and sheets (exact)
t = 256 * (1 - x) / x**2
Tx, Sx = x / (x - 1), 1 - x
inv_T = sp.simplify(t.subs(x, Tx) - t) == 0
STTS = Sx.subs(x, Tx.subs(x, Tx.subs(x, Sx)))  # S(T(T(S(x))))
inv_STTS = sp.simplify(t.subs(x, STTS) - t) == 0
t0, t1, t2_ = t, sp.simplify(t.subs(x, Sx)), sp.simplify(t.subs(x, Sx.subs(x, Tx)))
sheets = (sp.simplify(t1 - 256 * x / (x - 1) ** 2) == 0 and sp.simplify(t2_ - 256 * x * (x - 1)) == 0)
check(inv_T and inv_STTS and sheets, "Hauptmodul invariance or sheets")

# 4. cusp orders (from the q-series, by own expansion) and the dimension law
#   at infinity: c_0 ~ C q^{1/8}, t ~ q^{-1};  at cusp 0 (tau = -1/tau'): c_0|S = -(L)^{3/2} c_1(tau') ~ C' q'^{-1/8},
#   t(-1/tau') = 256 x'/(1 - x')^2 ~ 2^12 q'^{1/2}
def order(f, y0=2.0, y1=3.0):
    """the exponent e of f(i y) ~ C exp(-2 pi e y), from two heights"""
    return mp.log(abs(f(mp.mpc(0, y0))) / abs(f(mp.mpc(0, y1)))) / (2 * mp.pi * (y1 - y0))


e_c0_inf = order(lambda tau: cvec(tau)[0], 6, 7)
e_c1_inf = order(lambda tau: cvec(tau)[1], 6, 7)
e_t_inf = order(lambda tau: (lambda X: 256 * (1 - X) / X**2)(th(tau)[0] ** 4 / th(tau)[1] ** 4), 6, 7)
e_t_0 = order(lambda tau: (lambda X: 256 * X / (1 - X) ** 2)(th(tau)[0] ** 4 / th(tau)[1] ** 4), 6, 7)
lead_t0 = (lambda tau: (lambda X: 256 * X / (1 - X) ** 2)(th(tau)[0] ** 4 / th(tau)[1] ** 4) / mp.exp(2 * mp.pi * 1j * tau / 2))(mp.mpc(0, 8))
ords_ok = (abs(e_c0_inf - mp.mpf(1) / 8) < 1e-6 and abs(e_c1_inf + mp.mpf(1) / 8) < 1e-6 and abs(e_t_inf + 1) < 1e-6
           and abs(e_t_0 - mp.mpf(1) / 2) < 1e-6 and abs(lead_t0 - 4096) < 1e-3)
check(ords_ok, "cusp orders")
# valence: weight 3/2, index 3: total 3/8 = 1/8 (infinity, width 1) + 2 * (-1/8) (cusp 0, width 2) + 1/2 (simple zero at
# the order-2 elliptic point (1 + i)/2)
z_ell = cvec(mp.mpc(0.5, 0.5))[0]
dz = mp.diff(lambda s: cvec(mp.mpc(0.5, 0.5) + s)[0], 0)
valence = F(1, 8) + 2 * F(-1, 8) + F(1, 2) == F(3, 2) * 3 / 12
check(abs(z_ell) < 1e-30 and abs(dz) > 1e-3 and valence, "elliptic zero / valence")
deltas = [F(0), F(1, 4), F(1, 2), F(3, 4), F(1), F(3, 2), F(2), F(3)]
dims_count = []
for d in deltas:
    ks = [k for k in range(-20, 21) if F(1, 8) - k >= F(-1, 8) - d and F(-1, 8) + F(k, 2) >= F(-1, 8) - d]
    dims_count.append(len(ks))
dims_formula = [1 + floor(d + F(1, 4)) + floor(2 * d) for d in deltas]
check(dims_count == dims_formula == [1, 1, 2, 3, 4, 5, 7, 10], "dimension law")

# 5. the Vandermonde determinant
V = sp.Matrix([[1, s, 1 / s] for s in (t0, t1, t2_)])
detV = sp.factor(sp.simplify(V.det()))
want = -(x - 2) * (x + 1) * (2 * x - 1) * (x**2 - x + 1) ** 3 / (x**3 * (x - 1) ** 3)
det_ok = sp.simplify(detV - want) == 0
x_gen = sp.Rational(1, 3) + sp.I / 7
check(det_ok and want.subs(x, x_gen) != 0, "Vandermonde")

# 6. new in the refile: the threshold, the cusp-0 parameter, the elliptic point, surjectivity
def dimcount(d):
    return sum(1 for k in range(-20, 21) if F(1, 8) - k >= F(-1, 8) - d and F(-1, 8) + F(k, 2) >= F(-1, 8) - d)


grid = [F(n, 840) for n in range(0, 2521)]
law_grid = all(dimcount(d) == 1 + floor(d + F(1, 4)) + floor(2 * d) for d in grid)
below = all(dimcount(d) == 1 for d in grid if d < F(1, 2))
thr = min(d for d in grid if dimcount(d) > 1)
check(law_grid and below and thr == F(1, 2) and dimcount(F(1, 2)) == 2 and F(-1, 8) - thr == F(-5, 8), "threshold")
# the elliptic element g = [[1, -1], [2, -1]] of Gamma_0(2) fixes (1 + i)/2 and has g^2 = -I, so a Gamma_0(2)-invariant
# function has even order there; c_0 has order 1, so f_0 (same multiplier) has odd order >= 1 and f_0/c_0 has no pole
g_ell = sp.Matrix([[1, -1], [2, -1]])
z_fix = (1 + sp.I) / 2
ell = (g_ell.det() == 1 and g_ell[1, 0] % 2 == 0 and g_ell**2 == -sp.eye(2)
       and sp.simplify((g_ell[0, 0] * z_fix + g_ell[0, 1]) / (g_ell[1, 0] * z_fix + g_ell[1, 1]) - z_fix) == 0)
check(ell, "elliptic element")
# basis f^(k) with component 0 equal to t^k c_0; components 1 and 2 are t(S x)^k c_1 and t(S T x)^k c_2, so the evaluation at
# tau is diag(c_0, c_1, c_2) times the 3 x 3 matrix, onto C^3 where the determinant and the three components are not zero
tg = mp.mpc(0.3, 1.1)
Xg = th(tg)[0] ** 4 / th(tg)[1] ** 4
detg = -(Xg - 2) * (Xg + 1) * (2 * Xg - 1) * (Xg**2 - Xg + 1) ** 3 / (Xg**3 * (Xg - 1) ** 3)
tt = lambda X: 256 * (1 - X) / X**2
shift = max(abs(tt(th(-1 / tg)[0] ** 4 / th(-1 / tg)[1] ** 4) - 256 * Xg / (Xg - 1) ** 2),
            abs(tt(1 - Xg / (Xg - 1)) - 256 * Xg * (Xg - 1)))
surj = min(abs(e) for e in cvec(tg)) > 1e-3 and abs(detg) > 1e-3 and shift < mp.mpf(10) ** -25
check(surj, "surjectivity")

print("DECISIVE: exact covariance p(i a, c, b) = M_T p and p(c, b, a) = M_S p mod b^2 - a^2 - c^2: %s; M_T^2 = diag(-1, 1, 1), T-eigenvalues exp(pi i/4), exp(-pi i/4), -exp(-pi i/4): %s; Gamma_0(2) fixes component 0: %s; numeric covariance at 6 tau < 1e-30: %s" % (cov_exact, eig_ok, stab, covn < mp.mpf(10) ** -30))
print("DECISIVE: p . p - 9 a^2 b^2 c^2 = 0 mod Jacobi: %s; closed r(tau) in x = lambda matches the direct value at 6 tau < 1e-30: %s; r = 1 at x = 1/2 and exp(pi i/3): %s" % (pp == 0, rerr < mp.mpf(10) ** -30, r_half == 1 and abs(r_rho - 1) < 1e-35))
print("DECISIVE: (eta(tau)/eta(2 tau))^24 = 256 (1 - x)/x^2 at 6 tau < 1e-30: %s; t invariant under x -> x/(x - 1) and S T^2 S: %s; sheets 256 x/(x - 1)^2, 256 x (x - 1): %s" % (herr < mp.mpf(10) ** -30, inv_T and inv_STTS, sheets))
print("DECISIVE: q-orders c_0 +1/8 and t -1 at infinity, slashed c_0 -1/8 and t ~ 4096 q^{1/2} at cusp 0: %s; c_0 has a simple zero at (1 + i)/2, valence 3/8: %s; dims %s at delta %s; Vandermonde determinant = -(x - 2)(x + 1)(2x - 1)(x^2 - x + 1)^3/(x^3 (x - 1)^3): %s" % (ords_ok, abs(z_ell) < 1e-30 and valence, dims_count, [str(d) for d in deltas], det_ok))
print("DECISIVE: dimension law at all 2521 deltas n/840 in [0, 3]: %s; dimension 1 for every delta < 1/2: %s; first jump at delta = %s, exponent bound -5/8: %s; t(-1/tau) ~ 4096 exp(pi i tau); an order-4 element of Gamma_0(2) fixes (1 + i)/2, so f_0/c_0 has no pole there: %s; evaluation onto C^3 at a generic tau: %s" % (law_grid, below, thr, F(-1, 8) - thr == F(-5, 8), ell, surj))
if fails:
    print("FAILED: " + "; ".join(fails))
    sys.exit(1)
print("all checks hold")
