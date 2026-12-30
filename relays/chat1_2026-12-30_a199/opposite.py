#!/usr/bin/env python3
"""Does it change anything if taking away is a move too? Whole numbers.
(1) All products of up to eight of: add (L), its undoing, exchange (P), its own undoing. Those that neither stop nor repeat (det 1, |trace| > 2; det -1, trace not 0):
    is each, up to new names (conjugation by whole-number tables), a run of adds and exchanges, or minus such a run?
(2) For every run H of ticks and adds with an odd number of exchanges: is -H, up to names, the inverse of the run read backwards? For even ones?
    Names are told apart by a complete mark: the ring of the run for a table with entries >= 0 (continued fraction), reached by reduction.
(3) A ray along the evenly curved part of 4 flat x curved(3) x round(3), at rest, with the sizes L and M."""
import itertools
def mul(A, B): return (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3])
def det(A): return A[0]*A[3]-A[1]*A[2]
def inv(A): d = det(A); return (d*A[3], -d*A[1], -d*A[2], d*A[0])
neg = lambda A: tuple(-v for v in A); tr = lambda A: A[0]+A[3]
L, P, E = (1, 1, 0, 1), (0, 1, 1, 0), (1, 0, 0, 1); F = mul(L, P); gens = [L, inv(L), P]
from math import isqrt
def mark(A):
    """complete mark up to whole-number names, for tables that neither stop nor repeat: sign of the eigenvalue of larger size, and the ring of the
    continued fraction of its fixed line, with how often the ring is gone round"""
    d, t = det(A), tr(A); s = 1 if t > 0 else -1
    if s < 0: A = neg(A)
    a, b, c, e = A                                         # fixed line x = (a x + b)/(c x + e): c x^2 + (e-a) x - b = 0, take the root of the larger eigenvalue
    D = (a+e)**2 - 4*d; p, q = a - e, 2*c                 # x = (p + sqrt D)/q
    if (D - p*p) % q: p, q, D = p*abs(q), q*abs(q), D*q*q
    r = isqrt(D); ring = {}; out = []; i = 0
    fl = lambda p, q: (p + r)//q if q > 0 else -((p + r + 1)//(-q)) if (p + r + 1) % (-q) == 0 else (p + r + 1)//q
    while (p, q) not in ring:
        ring[(p, q)] = i; k = fl(p, q); out.append(k); p = k*q - p; q = (D - p*p)//q; i += 1
    cyc = out[ring[(p, q)]:]; m = E
    n = 0
    while True:
        for k in cyc: m = mul(m, (k, 1, 1, 0))
        n += 1
        if tr(m) == abs(t) and det(m) == d: break
        if tr(m) > abs(t): return None
    w = tuple(cyc)*n; return s, min(w[j:]+w[:j] for j in range(len(w)))
seen = {E}; fr = [E]; bad = 0; plus = set(); minus = set()
for _ in range(8):
    nx = []
    for A in fr:
        for g in gens:
            B = mul(A, g)
            if B not in seen: seen.add(B); nx.append(B)
    fr = nx
moving = [A for A in seen if (det(A) == 1 and abs(tr(A)) > 2) or (det(A) == -1 and tr(A) != 0)]
for A in moving:
    m = mark(A)
    if m is None: bad += 1
    else: (plus if m[0] > 0 else minus).add((det(A), m[1]))
print("(1) products:", len(seen), "| neither stop nor repeat:", len(moving), "| not a run nor minus a run:", bad, "| kinds with +:", len(plus), " with -:", len(minus))
odd = [0, 0]; even = [0, 0]
for n in range(1, 11):
    for w in itertools.product((L, F), repeat=n):
        H = E
        for g in w: H = mul(H, g)
        if det(H) == 1 and tr(H) <= 2: continue
        back = E
        for g in reversed(w): back = mul(back, g)
        same = mark(neg(H)) == mark(inv(back)); (odd if det(H) < 0 else even)[0 if same else 1] += 1
print("(2) minus the run is the run read backwards, gone the other way: odd runs yes/no", odd, "| even runs yes/no", even)
print("(3) a ray along the curved part sees (time) 0 + (curved) -2/L^2 + (round) 0: the round part does not come in, at rest")
