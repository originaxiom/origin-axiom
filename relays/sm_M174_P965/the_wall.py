"""M174 (P-965): what keeps a curved history still?  1. what a light ray along the history sees, with weights that change from place to place, in seven directions; 2. by powers of the size alone, which terms can hold it beside four flat directions; 3. the named history.  No measured number.  python3 the_wall.py"""
import itertools, math
import sympy as S
import numpy as np
from scipy.optimize import linprog
t, x1, x2, x3, x, y, z = X = S.symbols("t x1 x2 x3 x y z")
def ricci(diag):
    """Ricci of a metric that has only a diagonal, by the plain formulas"""
    n = len(diag); g = diag; G = lambda k, i, j: ((S.diff(g[k], X[j]) if i == k else 0) + (S.diff(g[k], X[i]) if j == k else 0) - (S.diff(g[i], X[k]) if i == j else 0)) / (2 * g[k]); C = [[[G(k, i, j) for j in range(n)] for i in range(n)] for k in range(n)]
    return lambda i, j: sum(S.diff(C[k][i][j], X[k]) - S.diff(C[k][i][k], X[j]) + sum(C[k][k][m] * C[m][i][j] - C[k][j][m] * C[m][i][k] for m in range(n)) for k in range(n))
for A in (S.Integer(0), x * z / 5 + z ** 2 / 7):
    w = S.exp(2 * A); hyp = [1 / z ** 2] * 3; R = ricci([-w, w, w, w] + [w * h for h in hyp]); at = {x: S.Rational(1, 3), z: S.Rational(4, 5), y: 0, t: 0, x1: 0, x2: 0, x3: 0}; phi = S.exp(-A)
    seen = R(0, 0) + R(6, 6) * z ** 2 + 2 * z * R(0, 6)                                                                                     # the ray: one step of time, one step of length along z, in the metric without the weights
    hess = S.diff(phi, z, 2) + S.diff(phi, z) / z - S.diff(phi, x) * 0; hess = z ** 2 * hess; print("weights exp(2 A), A = %s: the ray sees %.6f; by hand -2 + 5 (second change of exp(-A) along it) exp(A) = %.6f" % (A, float(seen.subs(at)), float((-2 + 5 * hess / phi).subs(at))))
print("so with no weights it sees -2/(L L); and where exp(-A) is largest it can see no more than that, on any metric with a curving below nothing")
terms = {"weight of the two points": 0, "a field of the force along the history, or curvings squared": 1, "curving at the two points": 2, "a field through the history (three-form)": 3, "what goes round once": 4, "what goes round twice": 7}
def holds(signs):
    """is there a valley beside four flat directions?  E = 3 V L/(kk) + a constant (fitted) + sum c L^-p.  Flat and at rest: sum (p + 3) c = - 2; a valley: sum (p + 1)(p + 3) c > 0"""
    p = np.array([terms[k] for k in signs]); s = np.array(list(signs.values())); r = linprog(-(p + 1.) * (p + 3) * s, A_eq=[(p + 3) * s], b_eq=[-2.], bounds=[(1e-9, 1e4)] * len(p)); return r.status == 0 and -r.fun > 1e-9 or r.status == 3
print("a constant is fitted in every row so that the four are flat. One term alone:"); [print("   %-62s below nothing: %s; above: %s" % (k, "a top" if -2 * (p + 1) < 0 else "?", "never at rest")) for k, p in terms.items()]
print("two terms that give a valley (- below nothing, + above):"); small = set()
for (k, m) in itertools.permutations(terms, 2):
    if terms[k] < terms[m] and holds({k: -1, m: 1}): small.add((k, m))
    if terms[k] < terms[m] and holds({k: 1, m: -1}): print("   ! + %s, - %s" % (k, m))
for k in sorted({a for a, _ in small}, key=terms.get): print("   - %s, with + any of: %s" % (k, "; ".join(m for a, m in sorted(small, key=lambda q: terms[q[1]]) if a == k)))
V, Om = 5.2274, 2490.; L5 = 7 * Om / (192 * math.pi ** 2 * V); L = L5 ** .2; M = (V * L ** 3) ** .5; print("the named history, what goes round pulls (2,490, sm3): it pays for the curving at L = %.2f kk^(1/5), the weight of the four's gravity times L there %.1f; it is a top, and falls with weight squared %.0f/(L L); loops of gravity count below %.2f kk^(1/5)" % (L, M * L, -2 * 5 * 3 / 7.5, (1 / ((4 * math.pi) ** 3.5 * math.gamma(3.5))) ** .2))
print("the four curved below nothing instead: their radius squared is at the most 3/2 of L L (a constant alone gives just that; sm3)")
