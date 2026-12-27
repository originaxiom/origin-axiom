"""The long relation, cut in two: what plain SU(5) has and what is ours. Random numbers only; no measured number.
Squares of masses: M = [[K, b], [b*, c]] for d, L = [[K, g b], [g b*, c']] for e (rho taken into L); the third place is the heavy u-kind.
Claim 1: with r_i = prod_j (l_j - m_i) / prod_(j not i) (m_j - m_i) and t_i the shares, r_i / t_i lies on a straight line in m_i.
Claim 2: masses far apart: t1 (l1 - m2)(l2 - m2) + t2 (l1 - m1)(l2 - m1) = 0; so l1 - m1 and l2 - m2 have one sign."""
import numpy as np
rng = np.random.default_rng(20261227)
def draw(spread):
    k = np.sort(10 ** (-spread * rng.uniform(.3, 1, 2))); b = rng.normal(size=2) * np.sqrt(k) * 10 ** rng.uniform(-.7, .3, 2); c = 1.; g = 10 ** rng.uniform(-.5, .5); c2 = 10 ** rng.uniform(-.3, .3)
    f = lambda b, c: np.array([[k[0], 0, b[0]], [0, k[1], b[1]], [b[0], b[1], c]]); return f(b, c), f(g * b, c2)
def things(M, L):
    m, V = np.linalg.eigh(M); return m, V[2] ** 2, np.linalg.eigvalsh(L)
def line(m, t, l):
    r = np.array([np.prod(l - m[i]) / np.prod(np.delete(m, i) - m[i]) for i in range(3)]) / t
    return abs(np.linalg.det(np.c_[np.ones(3), m, r])) / (np.abs(r).max() * m.max() * 1.)
def far(m, t, l):
    a, b = t[0] * (l[0] - m[1]) * (l[1] - m[1]), t[1] * (l[0] - m[0]) * (l[1] - m[0]); return abs(a + b) / (abs(a) + abs(b))
bad = 0; w = []; one = n = 0; off = []; ctl = []
for sp in (1, 2, 3, 5):
    for _ in range(3000):
        x = things(*draw(sp))
        if x[0][0] <= 0 or x[2][0] <= 0: continue
        w.append(line(*x)); y = (x[0], x[1], x[2] * rng.uniform(.7, 1.3, 3)); ctl.append(line(*y))
        if sp == 5: off.append(far(*x)); n += 1; one += (x[2][0] - x[0][0]) * (x[2][1] - x[0][1]) > 0
print('claim 1: tables %d, worst %.1e; masses moved by up to a third (control): middle %.1e' % (len(w), max(w), np.median(ctl)))
print('claim 2, far apart: tables %d, middle off by %.1e, nine in ten below %.1e; both above or both below: %d of %d' % (n, np.median(off), np.quantile(off, .9), one, n))
