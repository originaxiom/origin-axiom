"""Which parting of the five letters comes cheapest on a curved history, at one loop, with the list of the argument: a force of 24, and matter in all products of five letters, own spin 1/2 beside a direction.
A sign on the two records sits on none, two or four of the letters. A way round that carries it: the force counts s s - 1, s the letters with a plus less those with a minus; matter counts 64 if no letter turns and
nothing as soon as one does. One way of length l that turns by x counts, all times together (section 2), 24 sqrt(pi)/l^5 times its l/(2 sqrt(4 pi) (cosh l - cos x)) times
    f = 3 g(l) + 2 cos x   for each of the force,     m = 2 g(l) + 2 cos x + 2 g(2 l) + 4 g(sqrt 3 l) cos x + 2 cos 2 x   for matter,     g(y) = e^-y (y y + 3 y + 3)/3.
The long ways do not add up all times together; here the time runs to one, and what comes later is less than a few units (sm3's M69 has the late part from the waves; its sums are the same).
The dearer the lower Omega = force less matter. Everything beside three and two.    python3 cheapest.py"""
import pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
SIGNS = {"FLFLFLLL": [(1, 0)], "LLFFLFFF": [(1, 1)], "LLFLLFLF": [(1, 0)], "FFFFFL": [(1, 1)], "LFLFFFF": [(0, 1), (1, 0), (1, 1)], "LLFLFFFF": [(0, 1)], "LFLFLF": [(1, 1)], "LFLFLFFF": [(0, 1)]}     # those that the run leaves as they are
g = lambda y: np.exp(-y) * (y * y + 3 * y + 3) / 3
f = lambda l, x: 3 * g(l) + 2 * np.cos(x)
m = lambda l, x: 2 * g(l) + 2 * np.cos(x) + 2 * g(2 * l) + 4 * g(3 ** .5 * l) * np.cos(x) + 2 * np.cos(2 * x)


def ways():
    out = {}
    for line in (HERE / "ways_up_to_2_5.txt").read_text().splitlines()[1:]:
        r, *v = line.split(); out.setdefault(r, []).append([float(x) for x in v])
    return {r: np.array(v) for r, v in out.items()}


def act(run):
    """the run on the two records, modulo two; l adds, F adds and exchanges"""
    M = np.eye(2, dtype=int)
    for c in run: M = M @ (np.array([[1, 1], [0, 1]]) if c == "L" else np.array([[1, 1], [1, 0]])) % 2
    return M


def sums(X, sign, end=1.0, nodes=120):
    """(force, matter, scalars) over the ways that carry a minus, the integral of t^-3 up to `end`; the half that the turn brings is left out"""
    l, x, over, a, b, n = X[(sign[0] * X[:, 3] + sign[1] * X[:, 4]) % 2 == 1].T; keep = over == 0; c, c2 = np.cos(x), np.cos(2 * x)
    u, w = np.polynomial.legendre.leggauss(nodes); lo, hi = np.log(1e-3), np.log(end); T = np.exp(lo + (u + 1) / 2 * (hi - lo)); tot = np.zeros(3)
    base = n * l / np.where(keep, 2 * (np.cosh(l) - np.where(keep, c, 0)), 2 * np.sinh(l))
    for t, q in zip(T, w / 2 * (hi - lo)):
        v = base * np.exp(-l * l / (4 * t)) / np.sqrt(4 * np.pi * t) * q / (t * t); e = np.exp(-t)
        tot += [(v * np.where(keep, 3 * e + 2 * c, 3 * e)).sum(), (v * keep * (2 * e + 2 * c + 2 * e ** 4 + 4 * e ** 3 * c + 2 * c2)).sum(), (v * e).sum()]
    return tot


def table():
    W, out = ways(), []
    for run, signs in SIGNS.items():
        for s in signs:
            X = W[run]; Y = X[(s[0] * X[:, 3] + s[1] * X[:, 4]) % 2 == 1]; F, M, S = sums(X, s); whole, four = (24 * F - 64 * M) / 2, 4 * F
            out.append((run, s, Y[0, 0], abs(np.degrees(Y[0, 1])), F, M, whole, four, "the whole" if whole > max(four, 0) else "four and one" if four > 0 else "THREE AND TWO", F / S, (8 * M - 3 * F) / S))
    return out


if __name__ == "__main__":
    print("run, sign | shortest way with a minus, by how many degrees | force, matter | cheaper than three and two by: the whole, four and one | cheapest | fives of scalars that would make three and two the cheapest")
    for r in table(): print("%-8s %d%d | %.3f, %3.0f | %8.0f %8.0f | %9.0f %7.0f | %-12s | %s" % (r[0], *r[1], *r[2:9], "%d to %d" % (np.floor(r[9]) + 1, np.ceil(r[10]) - 1) if np.ceil(r[10]) - 1 > r[9] else "none will do"))
    from scipy.optimize import brentq
    print("one way alone, the turn at which the whole and four and one cost the same: " + "; ".join("%.1f: %.1f degrees" % (l, np.degrees(brentq(lambda x: 16 * f(l, x) - 64 * m(l, x), 1.2, 2.6))) for l in (.01, .2, .4, .6, .8, 1.0, 1.4)))
    print("the force's part of one way is above nought, whatever it turns, up to the length %.3f" % brentq(lambda l: 3 * g(l) - 2, 1, 3))
