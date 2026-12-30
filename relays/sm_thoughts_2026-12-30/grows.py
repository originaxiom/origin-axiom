import sympy as S
t, x, y, z, u, v, w = X = S.symbols("t x y z u v w", positive=True)
def riemann_all(g):
    n = len(g); gi = [1 / q for q in g]; G = [[[S.simplify(((S.diff(g[k], X[j]) if i == k else 0) + (S.diff(g[k], X[i]) if j == k else 0) - (S.diff(g[i], X[k]) if i == j else 0)) * gi[k] / 2) for j in range(n)] for i in range(n)] for k in range(n)]
    bad = 0
    for k in range(n):
        for i in range(n):
            for a in range(n):
                for b in range(a):
                    r = S.diff(G[k][i][a], X[b]) - S.diff(G[k][i][b], X[a]) + sum(G[k][b][m] * G[m][i][a] - G[k][a][m] * G[m][i][b] for m in range(n)); bad += S.simplify(r) != 0
    return bad
grow = [-1, t ** 2 / z ** 2, t ** 2 / z ** 2, t ** 2 / z ** 2, 1, 1, 1]; still = [-1, 1 / z ** 2, 1 / z ** 2, 1 / z ** 2, 1, 1, 1]
print("a curved history whose size is its age, beside three flat directions: places where the seven are curved:", riemann_all(grow), "| the same at rest:", riemann_all(still))
