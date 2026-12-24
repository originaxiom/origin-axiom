#!/usr/bin/env python3
"""A159, the referee's counterexample made exact. The free group on a, b sits in the braid group on four strands as a normal
subgroup: a = s1 s3', b = s2 a s2'. Conjugating by braids gives moves of (a, b); so any representation of the braid group, cut
down to a, b, has its reading kept by those moves, for every word, by proof and not by a search. Here: which braids do L and R,
checked on the braid group itself by its faithful action on the free group on four letters; and the size of the span of the
3 x 3 and of the 8 x 8 readings, modulo a prime (a lower bound over the rationals, so a full span is proved)."""
from itertools import product
def red(w):
    o = []
    for g in w:
        if o and o[-1] == -g: o.pop()
        else: o.append(g)
    return tuple(o)
def art(i, e):                                                  # Artin's action of s_i^e on x1..x4
    f = {k: (k,) for k in (1, 2, 3, 4)}
    if e == 1: f[i], f[i + 1] = (i, i + 1, -i), (i,)
    else: f[i], f[i + 1] = (i + 1,), (-(i + 1), i, i + 1)
    return f
def after(f, g): return {k: red([y for x in g[k] for y in (f[x] if x > 0 else tuple(-z for z in reversed(f[-x])))]) for k in g}
def braid(w):                                                   # w: list of +-1, +-2, +-3
    r = {k: (k,) for k in (1, 2, 3, 4)}
    for g in w: r = after(r, art(abs(g), 1 if g > 0 else -1))
    return tuple(sorted(r.items()))
inv = lambda w: [-g for g in reversed(w)]
a = [1, -3]; b = [2] + a + [-2]
same = lambda u, v: braid(u) == braid(v)
assert same([1, 2, 1], [2, 1, 2]) and same([1, 3], [3, 1]) and not same([1, 2], [2, 1])
W = {"".join(w): sum(({"a": a, "b": b, "A": inv(a), "B": inv(b)}[c] for c in w), []) for n in range(1, 4) for w in product("abAB", repeat=n)}
nm = lambda x: next((k for k, v in W.items() if same(x, v)), "?")
for g in (1, 2, 3): print(f"s{g}: a -> {nm([g] + a + [-g])}, b -> {nm([g] + b + [-g])}")
p = 1000003
def mm(A, B): return [[sum(x * y for x, y in zip(r, c)) % p for c in zip(*B)] for r in A]
def mi(A):
    n = len(A); M = [r[:] + [int(i == j) for j in range(n)] for i, r in enumerate(A)]
    for c in range(n):
        q = next(r for r in range(c, n) if M[r][c]); M[c], M[q] = M[q], M[c]; d = pow(M[c][c], -1, p); M[c] = [x * d % p for x in M[c]]
        for r in range(n):
            if r != c and M[r][c]: f = M[r][c]; M[r] = [(x - f * y) % p for x, y in zip(M[r], M[c])]
    return [r[n:] for r in M]
def rank(vs):
    piv = {}
    for v in vs:
        for c in range(len(v)):
            if not v[c]: continue
            if c in piv: f = v[c]; v = [(x - f * y) % p for x, y in zip(v, piv[c])]
            else: d = pow(v[c], -1, p); piv[c] = [x * d % p for x in v]; break
    return len(piv)
t = 2
s1 = [[-t, 1, 0], [0, 1, 0], [0, 0, 1]]; s2 = [[1, 0, 0], [t, -t, 1], [0, 0, 1]]; s3 = [[1, 0, 0], [0, 1, 0], [0, t, -t]]
A = mm(s1, mi(s3)); B = mm(mm(s2, A), mi(s2)); g3 = {"a": A, "b": B, "A": mi(A), "B": mi(B)}
kr = lambda X, Y: [[x * y % p for x in r for y in s] for r in X for s in Y]
g9 = {k: kr(v, [list(r) for r in zip(*mi(v))]) for k, v in g3.items()}
def span(g, n, L):
    out = []; I = [[int(i == j) for j in range(n)] for i in range(n)]; lay = [("", I)]
    for _ in range(L + 1):
        out += [sum(m, []) for _, m in lay]
        lay = [(w + c, mm(m, g[c])) for w, m in lay for c in g if not w or w[-1] != c.swapcase()]
    return rank(out)
r3, r9 = span(g3, 3, 4), span(g9, 9, 4)
print("t = 2: span of the 3 x 3 reading", r3, "of 9 | span of it with its dual", r9, "= 1 + 64, so its part without the constant spans all 8 x 8 matrices:", r9 == 65)
