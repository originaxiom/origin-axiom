#!/usr/bin/env python3
"""The rule with two pushes: weight e^(-K M), each odd history once. From counts.txt (all with M up to 235: a history of n letters has M >= 8 n - 4, so n <= 29 is all). numpy. python3 rest.py"""
import numpy as np
D = [l.split() for l in open("counts.txt")]; n, M, c, e = (np.array([int(d[i]) for d in D], float) for i in range(4)); top = 235; ks = np.arange(0, top + 1); H = np.array([c[M == k].sum() for k in ks]); Ev = np.array([e[M == k].sum() for k in ks]); cum = H.cumsum(); assert all(min(M[n == i]) == 8 * i - 4 for i in range(1, 30))
print("histories with M up to 50, 100, 150, 200, 235:", [int(cum[k]) for k in (50, 100, 150, 200, 235)]); print("the first ones:", [(int(d[1]), int(d[0]), int(d[2]), d[4]) for d in sorted(D, key=lambda d: int(d[1]))[:9]])
x = np.array([60, 80, 100, 120, 140, 160, 180, 200, 220, 235.]); y = np.log(cum[x.astype(int)])
for nm, F in (("root k", np.sqrt), ("k", lambda t: t), ("log k", np.log)):
    A = np.vstack([F(x), np.ones_like(x)]).T; s, r, *_ = np.linalg.lstsq(A, y, rcond=None); print("log of the number up to k against %s: slope %.3f, worst miss %.3f" % (nm, s[0], abs(A @ s - y).max()))
A = np.vstack([np.sqrt(x), np.log(x), np.ones_like(x)]).T; s = np.linalg.lstsq(A, y, rcond=None)[0]; print("with a power beside: %.3f root k %+.3f log k %+.3f, worst miss %.4f" % (*s, abs(A @ s - y).max())); print("steps of the log for each 1 in root k:", np.round(np.diff(y) / np.diff(np.sqrt(x)), 3).tolist())
print("   K | sum | mean M, with all up to 235, 180 | spread | the cheapest carries | as if so many alike | mean n | with room for a sign")
for K in (1., .5, .3, .2, .15, .12, .1, .08, .06):
    w = np.exp(-K * (M - 4)); f = lambda t: (lambda v: (v * M).sum() / v.sum())(w * c * (M <= t)); Z = (w * c).sum(); mean = f(235); print("%5.2f | %8.3f | %6.2f %6.2f | %5.2f | %.3f | %7.1f | %5.2f | %.3f%s" % (K, Z, mean, f(180), np.sqrt((w * c * (M - mean) ** 2).sum() / Z), 1 / Z, Z ** 2 / (w * w * c).sum(), (w * c * n).sum() / Z, (w * e).sum() / Z, "" if abs(f(180) - mean) < .01 * mean else "   not yet all in"))
