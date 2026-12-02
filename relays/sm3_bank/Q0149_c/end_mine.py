"""sm3's own canonical end L_2(tau) for the punctured torus C/(Z + tau Z) minus 0, from the definitions on the record
(B1667, B1927): the uniformising equation y'' + (wp(z)/4 + c) y = 0, the accessory parameter c fixed by real monodromy
traces, the developing map w = (lambda / 2 pi i) log z + B + O(z) with the cusp at infinity, L_2 = pi - (2 pi / lambda) Im B.
Frobenius series at 0, complex ODE transport along straight paths, Newton in c by continuation."""
import numpy as np
from scipy.integrate import solve_ivp


def eis(tau, N=200):
    q = np.exp(2j * np.pi * tau)
    n = np.arange(1, N)
    qn = q ** n
    s3 = n ** 3 * qn / (1 - qn)
    s5 = n ** 5 * qn / (1 - qn)
    return 1 + 240 * s3.sum(), 1 - 504 * s5.sum()


def laurent(tau, K=80):
    """wp(z) = 1/z^2 + sum_k c_k z^(2k) for the lattice Z + tau Z"""
    E4, E6 = eis(tau)
    g2 = 60 * (np.pi ** 4 / 45) * E4
    g3 = 140 * (2 * np.pi ** 6 / 945) * E6
    c = np.zeros(K + 1, complex)
    c[1] = g2 / 20
    c[2] = g3 / 28
    for k in range(3, K + 1):
        c[k] = 3.0 / ((2 * k + 3) * (k - 2)) * sum(c[m] * c[k - 1 - m] for m in range(1, k - 1))
    return c


def theta1(z, tau, N=30):
    n = np.arange(N)
    q = np.exp(1j * np.pi * tau)
    return 2 * np.sum((-1) ** n * q ** ((n + 0.5) ** 2) * np.sin((2 * n + 1) * np.pi * z))


class Torus:
    def __init__(self, tau):
        self.tau = complex(tau)
        self.c = laurent(self.tau)
        # wp by summing the Laurent series near 0 and by periodicity away: use theta form
        q = np.exp(1j * np.pi * self.tau)
        n = np.arange(40)
        self.t2 = 2 * np.sum(q ** ((n + 0.5) ** 2))
        self.t3 = 1 + 2 * np.sum(q ** ((n[1:]) ** 2))
        self.t4 = 1 + 2 * np.sum((-1) ** n[1:] * q ** ((n[1:]) ** 2))
        self.e1 = (np.pi ** 2 / 3) * (self.t3 ** 4 + self.t4 ** 4)

    def wp(self, z):
        k = np.round(z.imag / self.tau.imag)
        z = z - k * self.tau
        z = z - np.round(z.real)
        n = np.arange(30)
        e0 = 1j * np.pi * self.tau * (n + 0.5) ** 2
        ep = np.exp(e0 + 1j * np.pi * (2 * n + 1) * z)
        em = np.exp(e0 - 1j * np.pi * (2 * n + 1) * z)
        th1 = 2 * np.sum((-1.0) ** n * (ep - em) / 2j)
        th2 = 2 * np.sum((ep + em) / 2)
        return (np.pi * self.t3 * self.t4 * th2 / th1) ** 2 + self.e1


