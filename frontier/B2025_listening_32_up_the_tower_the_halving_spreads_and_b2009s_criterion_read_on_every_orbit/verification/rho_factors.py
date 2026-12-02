"""Listening 32, the why (main, 2026-12-02; data-free): does the modular group's order-6 character rho (C -> omega,
sigma -> -1; B2009) factor through the group by which the moves act on an orbit? Test: G = <perm(C), perm(sigma)> on
the orbit; H = the same generators acting on orbit x Z/6 with C adding 2 and sigma adding 3. rho factors through G
exactly when |H| = |G| (the Z/6 coordinate is then a function of G's element).
    python3 -B rho_factors.py"""
import sys, collections
from sympy.combinatorics import Permutation, PermutationGroup

def orbit(N, v):
    moves = lambda a, b, c: [(a, c, (a*c - b) % N), (c, b, (b*c - a) % N), (a, (a*b - c) % N, b), ((a*b - c) % N, b, a)]
    seen = {v}; todo = [v]
    while todo:
        p = todo.pop()
        for q in moves(*p):
            if q not in seen:
                seen.add(q); todo.append(q)
    return sorted(seen)

def test(N, v):
    O = orbit(N, v); idx = {p: i for i, p in enumerate(O)}
    Cm = lambda a, b, c: (b, c, a)
    Sm = lambda a, b, c: (b, a, (a*b - c) % N)
    try:
        pc = [idx[Cm(*p)] for p in O]; ps = [idx[Sm(*p)] for p in O]
    except KeyError:
        return len(O), None, None, "the orbit is not closed under C and sigma"
    G = PermutationGroup([Permutation(pc), Permutation(ps)])
    n = len(O)
    hc = [6 * pc[i] + (j + 2) % 6 for i in range(n) for j in range(6)]
    hs = [6 * ps[i] + (j + 3) % 6 for i in range(n) for j in range(6)]
    H = PermutationGroup([Permutation(hc), Permutation(hs)])
    g, h = G.order(), H.order()
    k = (v[0]**2 + v[1]**2 + v[2]**2 - v[0]*v[1]*v[2]) % N
    return n, k, (g, h), "rho factors" if g == h else "rho does not factor (|H| = %d |G|)" % (h // g)

cases = [
    (27, (3, 3, 3), "a sister at 27, halves (a)"),
    (27, (3, 3, 15), "a sister at 27, halves (a')"),
    (27, (3, 9, 9), "leaf 9 at 27, does not halve (c)"),
    (27, (9, 9, 12), "leaf 9 at 27, does not halve (c)"),
    (81, (3, 3, 3), "the (3,3,3) family at 81, halves (a)"),
    (81, (3, 3, 15), "the (3,3,15) family at 81, halves (a')"),
    (81, (3, 9, 9), "new at 81, leaf 9, halves (a')"),
    (81, (6, 9, 9), "new at 81, leaf 36, halves (a')"),
    (81, (9, 9, 12), "new at 81, leaf 63, halves (a')"),
]
for N, v, what in cases:
    n, k, gh, verdict = test(N, v)
    print("mod %d through %s (%s): %d points, leaf %s, |G|, |H| = %s: %s" % (N, v, what, n, k, gh, verdict), flush=True)
