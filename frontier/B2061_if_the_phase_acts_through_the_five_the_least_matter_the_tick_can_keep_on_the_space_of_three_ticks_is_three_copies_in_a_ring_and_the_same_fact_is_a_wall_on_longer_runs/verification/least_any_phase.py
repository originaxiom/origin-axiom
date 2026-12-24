"""The same question with any phase of the circle, acting by hypercharge: T = exp(2 pi i phi 6Y). Contents are constant on cells; a point inside each cell is enough, and the walls (isolated phases) are taken too. Exact fractions.
A copy the tick keeps has the same phase t on the other three starts and 3t on the tick's own run. Consistent: the five net numbers equal (the only solutions of the anomaly conditions with these charges are checked below)."""
import itertools, collections
from fractions import Fraction as Q
Y = (1, -4, 2, 6, -3); MULT = (6, 3, 3, 1, 2)                     # 6Y of Q, u, d, e, L (left-handed), and how many states
h = lambda t: 0 if t % 1 in (0, Q(1, 2)) else 1 if t % 1 < Q(1, 2) else -1
g = lambda phi: tuple(h(phi * y) for y in Y)
def anomaly(n):                                                   # n: net numbers of Q, u, d, e, L.  SU(3)^3; SU(3)^2 Y; SU(2)^2 Y; Y^3; gravity Y
    q, u, d, e, l = n; return (2*q - u - d, 2*q*1 + u*(-4) + d*2, 3*q*1 + l*(-3), sum(m*x*y**3 for m, x, y in zip(MULT, n, Y)), sum(m*x*y for m, x, y in zip(MULT, n, Y)))
sols = [n for n in itertools.product(range(-3, 4), repeat=5) if not any(anomaly(n))]; print('net numbers from -3 to 3 free of anomalies:', sorted(set(sols)))
# cells of t for g(t) and g(3t): breaks at multiples of 1/(2*3*|y|); one point inside each and each break itself
br = sorted({Q(k, 6 * abs(y)) for y in Y for k in range(6 * abs(y))}); pts = br + [(a + b) / 2 for a, b in zip(br, br[1:] + [Q(1)])]
one = {t: (g(t), g(3 * t)) for t in pts}; val = collections.defaultdict(list)
for t, v in one.items():
    for s in (1, -1): val[tuple(tuple(s * x for x in w) for w in v)].append((t, s))
add = lambda a, b: tuple(tuple(x + y for x, y in zip(u, w)) for u, w in zip(a, b)); ok = lambda v: not any(anomaly(v[0])) and not any(anomaly(v[1])) and any(v[1])
keys = list(val); print('cells and walls: %d phases, %d different contents' % (len(pts), len(keys)))
print('one copy kept by the tick:', [(str(t), s) for v in keys if ok(v) for t, s in val[v]][:6])
two = [(a, b) for a, b in itertools.combinations_with_replacement(keys, 2) if ok(add(a, b))]; print('two copies kept by the tick, each by itself:', len(two))
for a, b in two[:12]: print('   phases', [str(t) + ('' if s == 1 else ' (sign)') for t, s in val[a]][:3], [str(t) + ('' if s == 1 else ' (sign)') for t, s in val[b]][:3], ' on the other starts', add(a, b)[0], ' on its own run', add(a, b)[1])
# three copies: a ring, whose content on the tick's own run is three times one copy's, so the net number there is three or nothing; or three that are each kept
import itertools as it
three = 0; which = collections.Counter(); inv = {v: 1 for v in keys}
neg = lambda v: tuple(tuple(-x for x in w) for w in v)
for a, b in it.combinations_with_replacement(keys, 2):
    s = add(a, b)
    for n in range(-3, 4):                                       # the third must bring the sum to (m,m,m,m,m) on the other starts and (n,...,n) on its own run
        if n == 0: continue
        for m in range(-3, 4):
            c = tuple(tuple(k - x for x in w) for k, w in zip((m, n), s))
            if c in inv: three += 1; which[(m, n)] += 1
print('three copies each kept by itself:', three, dict(which))
ring = 0; g1 = sorted({(a, b) for a in range(5) for b in range(5)})
print('a ring of three at phi = 1/5 along an axis: other starts', add((g(Q(1, 5)), g(Q(1, 5))), (g(Q(-1, 5)), g(0 * Q(1))))[0], '+', g(Q(1, 5)), '; its own run', tuple(3 * x for x in g(Q(1, 5))))
