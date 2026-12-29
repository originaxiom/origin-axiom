#!/usr/bin/env python3
"""Letters of Green's kind (1953) of order p, five of them: all their products make one representation of the turns of
eleven directions, top weight (p/2, ..., p/2) (known; from memory). Its pieces under the turns of ten directions, their
sizes, and whether the half with an even number of letters has a hand. Ten directions have no cubic sum of charges."""
from fractions import Fraction as F
from itertools import combinations
def dim_B(l):
    n = len(l); r = [F(2 * (n - i) - 1, 2) for i in range(n)]; m = [a + b for a, b in zip(l, r)]; d = F(1)
    for i in range(n): d *= m[i] / r[i]
    for i, j in combinations(range(n), 2): d *= (m[i] ** 2 - m[j] ** 2) / (r[i] ** 2 - r[j] ** 2)
    return int(d)
def dim_D(l):
    n = len(l); r = [F(n - 1 - i) for i in range(n)]; m = [a + b for a, b in zip(l, r)]; d = F(1)
    for i, j in combinations(range(n), 2): d *= (m[i] ** 2 - m[j] ** 2) / (r[i] ** 2 - r[j] ** 2)
    return int(d)
for p in (1, 2, 3, 4):
    h = F(p, 2); whole = dim_B([h] * 5)
    pieces = [(h - k, dim_D([h] * 4 + [h - k])) for k in range(p + 1)]
    even = pieces[0::2]                     # the number of letters goes up by one from piece to piece, by odd and even
    hand = [(str(s), d) for s, d in even if s != 0 and (-s, d) not in even]
    print(f"order {p}: {whole} kinds; pieces {[d for _, d in pieces]} (sum {sum(d for _, d in pieces)}); "
          f"one half {[d for _, d in even]} = {sum(d for _, d in even)}; pieces without their opposite {hand}")
