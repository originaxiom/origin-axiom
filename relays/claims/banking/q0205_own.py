"""Q0205, banking seat V1 (fam1-v1-unset-04): this seat's own computation.

1. Lichnerowicz constant: the scalar curvature of the hyperbolic 3-metric (dx^2+dy^2+dz^2)/z^2 is -6, so for a flat
   twist D^2 = nabla*nabla + R/4 gives ||nabla q||^2 = ||D q||^2 + (3/2)||q||^2.
2. A finite model of the eigenspace reduction (this seat's own construction): points x = 1..P with fiber C^r,
   Hermitian vertices T_b per point, rho(q)_{x,b} = <q_x, T_b q_x>, G positive definite on the source space,
   C(q) = <rho, G rho>/2, N(q) = T(G rho(q)) q, F_eta(q) = <q, D q> + eta C(q) on the unit sphere.
   (a) the card's complement equation is the v-gradient of F_eta in the sphere chart (finite differences);
   (b) solving it by Newton for small eta: v = O(eta), reduced energy lambda + eta C(u) + O(eta^2), and the maximiser
       solves full constrained stationarity D q + eta N(q) = omega q;
   (c) polarization: C vanishes on M iff every <u_i(x), T_b u_j(x)> vanishes; on a charged band the maximiser is charged,
       on a band built neutral v = 0 and the stationary states are neutral free modes.
--control drops the feedback N from the complement equation; full stationarity then fails at the charged band (exit 1).
"""
import sys
import numpy as np
import sympy as sp

CONTROL = "--control" in sys.argv[1:]
fails = []

# ---------- 1 ----------
x, y, z = sp.symbols("x y z", positive=True)
coords = [x, y, z]
g = sp.diag(1 / z**2, 1 / z**2, 1 / z**2)
gi = g.inv()
Gam = [[[sum(gi[a, e] * (sp.diff(g[e, b], coords[c]) + sp.diff(g[e, c], coords[b]) - sp.diff(g[b, c], coords[e]))
             for e in range(3)) / 2 for c in range(3)] for b in range(3)] for a in range(3)]
def Ric(b, c):
    s = 0
    for a in range(3):
        s += sp.diff(Gam[a][b][c], coords[a]) - sp.diff(Gam[a][b][a], coords[c])
        for e in range(3):
            s += Gam[a][a][e] * Gam[e][b][c] - Gam[a][c][e] * Gam[e][b][a]
    return s
Rs = sp.simplify(sum(gi[b, c] * Ric(b, c) for b in range(3) for c in range(3)))
c1 = (Rs == -6) and sp.Rational(-1, 4) * Rs == sp.Rational(3, 2)
print("DECISIVE: Lichnerowicz: scalar curvature of H^3 is %s, so ||nabla q||^2 = ||D q||^2 + %s ||q||^2: %s"
      % (Rs, sp.Rational(-1, 4) * Rs, "holds" if c1 else "FAILS"))
if not c1:
    fails.append("lichnerowicz")

# ---------- 2: finite model ----------
rng = np.random.default_rng(20261222)
P, r = 5, 3
n = P * r
B = 3
Tb = []
for _ in range(B):                                # even generators acting on the fiber (Hermitian), as the charge vertices
    X = rng.normal(size=(r, r)) + 1j * rng.normal(size=(r, r))
    Tb.append((X + X.conj().T) / 2)
Lap = np.diag(np.full(P, 2.0)) - np.diag(np.ones(P - 1), 1) - np.diag(np.ones(P - 1), -1) + np.eye(P)   # positive
Gx = np.linalg.inv(Lap)                           # positive injective "Gauss inverse" on each component


def rho(q):
    Q = q.reshape(P, r)
    return np.array([[np.vdot(Q[i], T @ Q[i]).real for T in Tb] for i in range(P)])     # P x B


def Cf(q):
    R = rho(q)
    return 0.5 * sum(R[:, b] @ Gx @ R[:, b] for b in range(B))


def Nf(q):                                        # N(q) = T(G rho(q)) q, so that dC[w] = 2 Re<N(q), w>
    R = rho(q)
    Phi = Gx @ R                                  # potential, P x B
    Q = q.reshape(P, r)
    return np.concatenate([sum(Phi[i, b] * (Tb[b] @ Q[i]) for b in range(B)) for i in range(P)])


