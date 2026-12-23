"""Banking seat V1 (fam1-v1-unset-04), own check of Q0246: the free ground state's current down the figure-eight's cusp, and every commuting spectator twist.
Route: the real 128 of so(16) from real gamma matrices and the spin lift of the thirteen weights, traces taken on the matrices themselves; the spinor heat kernel on H^3 checked symbolically and
summed over the cusp group at finite meridian length; the lattice sums with this seat's own tails; the torus of angles by an exact cubic on the axis and an integral bound off it, and beside it
the sums themselves on a grid.  --control drops the sheet factor j from the joined transport and must fail."""
import itertools
import math
import sys
from fractions import Fraction as F

import numpy as np
import sympy as sp

CONTROL = "--control" in sys.argv[1:]
fails = []


def say(name, ok, text):
    print("DECISIVE: %s: %s: %s" % (name, text, bool(ok)))
    if not ok:
        fails.append(name)


# --- 1. the traces, on the real 128 ----------------------------------------------------------------------------------------------
a_, b_, c_ = np.array([[0., 1.], [-1., 0.]]), np.array([[0., 1.], [1., 0.]]), np.diag([1., -1.])
sk = [m for m in (np.kron(np.kron(x, y), z) for x, y, z in itertools.product((np.eye(2), b_, a_, c_), repeat=3)) if np.allclose(m, -m.T)]


def extend(s, rest):
    if len(s) == 7:
        return s
    for k, m in enumerate(rest):
        if all(np.allclose(m @ q + q @ m, 0) for q in s):
            r = extend(s + [m], rest[k + 1:])
            if r:
                return r
    return None


Z8 = np.zeros((8, 8))
g8 = [np.block([[Z8, A], [A.T, Z8]]) for A in extend([], sk)] + [np.block([[Z8, np.eye(8)], [np.eye(8), Z8]])]
om = np.linalg.multi_dot(g8)
G = [np.kron(g, np.eye(16)) for g in g8] + [np.kron(om, g) for g in g8]
w, E = np.linalg.eigh(np.kron(om, om))
P = E[:, w > 0]
half = lambda M: P.T @ M @ P
F25 = [(p, q) for p in range(5) for q in range(5)]                                 # p + q d, d^2 = 2
mul = lambda s, t: ((s[0] * t[0] + 2 * s[1] * t[1]) % 5, (s[0] * t[1] + s[1] * t[0]) % 5)
lab = lambda v, x: 2 * mul(v, mul((2, 0), mul(x, x)))[0] % 5                       # Tr(2 v x^2)
left, planes = [x for x in F25 if x != (0, 0) and x < (-x[0] % 5, -x[1] % 5)], []
while left:                                                                        # x and 2x have opposite labels: one rotation plane
    x = left.pop(0)
    left.remove(next(t for t in left if t in (mul((2, 0), x), mul((3, 0), x))))
    planes.append(x)
one = next(k for k, x in enumerate(planes) if mul((2, 0), mul(x, x)) in ((1, 0), (4, 0)))   # the plane of additive label +-1
sgn = 1 if mul((2, 0), mul(planes[one], planes[one])) == (1, 0) else -1
gen = [half(G[2 * k] @ G[2 * k + 1]) for k in range(6)]                            # square -1; the rotation generator is half of it
I128 = np.eye(128)


def U(v):                                                                          # the order-five spin lift: half of 2 pi 6 w / 5
    M = I128
    for k, x in enumerate(planes):
        t = 6 * math.pi * lab(v, x) / 5
        M = M @ (math.cos(t) * I128 + math.sin(t) * gen[k])
    return M


