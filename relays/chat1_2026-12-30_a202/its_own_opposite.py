#!/usr/bin/env python3
"""(1) Odd runs of ticks F and adds L, as rings: how many read the same backwards, by length in adds? For those minus the table is, up to names, the
    inverse of the table itself; for the others not (so the opposite is another run, and another space).
(2) The moves out of mirrors: P: x<->y, M: x -> x^-1 (tables), N: the third; add = product of two; orders of the products of pairs, up to sign."""
import itertools
def mul(A, B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
L, F = ((1, 1), (0, 1)), ((1, 1), (1, 0)); E = ((1, 0), (0, 1))
tab = {}
def ring(w): return min(w[i:] + w[:i] for i in range(len(w)))
for n in range(1, 17):                                                   # letters; size = number of adds: every L and every F holds one
    seen = set(); same = other = 0; first = None
    for w in itertools.product("LF", repeat=n):
        w = "".join(w)
        if w.count("F") % 2 == 0: continue
        r = ring(w)
        if r in seen: continue
        seen.add(r)
        if ring(w[::-1]) == r: same += 1
        else:
            other += 1; first = first or r
    tab[n] = (same, other, first)
print("(1) adds: rings that read the same both ways / other, first other"); [print("   ", n, v) for n, v in tab.items()]
P, M, N = ((0, 1), (1, 0)), ((-1, 1), (0, 1)), ((-1, 0), (0, 1))
def order(A):
    B = A
    for k in range(1, 13):
        if B in (E, ((-1, 0), (0, -1))): return k
        B = mul(B, A)
    return "without end"
print("(2) each done twice:", [order(g) for g in (P, M, N)], "| pairs P M, M N, P N:", order(mul(P, M)), order(mul(M, N)), order(mul(P, N)), "| N M =", mul(N, M), "| M N =", mul(M, N))
