"""If the amounts may change: every arrangement of three kinds on rings of up to 12 places, the cost of like keeping away from like for each, and a pull for each kind.  Which amounts stand, for which pulls?   python3 they_lock.py"""
import itertools
from fractions import Fraction as F
import numpy as np
RULES = {'1/d^2': lambda d: d**-2.0, '1/d^4': lambda d: d**-4.0, 'e^-d': lambda d: np.exp(-d)}
def table(f, top=12):
    """the least cost for each place, for each set of amounts"""
    out = {}
    for n in range(1, top + 1):
        N = 3**(n - 1); A = np.empty((N, n), np.int8); A[:, 0] = 0; x = np.arange(N, dtype=np.int64)
        for i in range(1, n): A[:, i] = x % 3; x //= 3
        cost = np.full(N, n*float(sum(f(np.float64(k*n)) for k in range(1, 60))))
        for d in range(1, n): cost += float(sum(f(np.float64(d + k*n)) for k in range(60)))*(A == np.roll(A, -d, axis=1)).sum(axis=1)
        cost /= n; m = np.stack([(A == c).sum(axis=1) for c in range(3)], axis=1); key = m @ np.array([1, 32, 1024]); o = np.lexsort((cost, key)); first = np.concatenate([[True], key[o][1:] != key[o][:-1]])
        for a, e in zip(m[o][first], cost[o][first]): p = tuple(sorted((F(int(v), n) for v in a), reverse=True)); out[p] = min(out.get(p, 9e9), float(e))
    return out
def patches(t, half, n=360):
    """a square of pulls (what they have in common changes nothing): the part of it that each set of amounts holds, of all that has three kinds"""
    P = sorted({q for p in t for q in itertools.permutations(p)}); E = np.array([t[tuple(sorted(p, reverse=True))] for p in P]); X = np.array([[float(x) for x in p] for p in P]); g = np.linspace(-half, half, n); out = {}
    for y in g:
        h = np.stack([g/2**.5 + y/6**.5, -g/2**.5 + y/6**.5, np.full(n, -2*y/6**.5)], 1)
        for k in np.argmin(E[None, :] - h @ X.T, axis=1): p = tuple(sorted(P[k], reverse=True)); out[p] = out.get(p, 0) + 1
    out = {p: v for p, v in out.items() if min(p) > 0}; s = sum(out.values()); return {p: v/s for p, v in out.items()}
def name(p): L = int(np.lcm.reduce([x.denominator for x in p])); return ':'.join(str(int(x*L)) for x in p)
def main():
    for rule, half in (('1/d^2', 2.7), ('1/d^4', 1.8), ('e^-d', 0.97)):
        t = table(RULES[rule]); S = sorted(patches(t, half).items(), key=lambda s: -s[1]); d = [(name(p), v) for p, v in S if len(set(p)) == 3]
        print('keeping away as %-6s: with no pull they go to %s ; with pulls, the largest patches: %s ; with no two alike: %s' % (rule, name(min(t, key=t.get)), ', '.join('%s %.0f%%' % (name(p), 100*v) for p, v in S[:4]), ', '.join('%s %.0f%%' % (n, 100*v) for n, v in d[:3])))
if __name__ == '__main__': main()
