#!/usr/bin/env python3
"""Gain against room: C over all shapes (one folded surface seen as a handle with a hole, and as a sphere with four holes). numpy, scipy, gcc. python3 room.py
Shape: L the length of the shortest ring on the handle (twice that on the four holes), u its twist, |u| <= L/4; traces x = 2 cosh(L/2), y = A cosh u, z = A cosh(u + L/2), A = x/sinh(L/2)."""
import os, sys, numpy as np
from scipy.integrate import quad
from scipy.interpolate import RectBivariateSpline, CubicSpline
from multiprocessing import Pool
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sm2_own_apart")); from apart import job, C
W = lambda x, lam: np.exp(-(x / lam) ** 8)
def shears(L, u): x = 2 * np.cosh(L / 2); A = x / np.sinh(L / 2); y, z = A * np.cosh(u), A * np.cosh(u + L / 2); return 2 * np.log(y / z), 2 * np.log(z / x), 2 * np.log(x / y)
def tail(d, lam): return quad(lambda t: np.exp(-d * np.exp(t)) * (1 - W(np.exp(t), lam)), np.log(lam) - 4, np.log(40 / d + 40), limit=200)[0]
LAM = np.array([6., 7., 8., 9.])
DL = np.array([0, .02, .05, .1, .15, .2, .3, .45, .65, .9, 1.3]); DV = np.array([1 / np.pi ** 2 * 1, .0020721418, .0053124002, .0110113477, .0170529909, .0234222677, .0371232460, .0600908718, .0954217627, .1478813385, .2546045813]); DV[1:] /= DL[1:]; _s = CubicSpline(DL, DV)   # zero.py, fine
slow = lambda l: np.minimum(.5, np.asarray(l) * _s(np.minimum(l, 1.6)))    # beyond 1.6 it is past what a cut of 9 can feel
def shape(a):
    L, f = a; s = shears(L, -L / 4 * f); h, n = job((s, 2000., float(np.exp(max(map(abs, s)) / 2)), 0)); return [C(h[0], l, 2) for l in LAM], [C(h[1], l, 4) for l in LAM]
if __name__ == "__main__":
    Ls = np.array([.05, .08, .12, .2, .3, .45, .65, .9, 1.2, 1.5, 1.763, 1.925]); fs = np.array([0., .5, 1.]); net = [(L, f) for L in Ls for f in fs]
    with Pool(4) as p: out = p.map(shape, net, chunksize=1)
    T = np.array([o[0][-1] for o in out]).reshape(len(Ls), 3); S = np.array([o[1] for o in out]).reshape(len(Ls), 3, 4)
    c = np.array([[S[i, j, 3] - np.log(LAM[3]) + tail(float(slow(2 * L)), LAM[3]) for j in range(3)] for i, L in enumerate(Ls)])
    print("four holes, the C without a cut, plus log d, by the length of the ring that parts (untwisted, and with the most twist):"); print("   ", {round(float(2 * L), 2): [round(float(c[i, j] + np.log(slow(2 * L))), 3) for j in (0, 2)] for i, L in enumerate(Ls)})
    h, n = job(((0., 0., 0.), 2000., 1., 1)); lim = 2 + 2 * C(h[2], 9., 6) - 2 * np.log(9.) - np.euler_gamma * 7 / 8; print("    at the end itself, from the two pieces: %.3f" % lim)   # tail(d, cut) goes like - log d - log cut - 7/8 of Euler's number
    F = RectBivariateSpline(np.append(0, Ls), fs, np.vstack([[lim] * 3, c + np.log(slow(2 * Ls))[:, None]]), kx=1, ky=2); G = RectBivariateSpline(Ls, fs, T, kx=2, ky=2)   # c + log d is smooth to the end
    top = 2 * np.arccosh(1.5); gl, wl = np.polynomial.legendre.leggauss(60); hl, vl = np.polynomial.legendre.leggauss(12); P = []
    edges = np.concatenate([[0], np.geomspace(1e-7, .12, 15), np.linspace(.12, 1.763, 9)[1:], [1.8, 1.85, 1.9, top]])
    for a, b in zip(edges[:-1], edges[1:]):
        for x, w in zip((a + b) / 2 + (b - a) / 2 * gl, (b - a) / 2 * wl):
            lo = 0. if np.sinh(x / 2) <= 1 else np.arccosh(np.sinh(x / 2)) / (x / 4)
            if lo < 1:
                for y, v in zip((lo + 1) / 2 + (1 - lo) / 2 * hl, (1 - lo) * x / 2 * vl): P.append((x, y, w * v))
    P = np.array(P); L, f, m = P.T; print("all the room: %.4f (pi^2/6 = %.4f)" % (m.sum(), np.pi ** 2 / 6)); X = np.maximum(L, Ls[0]); reg = F.ev(L, f); gt = G.ev(X, f)
    share = lambda lw, r: (m * np.exp(lw - lw.max()))[2 * L < r].sum() / (m * np.exp(lw - lw.max())).sum()
    print("share of the shapes whose ring is shorter than r (r on the four holes: 0.1, 0.3, 1), and truly apart (l < pi^2 e)")
    print("   by the room alone:", [round(float(share(0 * L, r)), 5) for r in (.1, .3, 1.)]); print("   a handle and a hole (the ring there is half as long), one crowd:", [round(float(share(gt, r)), 5) for r in (.1, .3, 1.)])
    for N in (1, 2, 3, 4):
        for e in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5): lw = N * (reg - np.log(slow(2 * L) + e)); print("   four holes, %d crowds on one shape, e = %.0e:" % (N, e), [round(float(share(lw, r)), 5) for r in (.1, .3, 1.)], " apart %.5f" % share(lw, np.pi ** 2 * e))
