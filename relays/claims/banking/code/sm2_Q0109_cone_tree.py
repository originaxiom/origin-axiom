"""sm2 (fam1-v1-unset-05): recomputation of Q0109 from the card's definitions alone.
Run: python3 relays/claims/banking/code/sm2_Q0109_cone_tree.py [--control] (from the repository root; numpy, sympy).
The slopes are the distinct "alpha" of B1785's exponents.json (main 88a1e947, SHA-256 checked), read from the tree.
Exit 0 when B1 to B4 hold, B5 holds with the readings pooled, and the S~ reading alone fails B5 on exactly line 0 (my finding).
Control: T_(m+1) in place of T_m (B1), V + 1 in place of V (B2), p's weight +1/8 (B3), every exponent 1/2 (B4, B5)."""
import sys, json, hashlib, math
from fractions import Fraction as F
import numpy as np
import sympy as sp

CTRL = '--control' in sys.argv
ok = {}

# ---------- B1: cone point spectrum of T_m ----------
x, y, z = sp.symbols('x y z')
def U(n, t):
    if n == -2: return sp.Integer(-1)
    if n == -1: return sp.Integer(0)
    return sp.chebyshevu(n, t)
def T(m):
    return sp.Matrix([y, U(m-1, y)*z - U(m-2, y)*x, U(m, y)*z - U(m-1, y)*x])
Iinv = x**2 + y**2 + z**2 - 2*x*y*z - 1
b1 = True; spec = {}
for m in range(1, 9):
    Tm = T(m + 1 if CTRL else m)
    pres = sp.expand(Iinv.subs({x: Tm[0], y: Tm[1], z: Tm[2]}, simultaneous=True) - Iinv) == 0
    fixed = list(Tm.subs({x: 1, y: 1, z: 1})) == [1, 1, 1]
    J = Tm.jacobian([x, y, z]).subs({x: 1, y: 1, z: 1})
    lam = (m + math.sqrt(m*m + 4)) / 2
    ys = sorted(round(math.log(abs(complex(mu))) / math.log(lam), 9) for mu in J.eigenvals(multiple=True))
    spec[m] = (pres, fixed, ys)
    b1 &= pres and fixed and ys == [-2.0, 0.0, 2.0]
print('DECISIVE: B1 cone point (1,1,1), m = 1..8: (I preserved, fixed, y = ln|mu|/ln lambda_m):', spec)
ok['B1'] = b1

# ---------- B2: T_1 six-cycle ----------
def T1(v): return np.array([v[1], v[2], 2*v[1]*v[2] - v[0]])
def J1(v): return np.array([[0, 1, 0], [0, 0, 1], [-1, 2*v[2], 2*v[1]]], dtype=float)
def cycle(V):
    c = math.sqrt(1 + V + (1 if CTRL else 0))
    p0 = np.array([0., 0., c]); p = p0.copy(); Jt = np.eye(3)
    for _ in range(6):
        Jt = J1(p) @ Jt; p = T1(p)
    ev = np.linalg.eigvals(Jt)
    return np.allclose(p, p0), min(abs(ev - 1)), max(abs(ev))
phi = (1 + math.sqrt(5)) / 2
c0 = cycle(0.0)
grid = [cycle(v)[2] for v in np.linspace(0, 10, 201)]
incr = all(b > a for a, b in zip(grid, grid[1:]))
closed_all = all(cycle(v)[0] for v in np.linspace(0, 10, 21))
b2 = c0[0] and closed_all and c0[1] < 1e-9 and abs(c0[2] - phi**6) < 1e-9 and incr
print('DECISIVE: B2 T_1 orbit of (0,0,sqrt(1+V)) closes in 6 steps: %s; |mu - 1| min at V=0: %.3g; multiplier at V=0: %.12f vs phi^6 = %.12f; strictly increasing on 201 points of [0,10]: %s (end value %.6g)'
      % (c0[0] and closed_all, c0[1], c0[2], phi**6, incr, grid[-1]))
ok['B2'] = b2

# ---------- B3: tropical exponents ----------
# B1785's exponents.json, pinned by the card at main 88a1e947 (SHA-256 541552c89269f6bc), read from the working tree
# (the same blob is on this branch) and checked by its hash; without it nothing can be computed, and the script exits 1
try:
    raw = open('frontier/B1785_the_slope_sets_the_exponents/verification/exponents.json', 'rb').read()
except OSError:
    raw = b''
if not hashlib.sha256(raw).hexdigest().startswith('541552c89269f6bc'):
    print('CANNOT COMPUTE: B1785 exponents.json with SHA-256 541552c89269f6bc not found in the working tree'); sys.exit(1)
alphas = sorted({F(e['alpha']) for e in json.loads(raw)})
assert len(alphas) == 41
I2 = sp.I
qi = sp.Matrix([[I2, 0], [0, -I2]]); qj = sp.Matrix([[0, 1], [-1, 0]]); qk = sp.Matrix([[0, I2], [I2, 0]])
assert qi*qj == qk and qi*qi == -sp.eye(2)
B = [qj, qi, qk]; eps = qj
s_, p_, r_ = sp.symbols('s p r')
m = sp.symbols('m00 m01 m10 m11'); Mm = [[m[0], m[1]], [m[2], m[3]]]
def Ymat(reading):
    S = sp.Matrix([[s_, p_], [r_, -s_]]) if reading == 'S' else sp.Matrix([[s_, r_], [p_, -s_]])
    Y = sp.zeros(3, 3)
    for a in range(3):
        for b in range(3):
            K = B[a].T * eps * S * B[b]
            Y[a, b] = sp.expand(sum(K[i, j]*Mm[i][j] for i in range(2) for j in range(2)))
    return Y
