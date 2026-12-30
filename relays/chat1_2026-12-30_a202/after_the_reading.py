#!/usr/bin/env python3
"""M206, after the cold reading of A202's draft: three of its points made again (its programs were not opened).
(1) The three mirrors, exactly and not up to sign: what two of them make when done in turn. (2) With two mirrors alone: is every product of an odd
number of them a mirror again? (3) Odd runs: letters backwards, both records over, undone: which two together change nothing, which three?"""
import itertools
def mul(A, B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
E, P, M, N = ((1, 0), (0, 1)), ((0, 1), (1, 0)), ((-1, 1), (0, 1)), ((-1, 0), (0, 1)); neg = lambda A: tuple(tuple(-v for v in r) for r in A); T = lambda A: A[0][0] + A[1][1]
def pw(A, n):
    B = E
    for _ in range(n): B = mul(B, A)
    return B
print("(1) (P N)^2 =", pw(mul(P, N), 2), "| (P M)^3 =", pw(mul(P, M), 3), "| (M N)^k, k up to 50, ever one or minus one:", any(pw(mul(M, N), k) in (E, neg(E)) for k in range(1, 51)), "| any two that commute:", [a + b for (a, x), (b, y) in itertools.combinations((("P", P), ("M", M), ("N", N)), 2) if mul(x, y) == mul(y, x)])
bad = 0
for x, y in ((P, M), (M, N), (P, N)):
    for n in range(1, 12, 2):
        for w in itertools.product((x, y), repeat=n):
            A = E
            for g in w: A = mul(A, g)
            bad += mul(A, A) != E
print("(2) odd products of two mirrors that are no mirror:", bad)
L, F = ((1, 1), (0, 1)), ((1, 1), (1, 0)); c = [0]*5
det = lambda A: A[0][0]*A[1][1] - A[0][1]*A[1][0]; inv = lambda A: tuple(tuple(det(A)*v for v in r) for r in ((A[1][1], -A[0][1]), (-A[1][0], A[0][0])))
for n in range(1, 12):
    for w in itertools.product((L, F), repeat=n):
        H = B = E
        for g in w: H = mul(H, g)
        for g in reversed(w): B = mul(B, g)
        if det(H) > 0: continue
        c[0] += 1; c[1] += T(neg(B)) == T(H); c[2] += T(inv(neg(B))) == T(H); c[3] += T(neg(H)) == T(inv(H)); c[4] += T(B) == T(H)
print("(3) odd runs", c[0], "| records over and backwards has the trace of the run:", c[1], "| and undone as well:", c[2])
