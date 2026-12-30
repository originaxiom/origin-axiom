"""A205, the cold reader's main points made again, and one step further. Claims:
 R1 a room with a constant cost of empty space can grow for ever and freeze uneven; then a start with nothing crossed
    can end with levels crossed: 'whatever the history' needs the room to turn back;
 R2 even in a room that turns back, seen from an inner start with none crossed, an instant with levels crossed follows;
 R3 the speed term of A204 is, up to a factor, the sum of (h_i-h_j)^2 (a_i^2+a_j^2-a_k^2), with no fixed sign;
 R4 a force field alike everywhere, heard by a doublet, makes a level of the EVEN room pass nothing;
 N  the step further: wherever the SIZE stands still (greatest or smallest) no level has crossed; so with nothing there at
    such an instant, whatever comes before or after is of one hand only, in both directions of time, for ever."""
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
a = sp.symbols('a1:4', positive=True); h = sp.symbols('h1:4', real=True); v = [a[i]*h[i] for i in range(3)]
A0, A1, A2 = a; v0, v1, v2 = v
speed = 2*(A0**3*v1*v2-A0**2*A1*v0*v2-A0**2*A2*v0*v1-A0*A1**2*v1*v2+A0*A1*A2*(v0**2+v1**2+v2**2)-A0*A2**2*v1*v2
           + A1**3*v0*v2-A1**2*A2*v0*v1-A1*A2**2*v0*v2+A2**3*v0*v1)/(A0*A1*A2)
g = sum((h[i]-h[j])**2*(a[i]**2+a[j]**2-a[3-i-j]**2) for i, j in ((0, 1), (0, 2), (1, 2)))
print('R3 A204\'s speed term less that sum:', sp.simplify(speed-g))
s = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])]
f = sp.symbols('f'); M = sp.Rational(3, 2)*sp.eye(4)+f*sum((sp.kronecker_product(q, q) for q in s), sp.zeros(4))
print('R4 levels of the constant waves in the even room with the field f:', M.eigenvals())
rng = np.random.default_rng(77)
JS = {}
def spin(n):
    j = n/2; m = j-np.arange(n+1); up = np.diag(np.sqrt(np.maximum(j*(j+1)-m[1:]*(m[1:]+1), 0)), 1).astype(complex)
    return [(up+up.conj().T)/2, (up-up.conj().T)/2j, np.diag(m).astype(complex)]
P = [np.array(q.tolist(), complex) for q in s]
def count(L, nmax=26):
    L = np.asarray(L, float); L = L/L.max(); t = 0; w = (L[1]*L[2], L[2]*L[0], L[0]*L[1])
    for n in range(nmax):
        J = JS.setdefault(n, spin(n)); H = (L@L)*np.eye(2*(n+1))+4*sum(w[i]*np.kron(J[i], P[i]) for i in range(3))
        t += (n+1)*(n-int((np.linalg.eigvalsh(H) < 0).sum()))
    return t
def tri(y): q = np.sort(np.exp((y[:3]-y[:3].max())/2)); return q[2] <= q[0]+q[1]
# logs y, d tau = dt/(abc); a constant cost lam: 8 pi G rho = lam, p = -rho
def rhs(T, y, lam):
    X = np.exp(2*y[:3]); s_ = lam*np.exp(2*y[:3].sum())
    return np.concatenate([y[3:], [((X[1]-X[2])**2-X[0]**2)/2+s_, ((X[2]-X[0])**2-X[1]**2)/2+s_, ((X[0]-X[1])**2-X[2]**2)/2+s_]])
def con(y, lam):
    X = np.exp(2*y[:3]); p = y[3:]; t = [p[0]*p[1], p[1]*p[2], p[2]*p[0], -(X@X)/4, (X[0]*X[1]+X[1]*X[2]+X[2]*X[0])/2, -lam*np.exp(2*y[:3].sum())]
    return sum(t), abs(sum(t))/max(map(abs, t))
def still(lam, spread):             # an instant when the size stands still: sum of speeds nothing, law kept
    while True:
        y = np.zeros(6); y[:3] = rng.normal(0, spread, 3)+rng.uniform(-1, 1); d = rng.normal(0, 1, 3); d -= d.mean()
        y[3:] = 0; k = con(y, lam)[0]; q = (d[0]*d[1]+d[1]*d[2]+d[2]*d[0])          # q < 0
        if k > 0: y[3:] = d*np.sqrt(k/-q); return y
        # k <= 0: no such instant with this shape and size
big = lambda T, y, lam: max(abs(y[:3]).max()-12, 0)-1e-9
big.terminal = True
def run(y, lam, back=False, T=60.):
    z = y.copy(); z[3:] *= -1 if back else 1
    return solve_ivp(rhs, (0, T), z, args=(lam,), method='DOP853', rtol=1e-11, atol=1e-11, events=big, dense_output=True)
tot = bad0 = badsgn = frozen = left = grew = fell = 0; worst = 0; ex = []
for _ in range(240):
    lam = float(rng.choice([0., .05, .3, 1.])); y = still(lam, .6); tot += 1
    bad0 += count(np.exp(y[:3])) != 0
    for back in (False, True):
        r = run(y, lam, back); S = [count(np.exp(r.sol(x)[:3]), 14) for x in np.linspace(0, r.t[-1], 12)]
        badsgn += min(S) < 0; worst = max(worst, con(r.y[:, -1], lam)[1]); e = r.y[:, -1]
        if e[3:].sum() > 0 and lam > 0 and e[:3].min() > 5:
            grew += 1; c = count(np.exp(e[:3])); left += c > 0
            if c > 0 and len(ex) < 4: ex.append((np.round(np.exp(e[:3]-e[:3].min()), 2).tolist(), c))
        else: fell += 1
print(f'N  instants when the size stands still: {tot}; with a level crossed there: {bad0}; ways out of them, both directions: {2*tot}; '
      f'with a count of the other sign anywhere: {badsgn}; law kept to {worst:.0e} of its largest term')
print(f'   ways that grew for ever {grew}, with levels crossed in the frozen shape {left}; ways that fell in {fell}; examples {ex}')
# R1: starts on the way of a frozen room with none crossed, and R2 inner starts
n1 = n2 = tot1 = tot2 = 0
for _ in range(120):
    y = still(.3, .6); r = run(y, .3); e = r.y[:, -1]
    if e[3:].sum() > 0 and e[:3].min() > 5: tot1 += 1; n1 += count(np.exp(e[:3])) > 0
    y = still(0., .6); r = run(y, 0., True); S = [count(np.exp(r.sol(x)[:3]), 14) for x in np.linspace(0, r.t[-1], 200)]
    tot2 += 1; k = [i for i in range(1, 200) if S[i] == 0 and max(S[:i]) > 0]; n2 += bool(k)
print(f'R1 rooms with a cost, from their standstill (none crossed) to rest: {tot1}, crossed at rest: {n1}')
print(f'R2 empty rooms: {tot2}, with an inner instant of none beyond one with some (seen at 200 instants): {n2}')
