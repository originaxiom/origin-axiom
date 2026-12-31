"""A209, E1, E2, E4. Own road: the seven-dimensional metric g = 3 (1-e r)^(2/3) h + 4 (1-e r)^(-1/3) |D y|^2, h of constant
curvature k (k = -1: e = 1; the round space k = 1: e = -1), D the spin connection on four numbers y, r = |y|^2.
h in conformally flat coordinates, h = 4 dx^2/(1 + k x^2)^2. Ricci by exact differentiation (truncated series in seven
variables, second order) in 40-digit numbers. Then the edge, and what a wall would have to weigh there."""
import mpmath as mp, random
mp.mp.dps = 40; n = 7
class J:                                             # value, gradient, hessian
    __slots__ = 'v', 'g', 'h'
    def __init__(s, v, g=None, h=None): s.v = mp.mpf(v); s.g = g or [mp.mpf(0)]*n; s.h = h or [[mp.mpf(0)]*n for _ in range(n)]
    def __add__(a, b): b = b if isinstance(b, J) else J(b); return J(a.v+b.v, [x+y for x, y in zip(a.g, b.g)], [[a.h[i][j]+b.h[i][j] for j in range(n)] for i in range(n)])
    __radd__ = __add__
    def __neg__(a): return a*(-1)
    def __sub__(a, b): return a+(b*(-1) if isinstance(b, J) else -b)
    def __mul__(a, b):
        if not isinstance(b, J): return J(a.v*b, [x*b for x in a.g], [[x*b for x in r] for r in a.h])
        return J(a.v*b.v, [a.v*b.g[i]+b.v*a.g[i] for i in range(n)], [[a.v*b.h[i][j]+b.v*a.h[i][j]+a.g[i]*b.g[j]+a.g[j]*b.g[i] for j in range(n)] for i in range(n)])
    __rmul__ = __mul__
    def pw(a, p): f0, f1, f2 = a.v**p, p*a.v**(p-1), p*(p-1)*a.v**(p-2); return J(f0, [f1*x for x in a.g], [[f1*a.h[i][j]+f2*a.g[i]*a.g[j] for j in range(n)] for i in range(n)])
def eps(i, j, k): return (i-j)*(j-k)*(k-i)//2
I4 = [[[0]*4 for _ in range(4)] for _ in range(3)]   # left units i, j, k on y = (y0, y1, y2, y3)
for a in range(3):
    I4[a][0][a+1] = -1; I4[a][a+1][0] = 1
    for b in range(3):
        for c in range(3):
            if eps(a, b, c): I4[a][c+1][b+1] = eps(a, b, c)
def metric(pt, k, e, p1=mp.mpf(2)/3, p2=-mp.mpf(1)/3):
    X = [J(pt[i], [mp.mpf(i == j) for j in range(n)]) for i in range(n)]
    x, y = X[:3], X[3:]; w = (1+k*(x[0]*x[0]+x[1]*x[1]+x[2]*x[2])).pw(-1); r = sum((q*q for q in y), J(0)); u = 1+(-e)*r
    F, G = 3*u.pw(p1), 4*u.pw(p2)
    # frame E_i = 2 w dx_i ; w_ij = -2 k w (x_j dx_i - x_i dx_j)*(-1)^? : fixed by the first structure equation below
    # dE_i = 2 dw^dx_i = -4 k w^2 x_j dx_j ^ dx_i ;  w_ij = 2 k w (x_i dx_j - x_j dx_i) solves dE_i + w_ij E_j = 0
    A = [[[J(0) for _ in range(3)] for _ in range(4)] for _ in range(4)]          # D y = dy + A_m y dx_m
    for a in range(3):
        for i in range(3):
            for j in range(3):
                s = eps(a, i, j)
                if s:
                    # spin lift: (1/2) * (1/2) eps_aij w_ij * unit_a  (sign fixed: units obey [I_a,I_b] = 2 eps I_c)
                    c = [2*k*w*(x[i]*mp.mpf(j == m)-x[j]*mp.mpf(i == m)) for m in range(3)]
                    for P in range(4):
                        for Q in range(4):
                            if I4[a][P][Q]:
                                for m in range(3): A[P][Q][m] = A[P][Q][m]+c[m]*(mp.mpf(s*I4[a][P][Q]*SG)/4)
    D = [[sum((A[P][Q][m]*y[Q] for Q in range(4)), J(0)) for m in range(3)]+[J(P == q) for q in range(4)] for P in range(4)]
    g = [[sum((D[P][a]*D[P][b] for P in range(4)), J(0))*G for b in range(n)] for a in range(n)]
    for i in range(3): g[i][i] = g[i][i]+4*w*w*F
    return g
