#!/usr/bin/env python3
"""Beside card W-T1, second thought after the run, expectations written here before this script was run:
 S1 a structure that obeys the first two ties at once (a b > a = b and a a b' > a = b) has 8 things: T_4 with its sign. By hand:
    x2 = x0' x1 and x2 = x1 x0 give x0 x1 x0 = x1 and x1 x0 x1 = x0, the quaternion group. (0.95)
 S2 each tie that holds in T_4 reaches, among the 8, either b or the other thing above b. Both happen, so all ties of T_4 at
    once give T_4 back without its sign. (0.95; it follows from way 2.) The first tie of the other kind has length 4. (0.5)
Exact, standard library."""
from itertools import product
from collections import Counter
# the 8: nonzero pairs modulo 3, v > w = w + det(v, w) v
def cmp8(v, w, e): d = e * (v[0] * w[1] - v[1] * w[0]); return ((w[0] + d * v[0]) % 3, (w[1] + d * v[1]) % 3)
neg = lambda v: (-v[0] % 3, -v[1] % 3)
a, b = (1, 0), (0, 1)
def go(w, y=a):
    for c in reversed(w): y = cmp8(a if c in "aA" else b, y, 1 if c.islower() else -1)
    return y
def ties(k):
    for w in product("abAB", repeat=k):
        if w[0] in "bB" or w[-1] in "aA": continue
        if all(w[i] != w[i + 1].swapcase() for i in range(k - 1)): yield "".join(w)
# S1: closure by rewriting in the group of 2 x 2 matrices modulo 3, and the size bound by coset enumeration over words
def quaternion_order():
    """the group <x, y | xyx = y, yxy = x>: enumerate by Todd-Coxeter over the trivial subgroup"""
    rel = ["xyxY", "yxyX"]; T = [{}]; par = [0]
    def f(i):
        while par[i] != i: i = par[i]
        return i
    def join(i, j):
        st = [(i, j)]
        while st:
            i, j = st.pop(); i, j = f(i), f(j)
            if i == j: continue
            i, j = min(i, j), max(i, j); par[j] = i
            for c, k in list(T[j].items()):
                k = f(k)
                if c in T[i]: st.append((T[i][c], k))
                else: T[i][c] = k
                if c.swapcase() in T[k]: st.append((T[k][c.swapcase()], i))
                else: T[k][c.swapcase()] = i
    def st(i, c):
        i = f(i)
        if c not in T[i]:
            T.append({c.swapcase(): i}); par.append(len(T) - 1); T[i][c] = len(T) - 1
        return f(T[i][c])
    i = 0
    while i < len(T) and len(T) < 5000:
        if f(i) == i:
            for r in rel:
                j = i
                for c in r: j = st(j, c)
                join(i, j)
            if f(i) == i:
                for c in "xyXY": st(i, c)
        i += 1
    return sum(f(i) == i for i in range(len(T))), i == len(T)
print("S1: group of the differences under both ties, order and finished:", quaternion_order(),
      "| both ties hold for one pair among the 8:", go("ab") == b and go("aaB") == b or (go("ab"), go("aaB")))
for k in range(2, 9):
    c = Counter()
    ex = []
    for w in ties(k):
        y = go(w)
        if y == go("ab"): c["same"] += 1
        elif y == neg(go("ab")):
            c["other"] += 1; ex.append(w)
    print(f"length {k}: reach b {c['same']}, reach the other thing above b {c['other']}", ex[:4])
