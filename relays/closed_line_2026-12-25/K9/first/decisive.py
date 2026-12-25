"""K9, first computation. Does the number of matter's parts have to be the history's own level? Standard library; whole numbers and residues; no data.

N things, matter the even half of their exterior algebra, SU(N) gauged, D further dimensions, T a field along a closed odd history with
eigenvalues t_i of finite order 2n on the things and product 1. For z of order dividing 2n the hand (1 at z = 1, -1 at z = -1, 0 else) is
(1/n) x the sum of z^m over odd m below 2n. So with sum x_i = 0

    A(x) = sum over states of hand x e^charge = (1/2n) sum_{m odd} [ prod_i (1 + t_i^m e^(x_i)) + prod_i (1 - t_i^m e^(x_i)) ].

No local anomaly in D: the parts of A of degree D/2 + 1, D/2 - 1, ... vanish. The parts are evaluated at random points modulo two primes that are 1
modulo 2n: a value that is not 0 proves that the form is not 0; that a form is 0 is proved by hand in RESULT.md (orders of vanishing) and only tested here."""
import itertools, random, sys
from math import gcd
def isprime(p):
    if p < 2 or p % 2 == 0: return p == 2
    d, s = p - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if p == a: return True
        x = pow(a, d, p)
        if x in (1, p - 1): continue
        for _ in range(s - 1):
            x = x * x % p
            if x == p - 1: break
        else: return False
    return True
def primes_for(order, count=2, start=10**9):
    p = start - start % order + 1; out = []
    while len(out) < count:
        if isprime(p): out.append(p)
        p += order
    return out
