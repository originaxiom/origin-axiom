"""sm3's Hejhal collocation for Q0122, from the card's definitions (numpy, scipy; mpmath only for checks).
Points of H^3 are (z, t); gamma acts by the quaternion formula; s(z, t) = [[sqrt t, z/sqrt t], [0, 1/sqrt t]];
k(gamma, x) = s(gamma x)^-1 gamma s(x) in SU(2)."""
import cmath
import math
import numpy as np
from scipy.interpolate import CubicSpline
import zw_mine as Z

SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]], dtype=complex)
SZ = np.array([[1, 0], [0, -1]], dtype=complex)


def act(g, z, t):
    a, b, c, d = g[0][0], g[0][1], g[1][0], g[1][1]
    den = abs(c * z + d) ** 2 + abs(c) ** 2 * t * t
    zp = ((a * z + b) * np.conj(c * z + d) + a * np.conj(c) * t * t) / den
    return zp, t / den


def smat(z, t):
    r = math.sqrt(t)
    return np.array([[r, z / r], [0, 1 / r]], dtype=complex)


def kfac(g, z, t):
    zp, tp = act(g, z, t)
    return np.linalg.inv(smat(zp, tp)) @ np.array(g, dtype=complex) @ smat(z, t)


# ---------- K_nu(x) for complex nu, real x > 0: K_nu(x) = int_0^inf exp(-x cosh u) cosh(nu u) du (trapezoid; the
# integrand is analytic and decays double-exponentially, so the trapezoid converges geometrically)
def besselk_grid(nu, xs, h=0.01):
    xs = np.asarray(xs, dtype=float)
    umax = math.acosh(max(1.0, 60.0 / xs.min()))
    u = np.arange(0, umax + h, h)
    w = np.full(u.shape, h)
    w[0] = h / 2
    E = np.exp(-np.outer(xs, np.cosh(u)))
    return E @ (w * np.cosh(nu * u))


class KSpline:
    """K_nu on [xmin, xmax] by a cubic spline in log x of real and imaginary parts"""

    def __init__(self, nu, xmin, xmax, n=1500):
        self.lx = np.linspace(math.log(xmin), math.log(xmax), n)
        v = besselk_grid(nu, np.exp(self.lx))
        self.re = CubicSpline(self.lx, v.real)
        self.im = CubicSpline(self.lx, v.imag)

    def __call__(self, x):
        l = np.log(x)
        return self.re(l) + 1j * self.im(l)


# ---------- the group: elements by word enumeration
def enumerate_group(A, B, maxlen):
    gens = Z.gens_of(A, B)
    I = (Z.ZW(1), Z.ZW(0), Z.ZW(0), Z.ZW(1))
    key = lambda M: tuple((x.a, x.b) for x in M)
    seen = {key(I): I}
    layer = [I]
    for _ in range(maxlen):
        new = []
        for M in layer:
            for ch in "abAB":
                N = Z.mm(M, gens[ch])
                k = key(N)
                if k not in seen:
                    seen[k] = N
                    new.append(N)
        layer = new
    return list(seen.values())


class Cusp:
    """the translations at infinity: a basis v1, v2 with their signs (the spin character), as group elements"""

    def __init__(self, T1, T2):
        self.T = [np.array(Z.cmat(T1)), np.array(Z.cmat(T2))]
        self.v = [self.T[0][0, 1] / self.T[0][0, 0], self.T[1][0, 1] / self.T[1][0, 0]]
        self.sign = [int(round(self.T[0][0, 0].real)), int(round(self.T[1][0, 0].real))]
        M = np.array([[self.v[0].real, self.v[1].real], [self.v[0].imag, self.v[1].imag]])
        self.Minv = np.linalg.inv(M)

    def reduce(self, z):
        """the translation element taking z into the parallelogram centred at 0, and the reduced z"""
        c = self.Minv @ np.array([z.real, z.imag])
        n = -np.floor(c + 0.5).astype(int)
        g = np.linalg.matrix_power(self.T[0], n[0]) @ np.linalg.matrix_power(self.T[1], n[1])
        return g, z + n[0] * self.v[0] + n[1] * self.v[1]

    def dual(self, R):
        """mu with Re(conj(mu) v_i) in Z + (0 or 1/2) by the sign of T_i, |mu| <= R"""
        V = np.array([[self.v[0].real, self.v[0].imag], [self.v[1].real, self.v[1].imag]])
        Dm = np.linalg.inv(V)            # columns: the dual basis, mu_k . v_l = delta_kl, with Re(conj(mu) v) = mu . v
        sh = [0.0 if s == 1 else 0.5 for s in self.sign]
        out = []
        N = int(R * 4 / min(np.linalg.norm(Dm[:, 0]), np.linalg.norm(Dm[:, 1]))) + 4
        for i in range(-N, N + 1):
            for j in range(-N, N + 1):
                m = (i + sh[0]) * Dm[:, 0] + (j + sh[1]) * Dm[:, 1]
                if 0 < np.hypot(*m) <= R:
                    out.append(complex(m[0], m[1]))
        return np.array(out)


