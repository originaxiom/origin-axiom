"""P-965, B2134, by main: can a closed curved history stand still beside four flat directions, by Einstein's law in all seven?  Exact; nothing measured.
1. What a light ray along the history sees, if the whole is e^(2A) times (four flat directions, and a history with any lengths g): Ric_g(n,n) + 5 (second change of f along n) / f, f = e^(-A).  Tried here from the metric itself, with letters for A and for g.
2. Where f is largest its second change is not above nothing; so there the ray sees no more than the history's own curving.
3. By the size L alone, beside four flat directions at rest: E = a L + l L^3 + sum c_p L^-p, a > 0 what a curving below nothing costs, l a constant that is fitted."""
import sympy as S
t, x1, x2, x3, x, y, z = X = S.symbols("t x1 x2 x3 x y z"); n = 7
def ricci(g):
    gi = g.inv(); G = [[[sum(gi[k, m] * (S.diff(g[m, i], X[j]) + S.diff(g[m, j], X[i]) - S.diff(g[i, j], X[m])) for m in range(n)) / 2 for j in range(n)] for i in range(n)] for k in range(n)]
    return lambda i, j: sum(S.diff(G[k][i][j], X[k]) - S.diff(G[k][i][k], X[j]) + sum(G[k][k][m] * G[m][i][j] - G[k][j][m] * G[m][i][k] for m in range(n)) for k in range(n)), G
at = {x: S.Rational(1, 3), y: S.Rational(1, 5), z: S.Rational(4, 5), t: 0, x1: 0, x2: 0, x3: 0}
def ray(A, h, d):
    """the ray (1; d) with d of length one by h at the point; both sides at the point"""
    flat = S.diag(-1, 1, 1, 1); g0 = S.diag(flat, h); R, _ = ricci(S.exp(2 * A) * g0); R0, G0 = ricci(g0); L = S.sqrt(sum(h[i, j] * d[i] * d[j] for i in range(3) for j in range(3)).subs(at)); k = [1, 0, 0, 0] + [v / L for v in d]
    f = S.exp(-A); two = sum((S.diff(f, X[i], X[j]) - sum(G0[m][i][j] * S.diff(f, X[m]) for m in range(n))) * k[i] * k[j] for i in range(4, 7) for j in range(4, 7)); seen = sum(R(i, j) * k[i] * k[j] for i in range(n) for j in range(n) if k[i] != 0 and k[j] != 0); own = sum(R0(i, j) * k[i] * k[j] for i in range(4, 7) for j in range(4, 7))
    return [float(S.N(v.subs(at))) for v in (seen, own + 5 * two / f, own)]
if __name__ == "__main__":
    even = S.diag(1, 1, 1) / z ** 2; bent = S.Matrix([[1 + x ** 2, x * y / 3, 0], [x * y / 3, 1 + z ** 2 / 2, y / 4], [0, y / 4, 1 + x * z / 3]]) / z ** 2
    for name, h in (("evenly curved", even), ("some other lengths", bent)):
        for A in (S.Integer(0), x * z / 5 + y ** 2 / 7):
            a, b, own = ray(A, h, (1, -2, 1)); print("%-19s A = %-16s the ray sees %+.6f, by the formula %+.6f; the history's own curving %+.6f" % (name, str(A) + ",", a, b, own)); assert abs(a - b) < 1e-9
    a, p, L, l, c = S.symbols("a p L l c"); E = a * L + l * L ** 3 + c * L ** -p; s = S.solve([E.subs(L, 1), S.diff(E, L).subs(L, 1)], [l, c], dict=True)[0]; print("one thing alone that pays, as L^-p: c = %s, so below nothing; second change of E there: %s, so a top for every p above -1" % (S.factor(s[c]), S.factor(S.simplify(S.diff(E, L, 2).subs(L, 1).subs(s)))))
    c1, c2, q = S.symbols("c1 c2 q"); E = a * L + l * L ** 3 + c1 * L ** -p + c2 * L ** -q; s = S.solve([E.subs(L, 1), S.diff(E, L).subs(L, 1)], [l, a], dict=True)[0]; print("two things: second change - %s = %s" % ("((p+1)(p+3) c1 + (q+1)(q+3) c2)", S.simplify(S.diff(E, L, 2).subs(L, 1).subs(s) - (p + 1) * (p + 3) * c1 - (q + 1) * (q + 3) * c2)))
