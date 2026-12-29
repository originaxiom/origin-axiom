"""the curl of the heat kernel of symmetric waves of whole spin s on hyperbolic space, by helicity m along the way: C_m(t, r) = sum over n of the integral over v of (n n + v v) e^(-t (v v - n n + c)) times (n v / s(s + 1)...) times the spherical function.  Normed and signed by the case s = 1, where a closed form is known (on_the_leg.py)"""
import numpy as np
from scipy.special import eval_legendre
def wig(s, th):
    """d^s_{n m}(th), n, m = -s..s, by diagonalising J_y"""
    m = np.arange(-s, s + 1.); Jp = np.diag(np.sqrt(s * (s + 1) - m[:-1] * (m[:-1] + 1)), -1); Jy = (Jp - Jp.T) / 2j; w, U = np.linalg.eigh(Jy); return np.einsum("ak,xk,bk->xab", U, np.exp(-1j * np.outer(th, w)), U.conj()).real
def spherical(s, r, nth=120):
    """nodes for Phi^{ss}_{(n,v);m}(r) = (2s+1)/2 int d(cos) d^s_{nm}(th) d^s_{nm}(th') L^(-1 + i v) : returns weights W[r, th, n, m] and x = log L"""
    c, w = np.polynomial.legendre.leggauss(nth); L = np.cosh(r)[:, None] - np.sinh(r)[:, None] * c; c2 = (np.cosh(r)[:, None] * c - np.sinh(r)[:, None]) / L; a = wig(s, np.arccos(c)); b = wig(s, np.arccos(np.clip(c2, -1, 1)).ravel()).reshape(len(r), nth, 2 * s + 1, 2 * s + 1); return (2 * s + 1) / 2 * w[None, :, None, None] * a[None] * b / L[:, :, None, None], np.log(L)
def gauss(t, x, k):
    """int dv v^k e^(-t v v) e^(i v x), k = 0..3, as real numbers times i^k"""
    g = np.sqrt(np.pi / t) * np.exp(-x * x / 4 / t); return [g, g * x / 2 / t, g * (1 / 2 / t - x * x / 4 / t ** 2), g * (3 * x / 4 / t ** 2 - x ** 3 / 8 / t ** 3)][k]
def curl(s, t, r, c):
    """helicity m = 1..s; t, r arrays of one length.  v (n n + v v) gives i (n n g1 + g3)"""
    W, x = spherical(s, r); out = np.zeros((len(r), s))
    for n in range(1, s + 1):
        f = np.exp(-t * (c - n * n))[:, None] * (n * n * gauss(t[:, None], x, 1) + gauss(t[:, None], x, 3)) * n
        for m in range(1, s + 1): out[:, m - 1] += 2 * (f * (W[:, :, s + n, s + m] - W[:, :, s + n, s - m]) / 2).sum(1)              # n and - n together; odd in m
    return out
if __name__ == "__main__":
    r, t = np.array([.2, .5, .9, 1.5, 2.2]), np.array([.03, .08, .1, .3, .5]); e_ = np.exp(-r * r / (4 * t)) / (2 * np.sqrt(np.pi) * t ** 1.5); Pf = -(r * e_ / np.tanh(r) - (1 - r * r / (2 * t)) * e_) / (4 * np.pi) / np.sinh(r); q = curl(1, t, r, 1.)[:, 0]; print("s = 1, the closed form over this one, has to be one number:", Pf / q)
