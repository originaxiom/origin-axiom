#!/usr/bin/env python3
"""P-993, after the cold reading of A197's draft. Exact.
(1) The three signs with the ring: which values are kept all the way round, for a scalar in the three, and for one that hears the ring alone?
    Which tables (three by three, one family with the other) are kept by all? Expected: nought; nought; a multiple of one.
(2) For runs with an odd trace a value of a scalar that tells the families apart: how many unlike ones is it taken to, going round every way?
    Expected: always more than one, so there is a border, or a slide.
(3) The count of the 93 rings up to eight adds, again: 31 turn the three round, 42 exchange two, 20 leave each."""
import sympy as sp, itertools, re
Dx, Dy = sp.diag(-1, 1, -1), sp.diag(1, -1, -1); R = sp.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]]); I = sp.eye(3)
v = sp.Matrix(sp.symbols('v1:4')); print("(1) kept values in the three:", sp.solve(list(Dx*v - v) + list(Dy*v - v) + list(R*v - v), list(v), dict=True), "| signs alone:", sp.solve(list(Dx*v - v) + list(Dy*v - v), list(v), dict=True))
w = sp.exp(2*sp.pi*sp.I/3); s = sp.Symbol('s'); print("    one that hears the ring alone, by a third of a turn:", sp.solve(sp.expand_complex(w*s - s), s))
A = sp.Matrix(3, 3, sp.symbols('a:9')); print("    kept tables:", A.subs(sp.solve([e for g in (Dx, Dy, R) for e in g.T*A*g - A], list(A), dict=True)[0]))
def orbit(u):
    S = {tuple(u)}; fr = [sp.Matrix(u)]
    while fr:
        n = [g*x for x in fr for g in (Dx, Dy, R)]; fr = [x for x in n if tuple(x) not in S]; S |= {tuple(x) for x in fr}
    return len(S)
print("(2) unlike values reached from (1,0,0), (1,1,0), (1,1,1), (1,2,3):", [orbit(u) for u in ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 2, 3))])
t = open(__file__.replace('a_border.py', 'around_out.txt')).read(); c = {}
for k, n in re.findall(r'(?:odd |even)\s+(one and two|one thing|three things)\s*:\s*(\d+)', t): c[k] = c.get(k, 0) + int(n)
print("(3)", c, "in all", sum(c.values()))