def make_D(lam, M, others):
    """Hermitian D with eigenvalue lam on the orthonormal columns M, the rest of the spectrum `others`"""
    Qf, _ = np.linalg.qr(np.concatenate([M, rng.normal(size=(n, n - M.shape[1])) + 1j * rng.normal(size=(n, n - M.shape[1]))], 1))
    Qf[:, :M.shape[1]] = M
    ev = np.concatenate([np.full(M.shape[1], lam), others])
    return Qf @ np.diag(ev) @ Qf.conj().T, Qf


lam = 0.7
others = np.array([-3.0, -2.1, -1.2, 1.9, 2.6, 3.3, 4.0, -4.4, 5.1, -5.7, 6.2, 7.0, -6.6])
# charged band: two random orthonormal vectors
Mc, _ = np.linalg.qr(rng.normal(size=(n, 2)) + 1j * rng.normal(size=(n, 2)))
# neutral band: vectors supported where every T_b vanishes is impossible with full T_b; instead use T_b that vanish on the
# first fiber component, and M supported on that component
Dc, Uc = make_D(lam, Mc, others[:n - 2])


def chart(u, v):
    return np.sqrt(1 - np.vdot(v, v).real) * u + v


def comp_eq(D, Pp, u, v, eta, feedback=True):
    q = chart(u, v)
    s = np.sqrt(1 - np.vdot(v, v).real)
    Nq = Nf(q) if feedback else np.zeros(n, complex)
    return (D - lam * np.eye(n)) @ v + eta * (Pp @ Nq - np.vdot(u, Nq).real * v / s)


def F(D, q, eta):
    return np.vdot(q, D @ q).real + eta * Cf(q)


def solve_v(D, Mb, u, eta, feedback=True):
    Pp = np.eye(n) - Mb @ Mb.conj().T
    # real coordinates on M-perp
    Bp = np.linalg.svd(Pp)[0][:, : n - Mb.shape[1]]
    m = Bp.shape[1]
    def resid(w):
        v = Bp @ (w[:m] + 1j * w[m:])
        e = Bp.conj().T @ comp_eq(D, Pp, u, v, eta, feedback)
        return np.concatenate([e.real, e.imag])
    w = np.zeros(2 * m)
    for _ in range(30):
        f0 = resid(w)
        if np.abs(f0).max() < 1e-14:
            break
        J = np.zeros((2 * m, 2 * m)); h = 1e-7
        for k in range(2 * m):
            e = np.zeros(2 * m); e[k] = h
            J[:, k] = (resid(w + e) - resid(w - e)) / (2 * h)
        w = w - np.linalg.solve(J, f0)
    return Bp @ (w[:m] + 1j * w[m:])


# (a) the complement equation is the gradient of F in the chart
u0 = Mc @ np.array([0.6, 0.8j])
Pp = np.eye(n) - Mc @ Mc.conj().T
v0 = Pp @ (0.05 * (rng.normal(size=n) + 1j * rng.normal(size=n)))
eta0 = 0.3
gerr = 0.0
for k in range(6):
    dv = Pp @ (rng.normal(size=n) + 1j * rng.normal(size=n))
    h = 1e-6
    fd = (F(Dc, chart(u0, v0 + h * dv), eta0) - F(Dc, chart(u0, v0 - h * dv), eta0)) / (2 * h)
    an = 2 * np.vdot(comp_eq(Dc, Pp, u0, v0, eta0), dv).real
    gerr = max(gerr, abs(fd - an))
ca = gerr < 1e-6
print("DECISIVE: complement equation = chart gradient of F_eta (finite differences, bound 1e-6): %s" % ("holds" if ca else "FAILS"))
if not ca:
    fails.append("gradient")


def sphere(th, ph):
    return Mc @ np.array([np.cos(th), np.sin(th) * np.exp(1j * ph)])


