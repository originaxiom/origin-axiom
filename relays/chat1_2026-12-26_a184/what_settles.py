"""Sitting down before the wall (M182). By hand first:
(1) a history goes on, act after act. What the two records are made of (the share of first a's in them) settles, and is
    the same in both; it is told by the FIRST acts. How long they are against each other never settles; it is told by the
    LAST acts.
(2) So one number is left of a whole history. Every share of every piece of n letters hangs on it alone.
(3) For each n these shares have at most three different values, and if there are three the greatest is the sum of the others.
Exact, with fractions, on finite histories read as rings (a ring that is its own continuation)."""
import random
from fractions import Fraction as Q
from collections import Counter
rnd = random.Random(20261226)
def go(acts):
    a, b = 'a', 'b'
    for c in acts:                       # l: b becomes b a ; r: a becomes a b  (the newest act on the records as they are)
        if c == 'l': b = b+a
        else: a = a+b
    return a, b
def share(w): return Q(w.count('a'), len(w))
print("(1) one history, act by act: share of a in either record, and the length of b over a")
acts = ''.join(rnd.choice('lr') for _ in range(26))
for n in (2, 6, 10, 14, 18, 22, 26):
    a, b = go(acts[:n]); print(f"   {n:2d} acts: {float(share(a)):.7f} {float(share(b)):.7f}   {len(b)/len(a):.4f}")
def first_or_last(k, trials=300):
    s = l = 0
    for _ in range(trials):
        x = ''.join(rnd.choice('lr') for _ in range(20)); y = x[:k]+''.join(rnd.choice('lr') for _ in range(20-k)); z = ''.join(rnd.choice('lr') for _ in range(20-k))+x[20-k:]
        A, B, C = go(x), go(y), go(z)
        s = max(s, abs(share(A[0])-share(B[0]))); l = max(l, abs(Q(len(A[1]), len(A[0])+len(A[1]))-Q(len(C[1]), len(C[0])+len(C[1]))))
    return float(s), float(l)
for k in (4, 8, 12): print("   the same first", k, "acts: the share of a differs at most by %.4f;" % first_or_last(k)[0], "the same last", k, "acts: the lengths' share differs at most by %.4f" % first_or_last(k)[1])
print("(2),(3) shares of all pieces of n letters")
worst = Counter(); bad = 0; tried = 0
for _ in range(200):
    acts = ''.join(rnd.choice('lr') for _ in range(rnd.randint(6, 13)))
    a, b = go(acts); w = a+b; N = len(w)
    if not 12 < N < 4000: continue
    al = Q(w.count('b'), N)
    for n in list(range(1, min(40, N-1))):
        ww = w+w[:n]; c = Counter(ww[i:i+n] for i in range(N)); vals = sorted(set(c.values())); tried += 1
        worst[len(vals)] += 1
        ok = len(vals) <= 3 and (len(vals) < 3 or vals[2] == vals[0]+vals[1])
        pts = sorted({(-k*al) % 1 for k in range(n+1)}); gaps = Counter([y-x for x, y in zip(pts, pts[1:]+[pts[0]+1])])
        ok = ok and gaps == Counter(Q(v, N) for v in c.values())      # the shares are the gaps of n+1 points on a circle, told by the one number
        bad += not ok
print("   lengths tried", tried, " how many different shares:", dict(worst), " against (2) or (3):", bad)
a, b = go('lrlrlrlrlr'); w = a+b; N = len(w)
for n in (1, 2, 3, 4, 5, 6): c = Counter((w+w[:n])[i:i+n] for i in range(N)); print("   the tick,", n, "letters:", {round(v/N, 4): sum(1 for x in c.values() if x == v) for v in sorted(set(c.values()))}, "(share: how many pieces have it)")
