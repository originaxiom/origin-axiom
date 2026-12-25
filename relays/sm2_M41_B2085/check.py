#!/usr/bin/env python3
"""M41: B2085, made again in the exterior algebra on five letters. Exact. python3 check.py"""
import itertools, random
from math import comb
from fractions import Fraction
N = 5; rnd = random.Random(2); P = 1000003
B = [s for k in range(N + 1) for s in itertools.combinations(range(N), k)]; IX = {s: i for i, s in enumerate(B)}
def wmul(a, b):
    o = {}
    for s, x in a.items():
        for t, y in b.items():
            if set(s) & set(t): continue
            l = list(s + t); sg = (-1) ** sum(l[i] > l[j] for i in range(len(l)) for j in range(i + 1, len(l))); k = tuple(sorted(l)); o[k] = o.get(k, 0) + sg * x * y
    return {k: v for k, v in o.items() if v}
add = lambda a, b, c=1: {k: v for k in {*a, *b} if (v := a.get(k, 0) + c * b.get(k, 0))}
def left(a, f):                                             # differentiate by the letter a, from the left
    return {tuple(x for x in s if x != a): v * (-1) ** s.index(a) for s, v in f.items() if a in s}
def act(eta, f):                                            # the change c_a -> eta[a]
    o = {}
    for a in range(N): o = add(o, wmul(eta[a], left(a, f)))
    return o
gen = lambda k: {s: rnd.randint(1, 9) for s in itertools.combinations(range(N), k)}
top = tuple(range(N))
print("1. the integral of (each letter times w) f over the integral of w f, |w| = 0..4:", [str(Fraction(act([wmul(w, {(a,): 1}) for a in range(N)], f).get(top, 0), wmul(w, f)[top])) for k in range(5) for w, f in ((gen(k), gen(N - k)),)])
# 2. which sets are taken into themselves by the even changes: generated from one change, by closing under brackets, ranks modulo a prime
def vec(D):                                                 # an odd change that stands: ('L', eta) or ('P', [w1, w2, w3])
    v = [0] * (8 * len(B)); kind, x = D
    for a, f in enumerate(x):
        for s, c in f.items(): v[(a if kind == "L" else N + a) * len(B) + IX[s]] = c % P
    return v
def brack(E, D):
    (ke, e), (kd, d) = E, D
    if ke == "L" and kd == "L": return "L", [add(act(e, d[a]), act(d, e[a]), -1) for a in range(N)]
    if ke == "L" and kd == "P": return "P", [act(e, w) for w in d]
    if ke == "P" and kd == "L": return "P", [act(d, w) for w in e]          # up to a sign
    return "P", [{}, {}, {}]
def traceless(k):
    out = []
    for a in range(N):
        for s in itertools.combinations(range(N), k):
            if a not in s: out.append(("L", [{s: 1} if b == a else {} for b in range(N)]))
            else:
                r = tuple(x for x in s if x != a); b = next((b for b in range(N) if b != a and b not in r), None)
                if b is not None: e = [{} for _ in range(N)]; e[a] = wmul({r: 1}, {(a,): 1}); e[b] = {k_: -v for k_, v in wmul({r: 1}, {(b,): 1}).items()}; out.append(("L", e))
    return out
EV = traceless(1) + traceless(3) + [("P", [{s: 1} if i == j else {} for j in range(3)]) for i in range(3) for k in (1, 3, 5) for s in itertools.combinations(range(N), k)]
def closure(D):
    rows = {}; st = [D]
    def red(v):
        v = v[:]
        for c in range(len(v)):
            if v[c]:
                if c in rows: q = v[c]; v = [(x - q * y) % P for x, y in zip(v, rows[c])]
                else: i = pow(v[c], -1, P); return c, [x * i % P for x in v]
        return None, None
    while st:
        x = st.pop(); c, v = red(vec(x))
        if c is None: continue
        rows[c] = v; st += [y for E in EV for y in (brack(E, x),) if any(y[1])]
    d = {}
    for c in rows: k = c // len(B); g = len(B[c % len(B)]); key = ("letter" if k < N else "place", g); d[key] = d.get(key, 0) + 1
    return dict(sorted(d.items()))
for nm, D in (("letter to 4", traceless(4)[0]), ("letter to 2", traceless(2)[0]), ("letter to 0", traceless(0)[0]), ("place 1, 2 letters", ("P", [{(0, 1): 1}, {}, {}])), ("place 1, 4 letters", ("P", [{(0, 1, 2, 3): 1}, {}, {}])), ("place 1, none", ("P", [{(): 1}, {}, {}])), ("a mixture of places, 2 letters", ("P", [{(0, 1): 1}, {(0, 1): 2}, {(0, 1): 5}]))): print("2. from %s:" % nm, closure(D))
# 3. U(5) against SU(5): the letters' own count as a charge on the places' odd changes
print("3. the count of letters as a charge q on 1, 10, 5-bar: sum q = %d, sum q^3 = %d, with SU(5) twice (10 counts 3, 5-bar 1): %d" % (sum(comb(5, k) * k for k in (0, 2, 4)), sum(comb(5, k) * k ** 3 for k in (0, 2, 4)), 3 * 2 + 1 * 4))
# 4. cutting under SU(5) alone: a tens, b five-bars of the places; the letters' pieces are of the other hand, so their cubes 1, 6, 9 count the other way
ok = [(a, b, s) for a in range(4) for b in range(4) for r in range(4) for s in itertools.combinations((1, 6, 9), r) if a - b + sum(s) == 0]; print("4. sets with no anomaly under SU(5) alone, (tens, five-bars, letters' cubes):", ok)
