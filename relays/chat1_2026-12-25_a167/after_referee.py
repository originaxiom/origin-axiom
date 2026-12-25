#!/usr/bin/env python3
"""After the referee of A167: phases on the two records. A run H (determinant -1) keeps a phase chi on the records if chi(H v) =
chi(v). Put T = -1 on four of the five and let a kept phase split the four into two and two. Exact."""
from fractions import Fraction as F
from itertools import combinations, product
import sympy as sp
def kept(H):
    t = H[0][0] + H[1][1]; out = []
    for N in range(1, 40):
        for u, v in product(range(N), repeat=2):
            c = (F(u, N), F(v, N))
            d = (c[0] * H[0][0] + c[1] * H[1][0] - c[0], c[0] * H[0][1] + c[1] * H[1][1] - c[1])
            if all(x.denominator == 1 for x in d) and c not in out: out.append(c)
        if len(out) == abs(t): break
    return t, out
for H in ([[1, 1], [1, 0]], [[2, 1], [1, 0]], [[1, 2], [1, 1]], [[3, 1], [1, 0]], [[4, 1], [1, 0]]):
    t, c = kept(H); print(f"trace {t}: phases kept {len(c)}", [tuple(map(str, x)) for x in c][:4])
x = sp.symbols("x1:6"); five = {x[4]: -sum(x[:4])}; K = {0, 1, 2, 3}
# the five carry phases: places 0, 1 the phase e, places 2, 3 its inverse, place 4 none; at trace 2 the phase is a sign, so e = 1/e
A = {d: 0 for d in (0, 2, 4)}
for r in (0, 2, 4):
    for S in combinations(range(5), r):
        h = (-1) ** len(set(S) & K)                       # one wave for every kept phase, its hand the sign of T: at both special points
        for d in A: A[d] += h * sum(x[i] for i in S) ** d / sp.factorial(d)   # the loop round both records is 1 on any phase
A = {d: sp.expand(sp.sympify(v).subs(five)) for d, v in A.items()}
print("sign on four, the four split two and two: parts of degree 0, 2, 4:", A[0], A[2], sp.factor(A[4]), "= c2(E) c2(E')")
print("determinant of the five under such phases: e e / e / e = 1; forces left: those that keep two, two and one")
E = sp.symbols("y1:6"); print("the same split two and three of the fourth class:", sp.expand(sum(sp.prod(c) for c in combinations(E, 4))
      - (E[0] * E[1] * sum(sp.prod(c) for c in combinations(E[2:], 2)) + (E[0] + E[1]) * sp.prod(E[2:]))) == 0)
print("a run acts on the torus of phases with determinant -1: it mirrors it")
