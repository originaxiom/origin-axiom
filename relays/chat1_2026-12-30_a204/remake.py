"""A204, the cold reader's main points made again by own means. Claimed by the reader:
 R1 between two turns the room's number falls to about 1 (where the two longest are alike it is (1-z/x)^2 < 1), and the
    scalar curvature is positive there and all the way to the even room, so that no level has crossed;
 R2 the level of the waves alike everywhere is never nothing: (a^2+b^2+c^2)/(4abc);
 R3 for a moving room the full number has a further term with the speeds, of the other sign between the turns, larger
    than the room's own; at the turns the room's own is larger. Checked against the curvature product itself;
 R4 forward, the empty closed room does not end even: it turns back and falls in."""
import sympy as sp, numpy as np
from itertools import permutations
from scipy.integrate import solve_ivp
x, z = sp.symbols('x z', positive=True)
def schur(x, y, z): return (x*(x-y)*(x-z)+y*(y-z)*(y-x)+z*(z-x)*(z-y))/(x*y*z)
print('R1 number where the two longest are alike:', sp.factor(schur(x, x, z)))
def Rs(x, y, z): return (2*(x*y+y*z+z*x)-x*x-y*y-z*z)/(2*x*y*z)
print('   scalar curvature there:', sp.factor(Rs(x, x, z)), ' (positive for z < 4x)')
# general exact: 4-dim connection on the slices, frame e0 = dt, e_i = a_i(t) s_i
t = sp.symbols('t'); A = [sp.Function(f'a{i}')(t) for i in range(3)]
eta = [-1, 1, 1, 1]
K = [A[i]/(A[(i+1) % 3]*A[(i+2) % 3]) for i in range(3)]
h = [sp.diff(A[i], t)/A[i] for i in range(3)]
def c3(i, j, k): return sp.LeviCivita(i, j, k)
# w^i_j = sum_k G[i][j][k] s_k  (coefficients on the frame s_k, no dt part)
om = [(K[1]+K[2]-K[0])/2, (K[2]+K[0]-K[1])/2, (K[0]+K[1]-K[2])/2]
def build(sgn):
    M = [sp.zeros(4) for _ in range(3)]
    for k in range(3):
        for i in range(3):
            for j in range(3):
                M[k][i+1, j+1] = sgn*c3(i, j, k)*om[k]*A[k]
        M[k][0, k+1] = sp.diff(A[k], t); M[k][k+1, 0] = sp.diff(A[k], t)
    return M
def torsion(M):                 # d e^i + w^i_j e^j on s_p s_q
    out = []
    for i in range(3):
        for p in range(3):
            for q in range(p+1, 3):
                out.append(sp.simplify(A[i]*c3(i, p, q)+M[p][i+1, q+1]*A[q]-M[q][i+1, p+1]*A[p]))
    return out
for sgn in (1, -1):
    M = build(sgn)
    if all(v == 0 for v in torsion(M)): break
print('   first structure equation holds:', all(v == 0 for v in torsion(M)))
def tr(X): return X.trace()
def cs(M):
    f = sum(tr(M[k]*M[k]) for k in range(3))               # d s_k = s_p s_q
    g = sum(c3(*p)*tr(M[p[0]]*M[p[1]]*M[p[2]]) for p in permutations(range(3)))
    return sp.simplify(f+sp.Rational(2, 3)*g)
full = cs(M)
M3 = [m.copy() for m in M]
for m in M3:
    for i in range(4): m[0, i] = 0; m[i, 0] = 0
own = cs(M3); speed = sp.simplify(full-own)
# curvature: F = dw + w w ; dt s_k part = dM_k/dt ; s_p s_q part = M_k + [M_p, M_q]
prod = 0
for k in range(3):
    p, q = (k+1) % 3, (k+2) % 3
    prod += 2*tr(sp.diff(M[k], t)*(M[k]+M[p]*M[q]-M[q]*M[p]))
