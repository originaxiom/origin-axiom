#!/usr/bin/env python3
"""Beside card W-T1, written AFTER its run was seen. Own code, not grow.py's. Which ties hold in T_4, length by length, up to
exchanging the names a, b and undoing every comparison; the worlds of t under 1/t and 1 - t; the letters of the short ties."""
from itertools import product
w4 = [0, 2, 3, 1]
def cmp4(x, y, e):                                                            # T_4 on F_4: x > y = x + w^e (x + y)
    z = x ^ y
    for _ in range(e % 3): z = w4[z]
    return x ^ z
def ties(k):
    for w in product("abAB", repeat=k):                                       # capital = undone
        if w[0] in "bB" or w[-1] in "aA": continue
        if all(w[i] != w[i + 1].swapcase() for i in range(k - 1)): yield "".join(w)
def in4(w):
    y = 0
    for c in reversed(w): y = cmp4(0 if c in "aA" else 1, y, 1 if c.islower() else -1)
    return y == 1
def poly(w):                                                                  # value of w > a - b at a = 0, b = 1, as {power: coeff}
    y = {}
    for c in reversed(w):
        e = 1 if c.islower() else -1; y = {p + e: v for p, v in y.items()}
        if c in "bB": y[0] = y.get(0, 0) + 1; y[e] = y.get(e, 0) - 1
    y[0] = y.get(0, 0) - 1; y = {p: v for p, v in y.items() if v}
    lo, hi = min(y), max(y); s = 1 if y[hi] > 0 else -1
    return tuple(s * y.get(p, 0) for p in range(hi, lo - 1, -1))
def names(w):                                                                 # b = w a  <=>  a = w^-1 b : exchange a, b
    return "".join({"a": "b", "b": "a", "A": "B", "B": "A"}[c.swapcase()] for c in reversed(w))
def undo(w): return w.swapcase()
def cls(w): return min(w, names(w), undo(w), undo(names(w)), key=lambda s: (s.swapcase()))
print("ties up to names and undoing (small letter = done, capital = undone; read from the right)")
for k in range(2, 7):
    C = {}
    for w in ties(k): C.setdefault(cls(w), []).append(w)
    yes = [c for c in C if in4(c)]
    assert all(len({in4(w) for w in v}) == 1 for v in C.values())
    two = [c for c in yes if len(poly(c)) == 3 and abs(poly(c)[0]) == 1 == abs(poly(c)[2])]
    print(f"length {k}: {len(C)} classes, {len(yes)} hold in T_4, {len(two)} of those with two whole-number records", end="")
    print(":", "; ".join(f"{c} {poly(c)}" for c in yes) if k < 5 else "")
# the worlds: a polynomial x^2 - s x + p with p = +-1, 1 - s + p = +-1;  1/t has (s/p, 1/p);  1 - t has (2 - s, 1 - s + p)
S = {(1, 1), (3, 1), (1, -1), (-1, -1)}; seen = set()
for q in sorted(S):
    if q in seen: continue
    o = {q}
    while True:
        n = o | {(s * p, p) for s, p in o} | {(2 - s, 1 - s + p) for s, p in o}
        if n == o: break
        o = n
    seen |= o; print("world (trace, determinant):", sorted(o))
# letters: b = x0 a, x_i = a^i x0 a^-i; a word in a, b becomes a word in the x_i times a power of a
def letters(w):
    s = w + "a" + "".join(c.swapcase() for c in reversed(w)); h = 0; o = []
    def put(i, e):
        if o and o[-1] == (i, -e): o.pop()
        else: o.append((i, e))
    for c in s:
        if c == "a": h += 1
        elif c == "A": h -= 1
        elif c == "b": put(h, 1); h += 1
        else: h -= 1; put(h, -1)
    return o
for n, w in (("sixfold", "ab"), ("golden", "aaB"), ("golden twice", "aBAb"), ("halves", "aB"), ("three records", "aab")):
    print(f"{n:14s} b = {w} > a :  x0 =", " ".join(f"x{i}" + ("" if e == 1 else "'") for i, e in letters(w)))
