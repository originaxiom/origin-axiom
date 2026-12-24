"""The web seat's A158 (harvest row 2193), its table of ties by another road: main's own code, no data.
A tie b = w > a, w a reduced word in a, b, done or undone, not beginning with b or ending with a. With W the product of the letters the relation is W a W^-1 = b. The differences counted without order are Z[t, 1/t] modulo one polynomial, the tie's Fox derivative with every letter sent to t; they are n whole-number records exactly when its first and last coefficients are +-1, n apart.
T_4: the third-turns of the tetrahedron, a and b any two different ones."""
import itertools
from collections import Counter
def words(n):
    for w in itertools.product('aAbB', repeat=n):
        if w[0] in 'bB' or w[-1] in 'aA' or any(x == y.swapcase() for x, y in zip(w, w[1:])): continue
        yield ''.join(w)
def poly(w):                                                        # d(W a W^-1 b^-1)/da at a = b = t, as {power: coefficient}
    r = w + 'a' + w[::-1].swapcase() + 'B'; p, c = 0, Counter()
    for x in r:
        if x == 'a': c[p] += 1; p += 1
        elif x == 'A': p -= 1; c[p] -= 1
        else: p += 1 if x == 'b' else -1
    return {k: v for k, v in c.items() if v}
T4 = [[0, 2, 3, 1], [3, 1, 0, 2], [1, 3, 2, 0], [2, 0, 1, 3]]; UN = [[row.index(j) for j in range(4)] for row in T4]
def holds(w, a=0, b=1):
    x = a
    for c in reversed(w): x = {'a': T4[a], 'b': T4[b], 'A': UN[a], 'B': UN[b]}[c][x]
    return x == b
out = []
for n in range(1, 8):
    ties = t4 = two = 0; kinds = Counter()
    for w in words(n):
        ties += 1; t4 += holds(w); c = poly(w)
        if not c: continue
        lo, hi = min(c), max(c)
        if abs(c[lo]) == abs(c[hi]) == 1 and hi - lo == 2: two += 1; s = c[hi]; kinds[tuple(s * c.get(lo + i, 0) for i in (2, 1, 0))] += 1
    out.append((n, ties, t4, two)); print('length %d: ties %4d, hold in T_4 %3d, two whole-number records %2d  %s' % (n, ties, t4, two, dict(sorted(kinds.items()))))
print('as in the web seat\'s table:', out == [(1, 0, 0, 0), (2, 4, 2, 2), (3, 8, 4, 4), (4, 28, 4, 2), (5, 80, 12, 0), (6, 244, 62, 0), (7, 728, 200, 40)])
