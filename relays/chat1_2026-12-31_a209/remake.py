"""A209, the cold reader's points made again. R1: a space that the draft forbade. In closed form, checked from the metric:
 dr^2 + e^(2r) (flat four + m flat) + c (saddle of curving -1), c = 2/(m+4), has Ricci = -(m+4) times the metric. The reader
 had m = 3, four further directions; with m = 0 ONE further direction is enough. Then: what a wall would weigh that cuts it off
 so that its content is finite. R3: which halves of the half spins the fold of the odd turn keeps."""
import sympy as sp, numpy as np
r, x, y, z = sp.symbols('r x y z', positive=True)
def ricci(g, X):
    n = len(X); V = g.inv(); R = range(n)
    G = [[[sp.simplify(sum(V[a, e]*(sp.diff(g[e, b], X[c])+sp.diff(g[e, c], X[b])-sp.diff(g[b, c], X[e])) for e in R)/2) for c in R] for b in R] for a in R]
    return sp.Matrix(n, n, lambda b, c: sp.simplify(sum(sp.diff(G[a][b][c], X[a])-sp.diff(G[a][a][b], X[c]) for a in R)+sum(G[a][a][e]*G[e][b][c]-G[a][c][e]*G[e][b][a] for a in R for e in R)))
for m in (0, 3):
    f = sp.symbols('t u1:%d' % (4+m), real=True); X = [r, *f, x, y, z]; c = sp.Rational(2, m+4)
    g = sp.diag(1, -sp.exp(2*r), *[sp.exp(2*r)]*(3+m), c/z**2, c/z**2, c/z**2)
    Q = ricci(g, X); print(f'R1 {1+m} further direction(s) beside the four and the history: Ricci + {m+4} g = 0:', sp.simplify(Q+(m+4)*g) == sp.zeros(len(X)))
print('   along any ray of light the curving is then nothing, so nothing there weighs less than nothing; the content, the integral of e^(%s r), has no end' % '(m+2)')
print('   cut at r = 0, mirrored: rate of time 1, of the history 0; energy + pressure along the history ~ 2(0 - 1) =', 2*(0-1))
print('R3 fold done by the odd turn twice: on the half that hears the history -1; on the other -(q q), a turning by a full round / order')
for o in (4, 8, 12, 20, 24):
    a = 2*np.pi/o*2/1; w = [round(float(-np.cos(a)), 3)]       # q of order o turns the second half by a full round / o; done twice by twice that
    print(f'   q of order {o:2d}: fold of {o//2:2d}; second half: {w[0]:+.3f} ', 'kept' if abs(w[0]-1) < 1e-9 else 'not kept')
