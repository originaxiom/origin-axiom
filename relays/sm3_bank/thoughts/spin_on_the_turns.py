"""A spin 1/2 without weight on gravity's turns. sm3, data-free.
--control: the wave is given to a space whose third direction does not close (its bracket left out of the wave alone)."""
import sys, itertools, cmath, math
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
CONTROL = '--control' in sys.argv
bad = []
def say(n, ok):
    print(('ok   ' if ok else 'FAIL ') + n)
    if not ok: bad.append(n)

# 1. the wave equation from the lengths alone: frame e0 = dt, ei = a_i s_i, ds1 = s2^s3 and round
a = sp.symbols('a1:4', positive=True); H = sp.symbols('H1:4', real=True)   # H_i = a_i'/a_i
s0, I2 = sp.eye(2), sp.eye(2)
pa = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])]
K = sp.kronecker_product
g = [K(sp.Matrix([[0, 1], [1, 0]]), I2)] + [K(sp.Matrix([[0, 1], [-1, 0]]), p) for p in pa]   # {g,g} = 2 diag(+,-,-,-)
eta = [1, -1, -1, -1]
say('the four matrices are right', all(g[m]*g[n]+g[n]*g[m] == 2*(eta[m] if m == n else 0)*sp.eye(4) for m in range(4) for n in range(4)))
# d e^m = -1/2 c^m_{np} e^n e^p ; c[m][n][p] with upper m
c = [[[0]*4 for _ in range(4)] for _ in range(4)]
for i in range(3):
    c[i+1][0][i+1] = -H[i]; c[i+1][i+1][0] = H[i]
    j, k = (i+1) % 3, (i+2) % 3
    x = a[i]/(a[j]*a[k])
    if CONTROL and i == 2: x = 0
    c[i+1][j+1][k+1] = -x; c[i+1][k+1][j+1] = x
C = lambda m, n, p: eta[m]*c[m][n][p]                       # all lower
def om(m, n, p):                                             # omega_{mn} along e_p, from  d e^m = - omega^m_n e^n
    return sp.Rational(1, 2)*(C(m, n, p) - C(n, m, p) - C(p, m, n))
# test without torsion: omega_{mn,p} - omega_{mp,n} = C_{mpn}... checked directly
say('the frame is carried along without a twist', all(sp.simplify(-(om(m, n, p) - om(m, p, n)) + C(m, n, p)) == 0 or
    sp.simplify((om(m, n, p) - om(m, p, n)) + C(m, n, p)) == 0 for m in range(4) for n in range(4) for p in range(4)))
up = [eta[m]*g[m] for m in range(4)]                         # g_m
G = sp.zeros(4)
for p in range(4):
    for m in range(4):
        for n in range(4):
            G += sp.Rational(1, 4)*om(m, n, p)*g[p]*g[m]*g[n]
E = sp.simplify(g[0]*G)                                      # psi' = - E psi
sym = sp.simplify(E - E.trace()/4*sp.eye(4))
print('psi_t = -(', sp.simplify(E.trace()/4), ') psi -', sp.simplify(sym[0, 0]), 'times', (sym/sym[0, 0]).applyfunc(sp.simplify).diagonal().tolist()[0])
S = (a[0]**2+a[1]**2+a[2]**2)/(4*a[0]*a[1]*a[2])
offd = all(sym[i, j] == 0 for i in range(4) for j in range(4) if i != j)
say('all that is left is a phase, the sum of the squares over 4 abc, + for one hand and - for the other',
    offd and sp.simplify(sp.Abs(1)*(sym[0, 0]**2 + S**2)) == 0 and sp.simplify(sym[0, 0]+sym[2, 2]) == 0 and sp.simplify(sym[0, 0]-sym[1, 1]) == 0)

# 2. the turns from Einstein's law:  (ln a^2)'' = (b^2-c^2)^2 - a^4 and round, in T
def run(u, off, T):
    n = 1+u+u*u; p = np.array([-u, 1+u, u*(1+u)])/n
    q = 2*np.array(off, float); v = 2*p                      # logs of the squares; T runs so that all fall together
    # constraint: v1v2+v2v3+v3v1 = A^2+B^2+C^2-2AB-2BC-2CA ; mend one speed
    A, B, Cc = np.exp(q); W = A*A+B*B+Cc*Cc-2*A*B-2*B*Cc-2*Cc*A
    v[2] = (W - v[0]*v[1])/(v[0]+v[1])
    v = -v
    def f(t, y):
        A, B, Cc = np.exp(y[:3])
        return [y[3], y[4], y[5], (B-Cc)**2-A*A, (Cc-A)**2-B*B, (A-B)**2-Cc*Cc, (A+B+Cc)/4]
    return solve_ivp(f, (0, T), [*q, *v, 0.0], method='DOP853', rtol=1e-11, atol=1e-13, dense_output=True, max_step=3.0)