print('R3 d/dt(full number) = the curvature product:', sp.simplify(sp.diff(full, t)-prod) == 0)
v = [sp.diff(A[i], t) for i in range(3)]
print('   own part + 1 + Schur =', sp.simplify(own/2+0+1+schur(*[a**2 for a in A])) if sp.simplify(own/2+1+schur(*[a**2 for a in A])) == 0 else sp.simplify(own+1+schur(*[a**2 for a in A])))
print('   speed term:', sp.factor(speed))
a_, v_ = sp.symbols('a1:4', positive=True), sp.symbols('v1:4', real=True)
def num(e):
    for i in range(3): e = e.subs(sp.diff(A[i], t), v_[i])
    for i in range(3): e = e.subs(A[i], a_[i])
    return sp.lambdify((a_, v_), e, 'numpy')
fo, fs = num(own), num(speed)
# Einstein, empty closed room, logs of the lengths, d tau = dt/(abc)
def rhs(T, y):
    X = np.exp(2*y[:3]); return np.concatenate([y[3:], [((X[1]-X[2])**2-X[0]**2)/2, ((X[2]-X[0])**2-X[1]**2)/2, ((X[0]-X[1])**2-X[2]**2)/2]])
def start(u, lam=1.0, pos=(-6., -8., -11.)):
    den = 1+u+u*u; p = np.array([u/den, -(1+u)/den, -u*(1+u)/den])*lam   # toward the beginning
    y = np.array(pos); X = np.exp(2*y)
    pot = (X@X-2*(X[0]*X[1]+X[1]*X[2]+X[2]*X[0]))/4
    # p1p2+p2p3+p3p1 = pot : mend the third speed
    p[2] = (pot-p[0]*p[1])/(p[0]+p[1]); return np.concatenate([y, p])
u = (1+5**.5)/2; y0 = start(u)
s = solve_ivp(rhs, (0, 700), y0, method='DOP853', rtol=1e-12, atol=1e-12, max_step=0.05)
Y = s.y; al = Y[:3]
def lognum(al):                     # log of Schur/(xyz), safely
    srt = np.sort(2*al, axis=0)[::-1]; m = srt-srt[0]; X = np.exp(m)
    return np.log(np.maximum(schur_num(X), 1e-300))-m[1]-m[2]
def schur_num(X): return X[0]*(X[0]-X[1])*(X[0]-X[2])+X[1]*(X[1]-X[2])*(X[1]-X[0])+X[2]*(X[2]-X[0])*(X[2]-X[1])
L = lognum(al); lead = np.argmax(al, axis=0)
pk = [i for i in range(1, len(L)-1) if L[i] > L[i-1] and L[i] >= L[i+1] and L[i] > 2]
ch = [i for i in range(1, len(lead)) if lead[i] != lead[i-1]]
print('R1 toward the beginning, log of the number at its peaks:', [round(float(L[i]), 1) for i in pk])
print('   the number where the longest length changes:', [round(float(np.exp(L[i])), 3) for i in ch])
def terms(i):
    a = np.exp(al[:, i]); vv = a*Y[3:, i]/np.prod(a); return float(fo(a, vv)), float(fs(a, vv))
print('   at the peaks (own part, speed term):', ['%.2e %.2e' % terms(i) for i in pk[:3]])
print('   where the longest changes          :', ['%.2e %.2e' % terms(i) for i in ch[:3]])
# forward
yf = np.concatenate([y0[:3], -y0[3:]])
ev = lambda T, y: y[:3].min()+300
ev.terminal = True
f = solve_ivp(rhs, (0, 5000), yf, method='DOP853', rtol=1e-11, atol=1e-11, max_step=1.0, events=ev)
vol = f.y[:3].sum(axis=0); i = int(np.argmax(vol)); Lf = lognum(f.y[:3])
print('R4 forward: volume largest inside the run:', 0 < i < len(vol)-1, '; log of the number there and at the end:', round(float(Lf[i]), 2), round(float(Lf[-1]), 1), '; least on the way after the start', round(float(np.exp(Lf[5:].min())), 3))
a, b, c = sp.symbols('a b c', positive=True)
print('R2 published constant level with a=b=1: d/2+1/d; general a/(bc)+b/(ca)+c/(ab) =', sp.factor(a/(b*c)+b/(c*a)+c/(a*b)), '; at (1,1,d):', sp.expand((a/(b*c)+b/(c*a)+c/(a*b)).subs({a: 1, b: 1})/2))
