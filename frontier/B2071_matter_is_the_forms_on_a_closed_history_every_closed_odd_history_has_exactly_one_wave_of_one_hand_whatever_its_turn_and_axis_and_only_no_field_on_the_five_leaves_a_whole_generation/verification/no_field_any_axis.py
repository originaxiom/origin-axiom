"""Matter as the forms on the closed space of an odd run, times the even half of the exterior algebra of the five. A field T of SU(5) along the run, T^(2n) = 1. Which T leave it free of anomalies? Exact. No data.
A flat coefficient on which T acts by the number z counts 1 hand if z = 1, -1 if z = -1, and none otherwise, for every order n of the axis (the Euler number with coefficients).
Part one: every field that closes, n to 7. Part two: all n at once, since only which z_i and z_i z_j are 1 or -1 matters: each z is 1, -1, i, -i, or lies in one of three unrelated classes as c, 1/c, -c, -1/c. (With anything charged standing there are at most four classes, one of them a single z, for which i does.)"""
import itertools, random
from fractions import Fraction as Q
P = random.Random(1); PTS = [[P.randrange(-9, 10) for _ in range(4)] for _ in range(60)]; PTS = [p + [-sum(p)] for p in PTS]           # sixty points decide a linear and a cubic form in four variables
def balanced(V): w = lambda v, p: sum(p[i] for i in v) if len(v) == 2 else -p[v[0]]; return all(sum(h*w(v, p) for h, v in V) == 0 and sum(h*w(v, p)**3 for h, v in V) == 0 for p in PTS)
def content(one, two): V = [(two(i, j), (i, j)) for i, j in itertools.combinations(range(5), 2)] + [(one(i), (i,)) for i in range(5)]; return [(h, v) for h, v in V if h]
hand = lambda a: 1 if a % 1 == 0 else -1 if a % 1 == Q(1, 2) else 0
def by_axis(n):
    m = 2*n; total = whole = empty = 0; odd = []
    for t in itertools.combinations_with_replacement(range(m), 5):
        if sum(t) % m: continue
        total += 1; a = [Q(k, m) for k in t]; V = content(lambda i: hand(-a[i]), lambda i, j: hand(a[i] + a[j]))
        if not V: empty += 1
        elif balanced(V): whole += 1; odd.append((t, sum(h for h, v in V)))
    return total, whole, empty, odd
def rel(a, b):
    (c, s, e), (d, r, f) = a, b
    return 0 if c != d else s*r if c == 'r' else (-s*r if e == f else s*r) if c == 'q' else (s*r if e == -f else 0)
if __name__ == '__main__':
    for n in range(1, 8): total, whole, empty, odd = by_axis(n); print('axis of order %d: %3d fields close; with something charged standing and no anomaly: %d %s; with nothing charged standing: %d' % (n, total, whole, ['no field, %d hands' % h if not any(t) else (t, h) for t, h in odd], empty))
    LAB = [('r', 1, 0), ('r', -1, 0), ('q', 1, 1), ('q', -1, 1)] + [(c, s, e) for c in range(3) for s in (1, -1) for e in (1, -1)]; n = stand = 0; which = []
    for t in itertools.combinations_with_replacement(LAB, 5):
        n += 1; V = content(lambda i: t[i][1] if t[i][0] == 'r' else 0, lambda i, j: rel(t[i], t[j]))
        if V and balanced(V): stand += 1; which.append(set(t))
    print('every order at once: %d types; with something charged standing and no anomaly: %d, and there T is 1 on the whole five: %s' % (n, stand, which == [{('r', 1, 0)}]))
