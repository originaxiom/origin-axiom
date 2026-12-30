"""B2134, section 7, by main: L F is (sphere x line) by x: (p, s) -> (-p, -s) and y: (p, s) -> (-p, 2l - s), and the turn T: (p, s) -> (half a round about z of p, l - s).  Exact; nothing measured.
1. Which turnings and shifts of (sphere x line) go with all three?  2. What the families feel of the one that is left: the count at the two special points.  3. Why the pair has no weight: a half-turn that takes the one point into the other.
4. Three flat ticks by the size alone, with what goes round and a weight of the points: is there a valley?"""
import sympy as S
a, b, c, s, l, e = S.symbols("a b c s l e", real=True); X = S.Matrix(S.symbols("p1 p2 p3")); Rz = lambda t: S.Matrix([[S.cos(t), -S.sin(t), 0], [S.sin(t), S.cos(t), 0], [0, 0, 1]])
x = lambda q: (-q[0], -q[1]); y = lambda q: (-q[0], 2 * l - q[1]); T = lambda q: (Rz(S.pi) * q[0], l - q[1])
so = [S.Matrix([[0, 0, 0], [0, 0, -1], [0, 1, 0]]), S.Matrix([[0, 0, 1], [0, 0, 0], [-1, 0, 0]]), S.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 0]])]
move = lambda q: (q[0] + e * (a * so[0] + b * so[1] + c * so[2]) * q[0], q[1] + e * s)                              # a small turning (a, b, c) and a small shift s
u = S.Symbol("u", real=True); q = (X, u); need = []
for g in (x, y, T):
    A, B = move(g(q)), g(move(q)); need += [S.expand(z).coeff(e) for z in list(A[0] - B[0]) + [A[1] - B[1]]]
sol = S.solve([S.Poly(n, *X).coeffs() if n.has(*X) else [n] for n in need if n != 0] and sum([S.Poly(n, *X).coeffs() if n.has(*X) else [n] for n in need if S.simplify(n) != 0], []), [a, b, c, s], dict=True)[0]
print("1. what goes with all three: a = %s, b = %s, s = %s, c is free: %s" % (sol.get(a), sol.get(b), sol.get(s), c not in sol))
w = S.Symbol("w", real=True); g = -Rz(w); forms = 1 - S.trace(g) + (S.trace(g) ** 2 - S.trace(g * g)) / 2 - g.det()                             # spin times own spin = all forms; even less odd
print("2. at one point: (even less odd forms) over |det(1 - g)| = %s; times the direction, half for the turn: %s; the two points: %s" % (S.simplify(forms / (S.eye(3) - g).det()), S.simplify(S.trace(g) / 2), S.simplify(S.trace(g))))
half = lambda j: (-1) ** j; print("3. the half-turn that takes the one point into the other, on a wave of turning number j with no charge: j = 0: %+d, j = 1: %+d; so a weight between them is forbidden while the two points are alike" % (half(0), half(1)))
L, lam, wt, k = S.symbols("L lam wt k"); E = lam * L ** 3 + wt + k / L ** 4; r = S.solve([E.subs(L, 1), S.diff(E, L).subs(L, 1)], [lam, wt], dict=True)[0]
print("4. three flat ticks, all lengths alike: at rest beside four flat the points weigh %s, the second change is %s: a valley if what goes round pushes (k > 0) and the points weigh below nothing, a top if it pulls" % (r[wt], S.factor(S.diff(E, L, 2).subs(L, 1).subs(r))))