def root(order, p):
    qs = {q for q in range(2, order + 1) if order % q == 0 and isprime(q)}
    g = 2
    while True:
        w = pow(g, (p - 1) // order, p)
        if all(pow(w, order // q, p) != 1 for q in qs): return w
        g += 1
def form(exps, order, top, p, w, x):
    """parts of degree 0..top of A at the point x modulo p; t_i = w^exps[i], w of the given even order = 2n"""
    n = order // 2; N = len(exps); inv = [1] * (top + 1)
    for j in range(1, top + 1): inv[j] = inv[j - 1] * pow(j, -1, p) % p
    ex = [[pow(x[i], j, p) * inv[j] % p for j in range(top + 1)] for i in range(N)]; tot = [0] * (top + 1)
    for m in range(1, order, 2):
        for s in (1, -1):
            q = [1] + [0] * top
            for i in range(N):
                c = s * pow(w, exps[i] * m % order, p); f = [c * e % p for e in ex[i]]; f[0] = (f[0] + 1) % p
                q = [sum(q[a] * f[d - a] for a in range(d + 1)) % p for d in range(top + 1)]
            tot = [(a + b) % p for a, b in zip(tot, q)]
    k = pow(2 * n, -1, p); return [a * k % p for a in tot]
def setup(order, points=2, seed=7):
    R = random.Random(seed); out = []
    for p in primes_for(order):
        out.append((p, root(order, p), R))
    return out
def vanishes(exps, order, D, S, points=2):
    top = D // 2 + 1; N = len(exps)
    for p, w, R in S:
        for _ in range(points):
            x = [R.randrange(1, p) for _ in range(N - 1)]; x.append(-sum(x) % p)
            v = form(exps, order, top, p, w, x)
            if any(v[d] for d in range(top, -1, -2)): return False
    return True
def charged_hand(exps, order):
    """does some state that is neither empty nor full have z = 1 or -1? (pairs suffice to look at first, then all even subsets by sums)"""
    N = len(exps); half = order // 2; reach = {(0, 0): 1}
    for e in exps:
        new = dict(reach)
        for (k, s), c in reach.items(): new[(k + 1, (s + e) % order)] = new.get((k + 1, (s + e) % order), 0) + c
        reach = new
    return any(0 < k < N and k % 2 == 0 and s in (0, half) for (k, s) in reach)
def stands(exps, order, D, S): return charged_hand(exps, order) and vanishes(exps, order, D, S)
def odd_part(n):
    while n % 2 == 0: n //= 2
    return n
if __name__ == '__main__':
    fine = True
    # --- K9.2, no field
    S = setup(2); rows = {N: [D for D in range(2, 2 * N + 7, 2) if stands([0] * N, 2, D, S)] for N in range(1, 17)}
    print('DECISIVE: no field along the history, N things, the D (up to 2 N + 6) in which matter stands:')
    for N, r in rows.items(): print('   N = %2d: %s' % (N, r or 'none'))
    one = [N for N, r in rows.items() if len(r) == 1]; print('DECISIVE: exactly one D for N = %s, and it is %s' % (one, [rows[N] for N in one])); fine &= one == [5] and rows[5] == [4]
    fine &= all(rows[N] == [D for D in range(4, 2 * N - 5, 4)] for N in range(3, 17, 2)) and all(rows[N] == list(range(4, 2 * N + 7, 4)) for N in range(4, 17, 2))
    # --- K9.2, sign fields in four dimensions
    f = {N: [k for k in range(0, N + 1, 2) if stands([1] * k + [0] * (N - k), 2, 4, S)] for N in range(1, 17)}
    print('DECISIVE: four dimensions, no axis, T with k minus signs: the k that stand:')
    for N, r in f.items(): print('   N = %2d: %s' % (N, r or 'none'))
    one = [N for N, r in f.items() if len(r) == 1]; print('DECISIVE: exactly one field for N = %s, and it has %s minus signs' % (one, [f[N] for N in one])); fine &= one == [5] and f[5] == [0]
    fine &= all(f[N] == [k for k in range(0, N - 4, 2)] for N in range(5, 17, 2))
    # --- K9.1, the run's own motion on its own places
    levels = sorted({odd_part(t * t + 4) for t in range(1, 400)} - {1}); print('own levels of runs, the first: %s' % levels[:14])
    print('DECISIVE: the run\'s own motion j -> r j on the N places of its own level, four dimensions, over all N-th roots that make its determinant 1:')
    res = {}
    for N in [n for n in levels if n <= 41]:
        r = next(r for r in range(2, N) if (r * r + 1) % N == 0)
        cyc = (N - 1) // 4; order = 4 * N; sign = cyc % 2                  # det of the permutation is (-1)^cyc; c^N = that sign
        base = [0] * (cyc + 1) + [N] * cyc + [2 * N] * cyc + [3 * N] * cyc    # numbers 1, i, -1, -i as powers of a 4N-th root
        seen = [0] * N; lens = []
        for j in range(N):
            if not seen[j]:
                k, l = j, 0
                while not seen[k]: seen[k] = 1; k = k * r % N; l += 1
                lens.append(l)
        assert sorted(lens) == [1] + [4] * cyc
        S4 = setup(order); good = []
        for e in range(N if N <= 17 else 1):                                 # c = (-1)^sign times an N-th root of 1
            c = (2 * N * sign + 4 * e) % order; ex = [(b + c) % order for b in base]; assert sum(ex) % order == 0
            if stands(ex, order, 4, S4 if e == 0 else S4[:1]): good.append(e)
        res[N] = good; print('   N = %2d: cycles 1 and %d of length 4; roots that stand: %s%s' % (N, cyc, good or 'none', '' if N <= 17 else ' (only the real one tried)'), flush=True)
    fine &= not res[5] and not res[13] and all(0 in res[N] for N in res if N >= 17)
    print('DECISIVE: it cannot stand at N = %s, and stands at N = %s' % ([N for N in res if not res[N]], [N for N in res if res[N]]))
    # --- K9.3, the nine
    nine = {'LLFLLFLLF': 36, 'FFFFFFFFF': 76, 'LLFFLFLFF': 44, 'LFFLFFFFF': 60, 'FFFFLLLFLLL': 68, 'FFLLFLFLFLL': 92, 'FFFFLFLFLFL': 140, 'FFFLFLLLFLL': 84, 'FFFLLFLLLFL': 84}
    ok = []
    for run, t in nine.items():
        a = ((1, 0), (0, 1))
        for c in run: g = ((1, 1), (0, 1)) if c == 'L' else ((1, 1), (1, 0)); a = tuple(tuple(sum(a[i][k] * g[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
        assert a[0][0] + a[1][1] == t
        std = [k for k in (0, 2, 4) if stands([1] * k + [0] * (5 - k), 2, 4, setup(2))]; ok.append(std == [0] and t != 0)       # closed with no axis T T = 1; one wave because t is not 0 (B2071)
    print('DECISIVE: matter of five things on the nine rigid spaces, own levels %s: no field stands and nothing else, on %d of 9' % ([odd_part(t * t + 4) for t in nine.values()], sum(ok))); fine &= all(ok)
    print('DECISIVE: all as stated: %s' % ('yes' if fine else 'NO')); sys.exit(0 if fine else 1)
