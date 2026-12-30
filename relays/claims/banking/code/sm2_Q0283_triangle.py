#!/usr/bin/env python3
"""Q0283, recomputed by sm2 from the card's definitions alone. numpy, scipy.
python3 sm2_Q0283_triangle.py [--control]   (the control frees the wall x = 1/2 for the exchange-odd sectors; the bound is then broken and it exits 1)
The triangle 0 < x < 1/2, x x + y y > 1 in linear elements, y = sqrt(1 - x x) e^t. The energy is the flat one; the area is dx dy / y^2, times w for g = w g0. Row squares and q as densities at the nodes."""
import sys, math, numpy as np, scipy.linalg as sl
CONTROL = "--control" in sys.argv
def mesh(nx, nt, top):
    xs = np.linspace(0, .5, nx + 1); ts = np.linspace(0, 1, nt + 1); X, Y = [], []
    for t in ts:
        for x in xs: b = math.sqrt(1 - x * x); X.append(x); Y.append(b * (top / b) ** t)
    X, Y = np.array(X), np.array(Y); n = nx + 1; id_ = lambda i, j: j * n + i; T = []
    for j in range(nt):
        for i in range(nx): a, b, c, d = id_(i, j), id_(i + 1, j), id_(i, j + 1), id_(i + 1, j + 1); T += [(a, b, d), (a, d, c)] if (i + j) % 2 else [(a, b, c), (b, d, c)]
    N = len(X); K = np.zeros((N, N)); m = np.zeros(N)
    for t in T:
        t = list(t); x, y = X[t], Y[t]; bx = np.array([y[1] - y[2], y[2] - y[0], y[0] - y[1]]); by = np.array([x[2] - x[1], x[0] - x[2], x[1] - x[0]]); A = abs(bx[0] * by[1] - bx[1] * by[0]) / 2; K[np.ix_(t, t)] += (np.outer(bx, bx) + np.outer(by, by)) / (4 * A); m[t] += A / 3 / y ** 2
    left, right, arc = np.isclose(X, 0), np.isclose(X, .5), np.arange(N) < n
    return X, Y, K, m, left, right, arc
def spectrum(M, w, s, e):
    X, Y, K, m, left, right, arc = M; hold = np.zeros(len(X), bool)
    if s * e < 0: hold |= left
    if e < 0: hold |= arc | (right if not CONTROL else hold)
    f = np.flatnonzero(~hold); r = np.sqrt(m[f] * w[f]); lam, v = sl.eigh(K[np.ix_(f, f)] / np.outer(r, r)); return f, lam, v / r[:, None]
def diag(M, w, s, e, fun):                                  # density against the area of g; the constant left out where it is a wave
    f, lam, v = spectrum(M, w, s, e); free = len(f) == len(M[0]); lam = np.where(np.arange(len(lam)) < free, 1, lam); c = fun(lam) * (np.arange(len(lam)) >= free); q = np.zeros(len(M[0])); q[f] = (v ** 2 * c).sum(1); return q
QF, SQ = (lambda l: 4 / (l * (l + 2))), (lambda l: 1 / l ** 2)
def solve(M, S, eps=1.):                                    # - lap u + e^2u - 1 = eps q e^2u, by turns: q from w, then u by Newton
    K, m = M[2], M[3]; u = np.zeros(len(m)); q = None
    for it in range(60):
        w = np.exp(2 * u); q = sum(diag(M, w, s, -1, QF) for s in S); v = u.copy()
        for _ in range(30):
            W = np.exp(2 * v); r = K @ v + m * (W * (1 - eps * q) - 1); d = np.linalg.solve(K + np.diag(2 * m * W * (1 - eps * q)), -r); v += d
            if abs(v).max() > 5: return v, q, float('inf')
            if abs(d).max() < 1e-13: break
        st = abs(v - u).max(); u = v
        if st < 1e-12: break
    return u, q, st
