"""If one closed way alone had a say: five letters, each with one of the n phases that the way can carry, multiplying to one. The way costs f(l, x) (|sum|^2 - 1) for the force less 2 m(l, x) Re prod(1 + phase) for matter (B2113's f and m,
l its length, x its turning). For every n from 6 to 48 all sharings are gone through; the cheapest is laid beside the most even sharing of one whole turn.    python3 one_way.py"""
import itertools, math
import numpy as np
g = lambda y: math.exp(-y) * (y * y + 3 * y + 3) / 3
f = lambda l, x: 3 * g(l) + 2 * math.cos(x)
m = lambda l, x: 2 * g(l) + 2 * math.cos(x) + 2 * g(2 * l) + 4 * g(3**.5 * l) * math.cos(x) + 2 * math.cos(2 * x)
PART = {0: "whole", 1: "4+1", 2: "3+2", 3: "3+2", 4: "4+1"}


def sharings(n):
    """all five phases (as numbers of n-th parts, sorted) that multiply to one; what the force counts, and what matter does"""
    K = np.array([k for k in itertools.combinations_with_replacement(range(n), 5) if sum(k) % n == 0]); p = np.exp(2j * np.pi * K / n)
    return K, np.abs(p.sum(1))**2 - 1, np.prod(1 + p, axis=1).real


def even(n):
    q, r = divmod(n, 5); return tuple([q] * (5 - r) + [q + 1] * r)


def parting(k):
    h = sorted((list(k).count(v) for v in set(k)), reverse=True); return "whole" if h == [5] else "+".join(map(str, h))


if __name__ == "__main__":
    turns = range(0, 121, 10); l = 0.25; print("a way of length %.2f that turns by so many degrees: for which n is the cheapest the most even sharing of one whole turn?" % l)
    S = {n: sharings(n) for n in range(6, 49)}
    for d in turns:
        x = math.radians(d); F, M = f(l, x), m(l, x); good, other = [], {}
        for n, (K, a, b) in S.items():
            v = F * a - 2 * M * b; i = int(np.argmax(np.round(v, 9))); k = tuple(int(z) for z in K[i]); rev = tuple(sorted((n - z) % n for z in k))
            if even(n) in (k, rev): good.append(n)
            else: other[n] = "no phase" if set(k) == {0} else parting(k)
        print("  %3d degrees: force %5.2f, matter %6.2f | the most even on %2d of 43%s" % (d, F, M, len(good), "" if not other else " | else: " + ", ".join("%s: %s" % (w, len([1 for z in other.values() if z == w])) for w in sorted(set(other.values())))))
    print("and so the letters part, by what n leaves when divided by five:", PART)
    q = 2 * math.cos(math.pi / 5); print("five alike, each a fifth of a turn: matter counts - (2 cos 36 degrees)^5 = %.4f in place of 32" % -q**5)
