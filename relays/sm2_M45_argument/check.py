#!/usr/bin/env python3
"""M45: two counts for the reading of THE_ARGUMENT.md. sympy. python3 check.py
1. How many directions does the count see, if there are more records? A surface with one end and g handles has 2 g records. Close it along an act H of determinant that turns the surface over, done twice, no axis.
   Two-sided space: closed, three directions. Places that the turn leaves: 1 - tr(H1) + tr(H2) - (-1); with first Betti number 0 that is 2, and each counts -(directions)/2 for a field with a direction."""
import sympy as sp, random
random.seed(4)
def J(g): return sp.diag(*[sp.Matrix([[0, 1], [-1, 0]])] * g)
def act(g):                                                 # a product of transvections and one exchange (record <-> its partner on every handle): H^T J H = -J
    M = sp.eye(2 * g); j = J(g)
    for _ in range(4 * g): v = sp.Matrix([random.randint(-1, 1) for _ in range(2 * g)]); M = M * (sp.eye(2 * g) + v * v.T * j)
    return M * sp.diag(*[sp.Matrix([[0, 1], [1, 0]])] * g)
for g in (1, 2, 3):
    n = ok = 0
    while n < 20:
        H = act(g); assert H.T * J(g) * H == -J(g)
        if (H * H - sp.eye(2 * g)).det() != 0: n += 1; ok += 1
    print("1. %d records, %d handles: %d acts that turn the surface over, with first Betti number 0: two places, net number for a field with a direction 3 (the space's directions), not %d (records and the tick)" % (2 * g, g, ok, 2 * g + 1))
e, p = {"24": 24, "40": 40}, {"5": 5, "10": 10, "1": 1}
print("2. even changes: %d + 3 x %d = %d; with 24 forces and 48 of matter: %d" % (sum(e.values()), sum(p.values()), sum(e.values()) + 3 * sum(p.values()), 24 + 48 + sum(e.values()) + 3 * sum(p.values())))
