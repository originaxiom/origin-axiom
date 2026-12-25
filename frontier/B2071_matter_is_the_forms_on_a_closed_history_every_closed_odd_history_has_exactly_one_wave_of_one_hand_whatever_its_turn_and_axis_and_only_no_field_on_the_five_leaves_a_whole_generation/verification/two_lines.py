"""agy-exp's proof (M105), made again by main: the cubic anomaly of the fifteen charged states with hands a_i on the five-bar and b_ij on the ten vanishes on the four charges only if all fifteen hands are equal. No data."""
import itertools
import sympy as sp
x = sp.symbols('x1:5'); X = list(x) + [-sum(x)]; a = sp.symbols('a1:6'); b = {p: sp.Symbol('b%d%d' % (p[0] + 1, p[1] + 1)) for p in itertools.combinations(range(5), 2)}
A = sp.Poly(sp.expand(sum(-a[i]*X[i]**3 for i in range(5)) + sum(s*(X[i] + X[j])**3 for (i, j), s in b.items())), *x)
print('coefficient of x1 x2 x3:', sp.factor(A.coeff_monomial(x[0]*x[1]*x[2])))
v = list(a) + list(b.values()); M = sp.Matrix([[c.coeff(s) for s in v] for c in A.coeffs()]); print('rank of the conditions on the fifteen hands:', M.rank(), '; what is left:', [list(k) for k in M.nullspace()] == [[1]*15] and 'all equal')
L = sp.expand(sum(-X[i] for i in range(5)) + sum(X[i] + X[j] for i, j in b)); print('and then the first moment is', L)
bad = [n for n in range(5, 200) if not all((k % n) and True for k in (1, 2*n - 4)) or (2 % n == 0) or ((2*n - 3) % n == 0) or (4 + 2*n - 4) % (2*n)]
print('for every axis of order five and more (to 199) T = (1, 1, 1, 1, 2n - 4)/2n closes and leaves nothing charged; exceptions:', bad)