J = half(G[13] @ G[14])
Rc = sgn * gen[one] / 2
sq = {1, 4}
chi = lambda m, n: 64 if m % 5 == 0 == n % 5 else -1 if (m * m - 8 * n * n) % 5 in sq else 4
ok_chi = ok_b = ok_c = True
for m in range(5):
    for n in range(5):
        M = U((m, -2 * n % 5))
        ok_chi &= abs(np.trace(M) - 2 * chi(m, n)) < 1e-9
        for t in (0.0, 0.7, math.pi / 2, 2.1):                                     # the spectator factor exp(t J), t = m theta + n phi
            X = M @ (math.cos(t) * I128 + math.sin(t) * J)
            ok_b &= abs(np.trace(J @ X) + 2 * chi(m, n) * math.sin(t)) < 1e-8
            ok_c &= abs(np.trace(Rc @ X) + chi(m, n) * math.tan(2 * math.pi * m / 5) * math.cos(t)) < 1e-8
pauli = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1. + 0j, -1])]
ok_spin = True
for m, n, l in ((1, 0, .3), (3, -2, .7), (-5, 1, 1.4), (2, 3, .05)):                  # the image at the same height: tangent and spin transport in the horospherical frame
    v = np.array([m, math.sqrt(12) * n]) / math.hypot(m, math.sqrt(12) * n)
    co = 1 / math.sqrt(1 + (l * math.hypot(m, math.sqrt(12) * n) / 2) ** 2)
    si, sv = math.sqrt(1 - co * co), v[0] * pauli[0] + v[1] * pauli[1]
    t = np.trace(1j * pauli[0] @ (-.5 * 1j * (co * sv + si * pauli[2])) @ (co * np.eye(2) - si * sv @ pauli[2]))   # sigma(u) i . (-1/2) i sigma_R Pi
    ok_spin &= abs(t - v[0]) < 1e-12
fifth = np.abs(np.linalg.matrix_power(U((1, 0)), 5) - I128).max() < 1e-9 and np.abs(J @ J + I128).max() < 1e-12
say("traces", fifth and ok_chi and ok_b and ok_c and ok_spin, "the spin trace with the ground projector and the vertex is +m/q at any height; on the real 128, over all 25 residues and four spectator angles t: the 64's character is 64, -1 or 4 by the norm rule; "
    "tr(R_b H) = -2 chi sin t for the sheet, tr(R_c H) = -chi tan(2 pi m/5) cos t for the plane of label one")

# --- 2. the kernel of sign D -------------------------------------------------------------------------------------------------------
r, s = sp.symbols("r s", positive=True)
k = (4 * sp.pi * s) ** sp.Rational(-3, 2) * sp.exp(-r ** 2 / (4 * s)) * (r + s * sp.tanh(r / 2)) / sp.sinh(r)
Dd = lambda f: sp.diff(f, r) + sp.tanh(r / 2) * f                                  # D (f Pi) = i sigma_R (f' + tanh(r/2) f) Pi
Du = lambda f: sp.diff(f, r) + sp.coth(r / 2) * f                                  # and back
heat = sp.simplify(((sp.diff(k, s) - Du(Dd(k))) / k).rewrite(sp.exp)) == 0
rr = np.array([.02, .05, .1, .3, 1., 2.])
xs, ws = np.polynomial.legendre.leggauss(400)


def short(x):                                                                      # pi^-1/2 int_0^1 s^-1/2 (-(k' + tanh k)) ds, by u = x^2/(4s)
    x = np.asarray(x, float)
    u0 = x * x / 4
    y = (xs + 1) * 25
    W = ws * 25
    u = u0[..., None] + y                                                          # u from u0 to u0 + 50
    S = (x * x)[..., None] / (4 * u)
    T, sh, ch = np.tanh(x / 2)[..., None], np.sinh(x)[..., None], np.cosh(x)[..., None]
    X = x[..., None]
    p = (X + S * T) / sh
    dp = (1 + S * (1 - T * T) / 2) / sh - (X + S * T) * ch / sh ** 2
    val = (4 * math.pi * S) ** -1.5 * np.exp(-u) * (X / (2 * S) * p - dp - T * p) / np.sqrt(S) * S / u
    return (val * W).sum(-1) / math.sqrt(math.pi)


