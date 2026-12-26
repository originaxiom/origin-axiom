"""B2121, section 5, as the web seat has corrected it (A183): what the product of three shares says and what it does not, on the 24 turns; main's own code. Data-free."""
import itertools
import numpy as np


def qm(p, q): a, b, c, d = p; e, f, g, h = q; return np.array([a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g, a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e])
inv = lambda q: q * np.array([1, -1, -1, -1]); share = lambda g, h: float(qm(inv(g), h)[0]); one = np.array([1., 0, 0, 0])


def turns():
    units = [np.array(v, float) for v in itertools.product((-1, 0, 1), repeat=4) if sum(map(abs, v)) == 1] + [np.array(v) / 2 for v in itertools.product((-1., 1.), repeat=4)]
    units += [np.array(v) / 2**.5 for v in itertools.product((-1, 0, 1), repeat=4) if sum(map(abs, v)) == 2]; T = []
    for q in units:
        if not any(np.allclose(q, p) or np.allclose(q, -p) for p in T): T.append(q)
    return [t for t in T if abs(t[0]) < 1 - 1e-9]


if __name__ == "__main__":
    T = turns(); print("turns that are not nothing: %d" % len(T))
    print("the product of three shares, one way round less the other, at most: %.0e" % max(abs(share(g, h) * share(h, m) * share(m, g) - share(g, m) * share(m, h) * share(h, g)) for g, h, m in itertools.combinations(T, 3)))
    plus = minus = 0
    for g, h in itertools.combinations(T, 2):
        s = (share(one, g), share(g, h), share(h, one))
        if min(map(abs, s)) < 1e-9: continue
        can = any(min(share(a * one, b * g), share(b * g, c * h), share(c * h, a * one)) > 0 for a, b, c in itertools.product((1, -1), repeat=3)); assert can == (np.prod(s) > 0); plus += can; minus += not can
    print("sets of three that hold nothing, with no share nought: the signs can be chosen so that all agree: %d; one is always at odds: %d" % (plus, minus))
    F = list(itertools.combinations(T, 3)); print("sets of four that hold nothing: %d; tr(ABC) and tr(ACB) are unlike, so that there is a way round: %d" % (len(F), sum(abs(qm(qm(a, b), c)[0] - qm(qm(a, c), b)[0]) > 1e-9 for a, b, c in F)))
