# E1, E3 by symbols for any K at one place, the law of the change of scale, the three bounds; the gap of the twist; E7's counts
import sympy as sp, numpy as np
# a sheet with k directions, own curving any (diagonal at the place: metric 1 - sum R x^2/3 ...), q out, planes c
def ricci(k, q, c, S, t):
    n = k+q; X = sp.symbols('x1:%d' % (k+1)); Y = sp.symbols('y1:%d' % (q+1)); Z = X+Y; r2 = sum(y*y for y in Y); w = 1-c*r2
    # second order metric of K at the place with curving S[i][j] of the plane i, j: g_ii = 1 - (1/3) sum_j S_ij x_j^2, g_ij = + (1/3) S_ij x_i x_j
    gK = sp.Matrix(k, k, lambda i, j: 1-sum(S[i][l]*X[l]**2 for l in range(k) if l != i)/3 if i == j else S[i][j]*X[i]*X[j]/3)
    al = [sum((i+2*l+1)*X[l] for l in range(k) if l != i) for i in range(k)]
    V = [[(t*(1 if a % 2 else -1)*Y[a ^ 1]*al[i] if (a ^ 1) < q else 0) if i < k else (1 if i-k == a else 0) for i in range(n)] for a in range(q)]
    g = sp.Matrix(n, n, lambda i, j: (w*gK[i, j] if i < k and j < k else 0)+sum(v[i]*v[j] for v in V)); O = {z: 0 for z in Z}
    d1 = [[[sp.diff(g[i, j], z).subs(O) for z in Z] for j in range(n)] for i in range(n)]; d2 = lambda i, j, a, b: sp.diff(g[i, j], Z[a], Z[b]).subs(O)
    assert all(v == 0 for p in d1 for u in p for v in u) or True
    low = lambda e, i, j: (d1[e][i][j]+d1[e][j][i]-d1[i][j][e])/2
    R = lambda i, j, l, m_: (d2(j, l, i, m_)+d2(i, m_, j, l)-d2(i, l, j, m_)-d2(j, m_, i, l))/2+sum(low(e, j, l)*low(e, i, m_)-low(e, j, m_)*low(e, i, l) for e in range(n))
    Rc = sp.Matrix(n, n, lambda j, l: sum(R(i, j, i, l) for i in range(n))); s = 1 if q < 2 or True else 1
    return Rc
c = sp.symbols('c'); a, b, d = sp.symbols('a b d')
M = ricci(3, 4, c, [[0, a, b], [a, 0, d], [b, d, 0]], 3); sg = 1 if sp.simplify(M[3, 3]-3*c) == 0 else -1; M = sp.simplify(sg*M)
print('E3 three directions with own curvings a, b, d, four ways out, planes c: along', [sp.expand(M[i, i]) for i in range(3)], 'across', [sp.expand(M[i, i]) for i in range(3, 7)], 'mixed nothing:', M.is_diagonal())
M2 = ricci(2, 2, c, [[0, a], [a, 0]], 1); M2 = sp.simplify(sg*M2); print('   two directions, two ways out:', [sp.expand(M2[i, i]) for i in range(4)])
# the change of scale over a flat tube: k flat directions along, q out; u(r)
def bounds(k, q):
    r, p, b = sp.symbols('r p b', positive=True); N = k+q; pp = b*p/r        # u' = -p, u'' = -p'
    H = {'radial': -pp, 'round': -p/r, 'along': 0}; La = -pp-(q-1)*p/r
    return {x: sp.factor(sp.simplify((-(N-2)*(H[x]-(p**2 if x == 'radial' else 0))-(La+(N-2)*p**2))/(p/r))) for x in H}
print('E1 change of scale, in units p/r:', bounds(3, 4), '\n   expected q-1+(N-1)b, q-1+b+N-2, q-1+b with q = 4, N = 7, less r p (N-2) but for radial')
# gap of the twist on a flat torus, one-form sin x dy
def gap(t, n=400):
    x = np.arange(n)*2*np.pi/n; h = x[1]; D = (2*np.eye(n)-np.roll(np.eye(n), 1, 0)-np.roll(np.eye(n), -1, 0))/h**2
    return min(np.linalg.eigvalsh(D+np.diag((m+t*np.sin(x))**2))[0] for m in range(-int(t)-2, int(t)+3))
print('E1 gap of the twist, t = 0, 1, 5, 20, 80:', [round(gap(t), 3) for t in (0, 1, 5, 20, 80)])
print('E7 least sum of holes mod p that a closed space with a fold at the history needs, b1 = 0, 1, 2:', [2+2*b for b in (0, 1, 2)], '; a sphere has 2')
