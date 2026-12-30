"""P-989: what a letter with a direction costs beside the way directions are carried, from the field equation itself, written out.  A = (how directions are carried) + eps (b beside one letter); the part of D F that is linear in eps is - (cost) b.
Curvature -1 (upper half space): a bending, the size, the closed step.  Curvature +1: the known -2 (Gibbons and Steif; the size beside the turnings), as a control.  python3 what_a_mixed_piece_costs.py"""
import sympy as S
x, y, z, e = S.symbols("x y z epsilon", real=True); X = (x, y, z)
def carried(lam):
    """g = lam^2 (dx^2 + dy^2 + dz^2), frame e_i = lam dx_i: the matrices w_mu[i, j] by which directions are carried"""
    d = [S.diff(S.log(lam), q) for q in X]; return [S.Matrix(4, 4, lambda i, j: 0 if 3 in (i, j) else (int(i == m) * d[j] - int(j == m) * d[i])) for m in range(3)]
def linear(lam, a):
    """the part of (D^m F_mn), linear in eps, for A = w + eps a; a is a list of three 4 x 4 matrices"""
    w = carried(lam); A = [w[m] + e * a[m] for m in range(3)]; c = lambda P, R: P * R - R * P; cut = lambda M: M.applyfunc(lambda q: S.diff(q, e).subs(e, 0)); rg = lam ** 3
    F = [[S.diff(A[n], X[m]) - S.diff(A[m], X[n]) + c(A[m], A[n]) for n in range(3)] for m in range(3)]
    return [cut(sum((S.diff(rg * lam ** -4 * F[m][n], X[m]) + c(A[m], rg * lam ** -4 * F[m][n]) for m in range(3)), S.zeros(4, 4)) / rg * lam ** 2) for n in range(3)], F
def beside_a_letter(B, lam): return [S.Matrix(4, 4, lambda i, j: B[i, m] * lam if (j == 3 and i < 3) else (-B[j, m] * lam if (i == 3 and j < 3) else 0)) for m in range(3)]           # B in the frame, first the direction, then the step
def cost(lam, a):
    L, F = linear(lam, a); out = set()
    for m in range(3):
        for i in range(4):
            for j in range(4):
                for at in points:
                    p, q = (S.nsimplify(S.sympify(k).subs(at)) for k in (L[m][i, j], a[m][i, j]))
                    if q != 0: out.add(S.simplify(-p / q))
                    elif S.simplify(p) != 0: out.add("other: %s" % p)
    return out
lam = 1 / z; points = [dict(zip(X, map(S.Rational, t))) for t in (('1/3', '-2/5', '3/7'), ('-5/4', '1/6', '7/3'), ('2', '9/11', '1/2'))]                                 # exact, at three places
def hess(f): 
    G = lambda k, m, n: (int(k == m) * S.diff(S.log(lam), X[n]) + int(k == n) * S.diff(S.log(lam), X[m]) - int(m == n) * S.diff(S.log(lam), X[k])); return S.Matrix(3, 3, lambda m, n: (S.diff(f, X[m], X[n]) - sum(G(k, m, n) * S.diff(f, X[k]) for k in range(3))) / lam ** 2)
for f in (z ** 3, (z / ((x - 1) ** 2 + (y + 2) ** 2 + z ** 2)) ** 3):
    B = hess(f) - f * S.eye(3); print("curvature -1, a bending (Hess f - f, f = %s; trace %s): cost" % (f, S.simplify(B.trace())), cost(lam, beside_a_letter(B, lam)))
print("curvature -1, the size with a letter: cost", cost(lam, beside_a_letter(S.eye(3), lam)))
h = [S.diff(z ** 2, q) / lam for q in X]; print("curvature -1, the closed step with a letter (d of z^2): cost", cost(lam, beside_a_letter(S.Matrix(3, 3, lambda i, m: sum(S.LeviCivita(i, m, k) * h[k] for k in range(3))), lam)))
lam1 = 2 / (1 + x ** 2 + y ** 2 + z ** 2); turnings = [S.Matrix(4, 4, lambda i, j: 0 if 3 in (i, j) else -S.LeviCivita(m, i, j) * lam1) for m in range(3)]
print("curvature +1, the size beside the turnings: cost", cost(lam1, turnings), " and with a letter:", cost(lam1, beside_a_letter(S.eye(3), lam1)))
w = linear(lam, [S.zeros(4, 4)] * 3)[1]; print("the way directions are carried solves the equation by itself:", all(S.simplify(q) == 0 for n in range(3) for q in (sum((S.diff(lam ** -1 * w[m][n], X[m]) + carried(lam)[m] * lam ** -1 * w[m][n] - lam ** -1 * w[m][n] * carried(lam)[m] for m in range(3)), S.zeros(4, 4))).subs(e, 0)))
