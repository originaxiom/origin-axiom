"""Groups of changes: of the changes that leave the law and the measure standing, take any list that holds SU(N) and, with any two of them, what they give one after the other.  Which can stand as matter in four further dimensions, and does one of them contain all the others?
The turn leaves the letters as they are here.  Letters' changes: a letter goes to k others, no divergence, one piece of SU(N) for each k = 0 .. N-1.  Places' changes: k letters on a direction of the history, a space of directions for each k; two of them give nothing.
Which piece leads to which is found on the algebra itself, modulo a prime.   python3 greatest_group.py"""
import itertools, random
from fractions import Fraction as F
import numpy as np
P = 2**31 - 1
bits = lambda m: bin(m).count('1')
def mul(a, b, N): return (0, 0) if a & b else (a | b, -1 if sum(bits(a >> (i + 1)) for i in range(N) if b >> i & 1) & 1 else 1)
def act(D, f, N):
    out = {}
    for (m, a), x in D.items():
        for n, y in f.items():
            if n >> a & 1:
                r, t = mul(m, n ^ (1 << a), N)
                if t: out[r] = (out.get(r, 0) + (-1 if bits(n & ((1 << a) - 1)) & 1 else 1)*t*x*y) % P
    return {k: v for k, v in out.items() if v}
def br(D, E, N):
    p = lambda X: (bits(next(iter(X))[0]) + 1) % 2; s = -1 if p(D) and p(E) else 1; out = {}
    for A, B, c in ((D, E, 1), (E, D, -s)):
        for a in range(N):
            for m, x in act(A, {m: x for (m, b), x in B.items() if b == a}, N).items(): out[(m, a)] = (out.get((m, a), 0) + c*x) % P
    return any(out.values())
def leads(N, rng):
    """does a letters' piece k do something to a letters' piece l, and to j letters on a direction?"""
    one = lambda k: (lambda s: {(sum(1 << i for i in s[:k]), s[k]): rng.randrange(1, P)})(rng.sample(range(N), k + 1))        # the letter that goes is not among those it goes to
    LL = {(k, l): any(br(one(k), one(l), N) for _ in range(200)) for k in range(N) for l in range(N)}
    LP = {(k, j): any(act(one(k), {sum(1 << i for i in rng.sample(range(N), j)): 1}, N) for _ in range(200)) for k in range(N) for j in range(N + 1)}
    return LL, LP
def cubes(N, rng):
    while True:
        x = [F(rng.randrange(-9, 10)) for _ in range(N - 1)]; x.append(-sum(x)); unit = sum(t**3 for t in x)
        if unit: break
    ch = lambda k: [sum((x[i] for i in s), F(0)) for s in itertools.combinations(range(N), k)]; lam = lambda k: sum(c**3 for c in ch(k))
    return ([int(-(sum((c - t)**3 for c in ch(k) for t in x) - (lam(k - 1) if k else 0))/unit) for k in range(N)], [int(lam(k)/unit) for k in range(N + 1)])
def run(N, dirs=3, seed=5):
    rng = random.Random(seed); LL, LP = leads(N, rng); letters, places = cubes(N, rng); n = np.array(list(itertools.product(range(dirs + 1), repeat=N + 1)), dtype=np.int64); groups = 0; sound = []
    for sub in itertools.product((0, 1), repeat=N):
        if not sub[1] or any(sub[k] and sub[l] and LL[k, l] and 0 <= k + l - 1 < N and not sub[k + l - 1] for k in range(N) for l in range(N)): continue
        ok = np.ones(len(n), bool)
        for k in range(N):
            if sub[k]:
                for j in range(N + 1):
                    if LP[k, j] and 0 <= j + k - 1 <= N: ok &= n[:, j] <= n[:, j + k - 1]
        groups += int(ok.sum()); m = n[ok]; a = sum(letters[k] for k in range(0, N, 2) if sub[k]) + sum(places[j]*m[:, j] for j in range(0, N + 1, 2)); m = m[a == 0]
        if len(m): sound.append(np.hstack([np.tile(sub, (len(m), 1)), m]))
    S = np.vstack(sound); top = S.max(axis=0); greatest = bool((S == top).all(axis=1).any()); odd = int(S[:, :N:2].any(axis=1).sum())
    print('%d letters: cubes of the letters\' odd pieces %s, of the places\' %s; kinds of groups %d, without an anomaly %d, of these with an odd change of a letter %d; one contains all the others: %s%s' % (N, letters[::2], places[::2], groups, len(S), odd, greatest, '' if not greatest else ', letters to %s and places to %s on so many directions' % ([k for k in range(N) if top[k]], dict(enumerate(int(t) for t in top[N:])))))
    return groups, len(S), odd, greatest
if __name__ == '__main__':
    for N in (3, 4, 5, 6): run(N)
