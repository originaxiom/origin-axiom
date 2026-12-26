#!/usr/bin/env python3
"""One crowd or two: C, the sum of e^(-length) over all rings (both directions), each ring once, for shapes of one folded surface seen as a handle with a hole and as a sphere with four holes, and for the end. numpy, gcc. python3 apart.py"""
import ctypes, os, subprocess, tempfile, sys, numpy as np
from multiprocessing import Pool
here = os.path.dirname(os.path.abspath(__file__)); NB = 4000; mid = (np.arange(NB) + .5) / 200
def lib():
    so = os.path.join(tempfile.mkdtemp(), "p.so"); subprocess.run(["gcc", "-O2", "-shared", "-fPIC", "-o", so, os.path.join(here, "paths.c"), "-lm"], check=True); L = ctypes.CDLL(so); L.run.restype = ctypes.c_long; L.run.argtypes = [ctypes.c_double] * 5 + [ctypes.c_int, ctypes.c_void_p]; return L
def job(a):
    sh, T, marg, mode = a; h = np.zeros((6, NB)); n = lib().run(*sh, T, marg, mode, h.ctypes.data); m = np.where(h[:3] > 0, h[3:] / np.maximum(h[:3], 1e-300), mid); return [(h[k], m[k]) for k in range(3)], n
def C(h, lam, mult):                                        # the soft sum over rings once: sum_k mu(k)/k f_k, f(l) = e^(-l) w(l)
    w = lambda l: np.exp(-l) * np.exp(-(l / lam) ** 8); mu = [0, 1, -1, -1, 0, -1, 1, -1, 0, 0, 1, -1, 0, -1]
    return mult * sum(mu[k] / k * (h[0] * w(k * h[1])).sum() for k in range(1, 14) if mu[k])
if __name__ == "__main__":
    T = 5000.; ts = [0., -.4, -1., -2., -3., -4., -5.]; jobs = [((t, -t, 0.), T, float(np.exp(abs(t) / 2)), 0) for t in ts] + [((0., 0., 0.), T, 1., 1)]
    with Pool(4) as p: out = p.map(job, jobs, chunksize=1)
    hs, end = [o[0] for o in out[:-1]], out[-1][0]; lam = [5., 6., 7., 8., 9., 10., 11.]; three = {l: C(end[2], l, 6) for l in lam}
    def short(h): return h[1][np.nonzero(h[0])[0][0]]
    print("cut at a length of        ", *["%7.0f" % l for l in lam]); base = {}
    for k, nm, mult in ((0, "a handle and a hole", 2), (1, "a sphere with four holes", 4)):
        print(nm + ": C more than at the even shape"); base[k] = {l: C(hs[0][k], l, mult) for l in lam}
        for t, h in list(zip(ts, hs))[1:]: print("  shift %.1f, shortest %5.3f " % (t, short(h[k])), *["%7.4f" % (C(h[k], l, mult) - base[k][l]) for l in lam])
        d = [(2 if k == 0 else 2) + (1 if k == 0 else 2) * three[l] - base[k][l] for l in lam]; print("  the end, shortest 0       ", *["%7.4f" % x for x in d]); print("     slope in log of the cut", " " * 7, *["%7.3f" % ((d[i + 1] - d[i]) / np.log(lam[i + 1] / lam[i])) for i in range(len(lam) - 1)])
