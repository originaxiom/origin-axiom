"""M135: the sharing rule of B2120, section 2, on ways of other lengths. Needs that arc's one_way.py beside it under the name main_one_way.py"""
import math, numpy as np
from main_one_way import f, m, sharings, even
S = {n: sharings(n) for n in range(5, 41)}
for l in (.1, .206, .36, .43, .65, .74, .92, 1.3):
    row = []
    for d in range(0, 181, 15):
        x = math.radians(d); F, M = f(l, x), m(l, x); good = 0
        for n, (K, a, b) in S.items(): v = F * a - 2 * M * b; i = int(np.argmax(np.round(v, 9))); k = tuple(int(z) for z in K[i]); good += even(n) in (k, tuple(sorted((n - z) % n for z in k)))
        row.append("%d:%d" % (d, good))
    print("length %.3f | turning in degrees : for how many of %d numbers of phases the most even sharing is the cheapest | %s" % (l, len(S), " ".join(row)), flush=True)
