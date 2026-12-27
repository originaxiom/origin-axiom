#!/usr/bin/env python3
"""Is the count by letters the number of crossings? Two rings of l and r, crossing counted with lines in the plane: all images of the one line under the group that separate the ends of the other, one round of it. No letters are used but to make the group. python3 check.py"""
import math, itertools
L, R, S = (1, 1, 0, 1), (1, 0, 1, 1), (0, -1, 1, 0); mul = lambda a, b: (a[0]*b[0]+a[1]*b[2], a[0]*b[1]+a[1]*b[3], a[2]*b[0]+a[3]*b[2], a[2]*b[1]+a[3]*b[3]); inv = lambda a: (a[3], -a[1], -a[2], a[0]); norm = lambda a: a if a > (0, 0, 0, 0) else tuple(-x for x in a)
def word(w):
    m = (1, 0, 0, 1)
    for c in w: m = mul(m, L if c == "l" else R)
    return m
def ends(m): a, b, c, d = m; s = math.sqrt((a + d) ** 2 - 4); return (a - d + s) / (2 * c), (a - d - s) / (2 * c)      # the end it goes to, the end it comes from
def group(depth):
    seen = {(1, 0, 0, 1)}; front = list(seen)
    for _ in range(depth):
        new = []
        for g in front:
            for s in (L, inv(L), S):
                h = norm(mul(g, s))
                if h not in seen: seen.add(h); new.append(h)
        front = new
    return seen
def cross_plane(u, v, G):
    A, B = word(u), word(v); p, q = ends(A); lam = ((A[0] + A[3] + math.sqrt((A[0] + A[3]) ** 2 - 4)) / 2) ** 2; got = set()
    for g in G:
        C = mul(mul(g, B), inv(g))
        if C[2] == 0: continue
        x, y = ends(C); f = lambda t: (t - q) / (t - p)
        if abs(x - p) < 1e-9 or abs(y - p) < 1e-9: continue
        a, b = f(x), f(y)
        if a * b < 0: h = .5 * math.log(-a * b); k = h / math.log(lam); fr = (k + 1e-7) % 1; got.add((a > 0, round(fr, 4) % 1, round(math.log(-a / b), 4)))   # from which side, where, and at what slope
    return len(got)
def go(u, v): n = len(u) * len(v) + 2; return sum(1 for i in range(len(u)) for j in range(len(v)) if u[i] == "l" and v[j] == "r" for k in [next((k for k in range(1, n) if u[(i + k) % len(u)] != v[(j + k) % len(v)]), None)] if k and u[(i + k) % len(u)] == "r")
back = lambda w: w[::-1].translate(str.maketrans("lr", "rl")); letters = lambda u, v: (go(u, v), go(u, back(v)))
if __name__ == "__main__":
    G = {d: group(d) for d in (13, 16)}; W = ["lr", "llr", "lrr", "llrr", "lllr", "llrlr", "llrrlr"]
    for u, v in itertools.combinations_with_replacement(W, 2): a, b = letters(u, v); p = [cross_plane(u, v, G[d]) for d in G]; print(u, v, "in the plane, two depths:", p, "; by letters 2 (%d + %d)" % (a, b), "the same" if p == [2 * (a + b)] * 2 else "NOT the same")