def pullback(z, t, cusp, cands, maxit=200):
    """greedy: translate into the parallelogram, apply the candidate raising the height most, until none does"""
    g_tot = np.eye(2, dtype=complex)
    for _ in range(maxit):
        g, z = cusp.reduce(z)
        g_tot = g @ g_tot
        best, bt = None, t * (1 + 1e-12)
        for G in cands:
            c, d = G[1, 0], G[1, 1]
            tn = t / (abs(c * z + d) ** 2 + abs(c) ** 2 * t * t)
            if tn > bt:
                best, bt = G, tn
        if best is None:
            return z, t, g_tot
        z, t = act(best, z, t)
        g_tot = best @ g_tot
    raise RuntimeError("pullback did not settle")


class Problem:
    """a Hejhal system: the group's candidates, the cusp, a height Y, a radius R, a grid n1 x n2; kind 'dirac' or 'maass'"""

    def __init__(self, A, B, T1, T2, kind, Y, R, n1, n2, maxlen=7, cmax2=4.0):
        self.kind = kind
        els = enumerate_group(A, B, maxlen)
        cands = []
        for M in els:
            G = np.array(Z.cmat(M))
            if abs(G[1, 0]) > 1e-9 and abs(G[1, 0]) ** 2 <= cmax2 + 1e-9:
                cands.append(G)
        self.cands = np.array(cands)
        self.cusp = Cusp(T1, T2)
        if kind == "maass":
            self.cusp.sign = [1, 1]
        self.Y, self.R = Y, R
        self.mu = self.cusp.dual(R)
        xs = []
        for i1 in range(n1):
            for i2 in range(n2):
                xi1 = (i1 + 0.5) / n1 - 0.5
                xi2 = (i2 + 0.5) / n2 - 0.5
                xs.append(xi1 * self.cusp.v[0] + xi2 * self.cusp.v[1])
        self.z = np.array(xs)
        self.w, self.tw, self.K = [], [], []
        for z in self.z:
            zw, tw, g = self.pull(z, Y)
            self.w.append(zw)
            self.tw.append(tw)
            self.K.append(np.conj(kfac(g, z, Y)) if kind == "dirac" else None)
        self.w, self.tw = np.array(self.w), np.array(self.tw)
        self.phx = np.exp(2j * np.pi * np.real(np.outer(self.z, np.conj(self.mu))))
        self.phw = np.exp(2j * np.pi * np.real(np.outer(self.w, np.conj(self.mu))))
        self.am = np.exp(1j * np.angle(self.mu))
        self.xx = 2 * np.pi * np.abs(self.mu) * Y
        self.xw = 2 * np.pi * np.outer(self.tw, np.abs(self.mu))

    def pull(self, z, t):
        g_tot = np.eye(2, dtype=complex)
        C, Dd = self.cands[:, 1, 0], self.cands[:, 1, 1]
        for _ in range(500):
            g, z = self.cusp.reduce(z)
            g_tot = g @ g_tot
            tn = t / (np.abs(C * z + Dd) ** 2 + np.abs(C) ** 2 * t * t)
            i = int(np.argmax(tn))
            if tn[i] <= t * (1 + 1e-12):
                return z, t, g_tot
            z, t = act(self.cands[i], z, t)
            g_tot = self.cands[i] @ g_tot
        raise RuntimeError("pullback did not settle")

    def matrix(self, lam):
        xs = np.concatenate([self.xx, self.xw.ravel()])
        lo, hi = xs.min() * 0.99, min(xs.max(), 80.0) * 1.01
        if self.kind == "maass":
            Ks = KSpline(1j * lam, lo, hi)
            kx = np.where(self.xx < 80, Ks(np.minimum(self.xx, 80)), 0).real
            kw = np.where(self.xw < 80, Ks(np.minimum(self.xw, 80)), 0).real
            V = self.phw * (self.tw[:, None] * kw) - self.phx * (self.Y * kx)[None, :]
            return V
        K1 = KSpline(1j * lam - 0.5, lo, hi)
        k1x = np.where(self.xx < 80, K1(np.minimum(self.xx, 80)), 0)
        k1w = np.where(self.xw < 80, K1(np.minimum(self.xw, 80)), 0)
        k2x, k2w = np.conj(k1x), np.conj(k1w)
        # psi_mu components at x (height Y) and at w
        ux = self.phx * (self.Y ** 1.5 * k1x)[None, :]
        lx = self.phx * (self.Y ** 1.5 * (-1j) * self.am * k2x)[None, :]
        uw = self.phw * (self.tw[:, None] ** 1.5 * k1w)
        lw = self.phw * (self.tw[:, None] ** 1.5 * (-1j) * self.am[None, :] * k2w)
        Kq = np.array(self.K)
        top = uw - (Kq[:, 0, 0][:, None] * ux + Kq[:, 0, 1][:, None] * lx)
        bot = lw - (Kq[:, 1, 0][:, None] * ux + Kq[:, 1, 1][:, None] * lx)
        return np.vstack([top, bot])

    def sigmas(self, lam, k=3):
        V = self.matrix(lam)
        V = V / np.linalg.norm(V, axis=0)[None, :]
        s = np.linalg.svd(V, compute_uv=False)
        return np.sort(s)[:k]