lim = short(rr) * rr ** 3 * math.pi ** 2
say("kernel", heat and abs(lim[0] - 1) < 1e-3 and abs(lim[1] - 1) < 5e-3 and (lim[:-1] >= lim[1:]).all() and lim.max() < 1 and lim.min() > 0,
    "the spinor heat kernel solves its equation on H^3; the part of sign D from heat times below one is positive, below 1/(pi^2 r^3), and tends to it as r tends to 0")

# --- 3. the sum down the cusp --------------------------------------------------------------------------------------------------------
N, M = 1500, 500                                                                   # half plane 0 < m <= N, |n| <= M; outside it, and its mirror image, q > N
mm, nn = (t.ravel() for t in np.meshgrid(np.arange(1, N + 1), np.arange(-M, M + 1), indexing="ij"))
norm5 = (mm * mm - 8 * nn * nn) % 5
ch_ = np.where((mm % 5 == 0) & (nn % 5 == 0), 64, np.where((norm5 == 1) | (norm5 == 4), -1, 4)).astype(float)
q2 = (mm * mm + 12 * nn * nn).astype(float)
q = np.sqrt(q2)
wt = mm / q2 ** 2


def outside(R):                                                                    # sum of 1/q^3 over q > R, half plane: each point against its cell (area sqrt 12, half diameter d)
    d = math.sqrt(13) / 2
    return math.pi / math.sqrt(12) * (1 / (R - 2 * d) + d / (2 * (R - 2 * d) ** 2)) * (1 + 1e-9)


tail4, tail60 = 4 * outside(N), 60 / 125 * outside(N / 5)                            # |chi| is at most 4, and 60 more on the sublattice of fives
sheet = np.zeros(len(mm)) if CONTROL else np.round(np.sin(np.pi * mm / 2))
half_S = float((ch_ * sheet * wt).sum())
c_lo, c_hi = -4 * (half_S + tail4 + tail60), -4 * (half_S - tail4 - tail60)             # -2 S, S being twice the half-plane sum
tab = np.concatenate([np.linspace(1e-3, 1, 1500), np.linspace(1.002, 14, 2500)])
gtab = short(tab) * tab ** 3 * math.pi ** 2


def C(l):                                                                          # the cusp group's part of pi^2 l^3 j at meridian length l: the trace of sigma(u) sigma_R Pi is 2 m/q at every l
    d = 2 * np.arcsinh(l * q / 2)
    return 2 * float((-2 * ch_ * sheet * mm / q * np.interp(d, tab, gtab, right=0.) * (l / d) ** 3).sum())


seq = [C(l) for l in (.4, .2, .1, .05)]
drift = [abs(x + 4 * half_S) for x in seq]
hand = 2 * (-1 + F(65, 125)) * (1 - F(1, 27)) + 4 * (4 + F(60, 125)) * (F(7, 4) / 48 + F(3, 2) / 128)
say("joined", hand == F(-11, 180) and -c_lo / 2 < -11 / 180 and 1.47 < c_lo and c_hi < 1.53,
    "the hand bound is S < -11/180 exactly, and holds; -2 S lies between 1.47 and 1.53, this seat's own tail included, inside 1.29 to 1.71")
say("limit", drift[0] > drift[1] > drift[2] > drift[3] and drift[3] < .02 and seq[3] > 1.29,
    "at meridian lengths 0.4, 0.2, 0.1, 0.05 the cusp group's part of the current, times pi^2 l^3, closes on -2 S, to 0.02 at the last")
late = []
for l in (.2, .1, .05):
    d = 2 * np.arcsinh(l * q / 2)
    late.append(2 * l * l * float((np.exp(-d * d / 4) * (d + np.tanh(d / 2)) / np.sinh(d)).sum()))
say("late", max(late) / min(late) < 1.5, "the heat kernel at time one, summed over the cusp group, is of order 1/l^2 (l^2 times it varies by less than half from 0.2 to 0.05), so times l^3 it goes to 0")