# maximiser of C on the eigensphere (CP^1), by grid then refinement
grid = [(t, p_) for t in np.linspace(0, np.pi / 2, 31) for p_ in np.linspace(0, 2 * np.pi, 61)]
th, ph = max(grid, key=lambda a: Cf(sphere(*a)))
from scipy.optimize import minimize
res = minimize(lambda a: -Cf(sphere(a[0], a[1])), [th, ph], method="Nelder-Mead", options={"xatol": 1e-12, "fatol": 1e-15})
uM = sphere(*res.x)
Cmax = Cf(uM)
coefs, vnorms, statres, charges = [], [], [], []
for eta in [1e-2, 5e-3, 2.5e-3]:
    # reduced energy maximised over the sphere (refined from uM)
    def E(a):
        u = sphere(*a)
        return F(Dc, chart(u, solve_v(Dc, Mc, u, eta, not CONTROL)), eta)
    r2 = minimize(lambda a: -E(a), res.x, method="Nelder-Mead", options={"xatol": 1e-10, "fatol": 1e-16, "maxiter": 400})
    u = sphere(*r2.x)
    v = solve_v(Dc, Mc, u, eta, not CONTROL)
    q = chart(u, v)
    coefs.append((F(Dc, q, eta) - lam) / eta - Cmax)
    vnorms.append(np.linalg.norm(v) / eta)
    g_ = Dc @ q + eta * Nf(q)
    om = np.vdot(q, g_).real
    statres.append(np.linalg.norm(g_ - om * q) / eta)
    charges.append(np.abs(rho(q)).max())
# (E - lam)/eta - Cmax = O(eta): ratio to eta bounded; v/eta bounded; stationarity residual small relative to eta
o2 = max(abs(c) / e for c, e in zip(coefs, [1e-2, 5e-3, 2.5e-3]))
cb = (o2 < 50 and max(vnorms) < 50 and max(statres) < 1e-4 and min(charges) > 1e-3 and Cmax > 1e-3)
print("DECISIVE: charged band: max C on the eigensphere > 1e-3; v = O(eta); reduced energy = lambda + eta C + O(eta^2) "
      "(|coef - Cmax| / eta < 50 at eta = 1e-2, 5e-3, 2.5e-3); full stationarity D q + eta N(q) = omega q "
      "(residual/eta < 1e-4); the stationary state charged (> 1e-3): %s" % ("holds" if cb else "FAILS"))
if not cb:
    fails.append("charged band")

# (c) neutral band: T_b with a common zero block; M supported in that block at every point
Tb_saved = Tb
Tb = []
for _ in range(B):
    X = rng.normal(size=(r - 1, r - 1)) + 1j * rng.normal(size=(r - 1, r - 1))
    T = np.zeros((r, r), complex); T[1:, 1:] = (X + X.conj().T) / 2
    Tb.append(T)
Mn = np.zeros((n, 2), complex)
for i in range(P):
    Mn[i * r, 0] = rng.normal() + 1j * rng.normal()
    Mn[i * r, 1] = rng.normal() + 1j * rng.normal()
Mn, _ = np.linalg.qr(Mn)
Dn, _ = make_D(lam, Mn, others[:n - 2])
def compressed(Mb):
    m = 0.0
    for i in range(P):
        Ui = Mb.reshape(P, r, -1)[i]          # r x k
        for T in Tb:
            m = max(m, np.abs(Ui.conj().T @ T @ Ui).max())
    return m
Cn = max(Cf(Mn @ np.array([np.cos(t), np.sin(t) * np.exp(1j * p_)])) for t, p_ in grid[::7])
un = Mn @ np.array([0.6, 0.8])
vn = solve_v(Dn, Mn, un, 1e-2)
neutral_ok = compressed(Mn) < 1e-14 and Cn < 1e-28 and np.linalg.norm(vn) < 1e-12 and np.abs(rho(chart(un, vn))).max() < 1e-14
Tb_neutral = Tb
Tb = Tb_saved
charged_ok = compressed(Mc) > 1e-3
cc = neutral_ok and charged_ok
print("DECISIVE: polarization: the band built neutral has every <u_i(x), T_b u_j(x)> = 0, C = 0 on M, v = 0 and neutral "
      "states; the charged band has a nonzero compressed matrix: %s" % ("holds" if cc else "FAILS"))
if not cc:
    fails.append("polarization")

if fails:
    print("checks failing: %s" % ", ".join(fails))
    sys.exit(1)
print("all checks hold")
