#!/usr/bin/env python3
"""Added after rule.py's run: if matter comes once for each kind, on which histories does that leave three families? python3 field_of_kinds.py
A kind is one of the three odd-even patterns of a record. The run takes the kinds into one another; the turn is that run, so on a closed history T acts on the three labels by that permutation, and T T = 1 has to hold on them.
Net families = half the trace of T on the labels at each of two points (both alike, since the loop round both records leaves every pattern)."""
import itertools
from collections import Counter
K = [(0, 1), (1, 0), (1, 1)]
def run(t):                                                 # L^a P L^b P ... on patterns
    out = []
    for v in K:
        x, y = v
        for a in reversed(t): x, y = y, x; x = (x + a * y) % 2
        out.append(K.index((x, y)))
    return tuple(out)
def canon(t): return min(t[i:] + t[:i] for i in range(len(t)))
c = Counter(); ex = {}
for k in (1, 3, 5, 7):
    for t in itertools.product(range(1, 15 if k < 5 else 10), repeat=k):
        if sum(t) + k <= 15 and canon(t) == t:
            p = run(t); fam = sum(p[i] == i for i in range(3)); ok = all(p[p[i]] == i for i in range(3)); key = "%d famil%s" % (fam, "y" if fam == 1 else "ies") if ok else "no such field (the kinds go round in a ring of three)"; c[key] += 1; ex.setdefault(key, t)
print("closed odd histories of up to 15 letters:", dict(c), "; first of each:", ex)
