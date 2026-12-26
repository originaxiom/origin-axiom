#!/usr/bin/env python3
"""A175, what stands against it, (1): four rows, one written before the three others; run once before it was put here, the same."""
from itertools import combinations
def late(x, y):
    p, q = x + y, y + x; return next(i for i in range(len(p)) if p[i] != q[i])
f, n, ok = [("a", "b", "c", "d")], 0, True
while f:
    t = f.pop(); L = sum(map(len, t))
    if L > 70: continue
    n += 1; ok &= all(3 * late(x, y) == L - 4 for x, y in combinations(t, 2))
    f += [tuple(t[j] if j == i else t[i] + t[j] for j in range(4)) for i in range(4)]
print("fours made, up to 70 letters:", n, "; all six pairs show at once, after (all - 4)/3:", ok)
