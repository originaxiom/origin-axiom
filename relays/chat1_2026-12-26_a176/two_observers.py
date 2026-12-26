#!/usr/bin/env python3
"""W-R1. Exact: sympy for the small matrices, characters of the group of the moves (24 rotations of the cube, doubled) for many parts."""
from itertools import product, combinations
from fractions import Fraction as Fr
import sympy as sp
I2, X, Y, Z = sp.eye(2), sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])
K = lambda *m: sp.kronecker_product(*m)
half = sp.Rational(1, 2)
def P(s, v): return half * (I2 + v * s)                                  # question s answered v
# E1. their state: coin (first part) and spin (second): (h,down) + (t,down) + (t,up), all alike; h = Z+, t = Z-, down = Z-, up = Z+
h, t = sp.Matrix([1, 0]), sp.Matrix([0, 1]); up, dn = h, t
psi = (K(h, dn) + K(t, dn) + K(t, up)) / sp.sqrt(3)
pr = lambda A, B: sp.simplify((psi.T * K(A, B) * psi)[0])
print("E1  certainties: P(coin h and spin up) =", pr(P(Z, 1), P(Z, 1)),
      "; P(first X- and spin down) =", pr(P(X, -1), P(Z, -1)), "; P(coin t and second X-) =", pr(P(Z, -1), P(X, -1)),
      "; and yet P(first X- and second X-) =", pr(P(X, -1), P(X, -1)))
# E2. the undisturbed state of two: the singlet, and lists (a, b, c) for the first, the opposite for the second
sing = (K(h, t) - K(t, h)) / sp.sqrt(2); ok = True
for A, B in product(range(3), repeat=2):
    for u, v in product((1, -1), repeat=2):
        q = sp.simplify((sing.T * K(P((X, Y, Z)[A], u), P((X, Y, Z)[B], v)) * sing)[0])
        l = Fr(sum(1 for L in product((1, -1), repeat=3) if L[A] == u and -L[B] == v), 8); ok &= sp.Rational(l.numerator, l.denominator) == q
print("E2  lists of answers give all 36 numbers of the undisturbed state:", ok)
# E3. nine questions about both, in three rows and three columns
S = [[K(X, I2), K(I2, X), K(X, X)], [K(I2, Y), K(Y, I2), K(Y, Y)], [K(X, Y), K(Y, X), K(Z, Z)]]
sg = lambda A, B, C: int((A * B * C)[0, 0]); rows = [sg(*S[i]) for i in range(3)]; cols = [sg(*(S[i][j] for i in range(3))) for j in range(3)]
fit = sum(1 for v in product((1, -1), repeat=9) if all(v[3 * i] * v[3 * i + 1] * v[3 * i + 2] == rows[i] for i in range(3)) and all(v[j] * v[j + 3] * v[j + 6] == cols[j] for j in range(3)))
print("E3  rows", rows, "columns", cols, "; lists that fit:", fit)
# the moves on one part: L: a -> a, b -> ba; R: a -> ab, b -> b; the swap. As rotations of the three questions a, b, ab
i, j = sp.I * X, sp.I * Y
def perm(ai, bi):
    out = []
    for m in (ai, bi, ai * bi):
        for n, q in enumerate((i, j, i * j)):
            if sp.simplify(m - q) == sp.zeros(2): out.append((n, 1))
            if sp.simplify(m + q) == sp.zeros(2): out.append((n, -1))
    return tuple(out)
gens = [perm(i, j * i), perm(i * j, j), perm(j, i)]
def mul(g, k): return tuple((g[n][0], g[n][1] * s) for n, s in k)
G, fr = {((0, 1), (1, 1), (2, 1))}, [((0, 1), (1, 1), (2, 1))]
while fr:
    g = fr.pop()
    for k in gens:
        m = mul(k, g)
        if m not in G: G.add(m); fr.append(m)
tr = [sum(s for n, (m, s) in enumerate(g) if m == n) for g in G]
print("moves make", len(G), "rotations; traces on the three questions:", {v: tr.count(v) for v in sorted(set(tr))})
# characters: trace on three = 1 + 2 cos(angle); angle in steps of a quarter turn or a third
ang = {3: Fr(0), 1: Fr(1, 4), 0: Fr(1, 3), -1: Fr(1, 2)}
classes = [(ang[v], tr.count(v) * m, sgn) for v in set(tr) for m, sgn in ((1, 1), (1, -1))]      # doubled group: both lifts
def chi(J2, th, sgn):                                                   # character of the piece of size J2 + 1 (J2 = twice the spin)
    a = sp.pi * sp.Rational(th.numerator, th.denominator); v = sum(sp.cos(a * m) for m in range(-J2, J2 + 1, 2)); return sp.nsimplify(sp.simplify(v)) * (sgn if J2 % 2 else 1)
def norm(J2): return sp.nsimplify(sp.simplify(sum(c * chi(J2, th, s) ** 2 for th, c, s in classes) / 48))
def mults(J2):                                                          # how often each irreducible of the moves sits in the piece: from its norm and the fixed table
    T1 = lambda th, s: chi(2, th, s)
    tab = {"A1": lambda th, s: 1, "T1": T1}
    alt = lambda th, s: -1 if th == Fr(1, 4) or (th == Fr(1, 2) and s == "e") else 1
    return norm(J2)
binom = sp.binomial
f = lambda n, J2: binom(n, (n - J2) // 2) - (binom(n, (n - J2) // 2 - 1) if (n - J2) // 2 > 0 else 0)
def table(n):
    J = list(range(n % 2, n + 1, 2)); return {J2: (int(f(n, J2)), norm(J2)) for J2 in J}
print("E4  two parts, one history: dimension of what every move leaves:", sum(sp.Integer(sum(c * (2 * sp.cos(sp.pi * sp.Rational(th.numerator, th.denominator)) * s) ** 4 for th, c, s in classes) / 48) for _ in (0,)))
for n in (3, 4): print("E5 ", n, "parts: piece (twice its spin): (how often it is there, sum of squares of the kinds inside)", table(n))
print("E6  pieces in which a kind sits more than once (sum of squares above the number of kinds): twice the spin -> sum of squares", {J2: norm(J2) for J2 in range(0, 19)})
