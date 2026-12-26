"""sm2's point 1 on B2117, made again by main: let a price be paid only where three wandering ways stand on one place. How often do three of them meet that begin at one place, exactly? The chance that three ways of i, j, k steps stand together.
By the squares and cubes of the chances: for ways in continuous steps the chance to stand at x after time t factorises over the directions, so the sum over x of p(t)^3 is a product; and the count is an integral of it over three times."""
import numpy as np
from scipy.special import ive
def one(ts, half=400):
    """p_t(x) on a line for a way that steps left or right at the rate one half each: e^-t I_x(t)"""
    x = np.arange(-half, half + 1); return np.array([ive(np.abs(x), t) for t in ts])
def count(d, T, m, n=36):
    """the mean number of meetings of m ways, each let run to T (continuous steps, one step in the mean per direction and unit of time), from one place; the first unit of time left out"""
    u, w = np.polynomial.legendre.leggauss(n); s = (np.log(T)) * (u + 1) / 2; t = np.exp(s); W = w * np.log(T) / 2 * t; half = int(6 * np.sqrt(T)) + 10; P = one(t, half)
    if m == 2: G = P @ P.T; return float((W[:, None] * W[None, :] * G**d).sum())
    G = np.einsum('ax,bx,cx->abc', P, P, P, optimize=True); return float(np.einsum('a,b,c,abc->', W, W, W, G**d))
for m, dims in ((2, (2, 3, 4, 5)), (3, (2, 3, 4))):
    for d in dims:
        r = [count(d, T, m) for T in (16, 64, 256, 1024)]; print("%d ways at once, %d directions: %s | at each fourfold: times %s, more by %s" % (m, d, " ".join("%9.4f" % v for v in r), " ".join("%.2f" % (b / a) for a, b in zip(r, r[1:])), " ".join("%.4f" % (b - a) for a, b in zip(r, r[1:]))))
