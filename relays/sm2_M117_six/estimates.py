#!/usr/bin/env python3
"""M117: the estimates of SIX.md hunted by lot, with a count of places of my own (from M105). python3 estimates.py SEED [SECONDS]"""
import math, random, sys
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1; random.seed(seed)
def word(c, first=0): return [(i + first) % 2 for i, a in enumerate(c) for _ in range(a)]
def lifts(c): return [word(c + c)] if len(c) % 2 else [word(c), word(c, 1)]
def places(u, v):
    n = 0; lu, lv = len(u), len(v)
    for i in range(lu):
        for j in range(lv):
            if u[i] == v[j]: continue
            s = 1
            while u[(i+s) % lu] == v[(j+s) % lv]: s += 1
            n += u[(i+s) % lu] != u[i]
    return n
def I4(c, d): return sum(places(u, v) + places(u, [1-x for x in reversed(v)]) for u in lifts(c) for v in lifts(d))      # four times I, whole
def lot(m, top): return tuple(random.choice((1, 1, 2, random.randint(1, top))) for _ in range(random.randint(1, m)))
import time; t0 = time.time(); J = [0, None]; Jm = [0, None]; S1 = [0, None]; S5 = [0, None]; F = [0, None]; low = [9, None]; n = 0
while time.time() - t0 < (float(sys.argv[2]) if len(sys.argv) > 2 else 40):
    d = lot(4, 5); u, v = lot(4, 5), lot(4, 5); m = 4*len(d); n += 1
    if random.random() < .3: d = v if random.random() < .5 else u                                    # the dangerous ones: d like a part
    if random.random() < .15: d = u + v
    m = 4*len(d); e = (I4(u+v, d) - I4(u, d) - I4(v, d))/m
    if e > J[0]: J = [e, (u, v, d)]
    if e < Jm[0]: Jm = [e, (u, v, d)]
    a = random.randint(1, 7); st = random.randint(1, 5); x, y = I4((a,), d), I4((a+st,), d); r = (y-x)/m
    if abs(r) > S5[0]: S5 = [abs(r), (a, a+st, d)]
    if r < low[0]: low = [r, (a, a+st, d)]
    P = tuple(random.randint(1, 6) for _ in range(4)); Pp = tuple(q + random.randint(0, 5) for q in P); V = lot(3, 4); A, B = I4(P+V, d), I4(Pp+V, d); f = abs(B-A)/m
    if f > F[0]: F = [f, (P, Pp, V, d)]
    if B*2 < A: print("H FELL BY MORE THAN TWO", P, Pp, V, d)
print(f"seed {seed}, {n} draws; all over m(d):")
print(f"   join error: from {Jm[0]:+.3f} {Jm[1]} to {J[0]:+.3f} {J[1]}   (page: 2)")
print(f"   one digit up by at most five: at most {S5[0]:.3f} {S5[1]}, least {low[0]:+.3f} {low[1]}   (page: 11)")
print(f"   four digits up by at most five each, before a tail: at most {F[0]:.3f}   (page: 60)")
if seed == 1:
    print("from which count on? least odd m with m p^(m/2)(1 + delta m/2) below delta/2 (the page says 'eventually')")
    for kM in (0.1, 0.3, 1.0):
        for name, big, q in (("page", 60*kM, math.exp(-15*kM)/2), ("sharper", 60*kM, math.exp(-7*kM)/2)):
            dl = math.exp(-big)/(2*6**4); p = 1/(1+q); lo, hi = 1, 1
            ok = lambda m: math.log(m) + m*(2/3 if name == "sharper" else .5)*math.log(p) + math.log1p(dl*m/2) < math.log(dl/2)
            while not ok(hi): hi *= 2
            while lo < hi: mid = (lo+hi)//2; lo, hi = (lo, mid) if ok(mid) and mid > 2/q else (mid+1, hi)
            print(f"   k M = {kM}: {name}: share at least {dl/2:.1e}, from m about {lo:.3g} on")
