#!/usr/bin/env python3
"""M40: which changes of the one algebra are free of anomalies in four dimensions, by weights of SU(5). Exact. python3 check.py"""
import itertools
from collections import Counter
N = 5
ext = lambda k: Counter(tuple(int(i in s) for i in range(N)) for s in itertools.combinations(range(N), k))
dual = Counter(tuple(-int(i == j) for i in range(N)) for j in range(N))
def times(a, b):
    o = Counter()
    for p, m in a.items():
        for q, n in b.items(): o[tuple(x + y for x, y in zip(p, q))] += m * n
    return o
def cube(w):                                                # the anomaly, a fundamental counted 1: sum of (charge)^3 along (1, 1, 1, 1, -4), over that of the five
    h = (1, 1, 1, 1, -4); return sum(m * sum(a * b for a, b in zip(p, h)) ** 3 for p, m in w.items()) / sum(a ** 3 for a in h)
size = lambda w: sum(w.values())
print("anomaly of the exterior powers 0..5:", [int(cube(ext(k))) for k in range(6)])
print("sort 1, a direction of the space times: the even half %d, the odd half %d" % (cube(sum((ext(k) for k in (0, 2, 4)), Counter())), cube(sum((ext(k) for k in (1, 3, 5)), Counter()))))
for nm, ks in (("odd powers", (1, 3, 5)), ("even powers", (0, 2, 4))):
    whole = sum((times(ext(k), dual) for k in ks), Counter()); parts = []
    for k in ks:
        w = times(ext(k), dual); tr = ext(k - 1) if k else Counter(); rest = Counter(w); rest.subtract(tr); assert min(rest.values()) >= 0; parts.append((k, "trace part: size %d, anomaly %d" % (size(tr), cube(tr)), "rest: size %d, anomaly %d" % (size(rest), cube(rest))))
    print("sort 2, a change of the five's letters, %s: size %d, anomaly %d;" % (nm, size(whole), cube(whole)), parts)
