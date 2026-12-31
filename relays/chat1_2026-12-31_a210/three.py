import sympy as sp, numpy as np
from itertools import combinations_with_replacement
z, x, y, w, t = sp.symbols('z x y w t', positive=True); f, b, U = (sp.Function(n)(z) for n in ('f', 'b', 'U'))
def ricci(g, X):
    n = len(X); V = g.inv(); R = range(n)
    G = [[[sp.simplify(sum(V[a, e]*(sp.diff(g[e, i], X[c])+sp.diff(g[e, c], X[i])-sp.diff(g[i, c], X[e])) for e in R)/2) for c in R] for i in R] for a in R]
    return sp.Matrix(n, n, lambda i, c: sp.simplify(sum(sp.diff(G[a][i][c], X[a])-sp.diff(G[a][a][i], X[c]) for a in R)+sum(G[a][a][e]*G[e][i][c]-G[a][c][e]*G[e][i][a] for a in R for e in R)))
# whole space, four flat + line + history + one circle b; warp e^(-2U/(n+2)), n = 5
X = [t, *sp.symbols('u1:4', real=True), z, x, y, w, sp.Symbol('q', real=True)]; k = sp.exp(-2*U/7)
g = k*sp.diag(-1, 1, 1, 1, 1, f**2/w**2, f**2/w**2, f**2/w**2, b**2); Q = ricci(g, X)
ray = lambda i: sp.expand(sp.simplify(k*(Q[i, i]/g[i, i]+Q[0, 0]/(-g[0, 0]))))          # null: one step of time, one along i, in the plain frame
F, B, u = sp.diff(f, z), sp.diff(b, z), sp.diff(U, z)
H = -2/f**2-sp.diff(f, z, 2)/f-2*F**2/f**2-F*B/(f*b)+u*F/f
print('G1 ray along the history is the one of the page (with a circle beside):', sp.simplify(ray(5)-H) == 0)
Lr = -3*sp.diff(f, z, 2)/f-sp.diff(b, z, 2)/b+sp.diff(U, z, 2)+u**2/7
print('   ray along the line:', sp.simplify(ray(4)-Lr) == 0, '; along the circle:', sp.simplify(ray(8)-(-sp.diff(b, z, 2)/b-3*F*B/(f*b)+u*B/b)) == 0)
D = sp.exp(-U)*f**3*b
print('   step 2: d/dz ln(D p/f) + 2/(f p) = - (f/p) * ray:', sp.simplify(sp.diff(sp.log(D*F/f), z)+2/(f*F)+f/F*H) == 0)
c = sp.symbols('c', positive=True)
sub = lambda e: sp.simplify(e.subs(U, 6*sp.log(z)).subs(f, z/sp.sqrt(2)).doit())
H1 = -2/f**2-sp.diff(f, z, 2)/f-2*F**2/f**2+u*F/f
print('G2 A209\'s space, z = e^-r: f = z/sqrt2, U = 6 ln z: ray', sub(H1), '; content density', sub(sp.exp(-U)*f**3), '; true length density', sub(sp.exp(-U/6)), ': f falls towards z = 0, no end there, content endless there')
rng = np.random.default_rng(10); found = 0; tried = 0; close = 1e9
for q in range(0, 7):
    for _ in range(300000 if q else 100000):
        a = rng.uniform(0, 1); bs = rng.normal(0, 3, q); u_ = rng.uniform(-5, 40); m = 6+q; S = bs.sum(); d = 3*a+S-u_
        tried += 1
        if d <= -1 or u_ < m: continue
        r1 = a*(1-a)-2*a*a-a*S+u_*a-(2 if a == 1 else 0); r2 = -3*a*(a-1)-(bs*(bs-1)).sum()-u_+u_*u_/m
        r3 = (-bs*(d-1)).min() if q else 0
        v = -min(r1, r2, r3); close = min(close, v); found += v <= 0
print(f'G3 ends like powers tried {tried}, with finite content, no end and all rays allowed: {found}; the nearest misses a ray by {close:.3f}')
bad = 0; n = 0
for _ in range(4000):                                            # G4: s = ln(1/f) from 0 to 60; ln p a random walk; D from the bound itself
    s = np.linspace(0, 60, 6001); h = s[1]-s[0]; lp = np.cumsum(rng.normal(rng.uniform(-1, 1), rng.uniform(0, 3), 6001)*h)
    W = np.concatenate([[0], np.cumsum((2*np.exp(-2*lp))[:-1]*h)]); lD = W-s-lp          # D p/f = e^W, the least allowed; f = e^-s
    con = np.logaddexp.reduce(lD-s-lp+np.log(h)); tail = np.logaddexp.reduce((lD-s-lp)[-300:]+np.log(h))-con
    le = np.logaddexp.reduce((lD+3*s)/6-s-lp+np.log(h)); tl = np.logaddexp.reduce(((lD+3*s)/6-s-lp)[-300:]+np.log(h))-le
    n += 1; bad += tail < -12 and tl > -1
print(f'G4 drawn by lot {n}; content settled and length still growing: {bad}')
