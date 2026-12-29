"""M161: one row and its tick, L^n F, done t times, with a shortest length: does four have a floor among histories of any number of ticks?  The shape by the symmetry of doing the same again: that of one tick, closed with the t-th part of a whole turn.  With all rows alike every row hears the sign when n is odd.   python3 many_ticks.py"""
import sys; sys.argv = ["x", "none"]
import numpy as np, warnings; warnings.filterwarnings("ignore")
from scipy.optimize import least_squares
import ring_and_length as R
def miss(p, n, t, s, g):
    X = p[:3] + 1j * p[3:]; to = np.array([g[0], g[1], g[0] * g[1]]) * X.conj(); got = R.move(X, n, s); A, B = R.pair(*X); C = B @ R.power(A, n, s); G = R.link((C @ A, A), (g[0] * A.conj(), g[1] * B.conj())); r = np.append((got - to) / (1 + np.abs(to)), np.trace(G @ G.conj()) - g[2] * 2 * np.cos(np.pi / t)); return np.concatenate([r.real, r.imag])
def carry(p, a, b, s, g, step):
    a, b = np.array(a, float), np.array(b, float); T = 0.; h = min(1., step); old = None
    while T < 1 - 1e-12:
        h = min(h, 1 - T); guess = p if old is None else p + (p - old[0]) * h / (T - old[1]); c = a + (b - a) * (T + h); c[1] = 1 / (1 / a[1] + (1 / b[1] - 1 / a[1]) * (T + h)); q = least_squares(miss, guess, args=(*c, s, g), method="lm", xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=150)
        if np.abs(q.fun).max() < 1e-9 and np.abs(q.x - guess).max() < .2: old, p, T = (p, T), q.x, T + h; h *= 1.6
        else:
            h /= 2
            if h < 1e-5: return None
    return p
p0 = None; X = np.array(R.X0); p = np.concatenate([X.real, X.imag])
for s in (1, -1):
    for g in R.itertools.product((1, -1), repeat=3):
        if (s * X[0]).real > 0 and np.abs(miss(p, 1, 3, s, g)).max() < 1e-6: p0 = (p, s, g)
p, s, g = p0; TICKS = [3, 5, 7, 9, 11, 13, 15, 19, 25, 31, 41, 51, 71, 101, 141, 201, 301]; best = {}; two = {}; told = {}
for n in range(1, 24, 2):
    if n > 1: p = carry(p, (n - 2, 3), (n, 3), s, g, .1)
    if p is None: print("lost at rows of", n); break
    x = p; last = 3
    for t in TICKS:
        if t > 3: x = carry(x, (n, last), (n, t), s, g, .5)
        if x is None: print("lost at", n, t); break
        last = t; A, B = R.pair(*(x[:3] + 1j * x[3:])); l = R.length(A); c = R.length(A @ B @ np.linalg.inv(A) @ np.linalg.inv(B)); r, k = R.ring(*l), R.ring(c[0], 0.); told[n, t] = (l, c[0])
        for law, D in (("four", best), ("two", two)): D[n, t] = 2 * t * R.worth(r, 1, law) + R.worth(k, 0, law)
print("closing ring times the ticks: " + "; ".join("rows of %d: %s" % (n, " ".join("%.2f" % (t * told[n, t][1]) for t in (3, 5, 15, 51, 301) if (n, t) in told)) for n in (1, 5, 11, 21) if (n, 3) in told))
print("two letters, no shortest length, rows of 5, 3 to 15 times: " + " ".join("%.0f" % two[5, t][0] for t in (3, 5, 7, 9, 11, 13, 15)))
for law, D in (("four", best), ("two", two)):
    for i, a in enumerate(R.SHORT):
        if a < .01: continue
        k = max(D, key=lambda z: D[z][i]); l, c = told[k]; print("%-4s a = %-4g best: rows of %2d, %3d times, worth %10.4g = %6.3f / a^6 | rows' rings %.2f a, closing ring %.1f a, ticks times a %.2f | per tick, long after: %.4g" % (law, a, *k, D[k][i], D[k][i] * a ** 6, l[0] / a, c / a, k[1] * a, max(D[z][i] / z[1] for z in D if z[1] == 301)))
