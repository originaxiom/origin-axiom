"""M94's proof, checked by main with its own few lines. t in the closed alcove, S(t) = roots beta with 0 < beta(t) < 1/2 modulo 1.
sum over S of beta(t)^3 - beta(t)/4 = sum of beta(t) (beta(t)^2 - 1/4): each term is negative, since beta(t) is in (0, 1/2) or, for a negative root, in (-1, -1/2).
Both sums would have to vanish on the whole Cartan algebra, t included. Exact fractions; and the four kinds of T outside the identity's component."""
import itertools, random
from fractions import Fraction as Q
random.seed(94)
def cartan(kind, n):
    e = lambda i, s=1, m=None: [s if k == i else 0 for k in range(m or n)]
    add = lambda u, v: [a + b for a, b in zip(u, v)]
    if kind == 'A': return [add(e(i, 1, n + 1), e(i + 1, -1, n + 1)) for i in range(n)]
    base = [add(e(i), e(i + 1, -1)) for i in range(n - 1)]
    if kind == 'B': return base + [e(n - 1)]
    if kind == 'C': return base + [e(n - 1, 2)]
    if kind == 'D': return base + [add(e(n - 2), e(n - 1))]
    if kind == 'G': return [[1, -1, 0], [-2, 1, 1]]
    if kind == 'F': return [[0, 1, -1, 0], [0, 0, 1, -1], [0, 0, 0, 1], [Q(1, 2), Q(-1, 2), Q(-1, 2), Q(-1, 2)]]
    E8 = [[Q(1, 2), Q(-1, 2), Q(-1, 2), Q(-1, 2), Q(-1, 2), Q(-1, 2), Q(-1, 2), Q(1, 2)], [1, 1, 0, 0, 0, 0, 0, 0]] + [[-1 if k == i else 1 if k == i + 1 else 0 for k in range(8)] for i in range(6)]
    return E8[:n]
def positive(simple):
    dot = lambda u, v: sum(Q(a) * b for a, b in zip(u, v)); r = len(simple); A = [[2 * dot(simple[i], simple[j]) / dot(simple[j], simple[j]) for j in range(r)] for i in range(r)]
    seen = {tuple(int(i == j) for j in range(r)) for i in range(r)}; todo = list(seen)
    while todo:                                                   # reflect in the simple roots, in coordinates over the simple roots
        c = todo.pop()
        for j in range(r):
            k = sum(c[i] * A[i][j] for i in range(r)); d = tuple(int(c[i] - (k if i == j else 0)) for i in range(r))
            if min(d) >= 0 and d not in seen: seen.add(d); todo.append(d)
    return sorted(seen)
groups = [('A', n) for n in range(1, 13)] + [('B', n) for n in range(2, 13)] + [('C', n) for n in range(3, 13)] + [('D', n) for n in range(4, 13)] + [('G', 2), ('F', 4), ('E', 6), ('E', 7), ('E', 8)]
tried = nonempty = 0; worst = -1
for kind, n in groups:
    P = positive(cartan(kind, n)); top = max(P, key=sum); r = len(top)
    assert len(P) == {'A': n * (n + 1) // 2, 'B': n * n, 'C': n * n, 'D': n * (n - 1), 'G': 6, 'F': 24, 'E': {6: 36, 7: 63, 8: 120}[n] if kind == 'E' else 0}[kind], (kind, n, len(P))
    for _ in range(60):
        w = [random.randint(0, 9) * random.randint(0, 1) for _ in range(r + 1)]; s = sum(w)
        if not s: continue
        t = [Q(w[i], s * top[i]) for i in range(r)]                # a point of the closed alcove, faces included: the highest root is at most 1
        v = [sum(c * x for c, x in zip(b, t)) for b in P]; assert all(0 <= x <= 1 for x in v)
        S = [x if x < Q(1, 2) else -x for x in v if x not in (0, Q(1, 2), 1)]; tried += 1
        if S:
            f = sum(x ** 3 - x / 4 for x in S); assert f < 0 and all(x * (x * x - Q(1, 4)) < 0 for x in S); nonempty += 1; worst = max(worst, f)
print('identity component: %d groups to rank 12, %d points of the alcove, %d with matter; the sum is negative at each; nearest to 0: %.2e' % (len(groups), tried, nonempty, float(worst)))
# triality on D4: G2's geometry on the fixed plane. Long roots stand once, a short one stands for an orbit of three with net hand eps(3x): signs -1, 0, +1 on six directions.
# exact in Q(sqrt3): long l_k at 30 + 60k degrees, length sqrt3; short s_k at 60k degrees, length 1. Coordinates (x, y sqrt3) kept as rationals: long (3/2, 1/2), (0, 1), (-3/2, 1/2); short (1, 0), (1/2, 1/2), (-1/2, 1/2), second entry times sqrt3
V = [(Q(3, 2), Q(1, 2)), (Q(0), Q(1)), (Q(-3, 2), Q(1, 2)), (Q(1), Q(0)), (Q(1, 2), Q(1, 2)), (Q(-1, 2), Q(1, 2))]
bad = 0
for s in itertools.product((-1, 0, 1), repeat=6):
    if any(s) and all(sum(k * a ** i * b ** (d - i) for k, (a, b) in zip(s, V)) == 0 for d in (1, 3) for i in range(d + 1)): bad += 1
print('triality: of 728 patterns of signs, %d have both sums 0' % bad)
eps = lambda x: 0 if x % 1 in (0, Q(1, 2)) else 1 if x % 1 < Q(1, 2) else -1
assert all(sum(eps(Q(k, 997) + Q(j, 3)) for j in range(3)) == eps(3 * Q(k, 997)) for k in range(997)) and all(eps(Q(k, 997)) + eps(Q(k, 997) + Q(1, 2)) == 0 for k in range(997))
print('an orbit of three has net hand eps(3x), an orbit of two none: checked at 997 angles')
