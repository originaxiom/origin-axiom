"""B2085, Theorem 4: the sets of odd changes that every ORDINARY change that stands takes into itself, and which of them have no anomaly in four dimensions, for every number of letters N.
What is used (taken_into_itself.py, by ranks for N = 3, 4, 5): a letter's change to k letters brings all of the letters' to more than k (but for three letters with the measure kept, where no ordinary change adds a letter), and the places' to k letters and more on all three directions; a place's change on one
direction brings those to more letters on that direction; a neutral state brings nothing.   python3 closed_sets.py"""
from math import comb
from itertools import combinations_with_replacement
def A(n, k):
    """the cube of the k-fold product of the letters, one letter = 1"""
    x = lambda a: comb(n - 3, a) if 0 <= a <= n - 3 else 0
    return x(k - 1) - x(k - 2) if 0 < k < n else 0
S = lambda n, k: n*A(n, k) - comb(n, k) - A(n, k - 1)            # a letter to k letters, no divergence
T = lambda n, k: A(n, k - 1)                                     # every letter times one and the same k - 1
def sets(n, measure):
    """[(the lowest of the letters' pieces, or nothing), (where the copy of the even half on each direction starts; None: it is not there)] for all sets with no anomaly"""
    ks = list(range(2, n, 2)); copy = {None: 0, **{k: sum(A(n, j) for j in ks if j >= k) for k in ks}}; high = [None] + ks[::-1]; out = []; low = [((), 0, None)]
    for k in range(0, n + 1, 2):
        above = sum((S(n, j) if j < n else 0) + (0 if measure else T(n, j)) for j in range(k + 2, n + 1, 2)); s, t = ([S(n, k)] if k < n else []), ([T(n, k)] if k and not measure else [])
        for name, a in [('s', s), ('t', t)] + ([('s and t', [sum(s + t)])] if s and t else []):
            if a: low.append(((k, name), above + a[0], max(k, 2) if k < n else None))
    if n == 3 and measure: low = [((), 0, None), ((0, 's'), S(3, 0), 2), ((2, 's'), S(3, 2), 2), ((0, 'and 2, s'), S(3, 0) + S(3, 2), 2)]
    for name, a, need in low:
        for c in combinations_with_replacement(high, 3):
            if (need is None or need not in high or all(high.index(x) >= high.index(need) for x in c)) and a == sum(copy[x] for x in c): out.append((name, c))
    return out
whole = lambda x: x[0] == () and all(k in (None, 2) for k in x[1])
if __name__ == '__main__':
    for measure in (True, False):
        for n in (*range(3, 16), 21, 31, 41): s = sets(n, measure); print('%-19s %2d letters: whole copies of the even half, %s; other sets: %s' % ('the measure kept,' if measure else 'without the measure,', n, ', '.join(str(sum(k == 2 for k in x[1])) for x in s if whole(x)), [x for x in s if not whole(x)] or 'none'))
