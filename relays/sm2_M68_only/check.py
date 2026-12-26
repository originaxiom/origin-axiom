#!/usr/bin/env python3
"""M68: what the page says "without" lines 11 and 12, with line 11 as it reads now (matter = products of an even number of letters). Whole numbers. python3 check.py
m letters turned at both special points, or m1 and m2 (the difference is a value of the commutator). A product counts with the turn's sign on it. D even to 30; three sets of charges with sum nothing."""
import itertools
CH = lambda N: [t[:N - 1] + [-sum(t[:N - 1])] for t in ([3, -5, 7, 11, -13, 17, 19, -23, 29], [2, 9, -4, 15, 6, -21, 10, 33, -8], [-1, 8, 12, -7, 25, 3, -16, 5, 14])]
def free(N, A, B, half, top=30):
    out = []; ok = {D: True for D in range(2, top + 1, 2)}
    for x in CH(N):
        s = [0] * (top // 2 + 2)
        for S in range(1 << N):
            k = bin(S).count("1")
            if half == "even" and k % 2: continue
            q = sum(x[i] for i in range(N) if S >> i & 1); w = (-1) ** bin(S & A).count("1") + (-1) ** bin(S & B).count("1")
            for p in range(len(s)): s[p] += w; w *= q
        for D in ok: ok[D] &= all(s[p] == 0 for p in range(D // 2 + 1, -1, -2))
    return [D for D in ok if ok[D]]
def hand(N, A, half, D):                                    # is there a net hand on any charge (opposites: other hand if four divides D)?
    x = CH(N)[0]; c = {}
    for S in range(1 << N):
        if half == "even" and bin(S).count("1") % 2: continue
        q = tuple(int(S >> i & 1) for i in range(N)); m = min(q); q = tuple(a - m for a in q); s = (-1) ** bin(S & A).count("1"); c[q] = c.get(q, 0) + s
    op = lambda q: tuple(max(q) - a for a in q) if any(q) else q
    return any(c[q] - (1 if D % 4 == 0 else -1) * c.get(op(q), 0) != 0 for q in c if any(q))
show = lambda d: "none" if not d else ",".join(map(str, d[:4])) + (" and on" if len(d) > 4 else "")
print("1. the turn the same on every letter (none or all), matter the even products:", {N: show([D for D in free(N, 0, 0, "even") if hand(N, 0, "even", D)]) for N in range(2, 10)})
print("2. line 12 left out: m letters turned at both points, matter the even products; exactly one number of dimensions with a hand for (letters, turned): dimensions")
one = {}
for N in range(2, 10):
    for m in range(0, N + 1):
        A = (1 << m) - 1; d = [D for D in free(N, A, A, "even") if hand(N, A, "even", D)]
        if len(d) == 1: one[N, m] = d[0]
print("  ", one); print("   with an even number turned, as a move of the force asks:", {k: v for k, v in one.items() if k[1] % 2 == 0})
print("3. the page's case, six letters or more with five turned, matter the even products:", {N: show(free(N, 31, 31, "even")) for N in (5, 6, 7, 8)}, "; with all products, as the line stood before:", {N: show([D for D in free(N, 31, 31, "all") if hand(N, 31, "all", D)]) for N in (5, 6, 7, 8)})
print("4. different at the two points (both turned; first alone; second alone), matter the even products, seven letters or fewer, exactly one number:", {(N, b, a, c): d[0] for N in range(3, 8) for b in range(N + 1) for a in range(N + 1 - b) for c in range(a, N + 1 - b - a) if a + c > 0 and (a + c) % 2 == 0 for A, B in (((1 << (b + a)) - 1, ((1 << b) - 1) | (((1 << c) - 1) << (b + a))),) for d in ([D for D in free(N, A, B, "even") if hand(N, A, "even", D) or hand(N, B, "even", D)],) if len(d) == 1})
