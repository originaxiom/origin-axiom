"""The hostile reader's check of the draft's section 1 (the run's own motion of its places) and of the side look.

Route for the motion: count the states by (what T does to them, their charge) at a point of whole charges with sum 0, by adding one place at a time.
Whole numbers throughout; no prime and no lemma on coefficients. The third and the first power sums of the charges, each with its hand, are then exact.
For levels where they come out 0 at the points tried, the reason is the order of vanishing: (N - 1)/4 places at least with 1 and with -1.
Standard library only. No data."""
import random
from collections import defaultdict
from math import gcd

def rings(N, r):
    seen, out = set(), []
    for j in range(N):
        if j not in seen:
            c = [j]; seen.add(j); k = j * r % N
            while k != j: c.append(k); seen.add(k); k = k * r % N
            out.append(len(c))
    return sorted(out)

def sums(N, root, xs):
    """root e stands for an N-th root of the sign: T = exp(2 pi i c / 4N) times the motion"""
    k = (N - 1) // 4; M = 4 * N
    c = (2 * N * (k % 2) + 4 * root) % M
    ex = [(b + c) % M for b in [0] * (k + 1) + [N] * k + [2 * N] * k + [3 * N] * k]
    assert sum(ex) % M == 0
    tab = {(0, 0, 0): 1}
    for e, x in zip(ex, xs):
        new = defaultdict(int)
        for (z, par, q), n in tab.items(): new[(z, par, q)] += n; new[((z + e) % M, 1 - par, q + x)] += n
        tab = new
    P = {m: sum(n * (1 if z == 0 else -1) * q ** m for (z, par, q), n in tab.items() if par == 0 and z in (0, 2 * N)) for m in (0, 1, 3)}
    order = next(d for d in range(1, M + 1) if all(d * e % M == 0 for e in ex))
    return P, order, sum(n for (z, par, q), n in tab.items() if par == 0 and z in (0, 2 * N)) > 1

R = random.Random(5)
print('1. The motion j -> r j on the places of the own level N, times an N-th root of its sign; charges at two points of whole numbers, none of them 0 (all N roots up to 17, then the real one)')
for N in (5, 13, 17, 25, 29, 37, 65):
    r = next(r for r in range(2, N) if (r * r + 1) % N == 0); k = (N - 1) // 4
    assert rings(N, r) == [1] + [4] * k
    good = []; orders = set(); empty = []
    for e in (range(N) if N <= 17 else (0,)):
        fine = True; charged = False
        for _ in range(2):
            x = [R.randrange(1, 4) for _ in range(N - 1)]
            x.append(-sum(x)); P, o, st = sums(N, e, x); charged = st
            if P[1] or P[3]: fine = False; break
        if fine and charged: good.append(e); orders.add(o); hands = P[0]
        if not charged: empty.append(e)
    print('   N = %2d: rings 1 and %2d of four; roots that stand: %s; roots with which nothing charged has a hand: %d of %d%s' % (N, k, good or 'none', len(empty), N if N <= 17 else 1, '; T has order %s; hands counted together: %d' % (sorted(orders), hands) if good else ''))
print('   T has order four wherever it stands. With no axis T T has to be 1, so it closes on no history without an axis; it asks for an axis of even order.')

print('2. The side look. H is the run on the two records, t its trace, no axis.')
def mat(w):
    m = ((1, 0), (0, 1))
    for c in w:
        g = ((1, 1), (0, 1)) if c == 'L' else ((1, 1), (1, 0)); m = tuple(tuple(sum(m[i][k] * g[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
    return m
ok = True
for w in ('F', 'LF', 'LLF', 'FFF', 'LFFF', 'LFLFF', 'FFFFF', 'LFFLFFFFF'):
    m = mat(w); t = m[0][0] + m[1][1]; d = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    h2 = mat(w + w); h1 = abs((h2[0][0] - 1) * (h2[1][1] - 1) - h2[0][1] * h2[1][0])
    ok &= d == -1 and h1 == t * t
print('   first homology of the two-sided space N has t t members, so it is finite: %s' % ok)
print('   T keeps no form on N but the constant and turns the sense over: its Lefschetz number is 1 - 0 + 0 - (-1) = 2, the two special points.')
print('   N x circle: Euler number 0. Four special places: (0 - 4)/2 + 4 x 2 = 6 = 2 + the second Betti number, which is 4.')
sq = [v for v in __import__('itertools').product((-1, 0, 1), repeat=4) if sum(x * x for x in v) == 2]
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
A2 = [(a, b) for a in sq for b in sq if dot(a, b) == -1]
print('   over four plain axes: %d vectors of square -2; an SU(3) with a vector of square -2 beside it: %s; four of them that do not cross: %s' % (len(sq), any(dot(a, c) == 0 == dot(b, c) for a, b in A2 for c in sq), any(dot(a, b) == dot(a, c) == dot(a, d) == dot(b, c) == dot(b, d) == dot(c, d) == 0 for a in sq[:1] for b in sq for c in sq for d in sq)))
