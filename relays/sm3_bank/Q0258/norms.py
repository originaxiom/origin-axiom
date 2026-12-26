"""sm3: exact norms of the four channels over the Dirichlet cell of 0 less a horoball, and the coupling, from the
definitions written in card Q0258. Own code: series at the puncture, fixed-step Runge-Kutta of high order by Taylor
steps is not needed; the equation is carried by Gauss-Legendre collocation-free Taylor transport (local power series)."""
import numpy as np

PI = np.pi


def eis(tau):
    n = np.arange(1, 60)
    qn = np.exp(2j * PI * tau * n)
    return 1 + 240 * (n ** 3 * qn / (1 - qn)).sum(), 1 - 504 * (n ** 5 * qn / (1 - qn)).sum()


class Cusp:
    """the torus C/(Z + tau Z) with its puncture: c, W = y2/y1, beta, m, the two levels"""

    def __init__(self, tau, c0, dc=0.0):
        self.tau = complex(tau)
        E4, E6 = eis(self.tau)
        self.g2, self.g3 = 4 * PI ** 4 / 3 * E4, 8 * PI ** 6 / 27 * E6
        K = 90
        L = np.zeros(K + 1, complex)          # wp = 1/z^2 + sum L_k z^(2k)
        L[1], L[2] = self.g2 / 20, self.g3 / 28
        for k in range(3, K + 1):
            L[k] = 3.0 / ((2 * k + 3) * (k - 2)) * np.dot(L[1:k - 1], L[k - 2:0:-1])
        self.L = L
        self.z0 = 0.31 * np.exp(0.7j)
        c = complex(c0)
        for _ in range(40):
            r = self.res(c)
            if abs(r).max() < 1e-12:
                break
            h = 1e-6
            J = np.column_stack([(self.res(c + h) - self.res(c - h)) / (2 * h), (self.res(c + 1j * h) - self.res(c - 1j * h)) / (2 * h)])
            d = np.linalg.lstsq(J, -r, rcond=None)[0]
            c += d[0] + 1j * d[1]
            if abs(d).max() < 1e-13:
                break
        self.left = abs(self.res(c)).max()
        self.c = c + dc
        self.res(self.c)
        self.beta, self.beta2 = (M[0, 0] / M[1, 0] for M in (self.A, self.B))
        x, y, z = (np.trace(M).real for M in (self.A, self.B, self.A @ self.B))
        x, y, z = abs(x), abs(y), abs(z)      # a Markov triple up to signs
        while True:
            x, y, z = sorted((x, y, z))
            if x * y - z >= z - 1e-12:
                break
            z = x * y - z
        self.markov, self.m = (x, y, z), x
        b = self.beta.real
        self.levels = {"L2": PI - b, "Lmax": PI / x - b}
        self.a, self.b = self.frob(self.c)

    def frob(self, c, N=90):
        """y1 = z^(1/2) sum a_n z^(2n), y2 = y1 log z + z^(1/2) sum b_n z^(2n)"""
        pot = np.concatenate([[c], self.L[1:] / 4])
        a, b = np.zeros(N, complex), np.zeros(N, complex)
        a[0] = 1
        for n in range(1, N):
            p = pot[:n][::-1]
            a[n] = -np.dot(p, a[:n]) / (2 * n) ** 2
            b[n] = -(np.dot(p, b[:n]) + 4 * n * a[n]) / (2 * n) ** 2
        return a, b

    def start(self, c):
        a, b = self.frob(c)
        z, e = self.z0, 2 * np.arange(len(a)) + 0.5
        lg = np.log(z)
        s, sd = (a * z ** e).sum(), (a * e * z ** (e - 1)).sum()
        t, td = (b * z ** e).sum(), (b * e * z ** (e - 1)).sum()
        return np.array([[s * lg + t, s], [sd * lg + s / z + td, sd]])       # columns y2, y1

    def wpjet(self, z, K):
        """Taylor coefficients of wp at z"""
        k = round(z.imag / self.tau.imag)
        z = z - k * self.tau
        z = z - round(z.real)
        n = np.arange(-14, 15)
        # wp = (2 pi i)^2 (sum over n of w/(1-w)^2 + 1/12 - 2 sum q^n/(1-q^n)^2), w = q^n e^(2 pi i z)
        w = np.exp(2j * PI * (z + n * self.tau))
        far = np.abs(w) > 1
        v = np.where(far, 1 / np.where(far, w, 1), w)
        p0 = (2j * PI) ** 2 * (v / (1 - v) ** 2).sum()
        d0 = (2j * PI) ** 3 * (np.where(far, -1, 1) * v * (1 + v) / (1 - v) ** 3).sum()
        qn = np.exp(2j * PI * self.tau * np.arange(1, 40))
        p0 += (2j * PI) ** 2 * (1 / 12 - 2 * (qn / (1 - qn) ** 2).sum())
        p = np.zeros(K, complex)
        p[0], p[1] = p0, d0
        for j in range(K - 2):                 # wp'' = 6 wp^2 - g2/2
            p[j + 2] = (6 * np.dot(p[:j + 1], p[j::-1]) - (self.g2 / 2 if j == 0 else 0)) / ((j + 1) * (j + 2))
        return p

    def carry(self, c, Y, way, steps):
        K, z, h = 34, self.z0, way / steps
        if not hasattr(self, "jets"):
            self.jets = {}
        hp = h ** np.arange(K)
        for i in range(steps):
            key = (way, i)
            if key not in self.jets:
                self.jets[key] = self.wpjet(z + i * h, K) / 4
            p = self.jets[key].copy()
            p[0] += c
            out = np.zeros((2, 2), complex)
            for col in range(2):
                y = np.zeros(K, complex)
                y[0], y[1] = Y[0, col], Y[1, col]
                for j in range(K - 2):
                    y[j + 2] = -np.dot(p[:j + 1], y[j::-1]) / ((j + 1) * (j + 2))
                out[0, col] = (y * hp).sum()
                out[1, col] = (y[1:] * np.arange(1, K) * hp[:-1]).sum()
            Y = out
        return Y

    def res(self, c):
        Y0 = self.start(c)
        mats = []
        for way in (1.0 + 0j, self.tau):
            M = np.linalg.solve(Y0, self.carry(c, Y0, way, int(np.ceil(abs(way) * 14))))
            mats.append(M.T)                   # acts on the column (y2, y1), so on W
        self.A, self.B = mats
        return np.array([np.trace(self.A).imag, np.trace(self.B).imag, np.trace(self.A @ self.B).imag])

    def reW(self, z):
        """Re W for |z| < 1 near 0"""
        z2 = z ** 2
        s = np.polynomial.polynomial.polyval(z2, self.a)
        t = np.polynomial.polynomial.polyval(z2, self.b)
        return np.log(abs(z)) + (t / s).real

    def cell(self, level, nt, nr):
        """nodes and weights over the Dirichlet cell of 0 less {-Re W > level}"""
        lat = np.array([j + k * self.tau for j in range(-4, 5) for k in (-2, -1, 0, 1, 2) if (j, k) != (0, 0)])
        reach = lambda th: np.min(np.where((x := (np.exp(-1j * th)[:, None] * lat).real) > 1e-9, abs(lat) ** 2 / (2 * np.where(x > 1e-9, x, 1)), np.inf), axis=1)
        near = lambda th: np.argmin(np.where((x := (np.exp(-1j * th)[:, None] * lat).real) > 1e-9, abs(lat) ** 2 / (2 * np.where(x > 1e-9, x, 1)), np.inf), axis=1)
        grid = np.linspace(0, PI, 2001) + 1e-7
        w = near(grid)
        cuts = []
        for i in np.nonzero(w[1:] != w[:-1])[0]:
            lo, hi = grid[i], grid[i + 1]
            for _ in range(60):
                mid = (lo + hi) / 2
                if near(np.array([mid]))[0] == w[i]:
                    lo = mid
                else:
                    hi = mid
            cuts.append(lo)
        cuts = np.array(cuts)
        # half a turn of corners, each side cut once more; the other half is -z
        ends = np.concatenate([cuts, [cuts[0] + PI]])
        ends = np.concatenate([np.linspace(p, q, 3)[:-1] for p, q in zip(ends[:-1], ends[1:])] + [[ends[-1]]])
        gx, gw = np.polynomial.legendre.leggauss(nt)
        rx, rw = np.polynomial.legendre.leggauss(nr)
        th = np.concatenate([(q - p) / 2 * gx + (q + p) / 2 for p, q in zip(ends[:-1], ends[1:])])
        tw = np.concatenate([(q - p) / 2 * gw for p, q in zip(ends[:-1], ends[1:])])
        R = reach(th)
        lo, hi = np.full(len(th), 1e-3), np.minimum(R, 0.97)
        e = np.exp(1j * th)
        self.fits = bool((-self.reW(hi * e) < level).all())
        for _ in range(60):
            mid = (lo + hi) / 2
            inside = -self.reW(mid * e) > level
            lo, hi = np.where(inside, mid, lo), np.where(inside, hi, mid)
        r0 = (lo + hi) / 2
        # radius by its logarithm: r dr = r^2 d(log r)
        half = np.log(R / r0) / 2
        r = np.exp(np.log(r0)[:, None] + half[:, None] * (rx + 1))
        wt = tw[:, None] * half[:, None] * rw * r ** 2
        z = (r * e[:, None]).ravel()
        wt = wt.ravel()
        return np.concatenate([z, -z]), np.concatenate([wt, wt])


