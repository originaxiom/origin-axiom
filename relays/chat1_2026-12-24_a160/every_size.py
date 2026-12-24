#!/usr/bin/env python3
"""Card W-P2. The 3 x 3 family (Burau, four strands) and its 8 x 8 companion: the end loop, the cusp, unitarity, what every move
keeps. Exact: rationals, Gaussian rationals, and a prime field that holds the sixth roots of one. Standard library."""
import sys
from fractions import Fraction as F
from itertools import product
bad = []
def say(n, ok, t):
    print(("ok   " if ok else "FAIL ") + n + ": " + t)
    if not ok: bad.append(n)
class G:                                                                    # Gaussian rationals
    __slots__ = ("x", "y")
    def __init__(s, x, y=0): s.x, s.y = F(x), F(y)
    def __add__(s, o): o = g(o); return G(s.x + o.x, s.y + o.y)
    __radd__ = __add__
    def __neg__(s): return G(-s.x, -s.y)
    def __sub__(s, o): return s + (-g(o))
    def __rsub__(s, o): return g(o) - s
    def __mul__(s, o): o = g(o); return G(s.x * o.x - s.y * o.y, s.x * o.y + s.y * o.x)
    __rmul__ = __mul__
    def inv(s): n = s.x ** 2 + s.y ** 2; return G(s.x / n, -s.y / n)
    def __truediv__(s, o): return s * g(o).inv()
    def __rtruediv__(s, o): return g(o) * s.inv()
    def __eq__(s, o): o = g(o); return s.x == o.x and s.y == o.y
    def __bool__(s): return bool(s.x or s.y)
    def conj(s): return G(s.x, -s.y)
def g(o): return o if isinstance(o, G) else G(o)
P = 1000003 if 1000003 % 6 == 1 else 1000033
while P % 6 != 1 or any(P % q == 0 for q in range(2, int(P ** .5) + 1)): P += 1
class M:                                                                    # the prime field
    __slots__ = ("v",)
    def __init__(s, v): s.v = v % P
    def __add__(s, o): return M(s.v + m(o).v)
    __radd__ = __add__
    def __neg__(s): return M(-s.v)
    def __sub__(s, o): return M(s.v - m(o).v)
    def __rsub__(s, o): return M(m(o).v - s.v)
    def __mul__(s, o): return M(s.v * m(o).v)
    __rmul__ = __mul__
    def __truediv__(s, o): return M(s.v * pow(m(o).v, -1, P))
    def __rtruediv__(s, o): return M(m(o).v * pow(s.v, -1, P))
    def __eq__(s, o): return s.v == m(o).v
    def __bool__(s): return s.v != 0
def m(o): return o if isinstance(o, M) else M(o)
def mm(A, B): return [[sum((r[k] * B[k][j] for k in range(1, len(B))), r[0] * B[0][j]) for j in range(len(B[0]))] for r in A]
def eye(n): return [[1 if i == j else 0 for j in range(n)] for i in range(n)]
def mi(A, one):
    n = len(A); W = [[x * one for x in r] + [one * int(i == j) for j in range(n)] for i, r in enumerate(A)]
    for c in range(n):
        q = next(r for r in range(c, n) if W[r][c]); W[c], W[q] = W[q], W[c]; d = W[c][c]; W[c] = [x / d for x in W[c]]
        for r in range(n):
            if r != c and W[r][c]: f = W[r][c]; W[r] = [x - f * y for x, y in zip(W[r], W[c])]
    return [r[n:] for r in W]
def null(rows, n, one):
    piv = {}
    for v in rows:
        v = list(v)
        for c in range(n):
            if not v[c]: continue
            if c in piv: f = v[c]; v = [x - f * y for x, y in zip(v, piv[c])]
            else: d = v[c]; piv[c] = [x / d for x in v]; break
    for c in sorted(piv, reverse=True):
        for e in piv:
            if e != c and piv[e][c]: f = piv[e][c]; piv[e] = [x - f * y for x, y in zip(piv[e], piv[c])]
    out = []
    for fr in (c for c in range(n) if c not in piv):
        z = [one * 0] * n; z[fr] = one
        for c in piv: z[c] = -piv[c][fr]
        out.append(z)
    return len(piv), out
def burau(t, one):
    s1 = [[-t, one, one * 0], [one * 0, one, one * 0], [one * 0, one * 0, one]]
    s2 = [[one, one * 0, one * 0], [t, -t, one], [one * 0, one * 0, one]]
    s3 = [[one, one * 0, one * 0], [one * 0, one, one * 0], [one * 0, t, -t]]
    a = mm(s1, mi(s3, one)); return a, mm(mm(s2, a), mi(s2, one))
tr = lambda A: sum((A[i][i] for i in range(1, len(A))), A[0][0])
def gens(a, b, one): return {"a": a, "b": b, "A": mi(a, one), "B": mi(b, one)}
def word(w, gs, one):
    X = [[x * one for x in r] for r in eye(len(gs["a"]))]
    for c in w: X = mm(X, gs[c])
    return X
def words(L): return ["".join(w) for n in range(L + 1) for w in product("abAB", repeat=n) if all(w[i] != w[i + 1].swapcase() for i in range(n - 1))]
def span(gs, one, L):
    n = len(gs["a"]); return null([sum(word(w, gs, one), []) for w in words(L)], n * n, one)[0]
