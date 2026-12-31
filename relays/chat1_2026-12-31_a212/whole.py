# E4: B2147's steps in one run, on a bent torus in a round space of four (two ways out). Everything from the metric by differences.
# python3 -I whole.py            and the plants: none (no change of scale), sudden (way back with slope -1)
import sys, mpmath as mp
mp.mp.dps = 120; m = mp.mpf; PL = sys.argv[1] if len(sys.argv) > 1 else ''
A, rho, c, t = m('0.5'), m('0.4'), m(2), m(1); eps, r0, a, LL = m(10)**-24, m('0.03'), m('0.25'), m(60)
if PL == 'sudden': a = m(1)
q, N = 2, 4
def step(x): return m(0) if x <= 0 else m(1) if x >= 1 else 1/(1+mp.exp(1/x-1/(1-x)))
def base(s):                                               # curve on the round sphere of two, its slope, its normal and the normal's slope
    C, U = (mp.cos(A), mp.sin(A), m(0)), (-mp.sin(A), mp.cos(A), m(0)); cs, sn, cr, sr = mp.cos(s), mp.sin(s), mp.cos(rho), mp.sin(rho)
    e = [cs*U[0], cs*U[1], sn]; f = [-sn*U[0], -sn*U[1], cs]
    return [cr*C[i]+sr*e[i] for i in range(3)], [sr*f[i] for i in range(3)], [sr*C[i]-cr*e[i] for i in range(3)], [-cr*f[i] for i in range(3)]
def g0gs(s, y):                                            # the round metric and the sheet's own metric, coordinates s, phi, y1, y2 (phi = 0)
    r2 = y[0]**2+y[1]**2; r = mp.sqrt(r2); co = mp.cos(r); si = mp.sin(r)/r; ds = (co-si)/r2      # d_j(sin r/r) = y_j ds
    k, k1, n, n1 = base(s); up = lambda v: [v[0], m(0), v[1], v[2], m(0)]; turn = lambda v: [m(0), v[0], m(0), m(0), m(0)]   # x along, x round, two more, e5
    K, N1, e5 = up(k), up(n), [m(0)]*4+[m(1)]; Y = [y[0]*N1[i]+y[1]*e5[i] for i in range(5)]
    X = [[co*p+si*y[0]*u for p, u in zip(up(k1), up(n1))], [co*p+si*y[0]*u for p, u in zip(turn(k), turn(n))]]
    for j, nj in enumerate((N1, e5)): X.append([-si*y[j]*K[i]+y[j]*ds*Y[i]+si*nj[i] for i in range(5)])
    G0 = [[sum(p*u for p, u in zip(X[i], X[j])) for j in range(4)] for i in range(4)]
    al = mp.sin(s); V = [[0, -t*y[1]*al, 1, 0], [0, t*y[0]*al, 0, 1]]; w = 1-c*r2; gam = [mp.sin(rho)**2, k[0]**2]
    Gs = [[(w*gam[i] if i == j and i < 2 else 0)+V[0][i]*V[0][j]+V[1][i]*V[1][j] for j in range(4)] for i in range(4)]
    return G0, Gs, r
def gbar(s, y):
    G0, Gs, r = g0gs(s, y); x = r/eps
    if x >= 2: return G0
    if x <= 1: return Gs
    f = 1-step(x-1); return [[G0[i][j]+f*(Gs[i][j]-G0[i][j]) for j in range(4)] for i in range(4)]
def p(r):                                                  # p = -u': nothing up to eps/4, then rising, L r/eps, then falling slowly, cut off between r0 and 2 r0
    x = r/eps; v = LL*x*step(2*x-m('0.5'))*(1+(x/3)**8)**(-(1+a)/8); return v*(1-step(r/r0-1))
