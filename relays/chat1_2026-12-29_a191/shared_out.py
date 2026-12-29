#!/usr/bin/env python3
"""P-989: how five letters can be shared out among what the ways round of a history leave open. Whole numbers.
Expected: BEFORE.md, (2) to (5)."""
from itertools import product, combinations_with_replacement
from collections import Counter
from math import gcd
def parts(n, m=None):
    m = m or n
    if n == 0: yield (); return
    for a in range(min(n, m), 0, -1):
        for r in parts(n - a, a): yield (a,) + r
force = lambda mult: " + ".join(str(m) for m in sorted(mult, reverse=True))
print("(2) letters that follow the turning of space. Each row: five letters as pieces of the turnings; the alike pieces")
print("    that are left to be turned into one another, on a curved history, and on three ticks (the units 1, i, j, k)")
# on three ticks a piece of size d (own spin (d-1)/2): d odd: signs; d even: d/2 copies of the pair
def units(d):
    if d % 2 == 0: return Counter({'pair': d // 2})
    c = Counter()                       # weights of a turn: count of each sign in the piece of size d, by traces
    tr = 1 if d % 4 == 1 else -1        # trace of a half turn on the piece of size d
    n0 = (d + 3 * tr) // 4; ni = (d - tr) // 4
    if n0: c['none'] = n0
    for s in 'xyz':
        if ni: c[s] = ni
    return c
for p in parts(5):
    curved = Counter(p); flat = sum((units(d) for d in p), Counter())
    print("   ", p, "| curved:", force(curved.values()), "| three ticks:", force(flat.values()))
print("(3) each letter takes one of the open signs, product plus")
for name, G in (("one sign open", [(0,), (1,)]), ("three signs open", list(product((0, 1), repeat=2)))):
    c = Counter()
    for w in product(G, repeat=5):
        if all(sum(g[i] for g in w) % 2 == 0 for i in range(len(G[0]))): c[tuple(sorted(Counter(w).values(), reverse=True))] += 1
    print("   ", name, sum(c.values()), dict(sorted(c.items(), key=lambda t: -t[1])))
print("(4) closed histories with an odd number of exchanges, of up to eight letters l and p (p = add, then exchange), up to")
print("    rotation: how many signs of the two records come back; and how many phases a letter can take, |det(H - 1)|")
L, P = ((1, 1), (0, 1)), ((1, 1), (1, 0))
mul = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
tab = Counter(); same = True
for n in range(1, 9):
    seen = set()
    for w in product("lp", repeat=n):
        if w.count("p") % 2 == 0: continue
        r = min(w[i:] + w[:i] for i in range(n))
        if r in seen: continue
        seen.add(r)
        if any(n % d == 0 and r == r[:d] * (n // d) for d in range(1, n)) and False: continue
        H = ((1, 0), (0, 1))
        for ch in r: H = mul(H, L if ch == "l" else P)
        t = H[0][0] + H[1][1]; a, b, c, d = H[0][0] - 1, H[0][1], H[1][0], H[1][1] - 1
        same &= abs(a * d - b * c) == t
        g = gcd(gcd(a, b), gcd(c, d)); signs = 0 if t % 2 else (3 if g % 2 == 0 else 1)
        tab[(n, signs)] += 1
print("    letters: none / one / three signs open:", {n: (tab[(n, 0)], tab[(n, 1)], tab[(n, 3)]) for n in range(1, 9)})
print("    together:", {s: sum(v for (n, q), v in tab.items() if q == s) for s in (0, 1, 3)}, "; phases = trace everywhere:", same)