def second(M, u, S, eps=1.):                                # least of the second variation against w h h dA0
    K, m = M[2], M[3]; w = np.exp(2 * u); a = m * w; q = sum(diag(M, w, s, -1, QF) for s in S); H = K + np.diag(2 * a) - eps * np.diag(2 * q * a)
    for s in S: f, lam, v = spectrum(M, w, s, -1); R = (v * (2 / (lam + 2))) @ v.T; H[np.ix_(f, f)] -= 2 * eps * R * R * np.outer(a[f], a[f])
    r = np.sqrt(a); return sl.eigh(H / np.outer(r, r), eigvals_only=True, subset_by_index=[0, 0])[0]
if __name__ == "__main__":
    bad = []
    def say(ok, t): print("DECISIVE: %s: %s" % (t, "yes" if ok else "NO"), flush=True); bad.append(not ok)
    z3 = sum(1 / n ** 3 for n in range(1, 20000)); B = 4 * z3 / (3 * math.pi ** 3); print("by hand: the summed row squares at most (4/3)(7 zeta(3)/8 + zeta(3)/8)/pi^3 = %.5f ; 5/81 = %.5f ; then q at most 8 times that, 1/(1 - q) at most %.4f ; second variation at least 2 - 4 q = %.4f" % (B, 5 / 81, 1 / (1 - 8 * B), 2 - 32 * B)); say(B < 5 / 81, "the strip bound lies below 5/81")
    res = []
    for nx, nt, top in ((14, 40, 5.), (18, 52, 5.), (18, 58, 7.)):
        M = mesh(nx, nt, top); one = np.ones(len(M[0])); rows = [diag(M, one, s, -1, SQ) for s in (1, -1)]; line = [sum(rows).max()]
        for S in ((1,), (-1,), (1, -1)): u, q, st = solve(M, S); w = np.exp(2 * np.clip(u, -5, 5)); Kg = q - 1; res.append((w.min(), w.max(), st, second(M, np.clip(u, -5, 5), S))); line += [w.min(), w.max(), Kg.min(), Kg.max(), res[-1][3]]
        print("%d x %d, up to y = %g: area %.4f (pi/6 = %.4f), greatest summed row square %.5f | add +: w %.4f to %.4f, K %.3f to %.3f, second var. %.3f | add -: w %.4f to %.4f, K %.3f to %.3f, %.3f | both: w %.4f to %.4f, K %.3f to %.3f, %.3f" % (nx, nt, top, M[3].sum(), math.pi / 6, *line)); res[-1] += (line[0],)
    say(max(r[4] for r in res if len(r) > 4) < 5 / 81, "the greatest summed row square lies below 5/81")
    say(all(r[0] > 1 - 1e-9 and r[1] < 2 and r[2] < 1e-10 for r in res), "eps = 1: a solution with w between 1 and 2 on either sector and on both"); say(all(r[3] > 0 for r in res), "the second variation is positive there")
    say(all(abs(x) > 1e-3 for x in (line[4] - line[3], line[9] - line[8], line[14] - line[13])), "its curving is not constant")
    g = []; at = (3., 10., 30.)                   # the open end is long: a cut that is near is felt, and one too far drowns the slow waves in rounding; steps are even in log y
    for nx, nt, top in ((5, 110, 1e3), (5, 160, 1e4), (8, 110, 1e4)): M = mesh(nx, nt, top); q = diag(M, np.ones(len(M[0])), 1, 1, QF); X, Y, m = M[0], M[1], M[3]; g.append([(q * m)[b].sum() / m[b].sum() / c for c in at for b in [(Y > c / 1.3) & (Y < c * 1.3)]]); print("(+, +), %d x %d, cut at y = %g: the mean of q over y, near y = 3, 10, 30: %s (by hand, far out: 8/3, from the waves that are the same across)" % (nx, nt, top, [round(float(x), 4) for x in g[-1]]))
    say(all(min(r) > .2 for r in g) and max(abs(np.array(g[1]) / np.array(g[0]) - 1)) < .1 and all(r[0] < r[1] < r[2] < 8 / 3 for r in g), "(+, +): the diagonal grows with y at least about as y")
    sys.exit(1 if any(bad) else 0)
