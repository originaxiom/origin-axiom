"""B2147: the sheet's near neighbourhood, by main, from the metric; and what the way back to a round sphere asks for.
The physical seat's construction (M66, part 3).  Nothing here is taken from its programs.
g = (1 - r^2) (history) + |dy + t J y alpha|^2, history (da^2 + db^2 + dh^2)/h^2, y in q directions, alpha a one-form on the history.
python3 near_the_sheet.py            python3 near_the_sheet.py plus     (a plant: + r^2 for - r^2)"""
import sys
import sympy as sp
PLUS = 'plus' in sys.argv[1:]; q = 4; n = 3 + q; t = sp.Integer(5)
a, b, h = sp.symbols('a b h', positive=True); Y = list(sp.symbols('y1:%d' % (q + 1))); X = [a, b, h] + Y
al = [b*h, a**2 - h, a*b]                                   # any one-form will do
r2 = sum(y*y for y in Y); w = 1 + r2 if PLUS else 1 - r2
rows = [[0]*n for _ in range(q)]
for k in range(q):
    m = k ^ 1; s = 1 if k % 2 else -1                        # J: pairs (1,2), (3,4) turned by a quarter
    rows[k][3 + k] = 1
    for i in range(3): rows[k][i] = t*s*Y[m]*al[i]
g = sp.Matrix(n, n, lambda i, j: sum(rows[k][i]*rows[k][j] for k in range(q)) + (w/h**2 if i == j and i < 3 else 0))
P = {a: sp.Rational(1, 3), b: sp.Rational(2, 5), h: sp.Rational(3, 2), **{y: 0 for y in Y}}
at = lambda e: sp.sympify(e).subs(P)
g0 = g.applyfunc(at); gi = g0.inv(); I = range(n)
d1 = [[[at(sp.diff(g[i, j], x)) for x in X] for j in I] for i in I]
d2 = [[[[at(sp.diff(g[i, j], x, y)) for y in X] for x in X] for j in I] for i in I]
low = lambda c, i, j: (d1[c][i][j] + d1[c][j][i] - d1[i][j][c])/2
G = [[[sum(gi[c, e]*low(e, i, j) for e in I) for j in I] for i in I] for c in I]
def Rm(i, j, k, l):                                          # the curvature with all indices down
    return (d2[i][l][j][k] + d2[j][k][i][l] - d2[i][k][j][l] - d2[j][l][i][k])/2 + sum(g0[e, f]*(G[e][j][k]*G[f][i][l] - G[e][j][l]*G[f][i][k]) for e in I for f in I)
sec = lambda i, j: -Rm(i, j, j, i)/(g0[i, i]*g0[j, j] - g0[i, j]**2)
Ric = sp.Matrix(n, n, lambda j, k: sum(gi[i, l]*Rm(i, j, l, k) for i in I for l in I))

sign = 1 if sec(0, 1) == -1 else -1
S = lambda i, j: sign*sec(i, j)
print('planes in the history:', {S(i, j) for i in range(3) for j in range(i)}, ' one way in, one out:', {S(i, j) for i in range(3) for j in range(3, n)}, ' both out:', {S(i, j) for i in range(3, n) for j in range(3, i)})
E = Ric*gi; add = [sum(S(i, j) for j in I if j != i) for i in I]; E = E*(1 if E[0, 0] == add[0] else -1)
assert [E[i, i] for i in I] == add                            # the sign is no choice: Ricci is the sum of the planes through a way
print('Ricci along the history:', {E[i, i] for i in range(3)}, ' out of it:', {E[i, i] for i in range(3, n)}, ' mixed all nothing:', all(E[i, j] == 0 for i in I for j in I if i != j))
print('the history is a straight sheet (no second form):', all(G[c][i][j] == 0 for c in range(3, n) for i in range(3) for j in range(3)))
# area of a bent sheet y = s V(x): second order in s, for any slopes
V = sp.symbols('v1:%d' % (q + 1)); dV = sp.Matrix(q, 3, sp.symbols('p1:%d' % (3*q + 1))); s = sp.symbols('s')
m = sp.eye(3)*(1 - s**2*sum(v*v for v in V)) + s**2*dV.T*dV
print('area, twice the second order, less (slopes^2 - 3 V^2):', sp.expand(sp.diff(m.det(), s, 2).subs(s, 0)/2 - (sum(x*x for x in dV) - 3*sum(v*v for v in V))))
# the way back: a factor e^(2u), u' = -p, b = r p'/p, over a round space; leading part of Ricci in units of p/r
def back(N, q, slope): return min(q - 1 + (N - 1)*slope, q - 1 + slope + N - 2, q - 1 + slope)
for d in (7, 14, 17):
    N = 2*d - 1; k = N - 3; print('N =', N, ' out:', k, ' steepest way back allowed: %.3f' % ((k - 1)/(N - 1)), ' half of it leaves %.1f' % back(N, k, -(k - 1)/(N - 1)/2), ' a sudden way back (-1) leaves', back(N, k, -1))
assert {S(i, j) for i in range(3) for j in range(i)} == {-1} and {E[i, i] for i in range(3)} == {q - 2} and {E[i, i] for i in range(3, n)} == {3}
print('as the seat has it')
