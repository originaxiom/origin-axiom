#!/usr/bin/env python3
"""A189 after the cold reader: is a whole of seven directions curved alike in all its space directions? Exact.
Expected: a history with flat curving that stands still: nothing is curved. A curved one that stands still: planes with
one direction in it and one outside are not curved, those inside are. A history curved evenly below nothing whose size
is its age: nothing is curved at all (known: Milne; on record B1708)."""
import sympy as sp
t, x, y, z, u, v, w = X = sp.symbols('t x y z u v w', positive=True)
def riemann(g):
    n = 7; gi = g.inv(); R = range(n)
    G = [[[sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d])) for d in R) / 2 for c in R] for b in R] for a in R]
    def up(a, b, c, d): return sp.simplify(sp.diff(G[a][b][d], X[c]) - sp.diff(G[a][b][c], X[d]) + sum(G[a][c][e] * G[e][b][d] - G[a][d][e] * G[e][b][c] for e in R))
    # curving of the plane i, j (all metrics here are diagonal)
    return {(i, j): sp.simplify(g[i, i] * up(i, j, i, j) / (g[i, i] * g[j, j])) for i in R for j in range(i + 1, n)}
H = [1 / z**2] * 3                                                     # evenly curved, below nothing
for name, d in (("flat history, standing still", [-1, 1, 1, 1, 1, 1, 1]), ("curved history, standing still", [-1] + H + [1, 1, 1]),
                ("curved history, its size its age", [-1] + [t**2 * h for h in H] + [1, 1, 1])):
    K = riemann(sp.diag(*d)); names = 'txyzuvw'
    print(f"{name}: planes that are curved", {names[i] + names[j]: str(k) for (i, j), k in K.items() if k != 0} or 'none')