C1 = np.eye(2, dtype=complex)
Ci = np.diag([1j, -1j])
Cj = np.array([[0, 1], [-1, 0]], dtype=complex)
Ck = Ci @ Cj
e = Cj.copy()
UNITS = (C1, Ci, Cj, Ck)
D = (Cj, Ci, Ck)
FLAT = np.array([(e @ C).ravel() for C in UNITS])          # sum_mn (e C_s)_mn M_mn = u_s
INV = np.linalg.inv(FLAT)
SECT = {"up": (1, -4), "down": (1, 2), "lepton": (-3, 6)}


def consts(tau):
    n = np.arange(-30, 31)
    q = np.exp(1j * PI * tau)
    return (np.exp(1j * PI * tau * (n + 0.5) ** 2)).sum(), (np.exp(1j * PI * tau * n ** 2)).sum(), ((-1.0) ** n * np.exp(1j * PI * tau * n ** 2)).sum()


class Grid:
    """the nodes of one (tau, level), with what does not hang on the line"""

    def __init__(self, cusp, level, nt=12, nr=16):
        self.tau = cusp.tau
        self.z, self.w = cusp.cell(level, nt, nr)
        self.n = np.arange(-16, 17) / 2                      # whole and half numbers
        self.E = np.exp(2j * PI * np.outer(self.z, self.n))
        self.whole = np.abs(self.n - np.round(self.n)) < 0.1
        k = np.arange(-20, 20) + 0.5
        th1 = -1j * (np.exp(1j * PI * self.tau * k ** 2 + 1j * PI * (k - 0.5)) * np.exp(2j * PI * np.outer(self.z, k))).sum(axis=1)
        self.iw = self.w / abs(th1) ** 2
        t2, t3, t4 = consts(self.tau)
        self.d1 = PI * t2 * t3 * t4

    def coef(self, x):
        x1, x2 = x
        x1 = x1 - np.round(x1)
        m = self.n + x1
        return x1, np.exp(2j * PI * self.tau * m ** 2 + 2j * PI * m * x2)

    def v(self, x, at0=False):
        x1, c = self.coef(x)
        E = np.ones((1, len(self.n))) if at0 else self.E
        # n in Z + x1 gives the first, Z + x1 + 1/2 the second; the common factor exp(2 pi i x1 z) is left to abs below
        return x1, np.stack([E[:, self.whole] @ c[self.whole], -1j * (E[:, ~self.whole] @ c[~self.whole])], axis=1)

    def channels(self, x, y):
        """residues R_s and norms N_s"""
        x1, vx = self.v(x)
        y1, vy = self.v(y)
        f = self.iw * np.exp(-4 * PI * (x1 + y1) * self.z.imag)
        _, a = self.v(x, True)
        _, b = self.v(y, True)
        R, N = np.zeros(4, complex), np.zeros(4)
        for s, C in enumerate(UNITS):
            eC = e @ C
            R[s] = (a[0] @ eC @ b[0]) / self.d1
            if abs(R[s]) >= 1e-12:
                P = vx[:, 0] * (eC[0, 0] * vy[:, 0] + eC[0, 1] * vy[:, 1]) + vx[:, 1] * (eC[1, 0] * vy[:, 0] + eC[1, 1] * vy[:, 1])
                N[s] = (f * abs(P) ** 2).sum() / abs(R[s]) ** 2
        return R, N


