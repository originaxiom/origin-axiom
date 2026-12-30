#!/usr/bin/env python3
"""M206, after THE_OPPOSITE, B2074, B2086 and B2087 were read. Exact.
(1) For every run w of adds L and ticks F: the run read backwards is K w^T K^-1 with K = [[0,1],[1,-1]]. So for an even run it is w^-1 up to names, for an odd
    one minus w^-1: reading backwards is nothing new for even runs, and for odd ones it is the same as turning both records over.
(2) The moves out of three mirrors: add = two, tick = all three, each once; exchange = one.
(3) The space that a history and its opposite have in common (read up to the half-turn): its group is made by x, y, T, h; which signs does it have
    with h -> -1 or T -> -1, records -> 1? The three double covers: the run, minus the run, and the run done twice.
(4) The tick read up to the half-turn, on the round 3-sphere: T = -1 on v1, v2, v3, h = -1 on w, v1. Light waves of matter with a direction: the four
    directions of the sphere's own space (v of the one hand, w of the other) and a single one (B2076; A195's control). Which stand for a state that
    changes its sign under h (s = -1) and for one that does not, in matter's two versions? Which turnings go with T and h?"""
import itertools, sympy as sp
def mul(A, B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
L, F, E = ((1, 1), (0, 1)), ((1, 1), (1, 0)), ((1, 0), (0, 1)); K, Ki = ((0, 1), (1, -1)), ((1, 1), (1, 0)); tr = lambda A: tuple(zip(*A)); S, Si = ((0, 1), (-1, 0)), ((0, -1), (1, 0))
det = lambda A: A[0][0]*A[1][1] - A[0][1]*A[1][0]; ok = [0, 0, 0]
for n in range(1, 13):
    for w in itertools.product((L, F), repeat=n):
        H = E; B = E
        for g in w: H = mul(H, g)
        for g in reversed(w): B = mul(B, g)
        d = det(H); Hi = tuple(tuple(d*v for v in r) for r in ((H[1][1], -H[0][1]), (-H[1][0], H[0][0])))
        ok[0] += 1; ok[1] += B == mul(mul(K, tr(H)), Ki); ok[2] += mul(mul(S, tr(H)), Si) == tuple(tuple(d*v for v in r) for r in Hi)
print("(1) runs:", ok[0], "| backwards = K w^T K^-1:", ok[1], "| w^T = det times w^-1, up to names:", ok[2])
P, M, N = ((0, 1), (1, 0)), ((-1, 1), (0, 1)), ((-1, 0), (0, 1)); print("(2) M N = add:", mul(M, N) == L, "| M N P = tick:", mul(mul(M, N), P) == F, "| each done twice nothing:", all(mul(g, g) == E for g in (P, M, N)))
print("(3) signs with the records at one: h and T are free of each other (h h = 1, h T = T h up to records, T T = 1):", [(h, t) for h in (1, -1) for t in (1, -1)], "-> three beside none: kernel holds T (the run), h T (minus the run), h (the run done twice, read up to h)")
q = sp.symbols('q'); waves = {"v1": (+1, -1, "0"), "v2 + i v3": (+1, 1, "+1"), "v2 - i v3": (+1, 1, "-1"), "w": (-1, -1, "0"), "single": (+1, 1, "0")}   # hand, h, charge under the turning of v2, v3
for ver in (1, -1):
    for s in (1, -1): print(f"(4) version {ver:+d}, state with s = {s:+d}:", [(k, "one hand" if a > 0 else "other hand", c) for k, (a, h, c) in waves.items() if h*s == ver])
a = sp.symbols('a1:7'); G = sp.zeros(4); idx = list(itertools.combinations(range(4), 2))
for t, (i, j) in zip(a, idx): G[i, j] = t; G[j, i] = -t
Tm, hm = sp.diag(-1, -1, -1, 1), sp.diag(-1, 1, 1, -1); sol = sp.solve(list(Tm*G*Tm - G) + list(hm*G*hm - G), a, dict=True)[0]; print("    turnings of the sphere that go with T and h: free", [idx[i] for i, t in enumerate(a) if t not in sol], "(0,1,2 = v1,v2,v3; 3 = w)")
