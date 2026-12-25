"""K11. (1) How many couplings without derivatives there are, if the place i and the direction l of a wave a_il are turned together, and if each may be turned by itself: a count by characters,
exact. (2) With the volume, the least that the middle strength can be beside the greatest, over every value v of the scalar, real and complex, on each shape: a search from many starts, floating point.
A and B are read from K10's table. No data."""
import csv, pathlib, sys
import numpy as np
from fractions import Fraction
from scipy.optimize import minimize
# (1) characters of the group of turns as lists of weights; the number of invariants is (how often 0) - (how often 1)
def times(p, q):
    r = {}
    for a, x in p.items():
        for b, y in q.items(): r[a + b] = r.get(a + b, 0) + x*y
    return r
inv = lambda p: p.get(0, 0) - p.get(1, 0)
V = {-1: 1, 0: 1, 1: 1}; one = {0: 1}; VV = times(V, V); S = dict(VV)                    # S: symmetric a = l0 + l2, that is VV without l1
for k in V: S[k] -= 1
def power(p, n):
    r = one
    for _ in range(n): r = times(r, p)
    return r
together = (inv(power(VV, 3)), inv(power(S, 3)), inv(power(VV, 2)), inv(power(S, 2))); apart = (inv(power(V, 3))**2, inv(power(V, 2))**2)
# (2)
S3 = np.sqrt(3)
def tensor(A, B, delta):
    """T with C(v, a, b) = v_k T_kab for N = y0^3/(3 S3) - y0 r^2/(2 S3) + A cos(3t - delta) + B cos t"""
    C, Z = A*np.cos(delta), A*np.sin(delta); c = [C + B, 3*Z, -3*C + B, -Z]; T = np.zeros((3, 3, 3)); T[0] = np.diag([2/S3, -1/S3, -1/S3])
    for k in (1, 2): T[k][0, k] = T[k][k, 0] = -1/S3
    T[1][1, 1] = 6*c[0]; T[1][1, 2] = T[1][2, 1] = 2*c[1]; T[1][2, 2] = 2*c[2]; T[2][1, 1] = 2*c[1]; T[2][1, 2] = T[2][2, 1] = 2*c[2]; T[2][2, 2] = 6*c[3]; return T
def sizes(T, v): return np.linalg.svd(np.tensordot(v, T, 1), compute_uv=False)
def least(T, cplx, n, R):
    f = lambda p: (lambda s: s[1]/s[0])(sizes(T, p[:3] + 1j*p[3:] if cplx else p)); best = (9, None)
    for _ in range(n):
        r = minimize(f, R.normal(size=6 if cplx else 3), method='Nelder-Mead', options=dict(maxiter=4000, xatol=1e-9, fatol=1e-12)); best = min(best, (r.fun, tuple(r.x)), key=lambda t: t[0])
    p = np.array(best[1]); s = sizes(T, p[:3] + 1j*p[3:] if cplx else p); return best[0], s/s[0]
rows = [('three ticks', 1/(3*np.sqrt(6)), 0., 0.)]; seen = set()
for r in csv.DictReader(open(pathlib.Path(__file__).resolve().parent.parent/'K10/first/coupling_table.tsv'), delimiter='\t'):
    a, b = float(r['A']), float(r['B']); ang = 0. if r['angle (0 or 3.14: a mirror)'] == '-' else float(r['angle (0 or 3.14: a mirror)']); ang = np.pi if ang == 3.14 else ang
    if r['history'] == 'LFLLFFFF': continue                                             # the reverse of LLFLFFFF, one shape with it
    rows.append((r['history'], a, b, ang))
if __name__ == '__main__':
    print('degree three: turned together %d on any a, %d on symmetric a; each by itself %d' % (together[0], together[1], apart[0]))
    print('degree two:   turned together %d on any a, %d on symmetric a; each by itself %d' % (together[2], together[3], apart[1]))
    R = np.random.default_rng(5); ok = apart == (1, 1) and together == (15, 5, 3, 2)
    print('the middle strength beside the greatest, the least over every value of the scalar (the three strengths there, the greatest as 1)')
    for name, a, b, d in rows:
        T = tensor(a, b, -d); x, sx = least(T, False, 25, R); y, sy = least(T, True, 40, R)
        print('  %-12s real %.3f (1 : %.3f : %.3f)   complex %.3f (1 : %.3f : %.3f)' % (name, x, sx[1], sx[2], y, sy[1], sy[2])); ok &= y > .01
        if name == 'three ticks': ok &= abs(x - .5) < 1e-3 and abs(y - .5) < 1e-3
    print('DECISIVE: one coupling and one norm if place and direction are told apart, five and two if not; half on three ticks; on every shape bounded away from 0: %s' % ('yes' if ok else 'NO')); sys.exit(0 if ok else 1)