def twists(sector, a, b):
    q, p = SECT[sector]
    return (q * a, 2 * q * b), (p * a, 2 * p * b)


def higgs(tau, reading="S"):
    t2, t3, t4 = consts(tau)
    S = -t2 ** 2 * (t3 ** 4 + t4 ** 4) * Ci + t4 ** 2 * (t2 ** 4 + t3 ** 4) * Cj + 1j * t3 ** 2 * (t2 ** 4 - t4 ** 4) * Ck
    return S if reading == "S" else e @ S.conj() @ e.T


def masses(u, S):
    M = (INV @ u).reshape(2, 2)
    Y = np.array([[((A.T @ e @ S @ B) * M).sum() for B in D] for A in D])
    return np.linalg.svd(Y, compute_uv=False)[::-1]


def lines(N):
    out = []
    for j in range(N):
        for k in range(N):
            if np.gcd(np.gcd(j, k), N) == 1 and (j, k) <= ((-j) % N, (-k) % N):
                out.append((j, k))
    return out


def follow(tau, dc=0.0):
    """c continued from 0 at i along a straight path"""
    c, n = 0j, 14
    for s in range(1, n + 1):
        T = Cusp(1j + (tau - 1j) * s / n, c, dc if s == n else 0.0)
        c = T.c
    return T
