#!/usr/bin/env python3
"""The same C by my M60 ring list, which knows nothing of turns and shifts; and my M63 table A made right. python3 check.py"""
import sys, os, numpy as np; from multiprocessing import Pool
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sm2_M60_size")); from bend import rings, rep
def job(tr): A, B = rep(*tr); t = np.array(sorted(rings(A, B, 420., 5040).values())); l = 2 * np.arccosh(np.maximum(t, 2) / 2); return l[l > 1e-6]
if __name__ == "__main__":
    q = lambda t: 2 * np.exp(t / 2) + np.exp(-t / 2); sh = {"even": (3., 3., 3.), "square": (8 ** .5, 8 ** .5, 4.), "shift .4": (2 + np.exp(-.4), q(.4), q(.4)), "shift 1": (2 + np.exp(-1.), q(1.), q(1.)), "shift 2": (2 + np.exp(-2.), q(2.), q(2.))}
    with Pool(4) as p: L = dict(zip(sh, p.map(job, sh.values(), chunksize=1)))
    for lam in (6., 7., 8.): f = lambda l: 2 * (np.exp(-l) * np.exp(-(l / lam) ** 8)).sum(); print("cut %g: C more than at the even shape:" % lam, {n: round(float(f(L[n]) - f(L["even"])), 4) for n in sh})
