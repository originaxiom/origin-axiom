#!/usr/bin/env python3
"""Card M156. Gauge one extra Z_3 that acts alike on every copy. Which number of copies N does it ask for?
Rule: a Weyl field of charge 1 counts +1, of charge 2 counts -1, of charge 0 nothing; the sum times N has to vanish mod 9
(the group is Z_9; Garcia-Etxebarria and Montero, section 4), and with each force the index-weighted charge times N mod 3.
Expected: with SU(5) kept and nothing wrong with SU(5) for one copy, only N = 1 or 9; without that, 3 too. Baryon triality: 3."""
from itertools import product
from collections import Counter
s = {0: 0, 1: 1, 2: -1}
def least(nine, threes): return next(N for N in (1, 3, 9) if N * nine % 9 == 0 and all(N * t % 3 == 0 for t in threes))
print("Z_3 beside SU(5): charges of the ten, the five-bar, the single one")
A = {}
for a, b, c in product(range(3), repeat=3): A[(a, b, c)] = least(10 * s[a] + 5 * s[b] + s[c], [3 * a + b])
print("  all 27:", dict(Counter(A.values())), "| healthy with SU(5) for one copy (b = 0):", dict(Counter(v for (a, b, c), v in A.items() if b == 0)),
      {k: v for k, v in A.items() if k[1] == 0})
print("Z_3 beside the three forces: charges of q, u, d, l, e, n (left-handed; 6, 3, 3, 2, 1, 1 fields)")
B = {}
for q, u, d, l, e, n in product(range(3), repeat=6):
    B[(q, u, d, l, e, n)] = least(6 * s[q] + 3 * s[u] + 3 * s[d] + 2 * s[l] + s[e] + s[n], [2 * q + u + d, 3 * q + l])
print("  all 729:", dict(Counter(B.values())), "| healthy with both forces for one copy:",
      dict(Counter(v for (q, u, d, l, e, n), v in B.items() if (2 * q + u + d) % 3 == 0 and l == 0)))
print("  baryon triality (0, 2, 1, 2, 2, 0):", B[(0, 2, 1, 2, 2, 0)], "| does it treat the ten alike:", len({0, 2, 2}) == 1)
el = [(m, b) for m in (1, 2, 3, 4) for b in range(5)]
def order(g):
    x, k = g, 1
    while x != (1, 0): x, k = (x[0] * g[0] % 5, (x[0] * g[1] + x[1]) % 5), k + 1
    return k
print("what acts on the five things, j -> m j + b modulo five:", len(el), "acts, orders", sorted(Counter(order(g) for g in el).items()))
print("SU(5), one loop, no scalars: 11 * 5 / 3 - (4 / 3) N > 0 up to N =", max(N for N in range(1, 30) if 55 - 4 * N > 0))
