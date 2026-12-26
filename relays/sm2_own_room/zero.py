#!/usr/bin/env python3
"""The slow wave d with no cut: the zero s = 1 - d of the zeta function of the folded surface, taken with a sign for each edge. numpy, scipy. python3 zero.py
Runs of l and runs of r one after the other act on functions on an interval; a run is a stretch by alpha and a shift by beta, and after three turns only a shift by P. The determinant of one less that action is the zeta function (Mayer's way)."""
import numpy as np
from scipy.special import zeta
from scipy.optimize import brentq
from multiprocessing import Pool
K0 = 4000
def half(x, sg, step, N, s):
    """functions of u (u = 1/z after a run begins on edge e, u in [0, e^(-x_e)]) -> functions of w at the edge after the run (w in [0, B])"""
    top = lambda e: np.exp(-x[e]); B = lambda e: np.exp(x[e])
    nodes = np.cos(np.pi * (np.arange(N) + .5) / N)                       # in log(1 + w), scaled
    pts = lambda b: np.expm1((nodes + 1) / 2 * np.log1p(b)); M = np.zeros((3 * N, 3 * N)); n = np.arange(N)
    def basis(u, b): t = np.clip(2 * np.log1p(u) / np.log1p(b) - 1, -1, 1); return (1 + u)[..., None] ** (-s) * np.cos(n * np.arccos(t)[..., None])
    for e in range(3):
        a, be, e1, sign = 1., 0., e, 1.; run = []
        for i in range(3): g = np.exp(x[e1]); be += a * g; a *= g; sign *= sg[e1]; e1 = (e1 + step) % 3; run.append((a, be, e1, sign))
        P = run[2][1]                                                     # M w = a w + be, after three turns w + P
        for a, be, e1, sign in run:
            w = pts(B(e1)); z = (a * w + be)[:, None] + P * np.arange(K0)[None]; val = np.einsum("ij,ijn->in", (a / z ** 2) ** s, basis(1 / z, top(e)))
            q = (a * w + be) / P + K0; h = 1e-5; b0 = basis(np.array([0.]), top(e))[0]; b1 = (basis(np.array([h]), top(e))[0] - b0) / h
            val += a ** s * (P ** (-2 * s) * zeta(2 * s, q)[:, None] * b0 + P ** (-2 * s - 1) * zeta(2 * s + 1, q)[:, None] * b1); M[e1 * N:(e1 + 1) * N, e * N:(e + 1) * N] += sign * val
    V = np.zeros((3 * N, 3 * N))                                          # from values at the nodes back to the next basis, whose intervals are [0, B]
    for e in range(3): V[e * N:(e + 1) * N, e * N:(e + 1) * N] = basis(pts(B(e)), B(e))
    return np.linalg.solve(V, M)
def zed(x, sg, s, N): x = np.array(x); return np.linalg.det(np.eye(3 * N) - half(-x, sg, 2, N, s) @ half(x, sg, 1, N, s))
def job(a):
    l, N = a
    if l is None: return [float(zed((0., 0., 0.), (1, 1, 1), 1., N)), float(zed((-1., 1., 0.), (1, 1, 1), 1., N))]
    t = -np.log(2 * np.cosh(l / 4) - 2); f = lambda s: zed((-t, t, 0.), (-1, -1, 1), s, N); g = l / np.pi ** 2; ds = np.append(g * np.array([.7, 1.5, 2.2]), []); v = [f(1 - d) for d in ds]
    for i in range(2):
        if v[i] * v[i + 1] < 0: return brentq(lambda d: f(1 - d), ds[i], ds[i + 1], xtol=1e-7)
    return None
if __name__ == "__main__":
    ls = [.02, .05, .1, .15, .2, .3, .45, .65, .9, 1.3]; todo = [(l, N) for l in ls for N in ((20, 28))]
    with Pool(4) as p: o = dict(zip(todo, p.map(job, todo, chunksize=1)))
    print("all signs plus, nought at s = 1? even shape, and another:", job((None, 18)))
    for l in ls:
        r = [o[k] for k in todo if k[0] == l]; d = r[1]; print("l = %.2f: d, coarse and fine: %s ; l/pi^2 = %.5f ; d over it %s, d (1 - d) over it %s" % (l, r, l / np.pi ** 2, d and round(d * np.pi ** 2 / l, 4), d and round(d * (1 - d) * np.pi ** 2 / l, 4)))
