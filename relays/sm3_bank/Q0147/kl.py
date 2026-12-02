"""the polar quadrature nodes of card Q0147 (sm3): python3 kl.py 40 40 -> kl_nodes_40_40.npz"""
import json, os, numpy as np, warnings
from multiprocessing import Pool
warnings.filterwarnings("ignore")
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Q0163"))
import end_mine as E
import conf

TAU = 2j * np.sqrt(3)
U = conf.Uni(TAU, 0.69)
A = -1j / (2 * np.pi)
HX, HY = 0.5, np.sqrt(3)


def dens(z):
    r = abs(z)
    if r < 1e-6:
        return 1.0 / (r * (np.log(1 / r) + 2 * np.pi * U.imb)) if r > 0 else 0.0
    y1, y2, W = conf.density_at(U, z)
    u = A * y2 / y1 + 1j * U.imb
    return abs(A * W / y1 ** 2) / u.imag


def R_of(th):
    c, s = np.cos(th), np.sin(th)
    return min(HX / abs(c) if abs(c) > 1e-15 else np.inf, HY / abs(s) if abs(s) > 1e-15 else np.inf)


RHO = 0.25
CC = np.log(1 / RHO) + 2 * np.pi * U.imb


def job(args):
    """outer: r from RHO to R(th), Gauss-Legendre; inner: sigma = ln(RHO / r) = CC (1 / v - 1), v in (0, 1), Gauss-Legendre"""
    th, w_th, ts, wts, inner = args
    out = []
    if inner:
        for v, wv in zip(ts, wts):
            sig = CC * (1 / v - 1)
            r = RHO * np.exp(-sig)
            z = r * np.exp(1j * th)
            out.append((z, dens(z), w_th * wv * (CC / v ** 2) * r * r))   # dx dy = r^2 d sigma d th
    else:
        R = R_of(th)
        for t, wt in zip(ts, wts):
            r = RHO + (R - RHO) * t
            z = r * np.exp(1j * th)
            out.append((z, dens(z), w_th * wt * (R - RHO) * r))
    return out


if __name__ == "__main__":
    n_th, n_t = int(sys.argv[1]), int(sys.argv[2])
    corners = sorted([np.arctan2(HY, HX), np.arctan2(HY, -HX), np.arctan2(-HY, -HX) + 2 * np.pi, np.arctan2(-HY, HX) + 2 * np.pi])
    edges = corners + [corners[0] + 2 * np.pi]
    g, w = np.polynomial.legendre.leggauss(n_th)
    gt, wt = np.polynomial.legendre.leggauss(n_t)
    ts, wts = 0.5 * (gt + 1), 0.5 * wt
    jobs = []
    for a, b in zip(edges[:-1], edges[1:]):
        for gi, wi in zip(g, w):
            jobs.append((0.5 * (b - a) * gi + 0.5 * (a + b), 0.5 * (b - a) * wi, ts, wts, False))
    m = 4 * n_th
    for k in range(m):
        jobs.append((2 * np.pi * k / m, 2 * np.pi / m, ts, wts, True))
    with Pool(4) as P:
        res = [p for part in P.map(job, jobs) for p in part]
    z = np.array([r[0] for r in res]); d = np.array([r[1] for r in res]); wq = np.array([r[2] for r in res])
    np.savez("kl_nodes_%d_%d.npz" % (n_th, n_t), z=z, d=d, w=wq)
    print("done", len(z), "(the area is summed in check.py, the deepest nodes in sigma, where r underflows)")
