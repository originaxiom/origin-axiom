"""B2132, as corrected: what stands on every history hangs on the charge alone.  Rows Q's step and two bendings with the sign; columns the size and two bendings without.  Nothing is asked of a reversal.
How much of the heaviest u-family is in the two lighter d-families, all of it together, beside how much lighter the lightest d is than the heaviest.   python3 the_heaviest_alone.py"""
import numpy as np
rng = np.random.default_rng(2605)
def unit(): v = rng.normal(size=2); return v / np.hypot(*v) * rng.uniform(.5, 1.5)
def table(eps, X): Y = eps * rng.normal(size=(3, 3)); Y[0, 1:] += unit(); Y[1:, 0] += X * unit(); return Y
def left(Y): w, U = np.linalg.eigh(Y @ Y.T); return U[:, ::-1], np.sqrt(np.abs(w[::-1]))
def look(eps, X, n=6000):
    out = []
    for _ in range(n):
        (U, u), (D, d) = left(table(eps, X)), left(table(eps, X)); V = np.abs(U.T @ D); out.append((np.hypot(V[0, 1], V[0, 2]), V[1, 2], d[2] / d[0]))
    a = np.array(out); r = a[:, 0] / a[:, 2]; return np.median(a, axis=0), np.quantile(r, [.05, .5, .95])
if __name__ == "__main__":
    print("middle of 6,000 draws: the heaviest into the two others | the two others into each other | lightest d over heaviest | the first over the last: middle (one in twenty below, one in twenty above)")
    for eps in (0., 1e-4, 1e-3, 1e-2):
        for X in (.03, .1):
            m, q = look(eps, X); print("   count %.0e, X %.2f:  %.1e | %.2f | %.1e | %s" % (eps, X, *m, "nothing beside nothing" if eps == 0 else "%.1f (%.2f to %.0f)" % (q[1], q[0], q[2])))
