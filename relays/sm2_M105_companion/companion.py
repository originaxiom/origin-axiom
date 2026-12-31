#!/usr/bin/env python3
"""M105, own code (a count of places, not the physical seat's changes of order). python3 companion.py"""
import math, itertools
def word(c, first=0): return [(i + first) % 2 for i, a in enumerate(c) for _ in range(a)]
def lifts(c): return [word(c + c)] if len(c) % 2 else [word(c), word(c, 1)]      # odd: gone round twice, the letters exchanged the second time
def places(u, v):                                                                  # a letter that differs, a common middle, then the other order
    n = 0
    for i in range(len(u)):
        for j in range(len(v)):
            if u[i] == v[j]: continue
            s = 1
            while u[(i+s) % len(u)] == v[(j+s) % len(v)]: s += 1
            n += u[(i+s) % len(u)] != u[i]
    return n
def I(c, d):                                                                       # once per traversal, d forwards and backwards
    return sum(places(u, v) + places(u, [1-x for x in reversed(v)]) for u in lifts(c) for v in lifts(d)) / 4
def lists(n): return {min(c[j:] + c[:j] for j in range(len(c))) for c in comps(n)}
def comps(n): return [()] if n == 0 else [(a,) + r for a in range(1, n+1) for r in comps(n-a)]
print("1. the count: I((1),(1)), I((1),(2)), I((2),(2)) =", I((1,),(1,)), I((1,),(2,)), I((2,),(2,)), " (theirs 1, 2, 3); four times it is my M of December: 4, 12, 20 =", [4*I((n,),(n,)) for n in (1,2,3)])
bad = sum(not (2*sum(min(a,b) for a in c for b in d) - len(c)*len(d) <= I(c,d) <= 2*sum(min(a,b) for a in c for b in d)) for n in range(1,6) for m in range(1,6) for c in lists(n) for d in lists(m))
print("   their run bound, all pairs of lists up to five adds: broken", bad, "times;  I(c,c) >= max(m m, adds):", all(I(c,c) >= max(len(c)**2, sum(c)) for n in range(1,9) for c in lists(n)))
g = 0.2
print(f"\n2. one admission each, price {g} per meeting, summed over all lists with n adds")
print("   n   lists   with a companion on its OWN track   paying for ITSELF by half, alone   with a companion that is always the single tick")
for n in range(1, 12):
    L = lists(n); own = [I(c, c) for c in L]; tick = [I(c, (1,)) for c in L]
    print(f"  {n:2d}  {len(L):5d}   {sum(math.exp(-g*x) for x in own):12.4f}   {sum(math.exp(-g*x/2) for x in own):28.4f}   {sum(math.exp(-g*x) for x in tick):28.4f}")
print("\n3. is the trembling gone? lists of one digit alone, k = 1, a self price e: x_n = exp(-e(2n-1) - sum I x), and the square of T")
def rest(e, k=1.0):
    N = int(14/e) if e < 1 else 14
    def run(b1):
        b = b1; S = 0.0; xs = []; bs = []
        for n in range(1, N+1):
            S += b; r = -e*(2*n-1) - 2*k*S; x = math.exp(r)
            for _ in range(60): x = math.exp(r + k*x) if x*k < 1 else x                 # the ring itself: 2 min - 1 on the diagonal
            bs.append(b); xs.append(x); b -= x
            if b <= 0: return -1, xs, bs
        return b, xs, bs
    lo, hi = 0.0, 3.0
    for _ in range(80):
        m = (lo+hi)/2
        if run(m)[0] < 0: lo = m
        else: hi = m
    _, xs, bs = run(hi); return k*k*(4*sum((2*h-1)*b*b for h, b in enumerate(bs, 1)) - sum((4*n-1)*x*x for n, x in enumerate(xs, 1))), xs, bs
last = None
for e in (0.1, 0.01, 0.001, 0.0001):
    q, xs, bs = rest(e); print(f"   e = {e:<7g} square of T = {q:8.3f}" + ("" if last is None else f"   grown by {q-last:.3f} for ten times less price; half a log ten is {math.log(10)/2:.3f}") + f"   (sum of x {sum(xs):.3f}, first b {bs[0]:.3f})"); last = q
