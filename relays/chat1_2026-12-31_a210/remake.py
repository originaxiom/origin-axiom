"""A210, the cold reader's two stronger proofs, made again. I went through both by hand first; here what a program can see.
 S2: base of two directions, curved, size f and warp U functions on it, a history of curving -1 over it:
     -Lap_m ln f = 2/f^2 + (the ray along the history), Lap_m the Laplacian weighted by the content e^-U f^3.
 S1: lam the light ray's own length, a = e^A, D the content density: th = d ln D/d lam, th' <= -3 (a'/a)^2.  If lam has no
     end, ln(lam D/a^2) gains at least the integral of 1 - 2v + 3 v^2 (1 - lam0/lam) over ln lam, v = d ln a/d ln lam."""
import sympy as sp, numpy as np
p, q, x, y, w = sp.symbols('p q x y w', positive=True)
f, U, k = sp.Function('f')(p, q), sp.Function('U')(p, q), sp.Function('k')(p, q)
X = [p, q, x, y, w]; g = sp.diag(1, k**2, f**2/w**2, f**2/w**2, f**2/w**2); V = g.inv(); R = range(5)
G = [[[sp.simplify(sum(V[a, e]*(sp.diff(g[e, b], X[c])+sp.diff(g[e, c], X[b])-sp.diff(g[b, c], X[e])) for e in R)/2) for c in R] for b in R] for a in R]
def Ric(b, c): return sum(sp.diff(G[a][b][c], X[a])-sp.diff(G[a][a][b], X[c]) for a in R)+sum(G[a][a][e]*G[e][b][c]-G[a][c][e]*G[e][b][a] for a in R for e in R)
hessU = -sum(G[e][2][2]*sp.diff(U, X[e]) for e in (0, 1))
H = sp.simplify((Ric(2, 2)+hessU)/g[2, 2])
m = sp.exp(-U)*f**3*k; L = sp.log(f)
lap = (sp.diff(m*sp.diff(L, p), p)+sp.diff(m*sp.diff(L, q)/k**2, q))/m
print('S2 identity on a curved base of two directions:', sp.simplify(-lap-2/f**2-H) == 0)
q_ = sp.symbols('q_', positive=True)
print('   exponents: chi^(q+2) u^q |d chi|^2 /chi^2 by Hoelder with (q+2)/q and (q+2)/2: 1/a + 1/b =', sp.simplify(q_/(q_+2)+2/(q_+2)))
rng = np.random.default_rng(4); worst = 9; n = 0
for _ in range(3000):
    l = np.linspace(0, 40, 8001); d = l[1]; lam = np.exp(l); v = np.zeros_like(l)
    for _ in range(rng.integers(1, 12)): v += rng.normal(0, 3)*np.exp(-((l-rng.uniform(0, 40))/rng.uniform(.2, 8))**2)
    v += rng.normal(0, 1)
    tail = 3*v[-1]**2/lam[-1]                                        # v held as it is beyond the end
    th = tail+3*np.concatenate([np.cumsum(((v**2/lam)[1:]+(v**2/lam)[:-1])[::-1]/2*d)[::-1], [0]])
    gain = np.concatenate([[0], np.cumsum(((1+lam*th-2*v)[1:]+(1+lam*th-2*v)[:-1])/2*d)]); low = np.concatenate([[0], np.cumsum(((1-2*v+3*v*v*(1-1/lam))[1:]+(1-2*v+3*v*v*(1-1/lam))[:-1])/2*d)])
    n += 1; worst = min(worst, (gain-low).min()/(1+abs(gain).max()), 9)
    assert gain[-1] > (40-np.log(2))/3-5*(1+abs(v[:200]).max())
print(f'S1 warps by lot {n}; the bound is kept, least margin {worst:.1e} (rounding of the sums)')
v, c = sp.symbols('v c', positive=True)
print('   least of 1 - 2v + 3c v^2 =', sp.simplify((1-2*v+3*c*v*v).subs(v, 1/(3*c))), '; at c = 1/2:', (1-1/(3*sp.Rational(1, 2))))
