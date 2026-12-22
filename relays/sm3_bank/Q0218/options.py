"""the four options from F_grid.json: (b) the area integral over F_+, (a) the length-weighted average over random words"""
import json, sys, numpy as np
from scipy.interpolate import RectBivariateSpline
import geod

LOGC = (0, 1, 2, 3)                 # the mass ratios: interpolate their logs


class Interp:
    def __init__(self, Fg, Lg, world):
        xs, ys = Lg["xs"], Lg["ys"]
        self.xs, self.ys = np.array(xs), np.array(ys)
        self.sp = []
        for j in range(7):
            Z = np.array([[Fg["%s,%s" % (x, y)][world][j] for y in ys] for x in xs])
            if j in LOGC:
                Z = np.log(Z)
            self.sp.append(RectBivariateSpline(self.xs, self.ys, Z, kx=3, ky=3))
        self.top = {j: Fg["%s,%s" % (xs[0], ys[-1])][world][j] for j in range(7)}

    def __call__(self, x, y):
        x = np.clip(x, 0, 0.5)
        yc = np.clip(y, self.ys[0], self.ys[-1])
        out = []
        for j in range(7):
            v = self.sp[j].ev(x, yc)
            out.append(np.exp(v) if j in LOGC else v)
        return np.array(out)


def option_b(I, nx=48, ny=400):
    """(6/pi) int over F_+ of F dx dy / y^2, nodes Gauss-Legendre; the tail above the table's top held"""
    gx, wx = np.polynomial.legendre.leggauss(nx)
    ytop = I.ys[-1]
    tot, norm = np.zeros(7), 0.0
    # pieces in y: [sqrt(3)/2, 1] with the arc, then [1, ytop] in u = 1/y
    gy, wy = np.polynomial.legendre.leggauss(ny)
    for (y0, y1) in ((np.sqrt(3) / 2, 1.0),):
        ys = 0.5 * (y1 - y0) * (gy + 1) + y0
        for yv, wv in zip(ys, 0.5 * (y1 - y0) * wy):
            xl = np.sqrt(1 - yv * yv)
            xs = 0.5 * (0.5 - xl) * (gx + 1) + xl
            ww = 0.5 * (0.5 - xl) * wx
            vals = I(xs, np.full_like(xs, yv))
            tot += (vals * ww).sum(axis=1) * wv / yv ** 2
            norm += ww.sum() * wv / yv ** 2
    u0, u1 = 1 / ytop, 1.0
    us = 0.5 * (u1 - u0) * (gy + 1) + u0
    for uv, wv in zip(us, 0.5 * (u1 - u0) * wy):
        yv = 1 / uv
        xs = 0.25 * (gx + 1)
        ww = 0.25 * wx
        vals = I(xs, np.full_like(xs, yv))
        tot += (vals * ww).sum(axis=1) * wv
        norm += ww.sum() * wv
    tail = 0.5 * u0
    topv = I(np.array([0.25]), np.array([ytop]))[:, 0]
    tot += topv * tail
    norm += tail
    return tot * 6 / np.pi, norm * 6 / np.pi


def option_a(I, nwords=2000, n=40, seed=20261202, blocks=20):
    rng = np.random.default_rng(seed)
    sums, lens = [], []
    while len(sums) < nwords:
        w = "".join(rng.choice(["L", "R"], n))
        if w in ("L" * n, "R" * n):
            continue
        p, wt, tot, ell = geod.pieces(w)
        assert abs(tot - ell) < 1e-6 * ell and (wt > -1e-12).all()
        z = geod.reduce(p)
        vals = I(z.real, z.imag)
        sums.append((vals * wt).sum(axis=1))
        lens.append(wt.sum())
    sums, lens = np.array(sums), np.array(lens)
    est = sums.sum(axis=0) / lens.sum()
    # jackknife over blocks, in ln
    k = len(sums) // blocks
    jk = []
    for b in range(blocks):
        m = np.ones(len(sums), bool)
        m[b * k:(b + 1) * k] = False
        jk.append(np.log(sums[m].sum(axis=0) / lens[m].sum()))
    jk = np.array(jk)
    err = np.sqrt((blocks - 1) / blocks * ((jk - jk.mean(axis=0)) ** 2).sum(axis=0))
    per_word = (sums / lens[:, None]).mean(axis=0)
    return est, err, per_word