# --- 4. every angle ----------------------------------------------------------------------------------------------------------------------
T = math.tan(2 * math.pi / 5)
tm = np.array([0, 1, math.tan(4 * math.pi / 5) / T, math.tan(6 * math.pi / 5) / T, -1])
m1, n1, c1, w1 = mm, nn, ch_, wt
restG = float((np.abs(c1 * tm[m1 % 5]) * w1)[(m1 != 1) | (n1 != 0)].sum()) + tail4  # t_m is 0 on the fives
restS = float((np.abs(c1) * w1)[n1 != 0].sum()) + tail4 + tail60
X = sp.symbols("x", real=True)
pB = lambda y: y * (1 - y) * (2 - y) / 12                                             # sum sin(m pi y)/m^3 = pi^3 pB(y) on [0, 2]
low = []
for lo, hi, j in ((sp.Rational(1, 3), sp.Rational(2, 5), 0), (sp.Rational(2, 5), sp.Rational(2, 3), 1)):
    f = sp.expand(pB(X) - sp.Rational(13, 25) * pB(5 * X - 2 * j))
    low += [f.subs(X, t) for t in [lo, hi] + [z for z in sp.solve(sp.diff(f, X), X) if lo < z < hi]]
axis = float(min(sp.N(v) for v in low)) * math.pi ** 3
fourier = max(abs(sum(math.sin(m * t) / m ** 3 for m in range(1, 4000)) - math.pi ** 3 * pB(t / math.pi)) for t in (.3, 1.1, 2.5, 4.))
say("torus", fourier < 1e-7 and restG < .26 and restS < .424 and axis > .457 and axis - restS > .033 and .5 - restG > .24,
    "off its first harmonic the plane's sum is below 0.260; off the axis the sheet's sum is below 0.424, and on the axis above 0.457 wherever |cos theta| < 1/2 (the cubic's exact minimum): "
    "so |G| > 0.240 or |S| > 0.033 at every pair of angles")
A, B_ = 360, 90
small = (m1 <= 150) & (np.abs(n1) <= 50)
m2, n2, gc, sc = m1[small], n1[small], (-c1 * tm[m1 % 5] * w1)[small], (c1 * w1)[small]
th, ph = np.pi * np.arange(A + 1) / A, 2 * np.pi * np.arange(B_) / B_
em, en = np.exp(1j * np.outer(th, np.arange(151))), np.exp(1j * np.outer(np.arange(-50, 51), ph))
Mg, Ms = np.zeros((151, 101)), np.zeros((151, 101))
Mg[m2, n2 + 50], Ms[m2, n2 + 50] = gc, sc
Gv, Sv = np.abs((em @ Mg @ en).real), np.abs((em @ Ms @ en).imag)
worst = float(np.maximum(Gv / .24, Sv / .033).min())
say("grid", worst > 1.2 and float(np.maximum(Gv, Sv).min()) > .24, "the two sums themselves on 361 x 90 angles: never both inside the bounds, and the larger of the two is always above 0.24")

# --- 5. what follows on the end ------------------------------------------------------------------------------------------------------------
R, p_ = sp.symbols("R p", positive=True)
l1 = sp.integrate(sp.exp(3 * p_) * sp.exp(-2 * p_), (p_, 0, R))                       # |j| of order l^-3, volume l^2 dz, l = exp(-z)
test = sp.simplify(sp.integrate(sp.exp(-2 * p_), (p_, R, R + 1)) * sp.exp(2 * R))
src = sp.simplify(sp.integrate(sp.exp(p_), (p_, R, R + 1)) * sp.exp(-R))
say("end", sp.limit(l1, R, sp.oo) == sp.oo and not test.has(R) and not src.has(R), "the current is not integrable down the end; a test field on one unit of depth has norm of order exp(-R) and pairs with the source as exp(R)")
sys.exit(1 if fails else 0)
