#!/usr/bin/env python3
"""M119: the distance of three, tried; and do three digits reach every CLASS of determinant minus one modulo n, where they do not reach every matrix? python3 three.py"""
from itertools import product
def powers(m, k):
    out = set()
    for r in range(1, m):
        if m % r == 0: out |= {w*(m//r) for w in product(range(k), repeat=r)}
    return list(out)
for m, k in ((3,5), (5,5), (9,3), (15,2), (21,2), (4,3), (6,2)):
    P = powers(m, k); d = min(sum(a != b for a, b in zip(x, y)) for i, x in enumerate(P) for y in P[:i]); print(f"length {m:2d}, {k} letters, {len(P):4d} proper powers: least distance {d}")
mul = lambda A, B, n: ((A[0]*B[0]+A[1]*B[2])%n, (A[0]*B[1]+A[1]*B[3])%n, (A[2]*B[0]+A[3]*B[2])%n, (A[2]*B[1]+A[3]*B[3])%n)
inv = lambda A, n: (lambda e: ((A[3]*e)%n, (-A[1]*e)%n, (-A[2]*e)%n, (A[0]*e)%n))(A[0]*A[3]-A[1]*A[2])          # determinant plus or minus one
def spread(S, n):                                         # all that the set reaches by changes of names
    G = [(1,1,0,1), (1,0,1,1), (0,1,1,0)]; seen = set(S); st = list(S)
    while st:
        A = st.pop()
        for g in G:
            B = mul(mul(g, A, n), inv(g, n), n)
            if B not in seen: seen.add(B); st.append(B)
    return seen
print("\n  n   matrices of det -1   by three digits   their classes cover   one digit's classes cover")
for n in range(2, 19):
    D = lambda a: (a % n, 1, 1, 0); allm = sum((a*d-b*c+1) % n == 0 for a in range(n) for b in range(n) for c in range(n) for d in range(n))
    T = {mul(mul(D(a), D(b), n), D(c), n) for a in range(n) for b in range(n) for c in range(n)}
    print(f"{n:3d} {allm:12d} {len(T):18d} {len(spread(T, n)):18d} {'all' if len(spread(T, n)) == allm else 'NOT':>5s} {len(spread({D(a) for a in range(n)}, n)):14d}")
