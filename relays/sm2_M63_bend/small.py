#!/usr/bin/env python3
"""M63, after crowd.py: is it the cut that holds the shape when K is small? numpy, scipy. python3 small.py"""
import numpy as np, time
from multiprocessing import Pool
from crowd import *
def third(x, y): return (x * y - np.sqrt(max(0., x * x * y * y - 4 * (x * x + y * y)))) / 2
def own(a):                                                 # rings of a shape by its own lengths; the sum of e^(-s l)(1 + s l/2), rings let in softly by their own length
    (nm, tr), cut = a; A, B = rep(*tr); t = np.array(sorted(rings(A, B, cut, 12 * cut).values())); l = 2 * np.arccosh(t / 2); return nm, l
if __name__ == "__main__":
    sh = {"3, 3, 3": (3., 3., 3.), "2.9": (2.9, 3.1, third(2.9, 3.1)), "two equal": (8 ** .5, 8 ** .5, 4.), "2.7": (2.7, 3.2, third(2.7, 3.2)), "2.5": (2.5, 3.5, third(2.5, 3.5)), "2.3": (2.3, 4.2, third(2.3, 4.2)), "2.15": (2.15, 5.6, third(2.15, 5.6))}
    with Pool(4) as p: L = dict(p.map(own, [(x, 420.) for x in sh.items()], chunksize=1))
    print("A. no crossings needed: the part of E that knows the shape as K goes to nothing, minus sum e^(-s l)(1 + s l/2), against the shape 3, 3, 3 (shapes named by their smallest trace)")
    for s in (1.02, 1.1, 1.3):
        for lam in (8., 10.): f = lambda l: -(np.exp(-s * l) * (1 + s * l / 2) * np.exp(-(l / lam) ** 8)).sum(); print("   s = %.2f, rings let in softly to length %g: %s" % (s, lam, {n: round(float(f(L[n]) - f(L["3, 3, 3"])), 4) for n in sh}))
    print("B. what comes back of the bendings on the symmetric set, 3, 3, 3; by the cut")
    tr = SHAPES["three equal"]; A, B = rep(*tr); keep = None
    for cut in (60, 120, 240):
        t0 = time.time(); R = sorted(rings(A, B, cut, 12 * cut), key=lambda w: (len(w), w)); C = crossings(R); l = lengths(R, *tr); three = [i for i in range(len(R)) if abs(l[i] - l[0]) < 1e-9]; out = []
        for K in (1., 2., 3., 5.):
            S = scale(C, K, l) * l
            for _ in range(60):                             # a small part of the way, and the three-fold evenness kept by hand (it is a needle's point)
                T = K * (C @ np.exp(-S)); S = .75 * S + .25 * T

            out.append("K = %g: %.3f x length, %s" % (K, S[0] / l[0], [round(float(v), 3) for v in back(C, K, S, 2)]))
        print("   trace to %d, %d rings (%d alike shortest): %s  [%.0fs]" % (cut, len(R), len(three), "; ".join(out), time.time() - t0), flush=True)
