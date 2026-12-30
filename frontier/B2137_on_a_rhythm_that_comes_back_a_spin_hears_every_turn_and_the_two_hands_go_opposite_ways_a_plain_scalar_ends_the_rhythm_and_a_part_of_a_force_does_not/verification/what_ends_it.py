"""R2: does it go on without end?  The largest value, over all ways that the directions can change, of the wall that is nearest: above nothing, there is a way that meets no wall, and it ends.
No data."""
import itertools, numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(7)
def walls(n, force, extra):
    """rows w with w.p > 0 for 'left alone'; the last `extra` places are plain scalars, which no wall hears; sum p = 1 is used to write 1"""
    one = np.array([1.] * n + [0.] * extra); e = np.eye(n + extra); W = [one + e[i] - e[j] - e[k] for i in range(n) for j, k in itertools.combinations([x for x in range(n) if x != i], 2)]
    if force: W += [e[i] for i in range(n)] + [one - e[i] - e[j] for i, j in itertools.combinations(range(n), 2)]
    return np.array(W)
def best(n, force=False, extra=0, tries=60):
    W = walls(n, force, extra); N = n + extra; top = -9
    def point(z):                                                            # on the sphere: sum over directions 1, sum of squares 1
        c = np.array([1. / n] * n + [0.] * extra); d = z - c * 0; d = d - np.array([d[:n].mean()] * n + [0.] * extra); return c + d * np.sqrt(1 - 1. / n) / np.linalg.norm(d)
    f = lambda z: -np.min(W @ point(z))
    for _ in range(tries):
        z = rng.normal(size=N)
        for _ in range(3): z = minimize(f, z, method="Nelder-Mead", options={"maxiter": 4000, "xatol": 1e-9, "fatol": 1e-11}).x
        top = max(top, -f(z))
    return top
if __name__ == "__main__":
    print("R2. largest value of the nearest wall (above nothing: it ends)")
    for nm, a in (("three directions, gravity alone", (3, False, 0)), ("three, and a force", (3, True, 0)), ("three, and a plain scalar", (3, False, 1)), ("three, a force and a plain scalar", (3, True, 1)),
                  ("four, gravity alone", (4, False, 0)), ("six, gravity alone", (6, False, 0)), ("six, and a force (its parts along further directions are scalars for us)", (6, True, 0)), ("six, and a plain scalar", (6, False, 1)), ("six, a force and a plain scalar", (6, True, 1)), ("nine, gravity alone", (9, False, 0)), ("ten, gravity alone (the books' control: ends)", (10, False, 0))):
        v = best(*a, tries=14); print("   %-75s %+.4f  %s" % (nm, v, "ENDS" if v > 1e-6 else "goes on"))
