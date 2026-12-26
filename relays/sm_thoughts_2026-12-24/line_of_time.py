"""IF_TIME_COMES_WITH_THE_SHAPE.md: the surface on which the two records are the ways round, with one hole shrunk to a point. A run makes of any ring longer and longer ones; done for ever, forwards and backwards, it leaves two weavings.
Where does the shape rest if the one counts e^s and the other e^-s?   python3 line_of_time.py [runs]      --control: the backwards weaving is that of another run"""
import sys
import numpy as np
from scipy.optimize import minimize
BAD = "--control" in sys.argv
less = lambda p, q: p + np.log1p(-np.exp(np.minimum(q - p, -1e-300)))                    # log(e^p - e^q)
# logarithms of (tr a, tr b, tr ab); L makes b into b a, F makes (a, b) into (b a, a)
def step(m, t): x, y, z = t; n = less(x + z, y); return (x, z, n) if m == "L" else (z, x, n)
def back(m, t): x, y, z = t; n = less(x + y, z); return (x, n, y) if m == "L" else (y, n, x)
MAT = {"L": [[1, 1], [0, 1]], "F": [[1, 1], [1, 0]]}                                      # columns: how many a and b in the new a and b
def growth(run):
    M = np.array([[1, 0], [0, 1]], object)
    for m in run: M = M.dot(np.array(MAT[m], object))
    d = M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0]; return np.abs(np.linalg.eigvals(M.astype(float))).max(), M, np.array([[M[1, 1], -M[0, 1]], [-M[1, 0], M[0, 0]]], object) * d
def shape(p): a = np.array([p[0], p[1], 0.]); a = a - np.log(np.exp(a - a.max()).sum()) - a.max(); return -(a[1] + a[2]) / 2, -(a[0] + a[2]) / 2, -(a[0] + a[1]) / 2          # x x + y y + z z = x y z
def coords(t): x, y, z = t; a = np.array([x - y - z, y - x - z, z - x - y]); return a[:2] - a[2]
ell = lambda x: 2 * (x + np.log((1 + np.sqrt(max(1 - 4 * np.exp(-2 * x), 0))) / 2))
def woven(run, t, forwards):
    """the length of the weaving: of the ring a after n runs, over the growth to the n, for n without end"""
    K, M, N = growth(run); f = step if forwards else back; n = 0
    while min(t) < 20:                                                                     # from there on the length of two put together is the sum, to 1e-17
        for m in (run if forwards else run[::-1]): t = f(m, t)
        n += 1
    A = np.array([[1, 0], [0, 1]], object); r = 0
    while float(K) ** r < 1e9: A = A.dot(M if forwards else N); r += 1
    return (abs(float(A[0, 0])) * ell(t[0]) + abs(float(A[1, 0])) * ell(t[1])) / float(K) ** (n + r)
def rest(run, s, start=(0., 0.)):
    other = run + "L" if BAD else run; f = lambda p: np.log(np.exp(s) * woven(run, shape(p), True) + np.exp(-s) * woven(other, shape(p), False)); x = np.array(start, float)
    for size in (.5, .02): x = minimize(f, x, method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-16, maxiter=1500, initial_simplex=x + size * np.array([[0, 0], [1, .5], [-.5, 1]]))).x
    return x
if __name__ == "__main__":
    good = True
    for run in [x for x in sys.argv[1:] if not x.startswith("--")] or ["F", "LF", "FFFFFL"]:
        K = growth(run)[0]; print("%s: one run makes %.6f times as many" % (run, K))
        for q in (.3, .4, .5):                                                                # the run takes them to -.7, -.6, -.5; farther out too little is left of sixteen digits
            s = q * np.log(K); x = rest(run, s); spread = max(np.abs(rest(run, s, st) - x).max() for st in ((1.5, -1.), (-2., 1.))); u = shape(x)
            for m in run: u = step(m, u)
            y = rest(run, s - np.log(K), coords(u) + [.3, -.2]); off = np.abs(coords(u) - y).max(); lp, lm = woven(run, shape(x), True) * np.exp(s), woven(run, shape(x), False) * np.exp(-s); good &= spread < 1e-3 and off < 2e-3
            print("   s/log K = %+.1f: rests at the traces %s, from two other starts the same to %.0e; what will be over what was, in length, %.4f; the run takes this shape to the one at s - log K, to %.0e" % (q, " ".join("%.5f" % np.exp(v) for v in shape(x)), spread, lp / lm, off))
    sys.exit(0 if good else 1)