def frob(T, acc, z, N=160):
    """(y2, y1) and derivatives at z: y1 = z^(1/2) sum a_n z^n, y2 = y1 log z + z^(1/2) sum b_n z^n"""
    ck = T.c
    a = np.zeros(N, complex)
    b = np.zeros(N, complex)
    a[0] = 1
    for n in range(2, N, 2):
        s = acc * a[n - 2] + 0.25 * sum(ck[k] * a[n - 2 - 2 * k] for k in range(1, (n - 2) // 2 + 1) if k < len(ck))
        a[n] = -s / n ** 2
        sb = acc * b[n - 2] + 0.25 * sum(ck[k] * b[n - 2 - 2 * k] for k in range(1, (n - 2) // 2 + 1) if k < len(ck))
        b[n] = -(sb + 2 * n * a[n]) / n ** 2
    p = np.arange(N) + 0.5
    zp = z ** p
    S1 = np.sum(a * zp)
    S1d = np.sum(a * p * z ** (p - 1))
    S2 = np.sum(b * zp)
    S2d = np.sum(b * p * z ** (p - 1))
    L = np.log(z)
    y1, y1d = S1, S1d
    y2, y2d = S1 * L + S2, S1d * L + S1 / z + S2d
    return np.array([[y2, y1], [y2d, y1d]])


def transport(T, acc, z0, z1):
    def f(s, Y):
        z = z0 + s * (z1 - z0)
        y = Y[:2] + 1j * Y[2:4]
        yd = Y[4:6] + 1j * Y[6:8]
        ydd = -(T.wp(z) / 4 + acc) * y
        dz = z1 - z0
        dy = yd * dz
        dyd = ydd * dz
        return np.concatenate([dy.real, dy.imag, dyd.real, dyd.imag])
    Y0 = frob(T, acc, z0)
    out = []
    for col in range(2):
        y, yd = Y0[0, col], Y0[1, col]
        v0 = np.array([y.real, 0, y.imag, 0, yd.real, 0, yd.imag, 0])
        # single solution packed in slot 0
        v0 = np.array([y.real, 0.0, y.imag, 0.0, yd.real, 0.0, yd.imag, 0.0])
        r = solve_ivp(f, (0, 1), v0, method="DOP853", rtol=1e-13, atol=1e-15)
        v = r.y[:, -1]
        out.append((v[0] + 1j * v[2], v[4] + 1j * v[6]))
    Y1 = np.array([[out[0][0], out[1][0]], [out[0][1], out[1][1]]])
    return Y0, Y1


def monodromy(T, acc, shift, z0):
    Y0, Y1 = transport(T, acc, z0, z0 + shift)
    return np.linalg.solve(Y0, Y1)          # Y_cont = Y0 M


def imb(M):
    a = -1j / (2 * np.pi)
    Mm = M.T
    rho = Mm[1, 0] / a
    return -Mm[0, 0].imag / rho.real


def residual(T, acc, z0):
    MA = monodromy(T, acc, 1.0, z0)
    MB = monodromy(T, acc, T.tau, z0)
    return np.array([np.trace(MA).imag, np.trace(MB).imag, imb(MA) - imb(MB)]), MA, MB


def solve_c(tau, c0=0j, z0=None):
    T = Torus(tau)
    if z0 is None:
        z0 = 0.3 * np.exp(1j * np.pi / 4) * min(1.0, abs(T.tau)) * 0.9
    c = complex(c0)
    for it in range(60):
        r, MA, MB = residual(T, c, z0)
        if np.max(np.abs(r)) < 1e-11:
            break
        h = 1e-6
        r1, _, _ = residual(T, c + h, z0)
        r2, _, _ = residual(T, c + 1j * h, z0)
        J = np.column_stack([(r1 - r) / h, (r2 - r) / h])
        d = np.linalg.lstsq(J, -r, rcond=None)[0]
        c = c + d[0] + 1j * d[1]
    return T, c, MA, MB, np.max(np.abs(r)), z0


def L2(tau, c0=0j):
    T, c, MA, MB, res, z0 = solve_c(tau, c0)
    a = -1j / (2 * np.pi)                      # lambda = 1
    out = []
    for M in (MA, MB):
        Mm = M.T                               # the Moebius action on u = y2 / y1
        rho = Mm[1, 0] / a
        imb = -Mm[0, 0].imag / rho.real
        out.append((imb, abs(rho.imag) / abs(rho)))
    imb = out[0][0]
    return np.pi - 2 * np.pi * imb, c, res, out


def column(x, ys, c0=0j, tol_ab=1e-8, verbose=False):
    """L_2 along Re tau = x by continuation in small steps; each value checked by the A and B cycles agreeing"""
    out, c = [], complex(c0)
    for y in ys:
        L, c, res, ab = L2(x + 1j * y, c)
        out.append((y, L, c, res, abs(ab[0][0] - ab[1][0])))
        if verbose:
            print(*out[-1], flush=True)
        if abs(ab[0][0] - ab[1][0]) > tol_ab or res > 1e-9:
            raise RuntimeError("off the Fuchsian root at %s: %s" % (y, out[-1]))
    return out