def geom(s, y, conf=True):
    r = mp.sqrt(y[0]**2+y[1]**2); h = [m(10)**-22, 1, r*m(10)**-22, r*m(10)**-22]; idx = (0, 2, 3)
    def at(d): return gbar(s+d.get(0, 0)*h[0], [y[0]+d.get(2, 0)*h[2], y[1]+d.get(3, 0)*h[3]])
    G = at({}); P = {i: (at({i: 1}), at({i: -1})) for i in idx}; Z = [[m(0)]*4 for _ in range(4)]
    d1 = [Z]*4; d2 = [[Z]*4 for _ in range(4)]; R4 = range(4)
    for i in idx: d1[i] = [[(P[i][0][x][z]-P[i][1][x][z])/(2*h[i]) for z in R4] for x in R4]; d2[i][i] = [[(P[i][0][x][z]+P[i][1][x][z]-2*G[x][z])/h[i]**2 for z in R4] for x in R4]
    for i, j in ((0, 2), (0, 3), (2, 3)):
        a1, a2, a3, a4 = at({i: 1, j: 1}), at({i: 1, j: -1}), at({i: -1, j: 1}), at({i: -1, j: -1})
        d2[i][j] = d2[j][i] = [[(a1[x][z]-a2[x][z]-a3[x][z]+a4[x][z])/(4*h[i]*h[j]) for z in R4] for x in R4]
    Gi = mp.matrix(G)**-1; low = [[[(d1[i][e][j]+d1[j][e][i]-d1[e][i][j])/2 for j in R4] for i in R4] for e in R4]
    Ga = [[[sum(Gi[k, e]*low[e][i][j] for e in R4) for j in R4] for i in R4] for k in R4]
    Rd = lambda i, j, k, l: (d2[j][k][i][l]+d2[i][l][j][k]-d2[i][k][j][l]-d2[j][l][i][k])/2+sum(low[e][j][k]*Ga[e][i][l]-low[e][j][l]*Ga[e][i][k] for e in R4)
    Ric = [[sum(Gi[i, l]*Rd(i, j, l, k) for i in R4 for l in R4) for k in R4] for j in R4]
    sg = 1 if CAL is None else CAL; Ric = [[sg*v for v in row] for row in Ric]
    if conf:                                               # Ric(e^2u g) = Ric - (N-2)(Hess u - du du) - (Lap u + (N-2)|du|^2) g
        pr = p(r); hh = r*m(10)**-30; pp = (p(r+hh)-p(r-hh))/(2*hh); dr = [0, 0, y[0]/r, y[1]/r]; du = [-pr*v for v in dr]
        dd = [[(-pp*dr[i]*dr[j]-pr*((1 if i == j else 0)-dr[i]*dr[j])/r if i > 1 and j > 1 else m(0)) for j in R4] for i in R4]
        He = [[dd[i][j]-sum(Ga[k][i][j]*du[k] for k in R4) for j in R4] for i in R4]; La = sum(Gi[i, j]*He[i][j] for i in R4 for j in R4); n2 = sum(Gi[i, j]*du[i]*du[j] for i in R4 for j in R4)
        Ric = [[Ric[i][j]-(N-2)*(He[i][j]-du[i]*du[j])-(La+(N-2)*n2)*G[i][j] for j in R4] for i in R4]
    Lc = mp.cholesky(mp.matrix(G)); Li = Lc**-1; M = Li*mp.matrix(Ric)*Li.T; M = (M+M.T)/2
    return min(mp.eigsy(M, eigvals_only=True))
CAL = None; far = geom(m('0.7'), [m('0.02'), m('0.011')], False); CAL = 1 if far > 0 else -1
print('the round space of four, far from the join: least source', mp.nstr(CAL*far if CAL > 0 else geom(m('0.7'), [m('0.02'), m('0.011')], False), 12), '(3 expected)')
print('own curving of the torus, least:', mp.nstr(-mp.sin(A)/(mp.sin(rho)*(mp.cos(rho)*mp.cos(A)-mp.sin(rho)*mp.sin(A))), 5), '; least source at the sheet, near:', mp.nstr(min(geom(m(s), [eps/9, eps/7], False) for s in (0, 1, 2, 3)), 5))
bad = 0; worst = None
print('r/eps or r        least source times r (all sides, all s)      without the change of scale')
for lab, r in [(f'{x} eps', m(x)*eps) for x in ('0.2', '0.3', '0.5', '0.7', '0.95', '1.1', '1.3', '1.5', '1.7', '1.9', '2.1', '3', '4', '6', '10', '100')]+[(f'1e{k}', m(10)**k) for k in (-20, -16, -12, -8, -5, -3)]+[(x, m(x)) for x in ('0.01', '0.025', '0.035', '0.04', '0.045', '0.05', '0.055', '0.059', '0.07')]:
    lo, lp = [], []
    for s in (0, m('0.8'), m('1.9'), m('3.1'), m('4.4'), m('5.5')):
        for th in (m('0.1'), m('1.3'), m('2.2'), m('3.3'), m('4.6'), m('5.7')):
            y = [r*mp.cos(th), r*mp.sin(th)]; lo.append(geom(s, y, PL != 'none')); 
            if r <= 3*eps: lp.append(geom(s, y, False))
    v = min(lo); bad += v <= 0; print(f'{lab:>10}   least source {mp.nstr(v, 6):>14}   times r {mp.nstr(v*r, 5):>12}   {mp.nstr(min(lp), 5) if lp else "":>14}', flush=True)
print('rings where the source is not above nothing:', bad)