SUB = {"L": {"a": "a", "b": "ab"}, "R": {"a": "ab", "b": "b"}, "swap": {"a": "b", "b": "a"}}
def moved(k, w): s = SUB[k]; return "".join(s[c] if c.islower() else s[c.lower()][::-1].swapcase() for c in w)
def kept(gs, one, L=4): return [k for k in SUB if all(tr(word(moved(k, w), gs, one)) == tr(word(w, gs, one)) for w in words(L))]
def companion(gs, one):                                                     # X -> g X g^-1 on 3 x 3 matrices of trace zero
    E = [(i, j) for i in range(3) for j in range(3) if (i, j) != (2, 2)]; out = {}
    for k, h in gs.items():
        hi = mi(h, one); cols = []
        for i, j in E:
            X = [[one * 0] * 3 for _ in range(3)]; X[i][j] = one
            if i == j: X[2][2] = -one
            Y = mm(mm(h, X), hi); cols.append([Y[p][q] for p, q in E])
        out[k] = [list(r) for r in zip(*cols)]
    return out
print("the end loop of the 3 x 3 family")
ok = True
for t in [F(p, q) for p in range(2, 16) for q in (1, 7)] + [F(-3), F(-5, 2)]:
    a, b = burau(t, F(1)); c = word("abAB", gens(a, b, F(1)), F(1)); u, v = t ** 2, t ** -4
    c2 = mm(c, c); e1 = tr(c); e2 = (e1 ** 2 - tr(c2)) / 2
    ok &= e1 == 2 * u + v and e2 == u * u + 2 * u * v and word("abABabAB", gens(a, b, F(1)), F(1)) == c2
say("C1", ok, "trace and second trace are those of t^2, t^2, t^-4 at 30 rational t (both sides have low degree in t, so always); "
    "all three are equal exactly when t^6 = 1")
z = next(x for x in range(2, 200) if pow(x, (P - 1) // 2, P) != 1 and pow(x, (P - 1) // 3, P) != 1); w6 = pow(z, (P - 1) // 6, P); one = M(1)
def report(name, t):
    a, b = burau(M(t), one); gs = gens(a, b, one); c = word("abAB", gs, one); lam = M(t) * M(t)
    N = [[c[i][j] - (lam if i == j else 0) for j in range(3)] for i in range(3)]
    num = not any(x for r in N for x in r); N3 = mm(mm(N, N), N); cusp = not any(x for r in N3 for x in r)
    s = span(gs, one, 5); k = kept(gs, one); q = companion(gs, one); s8 = span(q, one, 4)
    d = word("abAB", q, one); D = [[d[i][j] - (1 if i == j else 0) for j in range(8)] for i in range(8)]; X = D
    for _ in range(7): X = mm(X, D)
    c8 = not any(x for r in X for x in r); k8 = kept(q, one, 3) if s8 == 64 else "-"
    print(f"     {name}: span {s} of 9, one eigenvalue {cusp}, the end loop a number {num}, trace of a = 0: {not tr(a)}, kept by {k}"
          f" | 8 x 8: span {s8} of 64, one eigenvalue {c8}, kept by {k8}")
    return s, cusp, num, k, s8, c8, k8
r1, rm = report("t = 1", 1), report("t = -1", -1); r6 = report("t a primitive sixth root", w6); r3 = report("t a primitive cube root", w6 * w6)
rg = report("t = 5, no root", 5)
say("C2", r1[0] < 9 and rm[0] < 9 and r1[2] and rm[2] and r6[0] == 9 and r6[2], "at 1 and -1 order does not matter; at a sixth root the end loop is a number, clock and shift")
say("C3a", r3[0] == 9 and r3[1] and not r3[2], "at a cube root: irreducible, a cusp, the end loop not a number (so not unitary for any positive form)")
say("C4", r3[4] == 64 and r3[5] and r3[6] == ["L", "R", "swap"] and rg[4] == 64 and not rg[5], "the 8 x 8 reading at a cube root is irreducible, has a cusp and is kept by L, R and the swap")
print("positive forms on the unit circle")
def form(t):
    a, b = burau(t, G(1)); rows = []
    for h in (a, b):                                                        # h^* H h = H
        for i in range(3):
            for j in range(3):
                r = [G(0)] * 9
                for k in range(3):
                    for l in range(3): r[3 * k + l] = r[3 * k + l] + h[k][i].conj() * h[l][j]
                r[3 * i + j] = r[3 * i + j] - 1; rows.append(r)
    rk, ns = null(rows, 9, G(1)); assert len(ns) == 1
    H = [ns[0][3 * i:3 * i + 3] for i in range(3)]; p = next(H[i][i] for i in range(3) if H[i][i]); H = [[x / p for x in r] for r in H]
    assert all(H[i][j] == H[j][i].conj() for i in range(3) for j in range(3))
    d1 = H[0][0]; d2 = H[0][0] * H[1][1] - H[0][1] * H[1][0]
    d3 = sum((H[0][i] * (H[1][(i + 1) % 3] * H[2][(i + 2) % 3] - H[1][(i + 2) % 3] * H[2][(i + 1) % 3]) for i in range(3)), G(0))
    return [float(d.x) for d in (d1, d2, d3)]
f1, f2 = form(G(F(3, 5), F(4, 5))), form(G(F(-3, 5), F(4, 5)))
say("C5", all(x > 0 for x in f1) and not all(x > 0 for x in f2), f"corner determinants of the one kept form: at (3+4i)/5 {f1}, at (-3+4i)/5 {f2}")
print("clock and shift, size n: which z = exp(2 pi i k / n) of full order the swap keeps:",
      {n: [k for k in range(1, n + 1) if all((k * d) % n for d in range(1, n)) and (2 * k) % n == 0] for n in range(1, 9)})
print("\nRESULT:", "all hold" if not bad else "failed: " + ", ".join(bad)); sys.exit(1 if bad else 0)
