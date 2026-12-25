"""Can a change have a charge? The changes of the one algebra: the forms on the history's three directions with the exterior algebra of five letters (SM seat, after M110, on B2080 section 4). Whole numbers and polynomials only. No value is compared with a measured one. python3 charged.py"""
import collections
import itertools
import numpy as np
import sympy as sp
x = sp.symbols("x1:4"); N = 8                                                                                           # letters 0, 1, 2 are dx1, dx2, dx3; letters 3 to 7 are the five; d knows only the places
def put(r, s, f): f = sp.expand(r.get(s, 0) + f); r.pop(s, None); (r.__setitem__(s, f) if f != 0 else None); return r
def add(u, v, c=1): r = dict(u); [put(r, s, c * f) for s, f in v.items()]; return r
def wedge(u, v):
    r = {}
    for s, f in u.items():
        for t, g in v.items():
            if set(s) & set(t): continue
            m = s + t; put(r, tuple(sorted(m)), (-1) ** sum(a > b for a, b in itertools.combinations(m, 2)) * f * g)
    return r
def d(u):
    r = {}
    for s, f in u.items():
        for i in range(3): r = add(r, wedge({(i,): sp.diff(f, x[i])}, {s: 1}))
    return r
def derivation(K, C, p):
    """parity p; the place x_i goes to K[i], the letter a to C[a]; dx_i goes to (-1)^p d K[i], so that d stays"""
    L = [{s: (-1) ** p * f for s, f in d(K[i]).items()} for i in range(3)] + list(C)
    def D(u):
        r = {}
        for s, f in u.items():
            for i in range(3): r = add(r, wedge(wedge(K[i], {(): sp.diff(f, x[i])}), {s: 1}))
            for n, i in enumerate(s): r = add(r, wedge(wedge({s[:n]: f}, L[i]), {s[n + 1:]: 1}), (-1) ** (p * n))
        return r
    return D
rng = np.random.default_rng(110); poly = lambda deg: sum(int(rng.integers(-2, 3)) * m for m in ([1] + list(x) + [a * b for a, b in itertools.combinations_with_replacement(x, 2)])[:{0: 1, 1: 4, 2: 10}[deg]])
def elem(par, deg, n=5): S = [s for k in range(par, N + 1, 2) for s in itertools.combinations(range(N), k)]; return {S[int(i)]: poly(deg) + 1 for i in rng.choice(len(S), n, replace=False)}
def tries(closed):
    good = True
    for p in (0, 1):
        K = [elem(p, 2, 3) for _ in range(3)]; C = [d(elem(p, 2, 3)) if closed else elem(1 - p, 1, 3) for _ in range(5)]; D = derivation(K, C, p)
        for q in (0, 1):
            u, v = elem(q, 1, 3), elem(1, 1, 3); good &= add(d(D(u)), D(d(u)), -(-1) ** p) == {} and add(add(D(wedge(u, v)), wedge(D(u), v), -1), wedge(u, D(v)), -(-1) ** (p * q)) == {}
    return good
print("1. a place may go to anything in the one algebra, a letter to anything that d takes to nothing, and d stays:", tries(True), "| a letter to something d does not take to nothing (control):", tries(False))
print("   numbers at a place for the changes of the places: 3 x 8 x 32 =", 3 * 8 * 32)
# 2. charges and anomalies, with the weights of SU(5) as five whole numbers that add up to nothing
def cubes(states): return {tuple(q): sum(sum(q[i] * s[i] for i in range(5)) ** 3 for s in states) for q in ((1, 2, -3, 0, 0), (1, 1, 1, 1, -4), (3, -1, -1, -1, 0))}
half = lambda par: [tuple(int(i in c) for i in range(5)) for m in range(par, 6, 2) for c in itertools.combinations(range(5), m)]; minus = lambda s, a: tuple(v - (i == a) for i, v in enumerate(s)); five = [tuple(int(i == a) for i in range(5)) for a in range(5)]
for name, par in (("even", 0), ("odd", 1)):
    P, Q = half(par), [minus(s, a) for s in half(par) for a in range(5)]; one = cubes(five); print("2. the %s half: a place goes to %d states of charges 5^%s, sum of cubes %s | a letter goes to %d, sum of cubes in units of the five's: %s" % (name, len(P), [sum(s) for s in P if True][::1] and sorted(collections.Counter(sum(s) for s in P).items()), set(cubes(P).values()), len(Q), {sp.Rational(v, one[k]) for k, v in cubes(Q).items()}))
# 3. what stands on three ticks: constants kept by all changes of sign of the directions
G = [np.diag(v) for v in itertools.product((1, -1), repeat=3)]; ext = lambda g, k: sum(np.prod([g[i, i] for i in c]) if c else 1 for c in itertools.combinations(range(3), k))
print("3. on three ticks: changes of the places that stand, by degree along the history:", [int(sum(ext(g, k) * np.trace(g) for g in G) / 8) for k in range(4)], "times the charges of a generation; changes of the letters:", [int(sum(ext(g, k) for g in G) / 8) for k in range(4)], "times the others")
