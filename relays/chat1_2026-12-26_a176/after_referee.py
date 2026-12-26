#!/usr/bin/env python3
"""W-R1 after its referee. Exact. 1. How often a kind sits in a piece, for up to twenty parts with the exchange a move. 2. The joint reading a x a x ...,
b x b x ... 3. Their thought experiment with the observers' records put in: four parts."""
import sympy as sp
from itertools import product
r2 = sp.sqrt(2); cl = [(1, 2), (1, -2), (6, 0), (8, 1), (8, -1), (6, r2), (6, -r2), (12, 0)]
def U(n):
    out = []
    for _, x in cl:
        a, b = sp.Integer(1), sp.sympify(x)
        for _ in range(n): a, b = b, sp.expand(x * b - a)
        out.append(a)
    return out
sg = [1, 1, 1, 1, 1, -1, -1, -1]; T1, E1, G = U(2), U(1), U(3)
irr = {"A1": [1] * 8, "A2": sg, "T1": T1, "T2": [s * t for s, t in zip(sg, T1)], "E": [2, 2, 2, -1, -1, 0, 0, 0], "D": E1, "D'": [s * t for s, t in zip(sg, E1)], "G": G}
ip = lambda u, v: sp.nsimplify(sp.expand(sum(s * p * q for (s, _), p, q in zip(cl, u, v)) / sp.Integer(48)))
assert all(ip(irr[a], irr[b]) == (a == b) for a in irr for b in irr)
worst = {}
for n in range(1, 21):
    m = {}
    for J in range(n % 2, n + 1, 2):
        for k, c in irr.items():
            q = ip(U(J), c)
            if q: m[J, k] = q
    worst[n] = max(m.values())
print("exchange a move; parts -> largest number of times a kind sits in a piece:", worst)
X, Z = sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[1, 0], [0, -1]]); Y = sp.Matrix([[0, -sp.I], [sp.I, 0]]); K = sp.kronecker_product
for n in range(1, 7):
    A, B = K(*[sp.I * X] * n) if n > 1 else sp.I * X, K(*[sp.I * Y] * n) if n > 1 else sp.I * Y; one = sp.eye(2 ** n)
    if A * B == B * A:
        c = {(u, v): sp.trace((one + u * A) * (one + v * B)) / 4 for u, v in product((1, -1), repeat=2)}
        print(n, "parts, joint reading: the records commute; the four readings of size one, how often:", c)
    else: print(n, "parts, joint reading: a a = b b =", (A * A)[0, 0], ", a b = - b a:", A * B == -B * A, "-> the common point,", 2 ** (n - 1), "times")
h, t = sp.Matrix([1, 0]), sp.Matrix([0, 1])
psi = (K(h, h, t, t) + K(t, t, t, t) + K(t, t, h, h)) / sp.sqrt(3); I = sp.eye(2); one = sp.eye(16)
Pz = lambda k, v: (one + v * K(*[Z if m == k else I for m in range(4)])) / 2
Pa = lambda k, v: (one + v * K(*[X if m in (k, k + 1) else I for m in range(4)])) / 2
Pb = lambda k, v: (one + v * K(*[X if m == k else I for m in range(4)])) / 2
pr = lambda *ops: sp.simplify((psi.T * sp.prod(ops, start=one) * psi)[0])
print("with records (coin, its record, spin, its record): certainties", pr(Pz(0, 1), Pz(2, 1)), pr(Pa(0, -1), Pz(2, -1)), pr(Pz(0, -1), Pa(2, -1)), "and yet", pr(Pa(0, -1), Pa(2, -1)),
      "; the bare parts asked alone:", pr(Pb(0, -1), Pb(2, -1)))