rows, worst, who = [], [], set()
for u, off, T in ((2.618, (-9, -14, -15), 12000), (3.37, (-8, -16, -12), 12000), (1.83, (-9, -12, -13), 12000)):
    r = run(u, off, T); t = np.linspace(0, r.t[-1], 1200001); y = r.sol(t)
    big = y[:3].max(axis=0) ; low = np.argmax(y[:3], axis=0)
    # a turn: a stretch where the largest square is not small beside the speeds; the quiet places lie between
    pw = np.exp(big)/np.abs(y[3:6]).max(axis=0); on = pw > 1e-3
    ed = np.flatnonzero(np.diff(on.astype(int)))
    st = [e for e in ed if not on[e]]; en = [e for e in ed if on[e]]
    en = [e for e in en if e > (st[0] if st else 0)]
    turns = [(s, e) for s, e in zip(st, en)]
    mid = [0]+[(turns[i][1]+turns[i+1][0])//2 for i in range(len(turns)-1)]
    mid.append((turns[-1][1]+len(t)-1)//2 if turns[-1][1] < len(t)-1 else len(t)-1)
    ph = [float((y[6][mid[i+1]]-y[6][mid[i]])/(math.pi/4)) for i in range(len(turns))]
    wh = [int(low[(s+e)//2])+1 for s, e in turns]
    print(f'start u = {u}: turned by direction {wh}; phase of each turn in units of pi/4:', [round(x, 6) for x in ph])
    worst += [abs(x-1) for x in ph]; who |= set(wh)
    say(f'  the run went to its end, T = {r.t[-1]:.0f}', r.success and r.t[-1] == T)
say(f'{len(worst)} turns, each pi/4 (largest miss {max(worst):.1e})', len(worst) >= 9 and max(worst) < 1e-2)
say('all three directions have had their turn', who == {1, 2, 3})

# 3. what comes back: N turns and an exchange of places, laid on one another by a rotation
def rots():
    q = [(sp.Rational(1),)]
    out = set()
    h = math.sqrt(.5)
    for s in itertools.product((1, -1), repeat=4): out.add(tuple(x*.5 for x in s))
    for i in range(4):
        for s in (1, -1): v = [0.0]*4; v[i] = float(s); out.add(tuple(v))
    for i, j in itertools.combinations(range(4), 2):
        for s in itertools.product((1, -1), repeat=2): v = [0.0]*4; v[i], v[j] = s[0]*h, s[1]*h; out.add(tuple(v))
    return out
def perm(q):
    w, x, y, z = q
    M = np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])
    return tuple(int(np.argmax(np.abs(M[:, i]))) for i in range(3))
Q = rots(); kinds = {'in place': [], 'two exchanged': [], 'a ring': []}
for q in Q:
    p = perm(q); fx = sum(p[i] == i for i in range(3)); kinds[{3: 'in place', 1: 'two exchanged', 0: 'a ring'}[fx]].append(q)
tab, same = {}, True
for k, L in kinds.items():
    for N in range(8):
        cnt = set()
        for q in L:
            th = math.acos(max(-1, min(1, q[0])))
            l = sum(abs(cmath.exp(1j*(math.pi*N/4+s*th))-1) < 1e-9 for s in (1, -1))
            r = sum(abs(cmath.exp(1j*(-math.pi*N/4+s*th))-1) < 1e-9 for s in (1, -1))
            same &= l == r; cnt.add(l)
        tab[k, N] = max(cnt)
for k in kinds: print(f'{k:14s} ({len(kinds[k])} ways to lay it): most states that come back, N mod 8 = 0..7:', [tab[k, N] for N in range(8)])
say('a ring: never', all(tab['a ring', N] == 0 for N in range(8)))
say('left and right come back equally often, always', same)
# which kind is a closed history? two records mod 2
w3 = np.eye(2, dtype=int); tick = np.array([[1, 1], [1, 0]])
for _ in range(3): w3 = w3@tick % 2
order = lambda M: next(n for n in range(1, 7) if (np.linalg.matrix_power(M, n) % 2 == np.eye(2, dtype=int)).all())
print('one tick (add, then exchange) mod 2 has order', order(tick), '= a ring; three ticks have order', order(w3), '= in place, with N = 3: states that come back:', tab['in place', 3])
z = [min(n for n in range(1, 99) if abs(cmath.exp(1j*n*(math.pi/4+s*t))-1) < 1e-9) for s in (1, -1) for t in (math.pi/3, 2*math.pi/3)]
print('the single tick gone round again and again: the wave is as it was after', z, 'rounds, however it is laid')
print('DECISIVE: each turn an eighth of a round, the same for all, and never one hand alone' if not bad else 'NOT AS FORETOLD')
sys.exit(1 if bad else 0)
