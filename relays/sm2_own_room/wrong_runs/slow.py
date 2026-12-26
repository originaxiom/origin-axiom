#!/usr/bin/env python3
"""The slow wave d of a surface that is nearly parted, by C against the C of the end itself (what the holes add falls out for the most part). python3 slow.py"""
from room import *
LM = np.array([7., 8., 9., 10., 11.]); ls = [.2, .3, .45, .65]
def one(l):
    if l is None: h, n = job(((0., 0., 0.), 5000., 1., 1)); return [2 * C(h[2], x, 6) for x in LM]
    s = shears(l / 2, 0.); h, n = job((s, 5000., float(np.exp(max(map(abs, s)) / 2)), 0)); return [C(h[1], x, 4) for x in LM]
less = lambda d, lam: quad(lambda x: W(x, lam) * (1 - np.exp(-d * x)) / x, 0, 2 * lam)[0]
if __name__ == "__main__":
    with Pool(4) as p: o = p.map(one, [None] + ls, chunksize=1)
    E = np.array(o[0]); print("the end: slope of C in the log of the cut", np.round(np.diff(E) / np.diff(np.log(LM)), 3).tolist())
    for l, v in zip(ls, o[1:]):
        gap = E - np.array(v); r = []
        for a, b in ((0, 2), (1, 3), (2, 4)):
            f = lambda d: (gap[b] - gap[a]) - (less(d, LM[b]) - less(d, LM[a])); lo, hi = 1e-5, .5
            for _ in range(60): m = (lo + hi) / 2; lo, hi = (m, hi) if f(m) > 0 else (lo, m)
            r.append(lo)
        print("l = %.2f: d by cuts 7 to 9, 8 to 10, 9 to 11: %s ; over l/pi^2: %s ; the gap left when d is taken out %.4f" % (l, np.round(r, 4).tolist(), np.round(np.array(r) * np.pi ** 2 / l, 3).tolist(), gap[4] - less(r[2], LM[4])))
