"""B2095 after its hostile readings.  For a turn that is one of the force's own moves (m even), in how many numbers of further dimensions has nothing an anomaly, if matter is
  A the odd changes of places (the page);  B the even half of the products of letters;  C all odd changes, the letters' own as well (no divergence).
And what if a hand is asked: dimensions in which everything of the one hand stands with the other hand as well do not count (where four does not divide D an opposite has the same hand).
Fold: the same count for one direction folded instead of a history's three.   python3 what_is_matter.py"""
import itertools, random
from one_number import charges
from fractions import Fraction as F
subs = lambda N: [s for k in range(N + 1) for s in itertools.combinations(range(N), k)]
def matter(N, m, what, directions=3):
    """[(letters put in, letter taken away or None, hand, how often)]; letters below m are turned"""
    sg = lambda s: (-1)**sum(i < m for i in s); out = []
    for s in subs(N):
        k = len(s)
        if what == 'B':
            if k % 2 == 0 and sg(s) == 1: out.append((s, None, 1, 1))                        # a thing on the constant; the volume, taken over, carries the odd ones of the other hand
            if k % 2 == 0 and sg(s) == -1: out.append((s, None, -1, 1))
            continue
        if k % 2 == 0 and sg(s) == 1: out.append((s, None, 1, directions))
        if k % 2 == 1 and sg(s) == -1: out.append((s, None, -1, directions))
        if what == 'C':
            for a in range(N):
                t = sg(s)*sg((a,))
                if k % 2 == 0 and t == 1: out.append((s, a, -1, 1))                          # on the constant, an even form: the other hand
                if k % 2 == 1 and t == -1: out.append((s, a, 1, 1))                          # on the volume
    if what == 'C':                                                                           # take the divergence off: a letter to k letters less k - 1 letters
        for s in subs(N):
            k = len(s) + 1
            if k > N: continue
            if k % 2 == 0 and sg(s) == 1: out.append((s, None, -1, -1))
            if k % 2 == 1 and sg(s) == -1: out.append((s, None, 1, -1))
    return out
def dims(N, m, what, most, xs, hand=False, directions=3):
    M = matter(N, m, what, directions); r = []
    for D in range(2, most + 1, 2):
        ok = True
        for x in xs:
            q = [(sum(x[i] for i in s) - (x[a] if a is not None else 0), h*n) for s, a, h, n in M]
            if any(sum(n*c**d for c, n in q) for d in range(D//2 + 1, -1, -2)): ok = False; break
        if not ok: continue
        if hand:
            x = xs[0]; net = {}
            for c, n in [(sum(x[i] for i in s) - (x[a] if a is not None else 0), h*n) for s, a, h, n in M]:
                if D % 4 == 0: c, n = (c, n) if c > 0 else (-c, -n)                           # the opposite has the other hand
                else: c = abs(c)
                net[c] = net.get(c, 0) + n
            if not any(v for c, v in net.items() if c): continue
        r.append(D)
    return r
if __name__ == '__main__':
    rng = random.Random(4)
    for what, name, top in (('A', 'the odd changes of places', 8), ('B', 'the even half of the letters', 8), ('C', 'all odd changes, the letters\' own as well', 7)):
        one, handed = [], []
        for N in range(3, top + 1):
            xs = [charges(N, rng) for _ in range(2)]
            for m in range(0, N + 1, 2):
                r = dims(N, m, what, 2*N + 2, xs); h = dims(N, m, what, 2*N + 2, xs, True) if what == 'A' else []
                if len(r) == 1: one.append((N, m, r[0]))
                if len(h) == 1: handed.append((N, m, h[0]))
        print('%-46s exactly one (letters, turned, dimensions): %s' % (name, one)); what == 'A' and print('%-46s %s' % ('   the same, if a hand is asked', handed))
    odd = []
    for N in range(3, 8):
        xs = [charges(N, rng) for _ in range(2)]
        for m in range(1, N + 1, 2):
            h = dims(N, m, 'A', 2*N + 2, xs, True)
            if len(h) == 1: odd.append((N, m, h[0]))
    print('   a hand asked, and a turn that is none of the force\'s own moves:', odd)
    xs = [charges(5, rng) for _ in range(2)]; print('five letters in four dimensions, the letters\' own changes with it: free for', [m for m in range(6) if 4 in dims(5, m, 'C', 4, xs)], 'turned')
    print('one folded direction, five letters: numbers of dimensions by letters turned:', {m: dims(5, m, 'A', 12, xs, directions=1) for m in range(0, 6, 2)}, '; states with two turned:', sum(n for *_, n in matter(5, 2, 'A', 1)))