gens = [s_, p_, r_] + list(m)
def exps(poly):
    P = sp.Poly(sp.expand(poly), *gens)
    return [mon for mon, c in P.terms() if c != 0]
polys = {}
for rd in ('S', 'St'):
    Y = Ymat(rd)
    ent = [exps(Y[a, b]) for a in range(3) for b in range(3)]
    mins = []
    for r1 in [(0, 1), (0, 2), (1, 2)]:
        for c1 in [(0, 1), (0, 2), (1, 2)]:
            mins.append(exps(Y.extract(list(r1), list(c1)).det()))
    polys[rd] = (ent, mins, exps(Y.det()))
def nn(t): t = t % 1; return min(t, 1 - t)
Q = {'Q': 1, 'u': -4, 'd': 2, 'L': -3, 'e': 6}
SECT = [('up', 'Q', 'u'), ('down', 'Q', 'd'), ('lep', 'L', 'e')]
wsp = [F(1, 8), F(1, 8) if CTRL else F(-1, 8), F(3, 8)]
def wt(monlist, w):
    vals = [sum(e*wi for e, wi in zip(mon, w)) for mon in monlist]
    return min(vals) if vals else None
res = {}; bad = []
for al in alphas:
    for sec, L, R in SECT:
        aL, aR = Q[L]*al, Q[R]*al
        M = [nn(aL + F(i, 2))**2 + nn(aR + F(j, 2))**2 - F(1, 8) for i in (0, 1) for j in (0, 1)]
        w = wsp + M
        for rd in ('S', 'St'):
            ent, mins, det = polys[rd]
            e1 = min(v for v in (wt(t, w) for t in ent) if v is not None)
            e12 = min(v for v in (wt(t, w) for t in mins) if v is not None)
            e123 = wt(det, w)
            e2 = e12 - 2*e1; e3 = e123 - e12 - e1
            cf = F(1, 2) - (nn(2*aL) + nn(2*aR)) / 2
            res[(al, sec, rd)] = (e2, e3)
            if e2 != cf: bad.append((str(al), sec, rd, str(e2), str(cf)))
print('DECISIVE: B3 m2/m3 exponent e12 - 2 e1 against 1/2 - (||2 q_L a|| + ||2 q_R a||)/2 on 41 slopes x 3 sectors x 2 readings = %d cases: %d off%s'
      % (len(res), len(bad), (', first: %s' % (bad[:3],)) if bad else ''))
ok['B3'] = not bad

# ---------- B4, B5 ----------
if CTRL:
    res = {k: (F(1, 2), F(1, 2)) for k in res}
def gcdF(vals):
    n = 0; d = 1
    for v in vals: d = d * v.denominator // math.gcd(d, v.denominator)
    for v in vals: n = math.gcd(n, int(v * d))
    return F(n, d)
def odd_multiples(vals):
    g = gcdF(vals); return all((v / g).denominator == 1 and int(v / g) % 2 == 1 for v in vals), g
s2 = sorted({v[0] for v in res.values() if v[0] > 0})
s23 = sorted({u for v in res.values() for u in v if u > 0})
om2, g2 = odd_multiples(s2); om23, g23 = odd_multiples(s23)
print('DECISIVE: B4 positive exponents over the 41 lines: m2/m3 %s (gcd %s, all odd multiples: %s); with m1/m3 %s (gcd %s, all odd multiples: %s)'
      % ([str(v) for v in s2], g2, om2, [str(v) for v in s23], g23, om23))
ok['B4'] = not om2 and not om23
eq_pool = []; eq_rd = []
for al in alphas:
    pool = {u for (a, sec, rd), v in res.items() if a == al for u in v if u > 0}
    if len(pool) == 1: eq_pool.append(str(al))
    for rd in ('S', 'St'):
        pr = {u for (a, sec, r2), v in res.items() if a == al and r2 == rd for u in v if u > 0}
        if len(pr) == 1: eq_rd.append((str(al), rd))
print('DECISIVE: B5 lines whose positive m2/m3 and m1/m3 exponents (3 sectors, both readings) are all equal: %s; same within one reading: %s'
      % (eq_pool, eq_rd))
ok['B5_pooled'] = not eq_pool
# finding: within reading S~ alone, line alpha = 0 has every positive exponent 1/2 (e2 = e3 = 1/2 in all three sectors)
ok['B5_per_reading_finding'] = eq_rd == [('0', 'St')]
print('   e3 values (information): %s' % sorted({str(v[1]) for v in res.values()}))
print('RESULT:', ', '.join('%s %s' % (k, 'holds' if v else 'fails') for k, v in ok.items()))
if ok.get('B5_per_reading_finding'): print('FINDING: B5 holds only with the readings S and S~ pooled; in S~ alone the line alpha = 0 lies in one direction\'s spectrum (all positive exponents 1/2)')
sys.exit(0 if all(ok.values()) else 1)
