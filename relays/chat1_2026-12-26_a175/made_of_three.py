#!/usr/bin/env python3
"""A175, part (3): the triples that the search dumps against those made from a, b, c by writing one row before both others."""
import sys
from itertools import permutations
N = int(sys.argv[1]); found = {tuple(sorted(l.split()[1:], key=lambda s: (len(s), s))) for l in open(sys.argv[2]) if l.startswith("D ")}
made, front = set(), [tuple(p) for p in permutations("abc")]
while front:
    t = front.pop()
    if sum(map(len, t)) > N or t in made: continue
    made.add(t)
    for i in range(3): front.append(tuple(t[j] if j == i else t[i] + t[j] for j in range(3)))
S = {tuple(sorted(t, key=lambda s: (len(s), s))) for t in made}
S1 = {t for t in S if len(t[2]) < len(t[0]) + len(t[1]) - 1}
print("found", len(found), " made (longest shorter than the two others less one)", len(S1), " the same:", found == S1, "| found and not made:", sorted(found - S1)[:4], "| made and not found:", sorted(S1 - found)[:4])
