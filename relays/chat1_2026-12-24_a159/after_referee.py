#!/usr/bin/env python3
"""After the referee of A159: own check of the points that change what may be said. Exact fractions, standard library."""
from fractions import Fraction as F
from itertools import product, permutations
# --- R1: which extensions of the four by a sign does T_4's own turn keep?  They are the quadratic forms on F_2^2 -------------
V = list(product((0, 1), repeat=2))
forms = {(a, b, c): tuple((a * x + b * y + c * x * y) % 2 for x, y in V) for a, b, c in product((0, 1), repeat=3)}
maps = [m for m in product((0, 1), repeat=4) if (m[0] * m[3] - m[1] * m[2]) % 2]
app = lambda m, v: ((m[0] * v[0] + m[1] * v[1]) % 2, (m[2] * v[0] + m[3] * v[1]) % 2)
kept = lambda m: {k for k, q in forms.items() if all(q[V.index(app(m, v))] == q[V.index(v)] for v in V)}
turn = (0, 1, 1, 1); assert app(turn, app(turn, app(turn, (1, 0)))) == (1, 0)
allk = set(forms)
for m in maps: allk &= kept(m)
print("R1 forms a x + b y + c x y kept by the turn of order three:", sorted(kept(turn)), "| kept by all six maps:", sorted(allk))
# --- R3: the 3 x 3 family --------------------------------------------------------------------------------------------------
def mm(A, B): return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))) for i in range(len(A)))
def inv(A):
    n = len(A); M = [list(map(F, r)) + [F(int(i == j)) for j in range(n)] for i, r in enumerate(A)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c]); M[c], M[p] = M[p], M[c]; d = M[c][c]; M[c] = [x / d for x in M[c]]
        for r in range(n):
            if r != c and M[r][c]: f = M[r][c]; M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return tuple(tuple(r[n:]) for r in M)
def burau(t):
    t = F(t); o, z = F(1), F(0)
    s1 = ((-t, o, z), (z, o, z), (z, z, o)); s2 = ((o, z, z), (t, -t, o), (z, z, o)); s3 = ((o, z, z), (z, o, z), (z, t, -t))
    assert mm(mm(s1, s2), s1) == mm(mm(s2, s1), s2) and mm(mm(s2, s3), s2) == mm(mm(s3, s2), s3) and mm(s1, s3) == mm(s3, s1)
    a = mm(s1, inv(s3)); return (s1, s2, s3), a, mm(mm(s2, a), inv(s2))
tr = lambda A: sum(A[i][i] for i in range(len(A)))
def word(w, a, b):
    g = {"a": a, "b": b, "A": inv(a), "B": inv(b)}; X = tuple(tuple(F(int(i == j)) for j in range(len(a))) for i in range(len(a)))
    for c in w: X = mm(X, g[c])
    return X
def rank(vs):
    piv = {}
    for v in vs:
        v = list(v)
        for c in range(len(v)):
            if not v[c]: continue
            if c in piv: f = v[c]; v = [x - f * y for x, y in zip(v, piv[c])]
            else: f = v[c]; piv[c] = [x / f for x in v]; break
    return len(piv)
W = ["".join(w) for n in range(5) for w in product("abAB", repeat=n) if all(w[i] != w[i + 1].swapcase() for i in range(n - 1))]
sub = {"L": {"a": "a", "b": "ab"}, "R": {"a": "ab", "b": "b"}, "swap": {"a": "b", "b": "a"}, "both undone": {"a": "A", "b": "B"}}
def image(m, w):
    s = sub[m]; return "".join(s[c] if c.islower() else s[c.lower()][::-1].swapcase() for c in w)
for t in (F(2), F(3), F(1), F(-1)):
    _, a, b = burau(t); c = word("abAB", a, b); T = {w: tr(word(w, a, b)) for w in W}
    keeps = {m: all(tr(word(image(m, w), a, b)) == T[w] for w in W) for m in sub}
    _, a1, b1 = burau(1 / t); flip = all(tr(word(image("swap", w), a, b)) == tr(word(w, a1, b1)) for w in W)
    adj = {m: all(tr(word(image(m, w), a, b)) * tr(word(image(m, w[::-1].swapcase()), a, b)) == T[w] * T[w[::-1].swapcase()] for w in W) for m in sub}
    n = rank([sum(word(w, a, b), ()) for w in W])
    print(f"R3 t = {t}: trace of a {T['a']}, of the commutator {tr(c)}; a number: {all(c[i][j] == (c[0][0] if i == j else 0) for i in range(3) for j in range(3))};"
          f" span {n} of 9; kept by {[m for m in keeps if keeps[m]]}; the swap gives 1/t: {flip}; with its dual kept by {[m for m in adj if adj[m]]}")
_, a, b = burau(1); print("   t = 1: a, b, ab have order two and commute:", all(word(w * 2, a, b) == word("", a, b) for w in ("a", "b", "ab")), mm(a, b) == mm(b, a))
_, a, b = burau(-1); n = 1; X = a
print("   t = -1: a unipotent:", rank([sum((tuple(x - (i == j) for j, x in enumerate(r)) for i, r in enumerate(a)), ())]) if False else
      word("a", a, b), word("b", a, b))
# --- R6: what the 8 things do by comparison alone -----------------------------------------------------------------------------
P = [v for v in product(range(3), repeat=2) if v != (0, 0)]
cmpr = lambda v: tuple(P.index(((w[0] + (v[0] * w[1] - v[1] * w[0]) * v[0]) % 3, (w[1] + (v[0] * w[1] - v[1] * w[0]) * v[1]) % 3)) for w in P)
mul = lambda p, q: tuple(p[i] for i in q); e = tuple(range(8)); G = [e]
for x in G:
    for v in P:
        y = mul(cmpr(v), x)
        if y not in G: G.append(y)
neg = tuple(P.index(((-w[0]) % 3, (-w[1]) % 3)) for w in P)
fam = {frozenset(h for h in G if mul(g, h) == mul(h, g)) for g in G if g not in (e, neg)}
print("R6 products of comparisons on the 8 things:", len(G), "| families of acts that commute:", sorted(map(len, fam)),
      "| two of them share only 1 and the sign:", all(len(x & y) == 2 for x in fam for y in fam if x != y))
com = [p for p in permutations(range(8)) if all(mul(p, g) == mul(g, p) for g in [x for x in G if mul(mul(x, x), mul(x, x)) == e])]
print("   permutations that commute with every step of order four:", len(com), "| of these made by comparison:", len(set(com) & set(G)))
# --- R5: all acts of all histories added ---------------------------------------------------------------------------------------
print("R5 the sum over a group that holds -1 is zero: each act is there with its negative:", all(mul(neg, g) in G for g in G))