def ricci(g):
    M = mp.matrix(n, n)
    for a in range(n):
        for b in range(n): M[a, b] = g[a][b].v
    V = M**-1; R = range(n)
    d = lambda a, b, c: g[a][b].g[c]
    G1 = [[[(d(a, b, c)+d(a, c, b)-d(b, c, a))/2 for c in R] for b in R] for a in R]        # lower first
    G = [[[sum(V[a, e]*G1[e][b][c] for e in R) for c in R] for b in R] for a in R]
    dV = [[[-sum(V[a, e]*d(e, f, m)*V[f, b] for e in R for f in R) for m in R] for b in R] for a in R]
    dG = lambda a, b, c, m: sum(dV[a][e][m]*G1[e][b][c]+V[a, e]*(g[e][b].h[c][m]+g[e][c].h[b][m]-g[b][c].h[e][m])/2 for e in R)
    Ric = mp.matrix(n, n)
    Rm = {}
    for b in R:
        for c in range(b, n):
            t = sum(dG(a, b, c, a)-dG(a, b, a, c) for a in R)+sum(G[a][a][e]*G[e][b][c]-G[a][c][e]*G[e][b][a] for a in R for e in R)
            Ric[b, c] = Ric[c, b] = t
    return M, V, Ric
def mixed(g): M, V, Ric = ricci(g); X = V*Ric; return X
random.seed(9)
def pt(rm): x = [mp.mpf(random.uniform(-.3, .3)) for _ in range(3)]; y = [mp.mpf(random.gauss(0, 1)) for _ in range(4)]; q = mp.sqrt(sum(t*t for t in y)); s = mp.sqrt(mp.mpf(random.uniform(.1, rm))); return x+[t*s/q for t in y]
if __name__ == '__main__':
    for SG in (1, -1):
        X = mixed(metric(pt(.8), -1, 1)); print('sign of the spin lift', SG, ' largest entry of Ricci, saddle:', mp.nstr(max(abs(z) for z in X), 5))
        if max(abs(z) for z in X) < mp.mpf(10)**-25: break
    for k, e, nm in ((-1, 1, 'saddle, 1 - r'), (1, -1, 'round, 1 + r'), (-1, -1, 'saddle, 1 + r (control)'), (1, 1, 'round, 1 - r (control)')):
        print(nm, [mp.nstr(max(abs(z) for z in mixed(metric(pt(.8), k, e))), 5) for _ in range(3)])
    print('saddle with the power 1/3 in place of 2/3 (control):', mp.nstr(max(abs(z) for z in mixed(metric(pt(.8), -1, 1, mp.mpf(1)/3))), 5))
    f = lambda s: 2*(1-s*s)**(-mp.mpf(1)/6)
    print('edge: distance from the history', mp.nstr(mp.quad(f, [0, .9, 1]), 10), ' ; its length of curving at the middle sqrt3 =', mp.nstr(mp.sqrt(3), 6), ' ; volume of the four over a place, finite:', mp.nstr(mp.quad(lambda s: 3**1.5*(1-s*s)*16*(1-s*s)**(-mp.mpf(2)/3)*2*mp.pi**2*s**3, [0, 1]), 8))
    print('a cut at r and a wall there (mirrored), rates along the outward way: k_history, k_ball, sum')
    for r in ('0.05', '0.3', '0.7', '0.75', '0.8', '0.95'):
        r = mp.mpf(r); s = mp.sqrt(r); N = 2*(1-r)**(-mp.mpf(1)/6)
        kh = (-(2*s)/(3*(1-r)))/N; kb = (1/s+(2*s)/(6*(1-r)))/N
        print('   r =', mp.nstr(r, 3), mp.nstr(kh, 5), mp.nstr(kb, 5), ' energy of the wall ~ 2*sum =', mp.nstr(2*(3*kh+3*kb), 5), '; energy + pressure along the history ~ 2 k_history =', mp.nstr(2*kh, 5))
