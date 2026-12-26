#!/usr/bin/env python3
"""A175, part (3): the triples that the search found (first letter a) against those made from a, b, c by writing one row before both others; and which
amounts can be had so at all."""
import sys
from itertools import permutations
from math import gcd
N = 17; found = {tuple(l.split()[1:]) for l in open(sys.argv[1]) if l.startswith("D ")}
def made(N, start):
    seen, front = set(), start
    while front:
        t = front.pop()
        if sum(map(len, t)) > N or t in seen: continue
        seen.add(t); front += [tuple(t[j] if j == i else t[i] + t[j] for j in range(3)) for i in range(3)]
    return seen
def late(x, y): return next(i for i in range(len(x + y)) if (x + y)[i] != (y + x)[i])
S = {tuple(sorted(t, key=lambda s: (len(s), s))) for t in made(N, [tuple(p) for p in permutations("abc")])}
S1 = {t for t in S if len(t[2]) < len(t[0]) + len(t[1]) - 1 and t[0][0] == "a"}
print("lengths up to 17 together, longest shorter than the two others less one: found", sorted(found), "| made", sorted(S1), "| the same:", found == S1)
M = made(61, [("a", "b", "c")]); ok = all(late(x, y) == late(x, z) == late(y, z) == (len(x + y + z) - 3) // 2 for x, y, z in M)
print("all", len(M), "made triples up to 61 letters: the three pairs show at once, after (all - 3)/2 letters:", ok)
for L in (15, 31, 61, 121, 241):                    # by amounts alone: subtract the smallest from both others, down to 1, 1, 1
    n = g = 0
    for p in range(1, L):
        for q in range(p, L - p):
            r = L - p - q
            if r < q or gcd(gcd(p, q), r) > 1: continue
            n += 1; t = [p, q, r]
            while t != [1, 1, 1] and t[0] > 0:
                t = sorted((t[0], t[1] - t[0], t[2] - t[0]))
            g += t == [1, 1, 1]
    print("   amounts adding up to", L, ": with no common factor", n, ", can be made", g)
