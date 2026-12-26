"""If cost may choose the history as well: the shortest closed way of histories with an ever longer row of one add, by SnapPy (3.3.2), and what it is worth at one loop with the best phases.
The space is the two-sided one: the run done twice and closed along itself. A way of length l that turns by x, gone round once, twice, ..., counts, all times together (B2113, section 2),
24 sqrt(pi)/l^5 x l/(2 sqrt(4 pi)(cosh l - cos x)) times f (|sum of the phases|^2 - 1) - 2 m prod(1 + phase). Above nought is cheap.      python3 longer_rows.py TAIL k1 k2 ..."""
import math, sys, warnings
import numpy as np
warnings.filterwarnings("ignore")
g = lambda y: math.exp(-y) * (y * y + 3 * y + 3) / 3
f = lambda l, x: 3 * g(l) + 2 * math.cos(x)
m = lambda l, x: 2 * g(l) + 2 * math.cos(x) + 2 * g(2 * l) + 4 * g(3**.5 * l) * math.cos(x) + 2 * math.cos(2 * x)


def twice(run):
    w, flip = "", False
    for ch in run * 2:
        w += "R" if flip else "L"
        if ch == "F": flip = not flip
    return w


def trace(run):
    M = np.eye(2, dtype=object)
    for c in run: M = M @ (np.array([[1, 1], [0, 1]], dtype=object) if c == "L" else np.array([[1, 1], [1, 0]], dtype=object))
    return int(np.trace(M))


def even(n):
    q, r = divmod(n, 5); return [q] * (5 - r) + [q + 1] * r


def worth(l, x, five, n, rounds=200):
    s = 0.0
    for j in range(1, rounds + 1):
        L, X = j * l, j * x; p = np.exp(2j * np.pi * j * np.array(five) / n)
        s += 24 * math.sqrt(math.pi) / L**5 * l / (2 * math.sqrt(4 * math.pi) * (math.cosh(L) - math.cos(X))) * (f(L, X) * (abs(p.sum())**2 - 1) - 2 * m(L, X) * np.prod(1 + p).real)
    return s


def shortest(run, tries=12):
    """(volume, length, turning) of the shortest closed way of the two-sided closed space"""
    import snappy
    M = snappy.Manifold("b++" + twice(run)); M.dehn_fill((0, 1))
    for _ in range(tries):
        try:
            N = snappy.Manifold(M); D = N.dirichlet_domain()
            for cut in (0.12, 0.3, 0.7, 1.2):
                sp = D.length_spectrum_dicts(cut)
                if len(sp): z = complex(sp[0]["length"]); return float(M.volume()), z.real, abs(z.imag)
        except Exception: pass
        M.randomize()
    raise RuntimeError("no domain found for " + run)


if __name__ == "__main__":
    for k in map(int, sys.argv[2:]):
        run = "L" * k + sys.argv[1]; v, l, x = shortest(run); n = trace(run); print("%s %d %.4f %.5f %.3f %.4g %.4g" % (run, n, v, l, math.degrees(x), worth(l, x, [0] * 5, n), worth(l, x, even(n), n)), flush=True)
