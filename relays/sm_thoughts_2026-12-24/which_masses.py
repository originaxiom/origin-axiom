"""WHAT_THE_FORCE_CANNOT_GIVE.md, theorem 1: the force seen along a turned history as the thing that gives mass. For every set of matter fields made of products of six letters (each a multiplet of SU(6)), and for the spinor of SO(11): how many families, and which kinds get a mass? Exact ranks over whole numbers. No data. python3 which_masses.py"""
import itertools
from fractions import Fraction as F
colour, weak, six = (0, 1, 2), (3, 4), 5; a = 4                                             # the turn takes the first five letters over and leaves the sixth; the sign sits on 3 and 4; the doublet's value joins letter 4 with the sixth
def five(P): return tuple(x for x in P if x != six)
def cw(P): return sum(x in colour for x in P), sum(x in weak for x in P)
EVEN = {(1, 1): "Q", (2, 0): "u", (0, 2): "e", (2, 2): "d", (3, 1): "L", (0, 0): "n"}
def light(P):
    """the light state that a product leaves, written as a state of the one hand: what the turn leaves stands as it is, what it takes over stands with the other hand, that is as its opposite"""
    c, w = cw(five(P)); return EVEN[(c, w)] if (c + w) % 2 == 0 else EVEN[(3 - c, 2 - w)]
def hop(P):
    """letter 4 for the sixth or back, with the sign that anticommuting letters give"""
    if (a in P) == (six in P): return None
    x, y = (a, six) if a in P else (six, a); i = P.index(x); rest = P[:i] + P[i + 1:]; Q = tuple(sorted(rest + (y,))); return Q, (-1) ** (i + Q.index(y))
def rank(M):
    M = [[F(x) for x in r] for r in M]; r = 0
    for c in range(len(M[0]) if M else 0):
        k = next((i for i in range(r, len(M)) if M[i][c]), None)
        if k is None: continue
        M[r], M[k] = M[k], M[r]
        for i in range(r + 1, len(M)):
            if M[i][c]: f = M[i][c] / M[r][c]; M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
    return r
def study(fields):
    """fields: how often each multiplet of k letters is there, k = 0 to 6 (no field is its own opposite here; a field that is stands for half of it)"""
    S = [(k, j, P) for k, m in fields.items() for j in range(m) for P in itertools.combinations(range(6), k)]; ix = {s: i for i, s in enumerate(S)}; n = {x: sum(light(P) == x for _, _, P in S) for x in "QudLen"}
    fam = {n["Q"] // 6, n["u"] // 3, n["d"] // 3, n["L"] // 2, n["e"]}; out = {}
    for pair, size in (("Qu", 3), ("Qd", 3), ("Le", 1), ("Ln", 1)):
        rows = [s for s in S if light(s[2]) == pair[0]]; cols = [s for s in S if light(s[2]) == pair[1]]; M = [[0] * len(cols) for _ in rows]; ci = {s: i for i, s in enumerate(cols)}
        for i, (k, j, P) in enumerate(rows):
            h = hop(P)
            if h and (k, j, h[0]) in ci: M[i][ci[(k, j, h[0])]] = h[1]
        out[pair[1]] = rank(M) // size if rows and cols else 0
    return fam, n["n"], out
odd_ok = 0; seen = {}
for m in itertools.product(range(4), repeat=7):
    if 0 < sum(m) <= 5:
        fam, neutral, got = study(dict(enumerate(m)))
        if len(fam) == 1 and fam != {0}: N = fam.pop(); seen.setdefault(N, set()).add((got["u"], got["d"], got["e"])); odd_ok += N % 2 and got["u"] == N
print("sets of up to five multiplets of six letters that leave whole families: by the number of families, (u-kinds, d-kinds, e-kinds with a mass from the force):")
for N in sorted(seen): print("  %d famil%s: %s" % (N, "y" if N == 1 else "ies", sorted(seen[N])))
print("sets with an odd number of families in which every u-kind has a mass:", odd_ok)
